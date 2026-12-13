from _bs import close
face, conv_price = 100, 25
shares = face / conv_price
assert close(shares, 4)
# in the money at $30
p = 30
assert p > conv_price and close(shares * p, 120)
# net share settlement: principal in cash, excess in shares
excess = shares * p - face
assert close(excess, 20) and close(excess / p, 2 / 3)
assert round(excess / p, 2) == 0.67
# out of the money at $20: stays as debt
assert 20 < conv_price and close(shares * 20, 80)
print("convertible-bonds-in-diluted-share-count: OK")
