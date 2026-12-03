"""YouTube #20 checks (3 Dec 2026): every number the film computes. Sources in build/youtube_ep020.py."""
face = 1000                                  # our example
assert face * 140 / 100 == 1400              # 1605, about 140% of face value (GDJ 2010 p.30)
assert face * 80 / 100 == 800                # 1606, about 80%
drop = (1400 - 800) / 1400
print(f"1605 to 1606: {drop:.1%} fall in price")   # 42.9%
assert face * 162.5 / 100 == 1625            # 1610-1612 dividends 162.5% (GDJ 2012 p.14)
cap = 6.4e6
print("162.5% of 6.4m guilders =", cap * 1.625)    # 10.4m, matches the paper's 10.4 million
assert abs(cap * 1.625 - 10.4e6) < 1
assert 75 + 50 == 125                        # first two 1610 payments, fn 13
assert 1612 - 1602 == 10 and 1622 - 1612 == 10
print("Amsterdam average stake (Ekama f3,679,915 / 1,143):", round(3679915 / 1143))
print("all checks pass")
