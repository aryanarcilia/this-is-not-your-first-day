# Image generation for video projects

## Generation from an approved prompt manifest (added 2026-11-28)

Episode flow: search found media first → the `scp-image-prompter` skill
(`.agents/skills/scp-image-prompter/SKILL.md`) writes
`production/SCP-XXXX/IMAGE_PROMPTS.csv` with `status=draft` → user approves
the batch → rows set to `approved` → run:

```sh
python3 tools/image-generation/generate_batch.py production/SCP-XXXX/IMAGE_PROMPTS.csv --dry-run
python3 tools/image-generation/generate_batch.py production/SCP-XXXX/IMAGE_PROMPTS.csv [--only IMG-...]
```

Only `approved` rows are sent; outputs must sit under
`production/SCP-XXXX/assets/visuals/generated/`. Each row goes through
`generate_image.py` (no overwrite, ratio check, provenance sidecar); the
manifest is updated after every row (`generated` / `failed`). Re-running is
safe. Template: `templates/IMAGE_PROMPTS_TEMPLATE.csv`.

Configured state (2026-11-28): project-root `.env` (chmod 600, git-ignored)
holds `IMAGE_GEN_API_KEY`, copied at the user's request from the philosophy
project. `.env.example` lists the keys. Gateway: 9router at
`localhost:20128`; default model `ag/gemini-3.1-flash-image`. One live smoke
test succeeded (returned JPEG 1376×768 for 16:9; saved to the session
scratchpad, not to the project). The image model is not listed by
`/v1/models` but works on `/v1/images/generations`.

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
