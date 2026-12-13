"""Numbers check: sb-pause-pe-rerate (Earnings double, the P/E falls from 15x to 10x: up or down?)."""
from _common import house

eps0, pe0, pe1 = 2, 15, 10
p0, p1 = eps0 * pe0, eps0 * 2 * pe1
assert (p0, p1) == (30, 40)                               # lines 4 and 5
assert abs(p1 / p0 - 4 / 3) < 1e-12                       # line 6, up a third
for e in (1, 3.7, 12):                                    # any starting EPS gives the same change
    assert abs((e * 2 * 10) / (e * 15) - 4 / 3) < 1e-12
assert abs(3 * 0.5 - 1.5) < 1e-12                         # the close, up 50%
assert abs(1.2 * 0.8 - 0.96) < 1e-12                      # bonus, down 4%
house("sb-pause-pe-rerate", "pause-and-answer")
