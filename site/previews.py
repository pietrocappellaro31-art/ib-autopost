"""Preview page images for the library (W5, 13 Dec 2026). Run when a guide's previews or the Playbook free sample change:
python3 site/previews.py  ->  site/static/img/pv/<slug>-<n>.webp (thumb, 480 px) and <slug>-<n>-l.webp (lightbox, 1100 px).
Sources are real pages: products/<slug>/preview-*.jpg (the free guides, Product studio P1) and the published free
sample PDF of the Technical Interview Playbook. The images are committed (CI has no pdftoppm), so the build never needs
this script."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
REPO = ROOT.parent
OUT = ROOT / "static" / "img" / "pv"
SIZES = (("", 480, 70), ("-l", 1100, 74))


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
        for n, f in enumerate(sorted(Path(t).glob("p-*.png")), 1):
            save(f, "technical-interview-playbook", n)
    for f in sorted(OUT.glob("*.webp")):
        print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
