# Two companies, 20% return on equity each. One owes three times as much. Which?

- Slug for the daily run: sb-kt-dupont
- Kind: format trial, kinetic-text (slot D, 15:30 ET, a Trial Reel)
- Format: #9 "Kinetic type, no character", 4 to 6 Jan 2027. Suggested: day 2 (5 Jan).
- Family: financial analysis, DuPont (ROE = margin x turnover x equity multiplier)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 109 spoken words in 7 lines (see the check's output)
- Suggested set: Type only, no characters; type only: two columns, A and B; the three factors slam in and multiply into 20%
- Neighbours: sb-bank-pb uses ROE for banks; this breaks ROE into its three parts.

## Hook (frame 0)

Spoken: "Twenty percent on equity, twice. But one owes three times as much per dollar. Can you spot it?"

On screen: `ROE 20%` / `ROE 20%`

Why this hook: two equal numbers and a 'but' that hides a difference; the viewer has to find it.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Twenty percent on equity, twice. But one owes three times as much per dollar. Can you spot it? | ROE 20% / ROE 20% | Two 20%s slam side by side, A and B |
| 2 | Return on equity breaks into three: profit margin, times asset turnover, times the equity multiplier. | ROE = margin x turnover x multiplier | The formula builds one word at a time |
| 3 | Profit per dollar of sales, sales per dollar of assets, assets per dollar of equity. | profit / sales x sales / assets x assets / equity | Each fraction slides under its word; the middle terms cancel with a strike |
| 4 | Company A: ten percent margin, turnover of one, multiplier of two. Twenty percent. | A: 10% x 1 x 2 = 20% | A's three numbers slam in and multiply |
| 5 | Company B: five percent margin, turnover of one, multiplier of four. Also twenty percent. | B: 5% x 1 x 4 = 20% | B's numbers slam in; the 4 in the key colour |
| 6 | A multiplier of four means three dollars owed for every dollar of equity. A has just one. | B: $3 owed per $1 / A: $1 owed per $1 | Three red $1 blocks stack under B, one under A |
| 7 | Same return. Which would you rather own? Comment, and follow for a new interview question every day. | Same 20%. Which one? | A and B side by side; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment A or B.
- Bonus comment: Company C: 4% margin, turnover 2.5, multiplier 2. ROE? (20% (0.04 x 2.5 x 2).)

## Caption

```text
Just the numbers: two companies, both earning 20% on equity. One owes three times as much for every dollar its owners put in.

You can split ROE into three: net profit margin x asset turnover x equity multiplier. That's the DuPont formula, the way CFI sets it out.

A: 10% margin x 1.0 turnover x 2 = 20%
B: 5% margin x 1.0 turnover x 4 = 20%

A multiplier of 4 means $4 of assets for each $1 of equity. So B owes $3 for every $1 of its owners' money. A owes $1.

Same headline. Very different risk.

That's what we'd want you to say in an interview: don't stop at ROE, ask where it's coming from.

Which would you rather own? Comment A or B.

(A and B are our examples. "Owes" here means all liabilities, not just loans.)

Send this to someone who compares companies on ROE alone.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: Company C: 4% margin, turnover 2.5, multiplier 2. ROE?

## Sources (opened 13 Dec 2026)

- CFI, DuPont Analysis: "Return on Equity = Net Profit Margin x Total Asset Turnover x Equity Multiplier"; net profit margin is net income per dollar of sales, total asset turnover is sales per dollar of assets, the equity multiplier measures financial leverage. https://corporatefinanceinstitute.com/resources/accounting/dupont-analysis
- Companies A and B are our examples.

## Numbers check

`python3 docs/scripts/bank/checks/sb-kt-dupont.py`

Hook score (ig-reel hookscore.py, 13 Dec): 55.8 OK.
