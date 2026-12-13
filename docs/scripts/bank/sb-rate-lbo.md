# Rate this answer: "Walk me through an LBO." "...and the bank earns the interest."

- Slug for the daily run: sb-rate-lbo
- Kind: format trial, rate-this-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #4 "Rate this answer", 20 to 22 Dec 2026. Suggested: day 2 (21 Dec).
- Family: LBO, where the fund's return comes from (EBITDA growth, debt paydown, multiple expansion)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 45 s)
- Suggested set: as sb-rate-value-company (candidate, speech bubble, score dial, strike-through, green fix card); the
  fix card carries a small buyout diagram: a $100M company split into $60M debt and $40M fund money

## Hook (frame 0)

Spoken: "Walk me through an LBO. One line in this answer costs the offer. Score it out of ten."

On screen: `"Walk me through an LBO"` / `Score: ?/10`

Why this hook: a question PE and M&A candidates fear, a hunt ("one line") that makes viewers listen to the whole
answer, and a score to compare.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Walk me through an LBO. One line in this answer costs the offer. Score it out of ten. | "Walk me through an LBO" / Score: ?/10 | The candidate sits; the dial spins with a ? |
| 2 | The answer: a fund buys a company mostly with debt, sells it in five years, and the bank earns the interest. | (the speech bubble types the answer) | The bubble fills; a tiny fund building buys a factory, a five-year strip runs, a bank building collects coins |
| 3 | Six out of ten. The start is fine. This line lost the points: the bank earns the interest. | 6/10 / "the bank earns the interest" (struck) | The dial settles on 6; the last line of the bubble gets a red strike-through |
| 4 | Interest goes to the lenders. The question was how the fund makes money. | How does the FUND make money? | The coins at the bank fade; a spotlight moves to the fund building |
| 5 | The fix: three drivers. EBITDA growth. Debt paydown. And a higher exit multiple. | 1. EBITDA growth / 2. Debt paydown / 3. Exit multiple | The green fix card writes the three drivers one per beat |
| 6 | Buy at a hundred million with sixty of debt, repay thirty, sell at a hundred: the fund's forty becomes seventy. | $100M = $60M debt + $40M fund / repay $30M / sell $100M: $40M to $70M | A $100M bar split 60 / 40; the debt part shrinks to 30 as coins pay it down; the fund part grows to 70 |
| 7 | What would you give it? Comment your score, and follow for a new interview question every day. | Your score? /10 | The dial spins back to ?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their own score.
- Bonus comment: in line 6's deal, what's the fund's multiple on its money? ($70M / $40M = 1.75x, with no growth at
  all.)

## Caption

```text
Rate this answer: "Walk me through an LBO." The candidate says: "A fund buys a company mostly with debt, sells it in five years, and the bank earns the interest."

We gave it 6/10. The start's fine. The last line lost the points, because the interest goes to the lenders, and the question is really about how the FUND makes money.

A stronger finish names the three drivers:
1. EBITDA grows.
2. The company's cash pays the debt down, so more of the value belongs to the fund.
3. The exit multiple can be higher than the entry one.

Even with no growth at all: buy at $100M with $60M of debt and $40M of the fund's money, repay $30M of debt, sell at $100M. The fund's $40M becomes $70M.

(The candidate and the answer are invented, and so is the deal: no fees, no interest shown, the $30M repaid from the company's own cash. CFI lists the drivers of LBO equity returns as "EBITDA Growth," "Multiple Expansion" and "Net Debt Paydown.")

What would you give it out of 10?

Send this to a friend recruiting for private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #finance
```

## Bonus comment

Bonus: in that deal ($100M, $60M of debt, $30M repaid, sold at $100M), what multiple does the fund make on its money?

## Sources (opened 13 Dec 2026)

- CFI, "LBO Returns Attribution": the drivers of equity value are "EBITDA Growth", "Multiple Expansion" and "Net Debt
  Paydown". https://corporatefinanceinstitute.com/resources/valuation/lbo-returns-attribution
- The candidate, the answer, the deal and the 6/10 (our judgement, said as ours) are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-rate-lbo.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Walk me through an LBO. This answer gets one line wrong. Score it out of
ten." 54.9 OK; "Walk me through an LBO. One line in this answer costs the offer. Score it out of ten." 45.0 (length).
Chosen the second: the stake ("costs the offer") is what the format sells, 18 spoken words.
