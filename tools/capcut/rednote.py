"""Red notes (the words SCP-6820-A inserts into the file, H01-H13) as CapCut text.

User 2026-12-13 (V01-r30): every inserted red word uses the font and size the user set
on the poem text in r30: JetBrainsMonoNL Bold II, size 9, bold, colour #C72E33
(harvested into templates.json "fonts"). A red word that sits inside a caption picture is
drawn in the same font (cards run (text, colour, 'note')).
"""
from cards import NOTE_FONT

RED = "#C72E33"
SIZE = 9
Y = 470


def place(D, word, a, b, y=Y, size=SIZE, anim=None, anim_out=None):
    """One red note as a CapCut text layer (appears at once, like the PNG notes did)."""
    return D.text([(word, RED)], a, b, x=960, y=y, size=size, anim=anim, anim_out=anim_out, font=NOTE_FONT)
