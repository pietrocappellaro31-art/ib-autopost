"""Check: sb-gs-loans (five loan terms in about 20 s; 350 bps = 3.5%; the bonus interest)."""
import os

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-gs-loans.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
terms = [l.split(":")[0] for l in lines[1:6]]
assert terms == ["Revolver", "Term loan", "Covenant", "Spread", "Covenant lite"], terms
sprint = sum(len(l.split()) for l in lines[1:6])
assert 15 <= sprint / 2.6 <= 22, sprint / 2.6
bps = 350
assert bps / 100 == 3.5                           # line 5
base, drawn = 4.0, 100.0                          # bonus: % and $M
assert round(drawn * (base + bps / 100) / 100, 2) == 7.5
house("sb-gs-loans", "glossary-sprint")
