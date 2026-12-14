"""Numbers check: sb-abc-net-income (A, B or C: which $10M item cuts net income but takes no cash out)."""
from _common import house

AMT = 10.0
# (change in net income, change in cash) in year 1, before tax
items = {
    "A": (0.0, -AMT),     # buy a machine: capitalised, cash out, no expense today
    "B": (-AMT, 0.0),     # depreciation: expense, no cash
    "C": (0.0, -AMT),     # repay principal: financing cash out, not an expense
}
answer = [k for k, (ni, cash) in items.items() if ni < 0 and cash == 0]
assert answer == ["B"], answer                         # line 6
assert all(items[k][0] == 0 and items[k][1] < 0 for k in "AC")   # line 7: cash moves, net income doesn't

tax = 0.25                                             # bonus: with tax
ni = -AMT * (1 - tax)                                  # -7.5
cash = ni + AMT                                        # add back the non-cash expense: +2.5
assert (ni, cash) == (-7.5, 2.5)
house("sb-abc-net-income", "abc-quiz")
