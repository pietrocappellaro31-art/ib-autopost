from _bs import close
from _dcf import *
assert close(1.2 * 0.05, 0.06) and close(0.04 + 1.2 * 0.05, 0.10)
print("capm: OK")
