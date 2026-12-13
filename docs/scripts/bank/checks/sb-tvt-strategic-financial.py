"""Numbers check: sb-tvt-strategic-financial (Strategic buyer vs financial buyer: $600M vs $500M for the same company)."""
from _common import house

ebitda, savings, mult = 50, 10, 10
assert (ebitda + savings) * mult == 600                   # line 6, the strategic
assert ebitda * mult == 500                               # the financial buyer
assert round(500 * (1 - 0.80)) == 100                     # bonus
house("sb-tvt-strategic-financial", "this-vs-that")
