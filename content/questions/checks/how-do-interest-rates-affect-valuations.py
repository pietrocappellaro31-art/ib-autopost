"""Growing perpetuity at 8% and 9%, the Q6 LBO base case with debt at 10%, and the Q4 DCF base case at WACC 11%."""
from _dcf import rd, ev_gordon, per_share
from _lbo import paper_lbo, pct

cf, g = 10, 0.03
v8, v9 = cf / (0.08 - g), cf / (0.09 - g)
rd(v8, 2, 200.00); rd(v8 / cf, 1, 20.0)
rd(v9, 2, 166.67); rd(v9 / cf, 1, 16.7)
rd((v9 / v8 - 1) * 100, 1, -16.7)
assert abs(v9 / v8 - 5 / 6) < 1e-12  # "a sixth off"

base, hi = paper_lbo(), paper_lbo(rate=0.10)
rd(base["interest"], 2, 20.00); rd(hi["interest"], 2, 25.00)
rd(base["interest"] * 0.75, 2, 15.00); rd(hi["interest"] * 0.75, 2, 18.75)
rd(base["eq_exit"], 2, 570.00); rd(hi["eq_exit"], 2, 551.25)
assert pct(base["irr"]) == 17.9 and pct(hi["irr"]) == 17.1
assert 0.5 < pct(base["irr"]) - pct(hi["irr"]) < 1  # "most of a point"

a, b = per_share(ev_gordon(0.10)), per_share(ev_gordon(0.11))
rd(a, 2, 18.32); rd(b, 2, 15.32); rd((b / a - 1) * 100, 0, -16)
print("interest rates and valuations: OK")
