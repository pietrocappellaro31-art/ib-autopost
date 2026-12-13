"""Numbers check: sb-pause-ev-sales (20% EBITDA margin at 10x EBITDA: how many times sales?)."""
from _common import house

sales, margin, mult = 100, 0.20, 10
ebitda = sales * margin
assert round(ebitda, 6) == 20                             # line 4
ev = ebitda * mult
assert round(ev, 6) == 200                                # line 5
assert round(ev / sales, 6) == 2                          # lines 3 and 6
assert round(margin * mult, 6) == 2                       # the shortcut
assert round(0.30 * 8, 6) == 2.4                          # the close
assert round(3 / 12, 6) == 0.25                           # bonus
house("sb-pause-ev-sales", "pause-and-answer")
