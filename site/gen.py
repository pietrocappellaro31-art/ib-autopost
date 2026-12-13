"""Build the static site into site/dist. Run: python3 site/gen.py"""
import hashlib, html, itertools, json, os, shutil, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from content import *  # noqa

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
E = html.escape

GUIDE_BY = {g["slug"]: g for g in GUIDES}
PROD_BY = {p["key"]: p for p in PRODUCTS}
_FORM_SEQ = itertools.count(1)

# old #hash routes -> new paths
HASHMAP = {"home": "/", "library": "/library/", "free-guides": "/free-guides/", "news": "/news/", "start-here": "/start-here/",
           "faq": "/faq/", "refunds": "/refunds/", "terms": "/terms/", "privacy": "/privacy/", "links": "/links/"}
for g in GUIDES:
    HASHMAP[g["hash"]] = f"/guides/{g['slug']}/"
    HASHMAP[g["go"]] = f"/go/{g['go'][3:]}/"
for p in PRODUCTS:
    HASHMAP[p["hash"]] = f"/products/{p['slug']}/"

REDIRECT_JS = "<script>(function(){var m=%s;var h=(location.hash||'').slice(1);if(h&&m[h]&&m[h]!==location.pathname){location.replace(m[h]);}})();</script>" % json.dumps(HASHMAP)


# ---------- shell (W1 design system: site/static/site.css + site/static/site.js) ----------
CTA_LABEL = "Get the free guide"   # the primary action, same words in header, mid-page, closing band and sticky bar
CTA_HREF = "/go/dcf/"
NAV = [("/library/", "Library"), ("/free-guides/", "Free guides"), ("/superday-prep/", "30-day plan"),
       ("/calendar/", "Calendar"), ("/news/", "Weekly brief")]
SHORT = {"dcf": "DCF", "statements": "three statements", "why": "why banking"}
MENU = NAV + [("/start-here/", "Start here"), ("/faq/", "FAQ")]


def asset_version():
    h = hashlib.md5()
    for f in ("site.css", "site.js"):
        h.update((ROOT / "static" / f).read_bytes())
    return h.hexdigest()[:8]


def kit_form(form, label=CTA_LABEL, note="You'll get the guide and our weekly interview-prep email. Unsubscribe any time."):
    fid = f"e-{form}-{next(_FORM_SEQ)}"
    return (f'<form class="sub" action="{KIT.format(FORMS[form])}" method="post" data-kit="{FORMS[form]}">'
            f'<label class="vh" for="{fid}">Your email</label>'
            f'<input id="{fid}" type="email" name="email_address" required placeholder="Your email address" autocomplete="email" inputmode="email">'
            f'<button class="btn" type="submit" data-label="{E(label)}">{E(label)}</button></form>'
            f'<p class="fine">{E(note)} <a href="/privacy/">Privacy policy</a>.</p>')


def s_head(idx, title, lead="", label=""):
    """Section head: hairline bar with [01] and a mono label, then the headline (one word in <em>) and the lead beside it."""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<div class="s-head"><div class="s-head__bar"><span class="idx">[{idx:02d}]</span><span class="idx">{E(label)}</span></div>'
            f'<div class="s-head__body"><h2>{title}</h2>{ld}</div></div>')


def marquee(items, label="Questions interviewers ask"):
    row = "".join(f'<span class="marquee__item">{E(t)}</span>' for t in items)
    return (f'<div class="marquee" role="region" aria-label="{E(label)}"><div class="marquee__track">'
            f'<div style="display:flex">{row}</div><div style="display:flex" aria-hidden="true">{row}</div></div></div>')


def cta_band(form="dcf", idx=None):
    g = GUIDE_BY["dcf"] if form == "dcf" else next(x for x in GUIDES if x["form"] == form)
    pages = dict(g["meta"]).get("LENGTH", "")
    assure = "".join(f"<li>{E(x)}</li>" for x in [f"Free PDF, {pages}", "Weekly prep email", "Unsubscribe any time"])
    ix = f'<p class="label">[{idx:02d}] The first step</p>' if idx else '<p class="label">The first step</p>'
    return (f'<section class="s s--night cta-band" data-noreveal><span class="glow" aria-hidden="true"></span><div class="wrap">{ix}'
            f'<h2 data-split>Start with the <em>free</em> {SHORT[g["form"]]} guide<span class="dot">.</span></h2>'
            f'<p class="lead">{E(g["blurb"])}</p>{kit_form(g["form"])}<ul class="assure">{assure}</ul></div></section>')


def header(path):
    def cur(href):
        return ' aria-current="page"' if path != "/" and path.startswith(href) else ""
    nav = "".join(f'<a href="{h}"{cur(h)}><span class="idx">{i:02d}</span>{E(t)}</a>' for i, (h, t) in enumerate(NAV, 1))
    links = "".join(f'<li><a href="{h}" style="--i:{i}"><span class="idx">{i:02d}</span><span>{E(t)}</span></a></li>' for i, (h, t) in enumerate(MENU, 1))
    brand = ('<a class="brand" href="/" aria-label="Investment Banking Interviews, home"><span class="full">Investment Banking <em>Interviews</em></span>'
             '<span class="short">IB <em>Interviews</em></span><b>.</b></a>')
    return (f'<header class="hdr"><div class="wrap">{brand}<nav class="nav" aria-label="Main">{nav}</nav>'
            f'<a class="btn btn--sm" href="{CTA_HREF}">{CTA_LABEL}</a>'
            f'<a class="menu-btn" href="#menu" aria-controls="menu" aria-expanded="false">Menu<i></i></a></div></header>'
            f'<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu"><div class="menu__top">{brand}'
            f'<a class="menu__close" href="#">Close</a></div><ul class="menu__links">{links}</ul>'
            f'<div class="menu__foot"><a class="btn" href="{CTA_HREF}">{CTA_LABEL}</a>'
            f'<p class="fine">Free: Walk me through a DCF, a 9-page PDF. <a href="{INSTAGRAM}">@investmentbankinginterviews</a></p></div></div>')


def footer():
    cols = [("Free", [(f"/guides/{g['slug']}/", g["title"].rstrip(".")) for g in GUIDES]),
            ("Prepare", [("/start-here/", "Start here"), ("/superday-prep/", "30-day Superday plan"), ("/calendar/", "Recruiting calendar"), ("/news/", "Weekly brief")]),
            ("Library", [("/library/", "The library")] + [(f"/products/{p['slug']}/", p["title"].rstrip(".")) for p in PRODUCTS[:3]]),
            ("Company", [("/faq/", "FAQ"), ("/refunds/", "Refunds"), ("/terms/", "Terms"), ("/privacy/", "Privacy"), (INSTAGRAM, "Instagram")])]
    def ul(items):
        return "".join('<li><a href="%s">%s</a></li>' % (h, E(x)) for h, x in items)
    html_cols = "".join(f'<div><p class="label">{E(t)}</p><ul>{ul(items)}</ul></div>' for t, items in cols)
    return (f'<footer class="ftr"><div class="wrap"><p class="ftr__mark" aria-hidden="true">Investment Banking <em>Interviews</em><b>.</b></p>'
            f'<div class="ftr__cols">{html_cols}</div><div class="ftr__legal"><p>Investment Banking Interviews is independent and is not affiliated with, '
            f'sponsored by or endorsed by any bank or firm. Educational material, not financial advice.</p><p>&copy; {date.today().year} Investment Banking Interviews</p></div></div></footer>')


def page(path, title, body, desc, sticky=True, noindex=False, progress=False):
    full = "Investment Banking Interviews" if title is None else f"{title} | Investment Banking Interviews"
    url = SITE + path
    v = ASSET_V
    stick = (f'<div class="sticky"><span><b>Free guide</b>Walk me through a DCF</span>'
             f'<a class="btn btn--plain" href="{CTA_HREF}">{CTA_LABEL}</a></div>') if sticky else ""
    prog = '<div class="progress" aria-hidden="true"></div>' if progress else ""
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(full)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#F6F5F3">
<meta property="og:type" content="website"><meta property="og:site_name" content="Investment Banking Interviews">
<meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={v}">
<script>document.documentElement.className+=" js";setTimeout(function(){{if(!window.__ib)document.documentElement.classList.remove("js")}},3000)</script>
{REDIRECT_JS}<script src="/site.js?v={v}" defer></script></head><body>
<a class="skip" href="#main">Skip to content</a>{prog}
{header(path)}
<main id="main">{body}</main>
{footer()}
{stick}</body></html>"""
    out = DIST / path.strip("/") / "index.html" if path != "/404.html" else DIST / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out


def card(item, href, free):
    tag = '<span class="tag free">FREE</span>' if free else ('<span class="tag free">AVAILABLE</span>' if item.get("buy") else '<span class="tag soon">COMING SOON</span>')
    price = "Free" if free else item["price"]
    return (f'<a class="card" href="{href}"><div><span class="tag">{E(item["tag"])}</span> {tag}</div>'
            f'<h3>{E(item["title"])}</h3><p>{E(item["blurb"])}</p>'
            f'<div class="meta"><span>{E(item["kind"])}</span><span>{E(price)}</span></div></a>')


def guide_cards():
    return "".join(card(g, f"/guides/{g['slug']}/", True) for g in GUIDES)


def product_cards():
    return "".join(card(p, f"/products/{p['slug']}/", False) for p in PRODUCTS)


def qotd():
    data = json.dumps([{"t": t, "q": q, "a": a} for t, q, a in QUESTIONS])
    t, q, a = QUESTIONS[0]
    ans = "".join(f"<p>{E(x)}</p>" for x in a)
    return f"""<div class="qcard" id="qotd"><div class="kicker">Question of the day · <span id="qtag">{E(t)}</span></div>
<div class="q" id="qq">{E(q)}</div><div class="ans" id="qa">{ans}</div>
<div class="row"><button class="btn" id="qshow" type="button">Show the answer</button><button class="btn ghost" id="qnext" type="button">Another question</button></div>
<p class="fine" style="margin-top:14px">New question every day. More like this in <a href="/products/technical-interview-playbook/">The Technical Interview Playbook</a>.</p></div>
<script>(function(){{var Q={data};var d=new Date();var i=Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5)%Q.length;
var c=document.getElementById('qotd');function esc(s){{var e=document.createElement('p');e.textContent=s;return e.outerHTML}}
function show(k){{var x=Q[k];document.getElementById('qtag').textContent=x.t;document.getElementById('qq').textContent=x.q;document.getElementById('qa').innerHTML=x.a.map(esc).join('');c.classList.remove('open');document.getElementById('qshow').textContent='Show the answer'}}
show(i);document.getElementById('qshow').onclick=function(){{var o=c.classList.toggle('open');this.textContent=o?'Hide the answer':'Show the answer'}};
document.getElementById('qnext').onclick=function(){{i=(i+1)%Q.length;show(i)}};}})();</script>"""


def build():
    global ASSET_V
    ASSET_V = asset_version()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    g0 = GUIDE_BY["dcf"]

    # home
    routes = [("Undergraduates.", "Going for a first internship or analyst role.", "three-statements", "tech-400"),
              ("Master's and MBA students.", "Recruiting on a short timeline.", "dcf", "crash-course"),
              ("Career switchers.", "Moving into banking from another field.", "why-ib", "behavioral")]
    route_html = "".join(
        f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p><p class="fine">FREE GUIDE</p>'
        f'<p><a href="/guides/{g}/">{E(GUIDE_BY[g]["title"].rstrip("."))}</a></p><p class="fine">THEN · {E(PROD_BY[p]["price"])}</p>'
        f'<p><a href="/products/{PROD_BY[p]["slug"]}/">{E(PROD_BY[p]["title"].rstrip("."))}</a></p></div>' for a, b, g, p in routes)
    # real numbers only, each derived from content.py and asserted
    pb = PROD_BY["tech-400"]
    pb_q = sum(int(n.split()[0]) for _, n in pb["inside"])
    assert pb_q == 605 and "605" in pb["blurb"], pb_q
    plan_days = sum(len(days) for _, days in SUPERDAY)
    assert plan_days == 30, plan_days
    stats = [(pb_q, "Questions in the Playbook, coming soon"), (plan_days, "Days in the free Superday plan"),
             (len(QUESTIONS), "Worked questions of the day"), (len(GUIDES), "Free starter guides")]
    stats_html = "".join(f'<div class="stat"><span class="num" data-count="{n}">{n}</span><p class="label">{E(l)}</p></div>' for n, l in stats)
    toc0 = "".join(f'<li><span>{E(a)}</span><span>{E(b)}</span></li>' for a, b in g0['inside'][:5])
    body = f"""<section class="s hero"><div class="wrap"><p class="label">[00] Investment banking interview preparation</p>
<h1 data-split>Be ready for <em>every</em> question<span class="dot">.</span></h1>
<div class="two" style="margin-top:clamp(28px,4vw,56px)"><div><p class="lead">Guides, question banks and models for investment banking interviews. Try a question before you take anything.</p>
<div class="actions" style="margin-top:28px"><a class="btn" href="{CTA_HREF}">{CTA_LABEL}</a><a class="btn ghost" href="/superday-prep/">30-day Superday plan</a></div></div>
<div>{qotd()}</div></div></div></section>
{marquee([q for _, q, _ in QUESTIONS])}
<section class="s s--tight"><div class="wrap"><div class="stats">{stats_html}</div></div></section>
<section class="alt"><div class="wrap">{s_head(1, label="Free guide", title=f"This week's free guide: <em>{E(g0['title'].rstrip('.'))}</em>.", lead=E(g0['blurb']))}
<div class="two"><div><p class="label">Free PDF · {E(dict(g0['meta'])['LENGTH'])}</p>{kit_form('dcf')}</div>
<div class="panel"><p class="kicker">What's inside</p><ul class="toc">{toc0}</ul></div></div></div></section>
<section><div class="wrap">{s_head(2, label="The starters", title="Start with a <em>free</em> guide.", lead= "Each one is a short starter on a single topic, yours for an email address.")}
<div class="grid">{guide_cards()}</div><p style="margin-top:32px"><a class="link" href="/free-guides/">All free guides</a></p></div></section>
<section class="alt"><div class="wrap">{s_head(3, label="The library", title="Then go <em>deep</em>.", lead= "Question banks, a model, templates and a course for the weeks before your interviews. Coming soon: join the weekly email to hear first.")}
<div class="grid">{product_cards()}</div><p style="margin-top:32px"><a class="link" href="/library/">The whole library</a></p></div></section>
<section><div class="wrap">{s_head(4, label="Three routes", title="Pick your <em>starting</em> point.", lead= "Three routes into the library. Each begins with a free guide.")}<div class="grid">{route_html}</div></div></section>
<section class="s--paper2"><div class="wrap"><div class="s-head__bar"><span class="idx">[05]</span><span class="idx">Plan and calendar</span></div>
<div class="two" style="margin-top:clamp(28px,4.4vw,64px)"><div><h2>Thirty days to your <em>Superday</em>.</h2><p class="lead">A free day-by-day plan: technicals, deals, your story and two mock interviews.</p>
<div class="actions" style="margin-top:28px"><a class="btn" href="/superday-prep/">Open the plan</a></div></div>
<div class="panel"><p class="kicker">Recruiting calendar</p><h3>Dates from the banks' own pages.</h3><p style="color:var(--ink-2)">Application dates only from the banks' own careers pages, each linked and dated. Re-checked every week.</p><a class="link" href="/calendar/">See the calendar</a></div></div></div></section>
{cta_band('dcf', 6)}"""
    page("/", None, body, "Guides, question banks and models for investment banking interviews. Free DCF guide, question of the day and a 30-day Superday plan.")

    # library + free guides
    page("/library/", "Library", f"""<section><div class="wrap"><h1 data-split>The library<span class="dot">.</span></h1><p class="lead">Starters are free for an email. Question banks, models, templates and courses are paid and coming soon.</p>
<h2 style="margin-top:30px">Free</h2><div class="grid">{guide_cards()}</div><h2 style="margin-top:40px">Coming soon</h2><div class="grid">{product_cards()}</div></div></section>{cta_band()}""",
         "Every free guide and paid resource for investment banking interviews in one place.")
    page("/free-guides/", "Free guides", f"""<section><div class="wrap"><h1 data-split>Free guides<span class="dot">.</span></h1><p class="lead">Short starters on a single topic, free for an email address.</p><div class="grid">{guide_cards()}</div></div></section>{cta_band()}""",
         "Free investment banking interview guides: DCF, the three statements and why investment banking.")

    # guide pages + go pages
    for g in GUIDES:
        nxt = PROD_BY[g["next"]]
        inside = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in g["inside"])
        sample = "".join(f"<p>{E(x)}</p>" for x in g["sample"])
        specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in g["meta"])
        body = f"""<section><div class="wrap"><div class="crumbs"><a href="/library/">Library</a> / {E(g['kind'])}</div><div class="two"><div>
<span class="tag">{E(g['tag'])}</span> <span class="tag free">FREE</span><h1 data-split style="margin-top:14px">{E(g['title'])}</h1><p class="lead">{E(g['blurb'])}</p>
{kit_form(g['form'])}</div><div class="panel"><div class="kicker">What's inside</div><ul class="toc">{inside}</ul></div></div></div></section>
<section class="alt"><div class="wrap two"><div><div class="kicker">Sample preview</div><div class="sample"><p><b>{E(g['sample_q'])}</b></p>{sample}</div></div>
<div><dl class="specs">{specs}</dl></div></div></section>
<section><div class="wrap"><div class="kicker">Next step</div><div class="grid">{card(nxt, f"/products/{nxt['slug']}/", False)}</div></div></section>"""
        page(f"/guides/{g['slug']}/", g["title"].rstrip("."), body, g["blurb"])
        go = f"""<section><div class="wrap" style="max-width:640px"><div class="kicker">Free guide from @investmentbankinginterviews</div>
<h1 data-split>{E(g['title'])}</h1><p class="lead">{E(g['blurb'])}</p>{kit_form(g['form'])}
<div class="sample" style="margin-top:26px"><p><b>Preview: {E(g['sample_q'])}</b></p>{sample}</div>
<p style="margin-top:26px"><a href="/">See everything on the site</a></p></div></section>"""
        page(f"/go/{g['go'][3:]}/", g["title"].rstrip("."), go, g["blurb"], sticky=False)

    # product pages
    for p in PRODUCTS:
        fg = GUIDE_BY[p["free"]]
        inside = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in p["inside"])
        specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in p["meta"])
        sample = ""
        if p["sample_q"]:
            sample = f'<div class="kicker">Sample preview</div><div class="sample"><p><b>{E(p["sample_q"])}</b></p>{"".join(f"<p>{E(x)}</p>" for x in p["sample"])}</div>'
        note = "You'll get one email when it's out, plus our weekly interview-prep email. Unsubscribe any time." if p["form"] == "crash" else "You'll get our weekly interview-prep email, which announces every launch. Unsubscribe any time."
        if p.get("buy"):
            status = '<span class="tag free">AVAILABLE</span>'
            action = f'<p><a class="btn" href="{E(p["buy"])}">Buy now · {E(p["price"])}</a></p><p class="fine">Secure checkout through Payhip. Instant PDF download. 14-day refund policy.</p>'
        else:
            status = '<span class="tag soon">COMING SOON</span>'
            action = '<p class="fine">Contents and price are planned and may change before launch.</p>' + kit_form(p['form'], "Tell me when it's out", note)
        freebtn = ''
        if p.get("free_sample"):
            freebtn = f'<p style="margin-top:14px"><a href="{E(p["free_sample"])}" download>Download a free sample (10 questions, PDF)</a></p>'
        body = f"""<section><div class="wrap"><div class="crumbs"><a href="/library/">Library</a> / {E(p['kind'])}</div><div class="two"><div>
<span class="tag">{E(p['tag'])}</span> {status}<h1 data-split style="margin-top:14px">{E(p['title'])}</h1><p class="lead">{E(p['blurb'])}</p>
<p><b style="font-size:22px">{E(p['price'])}</b> · {E(p['kind'])} · {E(p['fmt'])}</p>{action}{freebtn}</div><div class="panel"><div class="kicker">What's inside</div><ul class="toc">{inside}</ul></div></div></div></section>
<section class="alt"><div class="wrap two"><div>{sample}</div><div><dl class="specs">{specs}</dl></div></div></section>
<section><div class="wrap two"><div><h2>Not ready?</h2><p class="lead">Start with the free guide and decide later.</p></div><div class="panel"><span class="tag free">FREE GUIDE</span>
<h3 style="margin-top:10px">{E(fg['title'])}</h3><p>{E(fg['blurb'])}</p>{kit_form(fg['form'])}</div></div></section>{cta_band()}"""
        page(f"/products/{p['slug']}/", p["title"].rstrip("."), body, p["blurb"])

    # start here
    sh = [("Undergraduates.", "Going for a first internship or analyst role.", "Learn how the statements link before anything else. Every technical question builds on it.", "three-statements", "tech-400"),
          ("Master's and MBA students.", "Recruiting on a short timeline.", "Valuation comes up early for you. Get the DCF answer tight, then cover the rest fast.", "dcf", "crash-course"),
          ("Career switchers.", "Moving into banking from another field.", "Your story is the first test. Have a clear answer to why banking and why now.", "why-ib", "behavioral")]
    cards = "".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p><p>{E(c)}</p><p class="fine">FREE GUIDE</p><p><a href="/guides/{g}/">{E(GUIDE_BY[g]["title"].rstrip("."))}</a></p>'
                    f'<p class="fine">THEN · {E(PROD_BY[p]["price"])}</p><p><a href="/products/{PROD_BY[p]["slug"]}/">{E(PROD_BY[p]["title"].rstrip("."))}</a></p></div>' for a, b, c, g, p in sh)
    page("/start-here/", "Start here", f"""<section><div class="wrap"><h1 data-split>Pick your starting point<span class="dot">.</span></h1><p class="lead">Three routes into the library. Each begins with a free guide and names one next step.</p>
<div class="grid">{cards}</div><div class="prose"><h2>How to use the library.</h2><p>Read the free starter for your weakest area first. Say the answers out loud until they take under two minutes.</p>
<p>Then drill questions. Cover the answer, attempt it, check it. Mark what you miss and come back to it the next day.</p>
<p>Four weeks out, follow the <a href="/superday-prep/">30-day Superday plan</a>. In the final week, read the weekly brief so you can talk about the market and a recent deal.</p></div></div></section>{cta_band()}""",
         "Where to start preparing for investment banking interviews, by background.")

    # superday prep
    n = 0
    weeks = ""
    for wk, days in SUPERDAY:
        rows = ""
        for t, lesson, task in days:
            n += 1
            rows += f'<div class="day" id="day-{n}"><div class="n">{n}</div><div><h3>{E(t)}</h3><p>{E(lesson)}</p><p class="task"><b>Today:</b> {E(task)}</p></div></div>'
        weeks += f"<h2 style='margin-top:40px'>{E(wk)}</h2>{rows}"
    assert n == 30, n
    page("/superday-prep/", "30-day Superday prep", f"""<section><div class="wrap prose"><div class="kicker">Free plan</div><h1 data-split>30 days to your Superday<span class="dot">.</span></h1>
<p class="lead">One short lesson and one task a day. Technicals first, then deals, then performance. Start 30 days before your first interview.</p>
<div class="panel"><b>Want the guides that go with it?</b> Start with the free DCF guide.{kit_form('dcf')}</div>{weeks}</div></section>""",
         "A free 30-day plan to prepare for an investment banking Superday: technicals, valuation, deals, behavioral stories and mock interviews.", progress=True)

    # calendar
    rows = "".join(f'<tr><td><b>{E(c["firm"])}</b></td><td>{E(c["status"])}<br><span class="fine">{E(c["note"])}</span></td>'
                   f'<td><a href="{E(c["url"])}" rel="nofollow noopener">Official careers page</a><br><span class="fine">Checked {E(CALENDAR_CHECKED)}</span></td></tr>' for c in CALENDAR)
    page("/calendar/", "Recruiting calendar", f"""<section><div class="wrap"><div class="kicker">Summer 2028 analyst recruiting</div><h1 data-split>Recruiting calendar<span class="dot">.</span></h1>
<p class="lead">Dates appear here only once a bank publishes them on its own careers page. Every entry links to its source and shows when we checked it. We re-check every week.</p>
<div class="tbl"><table class="cal"><thead><tr><th>FIRM</th><th>STATUS</th><th>SOURCE</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine" style="margin-top:14px">Not affiliated with any firm listed. Always confirm dates on the firm's own site before you apply.</p>
<div class="panel" style="margin-top:30px;max-width:640px"><b>Get told when dates go up.</b> The weekly email flags new application windows.{kit_form('brief', 'Send me the weekly email', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></section>{cta_band()}""",
         "Investment banking summer analyst application dates, taken only from the banks' own careers pages.")

    # news
    items = "".join(f'<div class="panel" style="margin-bottom:16px"><div class="kicker">{i + 1} · Sample</div><h3>{E(t)}</h3><p><b>What happened.</b> {E(a)}</p><p><b>Why it matters.</b> {E(b)}</p><p><b>You could be asked.</b> {E(c)}</p></div>'
                    for i, (t, a, b, c) in enumerate(NEWS_SAMPLE))
    page("/news/", "The weekly brief", f"""<section><div class="wrap prose"><h1 data-split>The weekly brief<span class="dot">.</span></h1><p class="lead">Five stories from the financial press, each with the question an interviewer could ask about it. This is a sample week showing the format.</p>
{items}<div class="panel"><b>Get the brief by email.</b>{kit_form('brief', 'Send me the brief', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></section>{cta_band()}""",
         "Weekly finance news brief for investment banking interviews, with the question an interviewer could ask.")

    # faq
    faq = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{a}</p>' for a in ans)}</details>" for q, ans in FAQ)
    page("/faq/", "FAQ", f'<section><div class="wrap prose"><h1 data-split>Questions, answered<span class="dot">.</span></h1>{faq}</div></section>' + cta_band(), "Delivery, refunds, tax and who the materials are for.")

    # legal (wording kept from the live site; placeholder banners removed, see docs/website/site-rebuild.md)
    page("/refunds/", "Refund policy", f"""<section><div class="wrap prose"><h1 data-split>Refund policy<span class="dot">.</span></h1>
<p>Our products are digital and are delivered the moment you pay, so sales are final.</p><h2>When we refund</h2><ul><li>The file is faulty or will not open, and we cannot fix it for you.</li><li>You received the wrong item.</li><li>You bought the same product twice.</li></ul>
<h2>How to ask</h2><p>Write to {EMAIL} within 14 days of your purchase, with the email address you used at checkout. Refunds go back to the original payment method through Payhip.</p>
<h2>Your legal rights</h2><p>This policy does not affect any rights you have by law as a consumer in your country.</p></div></section>""", "Refund policy for Investment Banking Interviews.")
    page("/terms/", "Terms of use", f"""<section><div class="wrap prose"><h1 data-split>Terms of use<span class="dot">.</span></h1>
<h2>Who you are dealing with</h2><p>This site is run by Pietro Cappellaro, based in Italy. Purchases are processed by Payhip.</p>
<h2>What you get</h2><p>When you download or buy a product you get a personal licence to use it for your own interview preparation. You may not resell it, share the files or post the contents publicly.</p>
<h2>Education, not advice</h2><p>Everything here is educational. It is not financial, investment, legal or tax advice. We work to keep the material accurate, but we cannot promise it is free of errors.</p>
<h2>No guarantees</h2><p>The materials help you prepare. They do not guarantee an interview, an offer or a job.</p>
<h2>No affiliation</h2><p>We are independent and not affiliated with, sponsored by or endorsed by any bank or firm. Firm names appear for educational reference only.</p>
<h2>Refunds</h2><p>See the <a href="/refunds/">refund policy</a>.</p>
<h2>Liability and law</h2><p>To the extent the law allows, our liability is limited to the amount you paid for the product. These terms are governed by the law of Italy. Nothing here limits rights you have by law as a consumer.</p></div></section>""", "Terms of use for Investment Banking Interviews.")
    page("/privacy/", "Privacy policy", f"""<section><div class="wrap prose"><h1 data-split>Privacy policy<span class="dot">.</span></h1>
<h2>Who we are</h2><p>This site is run by Pietro Cappellaro, based in Italy. Contact: {EMAIL}.</p>
<h2>What we collect</h2><ul><li>Your email address, when you ask for a free guide, the weekly email or a "tell me when it's out" notice. Our email provider, Kit, stores it.</li>
<li>Order details, when you buy. Payhip runs the checkout and Stripe or PayPal processes the payment. We see your name, email and what you bought. We never see your card number.</li>
<li>Visit statistics, through Cloudflare Web Analytics, which counts page views without cookies and without identifying you.</li></ul>
<h2>Why we use it</h2><ul><li>To send the guide you asked for and our weekly interview-prep email, which you agreed to when you signed up.</li><li>To deliver what you bought and handle refunds.</li><li>To see which pages are useful.</li></ul>
<h2>Your choices</h2><p>Every email has an unsubscribe link. You can ask us to show, correct or delete the data we hold about you by writing to {EMAIL}. If you are in the UK or EU you also have the right to complain to your data protection authority.</p>
<h2>Who else handles your data</h2><p>Kit (email), Payhip (store and checkout), Stripe and PayPal (payments) and Cloudflare (hosting and analytics). We do not sell your data.</p>
<h2>How long we keep it</h2><p>Your email stays on the list until you unsubscribe. Order records are kept for as long as tax law requires.</p></div></section>""", "Privacy policy for Investment Banking Interviews.")

    # links (Instagram bio)
    page("/links/", "Links", f"""<section><div class="wrap linkhub"><div class="brand" style="font-size:28px">IB<b>.</b></div><h2 style="margin-top:14px">Investment Banking Interviews.</h2>
<p class="fine">@investmentbankinginterviews on Instagram</p><div class="panel" style="text-align:left;margin:18px 0"><span class="tag free">THIS WEEK'S FREE GUIDE</span><h3 style="margin-top:10px">{E(g0['title'])}</h3><p>{E(g0['blurb'])}</p>
<a class="btn" href="/go/dcf/">Get it free</a></div><a class="btn ghost" href="/superday-prep/">30-day Superday prep</a><a class="btn ghost" href="/free-guides/">All free guides</a>
<a class="btn ghost" href="/calendar/">Recruiting calendar</a><a class="btn ghost" href="/library/">The library</a><a class="btn ghost" href="/news/">This week's news</a></div></section>""",
         "Links from @investmentbankinginterviews.", sticky=False)

    # design system reference (noindex, not in the sitemap): every W1 component on one page, used by the QA runs
    sw = [("Ink", "#0A0A0A", "#F6F5F3"), ("Paper", "#F6F5F3", "#0A0A0A"), ("White", "#FFFFFF", "#0A0A0A"),
          ("Red, the only accent", "#D93A12", "#FFFFFF"), ("Night", "#0B0D10", "#F6F5F3"), ("Warm line", "#D9D5CE", "#0A0A0A")]
    swatches = "".join(f'<div class="swatch" style="background:{bg};color:{fg}">{E(n)}<br>{bg}</div>' for n, bg, fg in sw)
    ix = "".join(f'<li><a href="/guides/{g["slug"]}/"><span class="idx">[{i:02d}]</span><span class="t">{E(g["title"].rstrip("."))}</span><span class="m">{E(g["kind"])}</span></a></li>'
                 for i, g in enumerate(GUIDES, 1))
    tiles = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{E(x)}</p>' for x in a)}</details>" for _, q, a in QUESTIONS[:3])
    page("/system/", "Design system", f"""<section><div class="wrap"><p class="label">[00] Design system v2 · internal reference</p>
<h1 data-split>Calm, precise, <em>expensive</em><span class="dot">.</span></h1><p class="lead">Every component of the site on one page. Not linked from the site and not indexed.</p></div></section>
<section class="alt"><div class="wrap">{s_head(1, "Palette and <em>type</em>.", "Source Serif 4 for display with one italic word, IBM Plex Sans for text, IBM Plex Mono for indexes and labels.")}
<div class="grid grid--3">{swatches}</div>
<div style="margin-top:64px"><p class="h1">Headline 120<span class="dot">.</span></p><p class="h2">Section <em>headline</em> 80.</p><h3>Card title, thirty pixels.</h3>
<p class="lead">Lead paragraph. Plain, sharp English, one idea per screen.</p><p>Body text at seventeen pixels with a comfortable measure.</p><p class="label">Small caps label · 01 / 05</p></div></div></section>
<section><div class="wrap">{s_head(2, "Actions and <em>tags</em>.")}
<div class="actions"><a class="btn" href="{CTA_HREF}">{CTA_LABEL}</a><a class="btn ghost" href="/library/">Ghost button</a><a class="btn btn--sm" href="/library/">Small</a><a class="link" href="/library/">Text link</a></div>
<div class="actions" style="margin-top:24px"><span class="tag">Valuation</span><span class="tag free">Free</span><span class="tag soon">Coming soon</span><span class="counter"><b>01</b> / 05</span></div></div></section>
<section class="alt"><div class="wrap">{s_head(3, "Figures that <em>count</em>.", "Count-ups start at zero when they enter the screen. The HTML always holds the real number.")}
<div class="stats"><div class="stat"><span class="num" data-count="605">605</span><p class="label">Questions</p></div><div class="stat"><span class="num" data-count="30">30</span><p class="label">Days</p></div>
<div class="stat"><span class="num" data-count="7.5" data-dec="2" data-prefix="$">$7.50</span><p class="label">Decimals and prefix</p></div></div></div></section>
{marquee([q for _, q, _ in QUESTIONS])}
<section><div class="wrap">{s_head(4, "Catalogue <em>index</em>.")}<ul class="ix">{ix}</ul></div></section>
<section class="alt"><div class="wrap">{s_head(5, "Cards and <em>detail</em> tiles.")}<div class="grid">{guide_cards()}</div><div style="margin-top:64px">{tiles}</div></div></section>
<section><div class="wrap"><div class="two"><div>{s_head(6, "Sign-up <em>form</em>.")}</div><div class="panel"><p class="kicker">Weekly brief</p>{kit_form('brief', 'Send me the weekly email', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></div></section>
<section><div class="wrap"><div class="two"><div data-parallax="0.08"><p class="h2">Parallax <em>layer</em>.</p></div><div><p class="lead">Desktop only, a few pixels, off for reduced motion.</p></div></div></div></section>
{cta_band('dcf', 7)}""", "Design system reference.", noindex=True, progress=True)

    # 404: old links land somewhere useful
    page("/404.html", "Page moved", f"""<section><div class="wrap prose"><h1 data-split>This page has moved<span class="dot">.</span></h1><p class="lead">The link may be old. Here is where most people are heading:</p>
<div class="grid">{guide_cards()}</div><p style="margin-top:24px"><a class="btn" href="/">Go to the home page</a> &nbsp; <a href="/library/">The library</a> · <a href="/superday-prep/">30-day prep</a></p></div></section>""",
         "Page moved.", noindex=True)

    # redirects for old or guessed paths (Cloudflare Pages _redirects)
    (DIST / "_redirects").write_text("\n".join([
        "/free /free-guides/ 301", "/guide /go/dcf/ 301", "/guides /free-guides/ 301", "/dcf /go/dcf/ 301", "/landing /go/dcf/ 301",
        "/go /go/dcf/ 301", "/products /library/ 301", "/superday /superday-prep/ 301", "/prep /superday-prep/ 301",
        "/statements /go/statements/ 301", "/products/400-technical-questions/ /products/technical-interview-playbook/ 301", "/why /go/why/ 301", "/why-ib /go/why/ 301", ""]))
    if (ROOT / "static").exists():
        shutil.copytree(ROOT / "static", DIST, dirs_exist_ok=True)
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    urls = ["/", "/library/", "/free-guides/", "/start-here/", "/superday-prep/", "/calendar/", "/news/", "/faq/", "/refunds/", "/terms/", "/privacy/"] + \
           [f"/guides/{g['slug']}/" for g in GUIDES] + [f"/products/{p['slug']}/" for p in PRODUCTS]
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                                      "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    (DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#0A0A0A"/>'
                                      '<text x="10" y="44" font-family="Georgia,serif" font-weight="700" font-size="34" fill="#fff">IB</text><circle cx="52" cy="42" r="5" fill="#D93A12"/></svg>')
    og()
    print("built", sum(1 for _ in DIST.rglob("*.html")), "pages")


def og():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#F6F5F3")
    d = ImageDraw.Draw(im)
    serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    sans = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    d.rectangle([0, 0, W, 14], fill="#D93A12")
    d.text((80, 90), "INVESTMENT BANKING INTERVIEWS", font=ImageFont.truetype(sans, 28), fill="#B32F0D")
    f = ImageFont.truetype(serif, 92)
    d.text((80, 170), "Be ready for", font=f, fill="#0A0A0A")
    d.text((80, 285), "every question", font=f, fill="#0A0A0A")
    w = d.textlength("every question", font=f)
    d.text((80 + w, 285), ".", font=f, fill="#D93A12")
    d.text((80, 450), "Free guides · Question of the day · 30-day Superday prep", font=ImageFont.truetype(sans, 30), fill="#3A3A3A")
    d.text((80, 520), "ib-interviews.pages.dev", font=ImageFont.truetype(sans, 30), fill="#6B6B6B")
    im.save(DIST / "og.png", optimize=True)


if __name__ == "__main__":
    build()
