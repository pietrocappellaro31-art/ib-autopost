"""The people hooks: the first 2 to 5 seconds of every main Reel (30 Dec 2026).

Pietro, 30 Dec: "our reels do not have hooks - we need to build and add some"; "It needs to be hooks for the people".
He approved six. Each speaks to the VIEWER about their own career, then hands over to the finance question.
Rules, wording and rotation: docs/production/reel-hooks.md.

In a studio episode (build/studio/<name>.py) and its film entry (build/studio/film.py):

    import hooks
    HOOK = hooks.Hook("night")                                # or goldman, clock, rejection, nontarget, salary
    lines=[hooks.line("night"), dict(key="L1", say=...), ...] # film.py: the hook is the first line, key "HK"
    HK = HOOK.start(tl)                                       # after F.timeline(): returns when the hook hands over
    if t < HK: return HOOK.frame(t)                           # first thing in draw(t)
    events += HOOK.events()                                   # its sounds

Everything that ran "from frame 0" in the film must start from HK instead. The clock hook REPLACES the question line: pass
Hook("clock", ask="the goodwill", facts=[("Price paid", "$500M"), ...], trap="$100M") and hooks.line("clock", "the goodwill"),
and give the line after it pause=hooks.CLOCK_PAUSE, so the five seconds run before the voice comes back.

    python3 build/studio/hooks.py --stills            a frame of each, to build/out/hooks/
    python3 build/studio/hooks.py --clip night        one hook with voice and sound
"""
import argparse, math, os, random, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
import hooks3d
from cut import ease_out, fit, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F
IVORY, GREY, INK = (244, 244, 240), (150, 162, 180), (8, 12, 20)
GOLD, CORAL, MINT, SKY = (255, 198, 72), (255, 96, 84), (112, 224, 176), (120, 186, 255)
X, TW = 124, 736                                             # essential text inside x 120 to 860, y 240 to 1450
TAU = 2 * math.pi

SAY = {
    "goldman": "Wanna get into Goldman Sachs? Try this one.",
    "clock": "You have five seconds. What's {ask}?",
    "night": "Your interview is tomorrow. Can you answer this?",
    "rejection": "Got rejected after the interview? It might be this question.",
    "nontarget": "Not at a target school? Then you can't miss this one.",
    "salary": "You want the banker salary? Prove it.",
}
KINDS = list(SAY)
CLOCK_PAUSE = 3.9


def line(kind, ask=None):
    """The film.py line for this hook."""
    return dict(key="HK", say=SAY[kind].format(ask=ask) if kind == "clock" else SAY[kind], pause=.05)


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def back(x, s=1.9):
    x = min(1, max(0, x)) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def mixc(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def rr(c, x, y, w, h, r):
    r = max(0, min(r, w / 2, h / 2))
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def fill(c, col, a=1.0, keep=False):
    c.set_source_rgba(*rgba(col, a)); (c.fill_preserve if keep else c.fill)()


def stroke(c, col, w, a=1.0):
    c.set_source_rgba(*rgba(col, a)); c.set_line_width(w); c.stroke()


class Hook:
    def __init__(self, kind, ask=None, facts=(), trap=None):
        assert kind in SAY, kind
        self.kind, self.ask, self.facts, self.trap = kind, ask, list(facts), trap
        if kind == "clock":
            assert ask and trap and 1 <= len(self.facts) <= 4, "clock needs ask, facts (1 to 4) and trap"
        r = random.Random(11)
        self.win = [[r.random() for _ in range(9)] for _ in range(40)]

    # ---- time
    def start(self, tl):
        self.w = {}
        for x in tl["words"]["HK"]:
            self.w.setdefault(x["n"], x["a"])
        self.end = tl["lines"]["HK"]["b"]
        nxt = [v["a"] for k, v in tl["lines"].items() if k != "HK" and v["a"] >= self.end - .05]
        if self.kind == "clock":                             # five real seconds, counted from "five"
            self.t5 = self.w["five"]
            self.hk = self.t5 + 5.75                         # 0.75 s for the red cross
            assert not nxt or min(nxt) >= self.hk - .05, "the line after the clock needs pause=hooks.CLOCK_PAUSE or more"
        else:
            self.hk = min(nxt) - .1 if nxt else self.end + .3
        return self.hk

    def at(self, word):
        return self.w[word]

    def events(self):
        k = self.kind
        if k == "clock":
            return [(self.t5 + i, "type", .75) for i in range(5)] + [(self.t5 + 5, "stamp", .6)]
        return dict(goldman=lambda: [(0, "glow", .5), (self.at("goldman"), "settle", .5), (self.at("try"), "light", .35)],
                    night=lambda: [(0, "type", .4), (self.at("tomorrow"), "stamp", .5), (self.at("can"), "paper", .4)],
                    rejection=lambda: [(.05, "clink", .3), (self.at("rejected"), "stamp", .55), (self.at("might"), "paper", .4)],
                    nontarget=lambda: [(0, "settle", .4), (self.at("target"), "creak", .5), (self.at("then"), "light", .45)],
                    salary=lambda: [(0, "paper", .4), (self.at("salary"), "clink", .35), (self.at("prove"), "lock", .7)])[k]()

    # ---- type: big lines, each popping in as it is said; the first is on screen at frame 0
    def words(self, img, rows, t, y=250, size=118):
        """rows: (text, colour, time it appears[, size])."""
        for s, col, a, *z_ in rows:
            k = 1.0 if a <= 0 else prog(t, a - .08, .16)
            if k > 0:
                z = fit(s, "display", z_[0] if z_ else size, TW)
                C.text(img, s, "display", z, col, X, y + 26 * (1 - ease_out(k)), min(1, k * 1.6), shadow="dark")
            y += int((z_[0] if z_ else min(size, fit(s, "display", size, TW) * 1.12)) * 1.08)

    def frame(self, t):
        """The scene in 3D (hooks3d.py, 31 Dec), the words flat on top."""
        img = hooks3d.shot(self.kind, t, self)
        getattr(self, "_" + self.kind)(img, t)
        if t > self.hk - .12 and self.kind != "clock":        # a short push into the question
            img = self._push(img, prog(t, self.hk - .12, .12))
        return img

    def _push(self, img, k):
        z = 1 + .22 * k * k
        m = cv2.getRotationMatrix2D((W / 2, 1000), 0, z)
        return (cv2.warpAffine(img, m, (W, H), borderMode=cv2.BORDER_REPLICATE) * (1 - .55 * k)).astype(np.uint8)

    def _goldman(self, img, t):
        self.words(img, [("Wanna get into", IVORY, 0), ("Goldman Sachs?", GOLD, 0), ("Try this one.", IVORY, self.at("try") - .1, 72)], t)
        C.text(img, "Not affiliated with Goldman Sachs", "display", 42, IVORY, X, 600, .85, shadow="dark")   # 30 Dec: 36 px read as small

    def _clock(self, img, t):
        self.words(img, [("You have 5 seconds.", IVORY, 0), (f"What's {self.ask}?", GOLD, 0)], t, size=104)
        for i, (a, b) in enumerate(self.facts):              # the givens, two by two, all on screen while the clock runs
            k = prog(t, .25 + .12 * i, .25)
            x, y = X + (i % 2) * 380, 510 + (i // 2) * 144
            s2, c2 = surface()
            rr(c2, x, y, 356, 126, 18); fill(c2, (58, 24, 30), .95 * k, True); stroke(c2, CORAL, 3, .5 * k)
            img[:] = over(img, s2)
            C.text(img, a, "display", fit(a, "display", 46, 316), GREY, x + 20, y + 4, k)
            C.text(img, b, "display", fit(b, "display", 66, 316), IVORY, x + 20, y + 42, k)

    def _night(self, img, t):
        self.words(img, [("Your interview", IVORY, 0), ("is tomorrow.", GOLD, 0), ("Can you answer this?", IVORY, self.at("can") - .1, 64)], t)

    def _rejection(self, img, t):
        self.words(img, [("Got rejected", IVORY, 0), ("after the interview?", GOLD, 0), ("It might be this question.", IVORY, self.at("might") - .15, 60)], t)

    def _nontarget(self, img, t):
        self.words(img, [("Not at a", IVORY, 0), ("target school?", GOLD, 0), ("Then you can't miss this one.", IVORY, self.at("then"), 60)], t)

    def _salary(self, img, t):
        k = self.at("prove") - .1
        if t < k:
            self.words(img, [("You want the", IVORY, 0), ("banker salary?", GOLD, 0)], t)
        else:
            self.words(img, [("Prove it.", CORAL, k)], t, size=190)


DEMO = dict(ask="the goodwill", facts=[("Price paid", "$500M"), ("Book equity", "$300M"), ("Asset write-up", "$100M"), ("Tax rate", "25%")], trap="$100M")


def demo(kind):
    return Hook(kind, **DEMO) if kind == "clock" else Hook(kind)


def _timeline(kind):
    os.environ["REEL_NO_ASK"] = "1"
    film = dict(lines=[line(kind, DEMO["ask"])], display=[], tail=.4)
    work = C.BUILD / "out" / "hooks" / kind
    work.mkdir(parents=True, exist_ok=True)
    return film, work, F.timeline(film, work)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true"); ap.add_argument("--clip"); ap.add_argument("--only")
    a = ap.parse_args()
    for kind in ([a.clip] if a.clip else [a.only] if a.only else KINDS):
        film, work, (voice, starts, tl) = _timeline(kind)
        h = demo(kind); hk = h.start(tl)
        print(kind, round(hk, 2), {k: round(v, 2) for k, v in h.w.items()})
        if not a.clip:
            fr = [cv2.resize(h.frame(hk * q), (360, 640), interpolation=cv2.INTER_AREA) for q in (0, .2, .4, .6, .8, .985)]
            cv2.imwrite(str(work.parent / f"{kind}.jpg"), np.hstack(fr), [cv2.IMWRITE_JPEG_QUALITY, 88])
            continue
        vid = work / "v.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", str(vid)], stdin=subprocess.PIPE)
        for i in range(int(round(hk * FPS))):
            enc.stdin.write(h.frame(i / FPS).tobytes())
        enc.stdin.close(); enc.wait()
        n = int(hk * F.SR); v = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
        for m, s0 in zip(voice, starts):
            x = C.E.read_wav_mono(m["wav"]); i = int(s0 * F.SR); x = x[:n - i]; v[i:i + len(x)] += x
        for t0, name, g in h.events():
            x = F.snd(name, g); i = int(max(0, t0) * F.SR); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
        C.E.write_wav(work / "a.wav", np.clip(v + .35 * fx, -1, 1))
        out = work / f"hook-{kind}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(work / "a.wav"), "-c:v", "copy", "-af",
                        "loudnorm=I=-14.4:TP=-2", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
        print(out)


if __name__ == "__main__":
    main()
