"""Numbers check: sb-kt-cash-cycle (35 days: how long your cash is stuck (the cash conversion cycle))."""
from _common import house

dio, dso, dpo = 45, 30, 40
assert dio + dso == 75                                    # line 3
ccc = dio + dso - dpo
assert ccc == 35                                          # lines 1, 5 and 6
assert dio + dso - 50 == 25                               # the close
assert 30 + dso - 50 == 10                                # bonus
house("sb-kt-cash-cycle", "kinetic-text")
