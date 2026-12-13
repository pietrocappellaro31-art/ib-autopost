"""Numbers check: sb-cash-free-debt-free (EV $500M, debt $100M, cash $20M: the owners get $420M)."""
from _common import house

proceeds = lambda ev, debt, cash: ev - debt + cash
assert proceeds(500, 100, 20) == 420                       # the payoff
assert 500 - 420 == 80 == 100 - 20                         # the missing $80M: debt repaid less cash returned
assert proceeds(500, 50, 150) == 600                       # close: a check bigger than the price
assert proceeds(500, 200, 50) == 350                       # bonus
assert proceeds(600, 100, 50) == 550                       # BIWS's 12x example inputs (EV 600, debt 100, cash 50); 550 is our arithmetic
house("sb-cash-free-debt-free")
