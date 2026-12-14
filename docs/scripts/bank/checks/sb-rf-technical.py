"""Numbers check: sb-rf-technical (red flags in a technical answer: depreciation and cash, a 100x sense check)."""
from _common import house

dep = 10.0                                      # $M more depreciation
for tax, cash in ((0.25, 2.5), (0.40, 4.0), (0.21, 2.1)):   # lines 3, 5 and the bonus
    pre_tax = -dep                              # pre-tax income falls by the depreciation
    tax_saved = dep * tax
    net_income = pre_tax + tax_saved           # -7.5 at 25%
    cash_change = net_income + dep              # add back the non-cash expense
    assert round(cash_change, 2) == cash, (tax, cash_change)
ebitda, value = 50.0, 5000.0                    # $M (line 6)
assert value / ebitda == 100                    # line 7: 100x
assert (value / 10) / ebitda == 10              # the extra zero removed: $500M, 10x
house("sb-rf-technical", "red-flags")
