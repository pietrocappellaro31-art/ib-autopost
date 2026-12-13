from _bs import close
from _dcf import *
tv = tv_gordon(38, WACC, G); tm = EBITDA5 * EXIT
rd(tv / EBITDA5, 1, 8.5)
num, den = tm * WACC - 38, tm + 38
rd(num, 1, 14.8); rd(den, 1, 566.0); g = num / den; rd(g * 100, 1, 2.6)
assert close(tv_gordon(38, WACC, g), tm, 1e-6)  # implied growth reproduces the exit value
print("tv methods: OK")
