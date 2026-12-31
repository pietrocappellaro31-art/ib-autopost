"""The two daily Stories of @investmentbankinginterviews (Pietro, 30 Dec 2026), three frames each.

    python3 build/product_stories.py            render every set and rewrite product_stories.json
    python3 build/product_stories.py lbo-irr    render only the named sets (the json is always rewritten in full)

  EVERGREEN  the question Story: an interview question, its worked answer, the product it belongs to.
  OPENINGS   the opening Story: an internship from docs/growth/recruiting-calendar.json, what to have ready, the product that fits.
             publish.py never shows one whose firm's page was last read more than 8 days before, or whose date has gone by.

Guide: docs/production/product-stories.md. Prices and titles come from site/content.py, never typed here. The API takes no
stickers, so frame 3 sends people to the bio link (/links/, whose first block is the shop). Text stays inside y 250 to 1650."""
import datetime as dt
import html
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
from content import BUNDLE_KEY, GUARANTEE_DAYS, GUIDES, PRODUCTS  # noqa: E402

FONTS = ROOT / "build" / "fonts"
PV = ROOT / "site" / "static" / "img" / "pv"
OUT = ROOT / "images" / "product-stories"
PLAN = ROOT / "product_stories.json"
CAL = ROOT / "docs" / "growth" / "recruiting-calendar.json"
START = "2026-12-30"
P = {p["key"]: p for p in PRODUCTS}
G = {g["slug"]: g for g in GUIDES}
SUM = sum(int(p["price"][1:]) for p in PRODUCTS if p["key"] != BUNDLE_KEY)

# product: pages shown on frame 3 (front, behind) and three facts
SHOW = {
    "tech-400": (["technical-interview-playbook-cover", "technical-interview-playbook-3"], ["650 questions with model answers", "Study plans for 30, 14 or 7 days", "Three full practice interviews"]),
    "behavioral": (["behavioral-question-bank-1", "behavioral-question-bank-2"], ["180 fit questions", "What each one is really asking", "Sample answers to learn from"]),
    "lbo": (["lbo-model-1", "lbo-model-3"], ["Three deals in Excel", "Practice and solved versions", "Ten paper LBOs with answers"]),
    "resume": (["resume-networking-pack-1", "resume-networking-pack-2"], ["Resume templates in Word", "40 bullets, before and after", "20 networking emails"]),
    BUNDLE_KEY: (["technical-interview-playbook-cover", "lbo-model-1", "behavioral-question-bank-1", "resume-networking-pack-1"], ["Playbook and behavioral bank", "LBO model in Excel", "Resume and email pack"]),
    "dcf": (["dcf-1", "dcf-2"], ["The five-step answer", "A full worked example", "Eight follow-ups, answered"]),
    "three-statements": (["three-statements-1", "three-statements-3"], ["The sixty-second answer", "Six walk-throughs", "Six follow-ups, answered"]),
    "why-ib": (["why-ib-1", "why-ib-2"], ["Origin, fit, proof", "Two worked examples", "A worksheet for your answer"]),
}

# ---- the numbers, recomputed so a wrong answer cannot render ----
assert round(-10 * .75 + 10, 2) == 2.5                                  # depreciation
assert round(((570 / 250) ** .2 - 1) * 100) == 18                       # LBO IRR
assert round(100 / 13, 1) == 7.7 and 100 / 20 == 5.0                    # P/E of 13x bought with 20x stock
assert 100 + 10 - 10 * 30 / 50 == 104 and 104 * 50 == 5200              # treasury stock method
assert 1000 - (600 - 300) == 700 and 700 / 400 == 1.75                  # debt paydown
assert SUM == 84 and P[BUNDLE_KEY]["price"] == "$69"

# id: product, question, context, big answer, rows (label, value), the point, line above the product
EVERGREEN = {
    "pb-depreciation": ("tech-400", "Depreciation goes up $10. What happens to cash?", "Tax rate 25%", "Up $2.50",
        [("Net income", "- $7.50"), ("Add back depreciation", "+ $10.00"), ("Cash", "+ $2.50")],
        "Depreciation costs no cash. It only cuts the tax bill.", "That was 1 of 650."),
    "lbo-irr": ("lbo", "A fund puts in $250M and gets back $570M in year 5. What's the IRR?", "No calculator", "About 18%",
        [("Money multiple", "2.28x"), ("2.0x in 5 years", "14.9%"), ("2.5x in 5 years", "20.1%")],
        "Learn the two anchors, then land between them.", "Can you build the model behind it?"),
    "fit-failed": ("behavioral", "Tell me about a time you failed.", "You have 90 seconds", "Own it, fix it",
        [("1", "A real mistake, and yours"), ("2", "What it cost, in one line"), ("3", "What you changed"), ("4", "Proof that it worked")],
        "\u201cI work too hard\u201d isn't a failure.", "180 fit questions, with samples."),
    "free-dcf": ("dcf", "Walk me through a DCF.", "Out loud, in 90 seconds", "Five steps",
        [("1", "Project free cash flow"), ("2", "Add a terminal value"), ("3", "Discount both at the WACC"), ("4", "Sum: enterprise value"), ("5", "Less net debt, per share")],
        "Say it in this order every time.", "Get the full answer, free."),
    "cv-bullet": ("resume", "\u201cResponsible for making drinks and serving customers.\u201d Would you call this person?", "A real job, a weak bullet", "Now read this",
        [("Before", "Responsible for making drinks"), ("After", "Served 90 to 110 customers per shift and trained five new hires")],
        "\u201cResponsible for\u201d describes the job. The number describes you.", "39 more bullets, before and after."),
    "pb-accretion": ("tech-400", "Buyer trades at 20x earnings. It pays 13x for a target, all in stock. Accretive?", "Ignore synergies", "Accretive",
        [("Target earns, per $1 paid", "7.7%"), ("Buyer's stock costs", "5.0%"), ("The gap goes to", "EPS")],
        "You pay with the expensive share to buy the cheap one.", "69 M&A questions inside."),
    "all-four": (BUNDLE_KEY, "Between you and an offer there are four tests. Which one is your weakest?", "Be honest", "Four tests",
        [("1", "The resume that gets the call"), ("2", "The fit questions"), ("3", "The technicals"), ("4", "The modeling test")],
        "One weak round can end it.", "Prepare for all four."),
    "pb-options": ("tech-400", "100 shares at $50. 10 options, strike $30. How many diluted shares?", "Treasury stock method", "104",
        [("Cash from options", "$300"), ("Shares bought back", "6"), ("Net new shares", "4"), ("Equity value", "$5,200")],
        "110 is the trap. The buyback is the question.", "That was 1 of 650."),
    "free-statements": ("three-statements", "You buy $100 of inventory with cash. What happens to net income?", "All three statements", "Nothing",
        [("Income statement", "No change"), ("Cash", "- $100"), ("Inventory", "+ $100")],
        "It becomes a cost only when you sell it.", "Six walk-throughs, free."),
    "lbo-paydown": ("lbo", "Same EBITDA. Same multiple. Can a buyout still make money?", "Bought for $1,000M, $600M of it debt", "Yes, 1.75x",
        [("Equity in", "$400M"), ("Debt repaid", "$300M"), ("Equity out", "$700M")],
        "Cash flow pays the lenders. The owners keep the difference.", "See it move in Excel."),
    "fit-disagree": ("behavioral", "Tell me about a time you disagreed with a teammate.", "Under two minutes", "Four beats",
        [("1", "Situation, in one sentence"), ("2", "Tension, fair to both sides"), ("3", "Action, most of the answer"), ("4", "Result, and what you'd repeat")],
        "They're checking how you disagree, never who was right.", "That was 1 of 180."),
    "pb-ev": ("tech-400", "A company borrows $100M and keeps the cash. What happens to enterprise value?", "Say it in one word", "Nothing",
        [("Debt", "+ $100M"), ("Cash", "+ $100M"), ("Net debt", "No change")],
        "How you fund a business doesn't change what the business is worth.", "650 questions, all answered."),
    "cv-email": ("resume", "Cold email to an analyst. What do you ask for?", "You get one shot", "15 minutes",
        [("Not", "\u201cCan you refer me?\u201d"), ("Ask", "A 15 minute call"), ("Why them", "One detail from their path")],
        "A small ask with a clear end is easy to say yes to.", "20 emails, already written."),
    "free-why": ("why-ib", "Why investment banking?", "Expect this one", "Three parts",
        [("Origin", "The moment that pointed you here"), ("Fit", "Why banking in particular"), ("Proof", "What you've already done")],
        "About a minute, and only you could say it.", "Write yours tonight, free."),
}
assert set(k for k, *_ in EVERGREEN.values()) == set(SHOW)

READY = {   # what to have ready: label at the top, big line, three rows
    "apply": ("Before you apply", "One page", [("1", "A number in every bullet"), ("2", "Newest job first"), ("3", "Proofread by somebody else")]),
    "people": ("Before you apply", "Two people", [("1", "Find two analysts in the group"), ("2", "Ask each for 15 minutes"), ("3", "Use what you learn in your answer")]),
    "tech": ("Before the interview", "Three answers", [("1", "How the statements link"), ("2", "Walk me through a DCF"), ("3", "Enterprise value or equity value?")]),
    "fit": ("Before the interview", "Three stories", [("1", "A team under pressure"), ("2", "A mistake you fixed"), ("3", "Why this firm, and why now")]),
    "model": ("Before the final round", "One model", [("1", "Sources and uses"), ("2", "Debt paid down each year"), ("3", "IRR and money multiple")]),
    "all": ("Before you apply", "Four things", [("1", "A resume that gets read"), ("2", "Your fit stories"), ("3", "Your technicals"), ("4", "A model you can explain")]),
    "track": ("The method", "Three habits", [("1", "Check each firm's own page weekly"), ("2", "Write down every closing date"), ("3", "Apply before the last week")]),
}
# One a day. id: firm and programme exactly as in the calendar, date line, short programme line, READY key, product, the point, line above
# the product, and "on" (Eastern date) only for a Story that must run on one day. publish.py takes that day's "on" set first, then the
# valid set that has waited longest, in this order: keep the soonest closing date first.
OPENINGS = {
    "open-pwp-advisory": ("Perella Weinberg Partners", "2028 US Advisory Summer Analyst (NY, CHI, FL, LA, SF)", "closes 5 January",
        "2028 US Advisory Summer Analyst", "apply", "resume", "Send it before the last night.", "Fix the page before you send it.", None),
    "open-gs-day": ("Goldman Sachs", "2028 Summer Analyst Program", "opens today",
        "2028 Summer Analyst Program, Americas, select businesses", "all", BUNDLE_KEY, "Start before the crowd does.", "From the resume to the final round.", "2027-01-01"),
    "open-db-early": ("Deutsche Bank", "US 2027 Summer Internship Early Recruitment (New York, Chicago, San Francisco; IB FIC, IBCM Coverage, IBCM Capital Markets)", "closes 16 January",
        "2027 Summer Internship, US early recruitment", "fit", "behavioral", "Practice saying them, not reading them.", "Fit questions decide close calls.", None),
    "open-pwp-cma": ("Perella Weinberg Partners", "2028 Capital Markets Advisory Summer Analyst (NY)", "closes 17 January",
        "2028 Capital Markets Advisory Summer Analyst, New York", "people", "resume", "A name in your answer beats an adjective.", "20 emails, already written.", None),
    "open-wf-ib": ("Wells Fargo", "2028 Investment Banking Summer Internship - Early Careers (Charlotte, New York)", "closes 24 January",
        "2028 Investment Banking Summer Internship. It may close early", "tech", "tech-400", "Start now, not when the invite arrives.", "Be ready before they call.", None),
    "open-wf-chi": ("Wells Fargo", "2028 Investment Banking Summer Internship - Early Careers (Chicago/DC)", "closes 24 January",
        "2028 Investment Banking Summer Internship, Chicago and Washington, DC. It may close early", "fit", "behavioral", "Write them down, then say them out loud.", "180 fit questions, with samples.", None),
    "open-citi-ib": ("Citi", "Banking - Investment Banking, Summer Analyst, New York - US 2028", "closes 1 February",
        "2028 Investment Banking Summer Analyst, New York. The date is the bank's own estimate", "all", BUNDLE_KEY, "You have weeks. Use them.", "One set for the whole season.", None),
    "open-citi-sf": ("Citi", "Banking - Investment Banking, Summer Analyst, San Francisco Technology - US, 2028", "closes 1 February",
        "2028 Investment Banking Summer Analyst, San Francisco Technology. The date is the bank's own estimate", "model", "lbo", "If you can build it, you can explain it.", "Three deals to practice on.", None),
    "open-citi-chi": ("Citi", "Banking - Investment Banking, Summer Analyst, Chicago - US, 2028", "closes 1 February",
        "2028 Investment Banking Summer Analyst, Chicago. The date is the bank's own estimate", "tech", "three-statements", "Start with how the statements link.", "Get that answer today, free.", None),
    "open-citi-latam": ("Citi", "Banking - Capital Markets LatAm, Summer Analyst, New York City - US, 2028", "closes 1 February",
        "2028 Capital Markets LatAm Summer Analyst, New York. The date is the bank's own estimate", "tech", "dcf", "Say each one out loud today.", "Start with the DCF, free.", None),
    "open-barclays-sf": ("Barclays", "Banking Analyst Summer Internship Program 2028 San Francisco", "is open",
        "2028 Banking Analyst Summer Internship, San Francisco. No closing date given", "model", "lbo", "No date means it can close any day.", "Build it once before they ask.", None),
    "open-barclays-hou": ("Barclays", "Banking Analyst Summer Internship Program 2028 Houston", "is open",
        "2028 Banking Analyst Summer Internship, Houston. No closing date given", "tech", "tech-400", "No date means it can close any day.", "650 answers inside.", None),
    "open-barclays-st": ("Barclays", "Sales, Trading and Structuring Analyst Summer Internship Program 2028 New York", "is open",
        "2028 Sales, Trading and Structuring Analyst Summer Internship, New York. No closing date given", "apply", "resume", "No date means it can close any day.", "Fix the page first.", None),
    "open-db-london": ("Deutsche Bank", "September 2027 Seasonal Internship, London", "opens 1 February",
        "September 2027 Seasonal Internship, London", "people", "why-ib", "Do this before it opens.", "Get your answer ready, free.", None),
}
# posts only if no opening above is valid that day, so a day is never empty and a stale date is never shown
FALLBACK = ("open-track", ("Do you know which internships are open today?", "Most have one short window"), "track", "resume", "Our recruiting calendar is in the bio link too.", "Have the page ready first.")


def rows():
    return {(f["firm"], p["name"]): p for f in json.loads(CAL.read_text())["firms"] for p in f["programmes"]}


def nice(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d:%B}"


CSS = """
@font-face{font-family:BrandSerif;src:url(FONTS/serif700.woff2);font-weight:700}
@font-face{font-family:Sans;src:url(FONTS/sans400.woff2);font-weight:400}@font-face{font-family:Sans;src:url(FONTS/sans500.woff2);font-weight:500}@font-face{font-family:Sans;src:url(FONTS/sans600.woff2);font-weight:600}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:Sans;position:relative}
.ink{background:#0A0A0A;color:#fff}.paper{background:#F7F5F2;color:#0A0A0A}.red{background:#D93A12;color:#fff}
.sf{position:absolute;left:84px;right:84px;top:256px;bottom:276px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:baseline;font-weight:600;font-size:32px}
.top b{font-family:BrandSerif;font-size:54px;letter-spacing:-.03em}.top i{font-style:normal;color:#D93A12}.red .top i{color:#0A0A0A}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center}
h1{font-family:BrandSerif;font-weight:700;letter-spacing:-.03em;line-height:1.06;text-wrap:balance}
.ctx{display:inline-block;align-self:flex-start;font-weight:600;font-size:36px;border:3px solid currentColor;border-radius:99px;padding:12px 30px;margin-bottom:44px}
.next{font-weight:600;font-size:38px}
.big{font-family:BrandSerif;font-weight:700;letter-spacing:-.035em;line-height:1;color:#5EC8B4;margin-bottom:52px}
.r{display:flex;justify-content:space-between;gap:36px;align-items:baseline;border-top:3px solid rgba(255,255,255,.22);padding:26px 0;font-size:43px;line-height:1.25}
.r span{color:#C9C4BC;flex:none;max-width:62%}.r strong{font-weight:600;text-align:right}
.st .r{justify-content:flex-start}.st .r span{color:#5EC8B4;font-weight:600;min-width:var(--w)}.st .r strong{text-align:left;font-weight:500}
.pt{font-size:46px;line-height:1.3;font-weight:500;margin-top:40px;text-wrap:balance}
.art{position:relative;height:600px;margin:36px 0 34px}.art img{position:absolute;border-radius:10px;box-shadow:0 26px 60px rgba(0,0,0,.42);height:100%;width:auto;top:0}
.nm{font-weight:600;font-size:50px;line-height:1.12}.pr{font-family:BrandSerif;font-weight:700;font-size:112px;letter-spacing:-.04em;line-height:.9;text-align:right;white-space:nowrap}
.pr small{display:block;font:600 30px/1.2 Sans;letter-spacing:0;margin-top:14px}
.fx{font-size:36px;line-height:1.42;margin-top:20px}
.cta{background:#0A0A0A;color:#fff;border-radius:99px;text-align:center;font-weight:600;font-size:48px;padding:30px;margin-top:auto}
.url{text-align:center;font-size:32px;font-weight:500;margin-top:20px}
.firm{font-family:BrandSerif;font-weight:700;letter-spacing:-.035em;line-height:1;text-wrap:balance}.src{font-size:32px;line-height:1.4}
"""
TOP = '<div class="top"><b>IB<i>.</i></b><span>{}</span></div>'
E = html.escape


def size(text, steps):
    return next(px for n, px in steps if len(text) <= n)


def f_question(q, ctx):
    s = size(q, [(32, 138), (52, 116), (74, 98), (999, 86)])
    return "paper", f'{TOP.format("Interview question")}<div class="mid"><span class="ctx">{E(ctx)}</span><h1 style="font-size:{s}px">{E(q)}</h1></div><p class="next">Answer it out loud, then tap.</p>'


def f_opening(firm, when, prog, src):
    return "paper", (f'{TOP.format("Applications")}<div class="mid"><p class="firm" style="font-size:{size(firm, [(14, 150), (999, 124)])}px">{E(firm)}</p>'
                     f'<p class="firm" style="font-size:92px;color:#D93A12;margin-top:22px">{E(when)}.</p><p class="pt">{E(prog)}.</p></div><p class="src">{E(src)}</p>')


def f_answer(big, rr, point, label):
    steps = rr[0][0] in ("1", "Origin", "Before", "Not")
    w = {"1": 54, "Origin": 160, "Before": 170, "Not": 200}.get(rr[0][0], 0)
    body = "".join(f"<div class='r'><span>{E(a)}</span><strong>{E(b)}</strong></div>" for a, b in rr)
    return "ink", f'{TOP.format(label)}<div class="mid {"st" if steps else ""}" style="--w:{w}px"><p class="big" style="font-size:{size(big, [(9, 190), (12, 158), (999, 132)])}px">{E(big)}</p>{body}<p class="pt">{E(point)}</p></div>'


def f_product(key, line):
    pics, facts = SHOW[key]
    item, free = P.get(key) or G[key], key in G
    if len(pics) == 4:
        pos = [(0, 0), (1, 160), (2, 320), (3, 488)]
        art = "".join(f'<img src="{(PV / (n + "-l.webp")) if (PV / (n + "-l.webp")).exists() else PV / (n + ".webp")}" style="left:{x}px;z-index:{9 - i};outline:3px solid #F7F5F2">' for (i, x), n in zip(pos, pics))
    else:
        src = [(PV / f"{n}-l.webp") if (PV / f"{n}-l.webp").exists() else PV / f"{n}.webp" for n in pics]
        art = f'<img src="{src[1]}" style="right:36px;transform:rotate(4deg)"><img src="{src[0]}" style="left:36px;transform:rotate(-2deg)">'
    small = "by email" if free else (f"not ${SUM} one by one" if key == BUNDLE_KEY else "one payment")
    price = "Free" if free else item["price"]
    cta = "Get it free: link in our bio" if free else "Buy it: link in our bio"
    under = "ib-interviews.pages.dev/shop" + ("" if free else f"  ·  {GUARANTEE_DAYS}-day money-back guarantee")
    return "red", (f'{TOP.format("Free guide" if free else "Download it today")}<h1 style="font-size:{size(line, [(24, 88), (999, 72)])}px;margin-top:36px">{E(line)}</h1><div class="art">{art}</div>'
                   f'<div style="display:flex;justify-content:space-between;gap:30px;align-items:flex-start"><div><p class="nm">{E(item["title"].rstrip("."))}</p><p class="fx">{"<br>".join(map(E, facts))}</p></div>'
                   f'<p class="pr">{E(price)}<small>{E(small)}</small></p></div><p class="cta">{E(cta)}</p><p class="url">{E(under)}</p>')


def sets():
    out = {}
    for k, (key, q, ctx, big, rr, pt, line) in EVERGREEN.items():
        out[k] = [f_question(q, ctx), f_answer(big, rr, pt, "The answer"), f_product(key, line)]
    cal = rows()
    for k, (firm, name, when, prog, ready, key, pt, line, on) in OPENINGS.items():
        r = cal[(firm, name)]
        assert r["timing"] == "dated" and not r["verify"] and r["status"] not in ("closed", "page not readable"), k
        if when == "is open":
            assert r["status"] in ("open", "rolling") and not r["closes_iso"], k
        else:
            iso = r["closes_iso"] if when.startswith("closes") else r["opens_iso"]
            assert iso and (when.endswith(" " + nice(iso)) or (when == "opens today" and iso == on)), (k, iso, when)
        src = f"From the firm's own careers page, read on {nice(r['checked'])}. We're not affiliated with {firm}."
        label, big, rr = READY[ready]
        out[k] = [f_opening(firm, when, prog, src), f_answer(big, rr, pt, label), f_product(key, line)]
    k, (q, ctx), ready, key, pt, line = FALLBACK
    label, big, rr = READY[ready]
    out[k] = [f_question(q, ctx), f_answer(big, rr, pt, label), f_product(key, line)]
    for k, frames in out.items():
        assert "\u2014" not in str(frames), k
    return out


def plan():
    cal = rows()
    names = lambda k: [f"product-stories/{k}-{i}.jpg" for i in (1, 2, 3)]
    old = json.loads(PLAN.read_text()) if PLAN.exists() else {}

    def opening(k, v):
        r = cal[(v[0], v[1])]
        last = r["closes_iso"] if v[2].startswith("closes") else (dt.date.fromisoformat(r["opens_iso"]) - dt.timedelta(1)).isoformat() if v[2].startswith("opens ") and not v[8] else None
        return dict(id=k, product=v[5], images=names(k), on=v[8], checked=r["checked"], last_day=last, source=r["source_url"])
    data = dict(_about="Two daily Stories, read by publish.py: question (evergreen) and opening. enabled=false stops both. Written by build/product_stories.py; guide: docs/production/product-stories.md",
                enabled=old.get("enabled", True), start=START, question_et="12:00", opening_et="15:00",
                evergreen=[dict(id=k, product=v[0], images=names(k)) for k, v in EVERGREEN.items()],
                openings=[opening(k, v) for k, v in OPENINGS.items()],
                opening_fallback=dict(id=FALLBACK[0], product=FALLBACK[3], images=names(FALLBACK[0])))
    PLAN.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


CHECK = """() => {const bad=[];document.querySelectorAll('.sf *').forEach(n=>{const r=n.getBoundingClientRect();if(n.tagName==='IMG'){if(!n.naturalWidth)bad.push('image missing');return}
 if(r.width&&(r.left<60||r.right>1020||r.top<250||r.bottom>1650))bad.push(n.tagName+' '+[r.left,r.top,r.right,r.bottom].map(Math.round)+' '+n.textContent.slice(0,30))});
 const k=[...document.querySelector('.sf').children];for(let i=1;i<k.length;i++)if(k[i].getBoundingClientRect().top<k[i-1].getBoundingClientRect().bottom-1)bad.push('overlap '+k[i].textContent.slice(0,30));
 const m=document.querySelector('.mid');if(m&&m.scrollHeight>m.clientHeight+1)bad.push('middle too tall');return bad}"""


def render(only):
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / "build" / "out" / "product-stories"
    tmp.mkdir(parents=True, exist_ok=True)
    exe = "/opt/pw-browsers/chromium"
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {}))
        pg = b.new_page(viewport=dict(width=1080, height=1920))
        for k, frames in sets().items():
            if only and k not in only:
                continue
            for i, (ground, body) in enumerate(frames, 1):
                f = tmp / "frame.html"
                f.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("FONTS", str(FONTS))}</style><body class="{ground}"><div class="sf">{body}</div>')
                pg.goto(f.as_uri())
                pg.evaluate("Promise.all(['700 40px BrandSerif', '400 40px Sans', '500 40px Sans', '600 40px Sans'].map(f => document.fonts.load(f)))")
                assert pg.evaluate("[...document.fonts].every(f => f.status === 'loaded')"), "brand fonts did not load"
                bad = pg.evaluate(CHECK)
                assert not bad, (k, i, bad)
                pg.screenshot(path=str(OUT / f"{k}-{i}.jpg"), type="jpeg", quality=90)
            print(" ", k)
        b.close()


if __name__ == "__main__":
    render(sys.argv[1:])
    plan()
