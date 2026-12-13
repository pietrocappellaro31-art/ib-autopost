"""Numbers check: sb-rate-lbo (buy $100M with $60M of debt, repay $30M, sell at $100M: the fund's $40M becomes $70M)."""
from _common import house

price, debt, repaid, exit_ev = 100, 60, 30, 100          # $M, our example: no fees, no growth, same multiple
fund_in = price - debt
assert fund_in == 40
fund_out = exit_ev - (debt - repaid)
assert fund_out == 70                                    # line 6, the payoff
assert fund_out / fund_in == 1.75                        # the bonus: 1.75x with no growth
house("sb-rate-lbo", "rate-this-answer")
