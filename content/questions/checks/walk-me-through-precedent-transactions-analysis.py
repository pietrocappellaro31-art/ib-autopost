from _bs import close
from _val import pct, per_share, EBITDA, NET_DEBT
m = [9.0, 10.0, 11.0, 12.0, 13.0]
assert close(pct(m, .25), 10.0) and close(pct(m, .5), 11.0) and close(pct(m, .75), 12.0)
lo, hi = EBITDA * 10.0, EBITDA * 12.0
assert close(lo, 500) and close(hi, 600) and close((lo + hi) / 2, 550)
assert close(lo - NET_DEBT, 400) and close(hi - NET_DEBT, 500)
assert close(per_share(lo), 20.0) and close(per_share(hi), 25.0)
assert close(per_share(450), 17.5) and close(per_share(550), 22.5)  # comps range quoted in result
print("precedents: OK")
