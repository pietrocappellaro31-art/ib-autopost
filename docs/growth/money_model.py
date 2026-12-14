"""G6 monetization model (Growth research, 13 Dec 2026).

Run from the repo root:  python3 docs/growth/money_model.py
Writes docs/growth/money-numbers.txt (every number money.md quotes), docs/growth/money-table.csv (month by month,
three scenarios) and two charts in docs/growth/charts/, then checks money.md: every number in it must appear in the
numbers file (or be a date, an id or an allowed structural number), every link must be in money-sources.csv and every
source must be used, no em dashes, no banker claim. Exit 1 on any failure.

Measured inputs come from our own files (performance.json, recruiting-calendar.json, youtube-analytics.md).
Everything else is an ASSUMPTION, named A1 to A12 below and in money.md, or a figure from a source opened on
13 Dec 2026 (money-sources.csv). Buyers are expected values, so fractions are kept until the end.
"""
import csv
import json
import pathlib
import re
import statistics
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / "docs" / "growth"
OUT = []


def say(line=""):
    OUT.append(line)


def money(x):
    return "${:,.0f}".format(x)


# ---------------------------------------------------------------- measured inputs (our own data)
perf = json.loads((ROOT / "docs/daily/performance.json").read_text())
reach_by_day = Counter()
for m in perf["media"]:
    reach_by_day[m["posted_et"][:10]] += m["reach"]
# the seven most recent posting days whose posts were all at least 24 hours old when performance.json was written
WEEK = ["2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11"]
for m in perf["media"]:
    if m["posted_et"][:10] in WEEK:
        assert m["hours_live"] >= 24, m["id"]
week_reach = [reach_by_day[d] for d in WEEK]
REACH_DAY = sum(week_reach) / len(week_reach)
DAYS_PER_MONTH = 365.25 / 12
REACH_MONTH = REACH_DAY * DAYS_PER_MONTH

fol = perf["followers_by_day_et"]
f_days = sorted(fol)
follows_per_k = []
for a, b in zip(f_days, f_days[1:]):
    follows_per_k.append(((fol[b] - fol[a]) / reach_by_day[a] * 1000, a, fol[b] - fol[a], reach_by_day[a]))
FOLLOWERS_NOW = fol[f_days[-1]]

say("== Measured inputs (our own files) ==")
say("performance.json written %s" % perf["updated_utc"])
say("daily reach by posting day, 5 to 11 Dec: %s" % ", ".join("{:,}".format(x) for x in week_reach))
say("min {:,} max {:,} sum {:,}".format(min(week_reach), max(week_reach), sum(week_reach)))
say("mean daily reach {:,.0f}; per month ({:.2f} days) {:,.0f}".format(REACH_DAY, DAYS_PER_MONTH, REACH_MONTH))
say("followers by day: %s" % ", ".join("%s %d" % (d, fol[d]) for d in f_days))
for k, a, gain, r in follows_per_k:
    say("follows per 1,000 reached on %s: +%d / %s = %.2f" % (a, gain, "{:,}".format(r), k))
FOLLOWS_LOW, FOLLOWS_HIGH = min(x[0] for x in follows_per_k), max(x[0] for x in follows_per_k)
FOLLOWS_BASE = statistics.mean(x[0] for x in follows_per_k)
say("follows per 1,000: low %.2f base %.2f high %.2f" % (FOLLOWS_LOW, FOLLOWS_BASE, FOLLOWS_HIGH))
say("followers gained 11 to 13 Dec: %d in 2 days" % (fol[f_days[-1]] - fol[f_days[0]]))

yt = (ROOT / "docs/daily/youtube-analytics.md").read_text()
yt_subs = int(re.search(r"\+3 subscribers \((\d+) in total\)", yt).group(1))
say("YouTube subscribers in the last Studio reading (17 Nov): %d" % yt_subs)

cal = json.loads((G / "recruiting-calendar.json").read_text())
by_month = Counter()
for f in cal["firms"]:
    for p in f["programmes"]:
        for k in ("opens_iso", "closes_iso"):
            if p.get(k):
                by_month[p[k][5:7]] += 1
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
say("dated opens and closes in recruiting-calendar.json by calendar month: %s" %
    ", ".join("%s %d" % (MONTHS[i], by_month.get("%02d" % (i + 1), 0)) for i in range(12)))
aug_nov = sum(by_month.get(m, 0) for m in ("08", "09", "10", "11"))
dec_mar = sum(by_month.get(m, 0) for m in ("12", "01", "02", "03"))
total_dated = sum(by_month.values())
say("Aug to Nov %d, Dec to Mar %d, Apr to Jul %d, total %d" % (aug_nov, dec_mar, total_dated - aug_nov - dec_mar, total_dated))

# ---------------------------------------------------------------- sourced figures (money-sources.csv, opened 13 Dec)
PAYHIP_FREE, PAYHIP_PLUS, PAYHIP_PLUS_MONTH, PAYHIP_PRO_MONTH = 0.05, 0.02, 29, 99
STRIPE_PCT, STRIPE_FIXED, STRIPE_INTL, STRIPE_FX = 0.029, 0.30, 0.015, 0.01
KIT_FREE_LIMIT = 10000
UNBOUNCE_EDU, UNBOUNCE_ALL = 0.084, 0.066
ML_CAMPAIGN_CONV, ML_SMALL_LIST_CONV, ML_2TO5_LINKS = 0.0032, 0.0328, 0.0056
ML_COURSES_OPEN, ML_COURSES_CLICK, ML_COURSES_UNSUB = 0.4310, 0.0139, 0.0023
YPP_SUBS, YPP_SHORTS_VIEWS = 1000, 10_000_000
IG_SUBS_FOLLOWERS = 10000
WSP_RED_BOOK, WSP_QUESTIONS = 99, 1000
BIWS_GUIDE, BIWS_PLUS_NET, BIWS_PLATINUM = 197, 244, 497
plus_breakeven = PAYHIP_PLUS_MONTH / (PAYHIP_FREE - PAYHIP_PLUS)
pro_breakeven = PAYHIP_PRO_MONTH / PAYHIP_FREE
say()
say("== Sourced figures ==")
say("Payhip: Free 5%%, Plus $%d a month and 2%%, Pro $%d a month and 0%%" % (PAYHIP_PLUS_MONTH, PAYHIP_PRO_MONTH))
say("Payhip Plus pays for itself above {} of sales a month ($29 / 3 points); Pro over Free above {} ($99 / 5 points)".format(
    "${:,.2f}".format(plus_breakeven), "${:,.0f}".format(pro_breakeven)))
plus_vs_pro = (PAYHIP_PRO_MONTH - PAYHIP_PLUS_MONTH) / PAYHIP_PLUS
say("Payhip Pro over Plus above {} a month ($70 / 2 points)".format("${:,.0f}".format(plus_vs_pro)))
say("Stripe: 2.9% + $0.30 domestic, +1.5% international cards, +1% currency conversion")
say("Kit free plan: up to {:,} subscribers; no sequences or automations".format(KIT_FREE_LIMIT))
say("Unbounce 2024 median landing page conversion: education 8.4%, all industries 6.6%")
say("MailerLite conversion: campaigns 0.32%, lists of 1 to 500 recipients 3.28%, emails with 2 to 5 links 0.56%")
say("MailerLite online courses: open 43.10%, click 1.39%, unsubscribe 0.23% per email")
say("YouTube Partner Program: 1,000 subscribers and 10M valid public Shorts views in 90 days (or 4,000 watch hours in 12 months)")
say("Instagram subscriptions (Buffer, 28 Aug 2023): at least 10,000 followers, 18+, eligible country")
say("Wall Street Prep Red Book $99 for 1,000 questions; BIWS guide $197, guide + networking $244, Platinum $497 a year, 90-day money-back")

# ---------------------------------------------------------------- prices: today's site and the recommendation
SITE = {"playbook": 24, "behavioral": 19, "lbo": 29, "resume": 12, "crash": 59}
REC = {"playbook": 39, "behavioral": 24, "lbo": 39, "resume": 15, "crash": 69}
BUNDLE = 99
PLAYBOOK_LAUNCH = 29
PLAYBOOK_Q = 605
say()
say("== Prices ==")
say("site placeholder prices sum to $%d" % sum(SITE.values()))
say("recommended single prices sum to $%d; bundle $%d = %.1f%% of the sum (%.1f%% off)" % (
    sum(REC.values()), BUNDLE, BUNDLE / sum(REC.values()) * 100, (1 - BUNDLE / sum(REC.values())) * 100))
four = sum(v for k, v in REC.items() if k != "crash")
say("recommended four (no crash course) sum to $%d; bundle $%d = %.1f%% off" % (four, BUNDLE, (1 - BUNDLE / four) * 100))
say("cost per question: Red Book $%.3f; Playbook at $%d $%.3f, at $%d $%.3f, at $%d $%.3f" % (
    WSP_RED_BOOK / WSP_QUESTIONS, SITE["playbook"], SITE["playbook"] / PLAYBOOK_Q, PLAYBOOK_LAUNCH,
    PLAYBOOK_LAUNCH / PLAYBOOK_Q, REC["playbook"], REC["playbook"] / PLAYBOOK_Q))
say("Playbook at $%d is %.0f%% of the Red Book's price for %.1f%% of its question count" % (
    REC["playbook"], REC["playbook"] / WSP_RED_BOOK * 100, PLAYBOOK_Q / WSP_QUESTIONS * 100))
say("Playbook at $%d is %.1f%% of the BIWS guide's $%d" % (REC["playbook"], REC["playbook"] / BIWS_GUIDE * 100, BIWS_GUIDE))
say("bundle $%d is %.1f%% of BIWS Platinum's $%d" % (BUNDLE, BUNDLE / BIWS_PLATINUM * 100, BIWS_PLATINUM))


def net_per_order(price, intl, refund):
    gross = price * (1 - refund)
    fees = price * (PAYHIP_FREE + STRIPE_PCT + intl * STRIPE_INTL) + STRIPE_FIXED
    return gross - fees


for p in sorted(set(list(REC.values()) + [BUNDLE, PLAYBOOK_LAUNCH] + list(SITE.values()))):
    say("net per order at $%d (base: 50%% international, 5%% refunds): $%.2f (%.1f%% kept)" % (
        p, net_per_order(p, 0.5, 0.05), net_per_order(p, 0.5, 0.05) / p * 100))

kept = [net_per_order(p, 0.5, 0.05) / p for p in sorted(set(list(REC.values()) + [BUNDLE] + list(SITE.values())))]
say("fees and refunds take %.1f%% to %.1f%% of a sale from $12 to $99" % ((1 - max(kept)) * 100, (1 - min(kept)) * 100))
studio = (ROOT / "docs/products/studio-plan.md").read_text()
done_q = int(re.search(r"COUNTER: (\d+) / 605", studio).group(1))
say("Playbook progress in docs/products/studio-plan.md: %d of %d questions" % (done_q, PLAYBOOK_Q))

# ---------------------------------------------------------------- the 12-month model, Jan to Dec 2027
# launch plan: month index -> (offer, price, novelty). Novelty 1.0 = a product the list has not been offered before;
# 0.5 = a repeat offer (A10). Crash course only if the video exists (P7 is scripts only).
PLAN = {
    1: ("Technical Interview Playbook (launch price to a dated end)", PLAYBOOK_LAUNCH, 1.0),
    2: ("Behavioral question bank", REC["behavioral"], 1.0),
    3: ("LBO model template", REC["lbo"], 1.0),
    5: ("All-access bundle (first offer)", BUNDLE, 0.5),
    7: ("Resume and networking pack", REC["resume"], 1.0),
    8: ("Playbook at full price, application season", REC["playbook"], 0.5),
    9: ("Technicals crash course (only if recorded)", REC["crash"], 1.0),
    10: ("All-access bundle, season offer", BUNDLE, 0.5),
}
LIVE_FROM = {"playbook": 1, "behavioral": 2, "lbo": 3, "resume": 7, "crash": 9}

SCEN = {
    #        A1 reach  A2 growth  A3 visits/1k  A4 signup  A5 launch conv  A6 evergreen  A7 refunds  A8 intl
    "low":  dict(reach=0.75, growth=0.00, visits=0.5, signup=UNBOUNCE_EDU / 2, conv=ML_CAMPAIGN_CONV,
                 ever=0.0, refund=0.10, intl=0.6, follows=FOLLOWS_LOW),
    "base": dict(reach=1.00, growth=0.00, visits=1.0, signup=UNBOUNCE_EDU * 0.75, conv=3 * ML_CAMPAIGN_CONV,
                 ever=0.001, refund=0.05, intl=0.5, follows=FOLLOWS_BASE),
    "high": dict(reach=1.00, growth=0.05, visits=2.0, signup=UNBOUNCE_EDU, conv=3 * ML_2TO5_LINKS,
                 ever=0.002, refund=0.05, intl=0.5, follows=FOLLOWS_HIGH),
}
SENDS_PER_MONTH = 2 * 52 / 12           # A9: the email calendar's two broadcasts a week
LOSS = ML_COURSES_UNSUB * SENDS_PER_MONTH
START_LIST = 0                          # A11: Kit's real count is not in the repo
START_FOLLOWERS = FOLLOWERS_NOW         # A12: December's gains ignored


def run(s, start_list=START_LIST, overrides=None):
    s = dict(s, **(overrides or {}))
    lst, followers, rows = start_list, START_FOLLOWERS, []
    for m in range(12):
        reach = REACH_MONTH * s["reach"] * (1 + s["growth"]) ** m
        visits = reach * s["visits"] / 1000
        new = visits * s["signup"]
        offer, buyers, gross, orders_net = "", 0.0, 0.0, 0.0
        if m in PLAN:
            offer, price, nov = PLAN[m]
            buyers = lst * s["conv"] * nov
            gross = buyers * price
            orders_net = buyers * net_per_order(price, s["intl"], s["refund"])
        else:
            live = [REC[k] for k, start in LIVE_FROM.items() if start < m]
            if live and s["ever"]:
                price = statistics.mean(live)
                buyers = lst * s["ever"]
                gross = buyers * price
                orders_net = buyers * net_per_order(price, s["intl"], s["refund"])
        followers += reach * s["follows"] / 1000
        rows.append(dict(month=MONTHS[m] + " 2027", reach=reach, visits=visits, new=new, list_start=lst, offer=offer,
                         buyers=buyers, gross=gross, net=orders_net, followers=followers))
        lst = lst * (1 - LOSS) + new
    return rows, lst


say()
say("== Assumptions ==")
say("A9 sends a month %.2f; list loss a month %.2f%% (0.23%% x %.2f)" % (SENDS_PER_MONTH, LOSS * 100, SENDS_PER_MONTH))
for name, s in SCEN.items():
    say("%s: reach %.0f%% of today's, growth %.0f%% a month, link visits %.1f per 1,000 reached, sign-up %.2f%%, "
        "launch conversion %.2f%%, evergreen %.1f%% a month, refunds %.0f%%, international %.0f%%, follows %.2f per 1,000" % (
            name, s["reach"] * 100, s["growth"] * 100, s["visits"], s["signup"] * 100, s["conv"] * 100, s["ever"] * 100,
            s["refund"] * 100, s["intl"] * 100, s["follows"]))

say()
say("== Results, Jan to Dec 2027 (start list %d) ==" % START_LIST)
results = {}
table = []
for name, s in SCEN.items():
    rows, end_list = run(s)
    results[name] = (rows, end_list)
    tot_new = sum(r["new"] for r in rows)
    tot_gross = sum(r["gross"] for r in rows)
    tot_net = sum(r["net"] for r in rows)
    tot_buyers = sum(r["buyers"] for r in rows)
    say("%s: reach in the year {:,.0f}; link visits {:,.0f}; sign-ups {:,.1f}; list at year end {:,.0f}; "
        "buyers {:,.2f}; gross {}; net {}; followers at year end {:,.0f}".format(
            sum(r["reach"] for r in rows), sum(r["visits"] for r in rows), tot_new, end_list, tot_buyers,
            "${:,.2f}".format(tot_gross), "${:,.2f}".format(tot_net), rows[-1]["followers"]) % name)
    say("%s: sign-ups a month in Jan %.1f, in Dec %.1f; best month net %s (%s)" % (
        name, rows[0]["new"], rows[-1]["new"], "${:,.2f}".format(max(r["net"] for r in rows)),
        max(rows, key=lambda r: r["net"])["month"]))
    for r in rows:
        table.append(dict(scenario=name, **{k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()}))

say("base and high, month by month (list at start, sign-ups, offer, buyers, net):")
for name in ("base", "high"):
    for r in results[name][0]:
        say("  %s %s: list %.1f, sign-ups %.1f, %s, buyers %.2f, net %s" % (
            name, r["month"], r["list_start"], r["new"], r["offer"] or "no launch", r["buyers"], "${:,.2f}".format(r["net"])))

with open(G / "money-table.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(table[0].keys()))
    w.writeheader()
    w.writerows(table)

# what a list is worth: one new-product launch, base rates
base = SCEN["base"]
say()
say("== What a list is worth (base: %.2f%% buy a new product, 50%% international, 5%% refunds) ==" % (base["conv"] * 100))
for price in (24, 39, 99):
    per_k = 1000 * base["conv"] * net_per_order(price, 0.5, 0.05)
    say("one launch at $%d: %.1f buyers and %s net per 1,000 subscribers" % (price, 1000 * base["conv"], "${:,.2f}".format(per_k)))
for target in (500, 1000):
    need = target / (base["conv"] * net_per_order(REC["playbook"], 0.5, 0.05))
    say("list needed for %s net from one $39 launch: {:,.0f}".format(need) % money(target))
# year-one net per extra 100 sign-ups a month (base launch plan and rates), whatever the source
extra_rows, _ = run(base, overrides=dict(visits=base["visits"] + 100 / (REACH_MONTH * base["signup"] / 1000)))
base_net = sum(r["net"] for r in results["base"][0])
say("adding 100 sign-ups a month from Jan (any source) lifts 2027 net from {} to {} and the Dec list to {:,.0f}".format(
    "${:,.2f}".format(base_net), "${:,.2f}".format(sum(r["net"] for r in extra_rows)),
    run(base, overrides=dict(visits=base["visits"] + 100 / (REACH_MONTH * base["signup"] / 1000)))[1]))

say("difference: {} a year".format("${:,.2f}".format(sum(r["net"] for r in extra_rows) - base_net)))
say("$39 instead of $24 lifts net per launch by %.1f%%" % (
    (net_per_order(39, 0.5, 0.05) / net_per_order(24, 0.5, 0.05) - 1) * 100))
say("base 2027 net per month on average: %s" % "${:,.2f}".format(base_net / 12))

# sensitivity: link visits per 1,000 reached x sign-up rate, everything else base
say()
say("== Sensitivity (base otherwise): 2027 net / Dec list ==")
VISITS = [0.5, 1, 2, 5, 10, 20]
SIGNUPS = [UNBOUNCE_EDU / 2, UNBOUNCE_EDU * 0.75, UNBOUNCE_EDU]
sens = {}
for su in SIGNUPS:
    cells = []
    for v in VISITS:
        rows, end = run(base, overrides=dict(visits=v, signup=su))
        net = sum(r["net"] for r in rows)
        sens[(su, v)] = (net, end)
        cells.append("%s visits: %s / %s" % (("%g" % v), "${:,.0f}".format(net), "{:,.0f}".format(end)))
    say("sign-up %.2f%%: %s" % (su * 100, "; ".join(cells)))
# what it takes: link visits per 1,000 needed for a 1,000-subscriber list by Dec at the base sign-up rate
lo, hi = 0.1, 200.0
for _ in range(60):
    mid = (lo + hi) / 2
    if run(base, overrides=dict(visits=mid))[1] < 1000:
        lo = mid
    else:
        hi = mid
say("link visits per 1,000 reached for a 1,000 list by Dec 2027 at 6.30%% sign-up, today's reach: %.1f" % hi)
lo, hi = 0.1, 500.0
for _ in range(60):
    mid = (lo + hi) / 2
    if run(base, overrides=dict(visits=mid))[1] < KIT_FREE_LIMIT:
        lo = mid
    else:
        hi = mid
say("link visits per 1,000 reached to reach Kit's 10,000 free limit by Dec 2027: %.1f" % hi)

# thresholds
say()
say("== Platform thresholds ==")
for name in SCEN:
    f_end = results[name][0][-1]["followers"]
    say("%s followers at Dec 2027 {:,.0f}: %.1f%% of Instagram's 10,000 for subscriptions".format(f_end) % (
        name, f_end / IG_SUBS_FOLLOWERS * 100))
say("YouTube: %d of %s subscribers needed for the Partner Program (%.1f%%)" % (yt_subs, "{:,}".format(YPP_SUBS), yt_subs / YPP_SUBS * 100))
say("YouTube Shorts views needed a day for 10M in 90 days: {:,.0f}".format(YPP_SHORTS_VIEWS / 90))
say("our Instagram reach a day {:,.0f} is {:.1f}% of that".format(REACH_DAY, REACH_DAY / (YPP_SHORTS_VIEWS / 90) * 100))
say("that is {:.1f} times our Instagram reach a day".format(YPP_SHORTS_VIEWS / 90 / REACH_DAY))

# ---------------------------------------------------------------- charts
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LIGHT, MID, DARK, INK, INK2 = "#8fb8ea", "#257de0", "#0d4a94", "#191919", "#666666"
SHADE = {"low": LIGHT, "base": MID, "high": DARK}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
                     "grid.color": "#eeeeee", "axes.axisbelow": True})
(G / "charts").mkdir(exist_ok=True)
fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
for name in ("high", "base", "low"):
    rows, end = results[name]
    ys = [r["list_start"] for r in rows] + [end]
    ax.plot(range(13), ys, color=SHADE[name], linewidth=2, marker="o", markersize=4)
    ax.annotate("%s: %s" % (name, "{:,.0f}".format(end)), (12, end), xytext=(6, 0), textcoords="offset points",
                va="center", color=INK, fontsize=10)
ax.set_xticks(range(13))
ax.set_xticklabels([m[:1] for m in MONTHS] + ["end"], color=INK2)
ax.set_xlim(-0.3, 13.6)
ax.set_ylabel("email subscribers from Instagram")
ax.set_title("At today's reach the Instagram funnel builds a list of tens, not thousands, in 2027", loc="left",
             color=INK, fontsize=12)
ax.text(0, -0.13, "Model, not data: starts from 0 subscribers on 1 Jan 2027; assumptions A1 to A12 in money.md.",
        transform=ax.transAxes, color=INK2, fontsize=9)
fig.tight_layout()
fig.savefig(G / "charts/g6-list-by-scenario.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
for su, col, lab in zip(SIGNUPS, (LIGHT, MID, DARK), ("4.2% sign-up", "6.3% sign-up (base)", "8.4% sign-up")):
    ys = [sens[(su, v)][0] for v in VISITS]
    ax.plot(VISITS, ys, color=col, linewidth=2, marker="o", markersize=5)
    ax.annotate("%s: %s" % (lab, "${:,.0f}".format(ys[-1])), (VISITS[-1], ys[-1]), xytext=(6, 0),
                textcoords="offset points", va="center", color=INK, fontsize=10)
ax.axvline(1, color="#cccccc", linestyle="--", linewidth=1, zorder=1)
ax.text(1.2, ax.get_ylim()[1] * 0.92, "base: 1 visit per 1,000", color=INK2, fontsize=9)
ax.set_xticks([0, 5, 10, 15, 20])
ax.set_xlim(0, 27)
ax.set_xlabel("site visits from Instagram per 1,000 accounts reached")
ax.set_ylabel("2027 net revenue, US$")
ax.set_title("Net revenue grows in step with site visits per 1,000 reached", loc="left", color=INK, fontsize=12)
ax.text(0, -0.2, "Model, not data: base launch plan and rates otherwise; today's reach held flat.",
        transform=ax.transAxes, color=INK2, fontsize=9)
fig.tight_layout()
fig.savefig(G / "charts/g6-net-by-visits.png")
plt.close(fig)
say()
say("charts: charts/g6-list-by-scenario.png, charts/g6-net-by-visits.png")

# ---------------------------------------------------------------- write numbers, then check money.md
(G / "money-numbers.txt").write_text("\n".join(OUT) + "\n")
print("\n".join(OUT))

errors = []
md_path = G / "money.md"
if not md_path.exists():
    print("\nmoney.md not written yet; numbers only")
    sys.exit(0)
md = md_path.read_text()
num_text = (G / "money-numbers.txt").read_text()


def norm(tok):
    t = tok.replace(",", "").replace("$", "").rstrip("%").rstrip(".")
    try:
        return float(t)
    except ValueError:
        return None


known = set()
for tok in re.findall(r"\$?\d[\d,]*\.?\d*%?", num_text):
    v = norm(tok)
    if v is not None:
        known.add(round(v, 2))
# structural numbers allowed in prose: counts of months, scenarios, items, list positions, ages, ids
ALLOWED = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 20, 24, 30, 31, 90, 100, 1000}
body = re.sub(r"\]\([^)]*\)", "]", md)                                     # link targets
body = re.sub(r"`[^`]*`", "", body)                                        # code spans (file names)
body = re.sub(r"\b\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*( 20\d\d)?", "", body)
body = re.sub(r"\b20\d\d\b", "", body)
body = re.sub(r"\b[AGPNWQ]\d+[a-z]?\b", "", body)                          # assumption and backlog ids
body = re.sub(r"\b\d{1,2}:\d{2}\b", "", body)                              # clock times
unknown = []
for tok in re.findall(r"\$?\d[\d,]*\.?\d*%?", body):
    v = norm(tok)
    if v is None:
        continue
    if round(v, 2) in known or v in ALLOWED:
        continue
    unknown.append(tok)
if unknown:
    errors.append("numbers in money.md not in money-numbers.txt: %s" % sorted(set(unknown)))
EM = chr(0x2014)
if EM in md or EM in num_text:
    errors.append("em dash found")
if re.search(r"(Pietro|we|I)\b[^.]{0,40}\b(is|am|are|was|were) (a |an )?(former |ex-)?(investment )?banker", md, re.I):
    errors.append("banker claim")
src_rows = list(csv.DictReader(open(G / "money-sources.csv")))
src_urls = {r["url"] for r in src_rows}
md_urls = set(re.findall(r"\]\((https?://[^)]+)\)", md))
if md_urls - src_urls:
    errors.append("links in money.md missing from money-sources.csv: %s" % sorted(md_urls - src_urls))
if src_urls - md_urls:
    errors.append("sources not used in money.md: %s" % sorted(src_urls - md_urls))
for r in src_rows:
    if r["opened"] != "2026-12-13":
        errors.append("source not opened this run: %s" % r["url"])
for chart in ("charts/g6-list-by-scenario.png", "charts/g6-net-by-visits.png"):
    if chart not in md:
        errors.append("chart not shown in money.md: %s" % chart)
print()
print("CHECKS: %s" % ("0 errors" if not errors else "%d errors" % len(errors)))
for e in errors:
    print(" -", e)
sys.exit(1 if errors else 0)
