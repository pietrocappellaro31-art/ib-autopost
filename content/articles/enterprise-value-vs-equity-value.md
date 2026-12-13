---
title: 'Enterprise Value vs Equity Value, Explained With Numbers'
description: "What each one measures, the bridge from share price to enterprise value worked in full, which multiples go with which, and the traps interviewers test."
category: "valuation"
guide: dcf
updated: 2026-12-13
slug: enterprise-value-vs-equity-value
checked_by: content/articles/checks/enterprise-value-vs-equity-value.py
---

# Enterprise value vs equity value, explained with numbers

**Short answer:** equity value is what the common shares are worth: share price times diluted shares. It belongs to
shareholders only. Enterprise value is what the operating business is worth to everyone who funds it. To get from
equity value to enterprise value, add debt, preferred stock and noncontrolling interest, then subtract cash and
non-operating assets. Financing moves don't change enterprise value. Operating moves do.

Yale SOM's 2026 interview guide puts it in two lines. Enterprise value "reflects the total value of a firm, including
debt, preferred stock, and minority interest, minus cash." Equity value "represents the portion of the firm owned by
common shareholders." Its own example: $100M of equity, $50M of debt and $10M of cash give an enterprise value of
$140M. That's the whole idea. What follows is the detail they'll push on once you've said it, and it's where answers come apart.

## A house, before the formulas

Picture a house worth $500 with a $300 mortgage. The house is the enterprise value: $500, whoever paid for it. What the
owner walks away with after paying off the bank is the equity value: $200. Refinance the mortgage, pay half of it down,
take out a bigger one, and the house is still worth $500. Only the split between owner and bank changes.

A company works the same way. One business, one value. Lenders, preferred holders, minority owners and
common shareholders each hold a slice of it. Equity value is the slice that's left once everyone else has been paid. It's last in line.

## Step 1: equity value starts with the share price

FINRA defines market cap as the total value of a company's outstanding shares: shares outstanding times the current
stock price. Its example is 5 million shares at $20, which is $100 million.

In an interview you'll go one step further and use **diluted** shares, because options, restricted stock and
convertibles can turn into shares too. For options the usual shortcut is the [treasury stock method](/questions/treasury-stock-method/):
assume in-the-money options are exercised and the company uses the cash to buy back shares at today's price.

Here's the fictional company we'll use all the way through. Figures in millions.

- Share price $20, 100m basic shares
- 10m options with a $10 strike, all in the money
- Exercise brings in 10m × $10 = $100m
- That buys back $100m / $20 = 5m shares
- Net new shares: 10m − 5m = 5m, so 105m diluted shares
- **Diluted equity value: 105m × $20 = $2,100m**

Basic market cap would have said $2,000m. Close, not equal. The $100m gap is small here, but in a company paid heavily in options it can
be large. (Damodaran's NYU notes go further and value employee options as options rather than with this shortcut. In
an interview, the treasury stock method is enough unless you're asked.) Convertible bonds get the same test; see
[convertibles in the diluted share count](/questions/convertible-bonds-in-diluted-share-count/).

## Step 2: the bridge to enterprise value

Ask one question of every item in the bridge. Is it a claim on the operating business, or an asset that sits outside it?

| Item | $m | Why |
|---|---|---|
| Diluted equity value | 2,100 | Common shareholders' claim |
| Plus debt | 800 | Lenders have a claim on operating cash flow |
| Plus preferred stock | 100 | Ranks ahead of common, behaves like debt |
| Plus noncontrolling interest | 150 | Outside owners of a subsidiary the company consolidates |
| Less cash | (250) | Doesn't run the business |
| Less equity investment (a 30% stake) | (50) | Its profit isn't in this company's EBITDA |
| **Enterprise value** | **2,850** | The operating business, to all capital providers |

So $2,100m + $800m + $100m + $150m − $250m − $50m = $2,850m. Write it out by hand at least once, line by line and with the reason next to each number, because that's the version you can rebuild under pressure.

Damodaran's notes describe enterprise value as the value of operating assets, and treat cash, short-term investments
and minority holdings in other companies as non-operating assets that sit outside it. That's why the last two lines
come off. The [full bridge question](/questions/how-do-you-get-from-equity-value-to-enterprise-value/) goes item by
item, and [why you subtract cash](/questions/why-do-you-subtract-cash-from-enterprise-value/) has its own page.

## Step 3: put each number over the right metric

Say the company has consolidated EBITDA of $300m and net income to common shareholders of $105m.

- **EV/EBITDA:** $2,850m / $300m = 9.5x
- **P/E:** diluted EPS is $105m / 105m = $1.00, so $20 / $1.00 = 20.0x

Here's the rule you'll use. If interest hasn't come out of a metric yet, it belongs to everyone who funds the
business, so it goes under enterprise value. If it has, what's left is the shareholders', so it goes under equity value. Revenue, EBITDA and EBIT pair with
enterprise value. Net income and book value pair with equity value. More on this in
[which multiples use enterprise value](/questions/which-multiples-use-enterprise-value/).

It's also why the noncontrolling interest line matters. Consolidated EBITDA includes 100% of the subsidiary, even
though the company owns less than all of it. Leave the $150m out and you get $2,700m / $300m = 9.0x, which understates
the multiple. Forget to subtract the $50m stake and you get $2,900m / $300m, about 9.7x. See
[why add noncontrolling interest](/questions/why-add-noncontrolling-interest-to-enterprise-value/).

## Why enterprise value travels better

Two fictional companies run identical businesses. Each has EBITDA of $200m, D&A of $40m, a 25% tax rate and an
enterprise value of $2,000m. Company A has no debt. Company B has $800m of debt at 6%.

| | Company A | Company B |
|---|---|---|
| EBIT | 160 | 160 |
| Interest | 0 | (48) |
| Net income after 25% tax | 120 | 84 |
| Equity value | 2,000 | 1,200 |
| EV/EBITDA | 10.0x | 10.0x |
| P/E | 16.7x | 14.3x |

Same business, same EV/EBITDA, different P/E, only because of debt. That's the reason comps lean on EV multiples when
balance sheets differ. It's also the answer to [P/E vs EV/EBITDA](/questions/pe-vs-ev-ebitda/).

## What moves enterprise value and what doesn't

Expect a version of "what happens to enterprise value if...". Start from the company above (equity value $2,100m, cash $250m, enterprise value $2,850m)
and run five moves of $200m each, assuming shares trade at fair value and the market doesn't re-rate the stock.

| Move | Equity value | Debt | Cash | Enterprise value |
|---|---|---|---|---|
| Starting point | 2,100 | 800 | 250 | 2,850 |
| Issue $200m of stock, keep the cash | 2,300 | 800 | 450 | 2,850 |
| Borrow $200m, keep the cash | 2,100 | 1,000 | 450 | 2,850 |
| Buy back $200m of stock at $20 | 1,900 | 800 | 50 | 2,850 |
| Repay $200m of debt from cash | 2,100 | 600 | 50 | 2,850 |
| Spend $200m on a business worth $200m | 2,100 | 800 | 50 | 3,050 |

(Preferred stock, noncontrolling interest and the equity investment stay at $100m, $150m and $50m throughout.)

The first four are financing moves, and enterprise value doesn't budge. Not by a dollar. The buyback retires 10m shares, so 95m are
left and the price is $1,900m / 95m = $20.00, unchanged. Only the last row changes the operating business, so only the
last row changes enterprise value. The question pages on
[issuing stock](/questions/company-issues-100-of-stock-effect-on-enterprise-value/),
[raising debt](/questions/company-raises-100-of-debt-effect-on-enterprise-value/) and
[buybacks and dividends](/questions/share-buyback-and-dividend-effect-on-enterprise-value/) walk through each.

## The traps

**What counts as debt.** Damodaran's valuation slides count all interest-bearing liabilities, short and long term, and
all leases, operating as well as capital, while leaving out accounts payable. His notes also treat underfunded pension
obligations as debt. Whatever you include, check that the metric matches: if lease payments have already come out of
your EBITDA, adding lease liabilities to enterprise value counts them twice.

**Contingent liabilities.** Damodaran's slides value a contingent liability, a lawsuit for example, as the probability
it happens times its expected cost. A 20% chance of a $100m judgment is worth $20m in the bridge.

**Negative enterprise value.** A company with $60m of equity value, no debt and $90m of cash has an enterprise value of
−$30m. Equity value can't go below zero; enterprise value can. It usually means the market expects the cash to be
burned or doubts it will reach shareholders. Treat it as a warning. See [can enterprise value be negative?](/questions/can-enterprise-value-be-negative/)

**Book vs market.** Equity value uses the share price, not shareholders' equity from the balance sheet. They're often
miles apart. Don't mix them. See [equity value vs book value of equity](/questions/equity-value-vs-book-value-of-equity/).

**Which number a buyer pays.** Yale's guide notes that a buyer typically sets a price for the equity, then takes on or
refinances the debt. Equity value is the cheque to shareholders. Enterprise value is closer to what the business cost.

## How to say it in an interview

> "Equity value is what the common shares are worth: the share price times the diluted share count, so it belongs to
> shareholders only. Enterprise value is what the operating business is worth to everyone who funds it. To get there,
> I'd start from equity value, add debt, preferred stock and noncontrolling interest, and subtract cash and
> non-operating assets like stakes in other companies. Enterprise value doesn't change with the financing mix, which
> is why EV/EBITDA compares companies with different amounts of debt."

That's about half a minute. Stop. They'll pick the follow-up, and you'd rather they chose it than sat through a lecture.

## Checklist

- [ ] The two definitions, and the house analogy if you freeze
- [ ] Diluted shares with the treasury stock method, worked by hand
- [ ] Each bridge item with its one-line reason
- [ ] One full bridge, start to finish, like the $2,850m example above
- [ ] Which multiples sit on which value, and why
- [ ] The financing vs operating test for "what happens to EV if..."
- [ ] Noncontrolling interest and equity investments, and what goes wrong without them
- [ ] Negative enterprise value and book vs market, in a sentence each

## FAQs

**Is market cap the same as equity value?**
Close. Market cap usually uses basic shares outstanding. In banking, equity value uses diluted shares, so it's a bit
higher whenever there are in-the-money options or convertibles.

**Why add debt if the company has to pay it back?**
Because a buyer of the whole business takes on that claim too. Enterprise value measures the business before deciding
who gets paid, so every claim on it goes in.

**Does a DCF give enterprise value or equity value?**
An unlevered DCF, discounted at WACC, gives enterprise value. Yale's guide says the same. You then run the bridge in
reverse to get to equity value and a share price. A levered DCF at the cost of equity gives equity value directly.

**Should cash be subtracted in full?**
Usually, yes, in an interview. In practice some cash is needed to run the business or is trapped abroad, and
Damodaran's slides ask whether cash trades at face value, at a discount or at a premium. Say you'd subtract it in full
unless there's a reason not to.

## Keep going

Enterprise value is where a DCF lands, so the free DCF guide is the next step: each step on its own page, both terminal
value methods with a cross-check, the bridge to a share price, the follow-ups interviewers ask next and a one-page
summary for the night before. Get the free DCF guide by email at [/guides/dcf/](/guides/dcf/).

Related questions: [enterprise value vs equity value](/questions/enterprise-value-vs-equity-value/),
[how do you value a company?](/questions/how-do-you-value-a-company/),
[walk me through a DCF](/questions/walk-me-through-a-dcf/),
[what is a control premium?](/questions/what-is-a-control-premium/)

## Sources

- [Investment banking interview guide: process and tips (2026), Yale SOM Career Development Office](https://cdo.som.yale.edu/blog/2026/05/01/investment-banking-interview-guide-process-tips-2026/)
- [Market cap explained, FINRA](https://www.finra.org/investors/insights/market-cap)
- [Multiple calculation (enterprise value, equity claims, debt and non-operating assets), Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/webcasts/multiplecalc/multiplecalc.pdf)
- [Valuation session 11: from firm value to equity value, Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/valonlineslides/session11.pdf)
