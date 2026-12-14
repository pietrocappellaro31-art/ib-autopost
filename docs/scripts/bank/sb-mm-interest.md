# $480M of debt at 12%: your interest bill in 5 seconds

- Slug for the daily run: sb-mm-interest
- Kind: format trial, mental-math (slot D, 15:30 ET, a Trial Reel)
- Format: #15 "Mental math challenge", 22 to 24 Jan 2027. Suggested: day 2 (23 Jan).
- Family: mental math, percentages (10% plus 1% doubled)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (60 to 95 words) plus the 5-second timer
- Suggested set: As sb-mm-times-25 (pad, ring timer, marker), a loan agreement on the desk with "$480M at 12%"; a different timer colour so the days don't look identical
- Neighbours: The 13 Nov PIK Reel compounded 10% interest; this is one year's simple interest and the shortcut for any percentage.

## Hook (frame 0)

Spoken: "Four hundred eighty million of debt at twelve percent. Your interest bill? Five seconds, no calculator."

On screen: `$480M at 12%` / `Interest = ?` / `5 seconds`

Why this hook: a real-looking bill and the clock; 67.3 OK on hookscore (16 words, its weakest check is length; the "five seconds" promise is the format's, so it stays).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Four hundred eighty million of debt at twelve percent. Your interest bill? Five seconds, no calculator. | $480M at 12% / Interest = ? / 5 seconds | A loan agreement slides onto the desk; the ring timer appears |
| 2 | Go. | 5, 4, 3, 2, 1 | The ring drains for 5 s with soft ticks; no voice |
| 3 | Break twelve into ten plus two. | 12% = 10% + 2% | The 12 splits into a 10 and a 2 |
| 4 | Ten percent: move the decimal. Forty eight. | 10% = 48 | 480 loses its last zero: 48 |
| 5 | One percent is four point eight, so two percent is nine point six. | 1% = 4.8 / 2% = 9.6 | 4.8 doubles to 9.6 |
| 6 | Forty eight plus nine point six: fifty seven point six million a year. | 48 + 9.6 = $57.6M | The two piles join; $57.6M circles in green |
| 7 | Now fifteen percent on the same debt? Comment, and follow for a new interview question every day. | 15%? | A fresh line on the pad, the timer empty; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 15% = 10% + 5% = 48 + 24 = $72M a year, not answered on screen.
- Bonus comment: $360M at 8%? (10% = 36, 1% = 3.6, so 8% = 36 - 7.2 = $28.8M, or 8 x 3.6.)

## Caption

```text
Mental math: $480M of debt at 12%. What's the interest bill for a year? 5 seconds.

Split 12% into 10% + 2%.

10% of 480 is 48: just move the decimal. 1% is 4.8, so 2% is 9.6.

48 + 9.6 = $57.6M a year.

Every percentage breaks into 10%, 5% and 1% pieces, and it's the fastest way to sanity check an interest line in a paper LBO without opening a spreadsheet.

Your turn: same debt at 15%?

(Simple yearly interest on our example numbers.)

Send this to someone who has a paper LBO coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mentalmath #finance
```

## Bonus comment

Bonus: $360M at 8%? Two ways to get there.

## Sources (opened 14 Dec 2026)

- Arithmetic only, checked by the script below.
- The figures are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-mm-interest.py`
