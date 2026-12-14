# Tier list: 5 ways to fund a $1B buyout, cheapest to most expensive

- Slug for the daily run: sb-tier-funding
- Kind: format trial, tier-list (slot D, 15:30 ET, a Trial Reel)
- Format: #16 "Tier list", 25 to 27 Jan 2027. Suggested: day 3 (27 Jan).
- Family: LBO, capital structure (cost by seniority: loans, high-yield bonds, mezzanine, preferred, common equity)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (95 to 125 words)
- Suggested set: The tier board, here labelled "cheapest" at S; five money tiles in a stack that is also the payment queue (loan at the top, equity at the bottom); each tile shows its example rate from Wall Street Prep where one exists
- Neighbours: The 9 Dec waterfall Reel (who is paid in a sale) is 49 days before 27 Jan: a different question (what each costs), but the same ladder. If the daily run reads the 60-day rule as the whole seniority family, hold this one until 7 Feb 2027 and use it as a spare. sb-tvt-debt-equity (12 Jan) and sb-eli5-preferred (20 Jan) are cousins.

## Hook (frame 0)

Spoken: "Five ways you fund a one billion buyout, cheapest to most expensive. Equity's not cheap."

On screen: `$1B buyout` / `5 ways to fund it` / `cheapest = S`

Why this hook: a big number, a ranking, and a claim people argue with (equity feels "free"); 73.0 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five ways you fund a one billion buyout, cheapest to most expensive. Equity's not cheap. | $1B buyout / 5 ways to fund it / cheapest = S | A $1B price tag over a factory; the empty board with S marked "cheapest" |
| 2 | S tier: senior secured loans. Backed by the assets and paid first, so they charge the least. | S: Senior secured loans | A loan tile with a padlock drops into S |
| 3 | A tier: high yield bonds. Usually unsecured, so a higher coupon, like eight percent in Wall Street Prep's example. | A: High yield bonds (e.g. 8%) | A bond tile drops into A; the padlock is missing |
| 4 | B tier: mezzanine. Right above common equity, and its investors often target ten to twenty percent. | B: Mezzanine (10% to 20% target) | A mezzanine tile drops into B, one rung above the equity slot |
| 5 | C tier: preferred stock. Paid after every bondholder, so it asks for more again. | C: Preferred stock | A preferred tile drops into C, below all the debt |
| 6 | Common equity sits at the very bottom. Paid last, nothing promised: the most expensive money there is. | Bottom: Common equity | The equity tile lands last, heaviest, under everything |
| 7 | The rule: the later you're paid, the more you charge. | Paid later = costs more | An arrow runs down the stack, the price tags growing as it goes |
| 8 | So why not borrow the whole billion? Comment, and follow for a new interview question every day. | Why not all debt? | The loan tile stretches to fill the price tag, then cracks; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: why not all debt? (More debt makes every layer riskier, so even the loans would cost more, and the company could fail to pay its interest; that's for the replies, not the screen.)
- Bonus comment: the fund's target return is 20% and mezzanine investors target 10% to 20%. Why would anyone use mezzanine instead of more equity? (It costs less than the fund's own 20% target, so filling part of the gap with it lifts the fund's return; WSP notes mezzanine often adds equity kickers worth 100 to 200 bps, which is part of its cost.)

## Caption

```text
Tier list: 5 ways to fund a $1B buyout, ranked from cheapest money to most expensive.

S: senior secured loans. Backed by assets and paid first.
A: high yield bonds. Usually unsecured, so the coupon is higher (Wall Street Prep's example is 8%).
B: mezzanine. It sits right above common equity, and WSP says its investors often target a blended 10% to 20%.
C: preferred stock. Paid after bondholders, before common.
Bottom: common equity. It's paid last and nothing is promised, which is exactly why it's the most expensive money in the whole deal.

The rule underneath: the later you're paid, the more you charge.

So why not borrow the whole $1B?

(The tiers are our ranking; the rates are WSP's examples, not a quote for any deal.)

Send this to a friend who thinks equity is free money.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #lbo #ibinterview
```

## Bonus comment

Bonus: the fund wants 20% on its own money and mezzanine targets 10% to 20%. Why use mezzanine at all?

## Sources (opened 14 Dec 2026)

- Wall Street Prep, The Ultimate Guide to Debt and Leveraged Finance: "Leveraged loans usually make up the senior tranches."; "High Yield Bonds are usually unsecured and can be either senior or subordinated."; mezzanine sits "below the traditional loans and bonds but right above common equity"; mezzanine investors "often target a blended return of 10-20%"; example terms "8.00% coupon" for a high-yield bond and a floating rate plus 300 bps for a revolver. https://www.wallstreetprep.com/knowledge/ultimate-guide-to-debt-leveraged-finance/
- Fidelity Learning Center, Preferred stock: in bankruptcy preferred is "paid before those of common stockholders but after bondholders." https://fidelity.com/learning-center/trading-investing/preferred-stock
- Wall Street Prep, WACC: equity costs more because lenders get fixed payments and are paid first, while equity payments are not obligatory. https://wallstreetprep.com/knowledge/wacc
- Placing preferred above common but below mezzanine in cost follows its place in the queue (after all debt); no source gives a rate for it, so none is said.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tier-funding.py`
