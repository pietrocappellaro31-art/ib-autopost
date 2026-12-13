"""Checks every number in content/articles/three-financial-statements.md. Run from the repo root."""
import os
import re

PATH = "content/articles/three-financial-statements.md"
close = lambda a, b, tol=1e-9: abs(a - b) < tol
text = open(PATH, encoding="utf-8").read()


def row(label, *vals):
    """The table row starting with `label` must carry exactly these cells."""
    m = re.search(r"^\| (?:\*\*)?" + re.escape(label) + r"(?:\*\*)? \|(.*)\|$", text, re.M)
    assert m, label
    cells = [c.strip().strip("*") for c in m.group(1).split("|")]
    assert all(v == int(v) for v in vals), vals
    want = [f"({abs(int(v)):,})" if v < 0 else f"{int(v):,}" for v in vals]
    assert cells == want, (label, cells, want)


# Worked example 1 ($m)
tax, rate = 0.25, 0.05
o = dict(cash=100, ar=50, inv=60, ppe=300, ap=40, debt=200, stock=150, re=120)
assert o["cash"] + o["ar"] + o["inv"] + o["ppe"] == 510
assert o["ap"] + o["debt"] + o["stock"] + o["re"] == 510

rev, cogs, sga, dep = 1000, 600, 200, 50
ebitda = rev - cogs - sga
ebit = ebitda - dep
interest = rate * o["debt"]
pretax = ebit - interest
taxes = tax * pretax
ni = pretax - taxes
assert (ebitda, ebit, interest, pretax, taxes, ni) == (200, 150, 10, 140, 35, 105)
row("Revenue", 1000); row("Cost of goods sold", -600); row("SG&A", -200); row("EBITDA", 200)
row("Depreciation", -50); row("EBIT", 150); row("Interest (5% of 200)", -10); row("Pre-tax income", 140)
row("Tax at 25%", -35); row("Net income", 105)

c = dict(ar=70, inv=75, ap=50)
d_ar, d_inv, d_ap = -(c["ar"] - o["ar"]), -(c["inv"] - o["inv"]), c["ap"] - o["ap"]
cfo = ni + dep + d_ar + d_inv + d_ap
capex, repaid, divs = 80, 20, 25
net = cfo - capex - repaid - divs
assert (d_ar, d_inv, d_ap, cfo, net) == (-20, -15, 10, 130, 5)
row("Add back depreciation", 50); row("Receivables up 50 to 70", -20); row("Inventory up 60 to 75", -15)
row("Payables up 40 to 50", 10); row("Cash from operations", 130); row("Capex", -80)
row("Debt repaid", -20); row("Dividends", -25); row("Net change in cash", 5)

cl = dict(cash=o["cash"] + net, ar=70, inv=75, ppe=o["ppe"] + capex - dep, ap=50,
          debt=o["debt"] - repaid, stock=150, re=o["re"] + ni - divs)
assets = cl["cash"] + cl["ar"] + cl["inv"] + cl["ppe"]
le = cl["ap"] + cl["debt"] + cl["stock"] + cl["re"]
assert assets == le == 580
for k, label in [("cash", "Cash"), ("ar", "Receivables"), ("inv", "Inventory"), ("ppe", "PP&E"), ("ap", "Payables"),
                 ("debt", "Debt"), ("stock", "Common stock"), ("re", "Retained earnings")]:
    row(label, o[k], cl[k])
row("Total assets", 510, 580); row("Total liabilities and equity", 510, 580)
assert ni + dep - cfo == 35 - 10  # working capital took 35, payables gave back 10
assert -(d_ar + d_inv) == 35
fcf = cfo - capex
assert fcf == 50 and repaid + divs + net == fcf
assert le + divs == 605  # dividend left in retained earnings

# Worked example 2: six changes, 25% tax. (dIS net income, dCash, dAssets, dLiab, dEquity)
dep_ni = -10 * (1 - tax)
cases = {
    "depreciation": (dep_ni, dep_ni + 10, (dep_ni + 10) - 10, 0, dep_ni),
    "inventory on credit": (0, -100 + 100, 100, 100, 0),
    "borrow": (0, 100, 100, 100, 0),
    "interest": (-5 * (1 - tax), -5 * (1 - tax), -5 * (1 - tax), 0, -5 * (1 - tax)),
    "write-down": (dep_ni, dep_ni + 10, (dep_ni + 10) - 10, 0, dep_ni),
    "dividend": (0, -20, -20, 0, -20),
}
for name, (dni, dcash, da, dl, de) in cases.items():
    assert close(da, dl + de), name
assert close(dep_ni, -7.5) and close(dep_ni + 10, 2.5) and close(rate * 100, 5) and close(-5 * 0.75, -3.75)
for s in ["Net income down $7.50", "cash up $2.50", "Cash up $2.50, PP&E down $10; retained earnings down $7.50",
          "Interest $5, net income down $3.75", "Cash down $3.75; retained earnings down $3.75",
          "Cash down $20; retained earnings down $20", "Cash up $100; debt up $100", "Inventory up $100; payables up $100",
          "assets fall $7.50 (cash up $2.50, PP&E down $10) and equity falls $7.50", "saves $2.50 of tax",
          "net income was 105 and cash rose by 5", "free cash flow was 50", "reads 605, exactly 25 too high"]:
    assert s in text, s
assert len(re.findall(r"^\| (Depreciation up|Buy \$100|Borrow|A year of|Write inventory|Pay a \$20)", text, re.M)) == 6

# Spoken answer: about 45 seconds at 150 words a minute
quote = " ".join(l[1:].strip() for l in text.splitlines() if l.startswith(">"))
n_spoken = len(quote.split())
assert 95 <= n_spoken <= 125, n_spoken
secs = n_spoken / 150 * 60
assert 38 <= secs <= 50, secs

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
assert re.search(r"^guide: statements$", fm, re.M)
body = text.split("---", 2)[2]
words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= words <= 2000, words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"three-financial-statements: OK ({words} words, spoken answer {n_spoken} words ~{secs:.0f}s, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)}, {len(re.findall(r'/questions/', text))} question links)")
