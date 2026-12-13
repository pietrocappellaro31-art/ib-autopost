# Raise $100M: $8M a year in interest, or 20% of your company?

- Slug for the daily run: sb-tvt-debt-equity
- Kind: format trial, this-vs-that (slot D, 15:30 ET, a Trial Reel)
- Format: #11 "This vs that", 10 to 12 Jan 2027. Suggested: day 3 (12 Jan).
- Family: corporate finance, debt vs equity financing
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 117 spoken words in 7 lines (see the check's output)
- Suggested set: Two columns that fill row by row as they are said; two columns, DEBT (a bank) and EQUITY (a new shareholder at the table); four rows: PAYMENTS, CONTROL, TAX, UPSIDE
- Neighbours: The 10 Nov WACC Reel priced debt vs equity for a valuation; this compares them as a founder's choice on four rows.

## Hook (frame 0)

Spoken: "A hundred million: eight million a year, or twenty percent of your company. Which costs you more?"

On screen: `$100M:` / `$8M a year` / `or 20% of you?`

Why this hook: 'your company' and 'costs you', two amounts in one line.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A hundred million: eight million a year, or twenty percent of your company. Which costs you more? | $100M: / $8M a year / or 20% of you? | A $100M bag; two price tags swing from it: $8M A YEAR and 20% |
| 2 | Row one, payments. Debt at eight percent is eight million a year, paid however the business does. | Debt: 8% x $100M = $8M a year | Row 1 left: a calendar with $8M torn off each month-end of the year |
| 3 | Equity has no regular payments. But a hundred million for twenty percent hands over a fifth of the company. | Equity: $0 a year / 20% = 1/5 | Row 1 right: a pie, one fifth handed across the table |
| 4 | Row two, control. Lenders own nothing. New shareholders own part, and may get a say. | Control: 0% vs 20% | Row 2: an empty chair on the left; a new seat at the board on the right |
| 5 | Row three, tax. Interest on business debt can often be deducted. Dividends generally can't. | Tax: interest often deductible | Row 3: a tax form with the interest line ticked; dividends crossed |
| 6 | Row four, the upside. Lenders get their eight percent. Shareholders get twenty percent of everything the company becomes. | Upside: 8% vs 20% of all of it | Row 4: a capped jar on the left; a growing pie on the right |
| 7 | If the company triples, which was cheaper? Comment, and follow for a new interview question every day. | Company x3: which was cheaper? | The pie grows three times, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: the company triples (the 20% was worth $100M at the deal; tripled it's $300M; viewers compare it with the interest).
- Bonus comment: Five years of $8M of interest against a 20% stake in a company worth $1.5B. Which cost more? (the equity ($300M vs $40M of interest, before tax).)

## Caption

```text
This vs that: debt vs equity. You need $100M. Do you pay $8M a year, or give up 20% of your company?

Payments. Debt at 8% costs you $8M a year, and Chase's guide puts it plainly: scheduled repayments with interest "regardless of business performance". Equity has no regular repayments.

Control. With debt "you retain control and ownership". New shareholders own part of it, and how much say they get depends on the agreement.

Tax. You can often deduct interest on business debt. Dividends generally aren't deductible.

Upside. Your lender gets the 8%. Whoever paid $100M for 20% gets a fifth of whatever you become, and at $100M for 20% the company was worth $500M once the money came in, so if it triples to $1.5B, that fifth is worth $300M.

Which was cheaper? We'd like to hear it.

(The 8% rate and the $500M value are our example.)

Send this to a founder deciding how to raise.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #corporatefinance #startups
```

## Bonus comment

Bonus: Five years of $8M of interest against a 20% stake in a company worth $1.5B. Which cost more?

## Sources (opened 13 Dec 2026)

- Chase, Debt vs equity financing: "you retain control and ownership of your business"; "scheduled repayments with interest regardless of business performance"; equity means selling shares, "no regular repayments", investors "may gain some say"; "You can often deduct interest payments on business debt, whereas dividends paid to investors are generally not deductible." https://www.chase.com/business/knowledge-center/grow/debt-vs-equity-financing
- CFI, Debt vs Equity Financing: stockholders have "a lower claim on company assets in case of company default"; more debt raises the likelihood of default. https://corporatefinanceinstitute.com/resources/financing/debt-vs-equity/
- The 8% rate, the 20% stake and the tripling are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tvt-debt-equity.py`

Hook score (ig-reel hookscore.py, 13 Dec): 61.6 OK.
