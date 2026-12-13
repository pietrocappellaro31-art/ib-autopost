"""Checks every number in content/articles/enterprise-value-vs-equity-value.md. Run from the repo root."""
import os
import re

PATH = "content/articles/enterprise-value-vs-equity-value.md"
close = lambda a, b, tol=1e-9: abs(a - b) < tol
text = open(PATH, encoding="utf-8").read()

# Yale SOM example ($M) and the house analogy
assert 100 + 50 - 10 == 140
assert 500 - 300 == 200
# FINRA market cap example
assert 5_000_000 * 20 == 100_000_000

# Step 1: diluted shares by the treasury stock method (m)
price, basic, options, strike = 20, 100, 10, 10
proceeds = options * strike
assert proceeds == 100
bought_back = proceeds / price
assert bought_back == 5
diluted = basic + options - bought_back
assert diluted == 105
equity = diluted * price
assert equity == 2100
assert basic * price == 2000 and equity - basic * price == 100

# Step 2: the bridge ($m)
debt, pref, nci, cash, stake = 800, 100, 150, 250, 50
ev = equity + debt + pref + nci - cash - stake
assert ev == 2850
for s in ["2,100", "800", "100", "150", "(250)", "(50)", "2,850"]:
    assert s in text, s

# Step 3: multiples
ebitda, ni = 300, 105
assert close(ev / ebitda, 9.5)
eps = ni / diluted
assert close(eps, 1.0)
assert close(price / eps, 20.0)
assert close((ev - nci) / ebitda, 9.0)  # NCI left out
assert ev + stake == 2900 and round((ev + stake) / ebitda, 1) == 9.7  # stake not subtracted

# Two companies, same business, different debt
e_ebitda, da, tax, e_ev = 200, 40, 0.25, 2000
ebit = e_ebitda - da
assert ebit == 160
ni_a = ebit * (1 - tax)
interest_b = 800 * 0.06
assert interest_b == 48
ni_b = (ebit - interest_b) * (1 - tax)
assert ni_a == 120 and ni_b == 84
eq_a, eq_b = e_ev, e_ev - 800
assert eq_b == 1200
assert close(e_ev / e_ebitda, 10.0)
assert round(eq_a / ni_a, 1) == 16.7 and round(eq_b / ni_b, 1) == 14.3


# Five $200m moves: EV from equity, debt, cash (pref, NCI, stake fixed)
def ev_of(eq, d, c):
    return eq + d + pref + nci - c - stake


moves = [
    (2100, 800, 250, 2850),   # start
    (2300, 800, 450, 2850),   # issue stock, keep cash
    (2100, 1000, 450, 2850),  # borrow, keep cash
    (1900, 800, 50, 2850),    # buyback at $20
    (2100, 600, 50, 2850),    # repay debt from cash
    (2100, 800, 50, 3050),    # buy a business worth $200m
]
for eq, d, c, want in moves:
    assert ev_of(eq, d, c) == want, (eq, d, c)
retired = 200 / price
assert retired == 10
assert diluted - retired == 95
assert close(1900 / 95, 20.0)

# Traps
assert 0.20 * 100 == 20  # contingent liability
assert 60 + 0 - 90 == -30  # negative EV

# Spoken answer: about half a minute at 150 words a minute
quote = " ".join(l[1:].strip() for l in text.splitlines() if l.startswith(">"))
n_spoken = len(quote.split())
assert 60 <= n_spoken <= 95, n_spoken
assert 0.4 < n_spoken / 150 < 0.65, n_spoken / 150

# Every /questions/ link points at an existing question page; guide links are known pages
for slug in re.findall(r"\(/questions/([a-z0-9-]+)/\)", text):
    assert os.path.exists(f"content/questions/{slug}.json"), slug
for gd in re.findall(r"\(/guides/([a-z0-9-]+)/\)", text):
    assert gd in {"dcf", "three-statements", "why-ib"}, gd

# Article shape: front matter limits, word count, no em/en dashes, FAQ count
fm = text.split("---")[1]
title = re.search(r"^title: '(.*)'$", fm, re.M).group(1)
desc = re.search(r'^description: "(.*)"$', fm, re.M).group(1)
assert len(title) < 60, len(title)
assert len(desc) < 155, len(desc)
body = text.split("---", 2)[2]
words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= words <= 2000, words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"enterprise-value-vs-equity-value: OK ({words} words, spoken answer {n_spoken} words, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)})")
