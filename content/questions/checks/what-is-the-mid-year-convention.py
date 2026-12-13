from _bs import close
from _dcf import *
end, mid = sum(pv_flows(UFCF, WACC)), sum(pv_flows(UFCF, WACC, mid=True))
rd(end, 1, 119.1); rd(mid, 1, 125.0); rd(1.1 ** 0.5, 3, 1.049)
assert close(mid / end, 1.1 ** 0.5, 1e-9)
rd(mid - end, 1, 5.8); rd((mid / end - 1) * 100, 1, 4.9)
rd((1.1 ** 0.5 - 1) * 100, 1, 4.9)  # "just under 5%"
print("mid-year: OK")
