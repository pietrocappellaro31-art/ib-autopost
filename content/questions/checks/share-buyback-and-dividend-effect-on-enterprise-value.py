from _bs import close
shares, price, debt, cash = 100, 10, 300, 200
eq = shares * price
ev = eq + debt - cash
assert close(eq, 1000) and close(ev, 1100)
# $100 buyback at market price
bb_shares = shares - 100 / price
bb_eq = eq - 100
assert close(bb_shares, 90) and close(bb_eq / bb_shares, 10) and close(bb_eq + debt - (cash - 100), 1100)
# $1 a share dividend
div = 1 * shares
d_eq = eq - div
assert close(div, 100) and close(d_eq, 900) and close(d_eq / shares, 9) and close(d_eq + debt - (cash - div), 1100)
assert close(d_eq / shares + 1, 10)  # holder: $9 share + $1 cash
print("share-buyback-and-dividend-effect-on-enterprise-value: OK")
