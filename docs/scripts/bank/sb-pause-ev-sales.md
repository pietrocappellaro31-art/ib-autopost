# 20% EBITDA margin at 10x EBITDA: how many times sales?

- Slug for the daily run: sb-pause-ev-sales
- Kind: format trial, pause-and-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #8 "Pause and answer", 1 to 3 Jan 2027. Suggested: day 3 (3 Jan).
- Family: valuation, multiples (EV / sales = EBITDA margin x EV / EBITDA)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 82 spoken words in 7 lines (see the check's output)
- Suggested set: a revenue bar that splits into costs and an EBITDA slice; a multiplier lever
- Neighbours: New: no Reel or bank script links the sales multiple to the EBITDA multiple.

## Hook (frame 0)

Spoken: "Your company: twenty percent margin, ten times EBITDA. What's that times sales? No calculator."

On screen: `20% EBITDA margin` / `10x EBITDA` / `?x sales`

Why this hook: 'your company' and 'no calculator' put the viewer on the spot; three numbers in frame 0.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your company: twenty percent margin, ten times EBITDA. What's that times sales? No calculator. | 20% EBITDA margin / 10x EBITDA / ?x sales | A revenue bar; a 20% slice glows; a 10x lever waits beside it |
| 2 | Pause the video and answer. Three, two, one. | PAUSE / 3, 2, 1 | A big PAUSE icon; a clock ticks 3, 2, 1 with a tick sound on each number; no voice under the ticks |
| 3 | Two times sales. | 2x sales | The answer card stamps |
| 4 | Take a hundred million of sales. A twenty percent margin is twenty million of EBITDA. | $100M sales x 20% = $20M EBITDA | The bar reads $100M; the slice peels off as $20M |
| 5 | Ten times twenty million is two hundred million of enterprise value. | $20M x 10 = $200M EV | The lever pulls; the slice stacks ten times into a $200M tower |
| 6 | Two hundred over a hundred: two times. The shortcut is margin times the EBITDA multiple. | $200M / $100M = 2x / 20% x 10 = 2x | The tower stands next to the bar: twice its height |
| 7 | Thirty percent margin at eight times? Comment, and follow for a new interview question every day. | 30% margin at 8x? | New tags, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 30% margin at 8x (2.4x sales; not answered on screen).
- Bonus comment: A company trades at 3x sales and 12x EBITDA. What's its EBITDA margin? (25% (3 / 12).)

## Caption

```text
Pause and answer: your company has a 20% EBITDA margin and it's valued at 10x EBITDA. How many times sales is that?

2x.

Take $100M of sales. A 20% margin gives you $20M of EBITDA. At 10x, that's $200M of enterprise value, and $200M / $100M = 2x.

The shortcut: EV / sales = EBITDA margin x EV / EBITDA.

Why bother? Because a business with thin margins can look cheap on sales and not be cheap at all, and once you've got the shortcut you'll spot that in about a second, before anyone's opened a spreadsheet.

Your turn: a 30% margin at 8x EBITDA. Comment your sales multiple.

(The $100M of sales is our example. The shortcut works at any size.)

Send this to someone with a valuation interview this month.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: A company trades at 3x sales and 12x EBITDA. What's its EBITDA margin?

## Sources (opened 13 Dec 2026)

- Definitions only (EBITDA margin = EBITDA / sales; EV / sales and EV / EBITDA); the identity is worked in the check. Our example numbers.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pause-ev-sales.py`

Hook score (ig-reel hookscore.py, 13 Dec): 75.1 STRONG.
