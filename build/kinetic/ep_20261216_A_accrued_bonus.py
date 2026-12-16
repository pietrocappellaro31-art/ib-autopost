"""Superday in 40s #20 (16 Dec 2026, slot A): an accrued bonus, through the three statements.

Question: a $40 staff bonus is booked this year and paid next year. Does cash fall $40, or stay flat? Neither: +$10.
Illustrative example; stated on screen: 25% tax rate, the bonus cuts this year's tax, tax paid now in cash.
Numbers, checked in check():
  income statement: bonus expense -40, tax saved 25% x 40 = +10, net income -30
  cash flow: net income -30, plus the increase in the unpaid bonus (accrued liability) +40 = cash +10
  balance sheet: cash +10 -> assets +10; bonus owed +40, retained earnings -30 -> liabilities + equity +10. Balances.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import render, cli


def check():
    bonus, tax = 40, .25
    saved = bonus * tax
    ni = -bonus + saved
    cash = ni + bonus                  # the unpaid bonus is added back (accrued liability up)
    assets = cash
    owed, re_ = bonus, ni
    assert (saved, ni, cash) == (10, -30, 10)
    assert assets == owed + re_ == 10
    return True


SCRIPT = dict(
    slug="kinetic-20261216-A-accrued-bonus",
    series="Superday in 40s", episode=20,
    cover_title="A $40 bonus, booked now, paid next year. Does *cash* fall $40, or stay flat?",
    beats=[
        dict(show="A $40 staff bonus, booked now, paid next year. Does *cash* fall $40, or stay flat?",
             visual=dict(type="chat", title="Interviewer", messages=[
                 ("them", "You book a $40 bonus for staff."),
                 ("them", "It's paid next year. What happens to cash?"),
                 ("me", "Assume 25% tax, paid now.")])),
        dict(show="Neither. The bonus is a $40 expense. Tax at 25% falls $10. Net income drops *$30.*",
             visual=dict(type="list", title="INCOME STATEMENT", items=[
                 ("Bonus expense", "-$40", "expense"), ("Tax saved", "+$10", "tax"),
                 ("Net income", "-$30", "income")])),
        dict(show="Cash: net income is down $30, but the $40 isn't paid yet. So cash *rises* $10.",
             visual=dict(type="bridge", title="CASH", steps=[
                 dict(label="Net income", value=-30, word="thirty"),
                 dict(label="Not paid", value=40, word="forty"),
                 dict(label="Cash", value=10, total=True, word="ten")])),
        dict(show="Balance sheet: cash up $10. And the $40 bonus is now *owed.*",
             visual=dict(type="arrows", focus="BS", lanes=[
                 dict(frm="CF", to="BS", label="Cash +$10", lx=-34, lanchor="rm", at=.9, color="accent2"),
                 dict(to="BS", dx=285, dy=30, from_dx=115, from_dy=120, label="Bonus owed +$40", label_at="start",
                      lx=0, lanchor="rb", color="accent", at=2.3)])),
        dict(show="Owed up $40, retained earnings down $30. Net, *plus $10.* Same as assets.",
             visual=dict(type="circles", gap_from=260, gap=-40, r_from=200, r=180, move=2.2,
                         values=("+$10", "+$10"))),
        dict(show="And the balance sheet *balances.*",
             visual=dict(type="signature", labels=("Assets", "L + E"), lock_word="balances.")),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
