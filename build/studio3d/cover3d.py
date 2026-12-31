"""Grid cover in 3D for a studio Reel (31 Dec 2026): a solid scene, then the flat kicker and two headline lines as before.
Essentials stay inside y 420 to 1500. Examples: build/covers/unlever_beta_cover.py, build/covers/rate_match_cover.py."""
import pathlib, sys

import cv2

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent.parent / "studio"), str(pathlib.Path(__file__).resolve().parent.parent)]
from cut import text
from studio3d import film3d as S3

IVORY = (246, 240, 232)


def make(out, solids, kicker, line1, line2, bg, glow, floor, floor_col, col, kicker_col, eye=(860, 560, 2100), labels=None, sizes=(124, 140)):
    img = S3.Set(bg=bg, glow=glow, floor=floor, floor_col=floor_col, glow_at=(540, 1080, 1000)).shot(solids, 0, eye=eye)
    text(img, kicker, "headline", 56, kicker_col, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, line1, "display", sizes[0], IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, line2, "display", sizes[1], col, 540, 646, anchor="c", shadow="dark")
    if labels: labels(img, text)
    cv2.imwrite(str(out), img, [cv2.IMWRITE_JPEG_QUALITY, 94])
