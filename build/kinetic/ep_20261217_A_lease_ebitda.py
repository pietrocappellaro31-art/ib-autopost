"""Superday in 40s #21 (17 Dec 2026, slot A): IFRS 16 leases and EBITDA.

Question: same stores, same $10M of rent. A rule change and EBITDA jumps $10M. How?
Illustrative example (our numbers): rent $10M a year, EBITDA $50M before IFRS 16.
Rules, from the IFRS Foundation's IFRS 16 Effects Analysis (opened 17 Dec 2026,
https://www.ifrs.org/-/media/project/leases/ifrs/published-documents/ifrs16-effects-analysis.pdf):
  lessees "recognise lease assets and lease liabilities in the balance sheet";
  IFRS 16 "replaces the straight-line operating lease expense for those leases with a depreciation charge for the
  lease asset ... and an interest expense on the lease liability"; "EBITDA applying IFRS 16 excludes all expenses
  related to leases"; effective from 1 January 2019.
Numbers, checked in check():
  EBITDA before 50, the rent no longer above EBITDA +10, EBITDA after 60; the cash paid is the same 10 either way.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import render, cli


def check():
    rent, ebitda_before = 10, 50
    ebitda_after = ebitda_before + rent          # depreciation and interest both sit below EBITDA
    cash_before = cash_after = rent              # the payments to the landlord do not change
    assert ebitda_after == 60
    assert cash_before == cash_after == 10
    return True


SCRIPT = dict(
    slug="kinetic-20261217-A-lease-ebitda",
    series="Superday in 40s", episode=21,
    cover_title="Same $10M of rent. EBITDA jumps $10M. *How?*",
    beats=[
        dict(show="Same $10M of rent. EBITDA jumps *$10M.* How?",
             visual=dict(type="chat", title="Interviewer", messages=[
                 ("them", "A retailer pays $10M rent a year."),
                 ("them", "Nothing changes. EBITDA rises $10M. Why?"),
                 ("me", "A new lease rule?")])),
        dict(show="Before IFRS 16, rent was an operating cost. $10M out, EBITDA *$50M.*",
             visual=dict(type="list", title="BEFORE IFRS 16", items=[
                 ("Rent", "-$10M", "rent"), ("EBITDA", "$50M", "EBITDA")])),
        dict(show="IFRS 16 puts the lease on the balance sheet: a lease *asset,* and a lease *liability.*",
             visual=dict(type="arrows", focus="BS", lanes=[
                 dict(to="BS", dx=-285, dy=30, from_dx=-115, from_dy=120, label="Lease asset", label_at="start",
                      lx=0, lanchor="lb", color="accent2", word="asset"),
                 dict(to="BS", dx=285, dy=30, from_dx=115, from_dy=120, label="Lease liability", label_at="start",
                      lx=0, lanchor="rb", color="accent", word="liability")])),
        dict(show="The rent becomes depreciation and interest. Both sit *below* EBITDA. So EBITDA is $60M.",
             visual=dict(type="bridge", title="EBITDA", suffix="M", steps=[
                 dict(label="Before", value=50, total=True, word="rent"),
                 dict(label="Rent", value=10, word="below"),
                 dict(label="After", value=60, total=True, word="sixty")])),
        dict(show="Cash? Still $10M to the landlord. Only the *label* moved.",
             visual=dict(type="circles", gap_from=260, gap=-40, r_from=200, r=180, move=2.2,
                         labels=("Before", "After"), values=("-$10M", "-$10M"))),
        dict(show="So add the lease liability to EV, or the multiple won't *match.*",
             visual=dict(type="signature", labels=("EV", "EBITDA"), lock_word="match.")),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
