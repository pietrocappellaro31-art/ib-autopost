"""Numbers check: sb-hl-vanda-bid (headline reaction: Bausch Health's $7.00 cash proposal for Vanda, 10 Dec 2026)."""
from _common import house

offer, close, vwap30 = 7.00, 4.21, 3.88          # $ a share (Bausch Health release; both prices as of 30 Nov 2026)
p_close = offer / close - 1
p_vwap = offer / vwap30 - 1
assert round(p_close * 100) == 66                # lines 1, 3; the release says 66%
assert round(p_vwap * 100) == 80                 # line 4; the release says 80%
assert vwap30 < close and p_vwap > p_close       # the lower base gives the bigger premium
trigger = 10                                     # % rights plan trigger (Vanda release; 20% for passive institutions)
assert trigger < 20
bonus = 8.00 / close - 1                         # bonus: a raised $8.00 bid
assert round(bonus * 100) == 90
house("sb-hl-vanda-bid", "headline-reaction")
