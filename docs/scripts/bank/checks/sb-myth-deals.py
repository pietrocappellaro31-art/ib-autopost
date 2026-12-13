"""Numbers check: sb-myth-deals (100M + 25M shares: owners keep 80%; buyout $100M, $70M debt, $40M repaid: $30M to $70M)."""
from _common import house

old, new = 100, 25                                    # M shares, our example
assert old / (old + new) == 0.8                       # claim 1
price, debt, repaid, exit_ev = 100, 70, 40, 100       # $M, our example: no fees, no growth
fund_in = price - debt
fund_out = exit_ev - (debt - repaid)
assert (fund_in, fund_out) == (30, 70)                # claim 3
assert round(fund_out / fund_in, 1) == 2.3            # the bonus: about 2.3x
house("sb-myth-deals", "myth-vs-fact")
