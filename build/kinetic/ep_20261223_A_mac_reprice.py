"""Superday in 40s #24, MAIN edit: LVMH signed to buy Tiffany at $135 a share and paid $131.50. The MAC clause.

Reading taken (automatic run, Pietro not watching): one Kinetic Reel for slot A 12:30 ET, a real case first, no real
images, every frame drawn by the engine.

CONCEPT GATE (v4 §3 + v5.2 §16), five angles
A. Tiffany / LVMH, 2019 to 2021: signed at $135 a share, paid $131.50 after LVMH claimed a Material Adverse Effect.
   Stop: a famous signed deal whose price still moved. Surprise: a signature did not fix the price. Open question:
   how do you cut a price after signing? Reward: the MAC (MAE) clause, the buyer's way out until closing, and the
   seller paying $3.50 a share for "certainty of closing". Difference from the last five rows: no ticket, no tile
   field, no calendar, no blocks; a new hero (a split-flap price board) and a new lesson (signing vs closing).
   Share: the classic "what is a MAC clause?" question through a brand everyone knows. Without animation: yes, but
   the flaps landing $3.50 lower is the moment.
B. Broadcom / VMware 2022: cash or stock election with 50/50 proration. Stop: you ask for all cash, you get half.
   Weaker stranger hook (VMware less known to students), proration is niche for a superday.
C. Dell appraisal 2016: the court valued Dell above the deal price, reversed in 2017. Two court rulings to source and
   explain in 25 s; too much for one Reel.
D. Kraft Heinz / Unilever 2017: a bid withdrawn in days. Primary figures only from press; lesson (bear hug) thinner.
E. Disney / Fox 2018: a bidding war raised the price. Story long, many numbers, and "the price went up" is less
   surprising than "a signed price went down".
Chosen: A. "A viewer will send this to a friend who thinks a signed deal is done, because Tiffany shows a signed
price can still drop until closing, and that is the MAC question they will get in an M&A interview."
Unforgettable moment (an insight): the price was signed and still moved $3.50 a share; the seller paid for certainty.
Not in topics.md "Used" (no MAC, Tiffany or LVMH entry).

SOURCES (opened in this run, 23 Dec 2026; quoted exactly)
- LVMH release, 25 Nov 2019: "will acquire Tiffany for $135 per share in cash"; "Agreement and Plan of Merger, dated
  as of November 24, 2019". https://www.lvmh.com/en/publications/lvmh-reaches-agreement-with-tiffany-co-release
- LVMH release, 9 Sep 2020: "the Group LVMH will therefore not be able to complete the acquisition of Tiffany & Co."
  https://www.lvmh.com/en/publications/press-release-september-9th-2020
- LVMH release, 10 Sep 2020 (GlobeNewswire): "LVMH considers, among other things, that this period is impacted by a
  Material Adverse Effect". https://uk.finance.yahoo.com/news/lvmh-intends-file-lawsuit-delaware-110900469.html
- Tiffany 8-K Ex. 99.1, 29 Oct 2020: "Tiffany to be Acquired for $131.50 Per Share in Cash"; "settle their pending
  litigation in the Delaware Chancery Court"; Roger N. Farah, Chairman: "The Board concluded it was in the best
  interests of all of our stakeholders to achieve certainty of closing."
  https://www.sec.gov/Archives/edgar/data/98246/000119312520280456/d91099dex991.htm
- Tiffany 8-K Ex. 99.1, 7 Jan 2021: "LVMH completes the acquisition of Tiffany & Co."
  https://www.sec.gov/Archives/edgar/data/98246/000119312521004213/d301758dex991.htm
- Ours: $135 - $131.50 = $3.50 a share (labelled "GAP, OUR MATHS"). No total dollar saving is stated (no primary
  share count opened). No court ruling is claimed: the case settled.

FORMAT (v5.2 §19): surprising real-world case, as a rapid visual explanation on one object.

VISUAL WORLD (v5.2 §4, §7, §2; no real images)
- Hero object: a split-flap price board (new engine scene `board`, kinetic-2.4): a dark card panel, cream glyphs on
  graphite flap cells with a hinge line across every glyph, a header "LVMH buys Tiffany" / "per share, cash".
  Rows: SIGNED 24 NOV 2019 ($135.00), PAID AT CLOSING 7 JAN 2021 (spinning until the narrator says it), GAP (red
  cells, our maths), STATUS (SIGNED, then red MAE CLAIMED, IN COURT, teal CLOSED).
- Environment: the brand ink with its living fields; no table, no room; the board is the world.
- Camera: the engine's slow push per scene; the board stays (one continuous object, no cuts) until the term.
- Light: flat editorial; colour does the work (red only as a cell fill; teal for CLOSED).
- Graphic system: flap cells, letter-spaced labels, the real quotes redrawn as serif italic type under the board with
  their source line. Captions in a lower band (new SCRIPT `caption_y`) so the board fills the stage.
- Signature sequence: the PAID row spins from frame 0 (the open question), lands $131.50 on the narrator's number,
  the red GAP row slams −$3.50; then the STATUS row flips SIGNED → MAE CLAIMED → IN COURT → CLOSED while LVMH's and
  Tiffany's own words appear under it.
- Ending: the board fades back; one typographic message "The term: MAC clause." then the one ask.
CREATIVE DISTANCE vs the last three rows (CVR deadline, poison pill, figma3): opening (a flap board spinning, not a
ticket, a 9.2% over tiles or a $1B block), metaphor (a deal as a departures board: price and status flip), hero
objects (flap cells, no paper, tiles, ruler, bridge), sequence (spin, land, gap, status flips, quote, term), signature
(flaps landing $3.50 lower), ending (term over the dimmed board, like #23's composition: named as the deliberate
series element "The term" card, shorter). Not the chat → list → bridge → arrows → circles → lock sequence.
ASSET PLAN: board, cells, glyphs, quotes: drawn by the engine (cairo), brand fonts (build/fonts, licensed in the
rights ledger); sounds: procedural (engine sfx, new "flap" rattle); voice: Kokoro af_heart (Apache 2.0); music: War
Hearts by CloudSystem (Pixabay, IB Music Library, LICENSED_FOR_ALL_REQUIRED_PLATFORMS). No photos, logos, Tiffany
blue or trade dress; company names in plain type only.
SUBJECT RECOGNITION (text and voice removed): a price board whose price drops after a status change reads as "a deal
price that moved"; the M&A specifics live in the type. Partial pass, said so.

ATTENTION TIMELINE (planned; measured after render in the quality log)
0.0 board on screen, PAID row spinning, the hook caption starts: "LVMH signed to buy Tiffany at $135 a share."
    Open: what did it pay? Motion from frame 0 (flaps).
~2.5 SIGNED row lands $135.00 on "one hundred thirty-five". ~3.6 the narrator: "It paid $131.50."
~4.5 PAID row lands $131.50, red GAP −$3.50 (first reward). Open: how, after signing?
~7   "In 2020, LVMH said it couldn't close." STATUS flips red MAE CLAIMED on "adverse"; LVMH's quote.
~12  "They went to court." IN COURT. "Tiffany took $3.50 less a share for certainty of closing." GAP pulses,
     Farah's quote, STATUS flips teal CLOSED on "closing".
~18  "That's the MAC clause: until closing, the buyer's way out." The term card. Last insight ends.
~19.5 to end: the one ask "Send this to anyone who thinks signed means done." (about 3 s).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli

SIGNED, PAID = 135.00, 131.50            # LVMH 25 Nov 2019; Tiffany 8-K 29 Oct 2020
GAP = SIGNED - PAID                      # ours


def check():
    assert SIGNED == 135.00 and PAID == 131.50
    assert abs(GAP - 3.50) < 1e-9
    assert f"${SIGNED:.2f}" == "$135.00" and f"${PAID:.2f}" == "$131.50" and f"\u2212${GAP:.2f}" == "\u2212$3.50"


HEADER = dict(header="LVMH buys Tiffany", header_right="per share, cash")
ROWS = [dict(key="signed", label="Signed 24 Nov 2019", text="$135.00", size="big", spin=True, word="one"),
        dict(key="paid", label="Paid at closing, 7 Jan 2021", text="$???.??", size="big"),
        dict(key="gap", label="Gap, our maths", text="      ", size="mid", align="r"),
        dict(key="status", label="Status", text="SIGNED", size="small", spin=True, letters=True, spin_text="??????",
             word="signed")]
SRC_OPEN = "LVMH release 25 Nov 2019; Tiffany 8-K 29 Oct 2020"
Q_MAE = dict(text="\u201cthis period is impacted by a Material Adverse Effect\u201d", source="LVMH, 10 Sep 2020",
             word="claimed")
Q_FARAH = dict(text="\u201cto achieve certainty of closing.\u201d", source="Roger N. Farah, Tiffany chairman, 29 Oct 2020",
               word="certainty")

B_HOOK = dict(show="LVMH signed to buy Tiffany at $135 a share.",
              visual=dict(type="board", rows=ROWS, source=SRC_OPEN, **HEADER))
B_PAID = dict(show="It paid *$131.50.* How, after signing?",
              visual=dict(type="board", set=[dict(key="paid", text="$131.50", word="one"),
                                             dict(key="gap", text="\u2212$3.50", tone="red", word="fifty.", delay=.25)]))
B_MAE = dict(show="In 2020, LVMH said it couldn't close. It claimed a *material adverse effect.*",
             visual=dict(type="board", focus=["status"], quote=Q_MAE,
                         set=[dict(key="status", text="MAE CLAIMED", tone="red", word="adverse")]))
B_DEAL = dict(show="They went to court. Tiffany took $3.50 less a share for *certainty of closing.*",
              visual=dict(type="board", focus=["status", "gap"], pulse=dict(key="gap", word="three"), quote=Q_FARAH,
                          set=[dict(key="status", text="IN COURT", tone="plain", word="court."),
                               dict(key="status", text="CLOSED", tone="teal", word="closing.")]))
B_TERM = dict(show="That's the MAC clause: until closing, the buyer's *way out.*",
              visual=dict(type="board", moral=dict(label="The term", text="MAC clause: the buyer's way out.",
                                                   word="that's")))

SCRIPT = dict(
    slug="kinetic-20261223-A-mac-reprice",
    series="Superday in 40s", episode=24,
    first_zoom=False,
    caption_y=1310,
    cover_title="LVMH signed for Tiffany at *$135* a share. It paid $131.50.",
    share_line="Send this to anyone who thinks signed means done.",
    beats=[B_HOOK, B_PAID, B_MAE, B_DEAL, B_TERM],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
