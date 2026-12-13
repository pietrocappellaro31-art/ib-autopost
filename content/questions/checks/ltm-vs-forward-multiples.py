from _bs import close
assert close(80 * 0.5 + 100 * 0.5, 90)  # calendarisation
ltm = 100 + 84 - 75
assert close(ltm, 109)
assert round(1200 / ltm, 1) == 11.0 and close(1200 / 120, 10.0)
print("ltm vs forward: OK")
