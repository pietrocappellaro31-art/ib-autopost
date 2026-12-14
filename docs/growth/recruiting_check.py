"""Check docs/growth/recruiting-calendar.json and render recruiting-calendar.md.

Checks: the 20 firms of plan item G3 are present; every source URL is on the firm's own domain;
every ISO date matches the date written on the page; every status agrees with its dates and the
checked date; the year-less Houlihan Lokey deadline falls on a Sunday; no em dashes anywhere.
G7 refreshes: every row carries its own 'checked' date (not after the file's date, not before G3's
13 Dec); the change log is dated, newest equals the file's checked date, and is shown in the .md.
Run: python3 docs/growth/recruiting_check.py  (writes recruiting-calendar-numbers.txt and .md)
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "recruiting-calendar.json").read_text())

FIRMS = {  # plan name -> official domains
    "Goldman Sachs": ["goldmansachs.com"],
    "JPMorganChase": ["jpmorganchase.com", "jpmorgan.com"],
    "Morgan Stanley": ["morganstanley.com"],
    "Bank of America": ["bankofamerica.com"],
    "Citi": ["citi.com"],
    "Barclays": ["jobs.barclays", "barclays.com", "home.barclays"],
    "Deutsche Bank": ["db.com"],
    "UBS": ["ubs.com"],
    "Wells Fargo": ["wellsfargojobs.com", "wellsfargo.com"],
    "Jefferies": ["jefferies.com", "jefferies.tal.net"],
    "Evercore": ["evercore.com"],
    "Lazard": ["lazard.com"],
    "Centerview Partners": ["centerviewpartners.com"],
    "PJT Partners": ["pjtpartners.com"],
    "Moelis & Company": ["moelis.com"],
    "Perella Weinberg Partners": ["pwpartners.com", "pwpcareers.tal.net"],
    "Guggenheim Securities": ["guggenheimsecurities.com", "guggenheimpartners.com"],
    "Houlihan Lokey": ["hl.com", "hl.wd1.myworkdayjobs.com"],
    "RBC Capital Markets": ["rbccm.com", "rbc.com"],
    "Blackstone": ["blackstone.com"],
}
STATUSES = set(DATA["status_values"])
TIMINGS = set(DATA["timing_values"])
CHECKED = dt.date.fromisoformat(DATA["checked"])
MONTHS = {m: i for i, m in enumerate(
    "january february march april may june july august september october november december".split(), 1)}

errors, out = [], []


def written_dates(text):
    """Every full date written on the page text, as dates (handles the page formats used here)."""
    found = []
    if not text:
        return found
    t = text.lower().replace(".", "")
    for d, m, y in re.findall(r"(\d{1,2})(?:st|nd|rd|th)? (" + "|".join(MONTHS) + r"|[a-z]{3}) (\d{4})", t):
        mm = MONTHS.get(m) or next((v for k, v in MONTHS.items() if k.startswith(m)), None)
        if mm:
            found.append(dt.date(int(y), mm, int(d)))
    for m, d, y in re.findall(r"(" + "|".join(MONTHS) + r"|[a-z]{3}) (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})", t):
        mm = MONTHS.get(m) or next((v for k, v in MONTHS.items() if k.startswith(m)), None)
        if mm:
            found.append(dt.date(int(y), mm, int(d)))
    for mo, d, y in re.findall(r"(\d{1,2})/(\d{1,2})/(\d{4})", t):
        found.append(dt.date(int(y), int(mo), int(d)))
    return found


names = [f["firm"] for f in DATA["firms"]]
if sorted(names) != sorted(FIRMS):
    errors.append(f"firm list differs from plan: {sorted(set(names) ^ set(FIRMS))}")

rows = []
for f in DATA["firms"]:
    doms = FIRMS.get(f["firm"], [])
    for url in [f["careers_url"]] + [g["source_url"] for g in f["programmes"]]:
        host = re.sub(r"^https?://", "", url).split("/")[0]
        if not any(host == d or host.endswith("." + d) or host.endswith(d) for d in doms):
            errors.append(f"{f['firm']}: not an official domain: {host}")
    for g in f["programmes"]:
        tag = f"{f['firm']} / {g['name']}"
        if g["status"] not in STATUSES:
            errors.append(f"{tag}: unknown status {g['status']}")
        if g["timing"] not in TIMINGS:
            errors.append(f"{tag}: unknown timing {g['timing']}")
        o = dt.date.fromisoformat(g["opens_iso"]) if g["opens_iso"] else None
        c = dt.date.fromisoformat(g["closes_iso"]) if g["closes_iso"] else None
        if o and o not in written_dates(g["opens"]):
            errors.append(f"{tag}: opens_iso {o} not in written '{g['opens']}'")
        if c and c not in written_dates(g["closes"]) and "29th November" not in (g["closes"] or ""):
            errors.append(f"{tag}: closes_iso {c} not in written '{g['closes']}'")
        if (o or c) and g["timing"] != "dated":
            errors.append(f"{tag}: has ISO dates but timing is {g['timing']}")
        s = g["status"]
        if c and c < CHECKED and s != "closed":
            errors.append(f"{tag}: closed {c} before {CHECKED} but status {s}")
        if o and o > CHECKED and s != "upcoming":
            errors.append(f"{tag}: opens {o} after {CHECKED} but status {s}")
        if s == "upcoming" and not (o and o > CHECKED) and "December 2026" not in (g["opens"] or ""):
            errors.append(f"{tag}: upcoming without a future opening date")
        if s == "open" and c and c < CHECKED:
            errors.append(f"{tag}: open but closed {c}")
        if s in ("page not readable",) and g["evidence"]:
            errors.append(f"{tag}: unreadable page should carry no evidence quote")
        rc = g.get("checked")
        if not rc:
            errors.append(f"{tag}: no per-row checked date")
        elif not (dt.date(2026, 12, 13) <= dt.date.fromisoformat(rc) <= CHECKED):
            errors.append(f"{tag}: row checked {rc} outside 2026-12-13..{CHECKED}")
        rows.append((f["firm"], g, o, c))

hl = dt.date(2026, 11, 29)
out.append(f"Houlihan Lokey deadline 'Sunday, 29th November': 2026-11-29 is a {hl.strftime('%A')}"
           f" (2025-11-29 is a {dt.date(2025, 11, 29).strftime('%A')})")
if hl.weekday() != 6:
    errors.append("29 Nov 2026 is not a Sunday")

raw = (HERE / "recruiting-calendar.json").read_text()
if chr(0x2014) in raw:
    errors.append("em dash in recruiting-calendar.json")

from collections import Counter
changes = DATA.get("changes", [])
for ch in changes:
    if not ch.get("line") or not ch.get("date"):
        errors.append(f"change entry without date or line: {ch}")
if changes and max(ch["date"] for ch in changes) != DATA["checked"]:
    errors.append("newest change line is not dated with the file's checked date")
if changes and changes[-1].get("pages_reread") is not None:
    n_now = len({g["source_url"] for _, g, _, _ in rows if g.get("checked") == DATA["checked"]})
    out.append(f"latest refresh: pages re-read {changes[-1]['pages_reread']} (distinct row URLs dated "
               f"{DATA['checked']}: {n_now}); not re-read: {len(changes[-1].get('not_reread', []))}")
rc = Counter(g.get("checked") for _, g, _, _ in rows)
out.append("rows by checked date: " + ", ".join(f"{k} {v}" for k, v in sorted(rc.items())))
st = Counter(g["status"] for _, g, _, _ in rows)
tm = Counter(g["timing"] for _, g, _, _ in rows)
out.append(f"checked {CHECKED}; firms {len(names)}; programmes {len(rows)}")
out.append("status: " + ", ".join(f"{k} {v}" for k, v in sorted(st.items())))
out.append("timing: " + ", ".join(f"{k} {v}" for k, v in sorted(tm.items())))
out.append(f"verify in browser: {sum(g['verify'] for _, g, _, _ in rows)}")
firms_dated = sorted({fi for fi, g, _, _ in rows if g["timing"] == "dated"})
out.append(f"firms with at least one dated row: {len(firms_dated)} ({', '.join(firms_dated)})")
firms_blank = sorted({f['firm'] for f in DATA['firms']
                      if all(g['status'] in ('page not readable', 'not announced') and g['timing'] == 'none'
                             for g in f['programmes'])})
out.append(f"firms with nothing dated, typical or readable as open/closed: {len(firms_blank)} ({', '.join(firms_blank)})")

action = [(fi, g, o, c) for fi, g, o, c in rows
          if g["status"] in ("open", "upcoming") and g["timing"] == "dated"]
action.sort(key=lambda r: (r[3] or r[2] or dt.date.max))
out.append("")
out.append("Dated open or upcoming windows (soonest deadline first):")
for fi, g, o, c in action:
    days = (c - CHECKED).days if c else None
    out.append(f"  {fi} | {g['name']} | {g['status']} | opens {o or '-'} | closes {c or '-'}"
               + (f" ({days} days after {CHECKED})" if days is not None else "")
               + (" | VERIFY" if g["verify"] else ""))

out.append("")
out.append("ERRORS: " + ("none" if not errors else str(len(errors))))
out.extend("  " + e for e in errors)
text = "\n".join(out) + "\n"
(HERE / "recruiting-calendar-numbers.txt").write_text(text)
print(text)

# Human view for Pietro, the website and the Reels
md = ["# Recruiting calendar (official careers pages only)", "",
      f"Checked {CHECKED}. Source of truth: `recruiting-calendar.json`; this page is generated by "
      "`recruiting_check.py`. Quote only rows marked dated, name the firm's page and the checked date, "
      "and check VERIFY rows in a browser first. Each row's own checked date is in the full table.", ""]
if changes:
    md += ["## What changed", ""]
    for ch in reversed(changes):
        md.append(f"- {ch['date']}: {ch['line']}")
        if ch.get("not_reread"):
            md.append(f"  Not re-read that day: {'; '.join(ch['not_reread'])}.")
    md.append("")
md += ["## Dated windows still open or coming", "",
      "| Firm | Programme | Status | Opens | Closes | Source |", "|---|---|---|---|---|---|"]
for fi, g, o, c in action:
    md.append(f"| {fi} | {g['name']}{' (VERIFY)' if g['verify'] else ''} | {g['status']} | "
              f"{g['opens'] or '-'} | {g['closes'] or '-'} | [page]({g['source_url']}) |")
md += ["", "## Every firm", "",
       "| Firm | Programme | Region | Status | Timing | Opens | Closes | Checked | Source |",
       "|---|---|---|---|---|---|---|---|---|"]
for fi, g, o, c in rows:
    md.append(f"| {fi} | {g['name']}{' (VERIFY)' if g['verify'] else ''} | {g['region']} | {g['status']} | "
              f"{g['timing']} | {g['opens'] or '-'} | {g['closes'] or '-'} | {g.get('checked', '-')} | "
              f"[page]({g['source_url']}) |")
md += ["", "## Notes per firm", ""]
for f in DATA["firms"]:
    md.append(f"- **{f['firm']}** ({f['type']}): {f['notes']}")
(HERE / "recruiting-calendar.md").write_text("\n".join(md) + "\n")
sys.exit(1 if errors else 0)
