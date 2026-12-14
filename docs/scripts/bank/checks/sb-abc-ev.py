"""Numbers check: sb-abc-ev (A, B or C: the biggest enterprise value)."""
from _common import house

cos = {"A": (100, 50, 0), "B": (120, 0, 10), "C": (90, 70, 5)}   # $M shares, debt, cash (invented)
ev = {k: s + d - c for k, (s, d, c) in cos.items()}
assert ev == {"A": 150, "B": 110, "C": 155}           # line 7 and caption
assert max(ev, key=ev.get) == "C"                     # line 6: the answer
assert max(cos, key=lambda k: cos[k][0]) == "B"       # the trap: B has the priciest shares...
assert min(ev, key=ev.get) == "B"                     # ...and the smallest EV ("Don't pick B" is honest)
s, d, c = cos["B"]                                    # bonus: B pays its cash out as a dividend
assert (s - c) + d - 0 == ev["B"]                     # EV unchanged at $110M
house("sb-abc-ev", "abc-quiz")
