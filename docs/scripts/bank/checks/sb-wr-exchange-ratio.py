"""Numbers check: sb-wr-exchange-ratio ($30 target, $60 buyer, 20% premium: 0.6 buyer shares per target share)."""
from _common import house

target, buyer = 30, 60                          # $ a share, our example
assert target / buyer == 0.5                    # the wrong answer (no premium)
offer = target * 120 / 100
assert offer == 36                              # line 4
assert offer / buyer == 0.6                     # the exchange ratio, the payoff
assert target * 150 / 100 / buyer == 0.75       # the close: 50% premium
assert round(10 * offer / buyer, 9) == 6        # the bonus: 10M target shares, 6M new buyer shares
house("sb-wr-exchange-ratio", "wrong-vs-right")
