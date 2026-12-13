from _bs import close
from _val import pct, per_share, EBITDA, NET_DEBT, SHARES
m = [8.0, 9.0, 10.0, 11.0, 12.0]
assert close(pct(m, .25), 9.0) and close(pct(m, .5), 10.0) and close(pct(m, .75), 11.0)
lo, hi = EBITDA * 9.0, EBITDA * 11.0
assert close(lo, 450) and close(hi, 550) and close((lo + hi) / 2, 500)
assert close(lo - NET_DEBT, 350) and close(hi - NET_DEBT, 450)
assert close(per_share(lo), 17.5) and close(per_share(hi), 22.5) and close(per_share(500), 20.0)
print("comps: OK")
