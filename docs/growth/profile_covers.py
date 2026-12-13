"""Highlight covers for G5 (docs/growth/profile.md, 13 Dec 2026).

Six 1080 x 1920 covers on the brand grounds (docs/brand-system.md), red, ink and teal in turn (paper was tried first and
vanished against the white profile page): one word in Source Serif 4 700 with a red full stop (ink on red and teal), centred, sized so the word sits inside the circle Instagram crops from the
middle of the cover. The render measures the word and fails if it leaves a 640 px wide box around the centre (the
circle is about 1080 px across before it shrinks to the profile, so 640 px leaves a safe margin all round).
Also writes profile/highlights-preview.png: the six covers as circles at 120 px, the size check by eye.

    python3 docs/growth/profile_covers.py
"""
import pathlib

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "growth" / "profile"
FONTS = ROOT / "build" / "fonts"
INK, RED, TEAL, PAPER = "#0A0A0A", "#D93A12", "#0F766E", "#F7F5F2"
SAFE = 640

# (file, highlight title, cover word, ground, text colour, full stop colour)
COVERS = [
    ("1-start-here", "Start here", "START", RED, "#FFFFFF", INK),
    ("2-free-guide", "Free guide", "DCF", INK, "#FFFFFF", RED),
    ("3-deadlines", "Deadlines", "DATES", TEAL, "#FFFFFF", INK),
    ("4-accounting", "Accounting", "P&amp;L", RED, "#FFFFFF", INK),
    ("5-valuation", "Valuation", "EV", INK, "#FFFFFF", RED),
    ("6-fit", "Fit", "WHY", TEAL, "#FFFFFF", INK),
]


def html(word, ground, fg, dot, size):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Serif';src:url('{(FONTS / "serif700.woff2").as_uri()}') format('woff2');font-weight:700}}
html,body{{margin:0;width:1080px;height:1920px;background:{ground};overflow:hidden}}
.w{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-family:'Serif',serif;font-weight:700;
  font-size:{size}px;line-height:1;color:{fg};text-align:center;white-space:nowrap;letter-spacing:-.01em}}
</style></head><body><div class="w" id="w">{word}<span style="color:{dot}">.</span></div></body></html>"""


def main():
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    report = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for name, title, word, ground, fg, dot in COVERS:
            size = 300
            while True:
                pg.set_content(html(word, ground, fg, dot, size))
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                r = pg.evaluate("(() => {const r = document.getElementById('w').getBoundingClientRect(); return [r.width, r.height]})()")
                if r[0] <= SAFE or size <= 90:
                    break
                size -= 10
            assert r[0] <= SAFE and r[1] <= SAFE, (name, r)
            pg.screenshot(path=str(OUT / f"highlight-{name}.png"))
            report.append((name, title, word, size, round(r[0]), round(r[1])))
        b.close()
    # preview: each cover as Instagram shows it, a circle cut from the centre square, at 120 px
    d, gap = 120, 40
    sheet = Image.new("RGB", (len(COVERS) * (d + gap) + gap, d + 2 * gap), "#FFFFFF")
    mask = Image.new("L", (d, d), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, d - 1, d - 1), fill=255)
    for i, (name, *_ ) in enumerate(COVERS):
        im = Image.open(OUT / f"highlight-{name}.png").convert("RGB").crop((0, 420, 1080, 1500)).resize((d, d), Image.LANCZOS)
        sheet.paste(im, (gap + i * (d + gap), gap), mask)
    sheet.save(OUT / "highlights-preview.png")
    for row in report:
        print("cover %-14s title %-11s word %-13s size %3d px  box %d x %d (limit %d)" % (row[0], row[1], row[2], row[3], row[4], row[5], SAFE))


if __name__ == "__main__":
    main()
