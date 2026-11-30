"""Offline checks for check_dialogue.py with an invented exchange."""

import unittest

from studio_fixture import load_tool

dc = load_tool("check_dialogue", "originality/check_dialogue.py")
SPEAKERS = {"Dr. A": "ROLE_A", "B": "ROLE_B"}
SOURCE = """FOREWORD: ignored, before the range
Dr. A: — and you didn't ask ███-███?
<silence>
B: <brief pause> No. If it moves, we leave.
Dr. A: ███'s gone.
Dr. A: I saw it — twice.
"""
SCRIPT = """## M01 — test
**ROLE_A:** And ignored scene.
## M02 — test
**ROLE_A:** and you didn’t ask [REDACTION SFX]?
> Vietnamese
**NARRATOR:** A pause.
**ROLE_B:** No. If it moves, we leave.
**ROLE_A:** [REDACTION SFX]'s gone.
## M03 — test
**ROLE_A:** I saw it — twice.
"""


class DialogueCheckTests(unittest.TestCase):
    def rows(self, script):
        return dc.compare(dc.source_turns(SOURCE, 2, 6, SPEAKERS), dc.script_turns(script, ["M02", "M03"]))

    def test_allowed_technical_differences_and_split_turn(self):
        self.assertEqual([r[0] for r in self.rows(SCRIPT)], ["OK", "OK", "OK"])

    def test_rewording_punctuation_missing_and_extra(self):
        self.assertEqual(self.rows(SCRIPT.replace("If it moves, we", "It moves, so we"))[1][0], "DIFF")
        self.assertEqual(self.rows(SCRIPT.replace("we leave.", "we leave?"))[1][0], "DIFF")
        gone = SCRIPT.replace("**ROLE_B:** No. If it moves, we leave.\n", "")
        self.assertIn("MISSING", [r[0] for r in self.rows(gone)])
        added = SCRIPT + "**ROLE_B:** New line.\n"
        self.assertEqual(self.rows(added)[-1][0], "EXTRA")

    def test_nothing_is_silently_skipped(self):
        with self.assertRaises(dc.ParseError):
            dc.source_turns(SOURCE, 2, 6, {"Dr. A": "ROLE_A"})
        with self.assertRaises(dc.ParseError):
            dc.script_turns(SCRIPT, ["M09"])


if __name__ == "__main__":
    unittest.main()
