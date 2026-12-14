# You need $30M after a 25% tax: how much before tax? 5 seconds

- Slug for the daily run: sb-mm-gross-up
- Kind: format trial, mental-math (slot D, 15:30 ET, a Trial Reel)
- Format: #15 "Mental math challenge", 22 to 24 Jan 2027. Suggested: day 3 (24 Jan).
- Family: mental math, tax gross-up (divide by 1 - t: add a third at 25%)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (60 to 95 words) plus the 5-second timer
- Suggested set: As the other two days (pad, ring timer, marker); a tax "bite" taken out of a stack of bills
- Neighbours: Tax appears in many Reels, but none asks the reverse (pre-tax from after-tax). The wrong answer (30 x 1.25 = 37.5) is the hook's trap.

## Hook (frame 0)

Spoken: "You need thirty million after a twenty five percent tax. How much before? Five seconds."

On screen: `$30M after 25% tax` / `Before tax = ?`

Why this hook: the reverse question trips people (they add 25%); 69.4 OK on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You need thirty million after a twenty five percent tax. How much before? Five seconds. | $30M after 25% tax / Before tax = ? | A stack labelled $30M, a tax bite drawn above it; the ring timer appears |
| 2 | Go. | 5, 4, 3, 2, 1 | The ring drains for 5 s with soft ticks; no voice |
| 3 | Thirty seven and a half? That's thirty plus a quarter. But tax takes a quarter of the bigger number. | 37.5? Struck out | 37.5 is written and struck through in red |
| 4 | You keep three quarters. So divide by three quarters: add a third. | Keep 3/4: 30 / 0.75 / = 30 + 1/3 of 30 | The stack is split in thirds: 10, 10, 10, and one more 10 lands on top |
| 5 | Thirty plus ten: forty million. Check it: a quarter of forty is ten, forty minus ten is thirty. | $40M / 40 - 10 = 30 | 40 circles in green; the tax bite takes exactly 10 back off |
| 6 | Now you need sixty million after a forty percent tax. Before tax? Comment, and follow for a new interview question every day. | $60M after 40%? | A fresh stack, the timer empty; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: keep 60%, so 60 / 0.6 = $100M (check: 40% of 100 is 40, 100 - 40 = 60). Not answered on screen.
- Bonus comment: $30M after a 20% tax? (Keep 4/5, add a quarter: 30 + 7.5 = $37.5M. Here 37.5 is right.)

## Caption

```text
Mental math: you need $30M after a 25% tax. How much do you need before tax? 5 seconds.

The trap is $37.5M. It feels right because you've added 25% back on, but the tax was a quarter of the bigger, pre-tax number, not a quarter of the 30 you're left with, so adding a quarter of 30 comes up short.

You keep 3/4, so divide by 0.75. In your head, that's adding a third: 30 + 10 = $40M.

Check: 25% of 40 is 10, and 40 - 10 = 30.

The same move shows up whenever you work backwards from an after-tax number to the profit a business needs before tax.

Your turn: $60M after a 40% tax?

(Our example numbers; a flat tax rate.)

Send this to someone who adds 25% and calls it a day.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mentalmath #finance
```

## Bonus comment

Bonus: $30M after a 20% tax. And this time, is 37.5 right?

## Sources (opened 14 Dec 2026)

- Arithmetic only, checked by the script below.
- The figures and the flat tax rate are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-mm-gross-up.py`
