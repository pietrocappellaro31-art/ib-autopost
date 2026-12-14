"""Check: sb-gs-sale (five terms in the process order Datasite and Wall Street Prep give; about 20 s)."""
import os

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-gs-sale.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
terms = [l.split(":")[0] for l in lines[1:6]]
process = ["Teaser", "NDA", "CIM", "IOI", "Data room", "final bids / LOI"]   # sources' order
assert terms == process[:5], terms
sprint = sum(len(l.split()) for l in lines[1:6])
assert 15 <= sprint / 2.6 <= 22, sprint / 2.6
house("sb-gs-sale", "glossary-sprint")
