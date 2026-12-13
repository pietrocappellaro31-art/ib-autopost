"""Numbers check: sb-tvt-debt-equity (Raise $100M: $8M a year in interest, or 20% of your company?)."""
from _common import house

raise_, rate, stake = 100, 0.08, 0.20
assert round(raise_ * rate, 9) == 8                       # lines 1 and 2
post = raise_ / stake
assert round(post) == 500                                 # caption: worth $500M after the money
assert round(post * 3 * stake) == 300                     # the close: the fifth after tripling
assert 5 * 8 == 40                                        # bonus: five years of interest
house("sb-tvt-debt-equity", "this-vs-that")
