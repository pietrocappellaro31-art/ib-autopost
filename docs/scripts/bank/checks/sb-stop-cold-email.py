"""Check: sb-stop-cold-email (the template is exactly 5 sentences and far under 300 words; the voice-over names 5)."""
import os
import re

from _common import BANK, caption_text, house, vo_rows

md = open(os.path.join(BANK, "sb-stop-cold-email.md"), encoding="utf-8").read()
cap = caption_text(md)
template = [l for l in cap.splitlines() if l.startswith(("Hi [Name]", "I saw", "Would you", "I'm free", "Thanks so"))]
assert len(template) == 5, template                          # five sentences, one per line
assert all(len(re.findall(r"[.?!]$", l)) == 1 for l in template)
assert sum(len(l.split()) for l in template) < 300 / 4        # under a quarter of the 300-word email
lines = [r[1] for r in vo_rows(md)]
starts = [l.split(":")[0] for l in lines[2:7]]
assert starts == ["Sentence one", "Two", "Three", "Four", "Five"], starts
assert "15 minutes" in cap and "Fifteen minutes" in lines[4]
house("sb-stop-cold-email", "stop-doing")
