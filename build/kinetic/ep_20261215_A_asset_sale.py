"""Superday in 40s #19 (15 Dec 2026, slot A): selling an asset at a gain, through the three statements.

Question: a machine is on the books at $40 and sells for $100. Does cash go up $100 or $60? Neither: $85.
Illustrative example; 25% tax rate stated on screen; tax basis assumed equal to book value, tax paid in cash.
Numbers, checked in check():
  income statement: gain 100 - 40 = 60, tax 25% x 60 = 15, net income +45
  cash: +100 sale price, -15 tax = +85 (cash flow statement: net income 45 - gain 60 = -15 operating, +100 investing)
  balance sheet: cash +85, machine -40 -> assets +45; retained earnings +45 -> liabilities + equity +45. Balances.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import render, cli


def check():
    book, price, tax = 40, 100, .25
    gain = price - book
    t = gain * tax
    ni = gain - t
    cash = price - t
    cfo, cfi = ni - gain, price
    assets = cash - book
    re_ = ni
    assert (gain, t, ni, cash) == (60, 15, 45, 85)
    assert cfo + cfi == cash == 85
    assert assets == re_ == 45
    return True


SCRIPT = dict(
    slug="kinetic-20261215-A-asset-sale",
    series="Superday in 40s", episode=19,
    cover_title="Book value $40. Sale price $100. Does *cash* go up $100 or $60?",
    beats=[
        dict(show="Book value $40. Sale price $100. Does *cash* go up $100, or $60?",
             visual=dict(type="chat", title="Interviewer", messages=[
                 ("them", "A machine is on the books at $40."),
                 ("them", "You sell it for $100. What happens to cash?"),
                 ("me", "Assume a 25% tax rate.")])),
        dict(show="Neither. The *gain* is $60. Tax at 25% is $15. Net income rises *$45.*",
             visual=dict(type="list", title="INCOME STATEMENT", items=[
                 ("Gain on sale", "+$60"), ("Tax at 25%", "-$15"), ("Net income", "+$45")])),
        dict(show="Cash: the full $100 comes in, and $15 of tax goes out. Cash rises by *$85.*",
             visual=dict(type="bridge", title="CASH", steps=[
                 dict(label="Sale price", value=100, word="hundred"),
                 dict(label="Tax", value=-15, word="fifteen"),
                 dict(label="Cash", value=85, total=True, word="eighty-five")])),
        dict(show="Balance sheet: cash up $85, machine down $40. *Assets* rise *$45.*",
             visual=dict(type="arrows", focus="BS", lanes=[
                 dict(frm="CF", to="BS", label="Cash +$85", lx=-34, lanchor="rm", at=.9, color="accent2"),
                 dict(to="BS", dx=285, dy=30, from_dx=115, from_dy=120, label="Machine -$40", label_at="start", lx=0,
                      lanchor="rb", color="accent", at=2.4)])),
        dict(show="Retained earnings rise $45 too. The *same* amount.",
             visual=dict(type="circles", gap_from=260, gap=-40, r_from=200, r=180, move=2.2,
                         values=("+$45", "+$45"))),
        dict(show="And the balance sheet *balances.*",
             visual=dict(type="signature", lock_word="balances.")),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
