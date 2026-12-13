from _bs import close
a, b = 60 * 8.0, 40 * 15.0
assert close(a, 480) and close(b, 600)
blend = (a + b) / (60 + 40)
assert close(blend, 10.8)
hq = -10 * blend
assert close(hq, -108)
ev = a + b + hq
assert close(ev, 972) and close(ev - 200, 772) and close((ev - 200) / 40, 19.30)
single = (60 + 40 - 10) * 9.0
assert close(single, 810) and close(ev / single - 1, 0.20)
print("sotp: OK")
