"""Numbers check: sb-peg (A 30x growing 30%, B 15x growing 5%: PEG 1.0 vs 3.0; in five years A ~8x, B ~12x)."""
from _common import house

peg = lambda pe, growth_pct: pe / growth_pct
assert peg(30, 30) == 1.0 and peg(15, 5) == 3.0           # the payoff
assert 3.5 < 1.3 ** 5 < 4                                   # "nearly quadruple" (3.71)
assert round(30 / 1.3 ** 5) == 8                            # A on about 8x after five years at a frozen price
assert round(15 / 1.05 ** 5) == 12                          # B on about 12x (11.75)
assert round(1.05 ** 5, 2) == 1.28                          # caption: "about 1.28 times"
assert peg(40, 10) == 4.0                                   # close
a_slow = 1.3 * 1.1 ** 4
assert round(a_slow, 2) == 1.90 and round(30 / a_slow, 1) == 15.8 and round(15 / 1.05 ** 5, 1) == 11.8  # bonus
assert round(27.0 / 50, 2) == 0.54                          # CFI's Fast Co
house("sb-peg")
