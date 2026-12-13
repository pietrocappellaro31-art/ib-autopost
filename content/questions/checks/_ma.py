"""Shared base case for the Q5 M&A checks, so the M&A pages read as one set.

Buyer: 100 shares at $50, net income $250 (EPS $2.50, P/E 20x).
Target: 20 shares at $20 (market value $400), net income $40 (P/E 10x).
Offer: $26 a share (30% premium, same target as what-is-a-control-premium), equity purchase price $520.
New debt costs 6% before tax, cash earns 4% before tax, tax 25%. No synergies or fees unless a page adds them."""
from _bs import TAX, close

B_SH, B_PX, B_NI = 100, 50, 250
T_SH, T_PX, T_NI = 20, 20, 40
OFFER = 26
PRICE = OFFER * T_SH
R_DEBT, R_CASH = 0.06, 0.04
B_EPS = B_NI / B_SH


def pro_forma(stock=0, debt=0, cash=0, b_px=B_PX, extra_ni=0):
    """Returns (net income, shares, EPS) after the buyer funds the deal with stock, new debt and cash."""
    new_sh = stock / b_px
    ni = B_NI + T_NI - debt * R_DEBT * (1 - TAX) - cash * R_CASH * (1 - TAX) + extra_ni
    sh = B_SH + new_sh
    return ni, sh, ni / sh


def accretion(eps):
    return eps / B_EPS - 1


def r1(x):
    """Round to one decimal place of a percentage."""
    return round(x * 100, 1)
