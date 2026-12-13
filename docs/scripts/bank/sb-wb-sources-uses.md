# A $1B buyout: how much does the fund actually put in?

- Slug for the daily run: sb-wb-sources-uses
- Kind: format trial, whiteboard (slot D, 15:30 ET, a Trial Reel)
- Format: #10 "Whiteboard drawing", 7 to 9 Jan 2027. Suggested: day 1 (7 Jan).
- Family: LBO, sources and uses
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 114 spoken words in 7 lines (see the check's output)
- Suggested set: Whiteboard, a hand with a marker draws it as it is said; a whiteboard; a T-table drawn live (SOURCES left, USES right); one colour (green) for the fund's equity
- Neighbours: sb-irr-moic and the 5 Dec #4 Reel price a buyout; this draws where the money comes from and goes.

## Hook (frame 0)

Spoken: "A one billion dollar buyout. Do you know how much the fund actually puts in? Not a billion."

On screen: `$1B buyout` / `Fund puts in: ?`

Why this hook: a big round number and the obvious wrong answer ruled out ('not a billion').

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A one billion dollar buyout. Do you know how much the fund actually puts in? Not a billion. | $1B buyout / Fund puts in: ? | '$1B BUYOUT' in big letters; a question mark under 'FUND' |
| 2 | Draw a line down the board. On the right, uses: where the money goes. | USES = where it goes | A vertical line; 'USES' on the right; marker squeak |
| 3 | Eight hundred million to buy the shares. Two hundred million to repay the old debt. Twenty million in fees. | Shares $800M / Old debt $200M / Fees $20M | Three lines written under USES as they are said |
| 4 | Total uses: a billion and twenty million. | Total uses $1,020M | A sum line; $1,020M circled |
| 5 | On the left, sources: where the money comes from. Six hundred million of new loans. | SOURCES: new debt $600M | 'SOURCES' on the left; 'New debt $600M' |
| 6 | Both sides must match, so the fund's equity is the plug: four hundred twenty million. | Fund equity = $1,020M - $600M = $420M | An = sign across the line; 'Fund equity $420M' in green |
| 7 | Less than half the price. Borrow seven hundred instead, and what does the fund put in? Comment, and follow for a new interview question every day. | Borrow $700M? | The 600 is crossed and 700 written, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: borrow $700M instead ($320M; not answered on screen).
- Bonus comment: Fees rise to 3% of the $1B. Fund equity with $600M of debt? ($430M.)

## Caption

```text
Whiteboard: a $1B buyout, and the fund puts in $420M. Not $1B.

Draw a T. Uses go on one side, sources on the other.

Where the money goes: $800M to buy the shares, $200M to repay the target's old debt, $20M of fees. That's $1,020M.

Where it comes from: $600M of new debt. Then the fund.

Sources have to equal uses, so the fund's equity is whatever's left: $1,020M - $600M = $420M. When an interviewer says "the sponsor plugs the gap", that's all they mean.

You'll get this in almost any PE interview. Draw it before you talk.

Your turn: borrow $700M instead. What does the fund put in?

(Figures are our example, with fees at 2% of the $1B, the level Wall Street Prep uses in its own example.)

Send this to a friend with a private equity interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #lbo
```

## Bonus comment

Bonus: Fees rise to 3% of the $1B. Fund equity with $600M of debt?

## Sources (opened 13 Dec 2026)

- Wall Street Prep, Sources and Uses Table: the sources side "must be equal to the uses side"; uses include the purchase price and transaction fees (about 2% of enterprise value in its example); debt is the main source and the investor "usually has the role of 'plugging' (i.e. with equity) the remaining gap". https://www.wallstreetprep.com/knowledge/sources-and-uses-table/
- Repaying the target's existing debt as a use is our example's choice; all figures are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wb-sources-uses.py`

Hook score (ig-reel hookscore.py, 13 Dec): 59.4 OK.
