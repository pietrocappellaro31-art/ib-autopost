from _lbo import *
unlev = [fcf_paper(e, 0) for e in EBITDA]
assert [round(x, 9) for x in unlev] == [33, 36, 39, 42, 45] and close(sum(unlev), 195)
eq_u = EBITDA[-1] * EXIT_X + sum(unlev)
assert close(eq_u, 895) and close(eq_u / EV0, 1.79) and pct(1.79 ** 0.2 - 1) == 12.3
p = paper_lbo()
assert close(p["moic"], 2.28) and pct(p["irr"]) == 17.9
assert close(eq_u - EV0, 395) and close(p["eq_exit"] - EQ0, 320) and close(395 - 320, 20 * 5 * (1 - TAX))
print("why-do-private-equity-firms-use-debt-in-an-lbo: OK")
