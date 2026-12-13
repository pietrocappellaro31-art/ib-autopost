# Sanofi pays $175 a share for Insmed: a 46% premium over which price?

- Slug for the daily run: sb-d30-insmed
- Kind: format trial, deal-in-30 (slot D, 15:30 ET, a Trial Reel)
- Format: #7 "Deal in 30 seconds", 29 to 31 Dec 2026. Suggested: day 1 (29 Dec).
- Family: M&A, a real cash deal (unaffected price, premium in dollars)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 98 spoken words in 7 lines (see the check's output)
- Suggested set: two plain towers marked SANOFI and INSMED in our type (no logos); a cheque, a share-price line with a date pin, a red LEAK marker
- Neighbours: Not the 1 Dec premium-vs-synergies Reel: this one is about which price the premium is measured from.

## Hook (frame 0)

Spoken: "Sanofi pays a forty six percent premium for Insmed. But not over yesterday's price. Do you know why?"

On screen: `$41B for Insmed` / `46% premium` / `over which price?`

Why this hook: names a real deal and a real number, then withholds the one thing a candidate must know (the reference price); 'not' and 'you' lift it on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Sanofi pays a forty six percent premium for Insmed. But not over yesterday's price. Do you know why? | $41B for Insmed / 46% premium / over which price? | Camera pushes in on the two towers; a cheque reading $41B slides from SANOFI to INSMED |
| 2 | A hundred seventy five dollars a share in cash. Forty one billion in all. | $175 a share, cash / about $41.0B | Coins stack into a $175 column; the cheque total inks in |
| 3 | Sanofi measures it from November eighteenth, the day before media reports of a possible deal. | Unaffected price: 18 Nov 2026 | A share-price line runs along a calendar; a pin drops on 18 Nov; a newspaper lands on 19 Nov |
| 4 | The unaffected price: about a hundred twenty dollars, with no deal in it. | $175 / 1.46 = about $120 | The 18 Nov dot glows at $120; the $175 offer line floats above it |
| 5 | So roughly thirteen billion of the price is premium. | About $13B of premium | The gap between the lines fills with gold and the label $13B counts up |
| 6 | Why not yesterday's? After a leak, the price can already carry part of the deal. | After the leak, the price moves | After the newspaper pin the price line kinks upward; a red LEAK tag; the gap shrinks |
| 7 | Worth thirteen billion extra? Comment, and follow for a new interview question every day. | Worth $13B extra? | The two towers side by side; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment whether the premium is worth it.
- Bonus comment: Insmed's price had already risen 10% on the rumours before the deal. Measured from that price, what premium would $175 look like? (about 33% ($120 x 1.1 = $132; 175 / 132 - 1).)

## Caption

```text
Deal in 30 seconds: Sanofi's paying $175 a share for Insmed. That's about $41.0B, all in cash.

Sanofi calls it a premium of about 46%. Over what, though? Over Insmed's unaffected close on 18 Nov 2026, the day before the media reported a possible deal.

So you work back: $175 / 1.46 = about $120. That means roughly $55 a share, about $13B in all, is premium.

Here's the interview question. Why don't you just use the last price before the announcement? Because once a deal leaks, the share price can already have part of the offer in it, and you'd be measuring the premium from a number that's partly the premium.

We'd say it like that. Short. Then give the numbers.

Sanofi says it'll pay with cash on hand and debt, and it expects to close in the first half of 2027. (Source: the companies' release of 24 Nov 2026, filed with the SEC.)

Send this to the friend who says "premium" in interviews and never says over what.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mergersandacquisitions #finance
```

## Bonus comment

Bonus: Insmed's price had already risen 10% on the rumours before the deal. Measured from that price, what premium would $175 look like?

## Sources (opened 13 Dec 2026)

- Insmed 8-K exhibit 99.1 (the joint release, 24 Nov 2026): "$175 per share in cash", "approximately $41.0 billion", a premium of about 46% over the unaffected closing price on 18 Nov 2026, the day before media reports; debt financing and cash on hand; closing expected in the first half of 2027. https://www.sec.gov/Archives/edgar/data/0001104506/000114036126045364/ef20086426_ex99-1.htm
- The $120 unaffected price and the $13B premium are our arithmetic from those two figures (both 'about').

## Numbers check

`python3 docs/scripts/bank/checks/sb-d30-insmed.py`

Hook score (ig-reel hookscore.py, 13 Dec): 59.4 OK.
