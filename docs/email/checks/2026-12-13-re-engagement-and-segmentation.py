"""Checks for docs/email/re-engagement-and-segmentation.md (backlog N5, 13 Dec 2026).
Recomputes the dates and weekdays, Kit's 60-day cold window, the worked example, and the rules on each email:
exactly one link in B1 and B2 and none in A, no em or en dashes, no banker claim, subject and preview present
and short, and the removal date the same in every place it appears.
Run: python3 docs/email/checks/2026-12-13-re-engagement-and-segmentation.py"""
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEXT = (ROOT / "docs/email/re-engagement-and-segmentation.md").read_text()
CAL = (ROOT / "docs/email/email-calendar.md").read_text()
CONTENT = (ROOT / "site/content.py").read_text()


def has(*phrases, src=TEXT):
    for p in phrases:
        assert p in src, f"missing: {p!r}"


# ---- dates and weekdays ----
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
a, b1, b2, launch_b, removal = date(2027, 1, 13), date(2027, 2, 17), date(2027, 2, 22), date(2027, 2, 24), date(2027, 3, 1)
welcome5 = date(2027, 1, 6)
assert WD[a.weekday()] == "Wed" and WD[b1.weekday()] == "Wed" and WD[b2.weekday()] == "Mon"
assert WD[launch_b.weekday()] == "Wed" and WD[removal.weekday()] == "Mon" and WD[welcome5.weekday()] == "Wed"
assert removal - b2 == timedelta(days=7)          # one week after the last email (Kit's suggestion)
assert launch_b - b1 == timedelta(days=7)         # removal without B2: a week after B1
has("Wed 13 Jan 2027", "Wed 17 Feb 2027", "Mon 22 Feb 2027", "Mon 22 Feb", "Wed 24 Feb", "Mon 1 Mar",
    "Monday 1 March", "on 1 March", "sent on 6 Jan")
# the calendar agrees
has("13 Jan: \"Reply with your interview date\" (N5)", "17 Feb: lesson", "re-engagement email to the inactive segment only (N5)",
    "**24 Feb: launch window B, announce**", "6 Jan: welcome 5, the 10-day checklist", src=CAL)

# ---- Kit's 60-day window for new subscribers ----
latest_cold_signup = b1 - timedelta(days=60)
assert latest_cold_signup == date(2026, 12, 19)
has("joined on or before 19 Dec 2026", "180 days", "60 days")

# ---- worked example (B1) ----
debt, cash = 100, 100
net_debt_change = debt - cash
assert net_debt_change == 0                      # EV = equity + net debt: unchanged
has("raises $100 of debt and keeps the cash", "Debt goes up by $100 and cash goes up by $100")
has("A company raises $100 of debt and keeps the cash. What happens to enterprise value?", src=CONTENT)

# ---- the emails ----
def section(start, end):
    i = TEXT.index(start)
    j = TEXT.index(end, i + 1)
    return TEXT[i:j]

emails = {
    "A": section("## Email A", "\n---"),
    "B1": section("## Email B1", "\n---"),
    "B2": section("## Email B2", "\n---"),
}
links = {k: re.findall(r"https?://\S+", v) for k, v in emails.items()}
assert links["A"] == [], links["A"]
assert links["B1"] == ["https://ib-interviews.pages.dev/"] and links["B2"] == ["https://ib-interviews.pages.dev/"]
for k, v in emails.items():
    subj = re.search(r"\*\*Subject:\*\* (.+)", v).group(1)
    prev = re.search(r"\*\*Preview:\*\* (.+)", v).group(1)
    assert len(subj) <= 50 and len(prev) <= 90, (k, len(subj), len(prev))
    assert v.rstrip().endswith("Investment Banking Interviews"), k
    assert "reply" not in v.split("**Preview:**")[1].lower() or k == "A", f"{k}: a second ask (reply)"

# ---- whole-file rules ----
assert "—" not in TEXT and "–" not in TEXT, "em or en dash"
low = TEXT.lower()
for bad in ["as a banker", "i'm a banker", "when i was a banker", "my time at", "former banker", "ex-banker", "i worked in banking"]:
    assert bad not in low, bad
for bad in ["hurry", "only a few", "act now", "don't miss"]:
    assert bad not in low, bad

print("all checks pass")
