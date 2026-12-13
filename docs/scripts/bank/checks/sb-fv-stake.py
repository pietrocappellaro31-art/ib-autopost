"""Numbers check: sb-fv-stake (business $30M + $50M fair value gain = $80M net income, cash from the stake $0)."""
from _common import house

cost, value_end, business = 100, 150, 30
gain = value_end - cost
assert gain == 50
assert business + gain == 80                     # the payoff
cash_from_stake = gain - gain                    # added in net income, taken out in cash from operations
assert cash_from_stake == 0
assert business + (100 - value_end) == -20       # close: stake back to $100M, a $20M loss
house("sb-fv-stake")
