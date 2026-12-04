"""
Hook trials (Pietro, 3 Dec 2026: "take the best-performing recent Reel and re-cut only its first three seconds with a
different hook, then post that as the trial ... We will go with this option").

Re-renders an existing animated Reel (build/reelf_<topic>.py) with a different opening: the first spoken line and the
on-screen hook are replaced, everything after them is the same film. It runs a copy of the episode file under a new slug
(<slug>-hk<N>) so the original's files are untouched, in the same voice as the original.

    python3 build/recut_hook.py reelf_perpetuity.py --n 1 --voice EMMA \
        --line "Would you trade $2.5 million for $100,000 a year, forever?" \
        --screen '[[["Trade ", false], ["$2.5M", true]], [["for ", false], ["$100K a year", true]], [["forever?", true]]]'

Then: python3 build/yt_short_from_reel.py <new slug> --mood <mood>, and queue it as slot C with --trial
(reel_queue.py allows a third Reel only as a trial in slot C). The episode's SLUG is printed at the end.
"""
import argparse
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode", help="the source episode file, e.g. reelf_perpetuity.py")
    ap.add_argument("--n", type=int, default=1, help="trial number for this source (slug suffix -hkN)")
    ap.add_argument("--line", required=True, help="the new first spoken line (the hook)")
    ap.add_argument("--screen", required=True, help="JSON for reel_film.hook(): lines of [text, yellow] pieces")
    ap.add_argument("--voice", required=True, help="the source Reel's voice (EMMA, HEART, ...)")
    ap.add_argument("--stills", action="store_true", help="stills only (no render)")
    a = ap.parse_args()
    src = (HERE / a.episode).read_text()
    m = re.search(r'^SLUG\s*=\s*"([^"]+)"', src, re.M)
    if not m:
        sys.exit("no SLUG = \"...\" line in the episode")
    slug = f"{m.group(1)}-hk{a.n}"
    tmp = HERE / f"_recut_{slug.replace('-', '_')}.py"
    tmp.write_text(src.replace(m.group(0), f'SLUG = "{slug}"', 1))
    env = dict(os.environ, IB_HOOK_LINE=a.line, IB_HOOK_SCREEN=a.screen, IB_VOICE=a.voice)
    try:
        subprocess.run([sys.executable, str(tmp)] + ([] if a.stills else ["render"]), cwd=HERE, env=env, check=True)
    finally:
        tmp.unlink(missing_ok=True)
    print(f"SLUG {slug}")


if __name__ == "__main__":
    main()
