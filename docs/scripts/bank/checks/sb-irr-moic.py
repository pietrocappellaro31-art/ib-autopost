"""Numbers check: sb-irr-moic (2x in 3 years = 26% a year, 2x in 6 years = 12.2%, not 13%)."""
import math

from _common import house


def irr(moic, years):                          # one cash flow in, one out
    return moic ** (1 / years) - 1


i3, i6 = irr(2, 3), irr(2, 6)
assert round(i3 * 100) == 26 and round(i6 * 100, 1) == 12.2
assert abs(1.26 ** 3 - 2) < 0.001              # "one point two six, three times over, makes two"
assert abs(1.122 ** 6 - 2) < 0.005             # the on-screen "1.122 ^ 6 = about 2" (1.996)
assert round(i3 / 2 * 100) == 13 and i6 < i3 / 2   # halving gives 13%, the true rate is lower
assert round(irr(3, 5) * 100, 1) == 24.6       # close
assert round(math.log(2) / math.log(1.15), 2) == 4.96   # bonus: about 5 years
house("sb-irr-moic")
