from _bs import close
eq = 20 * 107
debt, pref, nci, cash, investments = 600, 100, 50, 250, 50
ev = eq + debt + pref + nci - cash - investments
assert close(eq, 2140) and close(ev, 2590)
assert close(ev - debt - pref - nci + cash + investments, eq)  # reverse
print("how-do-you-get-from-equity-value-to-enterprise-value: OK")
