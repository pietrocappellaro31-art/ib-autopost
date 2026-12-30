"""Build the static site into site/dist. Run: python3 site/gen.py"""
import hashlib, html, itertools, json, os, re, shutil, sys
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
DRAFT = "--launch" not in sys.argv   # see site/launch.py
_OG = {}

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
NAV = [("/library/", "Library"), ("/free-guides/", "Free guides"), ("/questions/", "Questions"), ("/superday-prep/", "30-day plan"),
       ("/calendar/", "Calendar"), ("/news/", "Weekly brief")]
SHORT = {"dcf": "DCF", "statements": "three statements", "why": "why banking"}
MENU = NAV + [("/practice/", "Practice"), ("/calculators/", "Calculators"), ("/banks-and-cities/", "Banks and cities"), ("/quiz/", "Readiness quiz"), ("/guides/articles/", "Articles"), ("/mock-interviews/", "Mock interviews"), ("/start-here/", "Start here"), ("/faq/", "FAQ")]


def still_rules(css):
    """Copies every reduced-motion rule for html.still, the class our own "Stop animations" button sets."""
    out = css
    for m in re.finditer(r"@media ?\(prefers-reduced-motion: ?reduce\) ?\{", css):
        depth, i = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(css[i], 0)
            i += 1
        for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css[m.end():i - 1], flags=re.S)):
            if not sel.strip().startswith("@"):
                out += "\n" + ",".join("html.still" + (x.strip()[4:] if x.strip().startswith("html") else " " + x.strip()) for x in sel.split(",")) + "{" + body + "}"
    return out


def asset_version():
    h = hashlib.md5()
    for f in ("site.css", "site.js", "shop.css", "bank.css", "plan.css", "plan.js", "pages.css", "home.css", "dcf.css", "funnel.css", "quiz.css", "quiz.js", "practice.css", "practice.js", "today.css", "today.js", "calc.css", "calc.js"):
        h.update((ROOT / "static" / f).read_bytes())
    return h.hexdigest()[:8]


def kit_form(form, label=CTA_LABEL, note="You'll get the guide and our weekly prep email. Some emails mention our paid guides. Unsubscribe any time."):
    fid = f"e-{form}-{next(_FORM_SEQ)}"
    return (f'<form class="sub" action="{KIT.format(FORMS[form])}" method="post" data-kit="{FORMS[form]}" data-f="{form}">'
            f'<label class="vh" for="{fid}">Your email</label>'
            f'<input id="{fid}" type="email" name="email_address" required placeholder="Your email address" autocomplete="email" inputmode="email">'
            f'<button class="btn" type="submit" data-label="{E(label)}">{E(label)}</button></form>'
            f'<p class="fine">{E(note)} <a href="/privacy/">Privacy policy</a>.</p>')


def s_head(idx, title, lead="", label=""):
    """Section head: a short label, the headline and the lead under it. idx is the section's place on the page (kept for callers)."""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    lb = f'<p class="label">{E(label)}</p>' if label else ""
    return f'<div class="s-head">{lb}<h2>{title}</h2>{ld}</div>'


def marquee(items, label="Questions interviewers ask"):
    row = "".join(f'<span class="marquee__item">{E(t)}</span>' for t in items)
    return (f'<div class="marquee" role="region" aria-label="{E(label)}"><div class="marquee__track">'
            f'<div style="display:flex">{row}</div><div style="display:flex" aria-hidden="true">{row}</div></div></div>')


def cta_band(form="dcf", idx=None):
    g = GUIDE_BY["dcf"] if form == "dcf" else next(x for x in GUIDES if x["form"] == form)
    pages = dict(g["meta"]).get("Length", "")
    assure = "".join(f"<li>{E(x)}</li>" for x in [f"Free PDF, {pages}", "Weekly prep email", "Unsubscribe any time"])
    ix = f'<p class="label">The first step</p>' if idx else '<p class="label">The first step</p>'
    return (f'<section class="s s--night cta-band" data-noreveal><span class="glow" aria-hidden="true"></span><div class="wrap">{ix}'
            f'<h2 data-split>Start with the <em>free</em> {SHORT[g["form"]]} guide<span class="dot">.</span></h2>'
            f'<p class="lead">{E(g["blurb"])}</p>{kit_form(g["form"])}<ul class="assure">{assure}</ul></div></section>')


def header(path):
    def cur(href):
        return ' aria-current="page"' if path != "/" and path.startswith(href) else ""
    nav = "".join(f'<a href="{h}"{cur(h)}>{E(t)}</a>' for h, t in NAV)
    links = "".join(f'<li><a href="{h}" style="--i:{i}">{E(t)}</a></li>' for i, (h, t) in enumerate(MENU, 1))
    brand = ('<a class="brand" href="/" aria-label="Investment Banking Interviews, home">Investment Banking Interviews<b>.</b></a>')
    return (f'<header class="hdr"><div class="wrap">{brand}<nav class="nav" aria-label="Main">{nav}</nav>'
            f'<a class="btn btn--sm" href="{CTA_HREF}">{CTA_LABEL}</a>'
            f'<a class="menu-btn" href="#menu" aria-controls="menu" aria-expanded="false" aria-label="Menu"><i></i></a></div></header>'
            f'<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu"><div class="menu__top">{brand}'
            f'<a class="menu__close" href="#">Close</a></div><ul class="menu__links">{links}</ul>'
            f'<div class="menu__foot"><a class="btn" href="{CTA_HREF}">{CTA_LABEL}</a>'
            f'<p class="fine">Free: Walk me through a DCF, a 14-page PDF. <a href="{INSTAGRAM}">@investmentbankinginterviews</a></p><button class="link still" type="button" data-still hidden>Stop animations</button></div></div>')


def footer():
    cols = [("Free", [("/free-guides/", "Free guides"), ("/questions/", "Interview questions"), ("/today/", "Question of the day"), ("/practice/", "Practice mode"), ("/calculators/", "Calculators"), ("/quiz/", "Readiness quiz"), ("/superday-prep/", "30-day plan"), ("/mock-interviews/", "Mock interviews"), ("/guides/articles/", "Articles")]),
            ("More", [("/library/", "The library"), ("/products/all-access/", "All-access bundle"), ("/recommended/", "Recommended courses"), ("/banks-and-cities/", "Banks and cities"), ("/calendar/", "Recruiting calendar"), ("/news/", "Weekly brief"), ("/clubs/", "Clubs and groups")]),
            ("Help", [("/faq/", "FAQ"), ("/refunds/", "Refunds"), ("/cancel/", "Withdraw from contract here"), ("/terms/", "Terms"), ("/privacy/", "Privacy"), ("/accessibility/", "Accessibility")]),
            ("New here", [("/start-here/", "Start here"), (INSTAGRAM, "Instagram")])]
    def ul(items):
        return "".join('<li><a href="%s">%s</a></li>' % (h, E(x)) for h, x in items)
    html_cols = "".join(f'<div><p class="label">{E(t)}</p><ul>{ul(items)}</ul></div>' for t, items in cols)
    return (f'<footer class="ftr"><div class="wrap"><p class="ftr__mark" aria-hidden="true">Investment Banking <em>Interviews</em><b>.</b></p>'
            f'<p class="ftr__motto">{E(MOTTO)}</p><div class="ftr__cols">{html_cols}</div><div class="ftr__legal"><p>Investment Banking Interviews is independent and is not affiliated with, '
            f'sponsored by or endorsed by any bank or firm. Educational material, not financial advice. The people pictured are models or AI-made, are not customers and do not recommend this site.</p><p><button class="link still" type="button" data-still hidden>Stop animations</button></p><p>&copy; {date.today().year} Investment Banking Interviews</p></div></div></footer>')


def header_min(label):
    """Funnel header: the brand and one quiet label, no navigation to leak the visit."""
    return ('<header class="hdr hdr--min"><div class="wrap"><a class="brand" href="/" aria-label="Investment Banking Interviews, home">Investment Banking Interviews<b>.</b></a>'
            f'<span class="idx hdr__note">{label}</span></div></header>')


def footer_min():
    return ('<footer class="ftr ftr--min"><div class="wrap"><div class="ftr__legal"><p>Investment Banking Interviews is independent and is not affiliated with, '
            'sponsored by or endorsed by any bank or firm. Educational material, not financial advice.</p>'
            f'<p><a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/cancel/">Withdraw from contract here</a> · <a href="/accessibility/">Accessibility</a> · <a href="/">The whole site</a> · <button class="link still" type="button" data-still hidden>Stop animations</button> · &copy; {date.today().year}</p></div></div></footer>')


def page(path, title, body, desc, sticky=True, noindex=False, progress=False, minimal=None, sticky_html=None, css=None, full_title=None, js=None, og=None, og_type="website"):
    full = full_title or ("Investment Banking Interviews" if title is None else f"{title} | Investment Banking Interviews")
    url = SITE + path
    img = f"{SITE}/og/{og}.png" if og else f"{SITE}/og.png"
    if og:
        _OG[og] = title
    noindex = noindex or DRAFT
    old_links = REDIRECT_JS if path in ("/", "/404.html") else ""   # old #hash links only ever pointed at the home page
    # 30 Dec 2026: the Instagram bio points at the home page, so a visit arriving from Instagram opens on /links/, where the shop is.
    # Once per visit: after that, "/" is the home page as usual.
    if path == "/":
        old_links = ('<script>try{if(!location.hash&&!sessionStorage.getItem("ibi-bio")'
                     '&&(/^https?:\\/\\/([a-z]+\\.)?instagram\\.com/.test(document.referrer)||(!document.referrer&&/Instagram/.test(navigator.userAgent)))){'
                     'sessionStorage.setItem("ibi-bio","1");location.replace("/links/?utm_source=instagram&utm_medium=social&utm_campaign=bio")}}catch(e){}</script>') + old_links
    draft = '<aside class="draft" data-noreveal aria-label="Preview">Private preview. Not live.</aside>' if DRAFT else ""
    find = ('<meta name="claude:search" content="Private preview of the new Investment Banking Interviews website: free guides, 136 interview questions with drawings and worked examples, flashcards, guides by bank type and city, articles, a 30-day plan, '
            'a mock interview kit, a recruiting calendar, product pages and a bundle. White, ink and red, one clean typeface. Not live.">') if DRAFT and path == "/" else ""
    v = ASSET_V
    stick = (f'<aside class="sticky" aria-label="Free guide offer"><span><b>Free guide</b>Walk me through a DCF</span>'
             f'<a class="btn btn--plain" href="{CTA_HREF}">{CTA_LABEL}</a></aside>') if sticky else ""
    if sticky_html:
        stick = sticky_html
    prog = '<div class="progress" aria-hidden="true"></div>' if progress else ""
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(full)}</title>{find}<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#F5F5F7">{'' if DRAFT else '<meta name="ib-count" content="/api/hit">'}
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Investment Banking Interviews">
<meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css?v={v}">{"".join(f'<link rel="stylesheet" href="/{c}?v={v}">' for c in (css or "").split())}
<script>document.documentElement.className+=" js"+(/^Mac|^iP/.test(navigator.platform)?" sf":"");try{{if(localStorage.getItem("ibi-still")){{document.documentElement.className+=" still";var mm=window.matchMedia;window.matchMedia=function(q){{return/reduced-motion: ?reduce/.test(q)?{{matches:true,media:q,addEventListener:function(){{}},addListener:function(){{}}}}:mm.call(window,q)}}}}}}catch(e){{}}setTimeout(function(){{if(!window.__ib)document.documentElement.classList.remove("js")}},3000)</script>
{old_links}<script src="/site.js?v={v}" defer></script>{"".join(f'<script src="/{j}?v={v}" defer></script>' for j in (js or "").split())}</head><body>
<a class="skip" href="#main">Skip to content</a>{prog}
{header(path) if minimal is None else header_min(minimal)}
{draft}<main id="main">{body}</main>
{footer() if minimal is None else footer_min()}
{stick}</body></html>"""
    out = DIST / path.strip("/") / "index.html" if path != "/404.html" else DIST / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out


def card(item, href, free):
    import products
    tag = '<span class="tag free">Free</span>' if free else ('<span class="tag free">Available</span>' if item.get("buy") else f'<span class="tag soon">{products.READY}</span>')
    price = "Free" if free else item["price"]
    return (f'<a class="card" href="{href}"><div><span class="tag">{E(item["tag"])}</span> {tag}</div>'
            f'<h3>{E(item["title"])}</h3><p>{E(item["blurb"])}</p>'
            f'<div class="meta"><span>{E(item["kind"])}</span><span>{E(price)}</span></div></a>')


def guide_cards():
    return "".join(card(g, f"/guides/{g['slug']}/", True) for g in GUIDES)


def product_cards():
    return "".join(card(p, f"/products/{p['slug']}/", False) for p in PRODUCTS)


def questions_ld():
    """Who publishes the site, for search engines. Home page only."""
    import questions
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "Investment Banking Interviews", "url": SITE + "/", "logo": SITE + "/og.png", "sameAs": [INSTAGRAM]}
    return questions.ld({"@context": "https://schema.org", "@graph": [org, {"@type": "WebSite", "name": "Investment Banking Interviews", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}}]})


def build():
    if not DRAFT:
        import launch
        left = launch.open_items()
        if left:
            sys.exit("NOT BUILT. Still open before launch:\n- " + "\n- ".join(left))
    global ASSET_V
    ASSET_V = asset_version()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    g0 = GUIDE_BY["dcf"]

    import quiz
    page("/quiz/", "How ready are you? A two-minute interview quiz", quiz.body(sys.modules[__name__]), "Ten quick investment banking interview questions, the reason behind every answer, and what to study first. Free, no email needed.",
         sticky=False, css="quiz.css", js="quiz.js", og="quiz")

    import practice
    page("/practice/", "Practice mode: 136 interview flashcards", practice.body(sys.modules[__name__]), "All 136 free investment banking interview questions as flashcards. Ten at a time, and the ones you miss come back. No sign-up.",
         sticky=False, css="bank.css practice.css", js="practice.js", og="practice")
    practice.write(DIST)

    # question of the day (site/today.py) and the three calculators (site/calc.py proves the numbers first)
    import today
    me = sys.modules[__name__]
    page("/today/", "Investment banking question of the day", today.body(me), "One investment banking interview question a day, free: the answer, an everyday example and a picture you can share on Stories.",
         sticky=False, css="bank.css today.css", js="today.js", og="today")
    today.write(DIST)
    import calc
    page("/calculators/", "DCF, LBO and three-statement calculators", calc.body(me), "Move one number and watch a DCF, an LBO or the three financial statements change, with the reason in plain words. Free, made for your phone.",
         sticky=False, css="shop.css calc.css", js="calc.js", og="calculators")

    # home (W2): site/home.py builds the hero scene and sections [01] to [06]
    import home
    page("/", None, home.body(sys.modules[__name__]) + questions_ld(),
         "Don't just memorize. Understand. Question banks, models and free guides for investment banking interviews, with a two-minute readiness quiz.", css="home.css today.css move.css", js="today.js move.js")

    # W3: build a DCF in six scrolls (site/dcf.py checks every number before the page is written)
    import dcf
    page("/build-a-dcf/", "Build a DCF in six scrolls", dcf.body(sys.modules[__name__]),
         "Watch a DCF valuation assemble as you scroll: free cash flow, terminal value, discounting, enterprise value and share price, then move WACC and growth yourself.",
         progress=True, css="dcf.css")

    # W5 library, free guides and guide pages (site/products.py: objects, sticky panel, previews, tiles, comparison)
    import products
    products.check()
    page("/library/", "Library", products.library_body(sys.modules[__name__]),
         "Every free guide and paid resource for investment banking interviews in one place, side by side.", css="shop.css", og="library")
    page("/free-guides/", "Free guides", products.free_guides_body(sys.modules[__name__]),
         "Free investment banking interview guides: DCF, the three statements and why investment banking.", css="shop.css")
    for g in GUIDES:
        page(f"/guides/{g['slug']}/", g["title"].rstrip("."), products.item_body(sys.modules[__name__], g), g["blurb"],
             sticky_html=products.sticky_bar(g), css="shop.css", og=g["slug"])

    import pages
    today = date.today()
    info = pages.check(today)
    print("calendar:", info["open"], "open,", info["upcoming"], "opening next")

    # W4 funnel pages: one screen decides (site/funnel.py checks every outcome against the guide's contents)
    import funnel
    funnel.check()
    for n, g in enumerate(GUIDES, 1):
        page(f"/go/{g['go'][3:]}/", g["title"].rstrip("."), funnel.go_body(sys.modules[__name__], g, n), g["blurb"],
             sticky=False, og=g["slug"], minimal="", css="funnel.css")
    # thank-you pages: forms land here after Kit accepts the address (site.js), or Kit can redirect here itself
    page("/thanks/", "Check your inbox", funnel.thanks_body(sys.modules[__name__], ""), "Your free guide is on its way.", sticky=False, noindex=True, minimal="Thank you", css="funnel.css shop.css")
    for key in FORMS:
        page(f"/thanks/{key}/", "Check your inbox" if key in SHORT else "You're on the list", funnel.thanks_body(sys.modules[__name__], key),
             "Thanks for signing up.", sticky=False, noindex=True, minimal="Thank you", css="funnel.css shop.css")
    # where Kit sends people after they confirm: the guide itself, four lessons and one offer. Not linked from the site.
    for g in GUIDES:
        page(f"/your-guide/{g['slug']}/", "Your guide is ready", funnel.guide_body(sys.modules[__name__], g), "Your free guide, ready to download.",
             sticky=False, noindex=True, minimal="Your guide", css="funnel.css shop.css")
    page("/thanks/order/", "Thank you for your order", pages.order_body(sys.modules[__name__]), "Your files are in your receipt email.", sticky=False, noindex=True, minimal="Thank you", css="funnel.css shop.css")

    # W5 product pages
    for p in PRODUCTS:
        page(f"/products/{p['slug']}/", p["title"].rstrip("."), products.item_body(sys.modules[__name__], p), p["blurb"],
             sticky_html=products.sticky_bar(p), css="shop.css", og=p["slug"])

    # W6 question bank: /questions/, a page per topic and per question (site/questions.py runs every check script first)
    import questions
    qinfo = questions.check()
    q_routes = questions.build(sys.modules[__name__])
    print("question bank:", qinfo["pages"], "questions,", qinfo["scripts"], "check scripts passed")

    # W12a articles (site/articles.py runs every article's check script first)
    import articles
    print("articles:", articles.check(), "check scripts passed")
    a_routes = articles.build(sys.modules[__name__])

    # W8 service pages (site/pages.py)
    page("/start-here/", "Start here", pages.start_body(sys.modules[__name__]), "Where to start preparing for investment banking interviews: three routes, by background and by the time you have left.", css="pages.css", og="start-here")

    # W7 the 30-day Superday plan (site/plan.py checks every practice link and the date anchor; plan.css and plan.js only here)
    import plan
    pinfo = plan.check()
    page("/superday-prep/", "30-day Superday prep", plan.body(sys.modules[__name__]),
         "A free 30-day plan to prepare for an investment banking Superday: technicals, valuation, deals, behavioral stories and mock interviews. Progress saved in your browser.",
         progress=True, css="plan.css", js="plan.js")
    print("superday plan:", pinfo["days"], "days,", pinfo["links"], "practice links checked")

    page("/calendar/", "Investment banking recruiting calendar", pages.calendar_body(sys.modules[__name__], today),
         "Investment banking application dates taken only from the firms' own careers pages, each with its source and the day we checked it.", css="pages.css", og="calendar")
    page("/news/", "The weekly brief", pages.brief_body(sys.modules[__name__]), "Five finance stories a week, each with the interview question it could turn into and an answer.", css="pages.css", og="news")
    page("/faq/", "FAQ", pages.faq_body(sys.modules[__name__]), "Delivery, refunds, tax and who the materials are for.", css="pages.css")
    page("/mock-interviews/", "Mock interview kit", pages.mock_body(sys.modules[__name__]), "A free 30-minute investment banking mock interview to run with a friend: seven questions, the timing and a score sheet.", css="pages.css", og="mock-interviews")
    page("/who-does-what/", "Who does what in a deal", pages.deal_body(sys.modules[__name__]), "What investment banks, private equity firms, lenders and stock exchanges each do, explained by following one invented deal.", css="pages.css")
    page("/recommended/", "Recommended courses", pages.recommended_body(sys.modules[__name__]), "Free and paid courses worth your time for investment banking interviews, who each one suits and who should skip it.", css="pages.css", og="recommended")
    page("/clubs/", "For finance clubs", pages.clubs_body(sys.modules[__name__]), "A free one-hour investment banking interview session for finance clubs and societies, and group copies of the paid guides.", css="pages.css")
    page("/refunds/", "Refund policy", pages.refunds_body(), "Refund policy for Investment Banking Interviews.", css="pages.css")
    page("/cancel/", "Withdraw from a contract or cancel an order", pages.cancel_body(DRAFT), "Withdraw from your purchase online in two steps and get a refund.", css="pages.css", js="withdraw.js", sticky=False)
    page("/accessibility/", "Accessibility", pages.accessibility_body(), "What we do so everyone can use this site, how to stop its animations, and how to report a problem.", css="pages.css", sticky=False)
    page("/terms/", "Terms of use", pages.terms_body(), "Terms of use for Investment Banking Interviews.", css="pages.css")
    page("/privacy/", "Privacy policy", pages.privacy_body(), "Privacy policy for Investment Banking Interviews.", css="pages.css")
    page("/links/", "Links", pages.links_body(sys.modules[__name__]), "Links from @investmentbankinginterviews.", sticky=False, minimal="Links", css="pages.css")

    # design system reference (noindex, not in the sitemap): every W1 component on one page, used by the QA runs
    sw = [("Ink", "#1D1D1F", "#F5F5F7"), ("Paper", "#F5F5F7", "#1D1D1F"), ("White", "#FFFFFF", "#1D1D1F"),
          ("Red, the only accent", "#D93A12", "#FFFFFF"), ("Night", "#000000", "#F5F5F7"), ("Line", "#D2D2D7", "#1D1D1F")]
    swatches = "".join(f'<div class="swatch" style="background:{bg};color:{fg}">{E(n)}<br>{bg}</div>' for n, bg, fg in sw)
    ix = "".join(f'<li><a href="/guides/{g["slug"]}/"><span class="idx">{i}</span><span class="t">{E(g["title"].rstrip("."))}</span><span class="m">{E(g["kind"])}</span></a></li>'
                 for i, g in enumerate(GUIDES, 1))
    tiles = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{E(x)}</p>' for x in a)}</details>" for _, q, a in QUESTIONS[:3])
    page("/system/", "Design system", f"""<section><div class="wrap"><p class="label">Design system v2 · internal reference</p>
<h1 data-split>Calm, precise, <em>expensive</em><span class="dot">.</span></h1><p class="lead">Every component of the site on one page. Not linked from the site and not indexed.</p></div></section>
<section class="alt"><div class="wrap">{s_head(1, "Palette and <em>type</em>.", "One family for everything: San Francisco on Apple devices, Inter everywhere else.")}
<div class="grid grid--3">{swatches}</div>
<div style="margin-top:64px"><p class="h1">Headline 120<span class="dot">.</span></p><p class="h2">Section <em>headline</em> 80.</p><h3>Card title, thirty pixels.</h3>
<p class="lead">Lead paragraph. Plain, sharp English, one idea per screen.</p><p>Body text at seventeen pixels with a comfortable measure.</p><p class="label">Label · 01 / 05</p></div></div></section>
<section><div class="wrap">{s_head(2, "Actions and <em>tags</em>.")}
<div class="actions"><a class="btn" href="{CTA_HREF}">{CTA_LABEL}</a><a class="btn ghost" href="/library/">Ghost button</a><a class="btn btn--sm" href="/library/">Small</a><a class="link" href="/library/">Text link</a></div>
<div class="actions" style="margin-top:24px"><span class="tag">Valuation</span><span class="tag free">Free</span><span class="tag soon">{products.READY}</span><span class="counter"><b>01</b> / 05</span></div></div></section>
<section class="alt"><div class="wrap">{s_head(3, "Figures that <em>count</em>.", "Count-ups start at zero when they enter the screen. The HTML always holds the real number.")}
<div class="stats"><div class="stat"><span class="num" data-count="650">650</span><p class="label">Questions</p></div><div class="stat"><span class="num" data-count="30">30</span><p class="label">Days</p></div>
<div class="stat"><span class="num" data-count="7.5" data-dec="2" data-prefix="$">$7.50</span><p class="label">Decimals and prefix</p></div></div></div></section>
{marquee([q for _, q, _ in QUESTIONS])}
<section><div class="wrap">{s_head(4, "Catalogue <em>index</em>.")}<ul class="ix">{ix}</ul></div></section>
<section class="alt"><div class="wrap">{s_head(5, "Cards and <em>detail</em> tiles.")}<div class="grid">{guide_cards()}</div><div style="margin-top:64px">{tiles}</div></div></section>
<section><div class="wrap"><div class="two"><div>{s_head(6, "Sign-up <em>form</em>.")}</div><div class="panel"><p class="kicker">Weekly brief</p>{kit_form('brief', 'Send me the weekly email', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></div></section>
<section><div class="wrap"><div class="two"><div><p class="h2">No <em>parallax</em>.</p></div><div><p class="lead">Nothing follows the scroll at its own speed, because that makes some people dizzy.</p></div></div></div></section>
{cta_band('dcf', 7)}""", "Design system reference.", noindex=True, progress=True)

    # 404: old links land somewhere useful
    page("/404.html", "Page moved", pages.notfound_body(sys.modules[__name__]), "Page moved.", noindex=True, css="pages.css")

    # redirects for old or guessed paths (Cloudflare Pages _redirects)
    (DIST / "_redirects").write_text("\n".join([
        "/free /free-guides/ 301", "/guide /go/dcf/ 301", "/guides /guides/articles/ 301", "/dcf /go/dcf/ 301", "/landing /go/dcf/ 301",
        "/go /go/dcf/ 301", "/products /library/ 301", "/superday /superday-prep/ 301", "/prep /superday-prep/ 301",
        "/statements /go/statements/ 301", "/products/400-technical-questions/ /products/technical-interview-playbook/ 301", "/why /go/why/ 301", "/articles /guides/articles/ 301", "/flashcards /practice/ 301", "/question /today/ 301", "/calculator /calculators/ 301", "/lbo-calculator /calculators/ 301", "/shop /links/ 301", "/bundle /products/all-access/ 301", "/mock /mock-interviews/ 301", "/courses /recommended/ 301", "/refund /refunds/ 301", "/withdraw /cancel/ 301", "/recesso /cancel/ 301", "/why-ib /go/why/ 301", ""]))
    if (ROOT / "static").exists():
        shutil.copytree(ROOT / "static", DIST, dirs_exist_ok=True)
        for f in DIST.glob("*.css"):
            f.write_text(still_rules(f.read_text()))
        minify_css(DIST / "site.css")
        minify_css(DIST / "shop.css")
        minify_css(DIST / "bank.css")
        minify_css(DIST / "plan.css")
        for f in ("pages.css", "home.css", "dcf.css", "funnel.css", "quiz.css", "practice.css", "today.css", "calc.css", "move.css"):
            minify_css(DIST / f)
        minify_js(DIST / "site.js")
        minify_js(DIST / "plan.js")
        minify_js(DIST / "quiz.js")
        for f in ("practice.js", "today.js", "calc.js", "move.js", "withdraw.js"):
            minify_js(DIST / f)
    (DIST / "_headers").write_text("/downloads/guides/*\n  X-Robots-Tag: noindex\n")   # the free guides are for people who asked, not for search results
    (DIST / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if DRAFT else f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    urls = ["/", "/build-a-dcf/", "/library/", "/free-guides/", "/start-here/", "/quiz/", "/practice/", "/today/", "/calculators/", "/superday-prep/", "/calendar/", "/news/", "/mock-interviews/", "/who-does-what/", "/recommended/", "/clubs/", "/faq/", "/refunds/", "/cancel/", "/accessibility/", "/terms/", "/privacy/"] + \
           [f"/guides/{g['slug']}/" for g in GUIDES] + [f"/products/{p['slug']}/" for p in PRODUCTS] + a_routes + q_routes
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                                      "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    (DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1D1D1F"/>'
                                      '<text x="10" y="44" font-family="-apple-system,Inter,Arial,sans-serif" font-weight="700" font-size="34" fill="#fff">IB</text><circle cx="52" cy="42" r="5" fill="#D93A12"/></svg>')
    og()
    print("built", sum(1 for _ in DIST.rglob("*.html")), "pages")


def minify_css(f):
    """Strip comments and spare whitespace from the shipped stylesheet (the source stays readable)."""
    import re
    c = re.sub(r"/\*.*?\*/", "", f.read_text(), flags=re.S)
    c = re.sub(r"\s+", " ", c)
    c = re.sub(r"\s*([{};,>])\s*", r"\1", c)
    c = re.sub(r";}", "}", c)
    f.write_text(c.strip() + "\n")


def minify_js(f):
    """Drop whole-line block comments, indentation and blank lines from shipped JS. Line breaks stay, so no statement
    is joined; a comment that shares a line with code is left alone."""
    out, skip = [], False
    for line in f.read_text().splitlines():
        s = line.strip()
        if skip:
            if "*/" in s:
                skip = False
                rest = s[s.index("*/") + 2:].strip()
                if rest:
                    out.append(rest)
            continue
        if s.startswith("/*") and "*/" not in s[2:]:
            skip = True
            continue
        if s.startswith("/*") and s.endswith("*/") and s.index("*/", 2) == len(s) - 2:
            continue
        if s:
            out.append(s)
    f.write_text("\n".join(out) + "\n")


def og():
    """Share images in the site's own type: one for the site and one for each page that passes og=."""
    from PIL import Image, ImageDraw, ImageFont
    fonts = ROOT / "og-fonts"
    bold = lambda n: ImageFont.truetype(str(fonts / "bold.ttf"), n)
    small = ImageFont.truetype(str(fonts / "text.ttf"), 28)
    W, H = 1200, 630

    def draw(text, out, foot):
        im = Image.new("RGB", (W, H), "#F5F5F7")
        d = ImageDraw.Draw(im)
        d.text((72, 72), "Investment Banking Interviews", font=small, fill="#6E6E73")
        end = text[-1] if text[-1] in "?" else "."
        text = text.rstrip(".?")
        for size in (120, 104, 90, 78, 68):
            f, lines, cur = bold(size), [], ""
            for w in text.split():
                t = (cur + " " + w).strip()
                if d.textlength(t + end, font=f) > W - 160 and cur:
                    lines.append(cur)
                    cur = w
                else:
                    cur = t
            lines.append(cur)
            if len(lines) * size * 1.04 <= 350:
                break
        y = 520 - len(lines) * size * 1.04
        for i, ln in enumerate(lines):
            d.text((68, y), ln, font=f, fill="#1D1D1F")
            if i == len(lines) - 1:
                d.text((68 + d.textlength(ln, font=f), y), end, font=f, fill="#D93A12")
            y += size * 1.04
        d.text((72, 556), foot, font=small, fill="#6E6E73")
        d.rectangle([W - 72 - 88, 562, W - 72, 566], fill="#D93A12")
        im.convert("P", palette=Image.ADAPTIVE, colors=32).save(out)

    draw(MOTTO, DIST / "og.png", SITE.split("//")[1])
    (DIST / "og").mkdir(exist_ok=True)
    for k, t in _OG.items():
        draw(t, DIST / "og" / f"{k}.png", SITE.split("//")[1])


if __name__ == "__main__":
    build()
