"""G2 niche: checks every number used in docs/growth/niche.md.

Prices are as stated on each seller's own page, opened 13 Dec 2026 (sources in niche-sources.csv).
The script re-does each seller's own arithmetic (bundle savings, plan totals, per-hour rates), builds the
price ladder, and counts the title forms in the YouTube search samples (niche-titles.tsv).
Run: python3 docs/growth/niche_check.py > docs/growth/niche-numbers.txt
"""
import csv
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def say(s=""):
    out.append(s)


def check(label, got, stated, tol=0.5):
    ok = abs(got - stated) <= tol
    say(f"{'OK ' if ok else 'BAD'} {label}: computed {got:,.2f}, page states {stated:,.2f}")
    assert ok, label


say("G2 niche checks (prices as stated on the sellers' pages, opened 13 Dec 2026)")
say()
say("Sellers' own arithmetic")
# Breaking Into Wall Street (interview-guide-sign-up-options)
check("BIWS guide + networking toolkit, list total", 197 + 147, 344)
check("BIWS bundle saving", 344 - 244, 100)
check("BIWS bundle = guide + 47", 197 + 47, 244)
biws_platinum_values = [147, 197, 197, 297, 197, 97, 97, 197, 197, 197, 247, 247, 247, 247, 497]
check("BIWS Platinum: 15 course values summed", sum(biws_platinum_values), 3305)
assert len(biws_platinum_values) == 15
check("BIWS Platinum saving", 3305 - 497, 2808)
check("BIWS Platinum saving, % of value", 100 * (3305 - 497) / 3305, 85, tol=0.5)
# Peak Frameworks
check("Peak Frameworks IB course discount, % off 399", 100 * (399 - 297) / 399, 25, tol=0.6)
# Wall Street Oasis
check("WSO IB Master Program, 3 x 367 (instalments)", 3 * 367, 1101)
say(f"    instalment premium over the $997 one-off price: ${3 * 367 - 997} ({100 * (3 * 367 - 997) / 997:.1f}%)")
check("WSO Master Program '80% off' 4,878", 100 * (4878 - 997) / 4878, 80, tol=0.5)
check("WSO Academy 10-month plan total", 2000 + 600 * 10, 8000)
check("WSO Academy 24-month plan total", 1000 + 400 * 24, 10600)
check("WSO Academy upfront discount, $", 10600 - 7000, 3600)
check("WSO Academy upfront discount, %", 100 * 3600 / 10600, 34, tol=0.5)
check("WSO Academy 10-month discount, %", 100 * 2600 / 10600, 25, tol=0.6)
check("WSO Academy upfront + job-offer guarantee", 7000 + 4000, 11000)
# Leland marketplace coach
check("Leland coach package, 5 h x 232.75", 5 * 232.75, 1163.75, tol=0.01)
# PrepLounge
check("PrepLounge early-bird rise", 279 - 229, 50)
say(f"    PrepLounge IB Offer Program per coaching hour if the $279 bought only the 3 sessions: ${279 / 3:.2f}")
# Wall Street Prep coaching
wsp_rates = {"1-3 h": 400, "4-9 h": 350, "10-19 h": 340, "20+ h": 330}
say(f"    WSP coaching per hour: {', '.join(f'{k} ${v}' for k, v in wsp_rates.items())}; "
    f"4 h minimum bundle = ${4 * 350:,}; 20 h = ${20 * 330:,}")

say()
say("Price ladder (lowest stated price of each product, USD)")
ladder = [
    ("fe.training IB Interview Skills (about 1 h video)", 39),
    ("Wall Street Prep Red Book (1,000+ questions, student price)", 99),
    ("Breaking Into Wall Street IB Interview Guide", 197),
    ("BIWS guide + networking toolkit", 244),
    ("PrepLounge IB Offer Program (3 coaching sessions + 1 year)", 279),
    ("Peak Frameworks Investment Banking course", 297),
    ("BIWS Platinum (15 courses, 1 year)", 497),
    ("WSO Investment Banking Master Program", 997),
    ("Leland coach, 5 h package (one listed coach)", 1163.75),
    ("Wall Street Prep coaching, 4 h minimum bundle", 1400),
    ("Wall Street Mastermind coaching (M&I's stated average range, low end)", 5000),
    ("WSO Academy, upfront", 7000),
]
ladder.sort(key=lambda r: r[1])
for name, p in ladder:
    say(f"    ${p:>9,.2f}  {name}")
bands = Counter()
for _, p in ladder:
    if p < 100:
        bands["under $100"] += 1
    elif p < 300:
        bands["$100 to $299"] += 1
    elif p < 1000:
        bands["$300 to $999"] += 1
    else:
        bands["$1,000 and up (coaching, cohorts)"] += 1
say("    bands: " + "; ".join(f"{k} {v}" for k, v in bands.items()))
self_serve = [p for n, p in ladder if p < 1000]
say(f"    self-serve products (under $1,000): {len(self_serve)}, from ${min(self_serve):,.0f} to ${max(self_serve):,.0f}; "
    f"single interview guides/courses at $99 to $297")
say(f"    Wall Street Prep's own ladder: Red Book $99 to its 4 h coaching minimum ${4 * 350:,} = {4 * 350 / 99:.1f}x")
say(f"    PrepLounge is the low outlier for live help: 3 sessions in a $279 package")

say()
say("YouTube title samples (search results, not ranked by views; see niche-titles.tsv)")
with open(os.path.join(HERE, "niche-titles.tsv"), newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
by_query = {}
for r in rows:
    by_query.setdefault(r["query"], []).append(r)
for q, rs in by_query.items():
    c = Counter(r["form"] for r in rs)
    say(f"    query '{q}': {len(rs)} titles; " + "; ".join(f"{k} {v}" for k, v in c.most_common()))
    kinds = Counter(r["question_kind"] for r in rs if r["question_kind"])
    if kinds:
        say("      of the how-to-answer titles, question kind: " + "; ".join(f"{k} {v}" for k, v in kinds.most_common()))
say(f"    titles in total: {len(rows)}")

print("\n".join(out))
