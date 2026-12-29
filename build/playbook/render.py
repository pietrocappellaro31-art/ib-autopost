"""Render a Playbook episode.   python3 build/playbook/render.py ep_lbo [--stills 0.1,2.5,...] [--jobs 4]
Voice (cached) -> word times -> frames in parallel -> effects, library music, loudness -> build/out/<slug>/."""
import argparse, importlib, json, math, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np
import cv2
from playbook import engine as E
from kinetic import engine as K

GAP, TAIL, PAN = .16, .45, .34


def plan(ep):
    work = E.REPO / "build" / "out" / ep.SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = K.narrate([dict(say=spoken or show) for show, spoken in ep.LINES], work, "HEART")
    starts, words, t = [], [], 0.
    for i, (m, (show, spoken)) in enumerate(zip(voice, ep.LINES)):
        sp = m["text"].split()
        al = K.align_heard(sp, m["words"])
        if al is None and sp[-1] == "dollars.":               # "$100 million." is heard for "... million dollars."
            al = K.align_heard(sp[:-1], m["words"])
            if al:
                x, y = al[-1]; al = al[:-1] + [(x, (x + y) / 2), ((x + y) / 2, y)]
        if al is None:
            raise SystemExit(f"line {i}: could not align {m['heard']!r}")
        if i == 0:
            t = max(0., .10 - al[0][0])
        starts.append(t)
        k = 0
        for w in show.split():
            n = ep.CAPTION_SPOKEN.get(w, 1) if spoken else 1
            words.append((w, t + al[k][0], t + al[k + n - 1][1], i)); k += n
        assert k == len(sp), (i, k, len(sp))
        t += m["dur"] + GAP + ep.PAUSE.get(i, 0)
    total = t - GAP + TAIL
    n = int((total + .5) * K.SR); v = np.zeros(n, np.float32)
    for m, s in zip(voice, starts):
        x = K.read_wav_mono(m["wav"]); i = int(s * K.SR); v[i:i + len(x)] += x[:max(0, n - i)]
    hop = K.SR // E.FPS
    env = np.array([np.sqrt(np.mean(v[i:i + hop] ** 2)) for i in range(0, n - hop, hop)])
    env = env / (np.percentile(env, 95) + 1e-9)

    def T(line, word, nth=1):
        hits = [w for w in words if w[3] == line and w[0] == word]
        return hits[nth - 1][1]
    amp = lambda t: float(env[min(len(env) - 1, max(0, int(t * E.FPS)))]) if t >= 0 else 0.
    first = [next(w[1] for w in words if w[3] == i) for i in range(len(voice))]
    return dict(work=work, voice=voice, starts=starts, words=words, total=total, T=T, S=first + [total], amp=amp, v=v)


class Film:
    def __init__(s, ep):
        s.ep, s.p = ep, plan(ep)
        s.sets, s.punch, s.shakes, s.hud, s.events = ep.build(s.p["T"], s.p["S"], s.p["amp"])
        s.phr = E.phrases(s.p["words"])
        s.cuts = [x - .20 for x in s.p["S"][1:-1]]             # the pan is centred just before the line starts

    def pos(s, t):
        return sum(E.eio(E.pr(t, c - PAN / 2, PAN)) for c in s.cuts)

    def frame(s, t):
        w, c = E.surface()
        c.set_source_rgb(*E.hx(E.INK)[:3]); c.paint()
        P = s.pos(t); vel = abs(s.pos(t + .5 / E.FPS) - s.pos(t - .5 / E.FPS)) * E.STAGE
        dx = dy = 0.
        for ts, a in s.shakes:
            if 0 <= t - ts < .35:
                k = a * (1 - (t - ts) / .35) ** 2
                dx += k * math.sin((t - ts) * 95); dy += k * math.cos((t - ts) * 80)
        for i in range(len(s.sets)):
            off = (i - P) * E.STAGE
            if abs(off) >= E.STAGE:
                continue
            a = s.cuts[i - 1] if i else 0.
            b = s.cuts[i] if i < len(s.cuts) else s.p["total"]
            z, fx, fy = 1.0 + .035 * E.cl((t - a) / max(.1, b - a)), 540, 1000
            for tp, zz, px, py in s.punch.get(i, []):
                q = E.eo(E.pr(t, tp, .28)); z *= E.mix(1, zz, q); fx, fy = E.mix(fx, px, q), E.mix(fy, py, q)
            c.save()
            c.rectangle(off - (E.STAGE - E.W) / 2, 0, E.STAGE, E.H); c.clip()
            c.translate(off + dx, dy + E.DROP); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
            E.floor(c)
            s.sets[i](c, t)
            c.restore()
            x = off - (E.STAGE - E.W) / 2                       # a dark wall between two sets
            c.rectangle(x - 26, 0, 52, E.H); c.set_source_rgb(*E.hx("#050507")[:3]); c.fill()
        g = E.cairo.LinearGradient(0, 1370, 0, 1920)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.25, 0, 0, 0, .50); g.add_color_stop_rgba(1, 0, 0, 0, .75)
        c.rectangle(0, 1370, E.W, 550); c.set_source(g); c.fill()
        o, oc = E.surface()
        s.hud(oc, t); E.captions(oc, s.phr, t, s.ep.KEY)
        return E.finish(w, o, vel * .8)


def sounds():
    """Our own effects: kinetic's synth plus the repo's foley."""
    import sfx as F
    def pad(x): 
        x = np.asarray(x, np.float32); x = x if x.ndim == 1 else x.mean(0 if x.shape[0] < 3 else 1)
        return x / (np.abs(x).max() + 1e-9) * .8
    rs = lambda x, sr: np.interp(np.arange(int(len(x) * K.SR / sr)) / K.SR, np.arange(len(x)) / sr, x).astype(np.float32)
    sr = getattr(F, "SR", 44100)
    f = lambda x: rs(pad(x), sr)
    coins = np.zeros(int(.8 * K.SR), np.float32)
    for i in range(7):
        y = f(F.clink(i)); a = int((i * .085 + .013 * (i % 3)) * K.SR); y = y[:len(coins) - a]; coins[a:a + len(y)] += y * (.8 - .07 * i)
    bills = np.zeros(int(.7 * K.SR), np.float32)
    for i in range(6):
        y = f(F.paper(i, .12)); a = int(i * .075 * K.SR); bills[a:a + len(y)] += y * .6
    return dict(paper=f(F.paper(1, .5)), stamp=f(F.stamp_hit(2)), pop=f(F.pop()), bills=bills, chain=f(F.clank(1)), coins=coins,
                slash=f(F.marker(.22)), thud=f(F.soft_hit(1, 90)), boom=K.sfx("boom"), tick=K.sfx("tick"), ding=K.sfx("ding2"), chime=K.sfx("chime"))


def audio(film):
    p, work = film.p, film.p["work"]
    n = len(p["v"]); fx = np.zeros(n, np.float32); bank = sounds()
    for t, name, g in film.events:
        x = bank[name] * g; i = int(max(0, t) * K.SR); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
    K.write_wav(work / "voice.wav", p["v"]); K.write_wav(work / "sfx.wav", fx * .42)
    lib = json.load(open(E.REPO / "build/music_library/library.json"))
    tr = next(t for t in lib["tracks"] if t["id"] == film.ep.MUSIC["id"])
    import music_library as ML
    assert ML.mixable(tr, "instagram"), "track not licensed for Instagram"
    mp3 = E.REPO / "build/music_library/audio" / tr["file"]
    gain = -16 - K.measure_i(work / "voice.wav"); tot = p["total"]
    fc = (f"[0:a]volume={gain:.2f}dB,asplit=2[v][sc];[1:a]loudnorm=I=-16:TP=-2,volume=-4dB,afade=t=in:d=0.15,afade=t=out:st={tot - .7:.2f}:d=0.7[m];"
          "[m][sc]sidechaincompress=threshold=0.05:ratio=3:attack=25:release=350[d];[v][d][2:a]amix=inputs=3:normalize=0:duration=first[o]")
    fm = fc.replace("[v][d][2:a]amix=inputs=3:normalize=0:duration=first[o]", "[v]anullsink;[d]anull[o]")
    def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)
    ff("-i", work / "voice.wav", "-ss", film.ep.MUSIC["start"], "-t", tot + .5, "-i", mp3, "-i", work / "sfx.wav", "-filter_complex", fc, "-map", "[o]", "-ar", K.SR, "-ac", 2, work / "mix.wav")
    ff("-i", work / "voice.wav", "-ss", film.ep.MUSIC["start"], "-t", tot + .5, "-i", mp3, "-filter_complex", fm, "-map", "[o]", "-ar", K.SR, "-ac", 1, work / "bed.wav")
    bed = K.read_wav_mono(work / "bed.wav"); v = p["v"] * 10 ** (gain / 20); m = min(len(bed), len(v)); sp = np.abs(v[:m]) > .01
    film.vom = round(float(10 * np.log10(np.mean(v[:m][sp] ** 2) / np.mean(bed[:m][sp] ** 2))), 1)      # voice over music while she speaks
    g2 = -14.4 - K.measure_i(work / "mix.wav")
    ff("-i", work / "mix.wav", "-af", f"volume={g2:.2f}dB,alimiter=limit=0.74:attack=1:release=60:level=false", "-ar", K.SR, "-t", f"{tot:.3f}", work / "final.wav")
    return tr


def cover(ep, path):
    w, c = E.surface(); c.set_source_rgb(*E.hx(E.INK)[:3]); c.paint(); ep.cover(c); o, _ = E.surface()
    g, E.DROP = E.DROP, 1400 - E.GY                            # the cover's own ground line, for the mirrored floor
    cv2.imwrite(str(path), E.finish(w, o), [cv2.IMWRITE_JPEG_QUALITY, 94]); E.DROP = g


def report(film, out, tr):
    """Measure the finished file and write the library-mix report reel_queue.py checks before it queues anything."""
    import shutil, voice_check
    work, slug = film.p["work"], film.ep.SLUG
    wav = work / "check.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-ac", "1", "-ar", "16000", str(wav)], check=True)
    heard = voice_check.transcribe(str(wav)); script = " ".join(m["text"] for m in film.p["voice"])
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    num = lambda k: float(p[p.rindex(k) + len(k):].split()[0])
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out), "-f", "f32le", "-ac", "2", "-"], capture_output=True, check=True).stdout
    rep = dict(track=tr["id"], credit=f"Music: {tr['title']} by {tr['artist']} (Pixabay)", wer_music_vs_script=round(float(voice_check.wer(script, heard)), 3),
               heard=heard, lufs=num("I:"), true_peak=num("Peak:"), clipped_samples=int((np.abs(np.frombuffer(x, np.float32)) >= .999).sum()),
               voice_over_music_db=film.vom)
    shutil.copy(out, work / f"{slug}-youtube.mp4")
    (work / f"{slug}-youtube.json").write_text(json.dumps(rep, indent=1))
    print({k: v for k, v in rep.items() if k != "heard"})


def chunk(ep, a, b, path):
    film = Film(ep)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{E.W}x{E.H}", "-r", str(E.FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", str(path)], stdin=subprocess.PIPE)
    for i in range(a, b):
        enc.stdin.write(film.frame(i / E.FPS).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("encode failed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("--stills"); ap.add_argument("--jobs", type=int, default=4); ap.add_argument("--chunk")
    a = ap.parse_args()
    ep = importlib.import_module(f"playbook.{a.ep}")
    cv2.setNumThreads(1)
    if a.chunk:
        i, j, path = a.chunk.split(","); chunk(ep, int(i), int(j), path); return
    film = Film(ep); work = film.p["work"]; n = int(round(film.p["total"] * E.FPS))
    print("total", round(film.p["total"], 2), "lines at", [round(x, 2) for x in film.p["S"]], "worst wer", max(m["wer"] for m in film.p["voice"]))
    if a.stills:
        ts = [float(x) for x in a.stills.split(",")]
        ims = [cv2.resize(film.frame(t), (432, 768), interpolation=cv2.INTER_AREA) for t in ts]
        for k in range(0, len(ims), 5):
            row = ims[k:k + 5]; row += [np.zeros_like(ims[0])] * (5 - len(row)); cv2.imwrite(str(work / f"stills_{k // 5}.jpg"), np.hstack(row))
        return
    cover(ep, work / f"{ep.SLUG}-cover.jpg")
    cuts = [n * k // (a.jobs * 2) for k in range(a.jobs * 2 + 1)]
    parts = [(x, y, work / f"part{k}.mp4") for k, (x, y) in enumerate(zip(cuts, cuts[1:]))]
    def go(q): subprocess.run([sys.executable, __file__, a.ep, "--chunk", f"{q[0]},{q[1]},{q[2]}"], check=True)
    with ThreadPoolExecutor(a.jobs + 1) as ex:
        tr = audio(film); list(ex.map(go, parts))          # sound first: it is quick and fails fast
    (work / "parts.txt").write_text("".join(f"file '{q[2]}'\n" for q in parts))
    out = work / f"{ep.SLUG}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "parts.txt"), "-i", str(work / "final.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    for q in parts:
        q[2].unlink()
    (work / "timing.json").write_text(json.dumps(dict(total=film.p["total"], words=film.p["words"], track=tr["id"]), indent=1))
    report(film, out, tr)
    print("wrote", out)


if __name__ == "__main__":
    main()
