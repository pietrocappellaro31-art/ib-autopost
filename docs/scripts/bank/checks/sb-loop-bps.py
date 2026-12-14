"""Numbers check: sb-loop-bps (50 basis points on $1B: how much a year?)."""
from _common import house

bp = 0.0001                                     # one hundredth of one percent
assert round(50 * bp, 6) == 0.005               # 50 bps = 0.5%
assert round(50 * bp * 1000, 6) == 5            # $M: line 2
assert round(25 * bp * 400, 6) == 1             # bonus and the caption's turn: $1M
house("sb-loop-bps", "loop-7")
