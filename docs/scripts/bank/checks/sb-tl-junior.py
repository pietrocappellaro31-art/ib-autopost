"""Check: sb-tl-junior (four months, February to June, in order; the plan claims no outcome)."""
import os

from _common import BANK, caption_text, house, vo_rows

md = open(os.path.join(BANK, "sb-tl-junior.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
months = [l.split(":")[0] for l in lines[2:7]]
assert months == ["February", "March", "April", "May", "June onward"], months
assert len(months[:4]) == 4                     # "your next four months" before June onward
cap = caption_text(md)
assert "our plan, not a promise" in cap
for banned in ("guarantee", "% of", "will get you"):
    assert banned not in cap.lower(), banned
house("sb-tl-junior", "timeline")
