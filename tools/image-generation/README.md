# Image generation for video projects

## Episode workflow: `image_tool.py` (data contract: scp-studio-data)

Search for found media first. Then the `scp-image-prompter` skill records the
requests in `production/SCP-XXXX/data/images.json` through `image_tool.py`:

```sh
python3 tools/image-generation/image_tool.py request  --episode SCP-XXXX --id IMG-M05-01 --scene-id M05 \
        --line-ids P01-M05-001 --purpose-vi "..." --search-note "..." --prompt-file prompt.txt   # -> draft
python3 tools/image-generation/image_tool.py approve  --episode SCP-XXXX IMG-M05-01             # user's approval only
python3 tools/image-generation/image_tool.py generate --episode SCP-XXXX [--only IDs] [--dry-run]
python3 tools/image-generation/image_tool.py review   --episode SCP-XXXX --id IMG-M05-01 --keep | --reject [--revise] | --drop
python3 tools/image-generation/image_tool.py list     --episode SCP-XXXX
```

- `generate` sends only `approved` requests, one attempt each, through
  `generate_image.py`. That script refuses to overwrite, checks the aspect
  ratio and writes a `.md` sidecar.
- Each attempt is saved as `assets/visuals/generated/<ID>-aNN.<ext>`, and its
  model, size and sha256 are recorded in `images.json`.
- Changing a prompt sets the request back to `draft`, so it needs approval again.
- `review --keep` registers the image as asset `<ID>` in `data/assets.json`.
- `generate_image.py` and `still_to_motion.py` are unchanged copies from the
  philosophy project (their own docs are below).

Configured state (2026-11-28):
- The project-root `.env` (chmod 600, git-ignored) holds `IMAGE_GEN_API_KEY`,
  copied at the user's request from the philosophy project. `.env.example`
  lists the keys.
- Gateway: 9router at `localhost:20128`; default model was `ag/gemini-3.1-flash-image` (replaced 2026-11-30, see below).
- One live smoke test succeeded. It returned a 1376×768 JPEG for 16:9 and was
  saved to the session scratchpad, not to the project.
- The image model is not listed by `/v1/models`, but it works on `/v1/images/generations`.

Provider change (2026-11-30):
- `ag/gemini-3.1-flash-image` stopped working. One upstream account returned
  HTTP 403 ("disabled ... for violation of Terms of Service"), the next HTTP 429
  (quota).
- Default is now **`cx/gpt-image-2.6-sunburst`** on the same 9router endpoint;
  `cx/gpt-6-sol-image` also works. Override with `IMAGE_GEN_MODEL` or `--model`.
- Smoke tests (1 mug image per call, scratchpad only):
  - plain JSON with `data[0].b64_json` PNG; no streaming needed; about 20–26 s;
  - with the tool's `aspect_ratio` field, 16:9 returns **1672×941**; with only
    `size`, the model falls back to 1536×1024 (3:2), whatever size is asked.
- `MODEL_PROFILES` in `generate_image.py` accepts those fallback shapes for
  `cx/`: the image is saved, and the sidecar says to fill-crop in the editor.
- Output embeds C2PA content credentials naming OpenAI gpt-image /
  `trainedAlgorithmicMedia`, so prompts reach OpenAI upstream. YouTube may read
  this metadata.
- `watermark` and `prompt_extend` are now **off by default** (`--watermark`,
  `--prompt-extend` to enable). Earlier Gemini calls had sent both as `true`.
  Prompt extension would rewrite the verbatim hero anchors.
- `approve` also re-queues a `failed` request (same approved prompt).

Offline tests: `python3 -m unittest discover -s tools/tests -p 'test_image*.py'`.

## Import into this project (2026-11-28)

Copied `generate_image.py`, `still_to_motion.py` and this original README from
`/Volumes/PLExt/YOUTUBE/youtube-philosophy-ai/tools/image-generation/`.
No credentials, `.env`, caches, existing generated media or other tool suites
were copied. Scripts were copied unchanged; documentation below includes
the source project's examples.

These tools DO NOT search image libraries. No standalone image-search script
was found in the source `tools/` tree inspected for this import. Use the web
research tools for image discovery and record each selected file's rights.

Project example (only run when generation is requested/configured):

```sh
python3 tools/image-generation/generate_image.py \
  --aspect-ratio 16:9 \
  --prompt "Illustrative colossal industrial machine in a subterranean chamber, deep red lighting, consistent geometry, no text" \
  --output production/SCP-XXXX/assets/visuals/generated/machine-wide.png
```

Requires Pillow and a reachable configured image gateway with authorization.
Defaults inherited from the source are localhost port 20128 and model
`ag/gemini-3.1-flash-image`; these are not verified as available here.
Do not silently switch to a paid/external service. The service may itself
forward prompts upstream; a local URL does not establish local inference.
Provider/model usage rights still require checking.

The optional `still_to_motion.py` also requires FFmpeg on PATH. At import
time Pillow was importable, but FFmpeg was absent from PATH. No real image
generation or motion render was performed. Test results below refer only
to offline behavior, not gateway availability.

Set `IMAGE_GEN_API_KEY` in the environment or a private project-root `.env`
as supported by the script. Never copy secrets from the source project.
Do not commit `.env`; ensure it is excluded by any future version control.
The process environment takes precedence over `.env`.

For this project, retain the source image/provenance and place a derivative
in a separate path. A zoomed derivative is not a new source and does not by
itself solve shot repetition. Use only where the scene warrants that motion.

---

This utility calls an OpenAI-compatible image-generation endpoint and saves a
single generated raster image plus a Markdown provenance sidecar. It does not
upload, publish, or silently call an external hosted API.

## Configure

The script automatically reads simple `KEY=VALUE` entries from the repository
root `.env` file; `.env` is ignored by Git. This is suitable for this local
gateway setup. Restrict the file to your user (`chmod 600 .env`). Variables
already present in the process environment take precedence.

```sh
IMAGE_GEN_API_KEY=your-local-gateway-token
# Optional overrides:
IMAGE_GEN_ENDPOINT=http://localhost:20128/v1/images/generations
IMAGE_GEN_MODEL=ag/gemini-3.1-flash-image
```

Never put the token in source, manifests, project notes, or shell scripts.

## Generate a still

```sh
python3 tools/image-generation/generate_image.py \
  --aspect-ratio 16:9 \
  --prompt "A symbolic, cinematic illustration of ..." \
  --output projects/<project>/assets/generated/concept-a.png
```

The script requests one image with watermarking enabled, refuses to overwrite
existing files, validates the returned image bytes, and writes a sidecar
containing the prompt, model, date, provenance, and SHA-256. Inspect the image
before use. If the endpoint returns a different format than requested, the
script changes the output suffix to match the actual image bytes. Generated
images are illustrations, not documentary evidence. The default aspect ratio is
16:9. The requested ratio is passed to the endpoint and included in the prompt;
the returned pixel dimensions are checked, and materially mismatched images are
rejected rather than silently stretched or cropped. Override with another
supported ratio such as `9:16` for vertical video.

## Make an optional video derivative

```sh
python3 tools/image-generation/still_to_motion.py \
  projects/<project>/assets/generated/concept-a.png \
  projects/<project>/assets/generated/concept-a-motion.mp4 \
  --duration 6 --fps 25
```

The MP4 uses a subtle center zoom so it can be used by the existing footage
timeline. It remains a derivative of one still and must not be counted as a
distinct footage source for source-diversity checks. Keep shots brief and
review them in context with narration, graphics, and subtitles.
