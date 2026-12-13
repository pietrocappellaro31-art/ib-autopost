from _lbo import *
s = EBITDA0 * 10.0; syn = 8 * 10.0
assert close(s, 500) and close(syn, 80) and close(s + syn, 580)
e = 570 / 1.2 ** 5
assert round(e) == 229 and round(e + DEBT0) == 479 and round(s + syn - (e + DEBT0)) == 101
print("strategic-buyer-vs-financial-sponsor: OK")
