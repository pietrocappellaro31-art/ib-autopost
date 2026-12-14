"""Numbers check: sb-hl-fed-hike (headline reaction: a quarter-point hike and a growing perpetuity)."""
from _common import house

lo, hi = 4.00, 4.25                      # % new FOMC target range, 9 Dec 2026 (Fed statement)
step = 0.25                              # percentage points
assert hi - lo == step

cf, g, r = 10.0, 0.02, 0.09              # $M next year, growth, discount rate (our example)
v0 = cf / (r - g)
v1 = cf / (r + step / 100 - g)
assert round(v0, 1) == 142.9             # line 5
assert round(v1, 1) == 137.9             # line 6
cut = 1 - v1 / v0
assert round(cut * 100, 1) == 3.4        # line 7 and caption: "about three and a half" spoken, 3.4% shown
assert 3.3 < cut * 100 < 3.6

g5 = 0.05                                # bonus and caption: faster growth, bigger hit
b0, b1 = cf / (r - g5), cf / (r + step / 100 - g5)
assert round(b0, 1) == 250.0 and round(b1, 1) == 235.3
assert round((1 - b1 / b0) * 100, 1) == 5.9
assert (1 - b1 / b0) > cut               # line 7: "the faster the growth, the bigger the hit"
assert round(5000 * cut, -1) == 170       # caption: on a $5B company, roughly $170M
house("sb-hl-fed-hike", "headline-reaction")
