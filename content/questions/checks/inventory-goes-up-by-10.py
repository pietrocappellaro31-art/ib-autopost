from _bs import TAX, close, balance
# purchase with cash
cash = -10
assert close(balance({"cash": cash, "inventory": 10}, {}, {}, "buy cash"), 0)
# purchase on credit
cfo = -10 + 10
assert close(cfo, 0)
assert close(balance({"inventory": 10}, {"ap": 10}, {}, "buy credit"), 10)
# later sale for 15 in cash
rev, cogs = 15, 10
pretax = rev - cogs
tax = pretax * TAX
ni = pretax - tax
assert close(pretax, 5) and close(ni, 3.75) and close(tax, 1.25)
cash_sale = ni + cogs  # inventory decrease is a source of cash
assert close(cash_sale, 13.75) and close(cash_sale, rev - tax)
assert close(balance({"cash": cash_sale, "inventory": -10}, {}, {"re": ni}, "sale"), 3.75)
# write-down follow-up
assert close(-10 * (1 - TAX), -7.5)
print("inventory-goes-up-by-10: OK")
