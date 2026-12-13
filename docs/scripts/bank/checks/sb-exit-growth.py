"""Numbers check: sb-exit-growth (15x on $100M EBITDA = $1.5B; with FCF $60M and r 10%, implied g about 5.8%)."""
from _common import house

ebitda, fcf, r = 100, 60, 0.10
implied = lambda tv: (tv * r - fcf) / (tv + fcf)
wsp = lambda tv: (r - fcf / tv) / (1 + fcf / tv)                     # Wall Street Prep's form
for m in (10, 15, 20):
    tv = m * ebitda
    assert abs(implied(tv) - wsp(tv)) < 1e-12
    assert abs(fcf * (1 + implied(tv)) / (r - implied(tv)) - tv) < 1e-9   # round trip: the perpetuity gives back TV
assert round(implied(1500) * 100, 1) == 5.8          # the payoff ("about five point eight")
assert round(implied(1000) * 100, 1) == 3.8          # 10x
assert round(implied(2000) * 100, 1) == 6.8          # close
tv2 = fcf * 1.02 / (r - 0.02)
assert round(tv2) == 765 and round(tv2 / ebitda, 1) == 7.7     # bonus
house("sb-exit-growth")
