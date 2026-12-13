from _bs import close
from _dcf import *
rf, erp, t = 0.04, 0.05, 0.25
def wacc(de, kd):
    beta = 1.0 * (1 + (1 - t) * de); ke = rf + beta * erp
    wd = de / (1 + de)
    return beta, ke, (1 - wd) * ke + wd * kd * (1 - t)
b0, k0, w0 = wacc(0, 0.06); assert close(k0, 0.09) and close(w0, 0.09)
b1, k1, w1 = wacc(0.5, 0.06); assert close(b1, 1.375) and close(k1, 0.10875) and close(w1, 0.0875)
assert close(0.06 * 0.75, 0.045)
b2, k2, w2 = wacc(1.5, 0.09); assert close(b2, 2.125) and close(k2, 0.14625) and close(w2, 0.099)
assert close(0.09 * 0.75, 0.0675) and close(1.5 / 2.5, 0.6)
assert w1 < w0 < w2
print("debt and wacc: OK")
