# Studio data layer

Central data contract for every episode tool:
`.agents/skills/scp-studio-data/SKILL.md`.

- `studio_store.py` is the shared library. It provides schema validation, an
  atomic write, an optimistic lock on `revision`, a derived index and a
  cross-reference check. It uses only the standard library.
- `studio.py` is the hub CLI: `init`, `stage`, `part`, `sync-script` (stable
  line IDs), `asset`, `validate`, `index` and `show`.
- `schemas/*.schema.json` holds one schema per document kind. It is the
  contract for the future web app.

```sh
python3 tools/studio/studio.py init --episode SCP-XXXX
python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/part01-review.md --episode SCP-XXXX
python3 tools/studio/studio.py validate
```

Tests: `python3 -m unittest discover -s tools/tests -p 'test_*.py'`. The shared
temporary-repo fixture is `tools/tests/studio_fixture.py`.
