# $40M of EBITDA, the seller says $50M: at 10x, what's that cost you?

- Slug for the daily run: sb-adjusted-ebitda
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A and valuation, adjusted EBITDA and add-backs
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 117 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (two piles of paper: the seller's deck and the buyer's checklist)

## Hook (frame 0)

Spoken: "The books say forty million of EBITDA. The seller says fifty. At ten times, what's that cost you?"

On screen: `Books: $40M EBITDA` / `Seller: $50M` / `At 10x: cost?`

Why this hook: two amounts in a negotiation, a person with something at stake (you, the buyer), 18 words. The
obvious answer ($10M, the gap) is wrong by ten times, which is the strike-out the standard asks for.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | The books say forty million of EBITDA. The seller says fifty. At ten times, what's that cost you? | Books: $40M EBITDA / Seller: $50M / At 10x: cost? | Across the deal-room table a seller character slides a glossy deck marked $50M over a plain ledger marked $40M; the buyer (you) looks up |
| 2 | Most people say ten million. That's the gap. That's wrong. | $10M (struck) | "$10M" written on the board, struck through in red |
| 3 | The seller adds back costs it says won't repeat: a six million lawsuit, four million of extra owner pay. | +$6M lawsuit / +$4M owner pay | Two cards flip out of the deck, each with its amount; they clip onto the $40M ledger |
| 4 | That's adjusted EBITDA: fifty million. And the price is a multiple of it. | Adjusted EBITDA: $50M | The ledger's number rolls from 40 to 50; a "x10" price tag dangles from it |
| 5 | At ten times, forty million of EBITDA is four hundred million. Fifty is five hundred. | $40M x 10 = $400M / $50M x 10 = $500M | Two towers of cash blocks rise on the table, $400M and $500M, the difference glowing |
| 6 | So the ten million of add-backs is a hundred million argument. That's why buyers check every one. | $10M x 10 = $100M | A magnifying glass passes over each card; $100M circled between the towers (the payoff) |
| 7 | Your turn: the buyer accepts the lawsuit, not the owner pay. What's the price? Comment below, and follow for a new interview question every day. | Lawsuit yes, owner pay no? | The owner-pay card gets a red X, the lawsuit card a green tick; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: accepted EBITDA 40 + 6 = $46M; at 10x the price is $460M.
- Bonus comment: at 8x, what does one $1M add-back that gets struck out take off the price? ($8M; BD Emerson's own
  example.)

## Caption

```text
Superday in 40s #N: The books say $40M of EBITDA. The seller says $50M. At 10x, what's that cost you?

Most people say $10M, the gap. That's wrong.

The seller adds back costs it says won't happen again: a $6M lawsuit and $4M of owner pay above a normal salary. That's adjusted EBITDA: $50M.

And the price is a multiple of it. At 10x, $40M of EBITDA is $400M and $50M is $500M.

So the $10M of add-backs is a $100M argument, and that's why buyers check every single one in due diligence before they sign.

(Our example: invented companies and amounts. BD Emerson: adjusted EBITDA is "the number deals price on" and "every dollar of add-back is worth a multiple of itself at close.")

Your turn: the buyer accepts the lawsuit but not the owner pay. What's the price? Tell me below.

Send this to a friend who wants to work in M&A or private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #mergersandacquisitions #ibinterview
```

## Bonus comment

Bonus: at 8x, what does one struck $1M add-back take off the price?

## Sources (opened 13 Dec 2026)

- BD Emerson, "EBITDA adjustments guide": adjusted EBITDA is "the number deals price on"; owner compensation
  normalization is the classic add-back; one-time items such as litigation settlements qualify when "the event has a
  name, a date, and no plausible sequel"; "every dollar of add-back is worth a multiple of itself at close"; "a struck
  one million dollar add-back removes eight million dollars of enterprise value" at 8x; unsupported adjustments "die
  quietly in the quality of earnings process". https://www.bdemerson.com/article/ebitda-adjustments-guide
- Companies and amounts are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-adjusted-ebitda.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 55.8 OK (weakest: length, 18 words); first draft "Your EBITDA is
forty million. The seller says fifty. ..." 48.1 WEAK (and "your EBITDA" put the viewer on the wrong side of the deal).
