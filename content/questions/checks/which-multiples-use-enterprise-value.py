from _bs import TAX, close
ebitda, da = 100, 20
ebit = ebitda - da
ev = 1000
# A: no debt
ni_a = ebit * (1 - TAX); eq_a = ev
# B: 400 of debt at 5%
debt_b = 400; int_b = debt_b * 0.05
ni_b = (ebit - int_b) * (1 - TAX); eq_b = ev - debt_b
assert close(ebit, 80) and close(ni_a, 60) and close(int_b, 20) and close(ni_b, 45) and close(eq_b, 600)
assert close(ev / ebitda, 10)
assert round(eq_a / ni_a, 1) == 16.7 and round(eq_b / ni_b, 1) == 13.3
print("which-multiples-use-enterprise-value: OK")
