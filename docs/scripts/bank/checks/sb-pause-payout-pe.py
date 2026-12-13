"""Numbers check: sb-pause-payout-pe (4% dividend yield, 40% of earnings paid out: what's the P/E?)."""
from _common import house

price, yld, payout = 50, 0.04, 0.40
div = price * yld
assert round(div, 2) == 2.00                              # line 4
eps = div / payout
assert round(eps, 2) == 5.00                              # line 5
assert round(price / eps, 6) == 10                        # lines 3 and 6
assert round(yld / payout, 6) == 0.10                     # the shortcut
for p in (10, 37, 120):                                   # the price cancels out
    assert abs(p / (p * yld / payout) - 10) < 1e-9
assert round(1 / (0.03 / 0.60), 6) == 20                  # the close
assert round(0.02 / (1 / 25), 6) == 0.50                  # bonus
house("sb-pause-payout-pe", "pause-and-answer")
