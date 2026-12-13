"""Checks every number in content/articles/walk-me-through-a-dcf.md. Run from the repo root."""
import os
import re

PATH = "content/articles/walk-me-through-a-dcf.md"
close = lambda a, b, tol=1e-9: abs(a - b) < tol
text = open(PATH, encoding="utf-8").read()

# Worked example ($m): unlevered free cash flow
tax = 0.25
ebit = [200, 220, 240, 260, 280]
da = [40, 44, 48, 52, 56]
capex = [60, 64, 68, 72, 76]
d_nwc = [10] * 5
taxes = [e * tax for e in ebit]
assert taxes == [50, 55, 60, 65, 70]
ufcf = [e - t + d - c - n for e, t, d, c, n in zip(ebit, taxes, da, capex, d_nwc)]
assert ufcf == [120, 135, 150, 165, 180], ufcf

# WACC from CAPM (illustrative inputs)
rf, beta, erp = 0.04, 1.3, 0.05
ke = rf + beta * erp
assert close(ke, 0.105)
kd = 0.06 * (1 - tax)
assert close(kd, 0.045)
wacc = 0.75 * ke + 0.25 * kd
assert close(wacc, 0.09)

# Terminal value, perpetual growth
g = 0.025
assert close(ufcf[-1] * (1 + g), 184.5)
assert close(wacc - g, 0.065)
tv = ufcf[-1] * (1 + g) / (wacc - g)
assert round(tv) == 2838

# Present values (end-of-year discounting)
df = [1 / (1 + wacc) ** i for i in range(1, 6)]
pv = [f * d for f, d in zip(ufcf, df)]
assert [round(x) for x in pv] == [110, 114, 116, 117, 117], pv
assert round(sum(pv)) == 573
assert round(df[-1], 3) == 0.650
pv_tv = tv * df[-1]
assert round(pv_tv) == 1845
ev = sum(pv) + pv_tv
assert round(ev) == 2418
assert round(pv_tv / ev * 100) == 76

# Bridge to a share price
debt, cash, shares = 600, 100, 50
eq = ev - debt + cash
assert round(eq) == 1918
assert round(eq / shares, 2) == 38.36

# Implied exit multiple
ebitda5 = ebit[-1] + da[-1]
assert ebitda5 == 336
assert round(tv / ebitda5, 1) == 8.4


# Sensitivity table: value per share by WACC and growth
def price(w, gg):
    d = [1 / (1 + w) ** i for i in range(1, 6)]
    e = sum(f * x for f, x in zip(ufcf, d)) + ufcf[-1] * (1 + gg) / (w - gg) * d[-1]
    return round((e - debt + cash) / shares, 2)


table = {
    (0.08, 0.02): 43.45, (0.08, 0.025): 47.46, (0.08, 0.03): 52.27,
    (0.09, 0.02): 35.56, (0.09, 0.025): 38.36, (0.09, 0.03): 41.63,
    (0.10, 0.02): 29.66, (0.10, 0.025): 31.71, (0.10, 0.03): 34.05,
}
for (w, gg), v in table.items():
    assert price(w, gg) == v, (w, gg, price(w, gg))
    assert f"${v:.2f}" in text, v
assert round(47.46 / 31.71, 2) == 1.5  # "roughly half as much again"

# Spoken answer: word count and timing at 150 words a minute
quote = " ".join(l[1:].strip() for l in text.splitlines() if l.startswith(">"))
n_spoken = len(quote.split())
assert 140 <= n_spoken <= 160, n_spoken  # "about 150 words"
assert 0.9 < n_spoken / 150 < 1.1  # "about a minute"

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
print(f"walk-me-through-a-dcf: OK ({words} words, spoken answer {n_spoken} words, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)})")
