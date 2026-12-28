"""Checks the numbers and links in the bank type and city guides (26 Dec 2026). Run from the repo root."""
import re
from datetime import date
from pathlib import Path

D = Path(__file__).resolve().parent.parent
R = D.parent.parent
near = lambda a, b, t=.006: abs(a - b) < t
SLUGS = ["bulge-bracket-vs-boutique-banks", "bulge-bracket-interviews", "elite-boutique-interviews", "middle-market-investment-banking-interviews", "london-vs-new-york-investment-banking",
         "investment-banking-in-new-york", "investment-banking-in-london", "investment-banking-paris-frankfurt-milan", "investment-banking-hong-kong-singapore"]
T = {s: (D / f"{s}.md").read_text() for s in SLUGS}


def has(slug, *words):
    for w in words:
        assert w in T[slug], (slug, w)


assert 1000 - 400 == 600
fees = dict(bonds=25.2, mergers=24.0, loans=17.3, shares=13.5)
tot = sum(fees.values())
assert near(tot, 80.0) and round(fees["mergers"] / tot * 100) == 30 and round((tot - fees["mergers"]) / tot * 100) == 70
assert 20 * 25 == 500 and near(500 * .05, 25) and 500 - 25 == 475 and 20 * (30 - 25) == 100
assert (2028 - 2026) * 12 + (6 - 12) == 18 and (2027 - 2026) * 12 + (6 - 9) == 9
assert 100 / 50 == 2 and near((100 + 20) / (50 + 8), 2.07) and 8 * 40 == 320 and 320 / 20 == 16
assert 600 - 400 == 200 and round(200 / 300 * 100) == 67 and 400 + 300 > 600
assert 40 * 10 == 400 and 36 * 10 == 360 and 36 * 9 == 324 and 400 - 324 == 76
wk = 110_000 / 52
assert near(wk, 2115, 1) and near(wk * 10, 21_150, 10)
span = lambda a, b: (date(*b) - date(*a)).days + 1
assert span((2026, 9, 7), (2026, 10, 11)) == 35 and span((2026, 10, 19), (2026, 11, 15)) == 28
assert span((2026, 9, 8), (2026, 10, 4)) == 27 and span((2026, 11, 2), (2026, 11, 8)) == 7
assert span((2026, 12, 1), (2027, 2, 1)) == 63
assert near(240 * 1.15, 276) and near(276 * .7, 193.2) and near(276 - 193.2, 82.8) and near(276 * .3, 82.8)
assert 30_000 / 12 == 2_500 and 2_500 * 6 == 15_000 and 24_000 / 12 == 2_000 and 2_000 * 6 == 12_000
assert 7800 / 780 == 10 and near(7800 / 7.8, 1000) and near(780 / 7.8, 100)
has("bulge-bracket-interviews", "$24.0 billion", "$475 million", "8.5%", "7.2%")
has("elite-boutique-interviews", "$2.07", "67 cents", "16 times")
has("middle-market-investment-banking-interviews", "$324 million", "$76 million")
has("investment-banking-in-london", "£82.8 million")
for s, t in T.items():
    assert "\u2014" not in t and "\u2013" not in t, s
    for p in re.findall(r"\]\(/questions/([a-z0-9-]+)/\)", t):
        assert (R / "content/questions" / f"{p}.json").exists(), (s, p)
    for p in re.findall(r"\]\(/guides/articles/([a-z0-9-]+)/\)", t):
        assert (D / f"{p}.md").exists(), (s, p)
print("bank and city guides ok")
