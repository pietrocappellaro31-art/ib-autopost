"""Puts together exactly what goes public, and nothing else.

  python3 site/release.py OUT        copies the site source, its words, the counter and the deploy job to OUT, ready to commit
                                     to ib-autopost, and stops if a paid file or a private note would come along
  python3 site/release.py --rehearse builds the public site in a temporary copy, as if every launch item were done, and checks it.
                                     Nothing is published, and the real launch gate is not touched

The paid products never go in: the public repository must hold only what any visitor may read."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAKE = ["site", "content", "functions", "functions-lib", "tests", "docs/growth/recruiting-calendar.json", "docs/email/issues", ".github/workflows/deploy-site.yml"]
SKIP = shutil.ignore_patterns("dist", "__pycache__", "*.pyc", "PLAN.md", "LOCK")
PAID = ("technical-interview-playbook.pdf", "technical-interview-playbook-phone.pdf", "behavioral-question-bank", "lbo-model", "lbo-case", "lbo-walk", "resume-template",
        "resume-example", "networking-emails", "networking-tracker", "cover-letter", "cv-template", "cv-example", "resume-and-networking", "crash-course", "flashcards", "lesson-")
OPEN_TYPES = {".webp", ".png", ".jpg", ".svg", ".py", ".md", ".html", ".css", ".js", ".mjs", ".json", ".txt", ".woff2", ".ttf", ".otf", ".yml"}


def collect(out):
    out = Path(out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} is not empty")
    for t in TAKE:
        a, b = ROOT / t, out / t
        b.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(a, b, ignore=SKIP) if a.is_dir() else shutil.copy(a, b)
    bad = []
    for f in out.rglob("*"):
        if f.is_file():
            if f.suffix in {".pdf", ".xlsx", ".docx", ".mp4", ".csv", ".zip", ".srt", ".vtt"} and "free-sample" not in f.name and f.parent.name != "guides":
                bad.append(str(f))
            elif f.suffix not in OPEN_TYPES | {".pdf"}:
                bad.append(f"unknown type {f}")
            elif f.suffix not in {".webp", ".png", ".jpg", ".py", ".html", ".md"} and any(f.name.startswith(p) for p in PAID):
                bad.append(str(f))
    if bad:
        sys.exit("STOPPED, not for the public:\n- " + "\n- ".join(bad))
    return out


def rehearse():
    with tempfile.TemporaryDirectory() as t:
        out = collect(Path(t) / "repo")
        p = out / "site" / "launch.py"
        p.write_text(p.read_text().replace("def items(today=None):", "def items(today=None):\n    return []\n\n\ndef real_items(today=None):"))
        r = subprocess.run([sys.executable, "site/gen.py", "--launch"], cwd=out, capture_output=True, text=True)
        if r.returncode:
            sys.exit("the public build failed:\n" + r.stdout[-1500:] + r.stderr[-3000:])
        d, bad = out / "site" / "dist", []
        pages = sorted(d.rglob("*.html"))
        hidden = []
        for f in pages:
            h, rel = f.read_text(), "/" + str(f.relative_to(d)).replace("index.html", "")
            if "Private preview" in h or "Not live." in h:
                bad.append(f"{rel}: still says preview")
            if re.search(r'name="robots" content="[^"]*noindex', h):
                hidden.append(rel)
            if re.search(r"at launch|Ready for launch|TEST-|Coming soon", h) and rel not in ("/system/",):
                bad.append(f"{rel}: launch wording left")
            if 'name="ib-count"' not in h:
                bad.append(f"{rel}: not counted")
        site_map = (d / "sitemap.xml").read_text()
        bad += [f"{h}: in the sitemap but hidden from search" for h in hidden if f"dev{h}</loc>" in site_map]
        if "Disallow: /\n" in (d / "robots.txt").read_text():
            bad.append("robots.txt blocks search engines")
        big = [f.name for f in d.rglob("*") if f.is_file() and f.stat().st_size > 25 * 1024 * 1024]
        bad += [f"{b}: over Cloudflare's 25 MB a file" for b in big]
        n = sum(1 for f in d.rglob("*") if f.is_file())
        print(f"public build: {len(pages)} pages, {n} files, {sum(f.stat().st_size for f in d.rglob('*') if f.is_file()) / 1e6:.0f} MB; hidden from search on purpose: {', '.join(hidden)}")
        if bad:
            sys.exit("PROBLEMS:\n- " + "\n- ".join(bad))
        print("rehearsal passed; nothing was published")


if __name__ == "__main__":
    if sys.argv[1:] == ["--rehearse"]:
        rehearse()
    elif len(sys.argv) == 2:
        print("ready in", collect(sys.argv[1]))
    else:
        sys.exit(__doc__)
