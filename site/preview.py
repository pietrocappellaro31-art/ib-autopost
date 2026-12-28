"""Turns the draft build (site/dist) into a folder that works as a private preview on claude.ai:
    IB_TEST_BUY=1 python3 site/gen.py && python3 site/preview.py OUT     (IB_TEST_BUY shows the shop as on launch day; its links are intercepted)
A preview is not served from the root of a host, so every link that starts with / (styles, fonts, scripts, images, pages) has to be
relative there; without this the preview is bare text. It also cannot send forms or download files, so preview.js says so instead of failing.
Never deploy OUT: the real site is site/dist."""
import re
import shutil
import sys
from pathlib import Path

DIST = Path(__file__).parent / "dist"
SKIP = {"_redirects", "_headers", "robots.txt", "sitemap.xml"}
ATTR = re.compile(r'\b(href|src|action|poster)="/([^"/][^"]*)?"')
JS = """(function(){"use strict";
var up=document.currentScript.getAttribute("data-up"),box;
function say(t,link,label){if(!box){box=document.createElement("div");box.setAttribute("role","status");
box.style.cssText="position:fixed;left:16px;right:16px;bottom:16px;z-index:999;max-width:460px;margin:auto;padding:16px 20px;background:#141210;color:#fff;font:400 15px/1.5 -apple-system,Inter,sans-serif;border-radius:16px;box-shadow:0 8px 30px rgba(0,0,0,.25)";document.body.appendChild(box)}
box.textContent=t+" ";if(link){var a=document.createElement("a");a.href=link;a.textContent=label;a.style.cssText="color:#fff;text-decoration:underline";box.appendChild(a)}
box.hidden=false;clearTimeout(say.t);say.t=setTimeout(function(){box.hidden=true},9000)}
var guides=GUIDES_JSON;
document.addEventListener("submit",function(e){if(!e.target.hasAttribute("data-f"))return;e.preventDefault();e.stopImmediatePropagation();var k=e.target.getAttribute("data-f")||"";
if(guides[k])say("Preview: no email was sent. On the real site the guide arrives by email.",up+"read/"+k+"/index.html","Open the guide now");
else say("This is a preview, so nothing was sent.",up+"thanks/"+(k==="brief"?k+"/":"")+"index.html","See the page that comes next")},true);
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;
if(a.href.indexOf("https://payhip.com/b/TEST-")===0){e.preventDefault();e.stopPropagation();say("Preview: this button opens the Payhip checkout once the site is live. Nothing was charged.");return}
if(a.hasAttribute("download")&&/free-sample/.test(a.getAttribute("href"))){e.preventDefault();location.href=up+"read/sample/index.html"}
else if(a.hasAttribute("download")){e.preventDefault();say("This file downloads on the real site. Downloads are off in this preview.")}},true);
})();
"""


# The free guides, readable in the preview: a form there cannot send an email, so it opens the guide's phone edition as pictures instead.
# Preview only. On the real site these four stay behind the email form or the sample link, and paid files are never copied here.
FREE = Path("/mnt/project-files/guides/free-guides")
READ = {"dcf": ("walk-me-through-a-dcf", "Walk me through a DCF", "/guides/dcf/"),
        "statements": ("how-the-three-statements-link", "How the three statements link", "/guides/three-statements/"),
        "why": ("why-investment-banking", "Why investment banking?", "/guides/why-ib/"),
        "sample": ("technical-interview-playbook-free-sample", "Playbook, free sample", "/products/technical-interview-playbook/")}
READER = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{title}</title>
<style>*{{box-sizing:border-box}}body{{margin:0;background:#E9E9ED;color:#141210;font:400 16px/1.5 -apple-system,BlinkMacSystemFont,Inter,sans-serif}}
header{{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:0 18px;min-height:56px;background:rgba(255,255,255,.96);border-bottom:1px solid #D9D9DE}}
header a{{color:#B32A0E;text-decoration:none;font-weight:500;padding:10px 0;white-space:nowrap}}header b{{flex:1;text-align:center;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600}}header span{{color:#66635F;white-space:nowrap;font-size:14px}}
main{{max-width:520px;margin:0 auto;padding:18px 12px 60px;display:grid;gap:14px}}main p{{margin:0 6px;font-size:14px;color:#55524E}}
img{{display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 10px 30px -18px rgba(0,0,0,.5);background:#fff}}</style></head><body>
<header><a href="{back}">Back</a><b>{title}</b><span>{n} pages</span></header><main><p>Private preview of the phone edition. Everyone who asks also gets the A4 edition to print.</p>{pages}</main></body></html>"""


def readers(out):
    import subprocess, tempfile
    from PIL import Image
    cache = Path("/home/user/reader-cache")
    for key, (name, title, back) in READ.items():
        pdf = FREE / f"{name}-phone.pdf"
        d = cache / f"{key}-{pdf.stat().st_size}"
        if not d.exists():
            with tempfile.TemporaryDirectory() as t:
                subprocess.run(["pdftoppm", "-scale-to-x", "900", "-scale-to-y", "-1", "-png", str(pdf), t + "/p"], check=True)
                d.mkdir(parents=True)
                ims = [Image.open(f).convert("RGB") for f in sorted(Path(t).glob("*.png"))]
                (d / "n.txt").write_text(str(len(ims)))
                for k in range(0, len(ims), 6):   # six pages in one picture, so the preview has few files
                    part = ims[k:k + 6]
                    strip = Image.new("RGB", (part[0].width, sum(x.height + 34 for x in part) - 34), "#E9E9ED")
                    y = 0
                    for x in part:
                        strip.paste(x, (0, y))
                        y += x.height + 34
                    strip.save(d / f"{k // 6 + 1}.webp", quality=80, method=6)
        to = out / "read" / key
        shutil.copytree(d, to, ignore=shutil.ignore_patterns("*.txt"))
        n = int((d / "n.txt").read_text())
        pages = ""
        for i in range(1, len(list(d.glob("*.webp"))) + 1):
            w, h = Image.open(d / f"{i}.webp").size
            pages += f'<img src="{i}.webp" width="{w}" height="{h}" alt="{title}, pages {i * 6 - 5} to {min(i * 6, n)} of {n}"{"" if i == 1 else ' loading="lazy"'}>'
        (to / "index.html").write_text(READER.format(title=title, back="../.." + back + "index.html", n=n, pages=pages))
        assert (out / back.strip("/") / "index.html").is_file(), back


def target(path):
    """/library/#x -> library/index.html#x ; /site.css?v=1 -> site.css"""
    path, _, frag = path.partition("#")
    path = path.partition("?")[0]
    if not path or path.endswith("/"):
        path += "index.html"
    elif "." not in path.rsplit("/", 1)[-1]:
        path += "/index.html"
    return path, ("#" + frag if frag else "")


def main(out):
    out = Path(out)
    if out.exists():
        shutil.rmtree(out)
    missing = set()
    for f in sorted(p for p in DIST.rglob("*") if p.is_file()):
        rel = f.relative_to(DIST)
        if rel.name in SKIP:
            continue
        to = out / rel
        to.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix not in (".html", ".css", ".js"):
            shutil.copy(f, to)
            continue
        up, s = "../" * (len(rel.parts) - 1), f.read_text()
        if f.suffix == ".css":
            s = re.sub(r"url\((['\"]?)/(?!/)", lambda m: f"url({m[1]}{up or './'}", s)
        elif f.suffix == ".html":
            def fix(m):
                p, frag = target(m[2] or "")
                if not (DIST / p).is_file():
                    missing.add(p)
                return f'{m[1]}="{up}{p}{frag}"'
            s = ATTR.sub(fix, s)
            s = re.sub(r'\bsrcset="([^"]*)"', lambda m: 'srcset="' + re.sub(r'(^|, )/', r'\1' + up, m[1]) + '"', s)
            s = re.sub(r"<script>\(function\(\)\{var m=.*?</script>", "", s, flags=re.S)   # old #links of the live site, absolute by nature
            s = s.replace("</head>", f'<script src="{up}preview.js" data-up="{up}"></script></head>', 1)
        to.write_text(s)
        assert f.suffix != ".html" or not re.search(r'\b(?:href|src)="/', s), rel
    import json
    (out / "preview.js").write_text(JS.replace("GUIDES_JSON", json.dumps({k: 1 for k in READ if k != "sample"})))
    readers(out)
    if missing:
        sys.exit(f"links to files that do not exist: {sorted(missing)}")
    print(f"preview: {sum(1 for p in out.rglob('*') if p.is_file())} files in {out}")


if __name__ == "__main__":
    main(sys.argv[1])
