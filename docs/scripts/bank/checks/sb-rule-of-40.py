"""Numbers check: sb-rule-of-40 (60 - 15 = 45 passes; 15 + 20 = 35 misses; 25% growth needs a 15% margin)."""
from _common import house

score = lambda growth, margin: growth + margin
assert score(60, -15) == 45 and score(60, -15) - 40 == 5      # passes with five to spare
assert score(15, 20) == 35 and 40 - score(15, 20) == 5        # the profitable one misses by five
assert 40 - 25 == 15                                          # close
assert score(50, -10) == 40 and score(20, 20) == 40 and score(40, 0) == 40   # Feld's examples
house("sb-rule-of-40")
