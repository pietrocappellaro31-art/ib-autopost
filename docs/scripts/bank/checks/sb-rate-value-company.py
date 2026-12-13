"""Numbers check: sb-rate-value-company (the P/E line in line 4: same EV/EBITDA, the indebted company shows a lower P/E).

Illustration for line 4 and the caption's CFI point, kept off screen: EV $1,000M, EBITDA $100M (10x), no D&A, 25% tax.
A has no debt; B has $500M of debt at 8%.
"""
from _common import house

ev, ebitda, tax = 1000, 100, 0.25
ni_a = ebitda * (1 - tax)
pe_a = ev / ni_a                                   # A: equity = EV
debt_b, rate = 500, 0.08
ni_b = (ebitda - debt_b * rate) * (1 - tax)
pe_b = (ev - debt_b) / ni_b
assert ev / ebitda == 10
assert round(pe_a, 1) == 13.3 and round(pe_b, 1) == 11.1 and pe_b < pe_a     # "a lot of debt" can mean a lower P/E
assert len(["DCF", "trading comps", "precedent transactions"]) == 3
house("sb-rate-value-company", "rate-this-answer")
