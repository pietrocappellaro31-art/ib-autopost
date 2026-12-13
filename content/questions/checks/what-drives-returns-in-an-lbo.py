from _lbo import *
p = paper_lbo()
gain = p["eq_exit"] - EQ0
growth = (EBITDA[-1] - EBITDA0) * ENTRY_X
mult = (EXIT_X - ENTRY_X) * EBITDA[-1]
paydown = DEBT0 - p["debt_exit"]
assert close(gain, 320) and close(growth, 200) and close(mult, 0) and close(paydown, 120) and close(growth + mult + paydown, gain)
assert close(growth / gain, 0.625) and close(paydown / gain, 0.375)
hi, lo = paper_lbo(exit_x=11), paper_lbo(exit_x=9)
assert close(hi["eq_exit"], 640) and close(hi["moic"], 2.56) and pct(hi["irr"]) == 20.7
assert close(lo["eq_exit"], 500) and close(lo["moic"], 2.0) and pct(lo["irr"]) == 14.9
assert round(pct(hi["irr"]) - pct(p["irr"])) == 3 and round(pct(p["irr"]) - pct(lo["irr"])) == 3
print("what-drives-returns-in-an-lbo: OK")
