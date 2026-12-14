# $36M of earnings at 25 times: 5 seconds, no calculator

- Slug for the daily run: sb-mm-times-25
- Kind: format trial, mental-math (slot D, 15:30 ET, a Trial Reel)
- Format: #15 "Mental math challenge", 22 to 24 Jan 2027. Suggested: day 1 (22 Jan).
- Family: mental math, multiples (x25 as x100 then divide by 4)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (60 to 95 words) plus the 5-second timer (silent ticks)
- Suggested set: A notepad on the interview desk, a big 5-second ring timer, the shortcut drawn step by step in marker; no calculator anywhere (one is crossed out in frame 0)
- Neighbours: sb-speed-valuation (17 to 19 Dec) asks five quick multiples; this is one harder product and the trick behind it.

## Hook (frame 0)

Spoken: "Thirty six million at twenty five times. You've got five seconds, no calculator."

On screen: `$36M x 25 = ?` / `5 seconds`

Why this hook: the sum and the clock in frame 0; 81.6 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Thirty six million at twenty five times. You've got five seconds, no calculator. | $36M x 25 = ? / 5 seconds | A crossed-out calculator; the sum written on the pad; the ring timer appears |
| 2 | Go. | 5, 4, 3, 2, 1 | The ring drains for 5 s with soft ticks; no voice |
| 3 | Twenty five is a hundred divided by four. | 25 = 100 / 4 | The 25 splits into 100 over 4 |
| 4 | So times a hundred: three thousand six hundred. Then divide by four: nine hundred. | 36 x 100 = 3,600 / 3,600 / 4 = 900 | 3,600 is written, then halved twice in marker: 1,800, 900 |
| 5 | Nine hundred million. Divide by four is just halving twice. | $900M | 900 circles in green; two small halving arrows beside it |
| 6 | Now you try. Forty four million at twenty five times? Comment, and follow for a new interview question every day. | $44M x 25 = ? | A fresh sum on the pad, the timer empty; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 44 x 25 = 4,400 / 4 = $1,100M ($1.1B), not answered on screen.
- Bonus comment: $36M at 75 times? (75 = 3 x 25, so 3 x 900 = $2,700M.)

## Caption

```text
Mental math: $36M of earnings at 25x. You've got 5 seconds and no calculator.

The trick: 25 is 100 divided by 4.

So multiply by 100 to get 3,600, then divide by 4, which is just halving twice: 1,800, then 900. That's $900M.

Interviewers like a quick multiple in your head, and if you've got x25 in your pocket, x75 and x250 come for free.

Your turn: $44M at 25x?

(The numbers are our example.)

Send this to the friend who still reaches for a phone to multiply.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mentalmath #finance
```

## Bonus comment

Bonus: $36M at 75x? Same trick, one extra step.

## Sources (opened 14 Dec 2026)

- Arithmetic only, checked by the script below. No outside claim is made (the line "interviewers like a quick multiple" is a framing, not a statistic).
- The figures are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-mm-times-25.py`
