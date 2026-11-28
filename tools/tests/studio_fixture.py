"""Shared offline fixture: a temporary repo with one synced script part."""

import importlib.util
import io
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS / "studio"))
import studio_store as store  # noqa: E402

SCRIPT = """# Review
## M05 — Cuộc họp
**Giải thích cảnh:** Hồi tưởng về 2006.
**NARRATOR:** We are going back to *June*.
> Chúng ta quay về tháng Sáu.
**ROLE_GENEVIEVE:** You've watched attempts to terminate [REDACTION SFX]. Listen.
> Bà đã chứng kiến [TIẾNG NHIỄU].
**ROLE_GEARS:** Found it for [REDACTION SFX]?
> Tìm thấy chưa?
## M06 — Tiếp
**Coverage:** I02.
[AUDIO_SCENE ACT-01: provisional 12 s; no narration]
**ROLE_O5_8:** [PAUSE:1.2s] Fine.
"""


def load_tool(name, relpath):
    spec = importlib.util.spec_from_file_location(name, TOOLS / relpath)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


studio = load_tool("studio_cli", "studio/studio.py")


def run(module, *argv, **patches):
    """Run a tool's main() with argv; returns (stdout, exit_code)."""
    out = io.StringIO()
    code = 0
    with patch.object(sys, "argv", ["tool", *argv]), patch("sys.stdout", out), patch("sys.stderr", io.StringIO()):
        try:
            module.main()
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else 1
    return out.getvalue(), code


class TempRepo:
    def __init__(self, script=SCRIPT):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.patch = patch.object(store, "REPO", self.root)
        self.patch.start()
        self.script = self.root / "scripts-en/SCP-0000/part01-review.md"
        self.script.parent.mkdir(parents=True)
        (self.root / "production/SCP-0000").mkdir(parents=True)
        self.sync(script)

    def sync(self, text):
        self.script.write_text(text, encoding="utf-8")
        out, code = run(studio, "sync-script", str(self.script), "--episode", "SCP-0000")
        assert code == 0, out
        return out

    def load(self, kind, part=None):
        return store.load("SCP-0000", kind, part, default={})

    def close(self):
        self.patch.stop()
        self.tmp.cleanup()
