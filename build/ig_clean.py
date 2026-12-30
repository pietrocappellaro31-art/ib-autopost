"""
The music-free copy of a finished Reel (30 Dec 2026, Pietro: trending music from Instagram's own library on every Reel).

    python3 build/ig_clean.py <slug> [--video other.mp4]      -> build/out/<slug>/<slug>-clean.mp4

Same picture, bit for bit; the sound is the narration and our effects only, at the same loudness (-14.4 LUFS). Instagram
attaches its own licensed track to this copy at posting. The library-music file stays what it was: the YouTube file, and
the file that is posted when no Instagram track can be used. Every engine we use (build/studio, build/kinetic,
build/playbook) leaves voice.wav and sfx.wav in its work folder; they are all this needs. reel_queue.py calls it.
"""
import json
import pathlib
import subprocess
import sys

OUT = pathlib.Path(__file__).resolve().parent / "out"
LUFS, PEAK = -14.4, 0.74          # the same targets as the library mix


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def loudness(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = err[err.rindex("Integrated loudness"):]
    get = lambda k: float(tail[tail.index(k) + len(k):].split()[0])
    return get("I:"), get("Peak:")


def seconds(path, stream):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", "stream=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip().strip(","))


def make(slug, video=None, work=None):
    """Returns (path, report). Raises when the stems are missing or the result is not right."""
    work = pathlib.Path(work or OUT / slug)
    video = pathlib.Path(video or (work / f"{slug}-youtube.mp4"))
    voice, fx = work / "voice.wav", work / "sfx.wav"
    if not voice.exists() or not fx.exists():
        raise RuntimeError(f"no voice.wav and sfx.wav in {work}")
    vi, _ = loudness(voice)
    mix, out, dur = work / "clean_mix.wav", work / f"{slug}-clean.mp4", seconds(video, "v:0")
    ff("-i", voice, "-i", fx, "-filter_complex", f"[0:a]volume={-16 - vi:.2f}dB[v];[v][1:a]amix=inputs=2:normalize=0:duration=longest[m]",
       "-map", "[m]", "-ar", 48000, "-ac", 2, mix)
    gain = LUFS - loudness(mix)[0]
    ff("-i", video, "-i", mix, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af",
       f"volume={gain:.2f}dB,alimiter=limit={PEAK}:attack=1:release=60:level=false,apad", "-t", f"{dur:.3f}", "-c:a", "aac", "-b:a", "192k",
       "-ar", 48000, "-movflags", "+faststart", out)
    i, peak = loudness(out)
    rep = dict(lufs=i, true_peak=peak, video_s=dur, audio_s=seconds(out, "a:0"))
    if abs(i - LUFS) > 1.2 or peak > -1.0 or abs(rep["audio_s"] - dur) > .15:
        raise RuntimeError(f"clean copy failed its checks: {rep}")
    (work / f"{slug}-clean.json").write_text(json.dumps(rep, indent=1))
    return out, rep


if __name__ == "__main__":
    a = sys.argv[1:]
    print(*make(a[0], a[a.index("--video") + 1] if "--video" in a else None))
