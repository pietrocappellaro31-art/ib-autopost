from _lbo import *
uses = 400 + 100 + 10
debt = 150 + 100
eq = uses - debt
assert close(400 + 100, EV0) and close(uses, 510) and close(debt, DEBT0) and close(eq, 260)
m = 570 / eq
assert round(m, 2) == 2.19 and pct(m ** 0.2 - 1) == 17.0 and round(pct(paper_lbo()["irr"]) - 17.0, 1) == 0.9
print("what-is-a-sources-and-uses-table: OK")
