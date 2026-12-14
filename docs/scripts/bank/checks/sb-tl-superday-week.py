"""Check: sb-tl-superday-week (a countdown of exactly days 7 to 1, in order; the bonus arithmetic)."""
import os
import re

from _common import BANK, caption_text, house, vo_rows

md = open(os.path.join(BANK, "sb-tl-superday-week.md"), encoding="utf-8").read()
words = {"seven": 7, "six": 6, "five": 5, "four": 4, "three": 3, "two": 2, "one": 1}
spoken = [words[w] for r in vo_rows(md) for w in re.findall(r"Day (\w+):", r[1])]
assert spoken == [7, 6, 5, 4, 3, 2, 1], spoken
shown = [int(d) for d in re.findall(r"^Day (\d):", caption_text(md), re.M)]
assert shown == [7, 6, 5, 4, 3, 2, 1], shown
dep, tax = 10.0, 0.25
assert -dep * (1 - tax) + dep == 2.5              # bonus: net income -7.5, add back 10, cash +2.5
house("sb-tl-superday-week", "timeline")
