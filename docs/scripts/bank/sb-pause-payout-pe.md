# 4% dividend yield, 40% of earnings paid out: what's the P/E?

- Slug for the daily run: sb-pause-payout-pe
- Kind: format trial, pause-and-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #8 "Pause and answer", 1 to 3 Jan 2027. Suggested: day 1 (1 Jan).
- Family: valuation, multiples (dividend yield, payout ratio, earnings yield, P/E)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 87 spoken words in 7 lines (see the check's output)
- Suggested set: a desk with a share certificate and a coin pile; the answer card flips at the reveal
- Neighbours: sb-peg and the 23 Nov P/E vs EV/EBITDA Reel use P/E; neither links it to the dividend.

## Hook (frame 0)

Spoken: "Four percent yield, forty percent paid out. Can you find the P/E without a calculator?"

On screen: `4% dividend yield` / `40% paid out` / `P` / `E = ?`

Why this hook: two numbers and a challenge with a stake ('without a calculator'); 70.9 on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Four percent yield, forty percent paid out. Can you find the P/E without a calculator? | 4% dividend yield / 40% paid out / P/E = ? | A share certificate with a coin dropping out of it; 4% and 40% tags swing in |
| 2 | Pause the video and answer. Three, two, one. | PAUSE / 3, 2, 1 | A big PAUSE icon; a clock ticks 3, 2, 1 with a tick sound on each number; no voice under the ticks |
| 3 | Ten times. | P/E = 10x | The answer card flips with a stamp (no whoosh) |
| 4 | Take a fifty dollar share. Four percent of fifty is a two dollar dividend. | $50 share x 4% = $2 dividend | A $50 certificate; two $1 coins drop out |
| 5 | That two dollars is forty percent of earnings, so earnings are five dollars a share. | $2 = 40% of earnings / EPS $5 | Five coins appear; two are the dividend, three stay in the company |
| 6 | Fifty over five is ten. The shortcut: yield over payout is the earnings yield, ten percent. | $50 / $5 = 10x / 4% / 40% = 10% | The fraction writes itself; 10% flips to 10x |
| 7 | Three percent yield, sixty percent paid out? Comment, and follow for a new interview question every day. | 3% yield, 60% paid out? | New tags swing in, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 3% yield, 60% paid out (earnings yield 5%, P/E 20; not answered on screen).
- Bonus comment: A 2% yield and a P/E of 25. What share of earnings is paid out? (50% (earnings yield 4%; 2 / 4).)

## Caption

```text
Pause and answer: a stock has a 4% dividend yield and pays out 40% of its earnings. What's the P/E?

It's 10x.

Take a $50 share. A 4% yield means a $2 dividend. If $2 is 40% of what the company earns, earnings are $5 a share, and $50 / $5 = 10.

Now the shortcut you'll actually use in the room: dividend yield divided by the payout ratio gives you the earnings yield. 4% / 40% = 10%. A 10% earnings yield is a P/E of 10.

You don't need the price. It cancels out.

Your turn. 3% yield, 60% paid out. Comment your P/E.

(Payout ratio = dividends per share / earnings per share, as CFI defines it. The $50 share's our example.)

Send this to someone who'd still open Excel for this.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: A 2% yield and a P/E of 25. What share of earnings is paid out?

## Sources (opened 13 Dec 2026)

- CFI, Dividend Payout Ratio: "DPR = Dividends Per Share / Earnings Per Share". https://corporatefinanceinstitute.com/resources/valuation/dividend-payout-ratio/
- Dividend yield = dividend / price and P/E = price / earnings are definitions; the shortcut is algebra (worked in the check). The $50 share is our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pause-payout-pe.py`

Hook score (ig-reel hookscore.py, 13 Dec): 70.9 OK.
