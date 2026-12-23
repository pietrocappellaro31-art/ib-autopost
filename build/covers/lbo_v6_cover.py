"""Cover for LBO V6 (Interview Gazette cover system, 23 Dec 2026): 1080 x 1920 master, everything essential inside
the centred 1080 x 1080 square (y 420 to 1500), so the 3:4 grid tile and the square preview both keep it.
One subject (the ENTRY and EXIT rings, cut from the film's own rendered close), one question headline.

    python3 build/covers/lbo_v6_cover.py <film.mp4> <out.jpg>
"""
import subprocess, sys, pathlib
import cv2
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
import cut as C
from cut import text, W, H
import lbo6
import fig100

GOLD_T, IVORY_T, GREY_T = (232, 192, 110), (246, 238, 220), (214, 214, 226)


def main(film, out):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "13.8", "-i", film, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    img = fig100.engraved_ground()                                # plain ground (no floor or border)
    rings = fr[560:1160].copy()                                   # ENTRY and EXIT rings with their labels
    sc = .8                                                       # 23 Dec (Pietro): zoomed out a little
    rings = cv2.resize(rings, (int(1080 * sc), int(600 * sc)), interpolation=cv2.INTER_AREA)
    h, w = rings.shape[:2]
    a = np.ones((h, w, 1), np.float32)
    ry = np.linspace(0, 1, 90, dtype=np.float32)[:, None, None]; rx = np.linspace(0, 1, 90, dtype=np.float32)[None, :, None]
    a[:90] *= ry; a[-90:] *= ry[::-1]; a[:, :90] *= rx; a[:, -90:] *= rx[:, ::-1]
    y0, x0 = 860, (1080 - w) // 2
    img[y0:y0 + h, x0:x0 + w] = (img[y0:y0 + h, x0:x0 + w] * (1 - a) + rings * a).astype(np.uint8)
    text(img, "PRIVATE EQUITY", "headline", 36, GOLD_T, 540, 500, anchor="c", tracking=10, shadow="dark")
    text(img, "HOW PE", "display", 118, IVORY_T, 540, 550, anchor="c", shadow="dark")
    text(img, "DOUBLES MONEY", "display", 88, GOLD_T, 540, 680, anchor="c", shadow="dark")
    text(img, "without growing the business", "headline", 40, GREY_T, 540, 790, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
