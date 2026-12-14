"""Numbers check: sb-eli5-preferred ($8 a year before common: preferred stock)."""
from _common import house

par, rate = 100, 0.08
div = par * rate
assert div == 8                            # lines 1, 2 and 4: 8% x $100 par
assert 2 * div == 16 and 2 * div + div == 24   # line 6: two missed years, then this year's
assert 3 * div + div == 32                 # the close: three missed years plus this year
assert div == 8                            # bonus: non-cumulative, only this year's $8 comes first
house("sb-eli5-preferred", "eli5-then-vp")
