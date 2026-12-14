"""Check: sb-gs-five (five terms, one line each, about 20 s at the narrator's 2.6 words a second; IRR sets NPV to zero)."""
import os

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-gs-five.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
terms = [l.split(":")[0] for l in lines[1:6]]
assert terms == ["Accretion", "Net working capital", "WACC", "EBITDA", "IRR"], terms
sprint = sum(len(l.split()) for l in lines[1:6])
assert 15 <= sprint / 2.6 <= 22, sprint / 2.6     # "twenty seconds" for the five, give or take a beat


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


flows = [-100.0, 0, 0, 0, 0, 200.0]               # a deal that doubles in 5 years
lo, hi = 0.0, 1.0
for _ in range(100):                              # bisection for the rate that sets NPV to 0
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if npv(mid, flows) > 0 else (lo, mid)
assert abs(npv(mid, flows)) < 1e-6 and round(mid, 4) == round(2 ** 0.2 - 1, 4)   # line 6's definition holds
assert round((2 ** 0.2 - 1) * 100) == 15        # caption: double in 5 years, about 15% a year
assert 0.6 * 10 + 0.4 * 5 == 8.0                 # caption: WACC example, 8%
house("sb-gs-five", "glossary-sprint")
