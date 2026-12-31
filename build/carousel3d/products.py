"""The product slide: the last slide of every carousel. Titles and prices come from site/content.py, never typed in a deck."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "site"))
from content import PRODUCTS  # noqa: E402

PV = ROOT / "site" / "static" / "img" / "pv"
P = {p["key"]: p for p in PRODUCTS}
FRONT = {"tech-400": ["technical-interview-playbook-cover"], "behavioral": ["behavioral-question-bank-1"], "lbo": ["lbo-model-1"],
         "resume": ["resume-networking-pack-1"],
         "all-access": ["technical-interview-playbook-cover", "lbo-model-1", "behavioral-question-bank-1", "resume-networking-pack-1"]}
WHAT = {"tech-400": "The Technical Interview Playbook: 650 questions with model answers.",
        "behavioral": "The behavioral question bank: 180 fit questions, each with a sample answer.",
        "lbo": "The LBO model template: three Excel models and ten paper LBOs.",
        "resume": "The resume and networking pack: templates, 40 bullets rewritten, 20 emails.",
        "all-access": "The all-access bundle: Playbook, behavioral bank, LBO model and resume pack."}
assert set(FRONT) == set(WHAT) == set(P)


def png(name):
    from PIL import Image
    out = ROOT / "build" / "out" / "carousel3d-cache" / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        big = PV / f"{name}-l.webp"
        Image.open(big if big.exists() else PV / f"{name}.webp").convert("RGB").save(out)
    return out


def slide(key, head, accent, col="gold"):
    """head and accent carry the deck's own reason to want it; the rest is the same everywhere."""
    price, pics = P[key]["price"], FRONT[key]

    def scene(k):
        k.box(6.0, 2.7, .32, (0, .1, 0), "slate", bevel=.12)
        if len(pics) == 1:
            k.picture(png(pics[0]), 2.6, (-.75, .2, .32), rot=-16)
            k.coin((2.0, -.75, 1.27), .95, .2, rot=10, stand=True, mark=price)
        else:
            for n, (x, y, r) in reversed(list(enumerate([(-1.75, -.55, -14), (-.35, .15, -10), (1.0, .7, -6), (2.15, 1.2, -4)]))):
                k.picture(png(pics[n]), 2.1, (x, y, .32), rot=r, d=.26)
            k.coin((1.75, -1.0, 1.17), .85, .2, rot=10, stand=True, mark=price)
    return dict(cam=dict(across=8.1, drop=.115, look=(0, 0, 1.95)), head=head, accent=accent, col=col, sub=WHAT[key], scene=scene, note=f"<b>{price}</b> on our website. Link in bio.")
