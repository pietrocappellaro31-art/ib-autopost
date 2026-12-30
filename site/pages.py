"""The service pages (W8): start here, recruiting calendar, weekly brief, FAQ, links, legal and 404, plus the pages that
earn without a file of our own: mock interviews and recommended courses, and the page a buyer lands on after paying.
Facts come from data files (docs/growth/recruiting-calendar.json, docs/email/issues/*.md) or from content.py, never typed here."""
import html
import json
import re
import photos
from datetime import date
from pathlib import Path

import articles as A
import legal as L
import products as P
import questions as Q
from content import AFFILIATES, BRIEF_ISSUES, BUNDLE_KEY, EMAIL, FAQ, GUARANTEE_DAYS, INSTAGRAM, REELS

E = html.escape
REPO = Path(__file__).resolve().parent.parent
CAL = REPO / "docs" / "growth" / "recruiting-calendar.json"
ISSUES = REPO / "docs" / "email" / "issues"


def hero(kicker, right, h1, lead, extra="", cls="", photo=None):
    """photo: one of photos.PLAIN behind the headline, on black."""
    if photo:
        return (f'<section class="phb s--night {"phb--who" if photo.startswith("study") else ""} {cls}" data-noreveal>{photos.back(photo, f"phb__i--{photo}")}<div class="wrap"><p class="label">{E(kicker)} · {E(right)}</p>'
                f'<h1 data-split>{h1}<span class="dot">.</span></h1><p class="lead">{lead}</p>{extra}</div></section>')
    return (f'<section class="pg-h {cls}" data-noreveal><div class="wrap"><p class="label pg-h__top"><span>{E(kicker)}</span><span>{E(right)}</span></p>'
            f'<h1 data-split>{h1}<span class="dot">.</span></h1><p class="lead">{lead}</p>{extra}</div></section>')


def crumbs(G, name, path):
    return Q.crumbs_ld(G, [("Home", "/"), (name, path)])


# ---------- start here ----------
ROUTES = [
    ("Student", "You are going for a first internship or analyst role.", "Learn how the statements link before anything else. Every technical question builds on it.",
     "three-statements", "three-financial-statements", "walk-me-through-the-three-financial-statements", "tech-400"),
    ("Master's or MBA", "You are recruiting on a short timeline.", "Valuation comes up early for you. Get the DCF answer tight, then widen out from it.",
     "dcf", "walk-me-through-a-dcf", "how-do-you-value-a-company", "all-access"),
    ("Career switcher", "You are moving into banking from another field.", "Your story is the first test. Have a clear answer to why banking, and why now.",
     "why-ib", "why-investment-banking", "walk-me-through-your-resume", "behavioral"),
]
WHEN = [("New to finance", "See how a bank, a fund and a stock exchange fit together before you learn any formulas.", "/who-does-what/", "Follow one deal"),
        ("A month or more", "Follow the 30-day plan from day 1.", "/superday-prep/", "Open the plan"),
        ("Two weeks", "Go topic by topic through the question bank, weakest topic first.", "/questions/", "Open the question bank"),
        ("A few days", "Tighten the four answers that open most interviews, then run one mock.", "/mock-interviews/", "Run a mock interview"),
        ("Tonight", "Say the DCF answer out loud until it takes under two minutes.", "/questions/walk-me-through-a-dcf/", "Practice the answer")]


def start_body(G):
    qs, arts = Q.load()["qs"], {a["slug"]: a for a in A.load()}
    cols = ""
    for i, (who, line, advice, g, art, q, p) in enumerate(ROUTES, 1):
        g, p, a = G.GUIDE_BY[g], G.PROD_BY[p], arts[art]
        steps = [("Read", f"/guides/{g['slug']}/", g["title"].rstrip(".?"), f"Free guide, {dict(g['meta'])['Length']}"),
                 ("Understand", A.href(art), a["h1"], f"Article, {A.mins(a)} minutes"),
                 ("Practice", Q.href(q), qs[q]["question"], "Free question page"),
                 ("Go further", P.href(p), p["title"].rstrip("."), f'{p["kind"]}, {p["price"]}{"" if p.get("buy") else ", on sale soon"}')]
        lis = "".join(f'<li><a href="{h}"><span class="label">{k}</span><span class="t">{E(t)}</span><span class="m">{E(m)}</span></a></li>' for k, h, t, m in steps)
        cols += f'<div class="rt"><p class="label">Route {i:02d}</p><h2>{E(who)}</h2><p class="rt__l">{E(line)}</p><p>{E(advice)}</p><ol class="rt__s">{lis}</ol></div>'
    when = "".join(f'<li><span class="wh__t">{E(t)}</span><p>{E(d)}</p><a class="link" href="{h}">{E(c)}</a></li>' for t, d, h, c in WHEN)
    how = "".join(f'<li><span class="num">{i:02d}</span><p>{E(t)}</p></li>' for i, t in enumerate(
        ["Say the answer out loud before you read ours. Reading feels like knowing, and the interview will show the difference.",
         "Mark what you miss and come back to it the next day, not the same hour.",
         "Do every calculation on paper, with someone watching if you can."], 1))
    return (hero("Start here", "Three routes", "Pick your <em>starting</em> point", "Each route begins with something free and names the next step. Take the one that sounds like you.", photo="study-terrace")
            + f'<section class="alt"><div class="wrap"><div class="rts">{cols}</div></div></section>'
            + f'<section><div class="wrap">{G.s_head(1, "How long have you <em>got</em>?", "", "By time left")}<ul class="wh">{when}</ul></div></section>'
            + f'<section class="s--paper2"><div class="wrap">{G.s_head(2, "How to <em>practice</em>.", "", "Method")}<ol class="how3">{how}</ol></div></section>'
            + G.cta_band("dcf", 3) + crumbs(G, "Start here", "/start-here/"))


# ---------- recruiting calendar ----------
MONTHS = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def iso(s):
    try:
        return date.fromisoformat(s) if s else None
    except ValueError:
        return None


def nice(d):
    return f"{d.day} {d:%b %Y}"


LEVEL = {"summer_analyst": "Summer analyst", "full_time_analyst": "Full-time analyst", "insight": "Insight program", "off_cycle": "Off-cycle", "other": "Placement"}


def calendar_rows(today):
    """Dated, readable rows only (the file's own use rules). A row whose closing date has gone by leaves the open list."""
    d = json.loads(CAL.read_text())
    live, soon, gone = [], [], 0
    for f in d["firms"]:
        for p in f["programmes"]:
            if p["timing"] != "dated" or p["verify"] or p["status"] == "page not readable":
                continue
            o, c = iso(p["opens_iso"]), iso(p["closes_iso"])
            row = dict(firm=f["firm"], name=p["name"], region=p["region"], level=LEVEL.get(p["level"], "Program"), url=p["source_url"], checked=iso(p["checked"]), o=o, c=c)
            if (c and c < today) or p["status"] == "closed":
                gone += 1
            elif o and o > today:
                soon.append(row)
            elif p["status"] in ("open", "rolling") or (o and o <= today):
                live.append(row)
    live.sort(key=lambda r: (r["c"] or date.max, r["firm"]))
    soon.sort(key=lambda r: (r["o"], r["firm"]))
    return d, live, soon, gone


def calendar_body(G, today):
    d, live, soon, gone = calendar_rows(today)

    def table(rows, first):
        out = ""
        for r in rows:
            when = (f'<b>{nice(r["c"])}</b><span>closing date on the posting</span>' if r["c"] else "<b>No date given</b><span>apply early</span>") if first == "Closes" else (
                f'<b>{nice(r["o"])}</b><span>{"closes " + nice(r["c"]) if r["c"] else "no closing date given"}</span>')
            out += (f'<li class="cl"><div class="cl__w">{when}</div><div class="cl__f"><b>{E(r["firm"])}</b><span>{E(r["name"])}</span></div>'
                    f'<div class="cl__m"><span>{E(r["level"])}</span><span>{E(r["region"])}</span></div>'
                    f'<div class="cl__s"><a class="link" href="{E(r["url"])}" rel="nofollow noopener">Official page</a><span>Checked {nice(r["checked"])}</span></div></li>')
        return f'<ul class="cls">{out}</ul>'
    firms = "".join(f'<li><a href="{E(f["careers_url"])}" rel="nofollow noopener"><span class="t">{E(f["firm"])}</span><span class="m">{E(f["type"])}</span></a></li>' for f in d["firms"])
    checked = date.fromisoformat(d["checked"])
    s1 = (f'<section class="alt"><div class="wrap">{G.s_head(1, "Open <em>now</em>.", "Applications the firm itself lists as open, soonest closing date first. Firms can close early, so treat every date as the latest possible.", "Open")}{table(live, "Closes")}</div></section>'
          if live else "")
    s2 = f'<section><div class="wrap">{G.s_head(2, "Opening <em>next</em>.", "Opening dates the firm has published.", "Upcoming")}{table(soon, "Opens")}</div></section>' if soon else ""
    s3 = (f'<section class="s--paper2"><div class="wrap"><div class="two"><div>{G.s_head(3, "Every firm we <em>check</em>.", "", "Sources")}'
          f'<p>We read only the firms\' own careers pages. A date goes up when the page states it. Many of these firms publish no dates at all, so follow the link and look.</p>'
          f'{photos.pic("earth", False)}'
          f'<p class="fine">{gone} dated programs on our list have already closed and are not shown. Not affiliated with any firm listed. Confirm every date on the firm\'s own site before you apply.</p></div>'
          f'<ul class="fms">{firms}</ul></div></div></section>')
    form = (f'<div class="pg-form"><p class="kicker">Get told when dates go up</p>'
            f'{G.kit_form("brief", "Send me the weekly email", "New application windows go in our weekly interview-prep email. Unsubscribe any time.")}</div>')
    return (hero("Recruiting calendar", f"Last checked {nice(checked)}", "Application dates, from the <em>source</em>",
                 f"Investment banking programs at {len(d['firms'])} firms. Every date comes from the firm's own careers page, with the day we checked it.", form)
            + s1 + P.offer_section("resume", label="Before you apply") + s2 + s3 + G.cta_band("why", 4) + crumbs(G, "Recruiting calendar", "/calendar/"))


# ---------- the weekly brief ----------
def issue(name):
    t = (ISSUES / name).read_text()
    m = re.search(r"\n### 1\. .+?(?=\n(?:---|## |\*\*That's|That's))", t, re.S)
    stories = []
    for h, b in re.findall(r"### \d+\. (.+?)\n(.*?)(?=\n### \d+\. |\Z)", m.group(0), re.S):
        g = lambda k: re.search(rf"\*\*{k}:\*\*\s*(.+?)(?=\n\s*\n|\Z)", b, re.S).group(1)
        ask = g("You could be asked").strip()
        q, _, ans = ask.partition("\n")
        src = re.search(r"\*Sources?:\*\s*(.+)", b).group(1)
        stories.append(dict(h=h.strip().rstrip("."), what=" ".join(g("What happened").split()), why=" ".join(g("Why it matters").split()),
                            q=q.strip().strip('"\u201c\u201d'), a=" ".join(ans.split()), src=re.findall(r"\[([^\]]+)\]\(([^)]+)\)", src)))
    assert len(stories) == 5 and all(s["src"] and s["a"] and "[" not in s["what"] for s in stories), name
    return stories


def brief_body(G):
    name, week = BRIEF_ISSUES[-1]
    st = issue(name)
    items = ""
    for i, s in enumerate(st, 1):
        src = ", ".join(f'<a href="{E(u)}" rel="nofollow noopener">{E(n)}</a>' for n, u in s["src"])
        items += (f'<article class="nw"><p class="nw__n"><span class="num">{i:02d}</span></p><div class="nw__b"><h2>{E(s["h"])}<span class="dot">.</span></h2>'
                  f'<p>{E(s["what"])}</p><p><b>Why it matters.</b> {E(s["why"])}</p><p class="fine">Source: {src}</p></div>'
                  f'<details class="nw__q"><summary><span class="label">You could be asked</span>{E(s["q"])}</summary><p>{E(s["a"])}</p></details></article>')
    form = f'<div class="pg-form"><p class="kicker">Get it by email</p>{G.kit_form("brief", "Send me the brief", "One email a week. Unsubscribe any time.")}</div>'
    more = "".join(f'<li><a href="{Q.href(s)}"><span class="idx">{i}</span><span class="t">{E(Q.load()["qs"][s]["question"])}</span><span class="m"></span></a></li>' for i, s in enumerate(
        ["what-is-going-on-in-the-markets", "tell-me-about-a-deal-you-have-followed", "how-do-interest-rates-affect-valuations"], 1))
    return (hero("The weekly brief", week, "Five stories, five <em>questions</em>", "What happened in finance, why it matters and the question an interviewer could make of it. Answer it out loud, then open ours.", form, photo="riverside")
            + f'<section class="alt"><div class="wrap"><div class="nws">{items}</div><p class="fine nw__f">Compiled with AI assistance and checked against the linked sources. Not investment advice.</p></div></section>'
            + f'<section><div class="wrap">{G.s_head(1, "Talk about the <em>market</em>.", "The three market questions that come up most, with answers you can adapt.", "Practice")}<ul class="ix ix--sm">{more}</ul></div></section>'
            + P.offer_section("tech-400", 9, label="When the question turns technical") + G.cta_band("dcf", 2) + crumbs(G, "Weekly brief", "/news/"))


# ---------- FAQ ----------
FAQ_GROUPS = [("The free material", (0, 6)), ("Buying", (1, 2, 4)), ("About us", (3, 5, 7, 8))]


def faq_body(G):
    assert sorted(i for _, g in FAQ_GROUPS for i in g) == list(range(len(FAQ))), "every FAQ entry sits in one group"
    out = ""
    for n, (name, ids) in enumerate(FAQ_GROUPS, 1):
        t = "".join(f"<details><summary>{E(FAQ[i][0])}</summary>{''.join(f'<p>{a}</p>' for a in FAQ[i][1])}</details>" for i in ids)
        out += f'<div class="fq"><p class="label">{E(name)}</p><div>{t}</div></div>'
    ld = Q.ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", " ".join(a))}} for q, a in FAQ]})
    return (hero("FAQ", f"{len(FAQ)} answers", "Questions, <em>answered</em>", f'Something missing? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.')
            + f'<section class="alt"><div class="wrap">{out}</div></section>' + G.cta_band("dcf", 4) + ld + crumbs(G, "FAQ", "/faq/"))


# ---------- mock interviews ----------
MOCK = [("0 to 5", "Your story", "fit", ["walk-me-through-your-resume"]),
        ("5 to 9", "Motivation", "fit", ["why-investment-banking", "why-our-firm", "why-investment-banking-and-not-consulting"]),
        ("9 to 14", "Accounting", "accounting", None), ("14 to 19", "Valuation", "dcf", None), ("19 to 24", "Deals", "ma", None),
        ("24 to 27", "Markets", "markets", ["tell-me-about-a-deal-you-have-followed", "what-is-going-on-in-the-markets"]),
        ("27 to 30", "Your questions", "fit", ["do-you-have-any-questions-for-us"])]
SCORE = [("Structure", "You could write the answer down as three or four points."), ("Accuracy", "The numbers and the logic were right, first time or after one correction."),
         ("Length", "Under two minutes, and it stopped when it was done."), ("Delivery", "Clear, calm, no reading from memory."), ("Follow-up", "The second question got as good an answer as the first.")]


def mock_body(G):
    d = Q.load()
    order = {c["key"]: c["order"] for c in Q.cats()}
    pools = []
    for t, name, cat, slugs in MOCK:
        pool = slugs or order[cat] + (order["lbo"] if cat == "ma" else []) + (order["ev"] + order["valuation"] if cat == "dcf" else [])
        pools.append([[s, d["qs"][s]["question"]] for s in pool])
    rows = "".join(f'<li><span class="mk__t">{t}</span><span class="mk__k label">{E(name)}</span><a class="mk__q" data-mk="{i}" href="{Q.href(pool[0][0])}">{E(pool[0][1])}</a></li>'
                   for i, ((t, name, _, _), pool) in enumerate(zip(MOCK, pools)))
    score = "".join(f'<tr><th scope="row">{E(a)}<span>{E(b)}</span></th>' + "".join(f"<td>{n}</td>" for n in range(1, 6)) + "</tr>" for a, b in SCORE)
    js = ("<script>(function(){var P=" + json.dumps(pools, ensure_ascii=False).replace("</", "<\\/") + ";var b=document.querySelector('[data-mk-new]');if(!b)return;b.hidden=false;"
          "b.addEventListener('click',function(){P.forEach(function(p,i){var a=document.querySelector('[data-mk=\"'+i+'\"]'),x=p[Math.floor(Math.random()*p.length)];"
          "if(p.length>1)while(x[1]===a.textContent)x=p[Math.floor(Math.random()*p.length)];a.textContent=x[1];a.href='/questions/'+x[0]+'/'})})})();</script>")
    s1 = (f'<section class="alt"><div class="wrap">{G.s_head(1, "Thirty minutes, seven <em>questions</em>.", "Give this to a friend and let them ask. They can open each question for the model answer and the follow-ups.", "The running order")}'
          f'<ol class="mk">{rows}</ol><div class="actions" style="margin-top:32px"><button class="btn" type="button" data-mk-new hidden>Deal a new interview</button>'
          f'<button class="link pg-print" type="button" onclick="print()">Print it</button></div></div></section>')
    s2 = (f'<section><div class="wrap"><div class="two"><div>{G.s_head(2, "Score it <em>straight</em> away.", "", "The score sheet")}<p>Your friend circles a number for each answer while it is fresh. Anything at 3 or below goes on tomorrow\'s list.</p></div>'
          f'<div class="ar__tbl"><table class="sc"><thead><tr><th>Out of five</th><th colspan="5">Score</th></tr></thead><tbody>{score}</tbody></table></div></div></div></section>')
    b = G.PROD_BY["behavioral"]
    s3 = (f'<section class="s--paper2" id="alone"><div class="wrap"><div class="two"><div>{G.s_head(3, "No friend around? The page <em>asks</em>.", "", "Practice alone")}'
          f'<p>Seven questions, two minutes each. Answer out loud, then score yourself. At the end you see which answers to work on first. Nothing is saved or sent.</p></div>'
          f'<div class="panel solo" data-solo><div data-solo-in><p class="kicker">About 15 minutes</p><p class="solo__q">Find a quiet room and stand up if you can.</p>'
          f'<button class="btn" type="button" data-solo-go hidden>Start the interview</button><noscript><p>This part needs JavaScript. The seven questions above work without it.</p></noscript></div></div></div></div></section>')
    js += """<script>(function(){var r=document.querySelector('[data-solo]');if(!r)return;var box=r.querySelector('[data-solo-in]'),go=r.querySelector('[data-solo-go]'),P=__P__,N=__N__,i,qs,sc,t,left,end;
function el(tag,c,x){var e=document.createElement(tag);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function btn(c,x,f){var b=el('button',c,x);b.type='button';b.addEventListener('click',f);return b}
function link(q){var a=el('a','link','Read the model answer');a.href='/questions/'+q[0]+'/';a.target='_blank';a.rel='noopener';return a}
function clear(){clearInterval(t);box.textContent=''}
function mmss(s){return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function start(){qs=P.map(function(p){return p[Math.floor(Math.random()*p.length)]});sc=[];i=0;ask()}
function ask(){clear();var h=el('p','kicker','Question '+(i+1)+' of '+qs.length+' \u00b7 '+N[i]),q=el('p','solo__q',qs[i][1]),c=el('p','solo__t','2:00');q.tabIndex=-1;c.setAttribute('role','timer');
box.append(h,q,c,btn('btn','I have answered',score));end=Date.now()+120000;t=setInterval(function(){left=Math.max(0,Math.ceil((end-Date.now())/1000));c.textContent=left?mmss(left):"Time. Finish your sentence.";if(!left)clearInterval(t)},250);q.focus()}
function score(){clear();var q=el('p','solo__q','How good was that answer?');q.tabIndex=-1;var row=el('div','solo__s');for(var n=1;n<6;n++)(function(n){var b=btn('',n,function(){sc.push(n);i++;i<qs.length?ask():done()});b.setAttribute('aria-label',n+' out of 5');row.append(b)})(n);
box.append(el('p','kicker',qs[i][1]),q,row,el('p','fine','1 is lost, 5 is ready for the real thing.'),link(qs[i]));q.focus()}
function done(){clear();var tot=sc.reduce(function(a,b){return a+b},0),h=el('p','solo__q','You gave yourself '+tot+' out of '+qs.length*5+'.'),ul=el('ul','solo__l');h.tabIndex=-1;
var low=qs.map(function(q,k){return[sc[k],q]}).filter(function(x){return x[0]<4}).sort(function(a,b){return a[0]-b[0]});
low.forEach(function(x){var li=el('li'),a=el('a','',x[1][1]);a.href='/questions/'+x[1][0]+'/';li.append(a,el('span','',x[0]+' / 5'));ul.append(li)});
box.append(el('p','kicker','Done'),h,el('p','',low.length?'Work on these first, weakest at the top:':'Nothing below 4. Run it again with new questions.'));if(low.length)box.append(ul);box.append(btn('btn','Run it again',start));h.focus()}
go.hidden=false;go.addEventListener('click',start)})();</script>""".replace("__P__", json.dumps(pools, ensure_ascii=False).replace("</", "<\\/")).replace("__N__", json.dumps([m[1] for m in MOCK]))
    return (hero("Mock interviews", "Free, no sign-up", "Practice it the way it <em>happens</em>", "A full mock interview to run with a friend tonight: the questions, the timing and a score sheet.", photo="boardroom")
            + s1 + s2 + s3 + P.offer_section("behavioral", label="If the fit answers slipped") + G.cta_band("why", 4) + js + crumbs(G, "Mock interviews", "/mock-interviews/"))


# ---------- who does what ----------
DEAL = [  # one invented deal, followed from the first call to the stock exchange
    ("The bank finds the buyer", ("goldman", "jpmorgan"),
     "A family owns a company that makes bicycles. It earns $50 million a year before interest, tax and depreciation, and the family wants to sell. They hire an investment bank.",
     "The bank values the company, writes the sales documents, calls the likely buyers and runs the auction. The best offer is $500 million, ten times what the company earns. The bank is paid a fee when the deal closes. It never owns the company.",
     "Think of the agent who sells a house: they find the buyer and never live in it.", "walk-me-through-a-sell-side-process"),
    ("The fund buys it", ("blackstone",),
     "The buyer is a private equity fund. It invests money from pension funds, insurers and other large investors, and it wants to sell the company for more in about five years.",
     "The fund puts in $250 million of its own money and borrows the other $250 million. The company's cash pays the interest and slowly repays the loan.",
     "Think of buying an apartment to rent out: you pay half, the bank lends half, and the rent repays the loan.", "why-do-private-equity-firms-use-debt-in-an-lbo"),
    ("Banks arrange the loan", ("ubs", "ubs-door"),
     "Who lends $250 million? Often no single lender. A bank arranges the loan, then sells pieces of it to many investors.",
     "This is a different team from the one that sold the company. In an interview you may hear it called leveraged finance.",
     "Think of ten friends who each lend a little, so that no one loses everything if it goes wrong.", "what-are-the-debt-tranches-in-an-lbo"),
    ("The company goes public", ("nasdaq", "morgan-stanley", "times-square"),
     "Five years later the company earns $70 million and owes only $150 million. At the same ten times it is worth $700 million, so the owners' part is $550 million. The fund put in $250 million: 2.2 times its money.",
     "To sell, the fund can list the shares on a stock exchange. Banks set the price range and sell the shares to investors. The exchange is the place where they trade afterwards.",
     "The bank is the organizer who fills the market on the first day. The exchange is the market square.", "walk-me-through-an-ipo"),
]
KINDS = [("Investment bank", "Advises companies and raises money for them. Paid in fees.", "Goldman Sachs, J.P. Morgan, Morgan Stanley, UBS", "Accounting, valuation, mergers, your story"),
         ("Private equity firm", "Buys companies with investors' money and debt, then sells them.", "Blackstone, KKR", "LBOs, judging a business, past deals"),
         ("Consulting firm", "Advises on how a company runs: where to grow, what to cut. The output is a plan, not a deal.", "McKinsey, BCG", "Case interviews, your story"),
         ("Stock exchange", "Runs the market where shares are listed and traded.", "Nasdaq", "Rarely part of banking recruiting")]


def deal_body(G):
    assert 50 * 10 == 500 == 250 + 250 and 70 * 10 - 150 == 550 and 550 / 250 == 2.2
    qs, out = Q.load()["qs"], ""
    for i, (t, pics, a, b, like, q) in enumerate(DEAL, 1):
        ph = "".join(photos.pic(n) for n in pics)
        out += (f'<li class="dl"><div class="dl__p dl__p--{len(pics)}">{ph}</div><div class="dl__t"><p class="kicker">Step {i}</p><h2>{E(t)}</h2><p>{E(a)}</p><p>{E(b)}</p>'
                f'<p class="dl__k">{E(like)}</p><p class="dl__q"><span>They could ask</span><a class="link" href="{Q.href(q)}">{E(qs[q]["question"])}</a></p></div></li>')
    rows = "".join(f'<li><h3>{E(k)}</h3><p>{E(d)}</p><p><span>For example</span>{E(f)}</p><p><span>Interviews test</span>{E(iv)}</p></li>' for k, d, f, iv in KINDS)
    return (hero("One deal, four steps", "Free to read", "Who does what in a <em>deal</em>", "A bank, a fund, a lender and an exchange can all touch the same company. Follow one sale and you will know which is which.",
                 f'<p class="dl__n">{E(photos.NOTICE)}</p>')
            + f'<section class="alt"><div class="wrap"><ol class="dls">{out}</ol></div></section>'
            + f'<section><div class="wrap">{G.s_head(2, "Four kinds of <em>firm</em>.", "Know which one you are talking to before you walk in.", "Side by side")}<ul class="kd">{rows}</ul>'
              f'<div class="dl__mix"><h3>Blackstone or BlackRock?</h3><p>People mix them up in interviews. Blackstone is best known for buying companies and property with investors\' money. BlackRock mostly runs funds that hold shares and bonds, including index funds you can buy yourself.</p></div>'
              f'<div class="dl__co"><div class="dl__p dl__p--2">{photos.pic("mckinsey")}{photos.pic("bcg")}</div><div class="dl__t"><h3>Where do the consultants fit?</h3>'
              f'<p>Not in the sale itself. The owner might call consultants a year earlier to fix the factory, or the fund might call them after buying. Banks work on the transaction, consultants on the business.</p>'
              f'<p class="dl__q"><span>They could ask</span><a class="link" href="{Q.href("why-investment-banking-and-not-consulting")}">{E(qs["why-investment-banking-and-not-consulting"]["question"])}</a></p></div></div>'
              f'<p class="fine">Firm names belong to their owners. We are independent and not affiliated with any of them.</p></div></section>'
            + G.cta_band("dcf", 4) + crumbs(G, "Who does what in a deal", "/who-does-what/"))


# ---------- recommended courses ----------
FREE_PICKS = [
    ("Aswath Damodaran, NYU Stern: Valuation online class", "Twenty-five short webcasts of about 12 to 20 minutes, with slides, a test after each class and solutions.",
     "You want the theory behind a DCF from a professor who teaches it.", "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/webcastvalonline.htm"),
    ("U.S. Securities and Exchange Commission: Beginners' guide to financial statements", "A plain explanation of the balance sheet, income statement and cash flow statement.",
     "You have never read a set of accounts.", "https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements"),
    ("Yale School of Management: Investment banking interview guide", "A business school career office on how the process runs and what gets asked.",
     "You want the recruiting process from a school's side.", "https://cdo.som.yale.edu/blog/2026/05/01/investment-banking-interview-guide-process-tips-2026/"),
]


def course_link(c):
    if c["url"]:
        return (f'<a class="btn ghost" href="{E(c["url"])}" rel="sponsored nofollow noopener">See the course</a>'
                f'<p class="fine"><b>#ad</b> Affiliate link: if you buy, we earn a commission and you pay the same price.</p>')
    return f'<a class="btn ghost" href="{E(c["site"])}" rel="nofollow noopener">See the course</a><p class="fine">Ordinary link. We earn nothing from it.</p>'


def recommended_body(G):
    free = "".join(f'<li class="rc"><div><h3>{E(t)}</h3><p>{E(d)}</p></div><div><p class="label">Good if</p><p>{E(w)}</p><a class="link" href="{E(u)}" rel="noopener">Open it</a></div></li>' for t, d, w, u in FREE_PICKS)
    paid = "".join(f'<li class="rc"><div><h3>{E(c["name"])}</h3><p>{E(c["what"])}</p><p class="fine">{E(c["price"])}</p></div><div><p class="label">Good if</p><p>{E(c["good"])}</p><p class="label">Skip it if</p><p>{E(c["skip"])}</p>{course_link(c)}</div></li>' for c in AFFILIATES)
    live = any(c["url"] for c in AFFILIATES)
    note = ("Some links to paid courses are affiliate links, marked #ad. If you buy through one we earn a commission, at no extra cost to you. It does not change what we list."
            if live else "We have no paid links on this page today. If that changes, each one will be marked #ad next to the link.")
    return (hero("Recommended courses", "Other people's work", "What else is worth your <em>time</em>", "Good places to learn what an interview book can't teach you. Free ones first.", f'<p class="pg-note">{note}</p>')
            + f'<section class="alt"><div class="wrap">{G.s_head(1, "Start with <em>free</em>.", "Between them these cover the theory behind most technical questions.", "Free")}<ul class="rcs">{free}</ul></div></section>'
            + f'<section><div class="wrap">{G.s_head(2, "When paying makes <em>sense</em>.", "A course earns its price when you need to build models, not just talk about them.", "Paid")}<ul class="rcs">{paid}</ul></div></section>'
            + f'<section class="s--paper2"><div class="wrap"><div class="two"><div>{G.s_head(3, "How we <em>choose</em>.", "", "Our rules")}</div><ul class="rules"><li>We say who should skip it, not only who should buy it.</li><li>We describe what the provider\'s own page says is included, on the date we read it.</li>'
              f'<li>Nobody pays to be listed, and a commission never decides the order.</li><li>Our own products are on <a href="/library/">a separate page</a>, so you always know whose work you are looking at.</li></ul></div></div></section>'
            + G.cta_band("dcf", 4) + crumbs(G, "Recommended courses", "/recommended/"))


# ---------- after a purchase ----------
def order_body(G):
    b = G.PROD_BY[BUNDLE_KEY]
    steps = "".join(f'<li><span class="num">{i:02d}</span><div><h3>{E(a)}.</h3><p>{t}</p></div></li>' for i, (a, t) in enumerate([
        ("Open your receipt email", "Payhip sends it to the address you used at checkout. The download link is inside."),
        ("Save the files", "Download them to your computer and keep the email, so you can get them again."),
        ("Do ten questions today", "Open anywhere, cover the answers and say yours out loud. Mark the ones you miss.")], 1))
    from urllib.parse import quote
    others = ""
    for i, p in enumerate(P.IN_BUNDLE, 1):
        more, worth = P.rest_of_set(p)
        t = p["title"].rstrip(".")
        mail = f'mailto:{EMAIL}?subject={quote("Upgrade to the full set")}&amp;body={quote(f"I bought: {t}. Email address used at checkout: ")}'
        others += f'<li><a href="{mail}"><span class="idx">{i}</span><span class="t">I bought {E(t[0].lower() + t[1:] if t.startswith("The ") else "the " + (t if t.startswith("LBO") else t[0].lower() + t[1:]))}</span><span class="m">Add the rest for ${more} (${worth} one by one)</span></a></li>'
    return (f'<section class="ty" data-noreveal><div class="wrap"><p class="label">Order complete</p><h1 data-split>Thank you. Check your <em>email</em><span class="dot">.</span></h1>'
            f'<p class="lead">Your files are in the receipt Payhip has just sent you.</p><h2 class="vh">What to do now</h2><ol class="ty__steps">{steps}</ol>'
            f'<div class="ty__help"><p class="fine">No email after ten minutes? Look in spam, then write to <a href="mailto:{EMAIL}">{EMAIL}</a> with the address you paid with. You have {GUARANTEE_DAYS} days to change your mind: <a href="/refunds/">refund policy</a>.</p></div></div></section>'
            f'<section class="alt"><div class="wrap">{G.s_head(2, "The rest of the <em>set</em>.", f"What you just paid comes off the {b['price']} bundle. Tap the one you bought, send the email it opens, and we reply with your upgrade.", "If you need more")}'
            f'<ul class="ix ix--sm">{others}</ul></div></section>'
            f'<section><div class="wrap"><div class="two"><div>{G.s_head(3, "Now make a <em>plan</em>.", "", "Free")}<p>The 30-day plan tells you what to practice each day and links to the matching questions.</p><div class="actions"><a class="btn" href="/superday-prep/">Open the 30-day plan</a></div></div>'
            f'<div class="panel"><p class="kicker">Then test it</p><h3>Run a mock interview.</h3><p>Seven questions, thirty minutes and a score sheet. Bring a friend.</p><a class="link" href="/mock-interviews/">Mock interviews</a></div></div></div></section>')


def offer(G, key):
    """The one offer on a sign-up thank-you page: the paid tool that continues the guide, and the bundle beside it."""
    g = next((x for x in G.GUIDES if x["form"] == key), G.GUIDES[0])
    p, b = G.PROD_BY[g["next"] if g["next"] not in P.NOT_IN_BUNDLE else "tech-400"], G.PROD_BY[BUNDLE_KEY]
    on = p.get("buy")
    lead = "The guide covers one topic. This covers the rest, whenever you are ready." if on else "The guide covers one topic. This will cover the rest. It is not on sale yet, and you are already on the list that hears first."
    return (f'<section class="ty__offer"><div class="wrap">{G.s_head(3, "When you want <em>more</em>.", lead, "The full set")}<div class="two"><div class="vits vits--one">{P.vitrine(p, P.prod_no(p))}</div>'
            f'<div><p class="kicker">Or everything</p><h3>{E(b["title"])}</h3><p>{E(b["blurb"])}</p>{P.receipt()}<div class="actions" style="margin-top:24px"><a class="btn ghost" href="{P.href(b)}">About the bundle</a></div></div></div></div></section>')


# ---------- finance clubs and groups ----------
def clubs_body(G):
    from urllib.parse import quote
    n = Q.stats()["questions"]
    mail = f'mailto:{EMAIL}?subject={quote("Copies for a group")}&amp;body={quote("Club or school:" + chr(10) + "How many people:" + chr(10) + "Which products:" + chr(10) + "When you need them:" + chr(10))}'
    run = [("0 to 10 minutes", "One question on the board", "Pick a topic and give everyone two minutes to write an answer.", "/questions/", f"{n} free questions"),
           ("10 to 40 minutes", "Mock interviews in pairs", "One asks, one answers, then they swap. The kit has the order, the timing and a score sheet to print.", "/mock-interviews/", "The mock interview kit"),
           ("40 to 55 minutes", "The answers that slipped", "Collect the two questions most people missed and work them through together.", "/build-a-dcf/", "Build a DCF on the screen"),
           ("Last 5 minutes", "Homework", "Send members home with one day of the plan.", "/superday-prep/", "The 30-day plan")]
    steps = "".join(f'<li><span class="wh__t">{E(w)}</span><p><b>{E(t)}.</b> {E(d)}</p><a class="link" href="{h}">{E(c)}</a></li>' for w, t, d, h, c in run)
    return (hero("Clubs and groups", "For finance societies", "Run a session your members will <em>use</em>", "An hour of interview practice for any finance club, with free material. No account, no sponsor slide.",
                 '<div class="actions" style="margin-top:32px"><a class="btn" href="#session">See the session</a><a class="link" href="#copies">Copies for a group</a></div>', photo="study-group")
            + f'<section class="alt" id="session"><div class="wrap">{G.s_head(1, "One hour, <em>four</em> parts.", "Everything here opens in a browser. Put it on the screen, or let people follow on their phones.", "The free session")}<ul class="wh">{steps}</ul></div></section>'
            + f'<section id="copies"><div class="wrap"><div class="two"><div>{G.s_head(2, "Copies for the whole <em>group</em>.", "", "Paid products")}<p>Five people or more? Tell us how many copies you need and of what. We reply with one price for the group, and you pay once.</p>'
              f'<p class="fine">Each person gets a personal copy. Refunds work the same way as for a single order.</p></div>'
              f'<div class="panel"><p class="kicker">Group order</p><h3>Four lines are enough.</h3><p>Your club, how many people, which products and when you need them.</p><div class="actions" style="margin-top:20px"><a class="btn" href="{mail}">Ask for a group price</a><a class="link" href="/library/">See the products</a></div></div></div></div></section>'
            + G.cta_band("dcf", 3) + crumbs(G, "Clubs and groups", "/clubs/"))


# ---------- links page for the Instagram bio ----------
def links_body(G):
    g = G.GUIDES[0]
    items = [("/quiz/", "How ready are you?", "A two-minute quiz, free"), ("/questions/", "Interview questions", f'{Q.stats()["questions"]} answered, free'), ("/superday-prep/", "30-day Superday plan", "Free, saves your progress"), ("/free-guides/", "All free guides", "Three PDFs"),
             ("/calendar/", "Recruiting calendar", "From the firms' own pages"), ("/news/", "The weekly brief", "Five stories, five questions"), ("/mock-interviews/", "Mock interview kit", "Run one tonight"),
             ("/library/", "The library", "Everything, side by side")]
    lis = "".join(f'<li><a href="{h}"><span class="t">{E(t)}</span><span class="m">{E(m)}</span></a></li>' for h, t, m in items)
    # 30 Dec 2026 (Pietro: make buying easy): Story visitors land here, so the shop comes first and each button opens the checkout itself
    order = sorted((p for p in P.PRODUCTS if p.get("buy")), key=lambda p: p["key"] == BUNDLE_KEY)
    lines = {"tech-400": "650 technical questions, answered", "behavioral": "180 fit questions, with samples", "lbo": "Three LBOs in Excel, with a walk-through",
             "resume": "Resume templates and 20 emails", BUNDLE_KEY: f"All {len(P.IN_BUNDLE)} above, ${P.bundle_sum()} one by one"}
    shop = ""
    for p in order:
        pic = "" if p["key"] == BUNDLE_KEY else f'<img src="/img/pv/{P.front(p)}.webp" width="480" height="680" alt="">'
        shop += (f'<li class="{"lk__all" if not pic else ""}">{pic}<div><h3>{E(p["title"].rstrip("."))}</h3><p>{E(lines[p["key"]])}</p><a class="lk__in" href="{P.href(p)}">Look inside</a></div>'
                 f'<a class="btn btn--sm" href="{E(p["buy"])}" data-item="{p["slug"]}" aria-label="Buy {E(p["title"].rstrip("."))}, {E(p["price"])}">Buy {E(p["price"])}</a></li>')
    shop = (f'<div id="shop"><h2 class="lk__h">From the Stories</h2><ul class="lk__s">{shop}</ul>'
            f'<p class="fine">Download right after you pay. {GUARANTEE_DAYS}-day money-back guarantee. You pay on Payhip, our checkout partner. Tax is added there if it applies. <a href="/refunds/">Refunds</a></p></div>')
    qs = Q.load()["qs"]
    assert all(r[2] in qs for r in REELS) and [r[0] for r in REELS] == sorted((r[0] for r in REELS), reverse=True), "REELS: unknown question or wrong order"
    cat = Q.load()["cat_of"]
    row = lambda r: f'<li><a href="{Q.href(r[2])}" data-reel="{r[2]}"><span class="t">{E(r[1])}</span><span class="m">{E(cat[r[2]]["name"])}</span></a></li>'
    reels, older = "".join(map(row, REELS[:6])), "".join(map(row, REELS[6:]))
    return (f'<section class="lk" data-noreveal><div class="wrap"><h1>Investment Banking <em>Interviews</em><span class="dot">.</span></h1><p class="fine"><a href="{INSTAGRAM}">@investmentbankinginterviews</a></p>{shop}'
            f'<div class="lk__top"><p class="label">Free guide · {E(dict(g["meta"])["Length"])}</p><h2 class="lk__t">{E(g["title"].rstrip("."))}<b>.</b></h2><p>The answer to say out loud, a full worked example and eight follow-ups.</p>'
            f'<div class="lk__f">{G.kit_form(g["form"], "Send me the guide", "You also get our weekly prep email. Some emails mention our paid guides. Unsubscribe any time.")}</div></div>'
            f'<h2 class="lk__h">From the Reels</h2><p class="lk__p">Saw the question? Here is the full working, free, with the follow-ups they ask next.</p>'
            f'<ul class="lk__l">{reels}</ul><details class="lk__more"><summary>Earlier Reels</summary><ul class="lk__l">{older}</ul></details>'
            f'<h2 class="lk__h">Everything else</h2><ul class="lk__l">{lis}</ul></div></section>')


# ---------- legal ----------
def legal(kicker, h1, updated, body):
    return hero(kicker, f"Last updated {updated}", h1, "", cls="pg-h--legal") + f'<section class="alt lg"><div class="wrap"><div class="prose">{body}</div></div></section>'


def refunds_body():
    return L.refunds(legal)


def cancel_body(draft):
    return L.cancel(hero, draft)


def terms_body():
    return L.terms(legal)


def privacy_body():
    return L.privacy(legal)


def accessibility_body():
    return L.accessibility(legal)


def notfound_body(G):
    items = [("/questions/", "Interview questions"), ("/free-guides/", "Free guides"), ("/superday-prep/", "30-day Superday plan"), ("/library/", "The library"), ("/", "Home")]
    lis = "".join(f'<li><a href="{h}"><span class="idx">{i}</span><span class="t">{E(t)}</span><span class="m"></span></a></li>' for i, (h, t) in enumerate(items, 1))
    return hero("", "Nothing here", "This page has <em>moved</em>", "The link may be old. Here is where most people are heading.") + f'<section class="alt"><div class="wrap"><ul class="ix">{lis}</ul></div></section>'


def check(today):
    _, live, soon, _ = calendar_rows(today)
    for r in live + soon:
        assert r["url"].startswith("https://"), r
    for name, _ in BRIEF_ISSUES:
        issue(name)
    for _, _, _, slugs in MOCK:
        for s in slugs or []:
            assert s in Q.load()["qs"], s
    return dict(open=len(live), upcoming=len(soon))
