"""Numbers check: sb-pension-ev (equity $500M + pension hole $200M = EV $700M; 10x vs 7.1x on $70M EBITDA)."""
from _common import house

equity, debt, cash, pension, ebitda = 500, 0, 0, 200, 70
ev = equity + debt - cash + pension
assert ev == 700
assert ev / ebitda == 10.0 and round(equity / ebitda, 1) == 7.1     # the payoff
assert 0.28 < 1 - (equity / ebitda) / (ev / ebitda) < 0.30           # "looked about thirty percent cheaper" (28.6%)
assert 300 + 100 - 50 + 80 == 430                                    # close
ev_tax = equity + pension * (1 - 0.25)
assert ev_tax == 650 and round(ev_tax / ebitda, 1) == 9.3            # bonus
house("sb-pension-ev")
