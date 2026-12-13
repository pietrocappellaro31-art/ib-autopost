"""Numbers check: sb-ev-below-equity (shares $500M, no debt, $200M cash: EV $300M)."""
from _common import house


def ev(equity, debt, cash):
    return equity + debt - cash


assert ev(500, 0, 200) == 300                   # the payoff
assert 500 - 200 == 300                         # buy every share, get the cash back
assert ev(500, 0, 600) == -100                  # close: negative EV
assert ev(500, 100, 200) == 400                 # bonus: it also owes $100M
assert ev(500, 100, 300) == 300                 # why the bonus is not "it borrows $100M": cash rises too, EV unchanged
assert ev(30, 0, 35) == -5                      # the BIWS example quoted in the caption
house("sb-ev-below-equity")
