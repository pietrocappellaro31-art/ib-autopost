"""Numbers check: sb-why-banking (60 seconds, 3 parts; the sample answer's length and timing)."""
import os
import re

from _common import BANK, caption_text, house

md = open(os.path.join(BANK, "sb-why-banking.md"), encoding="utf-8").read()
cap = caption_text(md)
sample = re.search(r'\n"(In my second year.*?)"\n', cap, re.S).group(1)
n = len(sample.split())
assert 100 <= n <= 120, n                          # "about 100 words" in the caption
assert n / 2 < 60                                  # under a minute at 2 words a second (120 a minute)
narrator_wps = 115 / 44.2                          # w8-safe-cap, 12 Dec: 115 words, 44.2 s
assert n / narrator_wps < 60 and round(120 / narrator_wps) == 46
assert 120 / 2 == 60                               # "about 120 words, under a minute": 2 words a second or faster
assert len(cap) <= 2200, len(cap)                  # Instagram's caption limit
assert cap.count("1. Spark") == 1 and "3. Fit" in cap
print(f"sample answer {n} words: {n / narrator_wps:.0f} s at our narrator's pace, {n / 2:.0f} s at 2 words a second;"
      f" caption {len(cap)} characters")
house("sb-why-banking")
