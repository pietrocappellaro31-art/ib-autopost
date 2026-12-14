---
title: 'Accretion and Dilution in 10 Minutes, With Numbers'
description: "A four-step method for any accretion/dilution question, one deal run with stock, debt and cash, the earnings-yield shortcut and breakeven synergies."
category: "ma"
guide: dcf
updated: 2026-12-13
slug: accretion-dilution
checked_by: content/articles/checks/accretion-dilution.py
---

# Accretion and dilution in 10 minutes

**Short answer:** a deal is accretive if the buyer's earnings per share go up after it, and dilutive if they go down.
To check, add the target's net income to the buyer's, take off the after-tax cost of the money used (interest on new
debt, interest lost on cash spent), then divide by the new share count, which includes any shares issued to pay for
the target. Compare that with the buyer's EPS today. The quick version: if the target earns more per dollar paid than
the funding costs after tax, the deal is accretive.

That's the whole idea. The rest of this guide is practice, so you can do it on paper in an interview without freezing.

## Why interviewers ask it

The University of Maryland's Smith School puts it plainly in its 2026 guide: "You need to understand merger mechanics,
accretion/dilution analysis, and the strategic logic behind deals." Its sample questions include "Walk me through a
basic merger model" and a classic: "Company A has a P/E of 15x and acquires Company B at a P/E of 10x in an all-stock
deal. Is this accretive or dilutive?" You'll get the answer to that one below, and the reason behind it, which is what
they're really testing.

## First, what EPS is

The SEC's beginners' guide describes earnings per share as "how much money shareholders would receive for each share of
stock they own if the company distributed all of its net income for the period." To calculate it, "you take the total
net income and divide it by the number of outstanding shares." In a merger model you use diluted shares, but the idea
doesn't change. An acquisition changes both the top and the bottom of that fraction, and accretion/dilution is just
asking which one moves more.

## The method in four steps

Think of the 10 minutes in four blocks.

1. **Minutes 0 to 2: the buyer on its own.** Net income, shares, EPS and P/E.
2. **Minutes 2 to 4: the price.** Offer price per share times target shares gives the equity purchase price. Divide it
   by the target's net income to get the purchase P/E. Use the offer price, premium included, never the market price.
3. **Minutes 4 to 7: pro forma net income and shares.** Start with buyer plus target net income. Subtract after-tax
   interest on new debt and after-tax interest lost on cash spent. Add after-tax synergies and subtract after-tax extra
   amortization if you have them. New shares equal the stock portion of the price divided by the buyer's share price.
4. **Minutes 7 to 10: compare and sanity-check.** Pro forma EPS against standalone EPS, as a percentage. Then check the
   sign with the shortcut below.

## Worked example 1: one deal, four ways to pay

These numbers are made up for practice. Tax rate 25% throughout.

- Buyer: 200m shares at $40, net income $500m and $1,500m of cash. EPS is $2.50 and P/E is 16x.
- Target: 40m shares at $25, so a market value of $1,000m, and net income of $80m. P/E 12.5x.
- Offer: a 30% premium, so $32.50 a share and an equity purchase price of $1,300m. Purchase P/E 16.25x.
- New debt costs 7% before tax. Cash on the buyer's balance sheet earns 4% before tax.

Here's how each step works out for an all-stock deal. New shares are $1,300m / $40 = 32.5m, so there are 232.5m in total. Net income is $500m + $80m = $580m with no interest
cost. EPS is $580m / 232.5m = $2.49, down 0.2%. Dilutive, if only slightly.

All debt: interest is 7% of $1,300m = $91m, or $68.25m after tax. Net income is $500m + $80m - $68.25m = $511.75m on
200m shares, so EPS is $2.56, up 2.4%.

All cash: the buyer gives up 4% on $1,300m, which is $52m, or $39m after tax. Net income is $541m on 200m shares,
so EPS is $2.71, up 8.2%.

| Funding | New shares (m) | After-tax cost ($m) | Pro forma net income ($m) | Pro forma shares (m) | Pro forma EPS | Change |
|---|---|---|---|---|---|---|
| All stock | 32.5 | 0 | 580.00 | 232.5 | $2.49 | -0.2% |
| All debt | 0 | 68.25 | 511.75 | 200 | $2.56 | +2.4% |
| All cash | 0 | 39.00 | 541.00 | 200 | $2.71 | +8.2% |
| Half stock, half debt | 16.25 | 34.13 | 545.88 | 216.25 | $2.52 | +1.0% |

The target looked cheap at 12.5x. At the offer price, though, it costs 16.25x, a little above the buyer's own 16x, and
that's why the stock deal dilutes. The premium flipped the answer, which is the most common trap in this question.

## Worked example 2: the shortcut, earnings yield against cost

You don't need the full table to get the sign right. Compare two percentages.

- **The target's earnings yield at the offer price:** $80m / $1,300m = 6.15%. That's just 1 divided by the purchase P/E.
- **The after-tax cost of each source:** stock costs the buyer's earnings yield, 1 / 16 = 6.25%. Debt costs 7% x
  (1 - 25%) = 5.25%. Cash costs 4% x (1 - 25%) = 3.00%.

If the target's yield beats the blended cost, the deal is accretive. All stock: 6.15% against 6.25%, dilutive. All
debt: 6.15% against 5.25%, accretive. Cash: against 3.00%, accretive by the most. Half and half: 0.5 x 6.25% + 0.5 x
5.25% = 5.75%, accretive. Every sign matches the table above.

With no synergies, fees or write-ups, this rule gives exactly the same answer as the full model, because both come down
to the same inequality. Once those extras show up, use it as a first check only.

Now back to Maryland's question. Buyer at 15x, target bought at 10x, all stock. The buyer's earnings yield is 6.67% and
the target's is 10%, so the target earns more than the new shares cost. Accretive. Their quick reference gives the same
rule: in an all-stock deal, "if acquirer P/E > target P/E, it's accretive." Just make sure the target's P/E is the one
at the offer price.

## Worked example 3: what moves the answer

Real deals rarely stop at net income plus net income. Two things matter most.

**New amortization.** When a buyer pays more than book value, part of the excess gets written up as intangible assets,
and those are amortized. Say the all-stock deal adds $20m a year of pre-tax amortization. After tax that's $15m, so
net income falls to $565m and EPS to $565m / 232.5m = $2.43, now 2.8% dilutive.

**Breakeven synergies.** To hold EPS at $2.50 on 232.5m shares, the buyer needs net income of $581.25m. That's $16.25m
more than $565m after tax, or $16.25m / 0.75 = $21.67m before tax. So you'd say: "this deal needs about $22m a year of
pre-tax synergies just to break even on EPS." Without the amortization, the gap is $1.25m after tax, about $1.7m before.

Fees work the same way. Keep one-off advisory costs apart from the recurring EPS view, but if fees are paid with new
debt, the interest on that debt belongs in pro forma net income.

## Accretive is not the same as good

This is the follow-up that separates candidates. NYU Stern's Aswath Damodaran wrote in 2012: "It is therefore entirely
possible for an accretive deal to be value destroying and a dilutive deal to be value increasing." He also wrote that
"there is no evidence that markets reward accretive deals and punish dilutive deals."

The reason is simple. EPS ignores the price paid relative to what the target is worth, and it ignores risk. In worked
example 1, the all-cash deal shows the biggest accretion only because idle cash earns 4%. That says nothing about
whether $1,300m was a fair price. Damodaran's acquisition slides quote HP's then chief executive on the Autonomy deal,
"Autonomy will be, on Day 1, accretive to H.P.", as an example of a deal sold on its day-one EPS.

So when you're asked if accretion matters, say it matters to how the market and the board read the deal, and then say
it isn't a test of value.

## A 35-second answer

> I compare the buyer's EPS before and after the deal. I add the target's net income
> to the buyer's, subtract the after-tax cost of the funding, so interest on new debt or interest lost on cash, and
> adjust for synergies and new amortization. Then I divide by the new share count, including shares issued in the
> deal. A quick check is to compare the target's earnings yield at the offer price with the after-tax cost of each
> funding source. Accretion isn't proof of value, though.

That's 85 words, about 34 seconds at a normal pace.

## Mistakes that cost the round

- Using the target's market P/E instead of the P/E at the offer price.
- Using pre-tax interest as the cost of debt or cash.
- Forgetting the new shares in a stock deal, or using the target's share price to count them.
- Saying "accretive, so it's a good deal."
- Treating a 0.2% result as a big number. Say "roughly neutral" and move on to what drives it.

## Checklist

- [ ] Say the definition of accretion and dilution in one sentence
- [ ] Run the four steps on paper for worked example 1, all stock and all debt
- [ ] Do the shortcut for every funding mix and confirm each sign
- [ ] Answer Maryland's 15x and 10x question in under 20 seconds
- [ ] Work out breakeven synergies with and without the $20m of amortization
- [ ] Time the 35-second answer, then say it without reading

## FAQs

**Why is cash usually the cheapest way to pay?**
Because cash on the balance sheet earns little. Giving up 4% before tax costs 3% after it, less than most debt and
far less than stock for a buyer with a normal P/E. See [cash vs stock in an acquisition](/questions/cash-vs-stock-in-an-acquisition/).

**Can a deal be dilutive in year one and accretive later?**
Yes. Synergies often take time to arrive, and models usually show two or three years for that reason.

**Do you use the buyer's current share price for new shares?**
Yes, or the agreed exchange price. The terms can fix the ratio or the value, which is covered on
[fixed vs floating exchange ratio](/questions/fixed-vs-floating-exchange-ratio/).

**Is an accretive deal always a good deal?**
No. EPS doesn't measure value. The longer answer is on
[is an accretive deal always a good deal?](/questions/is-an-accretive-deal-always-a-good-deal/).

## Keep going

The free DCF guide covers the valuation side that accretion leaves out: what a business is worth, so you can judge
the price before you judge the EPS. Get it by email at [/guides/dcf/](/guides/dcf/).

Related questions: [what makes a deal accretive or dilutive?](/questions/what-makes-a-deal-accretive-or-dilutive/),
[walk me through a merger model](/questions/walk-me-through-a-merger-model/),
[how much synergy is needed to break even?](/questions/how-much-synergy-is-needed-to-break-even/),
[what are synergies in M&A?](/questions/what-are-synergies-in-m-and-a/),
[how are transaction fees treated in a merger model?](/questions/how-are-transaction-fees-treated-in-a-merger-model/),
[walk me through purchase price allocation](/questions/walk-me-through-purchase-price-allocation/),
[what is a control premium?](/questions/what-is-a-control-premium/)

## Sources

- [Beginners' guide to financial statements, U.S. Securities and Exchange Commission](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements)
- [Investment banking interview prep (2026 guide), University of Maryland Smith School](https://careers.rhsmith.umd.edu/blog/2026/02/02/investment-banking-interview-prep-2026-guide/)
- [Acquisition Accounting I: Accretive (Dilutive) Deals can be bad (good) deals, Aswath Damodaran (2012)](https://aswathdamodaran.blogspot.com/2012/12/acquisition-accounting-i-accretive.html)
- [Acquisition valuation slides, Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/AcqValn.pdf)
