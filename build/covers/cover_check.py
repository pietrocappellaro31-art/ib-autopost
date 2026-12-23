"""Cover preview sheet (Gazette constitution v1.0, 23 Dec 2026, §30 to §32).

Every Reel cover is a 1080 x 1920 master whose headline and hero art sit inside the centred 1080 x 1080 square
(y 420 to 1500), so the 3:4 profile-grid tile (y 240 to 1680) and any square preview keep them. This makes one sheet
to LOOK at before queueing: the full cover, the 3:4 grid tile, the 1:1 square, a phone-size thumbnail (120 px wide),
and the cover placed in a 3 x 3 grid beside up to eight earlier covers (local files you pass).

    python3 build/covers/cover_check.py <cover.jpg> [--neighbours a.jpg b.jpg ...] [--out sheet.jpg]

It also fails (exit 1) on the mechanical gates: wrong size, or a cover that is a plain frame grab (it compares the
cover with the Reel's frames when --video is given and refuses a near-identical match).
"""
import argparse
import subprocess
import sys

import cv2
import numpy as np


def tile(img, w):
    h = int(img.shape[0] * w / img.shape[1])
    return cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cover")
    ap.add_argument("--neighbours", nargs="*", default=[])
    ap.add_argument("--video")
    ap.add_argument("--out")
    a = ap.parse_args()
    c = cv2.imread(a.cover)
    problems = []
    if c is None or c.shape[:2] != (1920, 1080):
        problems.append(f"size {None if c is None else c.shape[1::-1]} (need 1080 x 1920)")
        print("COVER FAIL: " + "; ".join(problems)); sys.exit(1)
    if a.video:
        for t in (0.5, 2, 5, 8, 12):
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", a.video, "-frames:v", "1", "-f", "rawvideo",
                                  "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
            if len(raw) == 1080 * 1920 * 3:
                fr = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
                if float(np.mean(cv2.absdiff(fr, c))) < 4:
                    problems.append(f"the cover is a frame of the video (t={t}s): design one")
    full = tile(c, 270)
    grid = tile(c[240:1680], 270)
    sq = tile(c[420:1500], 270)
    thumb = tile(c[240:1680], 120)
    col = lambda im: cv2.copyMakeBorder(im, 0, 480 - im.shape[0], 0, 12, cv2.BORDER_CONSTANT, value=(30, 30, 30))
    sheet = np.hstack([col(full), col(grid), col(sq), col(thumb)])
    neigh = [cv2.imread(p) for p in a.neighbours[:8]]
    neigh = [n for n in neigh if n is not None and n.shape[:2] == (1920, 1080)]
    if neigh:
        cells = [tile(x[240:1680], 160) for x in ([c] + neigh)]
        while len(cells) < 9:
            cells.append(np.full_like(cells[0], 30))
        rows = [np.hstack([cv2.copyMakeBorder(x, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for x in cells[r * 3:r * 3 + 3]])
                for r in range(3)]
        g = np.vstack(rows)
        g = cv2.copyMakeBorder(g, 0, max(0, sheet.shape[0] - g.shape[0]), 12, 0, cv2.BORDER_CONSTANT, value=(30, 30, 30))
        sheet = np.hstack([sheet, g[:sheet.shape[0]] if g.shape[0] >= sheet.shape[0] else
                           cv2.copyMakeBorder(g, 0, sheet.shape[0] - g.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(30, 30, 30))])
    out = a.out or a.cover.rsplit(".", 1)[0] + "_check.jpg"
    cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(f"sheet: {out}  (look at it: headline readable in the 120 px thumbnail, nothing essential outside the square)")
    if problems:
        print("COVER FAIL: " + "; ".join(problems)); sys.exit(1)
    print("COVER OK (mechanical gates); the rubric score is yours to give from the sheet")


if __name__ == "__main__":
    main()
