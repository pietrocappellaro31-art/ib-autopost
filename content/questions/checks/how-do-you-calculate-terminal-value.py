from _bs import close
from _dcf import *
assert UFCF[-1] == 38 and EBITDA5 == 66
tv = tv_gordon(38, WACC, G); rd(tv, 1, 559.1); rd(tv / 1.1 ** 5, 1, 347.2)
tm = EBITDA5 * EXIT; rd(tm, 1, 528.0); rd(tm / 1.1 ** 5, 1, 327.8)
print("terminal value: OK")
