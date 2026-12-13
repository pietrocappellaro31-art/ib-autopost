# $40 a share, $2 of earnings: 20 times, or actually 16?

- Slug for the daily run: sb-ltm-ntm
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, comps (trailing vs forward P/E)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 108 spoken words in 7 lines, about 41 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor (a price board, a wall calendar split LAST YEAR / NEXT YEAR, a rival's ticker across the room)
- Near neighbours: sb-calendarize (fiscal vs calendar years) and sb-pause-pe-rerate (a P/E that falls as earnings
  rise). This one is the time-period trap inside one comps table: trailing set against forward.

## Hook (frame 0)

Spoken: "You pay forty dollars for two dollars of earnings. Twenty times, or actually sixteen?"

On screen: `$40 share, $2 earnings` / `20x or 16x?`

Why this hook: two-amount choice in 14 words, aimed at "you", and the obvious answer (20x) is right too, which the
film then turns into the trap. hookscore 75.1 STRONG, the top of this run.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You pay forty dollars for two dollars of earnings. Twenty times, or actually sixteen? | $40 share, $2 earnings / 20x or 16x? | A trader slaps $40 on the counter and gets back a coin marked $2 |
| 2 | Easy: forty over two, twenty times. Done. | 40 / 2 = 20x | The trader chalks 20x and turns to leave |
| 3 | But two dollars is last year. Analysts expect two fifty next year. | Last year $2.00 / Next year $2.50 | The wall calendar flips: LAST YEAR $2.00, NEXT YEAR $2.50 |
| 4 | Forty over two is the trailing P/E: twenty times. Forty over two fifty is the forward P/E: sixteen. | Trailing 20x / Forward 16x | Two tags hang under the ticker, TRAILING 20x and FORWARD 16x |
| 5 | Both are right. The trap is mixing them. | Don't mix them | The two tags start to swap places, a hand stops them |
| 6 | A rival trades at eighteen times forward earnings. Against your twenty trailing, yours looks pricier. Like for like, sixteen against eighteen, yours is cheaper. | Rival 18x forward / You: 16x forward | The rival's board reads 18x; the trader's 20x is struck, 16x circled (the payoff) |
| 7 | Your turn: a sixty dollar stock earned three, expects four. Trailing and forward P/E? Comment below, and follow for a new interview question every day. | $60 share / earned $3, expects $4 / P/E? | A new ticker at $60; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: trailing 60 / 3 = 20x, forward 60 / 4 = 15x.
- Bonus comment: next year's earnings come in at $2.00, not $2.50. What was the "real" forward P/E? (40 / 2 = 20x: a
  forward P/E is only as good as the estimate.)

## Caption

```text
Superday in 40s #N: you pay $40 for $2 of earnings. Is that 20 times, or actually 16?

Both.

$2 is last year's earnings per share, so $40 / $2 = 20x is the trailing P/E. Analysts expect $2.50 next year, so $40 / $2.50 = 16x is the forward P/E.

The mistake is mixing them in one comps table. A rival on 18x forward earnings makes your stock look pricier if you quote its 20x trailing, when like for like it's 16x against 18x and yours is the cheaper one.

One catch: forward earnings are an estimate. Miss it and the multiple you quoted was never real.

Our stock and the rival are made up.

Your turn: a $60 stock earned $3 and expects $4. Trailing and forward P/E?

Send this to a friend who builds comps at 2am.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: next year's earnings come in at $2.00, not the $2.50 analysts expected. What was the forward P/E really?

(Worked: 40 / 2.00 = 20x. The 16x was only as good as the estimate.)

## Sources (opened 13 Dec 2026)

- Corporate Finance Institute, "Forward P/E Ratio": it "divides the current share price of a company by the estimated
  future ("forward") earnings per share"; the historical ratio uses the same formula with historical earnings; "The
  most challenging part of calculating the ratio is determining what the estimated future EPS of the company should
  be." https://corporatefinanceinstitute.com/resources/valuation/forward-pe-ratio/
- Our numbers ($40, $2.00, $2.50, 18x, $60, $3, $4) are invented stocks.

## Numbers check

`python3 docs/scripts/bank/checks/sb-ltm-ntm.py`
