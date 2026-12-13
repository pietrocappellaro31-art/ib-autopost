from _bs import TAX, close, balance
sbc = 10
ni = -sbc * (1 - TAX)
cash = ni + sbc
assert close(ni, -7.5) and close(cash, 2.5)
equity = {"re": ni, "common_stock_apic": sbc}
assert close(sum(equity.values()), 2.5)
assert close(balance({"cash": cash}, {}, equity, "sbc"), 2.5)
print("stock-based-compensation-walk-through: OK")
