"""Superday in 40s #24, SHORTER edit (v5.2 §12) of ep_20261223_A_mac_reprice.py. Same case, sources, visual world
and asset plan (see the main edit's docstring); check() and the board's rows are imported from it.

What is cut (words and scenes, never speed): the two-step hook becomes one beat ("Tiffany signed at $135 a share.
LVMH paid $131.50."), so the PAID row lands inside about 4 s instead of 6; "In 2020, LVMH said it couldn't close"
and "They went to court" (and the IN COURT flip) go; the term is said in four words ("That's the MAC clause.") so the
last insight is followed only by the ask.

ATTENTION TIMELINE (planned): 0.0 board, both price rows spinning, "Tiffany signed at $135 a share."; ~2.3 SIGNED
lands $135.00; ~3.5 PAID lands $131.50, red GAP -$3.50 (first reward); "How?" (open); ~5 "Then LVMH
claimed a material adverse effect." STATUS flips red MAE CLAIMED, LVMH's own words under the board; ~9 "Tiffany
took $3.50 less for certainty of closing." GAP pulses, Farah's words, STATUS flips teal CLOSED; ~13 "That's the
MAC clause." the term card; then the one ask (about 3 s).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli
from kinetic.ep_20261223_A_mac_reprice import check, HEADER, SRC_OPEN, Q_MAE, Q_FARAH

# Review 1 fixes (fresh subagent, 53 / 56): (1) the payoff is the real insight, said once: the MAC claim did not get
# LVMH out, it got a discount (no general claim about courts); MAE and MAC named as one term; (2) the question opens
# the film ("Why did LVMH pay $3.50 less ...?") over settled numbers, and the PAID row ROLLS down from $135.00 to
# $131.50 (the motion is the cut), no scrambled digits; (3) the twist is large and not dimmed (wider status cells,
# a pulse), and the verdict sits under the board, which stays to the end (no black frame, no "The term" card).
# Review 2 (fresh subagent, 59 / 52; still failing: static from 11 s, ending 3.4 s, house layout): one bounded return
# to the concept (case and lesson kept, both reviewers pass the subject): the payoff is now MOTION on the board, the
# status flaps NOT AN EXIT (red, on "never") then A DISCOUNT (teal, on "off"); "to walk away" said (LVMH said it
# would not complete); a shorter ask ("Send this to your M&A group chat."). The top-card + low-caption layout is the
# series grid (IG UI keeps the lower 480 px clear); a new framing is the next improvement.
ROWS_S = [dict(key="signed", label="Signed 24 Nov 2019", text="$135.00", size="big"),
          dict(key="paid", label="Paid at closing, 7 Jan 2021", text="$135.00", size="big"),
          dict(key="gap", label="Gap, our maths", text="      ", size="mid", align="r"),
          dict(key="status", label="Status", text="SIGNED", size="status", letters=True)]

SCRIPT = dict(
    slug="kinetic-20261223-A-mac-reprice-short",
    series="Superday in 40s", episode=24,
    first_zoom=False,
    caption_y=1310,
    cover_title="Why did LVMH pay *$3.50* less a share than it signed for?",
    share_line="Send this to your M&A group chat.",
    beats=[
        dict(show="Why did LVMH pay *$3.50 less* a share than it signed for?",
             visual=dict(type="board", rows=ROWS_S, source=SRC_OPEN,
                         set=[dict(key="paid", text="$131.50", word="less", roll_from=135.00, roll_t0=.25),
                              dict(key="gap", text="\u2212$3.50", tone="red", word="less", delay=.15)], **HEADER)),
        dict(show="It claimed a *material adverse effect*, a MAC, to walk away.",
             visual=dict(type="board", quote=Q_MAE, pulse=dict(key="status", word="adverse"),
                         set=[dict(key="status", text="MAE CLAIMED", tone="red", word="material")])),
        dict(show="Tiffany took the cut for *certainty of closing.*",
             visual=dict(type="board", pulse=dict(key="gap", word="cut"), quote=Q_FARAH,
                         set=[dict(key="status", text="CLOSED", tone="teal", word="closing.")])),
        dict(show="The MAC never got LVMH out. It got *$3.50 off.*",
             visual=dict(type="board", pulse=dict(key="status", word="off."),
                         set=[dict(key="status", text="NOT AN EXIT", tone="red", word="never"),
                              dict(key="status", text="A DISCOUNT", tone="teal", word="off.")],
                         moral=dict(label="LVMH's MAC claim", text="Not an exit. A discount.", word="off.", under=True))),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
