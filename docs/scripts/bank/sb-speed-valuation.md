# Speed round: 5 valuation questions, 2 seconds each

- Slug for the daily run: sb-speed-valuation
- Kind: format trial, speed-round (slot D, 15:30 ET, a Trial Reel)
- Format: #3 "Speed round: 5 questions in 30 seconds", 17 to 19 Dec 2026. Suggested: day 2 (18 Dec).
- Family: valuation basics (EV bridge, EV/EBITDA, P/E, discounting, comps)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (50 to 72 words); about 27 s of voice plus five timer beats of 1.5 s
- Suggested set: as sb-speed-accounting (numbers 1 to 5, a draining timer bar, answers flash green, a slow push per
  question); a different colour for the timer so the three days don't look identical

## Hook (frame 0)

Spoken: "Five valuation questions. Two seconds each. Don't pause."

On screen: `5 valuation questions` / `2 seconds each` / `Don't pause`

Why this hook: the shortest hook in the bank (8 words), a dare ("don't pause") that also tests the format's replay
question: people who miss one tend to scrub back.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five valuation questions. Two seconds each. Don't pause. | 5 valuation questions / 2 seconds each / Don't pause | A big 5 spins in; a pause icon is crossed out; the score counter reads 0/5 |
| 2 | One. Equity eight hundred, debt three hundred, cash one hundred. EV? A billion. | 1. Equity $800M, debt $300M, cash $100M. EV? / $1B | Number 1; three blocks stack (800, +300) and one lifts off (-100); timer 1.5 s; $1B in green |
| 3 | Two. EV a billion, EBITDA one hundred. Multiple? Ten times. | 2. EV $1B, EBITDA $100M. Multiple? / 10x | Number 2; ten $100M bricks build the $1B wall; timer; 10x |
| 4 | Three. Price twenty five, EPS two. P/E? Twelve and a half. | 3. Price $25, EPS $2. P/E? / 12.5x | Number 3; a $25 tag and a $2 coin; timer; 12.5x |
| 5 | Four. One ten next year, ten percent. Today? One hundred. | 4. $110 next year at 10%. Today? / $100 | Number 4; a $110 parcel slides back along a one-year track and shrinks; timer; $100 |
| 6 | Five. Peers at eight times, EBITDA fifty. Value? Four hundred. | 5. Peers 8x, EBITDA $50M. EV? / $400M | Number 5; eight $50M blocks stack; timer; $400M |
| 7 | Your score? Comment it, and follow for one every day. | How many? /5 | The counter blinks ?/5; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their score out of 5.
- Bonus comment: in question 5 the company has $100M of debt and no cash. What's the equity worth? ($400M - $100M =
  $300M.)

## Caption

```text
Speed round: 5 valuation questions in 30 seconds. How many did you get?

1. Equity $800M, debt $300M, cash $100M. Enterprise value? $1B. You add the debt, you take off the cash.

2. EV $1B, EBITDA $100M. Multiple? 10x.

3. Price $25, earnings per share $2. P/E? 12.5x.

4. $110 a year from now, at 10%. Today? $100. ($110 / 1.10)

5. Peers trade at 8x EBITDA and yours makes $50M, so you'd put it at about $400M of enterprise value before you've even opened the model.

I'd bet question 4 is the one people miss. Comment your score out of 5, and if you got all five, there's a bonus in the comments.

Send this to a friend who's got a first round this week.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: in question 5 the company also has $100M of debt and no cash. What's the equity worth?

## Sources (opened 13 Dec 2026)

- CFI, "Price Multiples": EV = "Market Cap + Market Value of Debt - Cash and Equivalents"; EV multiples pair EV with
  "a company-wide measure such as EBITDA"; price multiples pair the share price with "a per-share measure such as
  earnings". https://corporatefinanceinstitute.com/resources/valuation/price-multiples
- CFI, "How to Ace a DCF Analysis in Your Investment Banking Interview": cash flows are discounted "back to the present
  value" (question 4). https://corporatefinanceinstitute.com/resources/careers/interviews/walk-me-through-a-dcf
- Every amount is our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-speed-valuation.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Five valuation questions, two seconds each. Don't pause the video. How many do you
get?" 73.0 STRONG; cut to 8 spoken words for the 30 seconds.
