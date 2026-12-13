from _lbo import *
p = paper_lbo()
d2 = DEBT0 - sum(p["fcfs"][:2])
assert close(d2, 211)
new = 5.0 * EBITDA[1]
div = new - d2
assert close(new, 290) and close(div, 79)
i = new * RATE
f = [fcf_paper(e, i) for e in EBITDA[2:]]
assert close(i, 23.2) and all(close(a, b) for a, b in zip(f, [21.6, 24.6, 27.6])) and close(sum(f), 73.8)
dx = new - sum(f); eqx = EBITDA[-1] * EXIT_X - dx
assert close(dx, 216.2) and close(eqx, 483.8)
tot = div + eqx
assert close(tot, 562.8) and round(tot / EQ0, 2) == 2.25
assert pct(irr([-EQ0, 0, div, 0, 0, eqx])) == 19.9 and pct(p["irr"]) == 17.9
assert close(i - 20, 3.2) and close((i - 20) * (1 - TAX), 2.4) and close(2.4 * 3, 7.2) and close(p["eq_exit"] - tot, 7.2)
print("what-is-a-dividend-recap: OK")
