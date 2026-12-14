"""Check: sb-rf-failure (three flags in order, then the three-part fix; the example is labelled)."""
import os

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-rf-failure.md"), encoding="utf-8").read()
rows = vo_rows(md)
lines = [r[1] for r in rows]
flags = [l.split(":")[0] for l in lines if l.startswith("Red flag")]
assert flags == ["Red flag one", "Red flag two", "Red flag three"], flags
fix = [l.split(":")[0] for l in lines[4:7]]
assert fix == ["The fix", "What you owned", "What changed"], fix
assert "(example)" in rows[4][2]                 # the $100K miss is labelled as invented on screen
assert "Our example, invented" in md
house("sb-rf-failure", "red-flags")
