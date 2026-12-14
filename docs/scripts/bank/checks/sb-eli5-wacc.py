"""Numbers check: sb-eli5-wacc (Mom lends at 5%, friends want 15%: WACC)."""
from _common import house

wd, we, kd, ke, t = 0.40, 0.60, 0.05, 0.15, 0.25
assert 40 + 60 == 100                                     # line 2: the $100 jar
assert round(wd * kd, 4) == 0.02 and round(we * ke, 4) == 0.09
assert round(wd * kd + we * ke, 4) == 0.11                # line 3: 11% before tax
kd_at = kd * (1 - t)
assert round(kd_at, 4) == 0.0375                          # line 5
assert round(wd * kd_at, 4) == 0.015                      # line 6
assert round(wd * kd_at + we * ke, 4) == 0.105            # line 6: 10.5%
assert round(0.6 * kd_at + 0.4 * ke, 4) == 0.0825         # the close (costs held still)
assert round(wd * kd * (1 - 0.40) + we * ke, 4) == 0.102  # bonus: 40% tax
house("sb-eli5-wacc", "eli5-then-vp")
