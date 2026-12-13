from _bs import close
from _dcf import *
dnwc = 10 + 6 - 4; assert dnwc == 12
assert close(ufcf(40, dnwc=dnwc), 16) and close(ufcf(40, dnwc=0), 28)
print("working capital: OK")
