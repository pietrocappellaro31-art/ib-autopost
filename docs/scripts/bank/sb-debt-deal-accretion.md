# Borrow $200M at 6% to buy $20M of profit: does your EPS go up?

- Slug for the daily run: sb-debt-deal-accretion
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A, accretion and dilution in a debt-funded deal
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 116 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (a loan arrives as a sack of cash, interest leaks out of it each year)

## Hook (frame 0)

Spoken: "Borrow at six percent, buy twenty million of profit. Does your EPS go up, or not?"

On screen: `Borrow $200M at 6%` / `Buy $20M of profit` / `EPS: up or down?`

Why this hook: a yes or no with real money attached, 15 words; the deal price ($200M) sits on screen in frame 0 and is
said in line 4. Different from the 18 Nov all-stock accretion Reel (new shares, P/E against P/E); this one has no new
shares and turns on the after-tax cost of debt.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Borrow at six percent, buy twenty million of profit. Does your EPS go up, or not? | Borrow $200M at 6% / Buy $20M of profit / EPS: up or down? | A CEO character signs a loan; a sack of cash marked $200M thumps on the vault table; a smaller company model slides in with a $20M PROFIT tag |
| 2 | Most people say down: all that new debt. That's wrong. | Down? (struck) | A red arrow pointing down appears on the EPS screen, then gets struck |
| 3 | Our buyer earns a hundred million on a hundred million shares. EPS: one dollar. | $100M / 100M shares = $1.00 | A share certificate stack (100M) beside a $100M coin pile; the EPS screen reads $1.00 |
| 4 | The two hundred million loan costs twelve million of interest. Interest cuts tax, so at twenty five percent, it really costs nine. | $200M x 6% = $12M / after 25% tax: $9M | Twelve coins leak out of the sack; three of them bounce back from a TAX shield, nine roll away |
| 5 | The target adds twenty million of profit. Twenty in, nine out: eleven million more. No new shares. | +$20M - $9M = +$11M | Twenty coins pour in from the target, nine roll out; the certificate stack doesn't move |
| 6 | A hundred and eleven million over a hundred million shares. EPS: a dollar eleven. Up eleven percent. | $111M / 100M = $1.11 (+11%) | The EPS screen ticks from $1.00 to $1.11; +11% circled (the payoff) |
| 7 | Your turn: what if the loan cost fourteen percent? Comment below, and follow for a new interview question every day. | Loan at 14%? | The loan rate tag flips to 14%?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: at 14%: interest $28M, $21M after tax; 100 + 20 - 21 = $99M, EPS $0.99, dilutive.
- Bonus comment: at what interest rate does the deal break even? (20 = 200 x r x 0.75, r = 13.3%.) The rule behind it:
  the deal is accretive when the target's earnings yield (20 / 200 = 10%) beats the after-tax cost of debt (4.5%).

## Caption

```text
Superday in 40s #N: Borrow $200M at 6% to buy a company making $20M of profit. Does your EPS go up, or not?

Most people say down, because of all that new debt. That's wrong.

The buyer earns $100M on 100M shares, so EPS is $1.00.

The $200M loan costs $12M of interest a year. Interest cuts taxable profit, so at a 25% tax rate it really costs $9M.

The target adds $20M of profit. $20M in, $9M out: $11M more, and no new shares.

$111M / 100M shares = $1.11. EPS up 11%. It's accretive.

The quick test: the target earns 10% of what you paid ($20M / $200M). The debt costs 4.5% after tax. 10% beats 4.5%, so EPS goes up.

(Our example: invented companies, interest assumed fully tax-deductible, before fees and synergies. Wall Street Prep's test: "Accretion / (Dilution) = (Pro Forma EPS / Standalone EPS) - 1.")

Your turn: what if the loan cost 14%? Tell me below.

Send this to a friend with an M&A interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: at what interest rate does this deal stop adding to EPS?

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "M&A Interview Questions": "Accretion / (Dilution) = (Pro Forma EPS / Standalone EPS) - 1"
  (the page uses a dash for the minus). https://www.wallstreetprep.com/knowledge/ma-interview-questions/
- The earnings yield against after-tax cost of debt test is our own arithmetic from that formula (shown in the
  check). Companies, the 6% rate and the 25% tax rate are our example; interest is assumed fully deductible (no claim
  about any country's interest limits).

## Numbers check

`python3 docs/scripts/bank/checks/sb-debt-deal-accretion.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 67.3 OK (weakest: length); first draft "You borrow two hundred
million at six percent to buy twenty million of profit. EPS up, or down?" 45.4 WEAK.
