from _lbo import *
p = paper_lbo()
assert close((54 - 10 - 20) * 0.75, 18) and close(4 * 0.75, 3)
assert close(sum(p["fcfs"]), 120) and close(p["debt_exit"], 130) and close(p["eq_exit"], 570) and close(p["moic"], 2.28)
assert pct(2 ** 0.2 - 1) == 14.9 and pct(2.5 ** 0.2 - 1) == 20.1 and pct(p["irr"]) == 17.9 and round(p["irr"] * 100) == 18
print("walk-me-through-a-paper-lbo: OK")
