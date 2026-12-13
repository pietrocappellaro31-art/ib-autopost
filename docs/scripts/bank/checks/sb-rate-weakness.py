"""Numbers check: sb-rate-weakness (the example's 5 hours to 2; the sample answer is short enough to say in an interview)."""
import os
import re

from _common import BANK, caption_text, house

before, after = 5, 2                                # hours, the invented example
assert after < before and before - after == 3
md = open(os.path.join(BANK, "sb-rate-weakness.md"), encoding="utf-8").read()
cap = caption_text(md)
sample = re.search(r'\n"(I used to build.*?)"\n', cap, re.S).group(1)
n = len(sample.split())
assert n <= 45, n                                   # under 20 s at 2.6 words a second: a crisp spoken answer
assert "2 hours instead of 5" in sample
assert "{" not in md                                # no unfilled placeholders
house("sb-rate-weakness", "rate-this-answer")
