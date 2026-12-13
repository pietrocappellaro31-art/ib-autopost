from _ma import *
ratio = OFFER / B_PX
assert close(ratio, 0.52)
new = ratio * T_SH
assert close(new, 10.4) and r1(new / (B_SH + new)) == 9.4
px2 = B_PX * 0.9
assert close(px2, 45)
val = ratio * px2
assert close(val, 23.4) and r1(val / T_PX - 1) == 17.0
new_float = PRICE / px2
assert round(new_float, 2) == 11.56 and r1(new_float / (B_SH + new_float)) == 10.4
assert close(new_float / T_SH * px2, OFFER) and round(new_float / T_SH, 3) == 0.578
assert close(OFFER - val, 2.6)
print("fixed-vs-floating-exchange-ratio: OK")
