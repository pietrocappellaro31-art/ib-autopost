"""Numbers check: sb-kt-income-walk ($100M of sales, $9M of profit: where did $91M go?)."""
from _common import house

rev, cogs, opex, da, interest, tax_rate = 100, 60, 20, 5, 3, 0.25
gp = rev - cogs; ebitda = gp - opex; ebit = ebitda - da; ebt = ebit - interest
tax = ebt * tax_rate; ni = ebt - tax
assert (gp, ebitda, ebit, ebt) == (40, 20, 15, 12)        # lines 2 to 5
assert (tax, ni) == (3, 9)                                # line 6
assert rev - ni == 91                                     # the hook
assert ni / rev == 0.09                                   # line 7, 9 cents
ebt2 = ebitda + 4 - da - interest
assert ebt2 * (1 - tax_rate) == 12                        # bonus
house("sb-kt-income-walk", "kinetic-text")
