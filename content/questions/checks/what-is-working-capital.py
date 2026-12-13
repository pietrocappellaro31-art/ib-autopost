from _bs import close
def owc(ar, inv, prepaid, ap, accrued, dr):
    return ar + inv + prepaid - (ap + accrued + dr)
y1 = owc(50, 30, 5, 40, 10, 5)
y2 = owc(60, 35, 5, 45, 10, 5)
assert close(50 + 30 + 5, 85) and close(40 + 10 + 5, 55) and close(y1, 30)
assert close(60 + 35 + 5, 100) and close(45 + 10 + 5, 60) and close(y2, 40)
assert close(-(y2 - y1), -10)
print("what-is-working-capital: OK")
