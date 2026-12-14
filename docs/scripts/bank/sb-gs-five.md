# Glossary sprint: 5 deal words in 20 seconds (accretion, NWC, WACC, EBITDA, IRR)

- Slug for the daily run: sb-gs-five
- Kind: format trial, glossary-sprint (slot D, 15:30 ET, a Trial Reel)
- Format: #23 "Glossary sprint", 15 to 17 Feb 2027. Suggested: day 1 (15 Feb), the brief's own five terms first.
- Family: basics (M&A, accounting, valuation, LBO terms)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (50 to 80 words): the five terms take about 18 s, the whole Reel about 28 s
- Suggested set: type-led, as the brief says: each term slams into the centre, its one-line meaning types underneath, a 20-second progress bar runs along the top and a counter goes 1/5 to 5/5; one small drawn icon per term (an EPS arrow up, a balance sheet's top half, a discount gate, an income statement cut above interest, a stopwatch on a return dial)
- Neighbours: sb-speed-* (speed round) are quiz cousins; this one defines, it doesn't test. The test is the brief's: do beginners share basics more than advanced questions?

## Hook (frame 0)

Spoken: "Five deal words in twenty seconds. Miss one and you're not ready."

On screen: `5 terms` / `20 seconds` / `Miss 1?`

Why this hook: a clear count and clock, and a mild stake. Hookscore 83.0 STRONG (14 Dec), up from 50.6 for "Five deal words in twenty seconds. Ready?"; 12 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five deal words in twenty seconds. Miss one and you're not ready. | 5 terms / 20 seconds / Miss 1? | The progress bar appears empty; the counter reads 0/5 |
| 2 | Accretion: the deal lifts the buyer's earnings per share. | ACCRETION / The deal lifts the buyer's EPS | Term slams in; an EPS arrow ticks up; counter 1/5 |
| 3 | Net working capital: current assets minus current liabilities. | NET WORKING CAPITAL / Current assets - current liabilities | A balance sheet's top half; two short bars subtract; 2/5 |
| 4 | WACC: the rate you discount a company's future cash flows at. | WACC / The rate for discounting future cash flows | Coins from the future pass a toll gate; 3/5 |
| 5 | EBITDA: earnings before interest, taxes, depreciation and amortization. | EBITDA / Earnings before interest, taxes, D&A | An income statement cut with scissors above interest; 4/5 |
| 6 | IRR: the discount rate that makes a deal's net present value zero. | IRR / The rate that makes NPV = 0 | A dial turns until an NPV needle sits on 0; 5/5 |
| 7 | Which one trips you up? Comment, and follow for a new interview question every day. | Which one trips you up? | The five terms stack in a column; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: which one trips you up?
- Bonus comment: the opposite of accretion, in one word? (Dilution: the deal lowers the buyer's EPS.)

## Caption

```text
Glossary sprint: 5 deal words in 20 seconds.

Accretion: the deal lifts the buyer's earnings per share (EPS after the deal is higher than before it). Lower? Dilution.
Net working capital: current assets minus current liabilities. In a model you'll often see it with cash and debt taken out, so the number only tracks what the business ties up in running itself day to day.
WACC: the rate you discount a company's future cash flows at. 60% equity costing 10% and 40% debt costing 5% after tax gives you 8%.
EBITDA: earnings before interest, taxes, depreciation and amortization. Easy one.
IRR: the discount rate that makes a deal's net present value zero. Double your money in 5 years? About 15% a year.

Which one trips you up? Be honest. Really. It's usually the one you've been nodding along to in class for months without ever being asked to say it out loud.

Sources: CFI (accretion and dilution; net working capital; IRR), Wall Street Prep (WACC).

Send this to a friend starting interview prep.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #finance #ibinterview #financeterms
```

## Bonus comment

Bonus: the opposite of accretion, in one word, and what it means?

## Sources (opened 14 Dec 2026)

- CFI, Accretion / Dilution: "An accretive acquisition or merger is one where the pro forma (post-deal) Earnings per Share is greater than" the acquirer's EPS before the deal; dilutive when it is less. https://corporatefinanceinstitute.com/resources/valuation/accretion-dilution/
- CFI, Net Working Capital: "Net Working Capital = Current Assets - Current Liabilities"; a narrower version excludes cash and debt. https://corporatefinanceinstitute.com/resources/knowledge/finance/what-is-net-working-capital
- Wall Street Prep, WACC: "The WACC is the rate at which a company's future cash flows need to be discounted" to get the business's present value. https://wallstreetprep.com/knowledge/wacc
- CFI, Internal Rate of Return: "The Internal Rate of Return (IRR) is the discount rate that makes the net present value (NPV) of a project zero." https://corporatefinanceinstitute.com/resources/valuation/internal-rate-of-return-irr/
- EBITDA is spelled out by its own acronym.

## Numbers check

`python3 docs/scripts/bank/checks/sb-gs-five.py`
