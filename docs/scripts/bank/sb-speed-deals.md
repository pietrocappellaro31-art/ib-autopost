# Speed round: 5 deal questions, 2 seconds each

- Slug for the daily run: sb-speed-deals
- Kind: format trial, speed-round (slot D, 15:30 ET, a Trial Reel)
- Format: #3 "Speed round: 5 questions in 30 seconds", 17 to 19 Dec 2026. Suggested: day 3 (19 Dec), the hardest set
  last (question 2 is the one that needs a shortcut).
- Family: M&A and LBO quick maths (MOIC, IRR, premium, leverage, equity cheque)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (50 to 72 words); about 27 s of voice plus five timer beats of 1.5 s
- Suggested set: as sb-speed-accounting, with deal-room props (term sheet, two buildings) behind the numbers

## Hook (frame 0)

Spoken: "Five deal questions. Two seconds each. Keep score."

On screen: `5 deal questions` / `2 seconds each` / `Keep score`

Why this hook: 8 words, a game with a score. Deal maths is what M&A and PE hopefuls practise, and a score out of 5 is
an easy comment to leave.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five deal questions. Two seconds each. Keep score. | 5 deal questions / 2 seconds each / Keep score | A big 5 spins in over a deal-room table; counter 0/5 |
| 2 | One. Buy at a hundred, sell at three hundred. MOIC? Three times. | 1. Buy $100M, sell $300M. MOIC? / 3.0x | Number 1; one stack of $100M becomes three; timer 1.5 s; 3.0x |
| 3 | Two. Double your money in five years. IRR? About fifteen percent. | 2. 2x in 5 years. IRR? / About 15% | Number 2; a coin doubles along a five-step track; timer; "about 15%" |
| 4 | Three. Stock at forty, offer at fifty. Premium? Twenty five percent. | 3. Stock $40, offer $50. Premium? / 25% | Number 3; a $40 price tag is outbid by a $50 card; timer; the $10 gap over $40 = 25% |
| 5 | Four. Debt four hundred, EBITDA one hundred. Leverage? Four times. | 4. Debt $400M, EBITDA $100M. Leverage? / 4.0x | Number 4; four $100M weights hang from one bar; timer; 4.0x |
| 6 | Five. Five hundred price, sixty percent debt. Equity? Two hundred. | 5. Price $500M, 60% debt. Equity? / $200M | Number 5; a $500M bar splits 60 / 40; timer; the $200M part lights up |
| 7 | Your score? Comment it, and follow for one every day. | How many? /5 | The counter blinks ?/5; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their score out of 5.
- Bonus comment: triple your money in five years. IRR? (About 25%: 3^(1/5) = 1.246.)

## Caption

```text
Speed round: 5 deal questions in 30 seconds. How many did you get?

1. Buy for $100M, sell for $300M. MOIC? 3.0x.

2. Double your money in 5 years. IRR? About 15%. (1.15 x 1.15 x 1.15 x 1.15 x 1.15 is just over 2.)

3. Stock trades at $40 and you offer $50. The premium? 25%, because the $10 is measured against the $40 it trades at, not the $50 you're paying.

4. Debt $400M, EBITDA $100M. Leverage? 4.0x.

5. A $500M price with 60% debt. Equity cheque? $200M.

Comment your score. Number 2 is the one to practise.

Send this to a friend who wants to work in private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #finance
```

## Bonus comment

Bonus: triple your money in 5 years. Roughly what IRR is that?

## Sources (opened 13 Dec 2026)

- CFI, "LBO Returns Attribution": equity returns in a buyout come from "EBITDA Growth", "Multiple Expansion" and "Net
  Debt Paydown" (the context for questions 1, 4 and 5).
  https://corporatefinanceinstitute.com/resources/valuation/lbo-returns-attribution
- Every amount is our example; MOIC, IRR, premium and leverage are worked in the check.

## Numbers check

`python3 docs/scripts/bank/checks/sb-speed-deals.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Five deal questions, two seconds each. Get three wrong and you're not ready.
Keep score." 76.6 STRONG; cut to 8 spoken words for the 30 seconds.
