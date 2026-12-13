"""Checks for docs/email/launch-emails.md (backlog N4, 13 Dec 2026).
Recomputes every worked number, then checks the rules on each email: exactly one link (the product's own page),
no em or en dashes, no banker claim, subject and preview present and short, only the listed fill-ins, and that each
product has an announce, a value email and both last-call versions.
Run: python3 docs/email/checks/2026-12-13-launch-emails.py"""
import re
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEXT = (ROOT / "docs/email/launch-emails.md").read_text()


def has(*phrases):
    for p in phrases:
        assert p in TEXT, f"missing in text: {p!r}"


# ---- 1.2 treasury stock method (millions) ----
price, basic, opts, strike = 40, 200, 20, 25
assert strike < price                      # in the money
proceeds = opts * strike
assert proceeds == 500
bought = proceeds / price
assert bought == 12.5
net_new = opts - bought
assert net_new == 7.5
diluted = basic + net_new
assert diluted == 207.5
eq_value = diluted * price                 # $m
assert eq_value == 8300
assert 50 > price                          # $50 strike options are out of the money, ignored
has("20 million x $25 = $500 million", "$500 million / $40 = 12.5 million", "20 - 12.5 = 7.5 million",
    "Diluted shares are 207.5 million", "207.5 million x $40 = $8.3 billion")

# ---- 3.2 paper LBO ----
ebitda0, mult = 100, 10
ev0 = ebitda0 * mult
debt0 = 600
eq0 = ev0 - debt0
assert ev0 == 1000 and eq0 == 400
ebitda5, paydown = 130, 300
debt5 = debt0 - paydown
assert debt5 == 300
ev5 = ebitda5 * mult
eq5 = ev5 - debt5
assert ev5 == 1300 and eq5 == 1000
mom = eq5 / eq0
assert mom == 2.5
irr = mom ** (1 / 5) - 1
assert round(irr * 100) == 20 and round(irr * 100, 1) == 20.1          # "about 20%"
gain = eq5 - eq0
growth_part = (ebitda5 - ebitda0) * mult
assert gain == 600 and growth_part == 300 and growth_part + paydown == gain
ev11 = ebitda5 * 11
eq11 = ev11 - debt5
mom11 = eq11 / eq0
irr11 = mom11 ** (1 / 5) - 1
assert ev11 == 1430 and eq11 == 1130 and isclose(mom11, 2.825)
assert round(mom11, 1) == 2.8 and round(irr11 * 100) == 23                # "about 2.8x", "about 23%"
assert eq11 - eq5 == 130 and ebitda5 * (11 - 10) == 130                    # one turn adds 130
has("EBITDA of 100 at 10x, so the price is 1,000", "600 of debt and 400 of", "1,300 - 300 = 1,000",
    "a 2.5x multiple of money, or an IRR of about 20%", "30 x 10 = 300", "Exit value is 1,430, equity gets 1,130",
    "about 2.8x, an IRR of about 23%", "added 130 of value, on top of the 600")

# ---- 4.2 resume bullet ----
before, after = 12, 7
cut = (before - after) / before
assert round(cut * 100) == 42
has("from 12% to 7%", "about 42% less waste")

# ---- 5.2 accretion / dilution ----
ni_b, sh_b, px = 200, 100, 40
eps_b = ni_b / sh_b
assert eps_b == 2.0 and px / eps_b == 20
ni_t = 50
paid = ni_t * 15
new_sh = paid / px
assert paid == 750 and new_sh == 18.75
eps_new = (ni_b + ni_t) / (sh_b + new_sh)
assert sh_b + new_sh == 118.75 and round(eps_new, 2) == 2.11
assert round((eps_new / eps_b - 1) * 100) == 5                             # "up about 5%"
paid25 = ni_t * 25
sh25 = paid25 / px
eps25 = (ni_b + ni_t) / (sh_b + sh25)
assert paid25 == 1250 and sh25 == 31.25 and round(eps25, 2) == 1.90 and eps25 < eps_b
has("earns 200, has 100 shares at $40", "$2.00 and its P/E is 20x", "pays 15x: 750", "18.75 new shares",
    "250 over 118.75 shares is about $2.11", "up about 5%", "price is 1,250", "issues 31.25 shares",
    "fall to about $1.90")

# ---- site placeholder prices add up to $143 ----
src = (ROOT / "site/content.py").read_text()
prices = dict(re.findall(r'slug="([a-z0-9-]+)".*?price="([^"]+)"', src))
singles = ["technical-interview-playbook", "behavioral-question-bank", "lbo-model", "resume-networking-pack",
           "technicals-crash-course"]
assert sum(int(prices[s].lstrip("$")) for s in singles) == 143
assert prices["all-access"] == "Price at launch"
has("$24", "$19", "$29", "$12", "$59", "add up to $143")

# ---- rules on each email ----
FILL = {"[[PRICE]]", "[[LAUNCH_PRICE]]", "[[DEADLINE]]", "[[COUNT]]", "[[SUM_OF_PRICES]]", "[[BUNDLE_SAVING]]"}
assert "—" not in TEXT and "–" not in TEXT, "em or en dash"
assert set(re.findall(r"\[\[[A-Z_]+\]\]", TEXT)) <= FILL
for bad in ("as a banker", "when I was a banker", "I worked in banking", "former banker", "ex-banker", "our bankers"):
    assert bad.lower() not in TEXT.lower(), bad

sections = re.split(r"\n## (\d)\. ", TEXT)[1:]
assert len(sections) == 12
slugs_by_n = {"1": "technical-interview-playbook", "2": "behavioral-question-bank", "3": "lbo-model",
              "4": "resume-networking-pack", "5": "technicals-crash-course", "6": "all-access"}
assert set(slugs_by_n.values()) == set(prices)
n_emails = 0
for n, body in zip(sections[0::2], sections[1::2]):
    page = f"https://ib-interviews.pages.dev/products/{slugs_by_n[n]}/"
    emails = re.split(r"\n### ", body)[1:]
    kinds = [e.split("\n", 1)[0] for e in emails]
    assert kinds == [f"{n}.1 Announce (Wednesday)", f"{n}.2 Value (Friday)",
                     f"{n}.3 Last call, version A (only with a real deadline)", f"{n}.3 Last call, version B (no deadline)"], kinds
    for e in emails:
        n_emails += 1
        subj = re.search(r"\*\*Subject:\*\* (.+)", e).group(1)
        prev = re.search(r"\*\*Preview:\*\* (.+)", e).group(1)
        assert len(subj.replace("[[DEADLINE]]", "Tuesday 10 Feb")) <= 60, subj
        assert len(prev) <= 90, prev
        msg = e[e.index("Hi {{"):].rstrip().removesuffix("---").rstrip()
        links = re.findall(r"https?://\S+", msg)
        assert links == [page], (subj, links)                               # one call to action, the right page
        assert msg.rstrip().endswith("Investment Banking Interviews"), subj
        words = len(re.findall(r"[A-Za-z0-9$%']+", msg))
        assert 55 <= words <= 300, (subj, words)
        if "version A" in e.split("\n", 1)[0]:
            assert "[[DEADLINE]]" in msg and "[[LAUNCH_PRICE]]" in msg
        if "version B" in e.split("\n", 1)[0]:
            assert "[[DEADLINE]]" not in e and "[[LAUNCH_PRICE]]" not in e
            for urgent in ("last chance", "hurry", "ends soon", "don't miss", "only a few", "limited"):
                assert urgent not in msg.lower(), (subj, urgent)
assert n_emails == 24
print(f"all checks pass: {n_emails} emails (6 products x announce, value, last call A and B), numbers recomputed")
