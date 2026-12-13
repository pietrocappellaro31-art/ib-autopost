"""G4 collab plan: validates docs/growth/collabs.json and writes docs/growth/collabs.md.

Checks: 20 creators, unique ids; every source id exists in collabs-sources.csv; every number in an audience or
background line appears in the text of that creator's own sources (no invented figures); scores are 1 to 3 and the
rank is computed here; every DM is a draft with a [slot] Pietro must fill (so it cannot be sent as written), carries
no link, stays short, never presents Pietro as a banker, and has no em or en dashes or stock AI phrases; our follower
count matches docs/daily/performance.json.
Run: python3 docs/growth/collabs_check.py > docs/growth/collabs-numbers.txt
"""
import csv
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
out = []
errors = []


def say(s=""):
    out.append(s)


def need(ok, label):
    say(f"{'OK ' if ok else 'BAD'} {label}")
    if not ok:
        errors.append(label)


data = json.load(open(os.path.join(HERE, "collabs.json")))
sources = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "collabs-sources.csv")))}
creators = data["creators"]

say("G4 collab plan checks (collabs.json, sources opened 13 Dec 2026)")
say()

# Structure
need(len(creators) == 20, f"20 creators (found {len(creators)})")
ids = [c["id"] for c in creators]
need(len(set(ids)) == len(ids), "creator ids unique")
for c in creators:
    for sid in c["source_ids"]:
        need(sid in sources, f"{c['id']}: source {sid} listed in collabs-sources.csv")
for row in data["left_out"]:
    for sid in row["source_ids"]:
        need(sid in sources, f"left out {row['name']}: source {sid} listed")
used = {s for c in creators for s in c["source_ids"]} | {s for r in data["left_out"] for s in r["source_ids"]}
need(used == set(sources), f"every source in the csv is used ({len(sources)} sources)")

# Numbers only from the creator's own sources
say()
say("Figures traced to sources")
num_re = re.compile(r"\d[\d,\.]*\d|\d")
for c in creators:
    text = " ".join(" ".join(sources[s].values()) for s in c["source_ids"])
    for field in ("audience", "background"):
        for n in num_re.findall(c[field]):
            n = n.rstrip(".,")
            need(n in text, f"{c['id']} {field}: '{n}' appears in its sources")

# Our own follower count
perf = json.load(open(os.path.join(ROOT, "docs", "daily", "performance.json")))
fol = perf["followers_by_day_et"].get(data["our_followers"]["date"])
need(fol == data["our_followers"]["value"], f"our followers on {data['our_followers']['date']}: json {fol}, plan {data['our_followers']['value']}")

# Scores and rank
say()
for c in creators:
    s = c["scores"]
    need(all(s[k] in (1, 2, 3) for k in ("audience", "format", "odds")), f"{c['id']}: scores 1 to 3")
    c["total"] = s["audience"] + s["format"] + s["odds"]
ranked = sorted(creators, key=lambda c: (-c["total"], -c["scores"]["odds"], -c["scores"]["audience"], c["id"]))
for i, c in enumerate(ranked, 1):
    c["rank"] = i
tiers = {t: sum(1 for c in creators if c["tier"] == t) for t in "ABC"}
say(f"tiers: A {tiers['A']}, B {tiers['B']}, C {tiers['C']}")

# DM drafts
say()
say("DM drafts")
banned = ["delve", "leverage", "synergy", "game-changer", "game changer", "excited to", "hope this finds",
          "reach out", "unlock", "elevate", "seamless", "dive into", "quick question", "circle back",
          "touch base", "just bumping", "amazing", "incredible", "love your content"]
banker = re.compile(r"\b(i('| a)m|as) an? (investment )?banker|\bmy (time|years) (at|in) (the )?(bank|ib\b)|"
                    r"\bwhen i worked at\b", re.I)
lengths = []
for c in creators:
    dm = c["dm"]
    if dm.startswith("HOLD"):
        need("[" in dm, f"{c['id']}: held, no DM (slot present)")
        continue
    n = len(dm)
    lengths.append(n)
    c["chars"] = n
    lines = dm.split("\n")
    need("[" in dm and "]" in dm, f"{c['id']}: has a [slot] to fill before sending")
    need(len(lines) == 4, f"{c['id']}: four lines (watched, idea, what they get, what we need)")
    need(n <= 600, f"{c['id']}: {n} characters (max 600)")
    need("http" not in dm and "www." not in dm, f"{c['id']}: no link in message one")
    need(not banker.search(dm), f"{c['id']}: Pietro not presented as a banker")
    low = dm.lower()
    need(not any(b in low for b in banned), f"{c['id']}: no stock phrases")
    need(lines[-1].rstrip().endswith("?"), f"{c['id']}: ends on one question")
say(f"DM length: shortest {min(lengths)}, longest {max(lengths)}, mean {sum(lengths) / len(lengths):.0f} characters")

# Dashes anywhere
raw = open(os.path.join(HERE, "collabs.json")).read() + open(os.path.join(HERE, "collabs-sources.csv")).read()
need("\u2014" not in raw and "\u2013" not in raw, "no em or en dashes in collabs.json or sources")

# ---------- render collabs.md ----------
FU4 = ("{first}, one new thing since my last message: {new_lc}. No pressure either way.")
FU10 = ("{first}, I'll leave this here and won't chase again. If the timing is ever right, the offer stands.")


def first_name(c):
    dm = c["dm"]
    m = re.match(r"(?:Hi )?([A-Z][a-z]+(?: Rae)?)", dm)
    return m.group(1) if m else c["name"].split()[0]


md = []
w = md.append
w("# G4: collab plan, 20 creators (Growth research, 13 Dec 2026)")
w("")
w("Drafts only: nothing here has been sent, and no one has been contacted. Generated by `collabs_check.py` from")
w("`collabs.json`; every background and audience line is as stated by a page opened in this run (`collabs-sources.csv`),")
w("and the script checks that each figure appears in that creator's own sources (output `collabs-numbers.txt`).")
w("Audience figures are the sources' figures on their dates, some years old: treat them as order of size, not today's count.")
w("Handles marked \"confirm in the app\" were not given by any source: Pietro checks them on Instagram before anything else.")
w("")
w("## Why collabs, and what we bring")
w("")
w("- **The mechanic.** A Collab post appears on every collaborator's grid and is shown to the followers of all of them once")
w("  the invite is accepted; likes, comments and shares are combined; Reels qualify; no minimum follower count (Buffer, Jul")
w("  2025, S18). It is the one way to reach another audience without paying, which matters while reach sits at 1,000 to")
w(f"  2,000 and we have {data['our_followers']['value']} followers ({data['our_followers']['date']}).")
w("- **Our offer has to be the work.** We are small and Pietro is not a banker, so every pitch offers a finished, animated,")
w("  number-checked piece that we make at our cost, and asks for little: a question, a short clip, or just an OK.")
w("- **What we never offer:** joint products, claims about anyone's employer, or anything that presents Pietro as a banker.")
w("")
w("## How to run it (Pietro, by hand)")
w("")
w("1. **Weeks of 14 and 21 Dec: warm up, no DMs.** For the Tier A creators on Instagram or TikTok, comment for real on two")
w("   or three recent posts each; for the newsletters and the podcast, read or listen and reply once. The ig-dm rule: a pitch")
w("   to someone who has never seen your name is cold, and cold rarely gets a reply.")
w("2. **From 28 Dec: pitch Tier A in rank order, at most three new pitches a week.** Fill both [slots] in the first line with a")
w("   post you actually watched and one thing you actually noticed. Never send a draft with a slot left in it.")
w("3. **Follow-ups: two, then stop.** Day +4 with something new (each creator's \"new thing\" below), day +10 to close the")
w("   loop. No third message.")
w("4. **When someone says yes:** their clip or quote needs their written OK (a DM counts; save it in `docs/rights/`), the")
w("   content-compliance gate runs as for any Reel, and the post goes out as a Collab from our account. Which daily slot")
w("   it takes (a main slot, the 21:00 hook trial, or an extra post) is Pietro's call; this plan does not change the schedule.")
w("5. **Measure it:** note each Collab's reach against our median Reel and the follower count the day before and two days")
w("   after (`followers_by_day_et` in performance.json). Tier B and C pitches wait until two Collabs are live to point at.")
w("6. **Current employees:** banks discourage day-in-the-life content (eFinancialCareers, S1). Keep every collab with")
w("   someone still employed in finance on generic technicals, with no employer names or stories.")
w("")
w("## Ranked list")
w("")
w("Scores are our judgement, 1 to 3 each: audience overlap with IB interview candidates, how well their format complements")
w("ours, and the odds of a yes for a page our size. Rank = total, ties broken by odds then audience.")
w("")
w("| Rank | Creator | Tier | Where | Audience as stated (source date) | Aud. | Fmt | Odds | Total |")
w("|---|---|---|---|---|---|---|---|---|")
for c in ranked:
    s = c["scores"]
    w(f"| {c['rank']} | {c['name']} | {c['tier']} | {c['platforms']} | {c['audience']} | {s['audience']} | "
      f"{s['format']} | {s['odds']} | {c['total']} |")
w("")
w("Tier A: peers in finance careers, realistic now. Tier B: adjacent skills (Excel, accounting, consulting cases).")
w("Tier C: large or selling accounts, for later or for G6 (affiliate or paid routes).")
w("")
w("## Each creator: why, the idea, the draft")
w("")
for c in ranked:
    src = ", ".join(f"[{s}]({sources[s]['url']})" for s in c["source_ids"])
    w(f"### {c['rank']}. {c['name']} (tier {c['tier']}, total {c['total']})")
    w("")
    w(f"- **Handle:** {c['handle']}. **Contact:** {c['contact']}.")
    w(f"- **Who (as stated):** {c['background']}")
    w(f"- **Makes:** {c['content']}")
    w(f"- **Why them:** {c['why']}")
    w(f"- **Collab idea:** {c['idea']}")
    w(f"- **They get:** {c['gives']} **We need:** {c['needs']}")
    w(f"- **Watch out:** {c['caution']}")
    w(f"- **Sources:** {src}")
    w("")
    if c["dm"].startswith("HOLD"):
        w(f"**No DM.** {c['dm']}")
    else:
        w(f"**Draft DM ({c['chars']} characters with the slots unfilled):**")
        w("")
        w("```")
        w(c["dm"])
        w("```")
        new = c["fu4_new"].rstrip(".")
        new_lc = new[5:] if new.startswith("Send ") else new[0].lower() + new[1:]
        w("")
        w(f"- **Day +4, only with something new:** {new}. Draft: \"{FU4.format(first=first_name(c), new_lc='[' + new_lc + ']')}\"")
        w(f"- **Day +10, close the loop:** \"{FU10.format(first=first_name(c))}\"")
    w("")
w("## Considered and left out")
w("")
for r in data["left_out"]:
    src = ", ".join(f"[{s}]({sources[s]['url']})" for s in r["source_ids"])
    w(f"- **{r['name']}:** {r['why']} ({src})")
w("")
w("## Tracker (Pietro fills it in; nothing has been sent)")
w("")
w("| Rank | Creator | Warm-up comments (dates) | DM sent | +4 | +10 | Reply | Collab live | Reach | Followers before / +2 days |")
w("|---|---|---|---|---|---|---|---|---|---|")
for c in ranked:
    w(f"| {c['rank']} | {c['name']} | | | | | | | | |")
w("")
w("## What this run could not do")
w("")
w("- Open Instagram or TikTok profiles (login needed, refused from a cloud run), so handles marked \"confirm in the app\",")
w("  current follower counts and whether each account is still active are unchecked. Pietro confirms them while warming up.")
w("- See any creator's recent posts, which is why every DM opens on a slot for a post Pietro has watched himself.")
w("")
w("Sources: see `collabs-sources.csv` (S1 to S19), all opened 13 Dec 2026.")
w("")
md_text = "\n".join(md)
need("\u2014" not in md_text and "\u2013" not in md_text, "no em or en dashes in collabs.md")
need(not banker.search(md_text.replace("anything that presents Pietro as a banker", "")
                       .replace("Pietro is not a banker", "")), "collabs.md never presents Pietro as a banker")
open(os.path.join(HERE, "collabs.md"), "w").write(md_text)

say()
say("Ranked")
for c in ranked:
    say(f"{c['rank']:>2}. {c['name']} (tier {c['tier']}): {c['scores']['audience']}+{c['scores']['format']}+"
        f"{c['scores']['odds']} = {c['total']}")
say()
say(f"{len(errors)} errors")
print("\n".join(out))
if errors:
    raise SystemExit(1)
