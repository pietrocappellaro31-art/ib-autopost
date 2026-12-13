from _bs import close
from _dcf import *
u = ufcf(40); ni = (40 - 8) * 0.75; lev = ni + 10 - 12 - 2 - 5
assert close(u, 26) and close(ni, 24) and close(lev, 15)
assert close(8 * 0.75, 6) and close(u - lev, 6 + 5)
print("levered vs unlevered: OK")
