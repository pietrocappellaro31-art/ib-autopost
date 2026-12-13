"""Numbers check: sb-earnout ($50M at 40%, three years at 10%: about $15M today; deal about $115M)."""
from _common import house

upfront, earnout, p, r = 100, 50, 0.40, 0.10
expected = p * earnout
assert round(expected, 6) == 20
pv = expected / (1 + r) ** 3
assert round(pv, 2) == 15.03 and round(pv) == 15          # "about fifteen today"
assert round(upfront + pv) == 115                         # the payoff
close = 0.70 * earnout / (1 + r) ** 2
assert round(close, 2) == 28.93 and round(close) == 29 and round(upfront + close) == 129   # close
house("sb-earnout")
