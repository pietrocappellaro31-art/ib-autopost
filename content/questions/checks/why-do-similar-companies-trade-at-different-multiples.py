from _bs import close
fcf, r = 100, 0.09
a, b = fcf / (r - 0.03), fcf / (r - 0.05)
assert round(a) == 1667 and close(b, 2500)
assert round(a / fcf, 1) == 16.7 and close(b / fcf, 25.0)
print("different multiples: OK")
