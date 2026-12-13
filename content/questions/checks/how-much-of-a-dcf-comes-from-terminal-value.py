from _bs import close
from _dcf import *
pv = sum(pv_flows(UFCF, WACC)); ptv = tv_gordon(38, WACC, G) / 1.1 ** 5; ev = pv + ptv
rd(pv, 1, 119.1); rd(ptv, 1, 347.2); rd(ev, 1, 466.3); rd(ptv / ev * 100, 1, 74.5)
print("terminal share: OK")
