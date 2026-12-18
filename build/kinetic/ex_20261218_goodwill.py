"""Studio-standard example (18 Dec 2026, not queued): goodwill impairment, the $100 loss that moves no cash.

Creative thesis: a $100 loss with zero cash impact feels impossible; the resolution (the money was spent at the deal,
the write-down only admits it) is the insight a candidate can repeat in a superday and a friend would want to hear.
Viewer: students preparing for IB / PE interviews; they know the three statements, not why this case is different.
Hook: the contradiction on screen at frame 0 (net income -$100, change in cash $0); the narration gives the cause.
Shape: hook -> context (interviewer) -> income statement -> held beat -> cash bridge (the turn) -> balance sheet ->
payoff line -> share + follow.

Assumption, stated on screen: the write-down is not tax-deductible (so no tax saving). Numbers are ours, illustrative.
Numbers, checked in check(): impairment 100, tax effect 0, net income -100; cash flow: -100 + 100 add-back = 0;
balance sheet: goodwill -100 (assets), retained earnings -100 (equity), both sides -100.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli


def check():
    impairment, tax_rate_on_it = 100, 0.0          # not tax-deductible: no tax saving
    net_income = -impairment * (1 - tax_rate_on_it)
    cash = net_income + impairment                  # non-cash charge added back
    assets = -impairment                            # goodwill
    equity = net_income                             # retained earnings
    assert net_income == -100 and cash == 0
    assert assets == equity == -100
    return True


SCRIPT = dict(
    slug="kinetic-example-goodwill",
    series="Superday in 40s", episode="EX",
    first_zoom=False,                               # frame 0 is the finished hero frame
    cover_title="A $100 loss. *Zero* cash. How?",
    share_line="Share this with a friend who has a superday coming up.",
    beats=[
        dict(show="Goodwill gets written down by $100. So why doesn't cash *move?*",
             visual=dict(type="hero", size=230, rows=[
                 dict(label="Net income", value="-$100", word="hundred"),
                 dict(label="Change in cash", value="$0", role="emphasis", word="move?")])),
        dict(show="A classic superday question. Assume the write-down isn't *tax-deductible.*",
             visual=dict(type="chat", title="Interviewer", messages=[
                 ("them", "We overpaid for an acquisition."),
                 ("them", "Goodwill is impaired by $100. Walk me through it."),
                 ("me", "Assume no tax deduction?")])),
        dict(show="Income statement: a $100 charge, no tax saving. Net income falls *$100.*",
             visual=dict(type="list", title="INCOME STATEMENT", items=[
                 ("Impairment", "-$100", "charge"), ("Tax saving", "$0", "saving."), ("Net income", "-$100", "falls")])),
        dict(show="But no cash left the company. Add the $100 back, and cash changes by *zero.*",
             pause_before=.55,
             visual=dict(type="bridge", title="CASH", steps=[
                 dict(label="Net income", value=-100, word="company."),
                 dict(label="Add back", value=100, word="back,"),
                 dict(label="Cash", value=0, total=True, word="zero.")])),
        dict(show="Balance sheet: goodwill falls $100, and retained earnings fall *$100.*",
             visual=dict(type="circles", gap_from=260, gap=-40, r_from=200, r=180, move=2.2,
                         labels=("Goodwill", "Equity"), values=("-$100", "-$100"))),
        dict(show="The overpaying happened at the deal. Today the balance sheet just *admits* it.",
             visual=dict(type="signature", labels=("Assets", "L + E"), lock_word="admits")),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
