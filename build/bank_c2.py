"""
Carousel bank C2 (docs/carousels-bank/plan.md): four Recruiting Playbook decks, ready for the 08:00 ET slot and NOT
queued (Backup Creator and Pietro decide).

The plan names a networking email, a resume line, the superday day and a thank-you note. posts.json already has the cold
networking email (n2-18-cold-email), the networking call (w1-14-call) and the interview thank-you note
(n2-21-thank-you), so C2 takes the parts of each that no post covers (checked 13 Dec 2026 against every caption in
posts.json: no post mentions a resume, a rejection, an update email or the superday day itself):
  c2-update-email     networking email   the update email weeks after a call (not the cold email, not the thank-you)
  c2-resume-bullet    resume line        rewrite one bullet: duty to result
  c2-superday-day     superday day       how to run the whole day (night before, between rounds, one story)
  c2-rejection-reply  thank-you note     the thank-you reply to a rejection

Advice decks: no outside facts or statistics are used. The examples (emails, the resume bullet, the schedule) are
invented and labelled. The few numbers (word and sentence counts of the examples, the bullet's 6 to 4 days, the
checklist counts) are measured in _check() and written to docs/carousels-bank/c2-checks.json.

    python3 build/bank_c2.py            render all four, check, write contact sheets and captions
    python3 build/bank_c2.py <slug>     one deck
"""

import json
import pathlib
import re
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from bank_c1 import (COVER_BOX, PDROP, PSCALE, PX, STAKE_BOX, ST, board_layers, cover_bubble, cover_cam, cta,  # noqa: E402
                     plain, recap, stake, stake_cam, step, svg)
from bank_lib import (DECKS, INK, OUT, RED, TEAL, T, Deck, caption_check, contact_sheet, crop, person, still)  # noqa: E402
from reel_film import GREEN, MUSTARD, _r, cafe, deal_room, interview_room, vault  # noqa: E402

SERIES = "Recruiting Playbook"
MUTE_INK = "#666"

# ------------------------------------------------------------------------------------------------ the examples

BULLET_BEFORE = "Responsible for preparing financial reports for the team."
BULLET_AFTER = "Built a weekly cash report for 12 stores that cut the month-end close from 6 days to 4."
CLOSE_BEFORE, CLOSE_AFTER = 6, 4

UPDATE_SUBJECT = "Your advice on modelling: an update"
UPDATE_BODY = ["Thanks again for the call last month.",
               "You said to build a model from scratch, so I built a three-statement model for a listed retailer.",
               "The DCF questions make much more sense now.",
               "I just wanted you to know your advice helped."]

REJECT_BODY = ["Thank you for letting me know, and for your time during the process.",
               "I enjoyed meeting the team, especially the conversation about [the deal you discussed].",
               "I'd be glad to stay in touch and to be considered again in the future."]

NIGHT_BEFORE = ["Route and arrival time", "Printed copies of your resume", "2 deals or news stories you can discuss",
                "2 questions for each interviewer", "Sleep, not one more technical"]
RESET = ["Write their name and one thing you discussed", "Let the last round go", "Water, a breath, next door"]
SCHEDULE = [("9:00", "Round 1"), ("9:45", "Round 2"), ("10:30", "Round 3"), ("11:15", "Round 4"), ("12:00", "Lunch")]


def words(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", s))


def checks():
    c = dict(
        bullet_before_words=words(BULLET_BEFORE), bullet_after_words=words(BULLET_AFTER),
        close_cut_days=CLOSE_BEFORE - CLOSE_AFTER, close_cut_pct=round((1 - CLOSE_AFTER / CLOSE_BEFORE) * 100, 1),
        update_lines=len(UPDATE_BODY), update_words=sum(words(s) for s in UPDATE_BODY),
        reject_sentences=len(REJECT_BODY), reject_words=sum(words(s) for s in REJECT_BODY),
        night_before_items=len(NIGHT_BEFORE), reset_steps=len(RESET), schedule_rounds=sum(r.startswith("Round") for _, r in SCHEDULE))
    assert c["bullet_before_words"] == 8 and c["bullet_after_words"] == 18, c
    assert c["close_cut_days"] == 2 and c["close_cut_pct"] == 33.3        # "a third off the close"
    assert "12" in BULLET_AFTER and "6 days to 4" in BULLET_AFTER
    assert c["update_lines"] == 4 and c["update_words"] < 50, c            # "four lines", short enough for a phone
    assert c["reject_sentences"] == 3 and c["reject_words"] < 50, c        # "three sentences"
    assert all(s.rstrip().endswith((".", "?")) for s in UPDATE_BODY + REJECT_BODY)
    assert c["night_before_items"] == 5 and c["reset_steps"] == 3 and c["schedule_rounds"] == 4
    return c


CHECKS = checks()


# ------------------------------------------------------------------------------------------------ drawing helpers

def wrap(text, width):
    return textwrap.wrap(text, width)


def email_svg(subject, lines, greeting="Hi Sam,", h_pad=0, width=52, size=30, to=None):
    """A drawn email window: title bar with three dots, To and Subject rows, the body wrapped by hand."""
    s = (_r(0, 0, 920, 64, "#F1ECE4", rx=0, sw=0) + f'<path d="M0,64 L920,64" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<circle cx="{40 + k * 34}" cy="32" r="11" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'
                   for k, c in enumerate((RED, MUSTARD, GREEN))))
    y = 116
    if to:
        s += ST(36, y, "To", 26, RED) + ST(140, y, to, 28, INK, weight=500)
        s += f'<path d="M30,{y + 20} L890,{y + 20}" stroke="#DDD" stroke-width="1.5"/>'
        y += 58
    s += ST(36, y, "Subject", 26, RED) + ST(170, y, subject, 28, INK, weight=600)
    s += f'<path d="M30,{y + 20} L890,{y + 20}" stroke="#DDD" stroke-width="1.5"/>'
    y += 70
    if greeting:
        s += ST(36, y, greeting, size, INK, weight=400)
        y += size * 1.55
    for para in lines:
        for ln in wrap(para, width):
            s += ST(36, y, ln.replace("[", "<tspan fill='%s'>[" % TEAL).replace("]", "]</tspan>"), size, INK, weight=400)
            y += size * 1.32
        y += size * .45
    return svg(920, round(y + 10 + h_pad), s)


def boxes_row(items, y=60, h=210, col="#E9F1EF", label_col=RED, arrows=True):
    """Equal boxes left to right with arrows between: [(LABEL, [lines])]."""
    n = len(items)
    gap = 50 if arrows else 30
    w = (860 - gap * (n - 1)) / n
    s = ""
    for i, (lab, lines) in enumerate(items):
        x = 30 + i * (w + gap)
        s += _r(x, y, w, h, col, rx=14, sw=3) + ST(x + w / 2, y + 50, lab, 24, label_col, "middle")
        for k, ln in enumerate(lines):
            s += ST(x + w / 2, y + 108 + k * 42, ln, 32 if len(lines) < 3 else 28, INK, "middle", 600)
        if arrows and i < n - 1:
            ax = x + w + 8
            s += (f'<path d="M{ax},{y + h / 2} L{ax + gap - 16},{y + h / 2}" stroke="{INK}" stroke-width="5"/>'
                  f'<path d="M{ax + gap - 28},{y + h / 2 - 12} L{ax + gap - 14},{y + h / 2} L{ax + gap - 28},{y + h / 2 + 12}" '
                  f'fill="none" stroke="{INK}" stroke-width="5"/>')
    return s


def timeline(items, y=150):
    """A horizontal timeline: dots on a line, label above, text below. items: [(TOP, [below lines], colour)]."""
    n = len(items)
    s = f'<path d="M60,{y} L860,{y}" stroke="{INK}" stroke-width="4"/>'
    for i, (top, below, col) in enumerate(items):
        x = 90 + i * (740 / (n - 1))
        s += f'<circle cx="{x}" cy="{y}" r="20" fill="{col}" stroke="{INK}" stroke-width="4"/>'
        s += ST(x, y - 44, top, 24, RED, "middle")
        for k, ln in enumerate(below):
            s += ST(x, y + 70 + k * 36, ln, 28, INK, "middle", 600 if k == 0 else 500)
    return s


def two_cards(left, right, h=230):
    """Two side-by-side cards: (LABEL, [lines], fill, label colour)."""
    s = ""
    for i, (lab, lines, fill, lc) in enumerate((left, right)):
        x = 30 + i * 460
        s += _r(x, 30, 400, h, fill, rx=14, sw=3) + ST(x + 200, 80, lab, 24, lc, "middle")
        for k, ln in enumerate(lines):
            s += ST(x + 200, 136 + k * 40, ln, 30, INK, "middle", 600)
    return svg(920, h + 60, s)


def checklist(items, ticked=True):
    s = ""
    for i, it in enumerate(items):
        y = 50 + i * 72
        s += _r(30, y, 44, 44, TEAL if ticked else "#fff", rx=8, sw=3)
        if ticked:
            s += f'<path d="M40,{y + 23} L50,{y + 33} L66,{y + 12}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        s += ST(100, y + 34, it, 32, INK, weight=500)
    return svg(920, 50 + len(items) * 72 + 10, s)


def board_text(MX, MY, MW, title):
    return (T(MX + 50, MY + 70, title, 34, INK, family="Sans", weight=700, extra='letter-spacing="4"')
            + f'<path d="M{MX + 50},{MY + 90} L{MX + MW - 50},{MY + 90}" stroke="{INK}" stroke-width="3"/>')


# ------------------------------------------------------------------------------------------------ deck 1: update email

def deck_update_email():
    slug = "c2-update-email"
    SET, A = cafe(hero_x=960)
    MX, MY, MW, MH = A["menu"]

    def mail(stage):
        s = _r(MX + 30, MY + 30, MW - 60, MH - 60, "#FBF7EE", rx=10, sw=4)
        if stage == "cover":
            s += T(MX + 70, MY + 100, "NEW MESSAGE", 34, INK, family="Sans", weight=700, extra='letter-spacing="3"')
            s += f'<path d="M{MX + 70},{MY + 120} L{MX + MW - 70},{MY + 120}" stroke="{INK}" stroke-width="3"/>'
            s += T(MX + 70, MY + 175, "To: Sam", 36, INK, family="Sans", weight=500)
            s += T(MX + 70, MY + 222, "(the call, a month ago)", 28, MUTE_INK, family="Sans", weight=500)
            s += T(MX + 70, MY + 290, "Subject: an update", 36, INK, family="Sans", weight=600)
            s += f'<rect x="{MX + 400}" y="{MY + 258}" width="6" height="42" fill="{RED}"/>'
        else:
            for i, (lab, sub, col) in enumerate((("CALL", "day 0", INK), ("THANKS", "day 1", INK), ("UPDATE", "weeks later", RED))):
                x = MX + 100 + i * 250
                s += f'<circle cx="{x}" cy="{MY + 200}" r="26" fill="{col if i == 2 else TEAL}" stroke="{INK}" stroke-width="4"/>'
                s += T(x, MY + 140, lab, 34, col, anchor="middle", family="Sans", weight=700)
                s += T(x, MY + 270, sub, 30, INK, anchor="middle", family="Sans", weight=500)
            s += f'<path d="M{MX + 126},{MY + 200} L{MX + 324},{MY + 200} M{MX + 376},{MY + 200} L{MX + 574},{MY + 200}" stroke="{INK}" stroke-width="4"/>'
        return s
    man = person("ue1", "modern_navy", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=8)
    think = cover_bubble(MX, MY, MW, MH, [("Too", 54, INK), ("soon?", 58, RED)], 300)
    keys = ["wall", "board", "back", "floor", "counter"]
    art = still(slug, "cover", board_layers(SET, keys, mail("cover"), man["svg"], think), [man], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("ue2", "modern_navy", 690, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, mail("stake"), man2["svg"]), [man2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "The update email")
    d.cover(art, "They helped you. Email again?", "Networking")
    stake(d, "A thank-you closes it. An update reopens it.",
          'One call makes a contact. Coming back weeks later with <span style="color:#5EC8B4">news</span> is what keeps it.', st)
    step(d, "Send it when you have news.", svg(920, 300, timeline(
        [("DAY 0", ["The call"], TEAL), ("DAY 1", ["Thank-you"], TEAL), ("WEEKS LATER", ["The update"], RED),
         ("APPS OPEN", ["The ask"], MUSTARD)])),
         "News they'll recognise: advice you took, a step forward, something that worked.", 72)
    step(d, "Four lines. Then stop.", email_svg(UPDATE_SUBJECT, UPDATE_BODY, width=50, size=29),
         "Thank them, name their advice, say what you did with it. An invented example.", 72)
    step(d, "No ask. That's the point.", two_cards(
        ("THE UPDATE", ["News", "Credit to them", "No ask"], "#E9F1EF", RED),
        ("LATER, THE ASK", ["Applications open:", "\"Who should I", "speak to?\""], "#F1ECE4", RED)),
         "An email with no ask is easy to answer. It makes the later ask feel natural.", 72)
    plain(d, "When to write again.",
          "When something real changes: an interview, an offer, applications opening. Skip the monthly \"just checking in\".",
          mistake="Ending with \"let me know if any roles open up\". It turns the update back into an ask.", size=76)
    recap(d, ["After the thank-you, go quiet until you have news.",
              "Then four lines: thanks, their advice, what you did, stop.",
              "No ask in the update.",
              "The ask comes later, when applications open."])
    cta(d, "Report back.", "Go back to the people who helped you and tell them what you did with their advice.",
        "Save this for after your next call.")
    cap = """A banker gave you 20 minutes a month ago. You sent a thank-you within 24 hours. Now what?

Most networking dies right there. The thank-you closes the loop, and nothing reopens it.

The fix is an update email, sent 3 to 6 weeks later, when you have news. 4 lines: thanks again, the advice they gave you, what you did with it, stop. "You said to build a model from scratch, so I built a 3-statement model for a retailer. The DCF questions make much more sense now."

There's no ask in it. That's why it's easy to answer, and it's what makes the real ask feel natural later, when applications open.

It's the part of investment banking networking people skip, and the one a busy VP or Associate has a reason to answer.

Save it for after your next networking call.

Send this to a friend who's networking for banking right now.

#investmentbanking #ibrecruiting #networking #financecareers"""
    alt = ("Drawn cover: a young man in a café looks unsure at a board showing a new email to Sam, 'the call, a month ago', "
           "subject 'an update', and thinks 'Too soon?'. The title asks: They helped you. Email again?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 2: resume bullet

def deck_resume_bullet():
    slug = "c2-resume-bullet"
    SET, A = deal_room(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def page(stage):
        s = _r(MX + 40, MY + 30, MW - 80, MH - 60, "#FBF7EE", rx=10, sw=4)
        if stage == "cover":
            s += T(MX + 80, MY + 95, "RESUME", 34, INK, family="Sans", weight=700, extra='letter-spacing="4"')
            for k, wdt in enumerate((560, 470, 520)):
                s += f'<rect x="{MX + 80}" y="{MY + 130 + k * 34}" width="{wdt}" height="14" rx="7" fill="#C9C2B6"/>'
            s += f'<rect x="{MX + 64}" y="{MY + 235}" width="{MW - 128}" height="64" rx="8" fill="#fff" stroke="{RED}" stroke-width="6"/>'
            s += T(MX + 84, MY + 279, "• Responsible for financial reports", 32, INK, family="Sans", weight=600)
        else:
            s += T(MX + 80, MY + 100, "BEFORE", 30, RED, family="Sans", weight=700, extra='letter-spacing="3"')
            s += T(MX + 80, MY + 150, "Responsible for reports", 38, INK, family="Sans", weight=500)
            s += T(MX + 80, MY + 240, "AFTER", 30, TEAL, family="Sans", weight=700, extra='letter-spacing="3"')
            s += T(MX + 80, MY + 290, "Built it. Close: 6 → 4 days", 38, INK, family="Sans", weight=600)
        return s
    wm = person("rb1", "modern_suit_f2", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="hold_up", head=-8, brow=.9)
    think = cover_bubble(MX, MY, MW, MH, [("Duty or", 48, INK), ("result?", 56, RED)], 330)
    keys = ["wall", "board", "chairs", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, page("cover"), wm["svg"], think), [wm], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    wm2 = person("rb2", "modern_suit_f2", 670, "point", head=-4, brow=.5)
    st = still(slug, "stake", board_layers(SET, keys, page("stake"), wm2["svg"]), [wm2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "One resume bullet")
    d.cover(art, "Resume line: duty or result?", "Resume")
    stake(d, "Duties describe the job. Results describe you.",
          'Anyone in that role had the duty. Only you got the <span style="color:#5EC8B4">result</span>, and it gives '
          'the interviewer something to ask.', st)

    notes = [("\"Responsible for\"", "a duty, not something you did"), ("No number", "no sense of scale"),
             ("No outcome", "so what changed?")]
    s = _r(30, 30, 860, 110, "#F1ECE4", rx=12, sw=3)
    for k, ln in enumerate(wrap(BULLET_BEFORE, 44)):
        s += ST(60, 78 + k * 40, ("• " if k == 0 else "  ") + ln, 30, INK, weight=500)
    for i, (a, b) in enumerate(notes):
        y = 200 + i * 62
        s += f'<circle cx="52" cy="{y - 10}" r="12" fill="{RED}"/>' + ST(80, y, a, 30, RED, weight=700) + ST(380, y, b, 30, INK, weight=500)
    step(d, "The line most people write.", svg(920, 360, s),
         "It's true, and it says nothing an interviewer can ask about.", 72)

    step(d, "Action, scale, result.", svg(920, 280, boxes_row(
        [("ACTION", ["Built"]), ("SCALE", ["12 stores,", "weekly"]), ("RESULT", ["Close:", "6 → 4 days"])])),
         "Start with a verb for what you did. Add one number for size. End with what changed.", 76)

    s = ST(30, 50, f"BEFORE: {CHECKS['bullet_before_words']} WORDS", 24, RED) + _r(30, 70, 860, 100, "#F1ECE4", rx=12, sw=3)
    for k, ln in enumerate(wrap(BULLET_BEFORE, 46)):
        s += ST(60, 116 + k * 40, ln, 30, INK, weight=500)
    s += ST(30, 230, f"AFTER: {CHECKS['bullet_after_words']} WORDS", 24, TEAL) + _r(30, 250, 860, 150, "#E9F1EF", rx=12, sw=3)
    for k, ln in enumerate(wrap(BULLET_AFTER, 46)):
        s += ST(60, 300 + k * 42, ln, 30, INK, weight=600)
    step(d, "The same line, rewritten.", svg(920, 420, s),
         "A third off the close is a result someone can ask you about. (An invented example.)", 72)
    plain(d, "Only numbers you can defend.",
          "Every number on your resume is a question waiting to happen. Know how you measured it and which part was yours.",
          mistake="Rounding up, or claiming the team's result as yours. One follow-up question and the line falls apart.",
          size=76)
    recap(d, ["Duties describe the job. Results describe you.",
              "Action, scale, result: a verb, one number, what changed.",
              "\"Responsible for\" is a duty. Rewrite it.",
              "Only write numbers you can explain."])
    cta(d, "Results, not duties.", "Every line on your resume should answer \"so what?\" before the interviewer asks it.",
        "Save this for your next resume edit.")
    cap = """"Responsible for preparing financial reports." Every resume has a line like this, and it says nothing about you.

It's a duty. Anyone in that role had it. What an interviewer can ask about is the result.

Rewrite it as action, scale, result. A verb for what you did, one number for size, what changed. Invented example: "Built a weekly cash report for 12 stores that cut the month-end close from 6 days to 4."

One rule before you add numbers: only write ones you can defend. In an investment banking interview every number on your resume is a follow-up question, so know how you measured it and which part was yours.

Save it for your next resume edit.

Send this to a friend who's fixing their resume for banking applications.

#investmentbanking #ibrecruiting #resume #financecareers"""
    alt = ("Drawn cover: a woman in a deal room holds up her hand in front of a resume on the screen with one line circled in "
           "red, 'Responsible for financial reports', thinking 'Duty or result?'. The title asks: Resume line: duty or result?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 3: superday day

def deck_superday_day():
    slug = "c2-superday-day"
    SET, A = interview_room()
    # interview_room has no board; the episode adds its own (as the set's docstring says), here on the z .5 layer at
    # the same place as the other sets' screens, so the C1 cover and stake cameras frame it the same way
    MX, MY, MW, MH = 560, 170, 800, 470
    SET = dict(SET)
    SET["board"] = (.5, _r(MX - 20, MY - 20, MW + 40, MH + 40, "#3F444F", rx=12, sw=4) + _r(MX, MY, MW, MH, "#F7F5F2", rx=6, sw=3))

    def sched(done):
        s = board_text(MX, MY, MW, "SUPERDAY")
        for i, (t, r) in enumerate(SCHEDULE):
            y = MY + 145 + i * 58
            col = TEAL if i < done else INK
            s += T(MX + 60, y, t, 36, MUTE_INK, family="Sans", weight=500) + T(MX + 210, y, r, 40, col)
            if i < done:
                s += f'<path d="M{MX + 400},{y - 14} L{MX + 418},{y + 4} L{MX + 450},{y - 30}" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linecap="round"/>'
        return s
    man = person("sd1", "modern_grey", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="shrug", head=6, brow=1)
    think = cover_bubble(MX, MY, MW, MH, [("All", 52, INK), ("day?", 58, RED)], 280)
    keys = ["wall", "board", "floor", "chairs", "table"]
    art = still(slug, "cover", board_layers(SET, keys, sched(0), man["svg"], think), [man], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("sd2", "modern_grey", 650, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, sched(3), man2["svg"]), [man2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "The superday day")
    d.cover(art, "Can you last a whole superday?", "Superday")
    stake(d, "Round four counts as much as round one.",
          'Every interviewer meets you fresh. Your <span style="color:#5EC8B4">energy and your story</span> have to hold all day.', st)
    step(d, "The night before.", checklist(NIGHT_BEFORE),
         "Decide everything you can tonight, so tomorrow is only interviews.", 80)
    step(d, "Reset between rounds.", svg(920, 300, boxes_row(
        [("1", ["Their name +", "one thing", "you discussed"]), ("2", ["Let the", "last round go"]), ("3", ["Water,", "next door"])],
        h=240)),
         "Take 60 seconds. Those notes become your thank-you notes tonight.", 80)
    heads = ""
    for i in range(4):
        x = 125 + i * 225
        heads += (f'<circle cx="{x}" cy="90" r="42" fill="#E9F1EF" stroke="{INK}" stroke-width="4"/>'
                  f'<path d="M{x - 66},190 Q{x},120 {x + 66},190 Z" fill="#E9F1EF" stroke="{INK}" stroke-width="4"/>'
                  + ST(x, 236, f"Round {i + 1}", 26, INK, "middle", 700)
                  + _r(x - 95, 262, 190, 86, "#FBF7EE", rx=10, sw=3)
                  + ST(x, 300, "Why banking?", 22, RED, "middle", 700) + ST(x, 333, "Same answer", 24, TEAL, "middle", 700))
    step(d, "One story in every room.", svg(920, 370, heads),
         "If they compare notes, your \"why banking\" and \"why us\" should match.", 76)
    plain(d, "Every conversation counts.",
          "A lunch, a coffee, the walk between rooms: you're still meeting people. Be curious, not rehearsed.",
          mistake="Letting a bad round sink the next one. The next interviewer wasn't in that room.", size=76)
    recap(d, ["Decide everything the night before.",
              "Between rounds: their name, one thing you discussed, let it go.",
              "Tell the same story in every room.",
              "A bad round ends at the door."])
    cta(d, "Fresh in every room.", "Every interviewer sees one round: theirs. Walk into each one like it's your first.",
        "Save this for the night before your superday.")
    cap = """Your superday isn't 1 interview. It's a day of them, and round 4 counts as much as round 1.

The night before, settle 5 things: the route, printed copies of your resume, 2 deals to discuss, 2 questions for each interviewer, and an early night instead of 1 more DCF question.

Between rounds, take 60 seconds. Write down the interviewer's name and 1 thing you discussed (that's tonight's thank-you note), then let the round go.

Tell the same story in every room. If the VP and the MD compare notes, your "why banking" and "why us" should match.

A bad round ends at the door. The next interviewer wasn't in it. It's the part of investment banking interview prep nobody practises.

Save it for the night before your superday.

Send this to a friend with a superday coming up.

#investmentbanking #ibrecruiting #superday #interviewtips"""
    alt = ("Drawn cover: a candidate in an interview room shrugs in front of a board with the day's schedule, rounds 1 to 4 "
           "and lunch, thinking 'All day?'. The title asks: Can you last a whole superday?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 4: rejection reply

def deck_rejection_reply():
    slug = "c2-rejection-reply"
    SET, A = vault(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def board(stage):
        if stage == "cover":
            s = board_text(MX, MY, MW, "RE: YOUR APPLICATION")
            s += T(MX + 50, MY + 160, "Thank you for your time.", 40, INK, family="Sans", weight=500)
            s += T(MX + 50, MY + 222, "Unfortunately, we won't", 40, RED, family="Sans", weight=600)
            s += T(MX + 50, MY + 274, "be moving forward...", 40, RED, family="Sans", weight=600)
        else:
            s = board_text(MX, MY, MW, "AFTER THE NO")
            for i, (lab, col) in enumerate((("The reply", RED), ("Get better", TEAL), ("Update", TEAL), ("Next cycle", INK))):
                y = MY + 150 + i * 62
                s += f'<circle cx="{MX + 80}" cy="{y - 13}" r="16" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                s += T(MX + 120, y, lab, 42, INK)
        return s
    wm = person("rr1", "lady_red", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=8)
    think = cover_bubble(MX, MY, MW, MH, [("Reply?", 58, RED)], 260)
    keys = ["wall", "board", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, board("cover"), wm["svg"], think), [wm], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    wm2 = person("rr2", "lady_red", 640, "point", head=-6, brow=.8)
    st = still(slug, "stake", board_layers(SET, keys, board("stake"), wm2["svg"]), [wm2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "Replying to a rejection")
    d.cover(art, "Rejected. Do you reply?", "After a no")
    stake(d, "This year's no isn't next year's.",
          'The people who interviewed you may meet you again next cycle. Your <span style="color:#5EC8B4">reply</span> '
          'is the last thing they read from you.', st)
    step(d, "Within a day. Three sentences.", email_svg("Re: Your application", REJECT_BODY, greeting="Hi Alex,", width=50, size=29),
         "Thanks, one specific memory, the door left open. An invented example.", 72)
    step(d, "Ask for feedback once.", two_cards(
        ("NOT THIS", ["\"Why wasn't", "I selected?\""], "#F1ECE4", RED),
        ("THIS", ["\"Is there one thing", "I could work on?\""], "#E9F1EF", TEAL), h=200),
         "A small, polite ask is easier to answer. If they don't reply, don't chase.", 76)
    step(d, "Then keep the door open.", svg(920, 300, timeline(
        [("NOW", ["The reply"], RED), ("NEXT MONTHS", ["Get better"], TEAL), ("LATER", ["An update"], TEAL),
         ("NEXT CYCLE", ["Apply again"], MUSTARD)])),
         "Come back with progress, the way you'd update any contact who helped you.", 72)
    plain(d, "What to leave out.",
          "No arguing, no asking them to change the decision, no long account of what went wrong.",
          mistake="Not replying at all. It's the one easy chance to end on a good note.", size=80)
    recap(d, ["Reply within a day.",
              "Three sentences: thanks, one specific memory, the door left open.",
              "Ask for feedback once, politely. Don't chase.",
              "Come back later with progress."])
    cta(d, "Reply to the no.", "Thanks, one specific memory, the door left open. It takes two minutes.",
        "Save this for the email you hope never comes.")
    cap = """You got the rejection email. Most people close it and never reply. Reply.

The Analyst, VP or MD who interviewed you may meet you again next cycle, and your reply is the last thing they read from you.

Keep it to 3 sentences, sent within 24 hours. Thank them for their time. Mention 1 specific conversation from the process. Say you'd be glad to stay in touch and be considered again.

You can ask for feedback once: "Is there 1 thing I could work on?" lands better than "Why wasn't I selected?" If they don't answer in 2 weeks, let it go.

Skip the arguing and the 400-word explanation. Investment banking recruiting comes round every year, and a 2-minute reply to a no is how you start the next one.

Save it for the email you hope never comes.

Send this to a friend who's waiting to hear back from a bank.

#investmentbanking #ibrecruiting #financecareers #interviewtips"""
    alt = ("Drawn cover: a woman in a bank vault looks worried at a board reading 'Re: your application. Unfortunately, we "
           "won't be moving forward', thinking 'Reply?'. The title asks: Rejected. Do you reply?")
    return d, cap, alt


BUILDERS = {"c2-update-email": deck_update_email, "c2-resume-bullet": deck_resume_bullet,
            "c2-superday-day": deck_superday_day, "c2-rejection-reply": deck_rejection_reply}


def run(slugs):
    report = {}
    for slug in slugs:
        d, cap, alt = BUILDERS[slug]()
        paths, problems = d.render()
        problems += [f"caption: {p}" for p in caption_check(cap)]
        out = DECKS / slug
        (out / "caption.txt").write_text(cap + "\n")
        (out / "alt.txt").write_text(alt + "\n")
        contact_sheet(paths, OUT / slug / "contact.jpg")
        report[slug] = dict(slides=len(paths), drawn=sorted(set(d.drawn)), problems=problems,
                            hook_chars=len(cap.split("\n")[0]))
        print(slug, json.dumps(report[slug]))
    return report


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a in BUILDERS] or list(BUILDERS)
    rep = run(args)
    path = DECKS.parent / "c2-checks.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    old.update(dict(checks=CHECKS, decks={**old.get("decks", {}), **rep}))
    path.write_text(json.dumps(old, indent=1) + "\n")
