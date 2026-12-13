from _bs import close
ops = 1000
eq_a, eq_b = ops, ops + 200
ev_a, ev_b = eq_a - 0, eq_b - 200
assert close(eq_b, 1200) and close(ev_a, 1000) and close(ev_b, 1000)
assert close(eq_b - 200, 1000)  # buyer's net cost
min_cash = 50
assert close(eq_b - (200 - min_cash), 1050)  # if only excess cash is subtracted
print("why-do-you-subtract-cash-from-enterprise-value: OK")
