from _bs import close
comps, prec = (450, 550), (500, 600)
mc, mp = sum(comps) / 2, sum(prec) / 2
assert close(mc, 500) and close(mp, 550) and close(mp / mc - 1, 0.10)
print("highest value: OK")
