"""
Cinematic transitions and their sounds for launch-film Reels (2 Dec 2026, Pietro on the first cut: "Make it much more
cinematic and much better transitions ... the transitions must align with the sounds effect").

Picture: one continuous timeline in screen space (no hard cuts between separate shots), so outgoing and incoming
pictures overlap and every transition is choreographed:
  zoom   the camera flies into the outgoing picture (scale up, fade) while the next one settles from a push
  whipL / whipR  a fast horizontal whip with motion streaks
  flash  a warm light flash at the cut
  sweep  a diagonal bar of light crosses the frame
  black  a dip through black (for the turn)
Every transition has a cut time c; its sound is placed so its peak lands on c (whoosh), the big word that follows
slams with an impact, a riser leads into the turn and a shimmer opens the reveal. All sounds are synthesised here
(numpy), no samples.
"""

import json
import math

import numpy as np

SR = 48000
W, H = 1080, 1920


# ----------------------------------------------------------------------------------------------- picture

def kf_attr(keys):
    return json.dumps([[round(k[0], 3)] + [round(v, 4) if isinstance(v, float) else v for v in k[1:]] for k in keys])


def clip(inner, t0, t1, tin=None, tout=None, push=(1.16, 1.06, 1.0), drift=(0, -26), T=.32):
    """A full-frame element visible from t0 to t1 (film seconds), with an in and an out transition.
    push = (scale at start, scale after the speed ramp, scale at the end): a fast settle then a slow push."""
    from motion import A
    d = t1 - t0
    ramp = min(.55, d * .35)
    s0, s1, s2 = push
    keys = [[t0, 0, 0, s0, 1], [t0 + ramp, drift[0] * .3, drift[1] * .3, s1, 1], [t1, drift[0], drift[1], s1 * 1.06, 1]]
    if tin == "zoom":
        keys[0] = [t0, 0, 0, s0 * 1.18, 0]
        keys.insert(1, [t0 + T * .5, 0, 0, s0 * 1.05, 1])
    elif tin in ("whipL", "whipR"):
        sgn = 1 if tin == "whipL" else -1
        keys[0] = [t0, sgn * 1080, 0, s0, 1]
        keys.insert(1, [t0 + T * .5, 0, 0, s0, 1])
    elif tin in ("flash", "sweep", None):
        pass
    elif tin == "black":
        keys[0] = [t0, 0, 0, s0, 0]
        keys.insert(1, [t0 + .35, 0, 0, s0 * .99, 1])
    if tout == "zoom":
        keys.append([t1 + T * .5, 0, 0, s1 * 1.9, 0])
    elif tout in ("whipL", "whipR"):
        sgn = -1 if tout == "whipL" else 1
        keys.append([t1 + T * .5, sgn * 1080, 0, s1 * 1.06, 1])
    elif tout == "black":
        keys.append([t1 + .3, 0, 0, s1 * 1.07, 0])
    else:
        keys.append([t1 + .04, 0, 0, s1 * 1.06, 1])
    keys = sorted(keys, key=lambda k: k[0])
    end = keys[-1][0]
    # kf keys are in scene seconds; the whole Reel is one scene, so these are film seconds
    life_end = end - t0
    return A(A(inner, "kf", t0, life_end, kf=kf_attr(keys), style="position:absolute;left:0;top:0;width:1080px;height:1920px"),
             "life", round(t0, 3), round(life_end, 3), fi=.001, fo=.001,
             style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden")


def photo_html(src, dim=0.0, grade=True):
    shade = f'<div style="position:absolute;inset:0;background:#000;opacity:{dim}"></div>' if dim else ""
    look = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,20,40,.35),rgba(0,0,0,0) 30%,'
            'rgba(0,0,0,0) 65%,rgba(10,8,0,.45));mix-blend-mode:multiply"></div>') if grade else ""
    return (f'<img src="{src}" style="position:absolute;left:-81px;top:-144px;width:1242px;height:2208px;'
            f'filter:contrast(1.08) saturate(1.06)"/>{look}{shade}')


def streaks(t, sgn=1, d=.26):
    """Motion streaks over a whip: thin translucent horizontal bars racing across, centred on t."""
    from motion import A
    import random
    rng = random.Random(int(t * 1000))
    bars = "".join(f'<div style="position:absolute;left:0;top:{rng.randint(0, 1900)}px;width:1080px;height:{rng.randint(2, 9)}px;'
                   f'background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,{rng.uniform(.25, .6):.2f}),rgba(255,255,255,0))"></div>'
                   for _ in range(26))
    a = t - d / 2
    kf = kf_attr([[a, -sgn * 700, 0, 1, 0], [a + d * .5, 0, 0, 1, 1], [a + d, sgn * 700, 0, 1, 0]])
    return A(A(bars, "kf", a, d, kf=kf, style="position:absolute;inset:0"), "life", round(t - d / 2, 3), d, fi=.001, fo=.001,
             style="position:absolute;inset:0;z-index:6;mix-blend-mode:screen")


def flash(t, color="255,236,200", peak=.85, d=.36):
    from motion import A
    a = t - d * .35
    kf = kf_attr([[a, 0, 0, 1, 0], [a + d * .35, 0, 0, 1, peak], [a + d, 0, 0, 1, 0]])
    return A(A(f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba({color},1),rgba({color},.6) 45%,rgba({color},0) 85%)"></div>',
               "kf", a, d, kf=kf, style="position:absolute;inset:0"), "life", round(a, 3), d, fi=.001, fo=.001,
             style="position:absolute;inset:0;z-index:7;mix-blend-mode:screen")


def sweep(t, d=.5):
    """A diagonal bar of warm light across the frame, its middle at t."""
    from motion import A
    bar = ('<div style="position:absolute;left:-600px;top:-400px;width:500px;height:2800px;transform:rotate(18deg);'
           'background:linear-gradient(90deg,rgba(255,240,210,0),rgba(255,240,210,.75),rgba(255,240,210,0))"></div>')
    a = t - d / 2
    kf = kf_attr([[a, -300, 0, 1, 1], [a + d, 1900, 0, 1, 1]])
    return A(A(bar, "kf", a, d, kf=kf, style="position:absolute;inset:0"), "life", round(a, 3), d, fi=.001, fo=.001,
             style="position:absolute;inset:0;z-index:7;mix-blend-mode:screen;overflow:hidden")


def slam(html, t, t_end, top, size, color="#fff", weight=800, spacing="-.03em", from_scale=1.6, z=8, extra=""):
    """A word that slams in (scale from large, fast settle, a small overshoot), timed so it lands on t."""
    from motion import A
    kf = kf_attr([[t - .12, 0, 0, from_scale, 0], [t, 0, 0, .96, 1], [t + .1, 0, 0, 1.0, 1], [t_end, 0, 0, 1.03, 1]])
    st = (f"position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:'Sans',sans-serif;font-weight:{weight};"
          f"font-size:{size}px;color:{color};letter-spacing:{spacing};line-height:1.0;text-shadow:0 6px 40px rgba(0,0,0,.6),0 0 3px rgba(0,0,0,.5);"
          f"z-index:{z};{extra}")
    return A(A(html, "kf", t - .12, t_end - t + .12, kf=kf, style="display:block"), "life", round(t - .12, 3), round(t_end - t + .12, 3),
             fi=.001, fo=.15, style=st)


def shake(t, amp=14, d=.3):
    """Keys for a short camera shake on an impact (applied to a wrapper)."""
    return [[t, 0, 0, 1, 1], [t + d * .2, amp, -amp * .6, 1.01, 1], [t + d * .45, -amp * .6, amp * .4, 1.005, 1],
            [t + d * .7, amp * .3, -amp * .2, 1, 1], [t + d, 0, 0, 1, 1]]


def grain_and_vignette():
    noise = ("data:image/svg+xml;utf8," + "<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'>"
             "<feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter>"
             "<rect width='100%' height='100%' filter='url(%23n)' opacity='.55'/></svg>")
    return ('<div class="a" data-fx="grain" data-at="0" data-d="999" data-fps="24" data-op=".06" '
            f'style="position:absolute;left:-200px;top:-200px;width:1480px;height:2320px;background:url(&quot;{noise}&quot;);z-index:9;pointer-events:none"></div>'
            '<div style="position:absolute;inset:0;z-index:9;pointer-events:none;'
            'background:radial-gradient(ellipse at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)"></div>')


# ----------------------------------------------------------------------------------------------- sound

def _env(n, a, r):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4))
    return e


def _noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def _bandsweep(x, f0, f1):
    """A crude moving band-pass: a resonant two-pole filter whose centre glides from f0 to f1."""
    n = len(x)
    out = np.zeros(n)
    y1 = y2 = 0.0
    r = .985
    for i in range(n):
        f = f0 * (f1 / f0) ** (i / n)
        w = 2 * math.pi * f / SR
        a1, a2 = -2 * r * math.cos(w), r * r
        y = x[i] - a1 * y1 - a2 * y2
        out[i] = y
        y2, y1 = y1, y
    return out / (np.max(np.abs(out)) + 1e-9)


def whoosh(d=.42, up=True, seed=1):
    """Air past the lens: a filtered noise sweep that peaks at 60% of its length (place it so the peak is on the cut)."""
    n = int(d * SR)
    x = _bandsweep(_noise(n, seed), 300 if up else 2400, 2600 if up else 350)
    t = np.arange(n) / n
    env = np.where(t < .6, (t / .6) ** 2.2, np.exp(-(t - .6) * 9))
    return (x * env * .55).astype(np.float32), .6 * d


def impact(seed=2, weight=1.0):
    """A cinematic hit: a sub drop (70 to 38 Hz), a body thump and a short bright click. Peak at its start."""
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = 38 + 32 * np.exp(-t * 9)
    sub = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    body = _noise(n, seed) * np.exp(-t * 28) * .35
    click = _noise(n, seed + 7) * np.exp(-t * 160) * .4
    return ((sub * .9 + body + click) * weight * .6).astype(np.float32), 0.0


def riser(d=1.6, seed=3):
    """Tension into a moment: noise and a rising tone, ending (its peak) at its last sample."""
    n = int(d * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * math.pi * np.cumsum(180 + 520 * (t / d) ** 2) / SR) * .25
    air = _bandsweep(_noise(n, seed), 400, 5000) * .5
    env = (t / d) ** 2.5
    return ((tone + air) * env * .5).astype(np.float32), d


def shimmer(d=2.2, seed=4):
    """A bright opening for the reveal: stacked sine partials with a slow swell and a long tail. Peak near .15 s."""
    n = int(d * SR)
    t = np.arange(n) / SR
    parts = sum(np.sin(2 * math.pi * f * t + p) * a for f, a, p in ((880, .4, 0), (1318.5, .3, 1), (1760, .2, 2), (2637, .1, 3)))
    env = np.minimum(1, t / .15) * np.exp(-np.maximum(0, t - .15) * 1.6)
    return (parts * env * .22).astype(np.float32), .15


def tick(seed=5):
    n = int(.08 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * math.pi * 2200 * t) * np.exp(-t * 90) * .35).astype(np.float32), 0.0


def fx_track(events, total):
    """events: (kind, time the sound's peak must land on, gain). Returns a stereo float32 track at SR."""
    out = np.zeros(int((total + 2) * SR), np.float32)
    makers = dict(whoosh=whoosh, whoosh_down=lambda **k: whoosh(up=False, **k), impact=impact, riser=riser, shimmer=shimmer, tick=tick)
    for i, (kind, t, g) in enumerate(events):
        snd, peak = makers[kind](seed=i + 11)
        s = int((t - peak) * SR)
        a, b = max(0, s), min(len(out), s + len(snd))
        if b > a:
            out[a:b] += snd[a - s:b - s] * g
    return np.stack([out, out], axis=1)


# ----------------------------------------------------------------------------------------------- filmed footage
# 1 Dec (Pietro sent Pexels clips): real footage inside the same one-timeline film. Each clip is cut, retimed
# (slow motion or time-lapse) and cropped to 9:16 by FFmpeg into a JPEG sequence beside the page; the page swaps the
# frame on every seek and waits for it to decode, so every rendered frame is exact.

SEQ_FPS = 30


def prep_clip(src, out_dir, start, dur, speed=1.0, xfrac=.5, yfrac=.5):
    """Write out_dir/0001.jpg... : `dur` film seconds of `src` from `start`, played at `speed` (0.7 = slow motion,
    4 = time-lapse), cropped to 1242x2208 (the photo canvas) around (xfrac, yfrac). Returns the frame count."""
    import subprocess, pathlib
    out = pathlib.Path(out_dir)
    n = int(np.ceil(dur * SEQ_FPS)) + 2
    if out.exists() and len(list(out.glob("*.jpg"))) >= n:
        return n
    out.mkdir(parents=True, exist_ok=True)
    vf = (f"setpts=PTS/{speed},fps={SEQ_FPS},scale=1242:2208:force_original_aspect_ratio=increase:flags=lanczos,"
          f"crop=1242:2208:(iw-1242)*{xfrac}:(ih-2208)*{yfrac}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start}", "-i", str(src), "-t", f"{(dur + .2) * speed}",
                    "-vf", vf, "-frames:v", str(n), "-q:v", "3", str(out / "%04d.jpg")], check=True)
    got = len(list(out.glob("*.jpg")))
    if got < n:   # the source ran out: hold the last frame
        import shutil
        for i in range(got + 1, n + 1):
            shutil.copy(out / f"{got:04d}.jpg", out / f"{i:04d}.jpg")
    return n


def video_html(rel, t0, n, dim=0.0, grade=True, filt="contrast(1.1) saturate(1.08)"):
    """A footage plate: frame k of the sequence `rel` (relative to the page) at film time t0 + k / 30."""
    shade = f'<div style="position:absolute;inset:0;background:#000;opacity:{dim}"></div>' if dim else ""
    look = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,20,40,.35),rgba(0,0,0,0) 30%,'
            'rgba(0,0,0,0) 65%,rgba(10,8,0,.45));mix-blend-mode:multiply"></div>') if grade else ""
    return (f'<img data-seq="{rel}" data-t0="{t0:.4f}" data-n="{n}" src="{rel}/0001.jpg" '
            f'style="position:absolute;left:-81px;top:-144px;width:1242px;height:2208px;filter:{filt}"/>{look}{shade}')


SEQ_JS = """<script>
window.addEventListener('load', () => {
  const base = window.seek;
  window.seek = function (t) {
    base(t);
    const waits = [];
    document.querySelectorAll('img[data-seq]').forEach(im => {
      const n = +im.dataset.n, t0 = +im.dataset.t0;
      if (t < t0 - .5 || t > t0 + n / %d + .5) return;   // off screen: leave it
      const k = Math.min(n - 1, Math.max(0, Math.floor((t - t0) * %d + 1e-6)));
      const src = im.dataset.seq + '/' + String(k + 1).padStart(4, '0') + '.jpg';
      if (im.getAttribute('src') !== src) { im.setAttribute('src', src); waits.push(im.decode().catch(() => 0)); }
    });
    return Promise.all(waits);
  };
});
</script>""" % (SEQ_FPS, SEQ_FPS)


# ----------------------------------------------------------------------------------------------- sound palette 2
# 2 Dec (Pietro on cut 3): "the sound effects are very annoying. It's also the same choo choo, always the same sound."
# So: no repeated whoosh. Each moment gets the sound of what is on screen (shells clack, gold rings, notes riffle, a
# pen scratches, a card swipes, a phone beeps, a register dings, glass pings), soft thuds and stamps for words, one
# riser, one boom on the reveal, and only a few airy transitions, each a different colour.

def _hp(x):
    return np.diff(x, prepend=0.0)


def _lp(x, a=.08):
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):      # short signals only
        acc += a * (v - acc)
        y[i] = acc
    return y


def _norm(x, g):
    return (x / (np.max(np.abs(x)) + 1e-9) * g).astype(np.float32)


def riffle(seed=21, n_clicks=11, gap=.022):
    """Banknotes riffled under a thumb: a run of short bright paper clicks, getting softer. Peak at its start."""
    rng = np.random.default_rng(seed)
    out = np.zeros(int((n_clicks * gap + .1) * SR))
    for k in range(n_clicks):
        m = int(.012 * SR)
        c = _hp(_hp(rng.standard_normal(m))) * np.exp(-np.arange(m) / SR * 420)
        s = int((k * gap + rng.uniform(-.003, .003)) * SR)
        s = max(0, s)
        out[s:s + m] += c * (1 - k / (n_clicks + 2)) * rng.uniform(.7, 1)
    return _norm(out, .5), 0.0


def counter(seed=22):
    """A note counter: a fast mechanical riffle over a low motor hum, half a second."""
    r, _ = riffle(seed, n_clicks=26, gap=.017)
    t = np.arange(len(r)) / SR
    hum = np.sin(2 * math.pi * 95 * t) * .12 * np.minimum(1, t / .05) * np.exp(-t * 2)
    return _norm(r + hum, .45), 0.0


def coin(seed=23):
    """Gold: a metallic ring, inharmonic partials with a short strike."""
    n = int(1.3 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    ring = sum(np.sin(2 * math.pi * f * (1 + rng.uniform(-.004, .004)) * t) * a * np.exp(-t * d)
               for f, a, d in ((2380, .5, 4.5), (3910, .35, 6), (5620, .25, 8), (7310, .12, 11)))
    strike = _hp(rng.standard_normal(n)) * np.exp(-t * 300) * .3
    return _norm(ring + strike, .42), 0.0


def clack(seed=24):
    """Shells: two hollow, woody knocks 60 ms apart."""
    n = int(.4 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for k, (f, g) in enumerate(((1150, 1.0), (1480, .7))):
        s = int(k * .06 * SR)
        tt = t[:n - s]
        out[s:] += (np.sin(2 * math.pi * f * tt) + .5 * np.sin(2 * math.pi * f * 2.3 * tt)) * np.exp(-tt * 38) * g
    return _norm(out, .45), 0.0


def scratch(seed=25, d=.3):
    """A cheque being signed: a rough, bright pen scratch with a quick flourish."""
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    t = np.arange(n) / SR
    x = _hp(rng.standard_normal(n))
    am = .55 + .45 * np.sin(2 * math.pi * 31 * t + np.cumsum(rng.standard_normal(n)) * .002)
    env = np.minimum(1, t / .02) * np.minimum(1, (d - t) / .06)
    return _norm(x * am * env, .28), 0.02


def swipe(seed=26, d=.22):
    """A card through a reader: a rising band of noise ending in a soft click (peak at the end)."""
    n = int(d * SR)
    x = _bandsweep(_noise(n, seed), 700, 4200)
    t = np.arange(n) / n
    env = np.sin(math.pi * np.clip(t, 0, 1)) ** .7
    click = np.zeros(n)
    m = int(.006 * SR)
    click[-m:] = _hp(_noise(m, seed + 1)) * 2
    return _norm(x * env + click, .35), d


def beep(seed=27):
    """A contactless payment: one clean electronic beep."""
    n = int(.16 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / .004) * np.minimum(1, (0.12 - t).clip(0) / .01)
    return _norm(np.sin(2 * math.pi * 1950 * t) * env + .25 * np.sin(2 * math.pi * 3900 * t) * env, .3), 0.0


def ding(seed=28, f=2093.0):
    """A cash register bell."""
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    bell = sum(np.sin(2 * math.pi * f * m * t) * a * np.exp(-t * d) for m, a, d in ((1, .6, 2.2), (2.76, .3, 4), (5.4, .15, 7), (8.9, .06, 10)))
    return _norm(bell, .35), 0.0


def glass(seed=29, f=3520.0):
    """Glass: a soft high ping with a long tail (the hourglass)."""
    n = int(1.8 * SR)
    t = np.arange(n) / SR
    g = (np.sin(2 * math.pi * f * t) * .6 + np.sin(2 * math.pi * f * 1.5 * t) * .25) * np.minimum(1, t / .003) * np.exp(-t * 2.6)
    return _norm(g, .22), 0.0


def boom(seed=30, weight=1.0):
    """A deep, clean boom: no click, a long sub tail."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    f = 34 + 26 * np.exp(-t * 6)
    sub = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.minimum(1, t / .01) * np.exp(-t * 1.8)
    body = _lp(_noise(int(.3 * SR), seed), .02)
    body = np.pad(body * np.exp(-np.arange(len(body)) / SR * 14), (0, n - len(body)))
    return _norm(sub + body * 2, .6 * weight), 0.0


def thud(seed=31, f=110.0):
    """A soft low tom for a word landing; pitch varies per word."""
    n = int(.5 * SR)
    t = np.arange(n) / SR
    ff = f * (1 + .6 * np.exp(-t * 30))
    x = np.sin(2 * math.pi * np.cumsum(ff) / SR) * np.exp(-t * 9)
    return _norm(x, .4), 0.0


def stamp(seed=32, f=140.0):
    """A rubber stamp / typebar: a dull thud with a dry click on top."""
    th, _ = thud(seed, f)
    m = int(.01 * SR)
    th = th.astype(float)
    th[:m] += _hp(_noise(m, seed)) * np.exp(-np.arange(m) / SR * 500) * .8
    return _norm(th, .45), 0.0


def swell(seed=33, d=.9):
    """A reversed cymbal: bright air swelling INTO the cut (peak at its end)."""
    n = int(d * SR)
    x = _hp(_noise(n, seed))
    t = np.arange(n) / n
    return _norm(x * t ** 3.5, .25), d


def air(seed=34, d=.55):
    """A soft, low pass of air (dark, not the bright whoosh); peak at 45%."""
    n = int(d * SR)
    x = _bandsweep(_noise(n, seed), 160, 700)
    t = np.arange(n) / n
    env = np.where(t < .45, (t / .45) ** 2, np.exp(-(t - .45) * 6))
    return _norm(x * env, .3), .45 * d


PALETTE2 = dict(riffle=riffle, counter=counter, coin=coin, clack=clack, scratch=scratch, swipe=swipe, beep=beep, ding=ding,
                glass=glass, boom=boom, thud=thud, stamp=stamp, swell=swell, air=air)


def fx_track2(events, total):
    """events: (kind, peak time, gain[, dict of synth options]). Palette 2 plus riser and shimmer."""
    out = np.zeros(int((total + 3) * SR), np.float32)
    makers = dict(PALETTE2, riser=riser, shimmer=shimmer, tick=tick)
    for i, ev in enumerate(events):
        kind, t, g = ev[:3]
        opts = ev[3] if len(ev) > 3 else {}
        snd, peak = makers[kind](seed=i + 51, **opts)
        s = int((t - peak) * SR)
        a, b = max(0, s), min(len(out), s + len(snd))
        if b > a:
            out[a:b] += snd[a - s:b - s] * g
    return np.stack([out, out], axis=1)
