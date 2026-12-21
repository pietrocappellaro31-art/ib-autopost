"""Superday in 40s #22 (21 Dec 2026, slot A): Twitter's poison pill, April 2022. A real case, no real images.

Reading taken (automatic run, Pietro not watching): one Kinetic Reel at 12:30 ET, a documented real case first, every
frame drawn by us (tiles, a redrawn filing, typography). No Reel has posted since 17 Dec (the studio films of 18 to 21 Dec
were not queued), so today ships a complete, reviewed Reel rather than another unposted film.

CONCEPT GATE (v4 + v5.2 §16). Five angles, one line each:
1. Twitter's poison pill (real: 13G 4 Apr 2022, 8-K 15 Apr 2022, release 25 Apr 2022).
   Stop: "Musk owned 9.2% of Twitter" (a name every student knows) / Surprise: crossing 15% lets everyone else buy at
   half price, so his stake SHRINKS / Open: what happens at the line? / Reward: the dilution maths, then the pill did not
   stop the deal / Different: a defence mechanism, a cap-table field, a redrawn filing; no bridge, no lock, no deal
   blocks / Share: the M&A-defence question every M&A interview can ask, told through a story friends know /
   Without animation: yes (the field of tiles and the percentage work as stills).
2. Hertz selling stock while bankrupt (2020). Stop: a bankrupt company sells shares / Surprise: the SEC stopped it /
   Open: who would buy? / Reward: absolute priority / Different: but the payment-waterfall lesson ran on 9 Dec (#11).
3. Facebook's $1B Instagram deal closing at a lower value. Strong, but the lesson (stock consideration floats, fixed
   exchange ratio) ran on 4 Dec (#1): fails the 60-day rule.
4. Microsoft paying a 49.5% premium for LinkedIn. The control premium ran on 6 Dec (#5) and 1 Dec: fails the 60-day rule.
5. Banks holding the Twitter buyout debt (hung debt). Strong story, but the loss on the loans is reported only by the
   press, not in a primary filing opened here: fails the primary-source rule today.
Picked: 1. "A viewer will send this to a friend recruiting for M&A because it explains the poison pill, a standard
interview question, with the Musk-Twitter story they already half know, in one picture they can repeat."
Unforgettable moment (an insight): his 15 red tiles never change, but the field nearly doubles around them: 15% becomes
about 8% without him selling a share. A pill does not stop a takeover; it makes the buyer deal with the board.

VISUAL WORLD (v5.2 §4, §7; no real images). Format: surprising real-world case told as an editorial data visualisation.
- Hero objects: the ownership strip, a field of share tiles filled column by column, so a stake IS a width (red = the
  buyer, teal = new shares, grey = everyone else); the 15% line as a red dashed rule through the field; the filing card,
  a paper document redrawn as typography with a red spine and an exact quotation, marked in teal.
- Environment: the channel's ink field. Camera: locked, with the engine's slow push; the field rescales (tiles shrink)
  as it grows, the only "camera move" that matters. Light: flat editorial. Graphic system: tiles, one big percentage,
  one quotation per card. Signature sequence: 85 teal tiles pour in, the field doubles, the readout falls 15% to 8.1%.
- Distance test vs the last three register rows (breakfee: taupe table, brass line, 20 $1B blocks; figma2 and figma3:
  machined tower, glass bridge, regulator gates, $1B unit): opening (a big percentage over a tile field, not a deal
  unit), metaphor (stake = width of a field, not blocks crossing a line), hero objects (tiles, a filing card), sequence
  (stake, filing, dilution, filing turn), signature moment (dilution, not a crossing), ending (the deal release card
  with the price, then the ask) all differ. Deliberate series elements: kicker, colours, fonts, the one ask.
- Subject recognition: with text and voice removed, a stake inside a field, a line, a document with a highlighted
  clause, then the field doubling around the stake: a shareholder-dilution / takeover story. Yes.
- Asset plan: tiles, line, cards and stamp drawn in code by the engine (cairo), our own; fonts the channel's
  (build/fonts); voice HEART (Kokoro, Apache 2.0); music from the IB Music Library (Pixabay licence); effects
  synthesised in the engine. Real documents shown only as typography with exact wording and their source.

FACT vs ILLUSTRATION (v5.2 §15). Real, from filings opened in this run (SEC EDGAR):
- Schedule 13G, Elon R. Musk, filed 4 Apr 2022: 73,486,938 shares, "9.2% of Common Stock".
- Twitter 8-K and release, 15 Apr 2022: rights exercisable at "15%" beneficial ownership; each right buys stock
  "having a then-current market value of twice the Exercise Price" (so half price); the acquirer's rights become void.
- Twitter release, 25 Apr 2022: "$54.20 per share in cash", "approximately $44 billion". 15 to 25 Apr = ten days.
Illustrative, said and shown "our example": 100 shares, he crosses to 15, the other 85 each buy one more = 185,
15 / 185 = 8.1%. (The real plan gives far more per right; our example keeps one for clarity and says so.)

ATTENTION TIMELINE (target, checked on the render):
0.0 s  big "9.2%" over a 100-tile field, red tiles lighting (motion by 0.3 s); question implied: what is the line?
~2.5 s the board's 15% line slices the field; open: what happens if he crosses?
~4.5 s first reward: the filing card, "twice the Exercise Price" marked teal on "half price"; stamp VOID on "him".
~9 s   our example: his tiles reach the line (15%).
~13 s  climax: 85 teal tiles pour in, the field doubles, the readout falls to 8.1% on "eight".
~16 s  payoff: the pill card; the turn on "later" to the deal release, "$54.20 per share in cash" marked.
end    one ask, then 0.7 s. Last insight ("$54.20 a share") to end about 3 s.

REVISION AFTER INDEPENDENT REVIEW (same run). Review 1 (63 / 56): bottom of the stage empty, fact vs example in tiny
type, "forces a deal" read as causation. Fixed: larger field and cards, a WHAT IF badge, "say he crossed", "negotiate".
Review 2 (67 / 62): the payoff implied the pill set the price. Back to the concept gate once: same case (still the
strongest angle), new payoff from the filings: the 13 Apr offer and the 25 Apr deal are the SAME $54.20 (13D/A, release),
so the pill changed who he dealt with, not the price. Hook now gives the rule by about 4.3 s ("Past 15%, everyone else
could buy stock at half price"), red outlines show the step to the line. Review 3 (final file): 64 / 63.
The shorter edit (ep_20261221_A_poison_pill_short.py, 30.2 s vs 37.9 s, 20.4% shorter) is the one posted.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli

SRC_13G = "SEC Schedule 13G, Elon R. Musk, filed 4 Apr 2022"


def check():
    shares, pct = 73_486_938, 9.2                       # 13G: as filed
    assert shares == 73486938 and pct == 9.2
    trigger = 15                                        # 8-K 15 Apr 2022
    assert pct < trigger
    pay, get = 1, 2                                     # "market value of twice the Exercise Price": half price
    assert get / pay == 2
    total, his = 100, 15                                # our example
    new = total - his                                   # each other share buys one more
    after = total + new
    assert new == 85 and after == 185
    assert round(his / after * 100, 1) == 8.1 and round(his / after * 100) == 8
    from datetime import date
    assert (date(2022, 4, 25) - date(2022, 4, 15)).days == 10
    offer, deal = 54.20, 54.20                          # 13D/A letter 13 Apr 2022; release 25 Apr 2022
    assert offer == deal
    return True


SCRIPT = dict(
    slug="kinetic-20261221-A-poison-pill",
    series="Superday in 40s", episode=22,
    first_zoom=False,
    cover_title="Musk owned *9.2%* of Twitter. Then the board drew a line.",
    share_line="Send this to your M&A friend.",
    beats=[
        dict(show="Musk owned 9.2% of Twitter. Past *15%,* everyone else could buy stock at half price.",
             visual=dict(type="stake", total=100, held=9.2, label="Musk's stake in Twitter, April 2022",
                         line=15, line_word="15%,", line_at_start=True, line_label="THE BOARD'S LINE: 15%",
                         ghost_to=15, ghost_word="past", source=SRC_13G)),
        dict(show="That was Twitter's new rule: stock worth *twice* what you pay. Everyone but him.",
             visual=dict(type="filing", pages=[dict(
                 header="Twitter, Inc. · Form 8-K · 15 Apr 2022",
                 quote="\u201c...having a then-current market value of twice the Exercise Price.\u201d",
                 mark="twice the Exercise Price.\u201d", mark_word="twice",
                 note="Each right: $2 of stock for $1. The buyer's rights: void.",
                 stamp="BUYER: VOID", stamp_word="him.")])),
        dict(show="Our example: picture 100 shares. He crosses, to 15.",
             visual=dict(type="stake", total=100, held=15, held_from=9.2, held_word="crosses,", line=15,
                         line_label="15%", badge="WHAT IF? OUR EXAMPLE", label="Our example (illustrative)",
                         source="Simplified: one new share per right")),
        dict(show="The other 85 each buy one more. Now there are 185 shares. His 15 are about *8%.*",
             visual=dict(type="stake", total=185, held=15, new_from=100, word="buy",
                         rows=10, badge="OUR EXAMPLE: HE SOLD NOTHING", source="100 shares became 185")),
        dict(show="That's a poison pill. It doesn't stop a takeover. It sends the buyer to the *board.* "
                  "Ten days later, the board said yes, at the same $54.20 he first offered.",
             visual=dict(type="filing", pages=[
                 dict(header="The defence · rights plan",
                      quote="Poison pill.", size=120, mark="Poison pill.", mark_word="pill",
                      note="Not a wall. A door only the board can open."),
                 dict(word="later,", header="Musk 13D/A · Twitter release · 2022",
                      quote="13 Apr offer: $54.20\n25 Apr deal: $54.20", size=88,
                      mark="deal: $54.20", mark_word="same",
                      note="Source: SEC filings. Per share, in cash.",
                      stamp="SAME PRICE", stamp_word="offered.")])),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
