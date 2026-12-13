"""G1: our own data. Every number in docs/growth/our-data.md comes from this script.

Run from the repo root:  python3 docs/growth/our_data.py
Reads docs/daily/performance.json (Graph API insights written by publish.py) and posts.json (slugs, slots, trial flags).
Per-Reel attributes that the API does not hold (voice, length, set, topic family) are copied below from
docs/daily/ig-reels.md and docs/daily/voice-ab-test.md, one line per Reel, so they can be checked by hand.
Writes docs/growth/our-data-numbers.txt, docs/growth/our-data-table.csv and the PNG charts in docs/growth/charts/.
"""
import csv
import json
import os
import re
import statistics as st

from scipy import stats
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "docs", "growth")
CHARTS = os.path.join(OUT, "charts")
os.makedirs(CHARTS, exist_ok=True)

perf = json.load(open(os.path.join(ROOT, "docs/daily/performance.json")))
posts = json.load(open(os.path.join(ROOT, "posts.json")))["posts"]
by_id = {str(p.get("published_id")): p for p in posts if p.get("published_id")}

# slug: (voice, length s, set, topic family). Source: docs/daily/ig-reels.md rows (length cell, voice cell, set named in
# the title cell) and docs/daily/voice-ab-test.md (voice per slot). Trials keep their source Reel's voice and set.
ATTR = {
    "w3-stacked-discount": ("EMMA", 40.2, "home desk", "everyday maths"),
    "w3-ipo-pop": ("EMMA", 44.3, "deal room", "capital markets"),
    "w3-deal-premium": ("EMMA", 42.4, "trading floor", "M&A"),
    "w3-perpetuity": ("EMMA", 43.3, "vault", "valuation"),
    "w5-exchange-ratio": ("EMMA", 43.3, "trading floor", "M&A"),
    "w5-ni-ebitda": ("HEART", 43.4, "deal room", "accounting and tax"),
    "w3-perpetuity-hk1": ("EMMA", 42.7, "vault", "valuation"),
    "w6-capex-value": ("HEART", 39.0, "factory", "valuation"),
    "w6-lbo-price": ("EMMA", 38.6, "vault", "LBO and debt"),
    "w3-ipo-pop-hk1": ("EMMA", 44.7, "deal room", "capital markets"),
    "w5-ni-ebitda-hk1": ("HEART", 44.9, "deal room", "accounting and tax"),
    "w6-ev-raise": ("HEART", 45.1, "vault", "valuation"),
    "w6-comps-deals": ("EMMA", 41.2, "deal room", "valuation"),
    "w6-lbo-price-hk1": ("EMMA", 35.3, "vault", "LBO and debt"),
    "w7-pre-post": ("HEART", 40.5, "deal room", "startups and VC"),
    "w7-covenant": ("EMMA", 40.3, "factory", "LBO and debt"),
    "w7-cost-sales": ("EMMA", 35.1, "deal room", "valuation"),
    "w7-convertible": ("HEART", 40.0, "vault", "LBO and debt"),
    "w3-perpetuity-hk2": ("EMMA", 43.0, "vault", "valuation"),
    "w7-who-gets-paid": ("HEART", 39.9, "trading floor", "LBO and debt"),
    "w7-liq-pref": ("EMMA", 38.8, "factory", "startups and VC"),
    "w6-ev-raise-hk1": ("HEART", 46.2, "vault", "valuation"),
    "w7-pik-note": ("EMMA", 41.4, "vault", "LBO and debt"),
    "w7-nol-tax": ("HEART", 44.9, "deal room", "accounting and tax"),
    "w7-pre-post-hk1": ("HEART", 43.8, "deal room", "startups and VC"),
    "w8-stock-pay": ("HEART", 43.6, "trading floor", "accounting and tax"),
    "w8-option-pool": ("EMMA", 38.4, "factory", "startups and VC"),
    "trial-pov-loss-value": ("HEART", 43.3, "interview room (POV)", "valuation"),
    "w3-real-return-hk1": ("EMMA", 42.8, "interview room", "everyday maths"),
}
# Hook trial -> source Reel (docs/daily/hook-trials.md)
HK_SOURCE = {
    "w3-perpetuity-hk1": "w3-perpetuity", "w3-ipo-pop-hk1": "w3-ipo-pop", "w5-ni-ebitda-hk1": "w5-ni-ebitda",
    "w6-lbo-price-hk1": "w6-lbo-price", "w3-perpetuity-hk2": "w3-perpetuity", "w6-ev-raise-hk1": "w6-ev-raise",
    "w7-pre-post-hk1": "w7-pre-post",
}
DUPLICATE_ID = "18119697203600199"  # second copy of Superday #4 (5 Dec 18:06 ET), not in posts.json
STALL = 300  # reach under this after 24 h = stalled with the first test audience
MATURE_H = 24

lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    lines.append(s)
    print(s)


def med(xs):
    return st.median(xs) if xs else float("nan")


def time_band(hhmm):
    h, m = map(int, hhmm.split(":"))
    t = h + m / 60
    if t < 13:
        return "12:30"
    if t < 17:
        return "15:30"
    if t < 20:
        return "18:00"
    if t < 23:
        return "21:00-22:30"
    return "23:28-23:51 (late 6 Dec)"


def hook_text(caption):
    first = caption.split("\n")[0]
    first = re.sub(r"^Superday in 40s #\d+:\s*", "", first)
    return first


def hook_form(h):
    q = h.split("?")[0] if "?" in h else h
    last_q = h.rstrip().split(".")[-1]
    if re.search(r"\bor\b", last_q) or re.search(r"\bor\b", q.split(".")[-1]):
        return "two-answer choice (X or Y?)"
    if re.search(r"\b(Why|How)\?", h):
        return "paradox + Why?/How?"
    if "applications are open" in h:
        return "news first"
    return "other question"


rows = []
for m in perf["media"]:
    p = by_id.get(m["id"])
    slug = p["id"].split("-", 1)[1] if p else ("w6-lbo-price (duplicate)" if m["id"] == DUPLICATE_ID else "?")
    r = dict(m)
    r["slug"] = slug
    r["kind"] = m["kind"]
    r["time"] = m["posted_et"].split()[-1]
    r["band"] = time_band(r["time"])
    r["trial"] = bool(p.get("trial")) if p else False
    r["slot"] = p.get("slot") if p else "B"
    r["organic_comments"] = max(0, m.get("comments", 0) - (1 if (p and p.get("first_comment_id")) or m["kind"] == "reel" else 0))
    if m["kind"] == "reel":
        key = slug.replace(" (duplicate)", "")
        v, ln, st_, fam = ATTR[key]
        r.update(voice=v, length=ln, set=st_, family=fam)
        r["hook"] = hook_text(m["caption"])
        r["hook_words"] = len(r["hook"].split())
        r["hook_form"] = hook_form(r["hook"])
        r["watch_s"] = m["ig_reels_avg_watch_time"] / 1000
        r["watch_pct"] = r["watch_s"] / ln
        r["mature"] = m["hours_live"] >= MATURE_H
        r["stalled"] = m["reach"] < STALL
    rows.append(r)

reels = [r for r in rows if r["kind"] == "reel"]
mature = [r for r in reels if r["mature"]]
young = [r for r in reels if not r["mature"]]
cars = [r for r in rows if r["kind"] == "carousel_album"]
brk = [r for r in mature if not r["stalled"]]
stl = [r for r in mature if r["stalled"]]

say("DATA:", len(perf["media"]), "media in performance.json, updated", perf["updated_utc"])
say("Reels", len(reels), "(mature >=24h:", len(mature), "; younger:", len(young), ") carousels", len(cars))
say("Reels in posts.json but missing from performance.json:",
    [p["id"] for p in posts if p.get("type") == "reel" and p.get("published_id")
     and p["published_id"] not in {m["id"] for m in perf["media"]} and p["scheduled_utc"] >= "2026-11-30"
     and p["scheduled_utc"] < "2026-12-12"])

# 1. Two-level distribution
say("\n1. REACH DISTRIBUTION (mature Reels)")
say("stalled (<%d):" % STALL, len(stl), "of", len(mature), "= %.0f%%" % (100 * len(stl) / len(mature)))
say("stalled reach: min %d median %d max %d" % (min(r["reach"] for r in stl), med([r["reach"] for r in stl]), max(r["reach"] for r in stl)))
say("broke out reach: min %d median %d max %d" % (min(r["reach"] for r in brk), med([r["reach"] for r in brk]), max(r["reach"] for r in brk)))
gap = [r["reach"] for r in mature if 300 <= r["reach"] < 1000]
say("Reels with reach between 300 and 999 after 24h:", len(gap))
say("max reach of any Reel:", max(r["reach"] for r in reels))
say("views per reach, broke out: median %.2f" % med([r["views"] / r["reach"] for r in brk]))
say("followers %s" % perf["followers_by_day_et"])

# 2. Time band
say("\n2. POSTING TIME (mature Reels)")
bands = ["12:30", "15:30", "18:00", "21:00-22:30", "23:28-23:51 (late 6 Dec)"]
band_rows = []
for b in bands:
    g = [r for r in mature if r["band"] == b]
    if not g:
        continue
    s = sum(r["stalled"] for r in g)
    band_rows.append((b, len(g), s, med([r["reach"] for r in g])))
    say("%-26s n=%d stalled=%d (%.0f%%) median reach %d" % (b, len(g), s, 100 * s / len(g), med([r["reach"] for r in g])))
a = [r for r in mature if r["band"] == "12:30"]
o = [r for r in mature if r["band"] != "12:30"]
tab = [[sum(r["stalled"] for r in a), sum(not r["stalled"] for r in a)],
       [sum(r["stalled"] for r in o), sum(not r["stalled"] for r in o)]]
say("12:30 vs other times, stalled/broke out:", tab, "Fisher exact p = %.3f" % stats.fisher_exact(tab)[1])
a_nt = [r for r in a if not r["trial"]]
o_nt = [r for r in o if not r["trial"]]
tab2 = [[sum(r["stalled"] for r in a_nt), sum(not r["stalled"] for r in a_nt)],
        [sum(r["stalled"] for r in o_nt), sum(not r["stalled"] for r in o_nt)]]
say("same, main (non-trial) Reels only:", tab2, "Fisher p = %.3f" % stats.fisher_exact(tab2)[1])
say("12:30 Reels younger than 24h (not counted):", [(r["slug"], r["reach"], r["hours_live"]) for r in young if r["band"] == "12:30"])

# 3. Watch time
say("\n3. AVERAGE WATCH TIME")
say("stalled: median %.1f s (range %.1f-%.1f)" % (med([r["watch_s"] for r in stl]), min(r["watch_s"] for r in stl), max(r["watch_s"] for r in stl)))
say("broke out: median %.1f s (range %.1f-%.1f)" % (med([r["watch_s"] for r in brk]), min(r["watch_s"] for r in brk), max(r["watch_s"] for r in brk)))
u = stats.mannwhitneyu([r["watch_s"] for r in stl], [r["watch_s"] for r in brk])
say("Mann-Whitney p = %.4f" % u.pvalue)
stl_main = [r for r in stl if not r["trial"]]
say("stalled MAIN Reels watch:", sorted(round(r["watch_s"], 1) for r in stl_main), "stalled TRIALS watch:", sorted(round(r["watch_s"], 1) for r in stl if r["trial"]))
rho = stats.spearmanr([r["watch_s"] for r in brk], [r["reach"] for r in brk])
say("among broke-out Reels, Spearman reach vs avg watch: rho %.2f p %.3f (n=%d)" % (rho.correlation, rho.pvalue, len(brk)))
rho_s = stats.spearmanr([r["shares"] for r in brk], [r["reach"] for r in brk])
rho_v = stats.spearmanr([r["saved"] for r in brk], [r["reach"] for r in brk])
say("among broke-out Reels, Spearman reach vs shares: rho %.2f p %.3f; vs saves: rho %.2f p %.3f" % (rho_s.correlation, rho_s.pvalue, rho_v.correlation, rho_v.pvalue))
say("watch as share of length, broke out: median %.0f%%; top 4 by reach: %s" % (
    100 * med([r["watch_pct"] for r in brk]),
    [(r["slug"], r["reach"], round(r["watch_s"], 1), "%.0f%%" % (100 * r["watch_pct"])) for r in sorted(brk, key=lambda r: -r["reach"])[:4]]))
say("bottom 4 broke out by reach: %s" % [(r["slug"], r["reach"], round(r["watch_s"], 1), "%.0f%%" % (100 * r["watch_pct"])) for r in sorted(brk, key=lambda r: r["reach"])[:4]])
hi = [r for r in brk if r["watch_s"] >= 15]
lo = [r for r in brk if r["watch_s"] < 15]
say("broke out with avg watch >=15 s: n=%d median reach %d; <15 s: n=%d median reach %d" % (len(hi), med([r["reach"] for r in hi]), len(lo), med([r["reach"] for r in lo])))

# 4. Length
say("\n4. LENGTH")
rl = stats.spearmanr([r["length"] for r in brk], [r["watch_s"] for r in brk])
say("broke out, Spearman length vs avg watch s: rho %.2f p %.3f; lengths %.1f-%.1f s" % (rl.correlation, rl.pvalue, min(r["length"] for r in mature), max(r["length"] for r in mature)))
rp = stats.spearmanr([r["length"] for r in brk], [r["watch_pct"] for r in brk])
say("broke out, Spearman length vs watch as share of length: rho %.2f p %.3f (longer Reels do not lose share)" % (rp.correlation, rp.pvalue))
for lo_, hi_ in [(35, 40), (40, 43), (43, 47)]:
    g = [r for r in mature if lo_ <= r["length"] < hi_]
    say("length %d-%d s: n=%d stalled=%d median watch %.1f s median reach %d" % (lo_, hi_, len(g), sum(r["stalled"] for r in g), med([r["watch_s"] for r in g]), med([r["reach"] for r in g])))

# 5. Voice (A/B test window, main Reels 4-10 Dec)
say("\n5. VOICE (main Reels of the EMMA vs HEART test, 4 Dec on, mature, duplicate excluded)")
ab = [r for r in mature if not r["trial"] and r["posted_et"] >= "2026-12-04" and "duplicate" not in r["slug"]]
for v in ["EMMA", "HEART"]:
    g = [r for r in ab if r["voice"] == v]
    say("%s n=%d stalled=%d median reach %d median watch %.1f s; saves/1k %.1f shares/1k %.1f" % (
        v, len(g), sum(r["stalled"] for r in g), med([r["reach"] for r in g]), med([r["watch_s"] for r in g]),
        1000 * sum(r["saved"] for r in g) / sum(r["reach"] for r in g), 1000 * sum(r["shares"] for r in g) / sum(r["reach"] for r in g)))
tv = [[sum(r["stalled"] for r in ab if r["voice"] == v), sum(not r["stalled"] for r in ab if r["voice"] == v)] for v in ["EMMA", "HEART"]]
say("Fisher p EMMA vs HEART stall = %.3f" % stats.fisher_exact(tv)[1])
say("voice x time:", [(r["voice"], r["band"], r["slug"], r["reach"]) for r in sorted(ab, key=lambda r: (r["voice"], r["band"]))])

# 6. Hooks
say("\n6. HOOK FORM AND LENGTH (mature Reels; opening line = caption first line without the series prefix)")
for f in sorted(set(r["hook_form"] for r in mature)):
    g = [r for r in mature if r["hook_form"] == f]
    say("%-30s n=%d stalled=%d median reach %d median watch %.1f s" % (f, len(g), sum(r["stalled"] for r in g), med([r["reach"] for r in g]), med([r["watch_s"] for r in g])))
rw = stats.spearmanr([r["hook_words"] for r in brk], [r["watch_s"] for r in brk])
say("broke out, Spearman opening-line words vs avg watch: rho %.2f p %.3f" % (rw.correlation, rw.pvalue))
say("hook trials vs their source Reel (reach / avg watch):")
wins = 0
trial_pairs = []
for hk, src in HK_SOURCE.items():
    t = next(r for r in reels if r["slug"] == hk)
    s = next(r for r in reels if r["slug"] == src)
    trial_pairs.append((hk, s["reach"], t["reach"], s["watch_s"], t["watch_s"]))
    wins += t["reach"] > s["reach"]
    say("  %-20s source %4d / %.1f s   trial %4d / %.1f s   reach %+.0f%%" % (hk, s["reach"], s["watch_s"], t["reach"], t["watch_s"], 100 * (t["reach"] / s["reach"] - 1)))
say("trials beating their source on reach: %d of %d" % (wins, len(HK_SOURCE)))

# 7. Topic family
say("\n7. TOPIC FAMILY (mature Reels)")
for f in sorted(set(r["family"] for r in mature)):
    g = [r for r in mature if r["family"] == f]
    say("%-20s n=%d stalled=%d median reach %d median watch %.1f s saves/1k %.1f" % (f, len(g), sum(r["stalled"] for r in g), med([r["reach"] for r in g]), med([r["watch_s"] for r in g]), 1000 * sum(r["saved"] for r in g) / sum(r["reach"] for r in g)))

say("\n8. SET (mature Reels)")
for f in sorted(set(r["set"] for r in mature)):
    g = [r for r in mature if r["set"] == f]
    say("%-22s n=%d stalled=%d median reach %d median watch %.1f s" % (f, len(g), sum(r["stalled"] for r in g), med([r["reach"] for r in g]), med([r["watch_s"] for r in g])))

# 9. Engagement
say("\n9. SENDS, SAVES, COMMENTS, FOLLOWS")
R = sum(r["reach"] for r in mature)
say("mature Reels total reach %d (not unique people)" % R)
say("shares per 1,000 reached %.1f; saves per 1,000 %.1f; likes per 1,000 %.1f" % (
    1000 * sum(r["shares"] for r in mature) / R, 1000 * sum(r["saved"] for r in mature) / R, 1000 * sum(r["likes"] for r in mature) / R))
say("broke out only: shares/1k %.1f saves/1k %.1f" % (1000 * sum(r["shares"] for r in brk) / sum(r["reach"] for r in brk), 1000 * sum(r["saved"] for r in brk) / sum(r["reach"] for r in brk)))
say("organic comments (total minus our own first comment), all Reels: %d over %d Reels; Reels with any: %s" % (
    sum(r["organic_comments"] for r in reels), len(reels), [(r["slug"], r["organic_comments"]) for r in reels if r["organic_comments"]]))
say("Reels with 0 shares: %d of %d mature" % (sum(r["shares"] == 0 for r in mature), len(mature)))
d11 = [r for r in reels if r["posted_et"].startswith("2026-12-11")]
say("11 Dec Reels' reach by the 12 Dec read: %d (%s); follower change 11->12 Dec: +%d -> at most %.1f follows per 1,000 reached" % (
    sum(r["reach"] for r in d11), [(r["slug"], r["reach"]) for r in d11], 494 - 491, 1000 * 3 / sum(r["reach"] for r in d11)))

say("\n10. CAROUSELS")
say("n=%d reach median %d (range %d-%d) = %.0f%% of 491 followers; views median %d; shares total %d; saves total %d; organic comments total %d" % (
    len(cars), med([r["reach"] for r in cars]), min(r["reach"] for r in cars), max(r["reach"] for r in cars),
    100 * med([r["reach"] for r in cars]) / 491, med([r["views"] for r in cars]), sum(r["shares"] for r in cars),
    sum(r["saved"] for r in cars), sum(r["comments"] for r in cars)))
say("carousel median reach / broke-out Reel median reach = %.0f%%" % (100 * med([r["reach"] for r in cars]) / med([r["reach"] for r in brk])))
say("\n11. MATHS BEHIND THE RANKED CHANGES")
p_a = sum(r["stalled"] for r in a) / len(a)
p_o = sum(r["stalled"] for r in o) / len(o)
lift = (p_a - p_o) * (med([r["reach"] for r in brk]) - med([r["reach"] for r in stl]))
say("12:30 stall rate %.3f vs other times %.3f; x (median broke-out %d - median stalled %d) = about %.0f more accounts reached a day if the 12:30 Reel stalled like the rest" % (
    p_a, p_o, med([r["reach"] for r in brk]), med([r["reach"] for r in stl]), lift))
say("hook trials median reach change %.0f%%" % (100 * med([t[2] / t[1] - 1 for t in trial_pairs])))
say("broke-out Reels with avg watch >=15 s vs <15 s: median reach +%.0f%%" % (100 * (med([r["reach"] for r in hi]) / med([r["reach"] for r in lo]) - 1)))
ch = [r for r in mature if r["hook_form"].startswith("two-answer")]
nc = [r for r in mature if not r["hook_form"].startswith("two-answer")]
say("two-answer choice vs all other openings: median watch %.1f vs %.1f s, median reach %d vs %d" % (
    med([r["watch_s"] for r in ch]), med([r["watch_s"] for r in nc]), med([r["reach"] for r in ch]), med([r["reach"] for r in nc])))

say("\nyounger than 24h (left out of the counts):", [(r["slug"], r["band"], r["reach"], r["hours_live"]) for r in young])

# Table
with open(os.path.join(OUT, "our-data-table.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["posted_et", "kind", "slug", "slot", "trial", "band", "hours_live", "reach", "views", "shares", "saves", "likes",
                "organic_comments", "avg_watch_s", "length_s", "watch_pct", "voice", "set", "family", "hook_form", "hook_words", "stalled", "opening_line"])
    for r in sorted(rows, key=lambda r: r["posted_et"]):
        isr = r["kind"] == "reel"
        w.writerow([r["posted_et"], r["kind"], r["slug"], r.get("slot") or "", r["trial"], r["band"], r["hours_live"], r["reach"], r["views"],
                    r["shares"], r["saved"], r["likes"], r["organic_comments"],
                    round(r["watch_s"], 1) if isr else "", r.get("length", ""), round(r["watch_pct"], 2) if isr else "",
                    r.get("voice", ""), r.get("set", ""), r.get("family", ""), r.get("hook_form", ""), r.get("hook_words", ""),
                    (r["stalled"] if r.get("mature") else "too young") if isr else "", (r["hook"] if isr else r["caption"].split("\n")[0])[:120]])

open(os.path.join(OUT, "our-data-numbers.txt"), "w").write("\n".join(lines) + "\n")

# Charts (reference palette: blue = broke out, orange = stalled, grey = not yet 24 h)
BLUE, ORANGE, GREY, INK, INK2 = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": "#eeeeee",
                     "figure.dpi": 150})


def col(r):
    return GREY if not r["mature"] else (ORANGE if r["stalled"] else BLUE)


# Chart 1: reach by posting time, log scale
fig, ax = plt.subplots(figsize=(8, 4.6))
order = {b: i for i, b in enumerate(bands)}
for r in reels:
    x = order[r["band"]] + (hash(r["slug"]) % 7 - 3) * 0.05
    ax.scatter(x, r["reach"], s=60, color=col(r), edgecolor="white", linewidth=1.5, zorder=3,
               marker="D" if r["trial"] else "o")
ax.set_yscale("log")
ax.set_ylim(40, 2500)
ax.set_xticks(range(len(bands)))
ax.set_xticklabels(["12:30", "15:30", "18:00", "21:00 to 22:30", "23:28 to 23:51\n(late, 6 Dec)"])
ax.set_ylabel("Accounts reached (log scale)")
ax.axhline(STALL, color="#cccccc", linestyle="--", linewidth=1, zorder=1)
ax.text(4.45, STALL * 1.07, "300", color=INK2, fontsize=9, ha="right")
ax.set_title("Reels either stall near 100 or break out near 1,000 to 1,500\nEach dot is a Reel; diamonds are Trial Reels",
             loc="left", color=INK, fontsize=12)
from matplotlib.lines import Line2D  # noqa: E402
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=BLUE, label="broke out (300+ at 24 h)"),
                   Line2D([], [], marker="o", ls="", color=ORANGE, label="stalled (under 300 at 24 h)"),
                   Line2D([], [], marker="o", ls="", color=GREY, label="under 24 h old (one at 2 reach, 8.8 h, off the chart)")],
          loc="lower right", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "g1-reach-by-time.png"))
plt.close(fig)

# Chart 2: stall rate by posting time
fig, ax = plt.subplots(figsize=(7, 3.6))
labels = [b[0].split(" (")[0].replace("-", " to ") for b in band_rows]
rates = [100 * b[2] / b[1] for b in band_rows]
bars = ax.bar(range(len(band_rows)), rates, color=[ORANGE] * len(band_rows), width=0.55, zorder=3)
for i, b in enumerate(band_rows):
    ax.text(i, rates[i] + 2, "%d of %d" % (b[2], b[1]), ha="center", color=INK, fontsize=10)
ax.set_xticks(range(len(band_rows)))
ax.set_xticklabels(labels)
ax.set_ylim(0, 100)
ax.set_ylabel("Reels stalled (%)")
ax.set_title("Share of Reels that stalled, by posting time (ET), Reels at least 24 h old", loc="left", color=INK, fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "g1-stall-rate-by-time.png"))
plt.close(fig)

# Chart 3: avg watch vs reach
fig, ax = plt.subplots(figsize=(8, 4.6))
for r in reels:
    ax.scatter(r["watch_s"], r["reach"], s=60, color=col(r), edgecolor="white", linewidth=1.5, zorder=3,
               marker="D" if r["trial"] else "o")
for r in sorted(brk, key=lambda r: -r["reach"])[:2]:
    ax.annotate(r["slug"], (r["watch_s"], r["reach"]), xytext=(-8, 8), textcoords="offset points", fontsize=9, color=INK2, ha="right")
ax.set_yscale("log")
ax.set_ylim(40, 2500)
ax.set_xlabel("Average watch time (s)")
ax.set_ylabel("Accounts reached (log scale)")
ax.set_title("Stalled Reels were watched for about 6 s; the widest breakouts for 16 to 21 s", loc="left", color=INK, fontsize=12)
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=BLUE, label="broke out"),
                   Line2D([], [], marker="o", ls="", color=ORANGE, label="stalled"),
                   Line2D([], [], marker="o", ls="", color=GREY, label="under 24 h old (one at 2 reach off the chart)")], loc="lower right", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "g1-watch-vs-reach.png"))
plt.close(fig)

# Chart 4: hook trials vs source
fig, ax = plt.subplots(figsize=(8, 4.2))
for i, (hk, sr, tr, sw, tw) in enumerate(trial_pairs):
    ax.plot([sr, tr], [i, i], color="#cccccc", linewidth=2, zorder=1)
    ax.scatter(sr, i, s=60, color=BLUE, zorder=3, edgecolor="white", linewidth=1.5)
    ax.scatter(tr, i, s=60, color=ORANGE, zorder=3, marker="D", edgecolor="white", linewidth=1.5)
    ax.text(2300, i, "%+.0f%%" % (100 * (tr / sr - 1)), va="center", ha="right", fontsize=9, color=INK)
ax.set_yticks(range(len(trial_pairs)))
ax.set_yticklabels([t[0] for t in trial_pairs], fontsize=9)
ax.set_xscale("log")
ax.set_xlim(80, 2400)
ax.set_xlabel("Accounts reached (log scale); right column: trial vs original")
ax.invert_yaxis()
ax.set_title("Hook re-cuts: 0 of 7 beat the original Reel on reach", loc="left", color=INK, fontsize=12)
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=BLUE, label="original Reel"),
                   Line2D([], [], marker="D", ls="", color=ORANGE, label="hook re-cut (Trial Reel)")], loc="upper left", bbox_to_anchor=(0, -0.18), ncol=2, frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "g1-hook-trials.png"))
plt.close(fig)

print("wrote", os.path.join(OUT, "our-data-numbers.txt"), "and charts")
