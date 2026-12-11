"""90-day format trial (Pietro, 10 Dec 2026).

"We will add +1 trial reel each day. This trial reel will have a different format every 3 days and you will experiment
with everything and anything. This will go on for a period of 90 days - at the end of these 90 days you will decide
which one performed better and make that the main video. This will not remove any other of the videos we are already
posting."

One extra Reel a day in slot D (15:30 ET), posted as a Trial Reel (shown to non-followers first). Thirty formats, three
days each, from 11 Dec 2026 to 10 Mar 2027. Every format still follows the house rules: original script, every number
worked and checked, no invented facts, quotes or credentials, never presenting Pietro as a banker, AI narration line,
library music, no em dashes, the follow ask said and shown. Results: docs/daily/format-trials.md.

    python3 build/trial_formats.py            # today's format
    python3 build/trial_formats.py 2027-01-05 # a given day
    python3 build/trial_formats.py --all      # the whole calendar
"""
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

START = date(2026, 12, 11)
DAYS_PER_FORMAT = 3
SLOT = "D"

# (key, name, what it is, how to build it, what it tests)
FORMATS = [
    ("pov-interview", "POV: the interview room",
     "First-person view across the desk: the interviewer asks one question, a beat of silence, then the answer that wins.",
     "Interviewer character facing camera in an office set; question spoken and on screen in frame 0; answer as a 3-step drawn diagram.",
     "Does a first-person scene hold viewers better than a narrated explainer?"),
    ("wrong-vs-right", "Wrong answer vs right answer",
     "Split screen: the common wrong answer on the left (red), the right one on the right (green), and why the wrong one fails.",
     "Two characters side by side; the wrong answer plays first, a buzzer, then the right one.",
     "Does a contrast (and the urge to correct the wrong one in the comments) lift comments and shares?"),
    ("speed-round", "Speed round: 5 questions in 30 seconds",
     "Five rapid technicals, 2 seconds to think, answer flashes. Ends with 'how many did you get?'",
     "Timer bar, big numbers 1 to 5, short answers on screen; voice reads question and answer only.",
     "Does fast pacing raise completion and replays?"),
    ("rate-this-answer", "Rate this answer",
     "A candidate's answer is played; we score it out of 10 and show the line that lost points, then the fixed version.",
     "Candidate character with a speech bubble; a score dial; strike-through on the weak line.",
     "Do viewers stay to see the score, and comment their own?"),
    ("myth-vs-fact", "Myth vs fact",
     "Three recruiting or technical myths, each stamped MYTH or FACT with one line of proof.",
     "Big stamp animation per claim; sourced facts only (link in caption).",
     "Do bold true/false claims get shared more?"),
    ("three-mistakes", "3 mistakes that sink candidates",
     "Countdown of three mistakes in one topic (e.g. walking through a DCF), number 1 the worst.",
     "Countdown numbers 3, 2, 1 with a drawn example of each mistake.",
     "Does a list countdown keep people to the end?"),
    ("deal-in-30", "Deal in 30 seconds",
     "One real recent deal: who bought whom, the price, why, and the question an interviewer would ask about it.",
     "Two company 'buildings' joining; figures only from the companies' releases or reliable press opened in the run, linked in the caption.",
     "Does real-world news beat textbook questions for reach?"),
    ("pause-and-answer", "Pause and answer",
     "A question, then 'pause the video and answer', a 3-second countdown, then the reveal.",
     "Pause icon, ticking clock, reveal with a whoosh-free stamp.",
     "Does an explicit pause prompt raise watch time and replays?"),
    ("kinetic-text", "Kinetic type, no character",
     "Words only, moving to the voice: a short, punchy explanation with numbers that slam in.",
     "No characters; big type, numbers that count up, colour on the key word.",
     "Does a type-only Reel perform as well as the animated world for less effort?"),
    ("whiteboard", "Whiteboard drawing",
     "A hand draws the idea on a whiteboard as the voice explains (e.g. the EV bridge).",
     "Line-drawing reveal of a diagram, marker sounds, one colour for the answer.",
     "Does watching something get drawn hold attention?"),
    ("this-vs-that", "This vs that",
     "Two career or concept choices compared on 4 rows (IB vs PE analyst day, comps vs precedents).",
     "Two columns that fill row by row; facts sourced, no salary figures unless from a published source opened in the run.",
     "Do comparisons get saved and sent?"),
    ("story-deal", "Story time: a famous deal",
     "A short true story of a well-known deal or crisis moment, ending on the lesson for interviews.",
     "Narrative with drawn scenes and dates; every fact sourced in the docstring and caption.",
     "Does storytelling beat Q&A for watch time?"),
    ("relatable", "Relatable moment",
     "An original, light skit about recruiting life (the superday email, the Excel crash) that ends with a real tip.",
     "Two characters, one gag beat, then the tip; original jokes only, no meme templates or copyrighted audio.",
     "Does humour grow follows from non-followers?"),
    ("eli5-then-vp", "Explain like I'm 5, then like a VP",
     "The same concept twice: a kid-simple version, then the interview-ready version.",
     "Two looks: crayon style, then the boardroom set.",
     "Does a two-level explanation get shared to friends?"),
    ("mental-math", "Mental math challenge",
     "An interview-style mental math problem with a 5-second timer and the shortcut that solves it.",
     "Countdown, the shortcut drawn step by step; arithmetic checked by script.",
     "Do challenges drive comments with answers?"),
    ("tier-list", "Tier list",
     "Rank five things (valuation methods, interview questions by difficulty) into S to C tiers, with a reason each.",
     "Tier board filling up, one item at a time.",
     "Do rankings provoke debate in the comments?"),
    ("deep-dive-60", "One question, 60 seconds",
     "A longer, slower deep dive into one hard question with a full worked example.",
     "60 to 75 s, more drawn steps, a recap card at the end.",
     "Does a longer Reel get more total watch time and saves?"),
    ("loop-7", "The 7-second loop",
     "One question and answer in about 7 seconds, built to loop seamlessly.",
     "Last frame matches the first; one line spoken.",
     "Do loops inflate replays enough to push reach?"),
    ("headline-reaction", "Headline reaction",
     "A real finance headline on screen, then what it means for a candidate and the interview question it creates.",
     "Drawn newspaper or phone screen with the headline paraphrased (never copied), source linked in the caption.",
     "Does timely news ride trending interest?"),
    ("stop-doing", "Stop doing this",
     "One resume, networking or interview habit to stop, and what to do instead.",
     "Big red STOP, then the better version side by side.",
     "Do direct, slightly confrontational hooks lift reach?"),
    ("red-flags", "Interviewer red flags",
     "What makes an interviewer write 'no hire': three behaviours, each with the fix.",
     "Red flag icons raised one by one; no invented quotes from real people.",
     "Does a 'from the other side of the table' angle hold attention?"),
    ("timeline", "Your recruiting timeline",
     "If you are a sophomore or junior, what to do this month, laid out as a timeline.",
     "Calendar strip with steps; firm dates only from firms' own careers pages, else generic.",
     "Does practical planning content get saved?"),
    ("glossary-sprint", "Glossary sprint",
     "Five terms defined in one line each in 20 seconds (accretion, NWC, WACC, EBITDA, IRR).",
     "Term slams in, one-line meaning underneath.",
     "Do beginners share basics more than advanced questions?"),
    ("abc-quiz", "A, B or C?",
     "One multiple-choice question; viewers comment their letter; the answer comes at the end.",
     "Three big option cards, a long beat, then the correct one lights up.",
     "Do 'comment your answer' prompts drive comments and reach?"),
    ("rewrite", "Before and after: the rewrite",
     "A weak answer to 'walk me through your resume' rewritten line by line into a strong one.",
     "Text being edited live, cross-outs and insertions, original example only.",
     "Do transformation edits hold viewers to the end?"),
    ("excel-screen", "Excel on screen",
     "A spreadsheet built cell by cell to show one calculation (a quick IRR or a paper LBO).",
     "Animated spreadsheet grid with formulas typing in; numbers checked by script.",
     "Does a 'real tool' look attract a more serious, follow-ready audience?"),
    ("comment-answer", "Answering your comment",
     "Answer a real question a viewer left under one of our posts (quoted with their handle only if they agree, else paraphrased).",
     "A drawn comment bubble, then the answer; if no usable comment exists, answer the most common question asked.",
     "Does replying to the audience build follows?"),
    ("cliffhanger", "Part 1 of 2 (cliffhanger)",
     "A two-part story: part 1 ends on the question; part 2 is posted the next day with the answer.",
     "'Follow for part 2' said and shown; part 2 opens with a 2-second recap.",
     "Does a cliffhanger convert viewers into followers?"),
    ("big-number", "One big number",
     "Open on one striking, sourced number and explain it in interview terms.",
     "The number fills the screen and counts up; the source is named on screen and in the caption.",
     "Does a single shocking (true) number stop the scroll?"),
    ("best-of", "Best of the trial (remix)",
     "Days 88 to 90: the two best formats so far combined into one Reel, as a final check.",
     "Use the top two formats in docs/daily/format-trials.md.",
     "Does combining the winners beat either alone?"),
]
assert len(FORMATS) * DAYS_PER_FORMAT == 90, len(FORMATS)
END = START + timedelta(days=89)


def format_for(day):
    """The format for an Eastern date, or None outside the 90 days."""
    if isinstance(day, str):
        day = date.fromisoformat(day)
    i = (day - START).days
    if i < 0 or i >= 90:
        return None
    key, name, what, build, tests = FORMATS[i // DAYS_PER_FORMAT]
    return dict(key=key, name=name, what=what, build=build, tests=tests, number=i // DAYS_PER_FORMAT + 1,
                day_of_format=i % DAYS_PER_FORMAT + 1, trial_day=i + 1,
                first_day=(START + timedelta(days=(i // 3) * 3)).isoformat(),
                last_day=(START + timedelta(days=(i // 3) * 3 + 2)).isoformat())


if __name__ == "__main__":
    if "--all" in sys.argv:
        for n, f in enumerate(FORMATS):
            a = START + timedelta(days=3 * n)
            print(f"{n + 1:2d}. {a:%d %b} to {a + timedelta(days=2):%d %b %Y}  {f[1]}")
        sys.exit()
    d = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo("America/New_York")).date()
    f = format_for(d)
    print(f if f else f"{d}: outside the 90-day trial ({START} to {END})")
