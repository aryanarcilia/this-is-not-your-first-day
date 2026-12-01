#!/usr/bin/env python3
"""Generate a project image through an OpenAI-compatible local image endpoint."""

import argparse
import base64
import binascii
import hashlib
import json
import math
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_ENDPOINT = "http://localhost:20128/v1/images/generations"
DEFAULT_MODEL = "cx/gpt-image-2.6-sunburst"
MAX_IMAGE_BYTES = 40 * 1024 * 1024

# Per-model behaviour observed on the 9router gateway (2026-11-30).
# cx/ models honour the "aspect_ratio" field (16:9 -> 1672x941). Sent with only
# "size", they fall back to 1536x1024. "fallback_ratios" are accepted and saved,
# with a fill-crop note in the sidecar; the prompt is not changed.
MODEL_PROFILES = {
    "cx/": {"fallback_ratios": ["3:2", "2:3", "1:1"]},
}


def model_profile(model):
    for prefix, profile in MODEL_PROFILES.items():
        if model.startswith(prefix):
            return profile
    return {}


def ratio_value(ratio):
    numerator, denominator = map(int, ratio.split(":"))
    return numerator / denominator


def load_local_env():
    """Load simple KEY=VALUE entries from the repository's ignored .env file."""
    env_path = Path(__file__).resolve().parents[2] / ".env"
    try:
        lines = env_path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        if key and key not in os.environ:
            os.environ[key] = value


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", required=True, help="Image prompt")
    parser.add_argument("--output", required=True, type=Path, help="Output image path")
    parser.add_argument("--model", default=os.getenv("IMAGE_GEN_MODEL", DEFAULT_MODEL))
    parser.add_argument("--endpoint", default=os.getenv("IMAGE_GEN_ENDPOINT", DEFAULT_ENDPOINT))
    parser.add_argument("--size", default="auto")
    parser.add_argument(
        "--aspect-ratio",
        default="16:9",
        choices=("1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"),
        help="Requested output framing; defaults to landscape video/thumbnail format.",
    )
    parser.add_argument("--quality", default="auto")
    parser.add_argument("--image-detail", default="high")
    parser.add_argument("--watermark", action="store_true",
                        help="ask the provider for a visible watermark (off by default)")
    parser.add_argument("--prompt-extend", action="store_true",
                        help="let the provider rewrite/extend the prompt (off by default: keeps verbatim anchors)")
    parser.add_argument("--accept-ratio", action="append", default=[],
                        help="also accept this returned ratio (added to the model profile's fallback ratios)")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--no-sidecar", action="store_true")
    return parser.parse_args()


def image_payload(response):
    """Extract image bytes from common OpenAI-compatible response formats."""
    try:
        item = response["data"][0]
    except (KeyError, IndexError, TypeError) as exc:
        raise ValueError("Response has no data[0] image.") from exc

    encoded = item.get("b64_json")
    if encoded:
        if encoded.startswith("data:"):
            encoded = encoded.split(",", 1)[1]
        try:
            return base64.b64decode(encoded, validate=True), None
        except (ValueError, binascii.Error) as exc:
            raise ValueError("Response contains invalid base64 image data.") from exc

    url = item.get("url")
    if url:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in {"http", "https"}:
            raise ValueError("Image URL must use HTTP or HTTPS.")
        req = urllib.request.Request(url, headers={"User-Agent": "youtube-philosophy-ai/1.0"})
        with urllib.request.urlopen(req, timeout=90) as result:
            body = result.read(MAX_IMAGE_BYTES + 1)
        if len(body) > MAX_IMAGE_BYTES:
            raise ValueError("Generated image exceeds the 40 MiB limit.")
        return body, url

    raise ValueError("Response data[0] contains neither b64_json nor url.")


def image_extension(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    raise ValueError("Response is not a supported PNG, JPEG, or WebP image.")


def inspect_aspect_ratio(data, requested_ratio, accepted_ratios=()):
    try:
        from PIL import Image
        import io
        with Image.open(io.BytesIO(data)) as image:
            width, height = image.size
    except ImportError as exc:
        raise ValueError("Pillow is required to verify generated image dimensions.") from exc
    except Exception as exc:
        raise ValueError(f"Could not inspect generated image dimensions: {exc}") from exc

    actual = width / height
    for ratio in [requested_ratio, *accepted_ratios]:
        expected = ratio_value(ratio)
        if abs(actual - expected) / expected <= 0.02:
            return width, height
    raise ValueError(
        f"Requested {requested_ratio}, but endpoint returned {width}x{height} "
        f"({actual:.3f}:1). Image was not saved; endpoint may not support aspect_ratio."
    )


def main():
    load_local_env()
    args = parse_args()
    token = os.getenv("IMAGE_GEN_API_KEY")
    if not token:
        sys.exit("Set IMAGE_GEN_API_KEY in the environment; do not put tokens in files.")
    endpoint = args.endpoint.rstrip("/")
    if not endpoint.endswith("/v1/images/generations"):
        endpoint += "/v1/images/generations"
    if urllib.parse.urlparse(endpoint).scheme not in {"http", "https"}:
        sys.exit("IMAGE_GEN_ENDPOINT must use HTTP or HTTPS.")

    output = args.output.expanduser()
    if output.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
        sys.exit("Output extension must be .png, .jpg, .jpeg, or .webp.")
    if output.exists() and not args.overwrite:
        sys.exit(f"Refusing to overwrite existing file: {output}")

    fallback = list(model_profile(args.model).get("fallback_ratios", []))
    accepted = fallback + [r for r in args.accept_ratio if r not in fallback]
    prompt = args.prompt
    if args.aspect_ratio not in prompt:
        prompt += f"\nCompose the image for a {args.aspect_ratio} aspect-ratio frame."
    request_body = {
        "model": args.model,
        "prompt": prompt,
        "n": 1,
        "size": args.size,
        "aspect_ratio": args.aspect_ratio,
        "quality": args.quality,
        "background": "auto",
        "image_detail": args.image_detail,
        "output_format": output.suffix.lower().lstrip(".").replace("jpg", "jpeg"),
        "watermark": args.watermark,
        "prompt_extend": args.prompt_extend,
    }
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(request_body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            payload = json.loads(response.read(MAX_IMAGE_BYTES * 2).decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # Do not print request headers or the credential when reporting API errors.
        detail = exc.read(2000).decode("utf-8", errors="replace")
        detail = detail.replace(token, "[REDACTED]")
        sys.exit(f"Image API returned HTTP {exc.code}: {detail}")
    except (urllib.error.URLError, TimeoutError) as exc:
        sys.exit(f"Could not reach image API: {exc}")
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        sys.exit(f"Image API returned invalid JSON: {exc}")

    try:
        data, _source_url = image_payload(payload)
        actual_ext = image_extension(data)
        width, height = inspect_aspect_ratio(data, args.aspect_ratio, accepted)
    except ValueError as exc:
        sys.exit(str(exc))
    if len(data) > MAX_IMAGE_BYTES:
        sys.exit("Generated image exceeds the 40 MiB limit.")
    if actual_ext != output.suffix.lower().replace(".jpeg", ".jpg"):
        output = output.with_suffix(actual_ext)
        print(f"Endpoint returned {actual_ext}; using matching output path: {output}")
    sidecar = output.with_suffix(".md")
    if output.exists() and not args.overwrite:
        sys.exit(f"Refusing to overwrite existing file: {output}")
    if sidecar.exists() and not args.overwrite and not args.no_sidecar:
        sys.exit(f"Refusing to overwrite existing sidecar: {sidecar}")

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    if not args.no_sidecar:
        created = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        clean_prompt = re.sub(r"\s+", " ", args.prompt).strip()
        details = [
            f"# Generated image: {output.name}",
            "",
            f"- Created: {created}",
            f"- Model: `{args.model}`",
            f"- Endpoint: `{endpoint}`",
            f"- Requested aspect ratio: `{args.aspect_ratio}`",
            f"- Returned dimensions: `{width}x{height}`",
            *( [f"- Framing: returned shape differs from `{args.aspect_ratio}`; fill-crop to "
                f"`{args.aspect_ratio}` in the editor."]
               if abs(width / height - ratio_value(args.aspect_ratio)) / ratio_value(args.aspect_ratio) > 0.02 else [] ),
            f"- Watermark requested: `{args.watermark}`; prompt extension: `{args.prompt_extend}`",
            f"- Embedded C2PA/content credentials: `{'yes' if b'c2pa' in data.lower() else 'not detected'}`",
            "- Provenance: AI-generated through the configured image-generation service.",
            f"- SHA-256: `{digest}`",
            f"- Prompt: {clean_prompt}",
            "- Intended use: review and label as illustration; do not present as documentary evidence.",
        ]
        sidecar.write_text("\n".join(details) + "\n", encoding="utf-8")
    print(f"Saved image: {output}")
    print(f"SHA-256: {digest}")
    if not args.no_sidecar:
        print(f"Provenance note: {sidecar}")


if __name__ == "__main__":
    main()
