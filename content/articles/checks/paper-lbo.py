"""Checks every number in content/articles/paper-lbo.md. Run from the repo root."""
import os
import re
from decimal import Decimal, ROUND_HALF_UP

PATH = "content/articles/paper-lbo.md"
close = lambda a, b, tol=1e-9: abs(a - b) < tol
text = open(PATH, encoding="utf-8").read()
flat = " ".join(text.split())


def has(*snippets):
    for s in snippets:
        assert " ".join(s.split()) in flat, s


def r1(x):
    """One decimal, half rounded up, from the exact value."""
    return str(Decimal(repr(round(x, 9))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def pct(x):
    return r1(x * 100) + "%"


def mult(x):
    return str(Decimal(repr(round(x, 9))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) + "x"


def run(lev=5.0, exit_mult=8.0, actual=False, ebitda0=100, entry=8.0, r=0.10, tax=0.25, step=10, da=20, yrs=5):
    """Paper LBO: D&A = capex, no working capital, so free cash flow = net income, all of it repays debt."""
    ev, debt0 = ebitda0 * entry, ebitda0 * lev
    eq, debt, rows = ev - debt0, debt0, []
    for y in range(1, yrs + 1):
        e = ebitda0 + step * y
        intr = (debt if actual else debt0) * r
        pti = e - da - intr
        ni = pti * (1 - tax)
        debt -= ni
        rows.append((y, e, da, intr, pti, ni, debt))
    exit_eq = (ebitda0 + step * yrs) * exit_mult - debt
    m = exit_eq / eq
    return dict(ev=ev, debt0=debt0, eq=eq, rows=rows, debt=debt, exit_ev=(ebitda0 + step * yrs) * exit_mult,
                exit_eq=exit_eq, fcf=sum(x[5] for x in rows), m=m, irr=m ** (1 / yrs) - 1)


# Worked example 1
b = run()
assert b["ev"] == 800 and b["debt0"] == 500 and b["eq"] == 300
has("$100m x 8.0 = $800m", "$100m x 5.0 = $500m", "$800m - $500m = $300m", "$500m x 10% = $50m a year",
    "$110m - $20m - $50m = $40m pre-tax", "$40m x 75% = $30m", "net income rises $7.5m a year")
for (y, e, da, intr, pti, ni, debt) in b["rows"]:
    want = f"| {y} | {e} | {da} | {intr:g} | {pti:g} | {ni:.1f} | {debt:.1f} |"
    assert want in text, want
nis = [x[5] for x in b["rows"]]
assert all(close(nis[i + 1] - nis[i], 7.5) for i in range(4))
assert close(b["fcf"], 225) and close(5 * nis[2], 225) and close(b["debt"], 275)
has("5 x $45m = $225m", "$500m - $225m = $275m", "$150m x 8.0 = $1,200m", "$1,200m - $275m = $925m",
    f"$925m / $300m = {mult(b['m'])}", f"IRR of {pct(b['irr'])}")
assert mult(b["m"]) == "3.08x" and pct(b["irr"]) == "25.3%"
# Gain attribution
gain = b["exit_eq"] - b["eq"]
growth, multiple, paydown = (150 - 100) * 8.0, (8.0 - 8.0) * 150, 500 - b["debt"]
assert close(gain, 625) and close(growth + multiple + paydown, gain) and growth == 400 and paydown == 225
has("$925m - $300m = $625m", "($150m - $100m) x 8.0 = $400m", "$400m + $0m + $225m = $625m")

# IRR anchors
for m, y in [(2.0, 3), (2.0, 5), (2.5, 5), (3.0, 3), (3.0, 5)]:
    row = f"| {m:.1f}x | {y} | {pct(m ** (1 / y) - 1)} |"
    assert row in text, row
assert b["m"] > 3.0 and abs(b["irr"] - (3.0 ** 0.2 - 1)) < 0.01
has("The exact figure is 25.3%")
# Straight-line interpolation understates (IRR is concave in the multiple)
lo, hi = 2.0 ** 0.2 - 1, 2.5 ** 0.2 - 1
assert (lo + hi) / 2 < 2.25 ** 0.2 - 1

# Worked example 2: sensitivity table
cases = {"Base: 5.0x debt, exit 8.0x": run(), "Exit at 7.0x": run(exit_mult=7.0),
         "Exit at 9.0x": run(exit_mult=9.0), "Debt 4.0x, exit 8.0x": run(lev=4.0)}
for label, c in cases.items():
    m = re.search(r"^\| " + re.escape(label) + r" \|(.*)\|$", text, re.M)
    assert m, label
    cells = [x.strip() for x in m.group(1).split("|")]
    want = [f"{c['eq']:g}", f"{c['debt']:,.1f}", f"{c['exit_eq']:,.1f}", mult(c["m"]), pct(c["irr"])]
    assert cells == want, (label, cells, want)
d_up = cases["Exit at 9.0x"]["irr"] - b["irr"]
d_dn = b["irr"] - cases["Exit at 7.0x"]["irr"]
assert close(cases["Exit at 9.0x"]["exit_eq"] - b["exit_eq"], 150) and 3.5 < d_up * 100 < 4.5 and 3.5 < d_dn * 100 < 4.5
has("One turn of exit multiple is worth $150m of equity and about 4 points of IRR")
l4 = cases["Debt 4.0x, exit 8.0x"]
assert close(l4["rows"][0][3], 40) and all(close(a[5] - x[5], 7.5) for a, x in zip(l4["rows"], b["rows"]))
assert close(l4["debt"], 137.5) and l4["irr"] < b["irr"]
has("interest falls to $40m, net income is $7.5m higher every year and debt at exit is only $137.5m",
    "from $300m to $400m", "the IRR drops from 25.3% to 21.6%")

# Worked example 3: maximum price for 20% over 5 years
req = 1.2 ** 5
assert f"{req:.2f}" == "2.49"
max_eq = b["exit_eq"] / req
assert round(max_eq) == 372 and round(b["exit_eq"] / 2.488) == 372 and f"{req:.3f}" == "2.488"
max_ev = max_eq + 500
assert round(max_ev) == 872 and r1(max_ev / 100) == "8.7"
# Check: paying the max gives exactly 20%
assert close((b["exit_eq"] / max_eq) ** 0.2 - 1, 0.20)
has("1.2 to the power of 5 = 2.488, call it 2.49x", "$925m / 2.488 = $372m", "$372m + $500m = $872m", "8.7x the $100m of EBITDA")

# Refinement: interest on each year's opening balance
a = run(actual=True)
ints = [round(x[3]) for x in a["rows"]]
assert ints == [50, 47, 43, 38, 32], ints
assert round(a["fcf"]) == 255 and round(a["debt"]) == 245 and round(a["exit_eq"]) == 955
assert f"{a['m']:.2f}x" == "3.18x" and pct(a["irr"]) == "26.1%"
has("interest falls from $50m to $47m, $43m, $38m and $32m", "about $255m", "about $245m", "about $955m",
    "That's 3.18x and 26.1%, against 3.08x and 25.3% on paper")

# Spoken answer: about 40 seconds at 150 words a minute
quote = " ".join(l[1:].strip() for l in text.splitlines() if l.startswith(">"))
n_spoken = len(quote.split())
secs = n_spoken / 150 * 60
assert 90 <= n_spoken <= 105, n_spoken
assert 36 <= secs <= 42, secs
has(f"That's {n_spoken} words, about {round(secs)} seconds", "like 2x in 5 years being about 15%")

# Checklist matches the article
has("Split the $625m gain", "Rerun the deal at 7.0x and 9.0x exit and at 4.0x debt", "Solve the 20% maximum-price")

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
print(f"paper-lbo: OK ({words} words, spoken answer {n_spoken} words ~{secs:.0f}s, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)}, {len(re.findall(r'/questions/', text))} question links)")
