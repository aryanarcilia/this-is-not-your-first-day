#!/usr/bin/env python3
"""Archive supplied scripts and build citable text units; never infer reading."""

import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TEXT_EXTENSIONS = {".docx", ".txt", ".md", ".html", ".srt", ".vtt"}
MEDIA_EXTENSIONS = {".mov", ".mp4", ".mp3", ".wav", ".m4a", ".zip"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def docx_units(data_path):
    """Retain table/other-part paragraphs without double-counting textboxes."""
    units, parts = [], []
    with zipfile.ZipFile(data_path) as package:
        names = ["word/document.xml"] + sorted(
            name for name in package.namelist()
            if name.startswith("word/") and name.endswith(".xml")
            and Path(name).stem.startswith(
                ("footnotes", "endnotes", "comments", "header", "footer")
            )
        )
        for name in names:
            root = ET.fromstring(package.read(name))
            counts = {"paragraphs": 0, "tables": 0, "drawings": 0}

            def paragraph_text(element):
                pieces = []

                def visit(node):
                    for child in node:
                        if child.tag == W + "p":
                            continue
                        if child.tag in {W + "t", W + "delText"}:
                            pieces.append(child.text or "")
                        elif child.tag == W + "tab":
                            pieces.append("\t")
                        elif child.tag in {W + "br", W + "cr"}:
                            pieces.append("\n")
                        else:
                            visit(child)
                visit(element)
                return "".join(pieces)

            def walk(element, ancestors):
                if element.tag == W + "tbl":
                    counts["tables"] += 1
                if element.tag == W + "drawing":
                    counts["drawings"] += 1
                if element.tag == W + "p":
                    counts["paragraphs"] += 1
                    text = paragraph_text(element)
                    if text.strip():
                        units.append({
                            "id": f"P{len(units) + 1:04d}",
                            "part": name,
                            "xml_paragraph": counts["paragraphs"],
                            "context": [x.removeprefix(W) for x in ancestors
                                        if x.startswith(W)],
                            "text": text,
                            "tracked_changes": any(
                                x.tag in {W + "ins", W + "del"}
                                for x in element.iter()
                            ),
                        })
                for child in element:
                    walk(child, ancestors + [element.tag])

            walk(root, [])
            parts.append({"name": name, **counts})
    return units, parts


def build(root, target):
    root, target = root.resolve(), target.resolve()
    if root == target or root in target.parents:
        raise ValueError("Output must be outside the supplied source root")
    target.mkdir(parents=True, exist_ok=True)
    sources, media, archives = [], [], []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.name.startswith(("~$", "._")):
            continue
        relative = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()
        if suffix in MEDIA_EXTENSIONS:
            media.append({"path": relative, "bytes": path.stat().st_size,
                          "extension": suffix})
        if suffix == ".zip":
            try:
                with zipfile.ZipFile(path) as package:
                    archives.append({
                        "path": relative,
                        "entries": [{"path": x.filename, "bytes": x.file_size}
                                    for x in package.infolist()],
                    })
            except (OSError, zipfile.BadZipFile) as error:
                archives.append({"path": relative, "error": str(error)})
        if suffix not in TEXT_EXTENSIONS:
            continue
        data = path.read_bytes()
        source_id = "SRC-" + digest(relative.encode("utf-8"))[:12]
        original = target / "originals" / relative
        original.parent.mkdir(parents=True, exist_ok=True)
        if original.exists() and digest(original.read_bytes()) != digest(data):
            raise ValueError(f"Archived original changed; version it first: {relative}")
        shutil.copyfile(path, original)
        if suffix == ".docx":
            units, parts = docx_units(path)
        else:
            text = data.decode("utf-8-sig")
            units = [{"id": f"L{i:04d}", "text": line}
                     for i, line in enumerate(text.splitlines(), 1)]
            parts = []
        text_hash = digest("\n".join(u["text"] for u in units).encode("utf-8"))
        record = {
            "id": source_id, "path": relative, "sha256": digest(data),
            "bytes": len(data), "text_sha256": text_hash,
            "unit_count": len(units), "parts": parts,
            "extracted_not_read": True,
        }
        unit_path = target / "units" / (source_id + ".json")
        unit_path.parent.mkdir(parents=True, exist_ok=True)
        unit_path.write_text(json.dumps(
            {"source": record, "units": units}, ensure_ascii=False, indent=2
        ) + "\n", encoding="utf-8")
        readable = [
            f"# {source_id}: {relative}",
            f"Original SHA256: {record['sha256']}",
            "Extraction is NOT a read/watch claim; see units JSON for XML context.",
            "",
        ] + [f"[{u['id']}] {u['text']}" for u in units]
        (target / "units" / (source_id + ".md")).write_text(
            "\n\n".join(readable) + "\n", encoding="utf-8"
        )
        sources.append(record)
    groups = {}
    for source in sources:
        groups.setdefault(source["text_sha256"], []).append(source["id"])
    manifest = {
        "source_root": str(root), "sources": sources,
        "exact_extracted_text_duplicates": [g for g in groups.values() if len(g) > 1],
        "media_inventory_not_reviewed": media, "zip_manifests_not_extracted": archives,
    }
    (target / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    index = ["# Source index", "", "Extraction only; read status is in READ_LEDGER.json.",
             "", "| ID | Units | Original relative path |",
             "| --- | ---: | --- |"]
    index.extend(f"| {s['id']} | {s['unit_count']} | {s['path']} |" for s in sources)
    (target / "SOURCE_INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    return manifest


def verify(target):
    manifest = json.loads((target / "manifest.json").read_text(encoding="utf-8"))
    for source in manifest["sources"]:
        original = target / "originals" / source["path"]
        assert digest(original.read_bytes()) == source["sha256"], original
        extracted = json.loads((target / "units" / (source["id"] + ".json"))
                               .read_text(encoding="utf-8"))
        assert len(extracted["units"]) == source["unit_count"], source["id"]
        actual = digest("\n".join(u["text"] for u in extracted["units"]).encode("utf-8"))
        assert actual == source["text_sha256"], source["id"]
    return len(manifest["sources"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build_parser = sub.add_parser("build")
    build_parser.add_argument("root", type=Path)
    build_parser.add_argument("--output", type=Path, default=Path("knowledge"))
    verify_parser = sub.add_parser("verify")
    verify_parser.add_argument("--output", type=Path, default=Path("knowledge"))
    show_parser = sub.add_parser("show")
    show_parser.add_argument("source_id")
    show_parser.add_argument("--start", type=int, default=1)
    show_parser.add_argument("--end", type=int)
    show_parser.add_argument("--output", type=Path, default=Path("knowledge"))
    args = parser.parse_args()
    if args.command == "build":
        result = build(args.root, args.output)
        print(f"Archived {len(result['sources'])} sources; no reading status assigned.")
    elif args.command == "verify":
        print(f"Verified {verify(args.output)} originals and unit extracts.")
    else:
        data = json.loads((args.output / "units" / (args.source_id + ".json"))
                          .read_text(encoding="utf-8"))
        print(data["source"]["path"])
        for unit in data["units"][args.start - 1:args.end]:
            print(f"\n[{unit['id']}] {unit['text']}")


if __name__ == "__main__":
    main()
