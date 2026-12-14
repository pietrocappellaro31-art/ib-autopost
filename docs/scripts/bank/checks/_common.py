"""Shared checks for every script in docs/scripts/bank/ (Reel script bank, 12 Dec 2026).

Each docs/scripts/bank/checks/<slug>.py works its own numbers, then calls house(<slug>, kind) which checks the script
file itself against the bank's rules:

- no em dash or en dash anywhere in the file;
- the hook (voice-over line 1) is at most 18 spoken words and its on-screen text carries a number (frame 0);
- the voice-over runs 95 to 120 words for a main Reel (a format trial: TRIAL_WORDS for its key) (about 37 to 46 s at our narrator's pace: 115 words made the
  44.2 s Reel w8-safe-cap, 12 Dec), and its last line asks for the follow;
- the caption opens "Superday in 40s #N:" for a main Reel, carries one share line ("Send this to"), the follow line,
  the music credit line, the AI narration line and at most 5 hashtags;
- if the ig-human skill is installed, its detect.py scores the caption PASS.

Run one:   python3 docs/scripts/bank/checks/<slug>.py
Run all:   for f in docs/scripts/bank/checks/[!_]*.py; do python3 "$f" || echo "FAIL $f"; done
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

BANK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# Format-trial scripts (S2 on, 13 Dec 2026): spoken words per format (our narrator says about 2.6 words a second;
# the speed round adds five timer beats of about 1.5 s) and the caption's opening words, so the format reads in the
# first line. Add a format here when its scripts are written.
TRIAL_WORDS = {
    "pov-interview": (85, 115),      # 33 to 44 s (day 1 43.3 s, day 2 41.7 s)
    "wrong-vs-right": (85, 115),
    "speed-round": (50, 72),         # about 30 s with the five timer beats
    "rate-this-answer": (90, 120),
    "myth-vs-fact": (90, 120),
    "three-mistakes": (90, 120),
    # S4 (13 Dec): formats 7 to 12
    "deal-in-30": (70, 100),         # 27 to 38 s: "30 seconds" is the promise, a real deal needs its figures
    "pause-and-answer": (70, 100),   # plus the spoken 3, 2, 1 countdown and its ticks, 30 to 42 s
    "kinetic-text": (80, 110),       # type only, numbers slam in on the word
    "whiteboard": (90, 120),         # the drawing needs a beat per stroke
    "this-vs-that": (90, 120),       # four rows plus the hook and the close
    "story-deal": (95, 125),         # dates and names take words; 37 to 48 s
    # S6 (14 Dec): formats 13 to 18
    "relatable": (85, 115),          # a skit beat, the gag, then the real tip
    "eli5-then-vp": (90, 120),       # the same idea twice: crayon, then boardroom
    "mental-math": (60, 95),         # plus the 5-second timer (silent ticks), 30 to 42 s
    "tier-list": (95, 125),          # five items, a reason each
    "deep-dive-60": (150, 195),      # 60 to 75 s by the brief
    "loop-7": (14, 30),              # about 7 s for the question and answer; the spoken follow ask (27 Nov rule) adds 2 to 3 s
    # S7 (14 Dec): formats 19 to 24
    "headline-reaction": (85, 120),  # the headline, the interview question, the worked answer, the close
    "stop-doing": (80, 115),         # STOP, why, the better version side by side
    "red-flags": (90, 120),          # three flags, a fix each
    "timeline": (90, 125),           # a step per month (or day) on the calendar strip
    "glossary-sprint": (50, 80),     # five terms in about 20 s, plus the hook and the follow ask: 20 to 31 s
    "abc-quiz": (60, 95),            # plus a silent 3 s think beat with the three cards up
}
TRIAL_OPENERS = {
    "pov-interview": "POV: your interviewer asks",
    "wrong-vs-right": "Wrong answer vs right answer:",
    "speed-round": "Speed round:",
    "rate-this-answer": "Rate this answer:",
    "myth-vs-fact": "Myth or fact?",
    "three-mistakes": "3 mistakes",
    "deal-in-30": "Deal in 30 seconds:",
    "pause-and-answer": "Pause and answer:",
    "kinetic-text": "Just the numbers:",
    "whiteboard": "Whiteboard:",
    "this-vs-that": "This vs that:",
    "story-deal": "Story time:",
    "relatable": "Recruiting life:",
    "eli5-then-vp": "Explain like I'm 5, then like a VP:",
    "mental-math": "Mental math:",
    "tier-list": "Tier list:",
    "deep-dive-60": "One question, 60 seconds:",
    "loop-7": "7 seconds:",
    "headline-reaction": "Headline:",
    "stop-doing": "Stop doing this:",
    "red-flags": "Interviewer red flags:",
    "timeline": "Your recruiting timeline:",
    "glossary-sprint": "Glossary sprint:",
    "abc-quiz": "A, B or C?",
}


def section(md, title):
    m = re.search(r"^## " + re.escape(title) + r"[^\n]*\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    assert m, f"missing section: {title}"
    return m.group(1).strip()


def vo_rows(md):
    rows = []
    for line in section(md, "Voice-over").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].isdigit():
            rows.append(cells)
    assert rows, "no voice-over rows"
    return rows


def caption_text(md):
    body = section(md, "Caption")
    m = re.search(r"```(?:text)?\n(.*?)```", body, re.S)
    assert m, "caption must sit in a fenced block"
    return m.group(1).strip()


def detect(text):
    hits = glob.glob(os.path.expanduser("~/.claude/skills/**/ig-human/detect.py"), recursive=True)
    if not hits:
        return None, "ig-human not installed here; caption not scored"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(text)
    out = subprocess.run([sys.executable, hits[0], f.name], capture_output=True, text=True).stdout
    os.unlink(f.name)
    m = re.search(r"HUMAN SCORE.*?([\d.]+)\s+(PASS|REVIEW|FAIL)", out)
    return (m.group(2) == "PASS" if m else False), (m.group(0).split()[-2] + " " + m.group(2) if m else out[-300:])


def house(slug, kind="main"):
    md = open(os.path.join(BANK, slug + ".md"), encoding="utf-8").read()
    assert chr(0x2014) not in md and chr(0x2013) not in md, "em or en dash in the script file"
    rows = vo_rows(md)
    lines = [r[1] for r in rows]
    words = [len(l.split()) for l in lines]
    assert words[0] <= 18, f"hook is {words[0]} words (max 18)"
    assert re.search(r"\d", rows[0][2]), "hook on-screen text needs a number in frame 0"
    if kind == "main":
        assert 95 <= sum(words) <= 120, f"voice-over is {sum(words)} words (95 to 120 for 37 to 46 s)"
    else:
        assert kind in TRIAL_WORDS, f"unknown kind {kind}: 'main' or a format-trial key of build/trial_formats.py"
        lo, hi = TRIAL_WORDS[kind]
        assert lo <= sum(words) <= hi, f"voice-over is {sum(words)} words ({lo} to {hi} for {kind})"
        assert f"- Kind: format trial, {kind}" in md, f"the Kind line must name the format key {kind}"
    assert "follow" in lines[-1].lower(), "last line must ask for the follow"
    cap = caption_text(md)
    if kind == "main":
        assert cap.startswith("Superday in 40s #N:"), "caption must open 'Superday in 40s #N:'"
    else:
        assert cap.startswith(TRIAL_OPENERS[kind]), f"a {kind} caption opens '{TRIAL_OPENERS[kind]}'"
    assert cap.count("Send this to") == 1, "caption needs exactly one share line ('Send this to ...')"
    assert "Follow @investmentbankinginterviews" in cap, "caption needs the follow line"
    assert "(Pixabay)" in cap and "Music:" in cap, "caption needs the music credit line"
    assert "Narration: AI-generated voice; script is our original work." in cap, "caption needs the AI narration line"
    assert len(re.findall(r"(?<!\w)#[a-z]", cap)) <= 5, "at most 5 hashtags"
    ok, score = detect(cap)
    assert ok is not False, f"caption not PASS on ig-human detect.py: {score}"
    print(f"{slug}: OK  hook {words[0]} words, voice-over {sum(words)} words in {len(lines)} lines, caption {score}")
