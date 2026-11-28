#!/usr/bin/env python3
"""Generate the APPROVED rows of an episode image-prompt manifest.

The manifest is `production/SCP-XXXX/IMAGE_PROMPTS.csv`, written by the
`scp-image-prompter` skill and reviewed by the user. Only rows whose
`status` is `approved` are sent to the gateway; each one is generated through
`generate_image.py` (which keeps its no-overwrite, ratio check and provenance
sidecar). The manifest is updated after every row so an interrupted run can
simply be re-run.
"""

import argparse
import csv
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GENERATOR = HERE / "generate_image.py"

COLUMNS = [
    "prompt_id", "scene_id", "voice_segment", "purpose", "search_note",
    "aspect_ratio", "output", "prompt", "status", "result_path",
    "generated_at", "notes",
]
STATUSES = {"draft", "approved", "generated", "failed", "rejected", "kept", "replaced"}
ALLOWED_ROOT = re.compile(r"^production/SCP-[^/]+/assets/visuals/generated/[^/]+\.(png|jpe?g|webp)$")


def read_manifest(path):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in ("prompt_id", "output", "prompt", "status") if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Manifest is missing required columns: {', '.join(missing)}")
        rows = list(reader)
        extra = [c for c in reader.fieldnames if c not in COLUMNS]
    return rows, COLUMNS + extra


def write_manifest(path, rows, fieldnames):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".manifest-", suffix=".csv")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})
    os.replace(tmp, path)


def validate(rows):
    problems, seen = [], set()
    for number, row in enumerate(rows, start=2):
        pid = row.get("prompt_id", "").strip()
        status = row.get("status", "").strip()
        if not pid:
            problems.append(f"line {number}: empty prompt_id")
        elif pid in seen:
            problems.append(f"line {number}: duplicate prompt_id {pid}")
        seen.add(pid)
        if status not in STATUSES:
            problems.append(f"line {number}: unknown status {status!r}")
        if status == "approved":
            if not row.get("prompt", "").strip():
                problems.append(f"line {number}: approved row has no prompt")
            if not ALLOWED_ROOT.match(row.get("output", "").strip()):
                problems.append(
                    f"line {number}: output must be production/SCP-XXXX/assets/visuals/generated/<name>.png|jpg|webp"
                )
    return problems


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="production/SCP-XXXX/IMAGE_PROMPTS.csv")
    parser.add_argument("--only", nargs="+", metavar="PROMPT_ID", help="Limit to these approved prompt IDs")
    parser.add_argument("--model", help="Override IMAGE_GEN_MODEL for this run")
    parser.add_argument("--dry-run", action="store_true", help="List what would be generated; no API calls")
    return parser.parse_args()


def main():
    args = parse_args()
    manifest = args.manifest.expanduser().resolve()
    if not manifest.is_file():
        sys.exit(f"Manifest not found: {manifest}")
    rows, fieldnames = read_manifest(manifest)
    problems = validate(rows)
    if problems:
        sys.exit("Manifest problems:\n  " + "\n  ".join(problems))

    queue = [r for r in rows if r["status"].strip() == "approved"]
    if args.only:
        wanted = set(args.only)
        unknown = wanted - {r["prompt_id"] for r in queue}
        if unknown:
            sys.exit(f"Not approved or not found: {', '.join(sorted(unknown))}")
        queue = [r for r in queue if r["prompt_id"] in wanted]
    if not queue:
        print("No approved rows to generate.")
        return

    for row in queue:
        print(f"{'[dry-run] ' if args.dry_run else ''}{row['prompt_id']} -> {row['output']} ({row.get('aspect_ratio') or '16:9'})")
    if args.dry_run:
        return

    failures = 0
    for row in queue:
        output = REPO / row["output"].strip()
        command = [
            sys.executable, str(GENERATOR),
            "--prompt", row["prompt"].strip(),
            "--output", str(output),
            "--aspect-ratio", (row.get("aspect_ratio") or "16:9").strip(),
        ]
        if args.model:
            command += ["--model", args.model]
        print(f"\n== {row['prompt_id']}")
        result = subprocess.run(command, capture_output=True, text=True, cwd=REPO)
        sys.stdout.write(result.stdout)
        saved = re.search(r"^Saved image: (.+)$", result.stdout, re.MULTILINE)
        if result.returncode == 0 and saved:
            path = Path(saved.group(1).strip())
            row["status"] = "generated"
            row["result_path"] = str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path)
            row["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        else:
            failures += 1
            error = (result.stderr or result.stdout).strip().splitlines()
            message = error[-1] if error else f"exit {result.returncode}"
            print(f"FAILED: {message}", file=sys.stderr)
            row["status"] = "failed"
            row["notes"] = (row.get("notes", "") + f" | failed: {message}").strip(" |")[:500]
        write_manifest(manifest, rows, fieldnames)

    print(f"\nDone: {len(queue) - failures} generated, {failures} failed. Manifest updated: {manifest}")
    print("Inspect every image before use; generated images are illustrations, not evidence.")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
