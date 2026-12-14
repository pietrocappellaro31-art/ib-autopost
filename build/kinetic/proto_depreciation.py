"""Kinetic standard prototype (Pietro, 14 Dec 2026): every scene type and the full outro.

Question: depreciation goes up by $10. Walk me through the three statements (25% tax rate, illustrative).
Numbers, checked in check():
  income statement: pre-tax income -10, tax -2.50 (25%), net income -7.50
  cash flow: net income -7.50, add back depreciation +10, cash +2.50
  balance sheet: fixed assets (PP&E) -10, cash +2.50 -> assets -7.50; retained earnings -7.50 -> liabilities + equity -7.50. Balances.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import render


def check():
    d, tax = 10.0, .25
    ni = -(d - d * tax)
    cash = ni + d
    assets = -d + cash
    re_ = ni
    assert (d * tax, ni, cash, assets, re_) == (2.5, -7.5, 2.5, -7.5, -7.5)
    assert assets == re_
    return True


SCRIPT = dict(
    slug="kinetic-proto-depreciation",
    series="Superday in 40s", episode="P1",
    beats=[
        dict(show="*Depreciation* goes up by $10. What happens to the three statements?",
             visual=dict(type="chat", title="Interviewer", messages=[
                 ("them", "Depreciation goes up by $10."),
                 ("them", "Walk me through the three statements."),
                 ("me", "Sure. Assume a 25% tax rate.")])),
        dict(show="Income statement first. Pre-tax income falls by $10, tax falls by $2.50, so *net income* falls by *$7.50.*",
             visual=dict(type="list", title="INCOME STATEMENT", items=[
                 ("Pre-tax income", "-$10"), ("Tax at 25%", "-$2.50"), ("Net income", "-$7.50")])),
        dict(show="Net income flows to the cash flow statement. Add back the $10 of depreciation, and cash goes *up* by *$2.50.*",
             visual=dict(type="arrows", focus="CF", lanes=[
                 dict(frm="IS", to="CF", label="Net income -$7.50", lx=-34, lanchor="rm", at=.3),
                 dict(to="CF", dx=285, dy=30, from_dx=115, from_dy=120, label="+$10 add-back", label_at="start", lx=0, lanchor="rb", color="accent2", at=3.0)])),
        dict(show="On the balance sheet, fixed assets fall by $10 and cash rises by $2.50. *Assets* fall by *$7.50.*",
             visual=dict(type="arrows", focus="BS", lanes=[
                 dict(frm="CF", to="BS", label="Cash +$2.50", lx=-34, lanchor="rm", at=1.3, color="accent2")])),
        dict(show="Retained earnings fall by $7.50 too. Both sides drop by the *same* amount.",
             visual=dict(type="circles", gap_from=260, gap=-40, r_from=200, r=180, move=2.2,
                         values=("-$7.50", "-$7.50"))),
        dict(show="And the balance sheet *balances.* Every single time.",
             visual=dict(type="signature", lock_word="balances.")),
    ],
)

if __name__ == "__main__":
    check()
    import json
    stills = None
    if "--stills" in sys.argv:
        stills = json.loads(sys.argv[sys.argv.index("--stills") + 1])
    music = None
    if "--music" in sys.argv:
        f = sys.argv[sys.argv.index("--music") + 1]
        music = dict(file=f, id=pathlib.Path(f).stem, start=float(sys.argv[sys.argv.index("--music") + 2]))
    SCRIPT["music"] = music
    r = render(SCRIPT, stills=stills, only_stills="--only-stills" in sys.argv)
    print({k: (str(v) if not isinstance(v, (dict, list)) else v) for k, v in r.items() if k in ("final", "srt", "qc", "work", "outro_start", "total")})
