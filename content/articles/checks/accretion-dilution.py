"""Checks every number in content/articles/accretion-dilution.md. Run from the repo root."""
import os
import re

PATH = "content/articles/accretion-dilution.md"
close = lambda a, b, tol=1e-9: abs(a - b) < tol
text = open(PATH, encoding="utf-8").read()
flat = " ".join(text.split())


def has(*snippets):
    for s in snippets:
        assert " ".join(s.split()) in flat, s


from decimal import Decimal, ROUND_HALF_UP


def pct(x):
    """Percentage to one decimal, half rounded up, from the exact value (2.35% shows as 2.4%)."""
    d = (Decimal(repr(round(x * 100, 9)))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return ("+" if d > 0 else "") + f"{d}%"

# Inputs ($m, m shares)
tax = 0.25
b_sh, b_px, b_ni, b_cash = 200, 40, 500, 1500
t_sh, t_px, t_ni = 40, 25, 80
prem, r_debt, r_cash = 0.30, 0.07, 0.04
b_eps, b_pe = b_ni / b_sh, b_px / (b_ni / b_sh)
assert close(b_eps, 2.5) and close(b_pe, 16)
t_mv, t_pe = t_sh * t_px, t_sh * t_px / t_ni
assert t_mv == 1000 and close(t_pe, 12.5)
offer = t_px * (1 + prem)
price = offer * t_sh
assert close(offer, 32.5) and close(price, 1300) and close(price / t_ni, 16.25)
assert b_cash >= price
has("200m shares at $40, net income $500m and $1,500m of cash", "EPS is $2.50 and P/E is 16x",
    "40m shares at $25, so a market value of $1,000m, and net income of $80m. P/E 12.5x",
    "$32.50 a share and an equity purchase price of $1,300m. Purchase P/E 16.25x")


def deal(stock_share, debt_share, cash_share, extra_pre_tax=0.0):
    new_sh = price * stock_share / b_px
    cost = (price * debt_share * r_debt + price * cash_share * r_cash) * (1 - tax)
    ni = b_ni + t_ni - cost - extra_pre_tax * (1 - tax)
    sh = b_sh + new_sh
    return new_sh, cost, ni, sh, ni / sh, ni / sh / b_eps - 1


cases = {
    "All stock": (1, 0, 0), "All debt": (0, 1, 0), "All cash": (0, 0, 1), "Half stock, half debt": (0.5, 0.5, 0),
}
for label, mix in cases.items():
    new_sh, cost, ni, sh, eps, chg = deal(*mix)
    m = re.search(r"^\| " + re.escape(label) + r" \|(.*)\|$", text, re.M)
    assert m, label
    cells = [c.strip() for c in m.group(1).split("|")]
    want = [f"{new_sh:g}", "0" if cost == 0 else f"{cost:.2f}", f"{ni:.2f}", f"{sh:g}", f"${eps:.2f}", pct(chg)]
    assert cells == want, (label, cells, want)
    # The shortcut: target earnings yield vs blended after-tax cost gives the same sign
    yld = t_ni / price
    blend = mix[0] / b_pe + mix[1] * r_debt * (1 - tax) + mix[2] * r_cash * (1 - tax)
    assert (yld > blend) == (chg > 0), label

# Prose numbers for each case
has("$1,300m / $40 = 32.5m, so there are 232.5m in total", "$500m + $80m = $580m",
    "$580m / 232.5m = $2.49, down 0.2%", "7% of $1,300m = $91m, or $68.25m after tax",
    "$500m + $80m - $68.25m = $511.75m", "EPS is $2.56, up 2.4%",
    "4% on $1,300m, which is $52m, or $39m after tax. Net income is $541m", "EPS is $2.71, up 8.2%")
assert close(price * r_debt, 91) and close(price * r_cash, 52) and close(52 * 0.75, 39)

# Shortcut percentages
yld = t_ni / price
assert f"{yld * 100:.2f}%" == "6.15%"
assert close(1 / b_pe, 0.0625) and close(r_debt * (1 - tax), 0.0525) and close(r_cash * (1 - tax), 0.03)
assert close(0.5 * 0.0625 + 0.5 * 0.0525, 0.0575)
has("$80m / $1,300m = 6.15%", "1 / 16 = 6.25%", "7% x (1 - 25%) = 5.25%", "4% x (1 - 25%) = 3.00%",
    "0.5 x 6.25% + 0.5 x 5.25% = 5.75%", "6.15% against 6.25%, dilutive", "6.15% against 5.25%, accretive")

# Maryland's question: buyer 15x, target bought at 10x, all stock
assert f"{1 / 15 * 100:.2f}%" == "6.67%" and close(1 / 10, 0.10) and 1 / 10 > 1 / 15
# Algebraic check with arbitrary numbers: 100 shares at $15 EPS $1 (15x); target NI 10 bought for 100 (10x)
eps0 = 1.0
eps1 = (100 + 10) / (100 + 100 / 15)
assert eps1 > eps0
has("The buyer's earnings yield is 6.67% and the target's is 10%")

# Worked example 3: amortization and breakeven synergies
_, _, ni_a, sh_a, eps_a, chg_a = deal(1, 0, 0, extra_pre_tax=20)
assert close(ni_a, 565) and close(sh_a, 232.5) and f"{eps_a:.2f}" == "2.43" and pct(chg_a) == "-2.8%"
need = b_eps * sh_a
assert close(need, 581.25)
gap = need - ni_a
assert close(gap, 16.25) and f"{gap / (1 - tax):.2f}" == "21.67" and round(gap / (1 - tax)) == 22
gap0 = need - (b_ni + t_ni)
assert close(gap0, 1.25) and f"{gap0 / (1 - tax):.1f}" == "1.7"
has("After tax that's $15m, so net income falls to $565m", "$565m / 232.5m = $2.43, now 2.8% dilutive",
    "net income of $581.25m", "$16.25m more than $565m", "$16.25m / 0.75 = $21.67m", "about $22m a year",
    "the gap is $1.25m after tax, about $1.7m before")

# Spoken answer: about 35 seconds at 150 words a minute
quote = " ".join(l[1:].strip() for l in text.splitlines() if l.startswith(">"))
n_spoken = len(quote.split())
secs = n_spoken / 150 * 60
assert 80 <= n_spoken <= 95, n_spoken
assert 32 <= secs <= 38, secs
has(f"That's {n_spoken} words, about {round(secs)} seconds")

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
assert re.search(r"^guide: dcf$", fm, re.M)
body = text.split("---", 2)[2]
words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= words <= 2000, words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"accretion-dilution: OK ({words} words, spoken answer {n_spoken} words ~{secs:.0f}s, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)}, {len(re.findall(r'/questions/', text))} question links)")
