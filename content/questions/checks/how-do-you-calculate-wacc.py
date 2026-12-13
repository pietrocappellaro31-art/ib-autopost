from _bs import close
from _dcf import *
we, wd = 600 / 1000, 400 / 1000
kd = 0.06 * 0.75
assert close(we, 0.6) and close(wd, 0.4) and close(kd, 0.045)
assert close(we * 0.12, 0.072) and close(wd * kd, 0.018) and close(we * 0.12 + wd * kd, 0.09)
print("wacc: OK")
