"""Studio films (slots A and B) in 3D (31 Dec 2026). The film file keeps its model, timing, words and flat text; only what used
to be a cairo drawing of objects becomes solids, filmed by studio3d. Standard: docs/production/3d-standard.md.

    from studio3d import film3d as S3
    SET = S3.Set(bg=(28, 20, 17), glow=(214, 132, 84), floor=1370)
    img = SET.shot(lambda c: solids(c, t), t)          # then the flat text goes on img, as before
    S3.render(draw, n, vid)                             # all frames, four at a time, to the silent video
"""
import json, math, os, subprocess, sys

import cv2
import numpy as np

from .stage import Ctx, Stage, finish, hexc

_STAGE = {}


def stage(w=1080, h=1920):
    k = (os.getpid(), w, h)                              # one page per process
    if k not in _STAGE:
        _STAGE[k] = Stage(w, h)
    return _STAGE[k]


class Set:
    """One film's room: background, floor, light and the slow camera arc."""
    def __init__(self, bg=(14, 34, 56), glow=(80, 130, 200), floor=1370, floor_col=None, swing=380, eye_y=430, dist=1750, period=17., mirror=.38, light=None, glow_at=(520, 980, 1000), cut=0.):
        self.bg, self.glow, self.floor, self.swing, self.eye_y, self.dist, self.period, self.mirror = bg, glow, floor, swing, eye_y, dist, period, mirror
        self.floor_col = floor_col or tuple(int(v * .8) for v in bg); self.light, self.glow_at, self.cut = light or {}, glow_at, cut

    def eye(self, t):
        """The camera swings slowly round the hero: that is what shows the depth. z = 0 stays on its pixels."""
        return 540 + self.swing * math.sin(2 * math.pi * (t - self.cut) / self.period + .9), self.eye_y + 60 * math.sin(2 * math.pi * t / 11.), self.dist

    def shot(self, solids, t, eye=None, view=None, bloom=.35, vignette=.28):
        c = Ctx(); x, y, r = self.glow_at
        c.glow(x, y, r, self.glow, .34, z=-900)
        solids(c)
        img = stage().frame(c, eye=eye or self.eye(t), view=view, light=self.light, bg=hexc(self.bg), floor=hexc(self.floor_col), floor_y=self.floor, mirror=self.mirror)
        return finish(img, bloom, vignette)


def render(draw, n, vid, fps=30, jobs=4, size=(1080, 1920)):
    """draw(t) for n frames, split over `jobs` forked workers, joined into one silent H.264 file."""
    vid = str(vid); cuts = [n * k // jobs for k in range(jobs + 1)]; kids = []
    for (a, b), k in zip(zip(cuts, cuts[1:]), range(jobs)):
        pid = os.fork()
        if pid == 0:
            code = 1
            try:
                cv2.setNumThreads(1)
                e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{size[0]}x{size[1]}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "fast",
                                      "-crf", "16", "-maxrate", "16M", "-bufsize", "28M", "-threads", "1", "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-color_primaries", "bt709",
                                      "-color_trc", "bt709", "-colorspace", "bt709", f"{vid}.{k}.mp4"], stdin=subprocess.PIPE)
                for i in range(a, b):
                    e.stdin.write(draw(i / fps).tobytes())
                    if k == 0 and (i - a) % 60 == 0: print(f"frame {i - a}/{b - a}", file=sys.stderr, flush=True)
                e.stdin.close(); code = e.wait()
            except BaseException as x:
                print("worker", k, repr(x)[:500], file=sys.stderr, flush=True)
            finally:
                for s in _STAGE.values():
                    try: s.b.close()
                    except Exception: pass
                os._exit(code)
        kids.append(pid)
    bad = [os.waitstatus_to_exitcode(os.waitpid(p, 0)[1]) for p in kids]
    if any(bad):
        raise SystemExit(f"3D render failed: {bad}")
    lst = vid + ".txt"; open(lst, "w").write("".join(f"file '{vid}.{k}.mp4'\n" for k in range(jobs)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    for k in range(jobs): os.remove(f"{vid}.{k}.mp4")
    os.remove(lst)
