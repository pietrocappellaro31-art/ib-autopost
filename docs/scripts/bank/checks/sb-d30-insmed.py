"""Numbers check: sb-d30-insmed (Sanofi pays $175 a share for Insmed: a 46% premium over which price?)."""
from _common import house

price, total, prem = 175, 41.0, 0.46               # $ a share, $B, premium (release)
unaffected = price / (1 + prem)
assert round(unaffected) == 120, unaffected          # line 4, 'about $120'
assert round(price - unaffected) == 55               # caption, about $55 a share
premium_b = total * prem / (1 + prem)
assert round(premium_b) == 13, premium_b             # lines 5 and 7, about $13B
assert round(total * 1e9 / price / 1e6) == 234       # implied shares, about 234M (not on screen)
assert round((price / (round(unaffected) * 1.1) - 1) * 100) == 33   # bonus
house("sb-d30-insmed", "deal-in-30")
