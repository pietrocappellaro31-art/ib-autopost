"""Opening deck 1 (Sat 2 Jan 2027): five US internship windows that close by 1 February. Every date is a row of
docs/growth/recruiting-calendar.json, read on the firm's own page on 30 or 31 Dec 2026; the asserts stop a stale or changed row."""
import json
import products

SLUG, SERIES, KIND, PRODUCT = "c3d-five-deadlines-jan", "Internships open now", "opening", "resume"
CAL = json.loads((products.ROOT / "docs/growth/recruiting-calendar.json").read_text())
ROWS = {(f["firm"], p["name"]): p for f in CAL["firms"] for p in f["programmes"]}
PICK = [("Perella Weinberg Partners", "2028 US Advisory Summer Analyst (NY, CHI, FL, LA, SF)", "2027-01-05"),
        ("Deutsche Bank", "US 2027 Summer Internship Early Recruitment (New York, Chicago, San Francisco; IB FIC, IBCM Coverage, IBCM Capital Markets)", "2027-01-16"),
        ("Perella Weinberg Partners", "2028 Capital Markets Advisory Summer Analyst (NY)", "2027-01-17"),
        ("Wells Fargo", "2028 Investment Banking Summer Internship - Early Careers (Charlotte, New York)", "2027-01-24"),
        ("Citi", "Banking - Investment Banking, Summer Analyst, New York - US 2028", "2027-02-01")]
for firm, name, closes in PICK:
    r = ROWS[firm, name]
    assert r["status"] == "open" and r["closes_iso"] == closes and r["checked"] >= "2026-12-30" and not r["verify"], (firm, name)
SOURCES = sorted({ROWS[f, n]["source_url"] for f, n, _ in PICK})


def s1(k):
    k.calendar((0, .4, 0), "5 DEADLINES", "JAN", 3.1, rot=8)
    for i, (d, c) in enumerate((("5 Jan", "coral"), ("16 Jan", "blue"), ("17 Jan", "mint"), ("24 Jan", "gold"), ("1 Feb", "blue"))):
        k.block(1.22, .8, (-2.6 + i * 1.36, -1.35, 0), c, None, d, d=.8, size=.4)


def firm(month, day, col, seed, floors, wide=1.45):
    def scene(k):
        k.tower((1.75, .9, 0), wide, floors, 1.4, "slate", -8, seed=seed)
        k.tower((3.0, 2.2, 0), 1.1, floors - 3, 1.2, "ink", -8, lit=.35, seed=seed + 3)
        k.calendar((-1.15, -.5, 0), month, day, 3.0, 8, col)
    return scene


def s7(k):
    k.sheet((-1.45, .2, 0), 3.0, 12, hot=5)
    for i, (n, t, c) in enumerate((("1", "A number in every line", "gold"), ("2", "Newest job first", "mint"), ("3", "Ask for a proofread", "blue"))):
        z = 2.9 - i * 1.4
        k.box(3.5, .6, 1.2, (1.65, -.3, z), "slate", bevel=.1)
        k.block(.85, 1.2, (.3, -.4, z), c, None, n, d=.8, size=.6)
        k.text(t, (2.05, -.63, z + .6), .3, "white", width=2.35)


FC = dict(across=7.9, look=(.3, 0, 1.95))
SLIDES = [
    dict(head="Applying for 2027 or 2028?", accent="5 deadlines are close.", col="gold", size=80, scene=s1, cam=dict(across=8.0, drop=.1, look=(-.1, 0, 1.9))),
    dict(head="Perella Weinberg", accent="closes 5 January.", col="coral", size=80, sub="2028 Advisory Summer Analyst. New York, Chicago, Florida, Los Angeles, San Francisco.", scene=firm("JAN", 5, "coral", 2, 9), cam=FC),
    dict(head="Deutsche Bank", accent="closes 16 January.", col="blue", size=80, sub="2027 Summer Internship, early recruitment. New York, Chicago, San Francisco.", scene=firm("JAN", 16, "blue", 5, 10, 1.6), cam=FC),
    dict(head="Perella Weinberg", accent="closes 17 January.", col="mint", size=80, sub="2028 Capital Markets Advisory Summer Analyst, New York.", scene=firm("JAN", 17, "mint", 8, 8), cam=FC),
    dict(head="Wells Fargo", accent="closes 24 January.", col="gold", size=80, sub="2028 Investment Banking internship. Charlotte and New York.", scene=firm("JAN", 24, "gold", 11, 10, 1.7), cam=FC),
    dict(head="Citi, New York,", accent="closes 1 February.", col="blue", size=80, sub="2028 Investment Banking Summer Analyst. The date is the bank's own estimate.", scene=firm("FEB", 1, "blue", 14, 9), cam=FC),
    dict(head="Before you send it,", accent="fix the page.", col="mint", save=True, scene=s7, cam=dict(across=7.8), note="Apply before the last night. Windows can close early."),
    products.slide(PRODUCT, "Your resume", "goes first."),
]
CAPTION = """5 investment banking internship deadlines, all by 1 February.

Perella Weinberg, 2028 US Advisory Summer Analyst: 5 January
Deutsche Bank, 2027 US Summer Internship, early recruitment: 16 January
Perella Weinberg, 2028 Capital Markets Advisory, New York: 17 January
Wells Fargo, 2028 Investment Banking, Charlotte and New York: 24 January
Citi, 2028 Investment Banking, New York: 1 February, the bank's own estimate

Dates are from each firm's careers page, read on 30 and 31 December 2026. They can change. Some windows close early, before the date on the page, so open the firm's own site first and don't plan around the last night.

Resume first. Our resume and networking pack has templates, 40 bullets rewritten and 20 emails, $12. Link in bio.

Know someone who's applying? Send it.

Not affiliated with any of these firms.

#investmentbanking #summeranalyst #internship #ibrecruiting"""
