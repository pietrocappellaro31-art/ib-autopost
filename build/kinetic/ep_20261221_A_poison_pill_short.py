"""Superday in 40s #22, SHORTER EDIT (v5.2 §12) of ep_20261221_A_poison_pill.py: same case, visual world, facts and
check(); words and one card cut (never speed). Cut: "That was ... new rule" (now "Twitter's filing"), "Everyone but him" (the VOID stamp carries it), "picture 100 shares",
"Now there are 185 shares" (the field and a small label carry it), "That's a poison pill" and "takeover" (now "A pill
doesn't stop a deal"), "the board" (now "it"). Docstring of the main edit applies.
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
    slug="kinetic-20261221-A-poison-pill-short",
    series="Superday in 40s", episode=22,
    first_zoom=False,
    cover_title="Musk owned *9.2%* of Twitter. Then the board drew a line.",
    share_line="Send this to your M&A friend.",
    beats=[
        dict(show="Musk owned 9.2% of Twitter. Past *15%,* everyone else could buy stock at half price.",
             visual=dict(type="stake", total=100, held=9.2, label="Musk's stake in Twitter, April 2022",
                         line=15, line_word="15%,", line_at_start=True, line_label="THE BOARD'S LINE: 15%",
                         ghost_to=15, ghost_word="past", source=SRC_13G)),
        dict(show="Twitter's filing: stock worth *twice* what you pay.",
             visual=dict(type="filing", pages=[dict(
                 header="Twitter, Inc. · Form 8-K · 15 Apr 2022",
                 quote="\u201c...having a then-current market value of twice the Exercise Price.\u201d",
                 mark="twice the Exercise Price.\u201d", mark_word="twice",
                 note="Each right: $2 of stock for $1. The buyer's rights: void.",
                 stamp="BUYER: VOID", stamp_word="pay.")])),
        dict(show="Our example: he crosses, to 15.",
             visual=dict(type="stake", total=100, held=15, held_from=9.2, held_word="crosses,", line=15,
                         line_label="15%", badge="WHAT IF? OUR EXAMPLE", label="Our example (illustrative)",
                         source="Simplified: one new share per right")),
        dict(show="The other 85 each buy one more. His 15 are now about *8%.*",
             visual=dict(type="stake", total=185, held=15, new_from=100, word="buy",
                         rows=10, badge="OUR EXAMPLE: HE SOLD NOTHING", source="100 shares became 185")),
        dict(show="A pill doesn't stop a deal. It sends the buyer to the *board.* "
                  "Ten days later, it said yes, at the same $54.20 he first offered.",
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
