from _bs import close
from _dcf import *
assert close(ufcf(40), 26)
ebitda = 40 + 10; tax = 40 * 0.25
assert close(40 * 0.75, 30) and close(tax, 10) and close(ebitda - tax - 12 - 2, 26)
print("ufcf: OK")
