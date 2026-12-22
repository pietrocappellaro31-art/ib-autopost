"""Superday in 40s #23, the CHOSEN edit (v5.2 §12): shorter edit of ep_20261222_A_cvr_deadline.py, then revised after
independent review. Same case, facts and visual world as the main edit's docstring (concept gate, sources, visual
world, creative distance, asset plan); check() imported from it.

History: first shorter edit 28.1 s (main 36.8 s, 23.7% shorter, both QC pass) kept for value per second (same story,
first reward and deadline both inside 9 s). Review 1 (fresh subagent, frames + transcript only): 65 / 63; fixes taken:
(1) one straight line, no rewind, and the three-milestone loop closed on screen (checklist Zeposia / Abecma /
Breyanzi, "all (but not less than all)", S-3ASR); (2) the flip to $0 inside the first 4 s and the calendar out of
the hook; (3) larger labels, a real tear (print falls with the paper), a sharper ask. 19.0 s. Review 2: 69 / 64,
rejection checks still soft on payoff, share reason and sync; one return pass: the payoff says why bankers use a
CVR (a price gap), the ask names the viewer's own superday, the flip lands on "zero", the counter reaches 36 by
"thirty-six", the stub clears before the term, the deal is named on the ticket. Final 23.1 s.

ATTENTION TIMELINE (final, measured): 0.0 $9 ticket "BMS buys Celgene, 2019", voice "A $9 right came with every
Celgene share"; 3.6 to 4.2 the $9 rolls to a red $0 ("It paid $0": first reward); 5.0 the checklist and the calendar
arrive, "three FDA approvals, all on time"; 7.3 the red wall drops (31 Dec 2020); 8.0 two teal checks ("Two made
it"); 9.1 "Breyanzi"; 10.0 the pin lands at 5 Feb 2021; 10.5 to 11.3 the red gap counts to 36 DAYS LATE; 12.0 red
cross on Breyanzi and the ticket tears ("late"); 13.1 "The term: Contingent value right."; 14.8 why: a price gap;
about 18.9 "Miss one date, it's zero." (last insight, ends about 20.1); 20.2 to 23.1 the one ask.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from kinetic.engine import cli
from kinetic.ep_20261222_A_cvr_deadline import check, TICKET, AXIS, WALL, PIN, SRC_DEAL

ROWS = [dict(name="Zeposia", sub="FDA by 31 Dec 2020", mark="check", mark_word="two"),
        dict(name="Abecma", sub="FDA by 31 Mar 2021", mark="check", mark_word="two"),
        dict(name="Breyanzi", sub="FDA by 31 Dec 2020", mark="cross", mark_word="late.")]
SRC_TERMS = "\u201call (but not less than all)\u201d: BMS Form S-3ASR, 2020"

SCRIPT = dict(
    slug="kinetic-20261222-A-cvr-deadline-short",
    series="Superday in 40s", episode=23,
    first_zoom=False,
    cover_title="Celgene's owners had a right to *$9* a share. It paid $0.",
    share_line="Send this to your superday friend.",
    beats=[
        dict(show="A $9 right came with every Celgene share. It paid *$0.*",
             visual=dict(type="deadline", ticket=dict(TICKET, source=SRC_DEAL, label="BMS buys Celgene, 2019"), value=0, value_word="zero")),
        dict(show="It needed three FDA approvals, all on time. *Two* made it.",
             visual=dict(type="deadline", axis=AXIS, sweep=True, rows=ROWS, rows_word="three", source=SRC_TERMS,
                         wall=dict(WALL, word="time,"))),
        dict(show="Breyanzi came February 5th. *36 days* late.",
             visual=dict(type="deadline", pin=dict(PIN, word="february"), gap_word="fifth.", gap_label="DAYS LATE",
                         tear_word="late.")),
        dict(show="That's a contingent value right. Buyers offer one when the two sides can't agree on price. "
                  "*Miss one date, it's zero.*",
             visual=dict(type="deadline", moral=dict(label="The term", text="Contingent value right.",
                                                     word="contingent"))),
    ],
)

if __name__ == "__main__":
    cli(SCRIPT, check)
