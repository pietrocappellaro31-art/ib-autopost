# Strategic buyer vs financial buyer: $600M vs $500M for the same company

- Slug for the daily run: sb-tvt-strategic-financial
- Kind: format trial, this-vs-that (slot D, 15:30 ET, a Trial Reel)
- Format: #11 "This vs that", 10 to 12 Jan 2027. Suggested: day 2 (11 Jan).
- Family: M&A, who the buyers are (strategic vs financial)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 117 spoken words in 7 lines (see the check's output)
- Suggested set: Two columns that fill row by row as they are said; two columns, STRATEGIC (a factory figure) and FINANCIAL (a fund figure with a briefcase); four rows: WHO, WHY, THE MONEY, THE EXIT
- Neighbours: The 8 Dec #9 Reel valued synergies; this compares the two kinds of buyer on four rows.

## Hook (frame 0)

Spoken: "Two bidders. You can get six hundred million from one, but only five hundred from the other. Why?"

On screen: `$600M vs $500M` / `same company`

Why this hook: two amounts for one company and 'you can get', the house's two-amount shape.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Two bidders. You can get six hundred million from one, but only five hundred from the other. Why? | $600M vs $500M / same company | Two bidders hold up paddles: $600M and $500M |
| 2 | Row one, who. A strategic buyer runs a similar business. A financial buyer is usually a private equity firm. | Who: a company vs a PE firm | Row 1: a factory owner on the left, a fund manager on the right |
| 3 | Row two, why. Strategics want synergies. Financial buyers want a return on their investment. | Why: synergies vs a return | Row 2: two gears meshing on the left; a % arrow on the right |
| 4 | Row three, the money. Financial buyers borrow a lot, sometimes eighty percent of the price. | Money: up to 80% debt (financial) | Row 3: a price bar 80% filled with DEBT on the right; cash or stock on the left |
| 5 | Row four, the exit. A financial buyer plans to sell in five to seven years. | Exit: 5 to 7 years (financial) | Row 4: a calendar flips 5, 6, 7 on the right; a keeper's key on the left |
| 6 | So who pays six hundred? Often the strategic: fifty million of EBITDA plus ten of savings, at ten times. | ($50M + $10M) x 10 = $600M / $50M x 10 = $500M | The sums write themselves under each column |
| 7 | Can a financial buyer ever pay more? Comment, and follow for a new interview question every day. | Can PE ever pay more? | Both columns complete; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment whether a financial buyer can ever pay more.
- Bonus comment: The financial buyer pays $500M with 80% debt. How much equity does it put in? ($100M.)

## Caption

```text
This vs that: strategic buyer vs financial buyer. Same company. You get $600M from one and $500M from the other.

Who they are? A strategic buyer runs a similar business; a financial buyer's usually a private equity firm.

Why they buy. Synergies for the strategic. A return for the fund.

The money: financial buyers lean on debt, and CFI says it's "not unusual" to see as much as 80% of the price borrowed, while a strategic can pay in cash, stock or both.

The exit. A fund aims to sell, or list, within 5 to 7 years.

Here's our $600M: $50M of EBITDA plus $10M of savings that only the strategic can get, at 10x. Take the savings out and you're at $500M. CFI's line: "Often, strategic buyers are willing to pay more for companies than financial buyers."

Can a fund ever pay more? We'd like your answer.

Send this to a friend who's torn between banking and private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #mergersandacquisitions
```

## Bonus comment

Bonus: The financial buyer pays $500M with 80% debt. How much equity does it put in?

## Sources (opened 13 Dec 2026)

- CFI, Strategic Buyer vs Financial Buyer: strategic buyers seek synergies; financial buyers are typically private equity firms seeking a return; "not unusual to see a financial buyer using as much as 80% debt"; exit "within a period of five to seven years"; "Often, strategic buyers are willing to pay more for companies than financial buyers." https://corporatefinanceinstitute.com/resources/valuation/strategic-buyer-vs-financial-buyer
- The $50M of EBITDA, $10M of savings and 10x are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tvt-strategic-financial.py`

Hook score (ig-reel hookscore.py, 13 Dec): 59.4 OK.
