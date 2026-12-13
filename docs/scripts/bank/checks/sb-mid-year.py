"""Numbers check: sb-mid-year ($10M at 10%: year-end $9.09M, mid-year $9.53M, about +5%)."""
from _common import house

cf, r = 10, .10
end = cf / (1 + r)
mid = cf / (1 + r) ** 0.5
assert round(end, 2) == 9.09 and round(mid, 2) == 9.53
assert round(mid / end - 1, 3) == 0.049              # "about five percent more" (4.9%)
assert abs((mid / end) - (1 + r) ** 0.5) < 1e-12     # the uplift is the same factor for every year
assert round(cf / (1 + r) ** 1.5, 2) == 8.67         # bonus: year 2 at 1.5 years
house("sb-mid-year")
