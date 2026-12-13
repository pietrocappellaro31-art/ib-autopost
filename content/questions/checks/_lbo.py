"""Shared base case for the Q6 LBO checks, so the LBO pages read as one set.

A private company with LTM EBITDA $50, bought at 10.0x ($500 enterprise value, cash-free and debt-free), held 5 years.
Debt 5.0x EBITDA ($250) at 8% before tax; sponsor equity $250 (no fees unless a page adds them).
EBITDA $54, $58, $62, $66, $70 in years 1 to 5. D&A = capex = $10 a year, no change in working capital, tax 25%.
Paper-LBO convention: interest is charged on the debt at the start of the financing (8% x $250 = $20 a year) and all
free cash flow repays debt. Exit at 10.0x year-5 EBITDA."""
from _bs import TAX, close

EBITDA0 = 50
ENTRY_X = 10.0
EV0 = EBITDA0 * ENTRY_X
DEBT0 = 250
EQ0 = EV0 - DEBT0
RATE = 0.08
DA = CAPEX = 10
EBITDA = [54, 58, 62, 66, 70]
EXIT_X = 10.0
YEARS = 5


def fcf_paper(ebitda, interest):
    """Free cash flow to equity in a year: net income + D&A - capex (no working capital change)."""
    return (ebitda - DA - interest) * (1 - TAX) + DA - CAPEX


def paper_lbo(debt0=DEBT0, eq0=EQ0, exit_x=EXIT_X, ebitda=EBITDA, rate=RATE):
    interest = debt0 * rate
    fcfs = [fcf_paper(e, interest) for e in ebitda]
    debt_exit = debt0 - sum(fcfs)
    ev_exit = ebitda[-1] * exit_x
    eq_exit = ev_exit - debt_exit
    return dict(interest=interest, fcfs=fcfs, debt_exit=debt_exit, ev_exit=ev_exit, eq_exit=eq_exit,
                moic=eq_exit / eq0, irr=(eq_exit / eq0) ** (1 / len(ebitda)) - 1)


def full_lbo(debt0=DEBT0, eq0=EQ0, exit_x=EXIT_X, ebitda=EBITDA, rate=RATE):
    """Interest on each year's opening balance instead of the entry balance."""
    debt = debt0
    for e in ebitda:
        debt -= fcf_paper(e, debt * rate)
    eq_exit = ebitda[-1] * exit_x - debt
    return dict(debt_exit=debt, eq_exit=eq_exit, moic=eq_exit / eq0, irr=(eq_exit / eq0) ** (1 / len(ebitda)) - 1)


def irr(flows, lo=-0.99, hi=10.0):
    """IRR by bisection; flows[0] is the time-0 flow."""
    npv = lambda r: sum(f / (1 + r) ** t for t, f in enumerate(flows))
    for _ in range(300):
        mid = (lo + hi) / 2
        if npv(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def pct(x):
    return round(x * 100, 1)
