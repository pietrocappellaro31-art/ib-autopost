"""Numbers check: sb-eli5-short (a stock drops from $60 to $40 and you make $20: short selling)."""
from _common import house

sell, buy_back, up = 60, 40, 80            # investor.gov's own example prices
assert sell - buy_back == 20               # lines 1, 3 and 5: +$20 a share before costs
assert sell - up == -20                    # line 6: at $80 you lose $20
assert sell - 100 == -40                   # the close: at $100, -$40 a share
assert sell - buy_back - 1 == 19           # bonus: a $1 dividend paid to the lender
house("sb-eli5-short", "eli5-then-vp")
