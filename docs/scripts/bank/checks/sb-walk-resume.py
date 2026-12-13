"""Numbers check: sb-walk-resume (4 parts, at most 3 experiences, ~150-word outline, under 2 minutes)."""
import os
import re

from _common import BANK, caption_text, house, vo_rows

md = open(os.path.join(BANK, "sb-walk-resume.md"), encoding="utf-8").read()
cap = caption_text(md)
outline = re.search(r'\n"(I grew up in.*?)"\n', cap, re.S).group(1)
n = len(outline.split())
assert 100 <= n <= 150, n                                    # M&I: a 100 to 150-word outline
assert abs(n - 110) <= 5, n                                  # the caption says "about 110 words"
assert outline.count("[experience ") == 3                    # three experiences, no more
assert all(f"{i}. " in cap for i in (1, 2, 3, 4)) and "5. " not in cap   # four parts
narrator_wps = 115 / 44.2                                    # w8-safe-cap, 12 Dec
assert 150 / narrator_wps < 120 and 300 / 2.5 <= 120         # ~150 words is about 58 s; even 300 at 2.5 words/s is 2 min
rows = vo_rows(md)
assert "Three experiences at most" in rows[4][1] and "hundred and fifty" in rows[6][1]
assert len(cap) <= 2200, len(cap)                            # Instagram's caption limit
print(f"outline {n} words, about {n / narrator_wps:.0f} s at our narrator's pace; caption {len(cap)} characters")
house("sb-walk-resume")
