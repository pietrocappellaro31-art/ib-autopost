# 30 times earnings, or 15: which stock is actually cheaper?

- Slug for the daily run: sb-peg
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, P/E and growth (the PEG ratio)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 113 spoken words in 7 lines, about 43 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor (two price boards, A and B, and a clock wall that runs five years ahead)

## Hook (frame 0)

Spoken: "Thirty times earnings, or fifteen. Which stock is actually cheaper? Not the one you think."

On screen: `30x or 15x` / `Which is cheaper?`

Why this hook: a two-amount choice, the shape that holds viewers best on this page (the perpetuity Reel, "$2.5M today,
or $100K a year forever?", 18.4 s average watch; #14, 21.4 s), plus a "not the one you think" that makes the obvious
answer feel risky. 15 words; hookscore 76.6 STRONG, the top of this run.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Thirty times earnings, or fifteen. Which stock is actually cheaper? Not the one you think. | 30x or 15x / Which is cheaper? | A trading floor; two big tickers light up, A at 30x and B at 15x; a trader's hand hovers between two BUY buttons |
| 2 | The easy answer is fifteen. Half the price for each dollar of profit. | 15x = cheaper? (struck) | The hand slams B's button; the button greys out and the "cheaper?" tag is struck |
| 3 | But stock A's earnings grow thirty percent a year. Stock B's grow five. | A: +30% a year / B: +5% a year | Under each ticker an earnings bar starts to grow: A's fast, B's barely |
| 4 | Divide price to earnings by the growth rate. That's the PEG ratio. | PEG = P/E / growth | The formula is chalked on the board between the tickers |
| 5 | A: thirty over thirty, a PEG of one. B: fifteen over five, a PEG of three. | A: 30 / 30 = 1.0 / B: 15 / 5 = 3.0 | The numbers fill in under each ticker; A's 1.0 glows green, B's 3.0 red |
| 6 | Freeze both prices for five years. A's earnings nearly quadruple, so it's on about eight times. B's on about twelve. | In 5 years: A ~8x / B ~12x | The clock wall spins five years; A's earnings bar grows almost 4x and its P/E tag slides to 8x; B's to 12x (the payoff circled) |
| 7 | Your turn: forty times earnings, growing ten percent a year. What's the PEG? Comment below, and follow for a new interview question every day. | 40x, +10% a year / PEG? | A third ticker, C at 40x; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: PEG = 40 / 10 = 4.0. Pricier than A or B for the growth you get.
- Bonus comment: what if A's growth slows to 10% after the first year? (The PEG of 1.0 assumed 30% holds. The ratio is
  only as good as the growth forecast.)

## Caption

```text
Superday in 40s #N: 30 times earnings, or 15. Which stock is actually cheaper? Not the one you think.

Stock A trades at 30x earnings, and its earnings grow 30% a year.
Stock B trades at 15x, growing 5% a year.

On P/E alone, B looks like the bargain. Divide each P/E by its growth rate (that's the PEG ratio) and it flips.

A: 30 / 30 = 1.0
B: 15 / 5 = 3.0

Now freeze both prices for five years. A's earnings grow 1.3^5, about 3.7 times, so it ends up on roughly 8x. B's grow about 1.28 times, so it's still on roughly 12x.

There's a catch. PEG only works if the growth actually happens, and it tells you nothing about how risky either company is, so treat it as a first filter rather than the answer you'd defend in front of a VP.

Two invented stocks, by the way.

Your turn: 40 times earnings, growing 10% a year. What's the PEG? Tell me below.

Send this to a friend who buys whatever has the lowest P/E.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: A's growth drops to 10% a year after year one. Still the cheaper stock?

(Worked: after five years A's earnings grow 1.3 x 1.1^4 = about 1.90 times, so 30 / 1.90 = about 15.8x, against B's
about 11.8x. B wins. The PEG is only as good as the growth forecast.)

## Sources (opened 13 Dec 2026)

- Corporate Finance Institute, "PEG Ratio": "PEG = Share Price / Earnings per Share / Earnings per Share Growth Rate",
  growth entered as a whole number (their Fast Co: P/E 27.0x, growth 50, PEG 0.54); Fast Co "may actually be 'cheaper'"
  than Slow Co despite the higher P/E. https://corporatefinanceinstitute.com/resources/valuation/peg-ratio/
- Our numbers (30x, 15x, 30%, 5%, 40x, 10%) are invented stocks.

## Numbers check

`python3 docs/scripts/bank/checks/sb-peg.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 76.6 STRONG (weakest: length); first draft "One stock costs thirty
times earnings, the other fifteen. Which is cheaper? Not the one you think." 65.2 OK.
