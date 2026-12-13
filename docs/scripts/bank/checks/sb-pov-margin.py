"""Numbers check: sb-pov-margin (margin 20% to 25% on $100M of sales at 10x EBITDA: value +25%)."""
from _common import house

sales, mult = 100, 10                          # $M, our example
e0, e1 = sales * 20 // 100, sales * 25 // 100
assert (e0, e1) == (20, 25)                    # step 1
v0, v1 = e0 * mult, e1 * mult
assert (v0, v1) == (200, 250)                  # step 2
assert v1 - v0 == 50 and (v1 - v0) * 100 // v0 == 25          # step 3, the payoff
assert (e1 - e0) * 4 == e0                     # "a quarter more profit"
assert (sales * 30 // 100 * mult - v0) * 100 // v0 == 50      # the close: 30% gives +$100M, +50%
assert (e1 * 8 - e0 * 8, (e1 * 8 - e0 * 8) * 100 // (e0 * 8)) == (40, 25)   # the bonus at 8x
house("sb-pov-margin", "pov-interview")
