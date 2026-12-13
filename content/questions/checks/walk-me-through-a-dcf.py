from _bs import close
from _dcf import *
assert UFCF == [26, 29, 32, 35, 38]
pv = pv_flows(UFCF, WACC)
for x, s in zip(pv, [23.6, 24.0, 24.0, 23.9, 23.6]): rd(x, 1, s)
rd(sum(pv), 1, 119.1)
assert close(sum(round(x, 1) for x in pv), 119.1, 1e-6)
tv = tv_gordon(38, WACC, G); rd(tv, 1, 559.1)
ptv = tv / 1.1 ** 5; rd(ptv, 1, 347.2)
ev = ev_gordon(); rd(ev, 1, 466.3); rd(ev - NET_DEBT, 1, 366.3); rd(per_share(ev), 2, 18.32)
print("dcf walk-through: OK")
