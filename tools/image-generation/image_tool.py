#!/usr/bin/env python3
"""AI image requests for an episode (data contract: scp-studio-data; workflow: scp-image-prompter).

Data: production/SCP-XXXX/data/images.json (requests, attempts, review) and
      data/assets.json (kept images). Files: assets/visuals/generated/<ID>-aNN.<ext>
      with the generator's .md provenance sidecar.

  request   add or revise a request (revising the prompt sets status back to draft)
  approve   mark draft requests approved - ONLY on the user's explicit approval;
            also re-queues a failed request (same approved prompt, gateway error)
  generate  generate every approved request (one attempt each) through generate_image.py
  review    keep (registers the asset) or reject the latest attempt; or drop the request
  list      show requests and states

Status: draft -> approved -> generated|failed -> kept | (revise prompt -> draft) | rejected
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "studio"))
import studio_store as store  # noqa: E402

GENERATOR = HERE / "generate_image.py"
ID = re.compile(r"^IMG-[A-Z0-9]+(-[A-Z0-9]+)*$")
import os  # noqa: E402
DEFAULT_MODEL = os.getenv("IMAGE_GEN_MODEL", "cx/gpt-image-2.6-sunburst")


def load(episode):
    return store.load(episode, "images", default=store.empty("images", episode))


def find(doc, request_id):
    req = next((r for r in doc["requests"] if r["id"] == request_id), None)
    if not req:
        sys.exit(f"{request_id} not found in images.json")
    return req


def read_prompt(args):
    if args.prompt_file:
        return Path(args.prompt_file).read_text(encoding="utf-8").strip()
    return args.prompt


def cmd_request(args):
    if not ID.match(args.id):
        sys.exit("ID must look like IMG-INTRO-01 or IMG-M05-02")
    doc = load(args.episode)
    req = next((r for r in doc["requests"] if r["id"] == args.id), None)
    prompt = read_prompt(args)
    stamp = store.now()
    if req is None:
        if not prompt or not args.purpose_vi:
            sys.exit("A new request needs --prompt/--prompt-file and --purpose-vi")
        req = {"id": args.id, "scene_id": None, "line_ids": [], "purpose_vi": "", "search_note": "",
               "aspect_ratio": "16:9", "prompt": "", "status": "draft", "attempts": [], "asset_id": None,
               "notes": "", "created_at": stamp, "updated_at": stamp}
        doc["requests"].append(req)
    if req["status"] in {"kept", "rejected"} and prompt:
        sys.exit(f"{args.id} is {req['status']}; create a new request ID instead of revising it.")
    for key in ("scene_id", "purpose_vi", "search_note", "aspect_ratio", "notes"):
        if getattr(args, key) is not None:
            req[key] = getattr(args, key)
    if args.line_ids is not None:
        req["line_ids"] = args.line_ids
    if prompt and prompt != req["prompt"]:
        req["prompt"] = prompt
        req["status"] = "draft"          # any prompt change needs fresh approval
    req["updated_at"] = stamp
    store.save(args.episode, "images", doc)
    print(f"{req['id']}: {req['status']}")


def cmd_approve(args):
    doc = load(args.episode)
    for request_id in args.ids:
        req = find(doc, request_id)
        # "failed" = the approved prompt never produced an image (gateway/API error);
        # retrying it is the same approved prompt, so it may go back to approved.
        if req["status"] not in ("draft", "failed"):
            sys.exit(f"{request_id} is {req['status']}, not draft or failed")
        req["status"], req["updated_at"] = "approved", store.now()
    store.save(args.episode, "images", doc)
    print(f"approved: {', '.join(args.ids)}")


def cmd_generate(args):
    doc = load(args.episode)
    queue = [r for r in doc["requests"] if r["status"] == "approved" and (not args.only or r["id"] in args.only)]
    if not queue:
        print("No approved requests.")
        return
    for req in queue:
        print(f"{'[dry-run] ' if args.dry_run else ''}{req['id']} ({req['aspect_ratio']}): {req['prompt'][:70]}")
    if args.dry_run:
        return
    out_dir = store.episode_dir(args.episode) / "assets" / "visuals" / "generated"
    failures = 0
    for req in queue:
        n = 1 + len(req["attempts"])
        output = out_dir / f"{req['id']}-a{n:02d}.png"
        command = [sys.executable, str(GENERATOR), "--prompt", req["prompt"], "--output", str(output),
                   "--aspect-ratio", req["aspect_ratio"]]
        if args.model:
            command += ["--model", args.model]
        print(f"\n== {req['id']} attempt {n}")
        result = subprocess.run(command, capture_output=True, text=True, cwd=store.REPO)
        sys.stdout.write(result.stdout)
        attempt = {"n": n, "prompt": req["prompt"], "model": args.model or DEFAULT_MODEL, "file": None,
                   "sidecar": None, "width": None, "height": None, "sha256": None,
                   "created_at": store.now(), "status": "failed", "error": None, "notes": ""}
        saved = re.search(r"^Saved image: (.+)$", result.stdout, re.M)
        if result.returncode == 0 and saved:
            path = Path(saved.group(1).strip())
            sidecar = path.with_suffix(".md")
            attempt.update(file=store.rel(path), sidecar=store.rel(sidecar) if sidecar.exists() else None,
                           sha256=store.file_sha256(path), status="generated")
            dims = re.search(r"Returned dimensions: `(\d+)x(\d+)`", sidecar.read_text()) if sidecar.exists() else None
            if dims:
                attempt["width"], attempt["height"] = int(dims.group(1)), int(dims.group(2))
            model = re.search(r"Model: `([^`]+)`", sidecar.read_text()) if sidecar.exists() else None
            if model:
                attempt["model"] = model.group(1)
            req["status"] = "generated"
        else:
            failures += 1
            lines = (result.stderr or result.stdout).strip().splitlines()
            attempt["error"] = (lines[-1] if lines else f"exit {result.returncode}")[:300]
            req["status"] = "failed"
            print(f"FAILED: {attempt['error']}", file=sys.stderr)
        req["attempts"].append(attempt)
        req["updated_at"] = store.now()
        store.save(args.episode, "images", doc)
    print(f"\nDone: {len(queue) - failures} generated, {failures} failed. Inspect every image before review.")
    if failures:
        sys.exit(1)


def cmd_review(args):
    doc = load(args.episode)
    req = find(doc, args.id)
    if args.drop:
        req["status"] = "rejected"
        req["notes"] = (args.note or req["notes"])
        req["updated_at"] = store.now()
        store.save(args.episode, "images", doc)
        print(f"{args.id}: request dropped")
        return
    attempt = next((a for a in reversed(req["attempts"]) if a["status"] == "generated"), None)
    if not attempt:
        sys.exit(f"{args.id} has no generated attempt awaiting review")
    attempt["notes"] = args.note or attempt["notes"]
    if args.keep:
        attempt["status"] = "kept"
        asset_id = req["id"]
        req.update(status="kept", asset_id=asset_id)
        store.save(args.episode, "images", doc, rebuild_index=False)
        store.upsert_asset(args.episode, {
            "id": asset_id, "type": "image", "origin": "generated", "path": attempt["file"],
            "sidecar": attempt["sidecar"], "parent_id": None, "request": {"kind": "image", "id": req["id"]},
            "source": {"site": "9router (local gateway)", "page_url": None, "file_url": None, "creator": attempt["model"]},
            "license": {"name": "AI-generated; provider terms not verified", "class": "generated",
                        "evidence": attempt["sidecar"], "credit_text": None},
            "tech": {"mime": None, "bytes": None, "sha256": attempt["sha256"], "width": attempt["width"],
                     "height": attempt["height"], "duration_s": None},
            "status": "inspected", "uses": [{"scene_id": req["scene_id"], "line_ids": req["line_ids"], "note": req["purpose_vi"]}],
            "notes": args.note or ""})
        print(f"{args.id}: kept -> asset {asset_id}")
    else:
        attempt["status"] = "rejected"
        req["status"] = "draft" if args.revise else "rejected"
        req["updated_at"] = store.now()
        store.save(args.episode, "images", doc)
        print(f"{args.id}: attempt {attempt['n']} rejected; request {req['status']}"
              + (" (revise the prompt with `request`, then get approval)" if args.revise else ""))


def cmd_list(args):
    doc = load(args.episode)
    for req in doc["requests"]:
        print(f"{req['id']:<16} {req['status']:<9} scene {req['scene_id'] or '-':<6} attempts {len(req['attempts'])}  {req['purpose_vi'][:50]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("request")
    r.add_argument("--episode", required=True)
    r.add_argument("--id", required=True)
    r.add_argument("--scene-id", dest="scene_id")
    r.add_argument("--line-ids", dest="line_ids", nargs="*")
    r.add_argument("--purpose-vi", dest="purpose_vi")
    r.add_argument("--search-note", dest="search_note")
    r.add_argument("--aspect-ratio", dest="aspect_ratio",
                   choices=["1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"])
    r.add_argument("--prompt")
    r.add_argument("--prompt-file")
    r.add_argument("--notes")
    a = sub.add_parser("approve")
    a.add_argument("--episode", required=True)
    a.add_argument("ids", nargs="+")
    g = sub.add_parser("generate")
    g.add_argument("--episode", required=True)
    g.add_argument("--only", nargs="+")
    g.add_argument("--model")
    g.add_argument("--dry-run", action="store_true")
    v = sub.add_parser("review")
    v.add_argument("--episode", required=True)
    v.add_argument("--id", required=True)
    group = v.add_mutually_exclusive_group(required=True)
    group.add_argument("--keep", action="store_true")
    group.add_argument("--reject", action="store_true")
    group.add_argument("--drop", action="store_true", help="abandon the request")
    v.add_argument("--revise", action="store_true", help="with --reject: back to draft for a new prompt")
    v.add_argument("--note")
    l = sub.add_parser("list")
    l.add_argument("--episode", required=True)
    args = parser.parse_args()
    try:
        {"request": cmd_request, "approve": cmd_approve, "generate": cmd_generate,
         "review": cmd_review, "list": cmd_list}[args.command](args)
    except store.DataError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
