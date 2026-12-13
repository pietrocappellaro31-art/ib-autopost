# Rate this answer: "How do you value a company?" "I'd look at the P/E."

- Slug for the daily run: sb-rate-value-company
- Kind: format trial, rate-this-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #4 "Rate this answer", 20 to 22 Dec 2026. Suggested: day 1 (20 Dec), the most common question of the three.
- Family: valuation, the three methods (DCF, trading comps, precedent transactions)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 44 s)
- Suggested set: an invented candidate at a desk with a speech bubble that types out the answer as the narrator reads
  it; a score dial (0 to 10) on the wall that swings and settles; red strike-through on the weak line; the fixed
  version writes itself on a clean card in green

## Hook (frame 0)

Spoken: "How do you value a company? This candidate says P/E only. Score the answer out of ten."

On screen: `"How do you value a company?"` / `Answer: "P/E"` / `Score: ?/10`

Why this hook: the question every first round asks, a one-word answer the viewer can already judge, and a score the
viewer wants to compare with ours (the format's test: do viewers stay for the score and comment their own?).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | How do you value a company? This candidate says P/E only. Score the answer out of ten. | "How do you value a company?" / Answer: "P/E" / Score: ?/10 | The candidate sits; the dial on the wall spins with a ? on it |
| 2 | The answer: I'd look at its P/E. If it's lower than its peers, it's cheap, so it's undervalued. | (the speech bubble types the answer) | The bubble fills word by word; a small P/E chart with five peers sits beside it |
| 3 | We give it four out of ten. One method, and this line lost the points: lower P/E means cheap. | 4/10 / "lower P/E means cheap" (struck) | The dial settles on 4; that line in the bubble gets a red strike-through |
| 4 | A low P/E can mean slow growth, or a lot of debt, not a bargain. | Low P/E = slow growth? debt? | The company's bar on the P/E chart grows a heavy debt anchor and a flat growth arrow |
| 5 | The fix: three ways. A DCF. Trading comps, what similar companies trade at. And precedent deals, what buyers paid. | 1. DCF / 2. Trading comps / 3. Precedent deals | A clean green card writes the three methods one per beat, each with a tiny icon (cash flows, five peers, a handshake) |
| 6 | Then compare the ranges, and say which one you trust most, and why. | Compare the ranges | Three bars line up side by side as a football field; a hand circles one |
| 7 | What would you give it? Comment your score, and follow for a new interview question every day. | Your score? /10 | The dial spins back to ?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their own score.
- Bonus comment: two companies, both worth $1B and both on 10x EBITDA. One has no debt, the other $500M at 8%. Which
  shows the lower P/E? (The indebted one: about 11.1x against 13.3x at a 25% tax rate, no D&A; worked in the check.)

## Caption

```text
Rate this answer: "How do you value a company?" The candidate says: "I'd look at its P/E. If it's lower than its peers, it's cheap, so it's undervalued."

We gave it 4/10.

It's one method, and the line that lost the points is "lower P/E means cheap". A low P/E can mean slow growth or a lot of debt. It doesn't have to mean a bargain.

A stronger answer, in three parts:
1. A DCF: the company's future cash flows, discounted back to today.
2. Trading comps: what similar listed companies trade at.
3. Precedent deals: what buyers have paid for similar companies.

Then compare the ranges and say which one you trust most for this company, and why.

(The candidate and the answer are invented. CFI names the three main methods as "DCF analysis, comparable company analysis, and precedent transactions," and notes that two companies on the same EV/EBITDA can show very different P/Es when one "is heavily indebted.")

What would you give it out of 10?

Send this to a friend who answers everything with "P/E".

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: two companies, both worth $1B of EV on 10x EBITDA. One has no debt, the other has $500M of debt at 8%. Which one shows the lower P/E? (Tax 25%, no D&A.)

## Sources (opened 13 Dec 2026)

- CFI, "Valuation Methods": "there are three main valuation methods ... (1) DCF analysis, (2) comparable company
  analysis, and (3) precedent transactions"; precedent transactions compare the company with "other businesses that
  have recently been sold or acquired in the same industry."
  https://www.corporatefinanceinstitute.com/resources/valuation/valuation-methods/
- CFI, "Price Multiples": "Two companies might have the same EV/EBITDA multiple, but if one is heavily indebted, its
  P/E ratio could be much lower." https://corporatefinanceinstitute.com/resources/valuation/price-multiples
- The candidate and the answer are invented; the 4/10 is our judgement, said as ours.

## Numbers check

`python3 docs/scripts/bank/checks/sb-rate-value-company.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "How do you value a company? This answer says P/E only. Out of ten?" 59.8 OK;
"A candidate answers how do you value a company. We score it out of ten." 42.8. Chosen: 17 spoken words, the answer
named in the hook so the viewer judges it at once.
