"""Numbers check: sb-kt-dupont (Two companies, 20% return on equity each. One owes three times as much. Which?)."""
from _common import house

a = 0.10 * 1.0 * 2
b = 0.05 * 1.0 * 4
assert round(a, 9) == round(b, 9) == 0.20                 # lines 4 and 5
# multiplier = assets / equity, so liabilities per $1 of equity = multiplier - 1
assert (4 - 1, 2 - 1) == (3, 1)                           # line 6 and the hook: three times as much
assert round(0.04 * 2.5 * 2, 9) == 0.20                   # bonus
house("sb-kt-dupont", "kinetic-text")
