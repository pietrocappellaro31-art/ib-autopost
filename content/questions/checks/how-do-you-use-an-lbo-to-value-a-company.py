from _lbo import *
eq = paper_lbo()["eq_exit"]
assert close(eq, 570)
res = {}
for t in (0.15, 0.20, 0.25):
    e = eq / (1 + t) ** YEARS
    res[t] = (round(e), round(e + DEBT0), round((e + DEBT0) / EBITDA0, 1), e + DEBT0)
assert res[0.20][:3] == (229, 479, 9.6) and res[0.15][:3] == (283, 533, 10.7) and res[0.25][:3] == (187, 437, 8.7)
d1, d2 = res[0.15][3] - res[0.20][3], res[0.20][3] - res[0.25][3]
assert 40 <= d2 <= d1 <= 55 and res[0.20][3] < EV0
print("how-do-you-use-an-lbo-to-value-a-company: OK")
