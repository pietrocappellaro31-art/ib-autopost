# $40 to $60 a share from three methods: what does the banker show?

- Slug for the daily run: sb-wb-football-field
- Kind: format trial, whiteboard (slot D, 15:30 ET, a Trial Reel)
- Format: #10 "Whiteboard drawing", 7 to 9 Jan 2027. Suggested: day 2 (8 Jan).
- Family: valuation, the football field (comps, precedents, DCF)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 106 spoken words in 7 lines (see the check's output)
- Suggested set: Whiteboard, a hand with a marker draws it as it is said; a whiteboard; a horizontal axis $35 to $65; three bars drawn one by one; the overlap shaded in one colour
- Neighbours: The 6 Dec #5 Reel explained why precedents sit above comps; this draws how all three are read together.

## Hook (frame 0)

Spoken: "Forty to sixty dollars a share, from three methods. You can't just pick one. What do you show?"

On screen: `$40 to $60 a share` / `3 methods`

Why this hook: a range in frame 0 and 'you can't just pick one', the stake of a real pitch-book choice.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Forty to sixty dollars a share, from three methods. You can't just pick one. What do you show? | $40 to $60 a share / 3 methods | '$40 to $60' written big; three blank rows labelled 1, 2, 3 |
| 2 | Draw the football field: one bar per method, value along the bottom. | Football field | An axis from $35 to $65; tick marks; marker squeak |
| 3 | Trading comps, what similar shares trade at: forty to fifty dollars. | Comps $40 to $50 | Bar 1 drawn from 40 to 50 |
| 4 | Precedent transactions, what buyers paid for similar companies: forty eight to sixty. | Precedents $48 to $60 | Bar 2 drawn from 48 to 60 |
| 5 | A DCF, the future cash flows discounted: forty five to fifty eight. | DCF $45 to $58 | Bar 3 drawn from 45 to 58 |
| 6 | No single bar is the answer. You show the whole range, and where the bars overlap: forty eight to fifty. | All three overlap: $48 to $50 | A vertical band shaded from 48 to 50 across all three bars |
| 7 | A buyer offers fifty five dollars. Too low, fair, or rich? Comment, and follow for a new interview question every day. | Offer: $55? | A dashed line at 55, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: an offer at $55 (inside the precedents and DCF bars, above comps; viewers judge it).
- Bonus comment: Add a fourth bar, an LBO, at $42 to $49. Where do all four overlap now? ($48 to $49.)

## Caption

```text
Whiteboard: one company, three methods, values from $40 to $60 a share. Which number do you show?

All of them. That's the football field.

Trading comps: $40 to $50. Precedent transactions: $48 to $60. DCF: $45 to $58.

You draw one bar per method on the same axis. No bar is "the" answer. The chart shows you the range and where the methods agree, and here all three overlap from $48 to $50.

CFI says it's "commonly used in investment banking", in pitch books and research.

So a buyer offers $55. Is that too low, fair or rich? We'd love to see your call in the comments.

(The three ranges are our example.)

Send this to a friend making their first pitch book.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: Add a fourth bar, an LBO, at $42 to $49. Where do all four overlap now?

## Sources (opened 13 Dec 2026)

- CFI, Football Field Chart: used "to visually show what the range of values is for a business"; bars built from comps, precedent transactions and DCF; "commonly used in investment banking" in pitch books and equity research. https://corporatefinanceinstitute.com/resources/valuation/football-field-chart/
- The ranges are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wb-football-field.py`

Hook score (ig-reel hookscore.py, 13 Dec): 55.8 OK.
