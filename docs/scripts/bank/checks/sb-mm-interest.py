"""Numbers check: sb-mm-interest ($480M of debt at 12%: your interest bill in 5 seconds)."""
from _common import house

debt = 480
assert round(debt * 0.10, 6) == 48                     # line 4
assert round(debt * 0.01, 6) == 4.8 and round(debt * 0.02, 6) == 9.6   # line 5
assert round(48 + 9.6, 6) == round(debt * 0.12, 6) == 57.6             # line 6
assert round(debt * 0.15, 6) == 48 + 24 == 72          # the close
assert round(360 * 0.08, 6) == round(36 - 7.2, 6) == round(8 * 3.6, 6) == 28.8   # bonus
house("sb-mm-interest", "mental-math")
