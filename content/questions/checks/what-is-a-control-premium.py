from _bs import close
from _val import EBITDA, NET_DEBT, SHARES
undisturbed, offer = 20, 26
assert close(offer / undisturbed - 1, 0.30)
eq_paid, eq_mkt = offer * SHARES, undisturbed * SHARES
assert close(eq_paid, 520) and close(eq_mkt, 400) and close(eq_paid - eq_mkt, 120)
ev_paid, ev_mkt = eq_paid + NET_DEBT, eq_mkt + NET_DEBT
assert close(ev_paid, 620) and close(ev_paid / EBITDA, 12.4) and close(ev_mkt / EBITDA, 10.0)
print("control premium: OK")
