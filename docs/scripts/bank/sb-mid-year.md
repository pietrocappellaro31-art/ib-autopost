# $10M next year at 10%: worth $9.09M today, or $9.53M?

- Slug for the daily run: sb-mid-year
- Kind: main, "Superday in 40s" (slot A or B)
- Family: DCF, the mid-year convention
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 111 spoken words in 7 lines, about 43 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (a wall calendar, a year of cash arriving day by day)

## Hook (frame 0)

Spoken: "Ten million next year, at ten percent. You say nine point oh nine million. Right, or wrong?"

On screen: `$10M next year, 10%` / `Worth $9.09M today?` / `Or $9.53M?`

Why this hook: a textbook answer the viewer already has in their head, then doubt about it, 17 words. The on-screen
text carries the two amounts, so the choice is visible in frame 0 while the voice keeps it short.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Ten million next year, at ten percent. You say nine point oh nine million. Right, or wrong? | $10M next year, 10% / Worth $9.09M today? / Or $9.53M? | A candidate at the deal-room table; on the wall a big calendar with one fat money bag hanging on 31 DEC; the two amounts float beside it |
| 2 | Most people divide by one point one and say nine point oh nine. That's off. | $10M / 1.1 = $9.09M (struck) | The division written on the board, then struck through in red |
| 3 | That math assumes all the cash lands on December thirty first. | All on 31 Dec? | The camera pushes in on the calendar: the single bag on 31 December, the other 364 days empty |
| 4 | But a business gets paid all year. On average, the cash arrives mid-year. | Paid all year / Average: 30 Jun | The big bag bursts into small coins that drop onto every month of the calendar; a marker pin lands on 30 June |
| 5 | So you discount for half a year, not a full one. That's the mid-year convention. | Discount 0.5 years, not 1 | A timeline bar from TODAY to 31 DEC shrinks to half its length |
| 6 | Ten over one point one, to the power of a half: nine point five three million. About five percent more. | $10M / 1.1^0.5 = $9.53M (+5%) | The new sum inked on the board; $9.53M circled; a small +5% tag swings in (the payoff) |
| 7 | Your turn: what discount period does year two get? Comment below, and follow for a new interview question every day. | Year 2: ? | The calendar flips to a second year; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: year 2 under the mid-year convention is discounted 1.5 years (year 3: 2.5, and so on).
- Bonus comment: under the convention, what's year 2's $10M worth today at 10%? (10 / 1.1^1.5 = $8.67M.)

## Caption

```text
Superday in 40s #N: $10M next year at 10%. You say it's worth $9.09M today. Right, or wrong?

Most people divide by 1.1 and stop there. That's off.

$10M / 1.1 assumes every dollar lands on December 31. But a business gets paid all year, so on average the cash arrives around mid-year.

So you discount for half a year, not a full one. That's the mid-year convention.

$10M / 1.1^0.5 = $9.53M. About 5% more than $9.09M, and in a full DCF it lifts every year's value.

One catch: it doesn't fit a business that earns most of its money in one season.

(Our example. Wall Street Prep: the discount factor is "1 / [(1 + Discount Rate) ^ (Period Number - 0.5)]" and the convention "can be improper for highly seasonal or cyclical companies.")

Your turn: what discount period does year 2 get? Tell me below.

Send this to a friend who's about to build a DCF in a case study.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #dcf #ibinterview #finance
```

## Bonus comment

Bonus: with the mid-year convention, what's year 2's $10M worth today at 10%?

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "Mid-Year Convention": cash flows treated as arriving at the middle of each year; discount factor
  "1 ÷ [(1 + Discount Rate) ^ (Period Number - 0.5)]" (the page uses a dash for the minus); year 1 uses 0.5, year 2
  uses 1.5; "can be improper for highly seasonal or cyclical companies".
  https://www.wallstreetprep.com/knowledge/mid-year-convention/
- The $10M and the 10% rate are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-mid-year.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 61.6 OK; first draft "You get ten million over the next year, at ten percent. Is it worth nine oh nine today, or nine fifty three?" 34.8 WEAK (21 words).
