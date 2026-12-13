from _lbo import *
assert close(EV0, 500) and close(EQ0, 250) and close(DEBT0 / EBITDA0, 5.0)
p = paper_lbo()
assert close(p["interest"], 20) and [round(x, 9) for x in p["fcfs"]] == [18, 21, 24, 27, 30] and close(sum(p["fcfs"]), 120)
assert close(p["debt_exit"], 130) and close(p["ev_exit"], 700) and close(p["eq_exit"], 570)
assert close(p["moic"], 2.28) and pct(p["irr"]) == 17.9
f = full_lbo()
assert round(f["moic"], 2) == 2.33 and pct(f["irr"]) == 18.5
print("walk-me-through-an-lbo-model: OK")
