"""Numbers check: sb-poison-pill (100M shares at $20; raider 15M; 85M new at $10: 185M shares, raider 8.1%, about $231M)."""
from _common import house

shares, price, raider, strike = 100, 20, 15, 10
value = shares * price                            # $2,000M
others = shares - raider
assert others == 85
new_shares, new_cash = others, others * strike
total_shares, total_value = shares + new_shares, value + new_cash
assert total_shares == 185 and total_value == 2850
per_share = total_value / total_shares
assert round(per_share, 2) == 15.41
assert round(100 * raider / total_shares, 1) == 8.1 and round(100 * raider / total_shares) == 8   # the payoff
assert round(raider * per_share) == 231 and raider * price == 300
# close: one new share per two held
n2 = others / 2
ts2, tv2 = shares + n2, value + n2 * strike
assert ts2 == 142.5 and round(100 * raider / ts2, 1) == 10.5 and round(raider * tv2 / ts2) == 255
house("sb-poison-pill")
