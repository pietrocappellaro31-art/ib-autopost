"""Numbers check: sb-mm-gross-up (you need $30M after a 25% tax: how much before tax?)."""
from _common import house

after, t = 30, 0.25
assert after * 1.25 == 37.5 and 37.5 * (1 - t) != after    # line 3: the trap is wrong (28.125)
pre = after / (1 - t)
assert round(pre, 6) == 40 == after + after / 3           # lines 4 and 5: add a third
assert pre * t == 10 and pre - pre * t == after           # line 5's check
assert round(60 / (1 - 0.40), 6) == 100                   # the close
assert 30 / (1 - 0.20) == 37.5 == 30 + 30 / 4             # bonus: at 20%, 37.5 is right
house("sb-mm-gross-up", "mental-math")
