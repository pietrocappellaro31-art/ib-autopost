"""Superday in 40s #23 (22 Dec 2026, slot A 12:30 ET): Bristol Myers Squibb / Celgene, the $9 right that paid $0.

Reading taken (Pietro not watching): one Kinetic Reel at 12:30 ET, real case first, no real images, v4 + v5.2.

CONCEPT GATE (v4, v5.2 §16). Cases and lessons of the last ten register rows are excluded: asset sale, accrued bonus,
IFRS 16 lease, goodwill (Microsoft/Nokia), cash vs profit timing, the Adobe/Figma break fee, the Twitter poison pill.

1. BMS / Celgene CVR (2019 to 2021). Stop: "$9 promised, $0 paid". Surprise: the drug WAS approved, 36 days after the
   deadline. Open question: why did a yes pay nothing? Reward: a contingent value right is a bet on a date. Different:
   no ownership field, no filing card, no deal-price twist; a calendar and a ticket. Share: a friend recruiting for
   healthcare banking gets the CVR / earnout question through a case with an exact date. Works without animation: yes
   (a ticket and a calendar with a 36-day red gap).
2. Dell's 2013 buyout and Michael Dell's rollover. Stop: "the founder bought his own company". Surprise: he kept his
   shares. Question: who paid whom? Reward: rollover equity. Different: yes. Share: LBO recruiting friend. Without
   animation: weak (a share count). Not picked: the numbers need several filings and the moral is abstract.
3. Nvidia's ten-for-one split (2024). Stop: "ten times the shares". Surprise: value unchanged. Question: who got richer?
   Reward: a split moves nothing. Share: a friend who thinks splits matter. Without animation: yes. Not picked: too
   basic for a superday, and stake/tile imagery repeats yesterday's ownership field.
4. Apple buybacks and EPS. Stop: "profit fell, EPS barely moved". Surprise: fewer shares. Reward: buybacks support
   EPS. Share: an equity research friend. Without animation: weak (two small percentages). Not picked: a mild surprise.
5. GE HealthCare spin-off, 19.9% kept. Stop: "why 19.9 and not 20?". Reward: the 80% control test for a tax-free spin.
   Share: a tax-curious friend. Without animation: medium. Not picked: the tax rule needs a primary source on Section
   355 detail we could not quote in one line.

PICKED: 1. "A viewer will send this to a friend recruiting for healthcare banking because it is the CVR question with
a real date that turned $9 a share into nothing." Unforgettable moment (an insight): the approval came, just 36 days
late, and a yes paid zero: a CVR is a bet on the date, not on the drug.

FACTS (each opened at its primary source in this run; quoted exactly):
- BMS Form 8-K, 20 Nov 2019 (sec.gov .../000114036119021048/form8k.htm): each Celgene share received "$50.00 in cash",
  "one share of BMS common stock" and one CVR, "the right to receive $9.00 in cash if a specified set of milestones is
  achieved".
- BMS statement, 1 Jan 2021 (businesswire 20210101005012) and BMS 8-K filed 4 Jan 2021 (sec.gov
  .../000114036121000023/brhc10018575_8k.htm): "Since the FDA approval of liso-cel did not occur by December 31, 2020,
  one of the three required milestones ... was not met"; the CVR Agreement "terminated automatically in accordance with
  its terms"; "the CVRs are no longer eligible for payment". Ticker shown on the stub: "(NYSE: BMY-RT)".
- FDA page: "On February 5, 2021, the Food and Drug Administration approved lisocabtagene maraleucel (Breyanzi ...)"
  for relapsed or refractory large B-cell lymphoma (a cancer therapy).
- 31 Dec 2020 to 5 Feb 2021 = 36 days (check()). No total dollar value of the CVRs is stated: not verified here.

FORMAT (v5.2 §19): surprising real-world case, told as editorial data visualisation (a calendar drawn to scale).

VISUAL WORLD (no real images: every frame is drawn by the engine)
- Hero objects: (1) the RIGHT as a paper ticket: stub "CVR / NYSE: BMY-RT", a huge "$9", the 8-K's exact terms as
  fine print, a perforation it tears along; (2) a day RULER, Nov 2020 to Mar 2021, one tick per day; a solid red
  deadline WALL on 31 Dec 2020; a teal approval PIN on 5 Feb 2021; the red GAP band that counts 1 to 36 days.
- Environment: the brand's living ink field; paper only for the ticket. Camera: locked frontal, the engine's stage
  push; scale change when the moral replaces the ticket. Light: flat editorial. Graphic system: paper ticket on ink,
  red only for the deadline and the gap, teal for the approval and the definition.
- Signature sequence: the wall drops, the pin lands past it, the red gap counts day by day to 36, the ticket tears and
  its $9 half falls away; the 8-K's words "terminated automatically" stay where the money was.
- Creative distance (last three register rows: Figma V2, Figma V3, poison pill): opening = a ticket over an empty
  calendar (not a percentage over tiles, not a $1B unit at a company); metaphor = a payment that expires on a date (not
  a share field, not a bridge or gates); hero objects = ticket + day ruler (no tiles, no filing cards, no stamps, no
  bridge); sequence = ticket, rewind, terms, wall, pin, gap count, tear, quote, moral; signature = 36 red days + the
  tear; ending = one moral line over the dimmed calendar + the one ask. Series elements: kicker, colours, fonts, ask.
- Subject recognition test (no text, no voice): a cash ticket, a calendar with a red line, a marker landing after the
  line, the ticket torn: "a payment lost to a missed deadline". It belongs to this subject.
- Asset plan: ticket, ruler, wall, pin, gap, type: drawn by build/kinetic/engine.py `deadline` scene (ours, kinetic-2.3).
  Documents shown only as quoted typography with their source. Fonts: build/fonts (brand). Voice: Kokoro af_heart
  (Apache-2.0). Music: Suspense Cinematic by Leberch (Pixabay, IB Music Library, LICENSED_FOR_ALL_REQUIRED_PLATFORMS).
  SFX: procedural, engine.

ATTENTION TIMELINE (main edit; measured times replace these after render)
0.0 to 3.5  frame 0 = the $9 ticket over an empty calendar, a cursor already walking; "had a right to $9 ... It paid
            $0. Why?" The $9 rolls to a red $0 on "zero". Open: why. Drop-off risk: names; the big number carries it.
3.5 to 9.5  rewind: $0 rolls back to $9; the 8-K terms appear in the fine print on "only". First partial answer by
            about 5 s: it was conditional ("only if three milestones came in on time"). Open: which one failed.
9.5 to 14   the red wall drops on "December": the deadline. Open: when did approval come.
14 to 18    the pin lands on "February" past the wall; the red gap counts to 36 on "thirty-six"; the ticket tears on
            "late". The climax: the mechanism (the date) is the biggest motion on screen.
18 to 21    "So the right expired": the 8-K words appear where the $9 was.
21 to end   the moral replaces the ticket: "Miss the date, it's zero." then the one ask (about 3 s).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli

SRC_DEAL = "Source: BMS Form 8-K, 20 Nov 2019"
TERMS = "\u201cthe right to receive $9.00 in cash if a specified set of milestones is achieved\u201d"
AFTER = dict(quote="\u201cterminated automatically in accordance with its terms\u201d",
             source="BMS statement, 1 Jan 2021 (8-K, 4 Jan 2021)", word="expired")
TICKET = dict(stub="CVR", stub_sub="NYSE: BMY-RT", label="Per Celgene share", value=9, source=SRC_DEAL)
AXIS = ("2020-11-01", "2021-03-01")
WALL = dict(date="2020-12-31", label="Deadline", sub="31 DEC 2020", word="december")
PIN = dict(date="2021-02-05", label="FDA approval", sub="5 FEB 2021", word="february")


def check():
    from datetime import date
    cash, cvr, shares = 50.00, 9.00, 1                 # 8-K 20 Nov 2019, per Celgene share
    assert (cash, cvr, shares) == (50.0, 9.0, 1)
    milestones = 3                                     # "one of the three required milestones"
    assert milestones == 3
    deadline, approval = date(2020, 12, 31), date(2021, 2, 5)
    late = (approval - deadline).days
    assert late == 36
    assert date(2021, 1, 1) > deadline                 # terminated 1 Jan 2021
    paid = 0.0                                         # "no longer eligible for payment"
    assert paid == 0 and cvr - paid == 9
    return True


SCRIPT = dict(
    slug="kinetic-20261222-A-cvr-deadline",
    series="Superday in 40s", episode=23,
    first_zoom=False,
    cover_title="Celgene's owners had a right to *$9* a share. It paid $0.",
    share_line="Send this to a future healthcare banker.",
    beats=[
        dict(show="Celgene's owners had a right to $9 a share. The drug got approved. It paid *$0.*",
             visual=dict(type="deadline", axis=AXIS, ticket=TICKET, value=0, value_word="zero", sweep=True)),
        dict(show="There was a deadline. Approval came *36 days* after it.",
             visual=dict(type="deadline", wall=dict(WALL, word="deadline"), pin=dict(PIN, word="approval"),
                         gap_word="thirty-six", gap_label="DAYS LATE")),
        dict(show="Bristol Myers had agreed in 2019: this *right* paid $9 only if three milestones came in on time.",
             visual=dict(type="deadline", value=9, value_word="right", terms=TERMS, terms_word="only")),
        dict(show="One: FDA approval by December 31st, 2020. It came February 5th.",
             visual=dict(type="deadline", flash=[("wall", "december"), ("pin", "february")])),
        dict(show="So the right *expired.* Worth nothing.",
             visual=dict(type="deadline", tear_word="expired", after=dict(AFTER, word="worth"))),
        dict(show="That's a contingent value right, for when buyer and seller can't agree on price. "
                  "*Miss the date, it's zero.*",
             visual=dict(type="deadline", moral=dict(label="Contingent value right", text="Miss the date, it's zero.",
                                                     word="miss"))),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
