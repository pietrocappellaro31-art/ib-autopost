"""Numbers check: sb-tvt-ipo-direct (IPO vs direct listing: $200M raised vs typically $0)."""
from _common import house

new_shares, price = 10, 20                              # millions, $
assert new_shares * price == 200                          # lines 1 and 2
lockup_ipo, lockup_dl = 180, 0
assert (lockup_ipo, lockup_dl) == (180, 0)                # line 6 (SEC chart, 'typically')
assert new_shares * price == 200 and 5 * price == 100     # bonus: company still gets $200M, sellers $100M
house("sb-tvt-ipo-direct", "this-vs-that")
