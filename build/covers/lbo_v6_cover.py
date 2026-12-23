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

GOLD_T, IVORY_T, GREY_T = (232, 192, 110), (246, 238, 220), (214, 214, 226)


def main(film, out):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "13.8", "-i", film, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    img = lbo6.environment()
    rings = fr[560:1160].copy()                                   # ENTRY and EXIT rings with their labels
    a = np.ones((600, 1, 1), np.float32)                          # feather the cut into the engraved ground
    ramp = np.linspace(0, 1, 110, dtype=np.float32)[:, None, None]
    a[:110] = ramp; a[-110:] = ramp[::-1]
    lum = rings.astype(np.float32).mean(axis=2, keepdims=True)
    a = a * np.clip((lum - 20) / 30, 0, 1) if False else a
    img[880:1480] = (img[880:1480] * (1 - a) + rings * a).astype(np.uint8)
    text(img, "PRIVATE EQUITY", "headline", 40, GOLD_T, 540, 448, anchor="c", tracking=10, shadow="dark")
    text(img, "HOW PE", "display", 150, IVORY_T, 540, 500, anchor="c", shadow="dark")
    text(img, "DOUBLES MONEY", "display", 112, GOLD_T, 540, 662, anchor="c", shadow="dark")
    text(img, "without growing the business", "headline", 46, GREY_T, 540, 800, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
