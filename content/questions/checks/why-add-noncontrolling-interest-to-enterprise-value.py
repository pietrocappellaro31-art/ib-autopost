from _bs import close
mult = 10
parent_ebitda, sub_ebitda, owned = 100, 50, 0.8
cons = parent_ebitda + sub_ebitda
parent_eq = parent_ebitda * mult + owned * sub_ebitda * mult
nci = (1 - owned) * sub_ebitda * mult
ev = parent_eq + nci
assert close(cons, 150) and close(parent_eq, 1400) and close(nci, 100) and close(ev, 1500)
assert close(ev / cons, 10)
assert round(parent_eq / cons, 2) == 9.33
print("why-add-noncontrolling-interest-to-enterprise-value: OK")
