"""Numbers check: sb-d30-bill (TPG pays $6B in cash for BILL: how does the buyer make money?)."""
from _common import house

price, prem, total = 63.25, 0.31, 6.0                   # release
vwap = price / (1 + prem)
assert round(vwap) == 48, vwap                           # line 3, 'about $48'
assert round(total * 1e9 / price / 1e6) == 95            # implied diluted shares, about 95M (not on screen)
assert 5 / 2 == 2.5                                      # bonus
house("sb-d30-bill", "deal-in-30")
