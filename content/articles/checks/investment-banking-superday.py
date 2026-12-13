"""Checks every number in content/articles/investment-banking-superday.md. Run from the repo root."""
import re

TAX = 0.25
close = lambda a, b: abs(a - b) < 1e-9

# Prep plan: 10 days x 2 hours, split 40/30/20/10
hours = 10 * 2
split = {"technicals": 0.40, "stories": 0.30, "firm": 0.20, "mocks": 0.10}
alloc = {k: hours * v for k, v in split.items()}
assert hours == 20 and close(sum(split.values()), 1.0)
assert alloc == {"technicals": 8, "stories": 6, "firm": 4, "mocks": 2}
assert sum(alloc.values()) == 20

# Depreciation +10 at 25%
dep = 10
ni_dep = -dep * (1 - TAX)
assert close(ni_dep, -7.5) and close(dep * TAX, 2.5)
cash_dep = ni_dep + dep
assert close(cash_dep, 2.5)
assets_dep = cash_dep - dep
assert close(assets_dep, -7.5) and close(assets_dep, ni_dep)

# Stack $100 of debt at 10% in the same year
debt, rate = 100, 0.10
interest = debt * rate
assert close(interest, 10)
ni_int = -interest * (1 - TAX)
assert close(ni_int, -7.5)
ni = ni_dep + ni_int
assert close(ni, -15)
cash = ni + dep + debt
assert close(cash, 95)
assets = cash - dep
liab, equity = debt, ni
assert close(assets, 85) and close(liab + equity, 85)

# Words per minute: 100 words in 40 seconds
wpm = 100 / 40 * 60
assert close(wpm, 150)
for secs, words in [(90, 225), (60, 150), (120, 300)]:
    assert close(wpm * secs / 60, words)
# 400-word draft at 150 wpm
assert close(400 / wpm * 60, 160)

# Article shape: front matter limits, word count, no em/en dashes, FAQ count
text = open("content/articles/investment-banking-superday.md", encoding="utf-8").read()
fm = text.split("---")[1]
title = re.search(r'title: "(.*)"', fm).group(1)
desc = re.search(r'description: "(.*)"', fm).group(1)
assert len(title) < 60, len(title)
assert len(desc) < 155, len(desc)
body = text.split("---", 2)[2]
words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= words <= 2000, words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"investment-banking-superday: OK ({words} words, {n_faq} FAQs, title {len(title)}, description {len(desc)})")
