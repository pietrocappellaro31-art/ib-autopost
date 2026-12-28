"""Preview page images for the library (W5, 13 Dec 2026). Run when a guide's previews or the Playbook free sample change:
python3 site/previews.py  ->  site/static/img/pv/<slug>-<n>.webp (thumb, 480 px) and <slug>-<n>-l.webp (lightbox, 1100 px).
Sources are real pages: products/<slug>/preview-*.jpg (the free guides, Product studio P1) and the published free
sample PDF of the Technical Interview Playbook. The images are committed (CI has no pdftoppm), so the build never needs
this script."""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
REPO = ROOT.parent
OUT = ROOT / "static" / "img" / "pv"
SIZES = (("", 480, 70), ("-l", 1100, 74))


# Paid products: the PDFs stay in the private products repository. Pass its folder: python3 site/previews.py /path/to/private/products
PAID = {"behavioral-question-bank": ("behavioral-question-bank.pdf", (1, 6, 18, 70, 125)), "resume-networking-pack": ("resume-and-networking-guide.pdf", (1, 5, 8, 14, 31)),
        "lbo-model": ("lbo-walk-through.pdf", (1, 5, 14, 17, 30)), "technical-interview-playbook": ("technical-interview-playbook.pdf", (299, 319, 321, 327))}
# The crash course: python3 site/previews.py --course /path/to/crash-course (the workbook PDF and videos/lesson-N-*.mp4)
COURSE = ("technicals-crash-course", "crash-course-workbook.pdf", (1, 5, 6, 17, 28))


def paid(folder):
    with tempfile.TemporaryDirectory() as t:  # the full Playbook's own cover, for the home page
        subprocess.run(["pdftoppm", "-r", "190", "-f", "1", "-l", "1", "-singlefile", "-png", str(Path(folder) / "technical-interview-playbook" / "technical-interview-playbook.pdf"), f"{t}/c"], check=True)
        im = Image.open(f"{t}/c.png").convert("RGB")
        im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS).save(OUT / "technical-interview-playbook-cover.webp", "WEBP", quality=70, method=6)
    with tempfile.TemporaryDirectory() as t:
        for slug, (pat, pages) in PAID.items():
            pdf = Path(folder) / slug / pat
            for n, p in enumerate(pages, 6 if slug == "technical-interview-playbook" else 1):  # the Playbook's first five come from the free sample
                subprocess.run(["pdftoppm", "-r", "190", "-f", str(p), "-l", str(p), "-singlefile", "-png", str(pdf), f"{t}/x"], check=True)
                save(f"{t}/x.png", slug, n)


def course(folder):
    from content import PRODUCTS
    slug, pdf, pages = COURSE
    videos = next(p for p in PRODUCTS if p["slug"] == slug)["videos"]
    with tempfile.TemporaryDirectory() as t:
        for n, p in enumerate(pages, 1):
            subprocess.run(["pdftoppm", "-r", "190", "-f", str(p), "-l", str(p), "-singlefile", "-png", str(Path(folder) / pdf), f"{t}/x"], check=True)
            save(f"{t}/x.png", slug, n)
        for n, (_, second) in enumerate(videos, 1):
            mp4 = next((Path(folder) / "videos").glob(f"lesson-{n}-*.mp4"))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(second), "-i", str(mp4), "-frames:v", "1", f"{t}/v.png"], check=True)
            im = Image.open(f"{t}/v.png").convert("RGB")
            for suf, w, q in (("", 640, 74), ("-l", 1280, 78)):
                im.resize((w, w * 9 // 16), Image.LANCZOS).save(OUT / f"{slug}-v{n}{suf}.webp", "WEBP", quality=q, method=6)


def save(src, slug, n):
    im = Image.open(src).convert("RGB")
    for suf, w, q in SIZES:
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(OUT / f"{slug}-{n}{suf}.webp", "WEBP", quality=q, method=6)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for slug in ("dcf", "three-statements", "why-ib"):
        for n, f in enumerate(sorted((REPO / "products" / slug).glob("preview-*.jpg")), 1):
            save(f, slug, n)
    pdf = ROOT / "static" / "downloads" / "technical-interview-playbook-free-sample.pdf"
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pdftoppm", "-r", "190", "-png", str(pdf), f"{t}/p"], check=True)
        for n, f in enumerate([f for f in sorted(Path(t).glob("p-*.png")) if int(f.stem.split("-")[1]) in (1, 3, 4, 5, 7)], 1):
            save(f, "technical-interview-playbook", n)
    for f in sorted(OUT.glob("*.webp")):
        print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    course(sys.argv[2]) if sys.argv[1:2] == ["--course"] else paid(sys.argv[1]) if len(sys.argv) > 1 else main()
