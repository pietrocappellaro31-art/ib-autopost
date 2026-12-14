"""Numbers check: sb-loop-percent (16% of 50 in 2 seconds: flip it)."""
from _common import house

assert 16 * 50 / 100 == 50 * 16 / 100 == 8      # line 2
assert 4 * 75 / 100 == 75 * 4 / 100 == 3        # caption example
assert 8 * 25 / 100 == 2                        # caption's "your turn"
assert 12 * 25 / 100 == 25 * 12 / 100 == 3      # bonus
house("sb-loop-percent", "loop-7")
