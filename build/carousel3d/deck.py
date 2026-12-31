"""Build a 3D carousel: Blender renders each slide's scene, Chromium sets the headline over it, and every slide is checked.

    python3 build/carousel3d/deck.py <deck> [--slides 1,4] [--draft]      deck = a file in build/carousel3d/decks/, without .py
    python3 build/carousel3d/deck.py <deck> --queue 2027-01-01            copy to images/ and queue for 08:00 ET that day

A deck file defines SLUG, SERIES, KIND ("regular", "opening" or "company"), PRODUCT (a key of site/content.py), CAPTION, SLIDES, and for
an opening or company deck SOURCES. A slide is dict(head, accent, col, sub, note, cam, scene): head white, accent coloured on the next
line, sub small under it, note at the foot. Guide: docs/production/carousel-3d.md."""
import argparse
import base64
import concurrent.futures as cf
import datetime as dt
import html
import importlib
import json
import pathlib
import subprocess
import sys
import zoneinfo

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(HERE), str(HERE / "decks"), str(ROOT / "site")]
import look as L  # noqa: E402

OUT = ROOT / "build" / "out"
SAFE_X, TOP, FOOT = 76, 150, 1212          # type stays inside these; the header and footer have their own rows


def css():
    f = lambda n: base64.b64encode((ROOT / "build/fonts" / f"{n}.woff2").read_bytes()).decode()
    faces = "".join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{f(n)})}}" for fam, w, n in
                    (("S", 700, "serif700"), ("P", 400, "sans400"), ("P", 500, "sans500"), ("P", 600, "sans600")))
    return faces + f"""*{{margin:0;box-sizing:border-box}}body{{width:{L.W}px;height:{L.H}px;overflow:hidden;color:#fff;font-family:P}}
.bg{{position:absolute;inset:0;width:{L.W}px;height:{L.H}px}}.shade{{position:absolute;left:0;right:0;bottom:0;height:260px;
background:linear-gradient(transparent,{L.NAVY_END}f0 62%)}}.r{{position:absolute;left:76px;right:76px;display:flex;justify-content:space-between;
align-items:center;font-weight:600;font-size:25px}}.h{{top:64px;letter-spacing:.11em}}.h b{{font:700 40px S;letter-spacing:0;margin-right:16px}}
.h i,.f i{{font-style:normal;color:{L.CORAL}}}.h span{{display:flex;align-items:center;color:#B9C7D8}}.f{{bottom:58px;color:#D5DEE8}}
.t{{position:absolute;left:76px;right:76px;top:{TOP}px}}h1{{font:700 84px/1.04 S;letter-spacing:-.018em;text-wrap:balance}}
h1 em{{font-style:normal;display:block}}.s{{margin-top:20px;font:500 35px/1.32 P;color:#D5DEE8;text-wrap:pretty}}
.n{{position:absolute;left:76px;right:76px;bottom:128px;font:500 35px/1.32 P;color:#fff;text-wrap:pretty}}.n b{{color:{L.GOLD};font-weight:600}}"""


def page(d, i, bg):
    s, n = d.SLIDES[i], len(d.SLIDES)
    e = html.escape
    size = s.get("size", 84)
    cue = "Swipe &rarr;" if i < n - 1 else "Link in bio"
    if s.get("save"):
        cue = "Save this &rarr;"
    return f"""<meta charset=utf-8><style>{css()}</style><img class=bg src="data:image/png;base64,{base64.b64encode(bg.read_bytes()).decode()}">
<div class=shade></div><div class="r h"><span><b style="color:#fff">IB<i>.</i></b>{e(d.SERIES.upper())}</span><i>{i+1:02d} / {n:02d}</i></div>
<div class=t><h1 class=m style="font-size:{size}px">{e(s['head'])}{f'<em style="color:{L.COL[s.get("col", "gold")]}">{e(s["accent"])}</em>' if s.get('accent') else ''}</h1>
{f'<p class="s m">{e(s["sub"])}</p>' if s.get('sub') else ''}</div>{f'<p class="n m">{s["note"]}</p>' if s.get('note') else ''}
<div class="r f"><span>{L.HANDLE}</span><i>{cue}</i></div>"""


def scene(name, i, png, draft):
    import kit
    d = importlib.import_module(name)
    kit.reset()
    kit.stage(d.SLIDES[i].get("cam"))
    d.SLIDES[i]["scene"](kit)
    png.with_suffix(".json").write_text(json.dumps(kit.extent()))
    kit.shoot(png, 12 if draft else 32, 50 if draft else 100)


def compose(d, todo, work):
    from playwright.sync_api import sync_playwright
    bad = []
    exe = next((str(p) for p in (pathlib.Path("/opt/pw-browsers/chromium"),) if p.is_file()), None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe)
        pg = b.new_page(viewport=dict(width=L.W, height=L.H))
        for i in todo:
            pg.set_content(page(d, i, work / f"s{i+1:02d}.png"))
            pg.evaluate("document.fonts.ready")
            x0, y0, x1, y1 = json.loads((work / f"s{i+1:02d}.json").read_text())
            floor = 1190 if d.SLIDES[i].get("note") else 1262
            if x0 < 14 or x1 > L.W - 14 or y1 > floor:
                bad.append(f"slide {i+1}: the picture runs off: x {x0}..{x1} (14..{L.W-14}), bottom {y1} (max {floor})")
            for r in pg.evaluate("""[...document.querySelectorAll('.m')].map(e=>{const g=document.createRange();g.selectNodeContents(e);
                    const r=g.getBoundingClientRect();return [e.textContent.slice(0,40),r.left,r.top,r.right,r.bottom,e.className]})"""):
                if r[1] < SAFE_X - 2 or r[3] > L.W - SAFE_X + 2 or r[4] > L.H - 120 or r[2] < TOP - 24:
                    bad.append(f"slide {i+1}: type outside the safe area: {r}")
                if r[5] != "n m" and r[4] > y0 + 6:
                    bad.append(f"slide {i+1}: type runs to y {r[4]:.0f} but the picture starts at y {y0}")
            pg.screenshot(path=str(OUT / d.SLUG / f"{d.SLUG}-{i+1:02d}.jpg"), type="jpeg", quality=92)
        b.close()
    return bad


def check(d):
    """What must hold before a deck may be queued."""
    from content import PRODUCTS
    bad, n = [], len(d.SLIDES)
    prices = {p["key"]: p["price"] for p in PRODUCTS}
    if not 6 <= n <= 10:
        bad.append(f"{n} slides (6 to 10)")
    if d.PRODUCT not in prices:
        bad.append(f"PRODUCT {d.PRODUCT} is not sold on the site")
    elif prices[d.PRODUCT] not in " ".join(str(d.SLIDES[-1].get(k, "")) for k in ("head", "accent", "sub", "note")):
        bad.append(f"the last slide does not show the product's price {prices[d.PRODUCT]}")
    if "link in bio" not in d.CAPTION.lower() and "link in our bio" not in d.CAPTION.lower():
        bad.append("the caption does not send people to the link in bio")
    words = d.CAPTION + json.dumps([{k: v for k, v in s.items() if isinstance(v, str)} for s in d.SLIDES], ensure_ascii=False)
    if "\u2014" in words or "\u2013" in words:
        bad.append("a long dash")
    if len(d.CAPTION) > 2200 or d.CAPTION.count("#") > 5:
        bad.append("caption over 2,200 characters or 5 hashtags")
    if d.KIND not in ("regular", "opening", "company"):
        bad.append("KIND must be regular, opening or company")
    if d.KIND != "regular":
        if not getattr(d, "SOURCES", None):
            bad.append("an opening or company deck needs SOURCES (official pages)")
        if "not affiliated" not in d.CAPTION.lower():
            bad.append("a deck that names a firm needs 'Not affiliated' in its caption")
    return bad


def queue(d, day):
    from PIL import Image
    bad = check(d)
    files = [OUT / d.SLUG / f"{d.SLUG}-{i+1:02d}.jpg" for i in range(len(d.SLIDES))]
    for f in files:
        if not f.exists() or Image.open(f).size != (L.W, L.H) or f.stat().st_size > 7_500_000:
            bad.append(f"missing or wrong slide {f.name}")
    m = json.loads((ROOT / "posts.json").read_text())
    if m.get("api_block"):
        bad.append("posts.json has an api_block")
    at = dt.datetime.combine(dt.date.fromisoformat(day), dt.time(8), zoneinfo.ZoneInfo("America/New_York")).astimezone(dt.timezone.utc)
    for p in m["posts"]:
        if p.get("kind3d") and p["id"] != d.SLUG and p["scheduled_utc"][:10] == at.isoformat()[:10]:
            bad.append(f"{p['id']} already has {day}")
        if p["id"] == d.SLUG and p.get("published_id"):
            bad.append("already posted")
    if bad:
        sys.exit("NOT QUEUED\n- " + "\n- ".join(bad))
    for f in files:
        (ROOT / "images" / f.name).write_bytes(f.read_bytes())
    e = dict(id=d.SLUG, series=d.SERIES, kind3d=d.KIND, product=d.PRODUCT, scheduled_utc=at.strftime("%Y-%m-%dT%H:%M:%S"), caption=d.CAPTION.strip(),
             published_id=None, images=[f.name for f in files])
    if d.KIND != "regular":
        e["sources"] = d.SOURCES
    m["posts"] = [p for p in m["posts"] if p["id"] != d.SLUG] + [e]        # never re-sort: other runs edit this file too
    (ROOT / "posts.json").write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    print(f"queued {d.SLUG} for {day} 08:00 ET, {len(files)} slides")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("deck")
    a.add_argument("--slides")
    a.add_argument("--draft", action="store_true")
    a.add_argument("--queue")
    a.add_argument("--scene", type=int)
    a = a.parse_args()
    d = importlib.import_module(a.deck)
    work = OUT / d.SLUG / "scenes"
    work.mkdir(parents=True, exist_ok=True)
    if a.scene is not None:
        return scene(a.deck, a.scene, work / f"s{a.scene+1:02d}.png", a.draft)
    if a.queue:
        return queue(d, a.queue)
    todo = [int(x) - 1 for x in a.slides.split(",")] if a.slides else range(len(d.SLIDES))

    def run(i):
        r = subprocess.run([sys.executable, __file__, a.deck, "--scene", str(i)] + (["--draft"] if a.draft else []), capture_output=True, text=True)
        if r.returncode or not (work / f"s{i+1:02d}.png").exists():
            return f"slide {i+1}: {(r.stderr or r.stdout)[-900:]}"
    with cf.ThreadPoolExecutor(2) as ex:                       # each render already uses every core
        bad = [x for x in ex.map(run, todo) if x]
    if bad:
        sys.exit("\n".join(bad))
    bad = compose(d, todo, work) + check(d)
    from PIL import Image
    ims = [Image.open(OUT / d.SLUG / f"{d.SLUG}-{i+1:02d}.jpg").resize((540, 675)) for i in todo]
    cols = min(4, len(ims))
    sh = Image.new("RGB", (cols * 550, -(-len(ims) // cols) * 685))
    for k, im in enumerate(ims):
        sh.paste(im, (k % cols * 550, k // cols * 685))
    sh.save(OUT / d.SLUG / "sheet.jpg", quality=88)
    print("\n".join(bad) if bad else "OK", "\nLOOK at", OUT / d.SLUG / "sheet.jpg")


if __name__ == "__main__":
    main()
