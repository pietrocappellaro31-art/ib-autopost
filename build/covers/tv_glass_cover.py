"""Cover for the terminal value glass (24 Dec 2026, slot A): 1080 x 1920, essentials inside y 420 to 1500.
One subject (the glass with its committed 62% / 38% split, cut from the film's own rendered close,
scaled and feathered on a fresh ground), one question headline. Aubergine and amber: distinct from the navy LBO cover.

    python3 build/covers/tv_glass_cover.py <film.mp4> <out.jpg>
"""
import subprocess, sys, pathlib
import cv2
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
import tvglass

AMBER_T, IVORY_T, GREY_T, MINT_T = (250, 166, 80), (244, 240, 232), (200, 192, 214), (104, 222, 196)


def main(film, out):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "27.0", "-i", film, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    img = tvglass.background()
    hero = fr[530:1470, 90:910].copy()                           # the glass and its growth-case labels
    sc = .64
    hero = cv2.resize(hero, (int(820 * sc), int(940 * sc)), interpolation=cv2.INTER_AREA)
    h, w = hero.shape[:2]
    a = np.ones((h, w, 1), np.float32)
    f = 60
    ry = np.linspace(0, 1, f, dtype=np.float32)[:, None, None]; rx = np.linspace(0, 1, f, dtype=np.float32)[None, :, None]
    a[:f] *= ry; a[-f:] *= ry[::-1]; a[:, :f] *= rx; a[:, -f:] *= rx[:, ::-1]
    y0, x0 = 900, (1080 - w) // 2
    img[y0:y0 + h, x0:x0 + w] = (img[y0:y0 + h, x0:x0 + w] * (1 - a) + hero * a).astype(np.uint8)
    text(img, "DCF INTERVIEW", "headline", 36, MINT_T, 540, 470, anchor="c", tracking=10, shadow="dark")
    text(img, "WHERE DCF", "display", 116, IVORY_T, 540, 520, anchor="c", shadow="dark")
    text(img, "VALUE HIDES", "display", 116, AMBER_T, 540, 650, anchor="c", shadow="dark")
    text(img, "most of it comes after year 5", "headline", 42, GREY_T, 540, 800, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
