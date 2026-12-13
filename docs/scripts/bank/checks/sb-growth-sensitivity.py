"""Numbers check: sb-growth-sensitivity ($10M next year at 8%: 2% growth $166.7M, 3% growth $200M, +20%)."""
from _common import house


def gg(cash_next, r, g):
    assert r > g
    return cash_next / (r - g)


v2, v3 = gg(10, .08, .02), gg(10, .08, .03)
assert round(v2) == 167 and round(v3, 6) == 200
assert round(v3 / v2 - 1, 6) == 0.2                  # +20%, not +1%
assert round(v2 * 1.01) == 168                       # what "+1%" would have given
assert round(gg(10, .08, .04), 6) == 250             # close: +50% on the 2% case
assert round(gg(10, .08, .04) / v2 - 1, 6) == 0.5
v9 = gg(10, .09, .02)
assert round(v9, 1) == 142.9 and round(v9 / v2 - 1, 3) == -0.143   # bonus: about -14%
house("sb-growth-sensitivity")
