"""Numbers check: sb-myth-valuation (discounting at 10% vs 5%; P/E with and without $500M of debt at the same 10x EBITDA)."""
from _common import house

# claim 1: higher rate, lower value
pv10, pv5 = 110 / 1.10, 110 / 1.05
assert round(pv10, 9) == 100 and round(pv5, 2) == 104.76 and pv5 > pv10
# claim 3: EV $1,000M, EBITDA $100M (10x), no D&A, 25% tax; B has $500M of debt at 8%
ev, ebitda, tax = 1000, 100, 0.25
pe_a = ev / (ebitda * (1 - tax))
pe_b = (ev - 500) / ((ebitda - 500 * 0.08) * (1 - tax))
assert ev / ebitda == 10
assert round(pe_a, 1) == 13.3 and round(pe_b, 1) == 11.1          # "about eleven, not thirteen"
assert round(121 / 1.1 / 1.1, 9) == 100                            # the bonus
house("sb-myth-valuation", "myth-vs-fact")
