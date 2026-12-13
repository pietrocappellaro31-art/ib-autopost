---
title: 'How to Answer "Walk Me Through a DCF" (With Numbers)'
description: "The DCF answer to say in about a minute, each step explained, a full worked example checked by script, and the follow-ups interviewers ask next."
category: "valuation"
guide: dcf
updated: 2026-12-13
slug: walk-me-through-a-dcf
checked_by: content/articles/checks/walk-me-through-a-dcf.py
---

# How to answer "walk me through a DCF"

**Short answer:** a DCF values a business on the cash it will produce. You project unlevered free cash flow for about
five years, pick a discount rate (the weighted average cost of capital, or WACC), estimate a terminal value for
everything after the forecast, discount it all back to today and add it up. That sum is enterprise value. Subtract
debt, add cash, divide by diluted shares, and you have a value per share. Say it in that order, in about a minute,
then be ready to defend each step.

It's a standard first-round question. The University of Virginia's economics department lists "lead me through a
Discounted Cash Flow valuation" among its finance interview questions, and Yale SOM's 2026 guide includes a DCF sample
answer in its technical section. Interviewers aren't checking whether you've heard of it. They're checking whether the
steps come out in the right order and whether you know why each one is there.

## The answer to say out loud

Here's a version you can adapt. It runs to about 150 words.

> "A DCF values a company on the cash it's expected to generate. First, I'd project unlevered free cash flow for about
> five years. That's EBIT, less taxes, plus depreciation and amortisation, less capital expenditure, less the increase
> in working capital. Second, I'd work out the discount rate. Because unlevered cash flow belongs to both lenders and
> shareholders, that's the weighted average cost of capital. Third, I'd estimate a terminal value for the years after
> the forecast, either with a perpetual growth rate or with an exit multiple of EBITDA. Fourth, I'd discount each
> year's cash flow and the terminal value back to today and add them up. That gives enterprise value. To get to a
> share price, I'd subtract debt, add cash and divide by the diluted share count. Then I'd check the result against
> comparable companies, because the answer moves a lot with the discount rate and the growth rate."

At a steady 150 words a minute, that's about a minute. Don't go longer. The detail comes in the follow-ups.

## Step 1: unlevered free cash flow

Unlevered free cash flow is the cash the business produces before anyone is paid interest or principal:

**EBIT × (1 − tax rate) + D&A − capital expenditure − increase in working capital**

Each piece has a reason. Taxes come off EBIT as if the company had no debt, because the interest tax saving gets counted
in the discount rate instead. D&A is added back because it's a non-cash expense. Capex comes off because it's real cash
even though it isn't on the income statement. And growth usually ties up working capital (more receivables, more
inventory), which is cash that can't be paid out.

Damodaran's NYU notes build free cash flow to the firm the same way, starting from after-tax operating income and
taking off net capital expenditure (capex minus depreciation). They also treat rising working capital needs as an
investment for future growth, which is why that line comes off too.

You'll sometimes see a formula that starts from net income instead. UVA's page gives "Net Income + Depreciation −
Change in Working Capital − Capital Expenditures." That's fine as a first sketch, but net income is after interest, so
it's closer to a cash flow for shareholders only. If you start from net income, you're building a levered DCF, and the
rest of the method has to change to match (more on that below).

## Step 2: the discount rate

The rate has to match the cash flow. Unlevered cash flow goes to lenders and shareholders, so you discount it at a
blend of what both expect: the WACC.

- **Cost of equity**, usually from the capital asset pricing model: risk-free rate plus beta times the equity risk
  premium.
- **Cost of debt**, after tax, because interest is tax deductible: pre-tax rate × (1 − tax rate).
- **Weights** from market values where you can get them. Damodaran's worked example weights equity and debt by their
  market values, not their book values.

If an interviewer asks "why not just use the cost of equity?", the answer is the matching rule. Cost of equity goes
with levered cash flow and gives you equity value directly. WACC goes with unlevered cash flow and gives you enterprise
value. Mixing them is the most common way a DCF answer falls apart.

## Step 3: terminal value

You can't forecast forever, so the terminal value stands in for every year after the last one. Two methods:

- **Perpetual growth (Gordon growth):** final year's cash flow × (1 + g), divided by (WACC − g).
- **Exit multiple:** final year's EBITDA × a multiple, usually taken from comparable companies.

Two points from Damodaran's terminal value notes are worth having ready. First, the stable growth rate has to be at or
below the growth rate of the economy the company operates in, and he uses the risk-free rate as a practical cap.
Second, if you take your exit multiple from what peers trade at today, the most important number in your "intrinsic"
valuation is really a market price. That's why many bankers run both methods and use each to sanity check the other.

## Steps 4 and 5: discount, then bridge to a share price

Divide each year's cash flow by (1 + WACC) to the power of the year, and do the same for the terminal value using the
final year's factor. Add them up. As Yale's guide puts it, the output of a DCF is enterprise value.

From there it's the bridge you'd use anywhere: enterprise value minus debt, plus cash, gives equity value. Divide by
diluted shares (using the [treasury stock method](/questions/treasury-stock-method/) for options) to get a value per
share.

## A worked example, start to finish

A fictional company, figures in $ millions. Tax rate 25%, working capital rises $10m a year.

| Year | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| EBIT | 200 | 220 | 240 | 260 | 280 |
| Taxes at 25% | (50) | (55) | (60) | (65) | (70) |
| Plus D&A | 40 | 44 | 48 | 52 | 56 |
| Less capex | (60) | (64) | (68) | (72) | (76) |
| Less increase in working capital | (10) | (10) | (10) | (10) | (10) |
| **Unlevered free cash flow** | **120** | **135** | **150** | **165** | **180** |

**Discount rate.** These inputs are illustrative assumptions, not market data. Risk-free rate 4%, beta 1.3, equity
risk premium 5%: cost of equity is 4% + 1.3 × 5% = 10.5%. Pre-tax cost of debt 6%, so 4.5% after tax. With market
weights of 75% equity and 25% debt, WACC = 0.75 × 10.5% + 0.25 × 4.5% = 9.0%.

**Terminal value.** With 2.5% long-term growth: $180m × 1.025 / (9.0% − 2.5%) = $184.5m / 0.065 = $2,838m.

**Present values.** The year 1 to 5 cash flows are worth $110m, $114m, $116m, $117m and $117m today, about $573m in
total. The terminal value is worth $2,838m × 0.650 = $1,845m today.

**Enterprise value:** $573m + $1,845m = $2,418m. The terminal value is 76% of it, which is normal; in Damodaran's own
sensitivity example it's about 75%.

**Per share.** With $600m of debt, $100m of cash and 50m diluted shares: equity value is $2,418m − $600m + $100m =
$1,918m, or $38.36 a share.

**Cross-check.** Year 5 EBITDA is $280m + $56m = $336m, so the terminal value implies an exit multiple of
$2,838m / $336m, about 8.4x. If comparable companies trade far from that, one of your assumptions needs a second look.

## What moves the answer

Yale's guide says the biggest risks in a DCF are the terminal growth and WACC assumptions. Here's the same company's
value per share as both change:

| WACC \ growth | 2.0% | 2.5% | 3.0% |
|---|---|---|---|
| 8% | $43.45 | $47.46 | $52.27 |
| 9% | $35.56 | $38.36 | $41.63 |
| 10% | $29.66 | $31.71 | $34.05 |

Cutting WACC from 10% to 8% takes the price from $31.71 to $47.46, roughly half as much again. That's why "what's the biggest driver?" has a
short answer: the discount rate and the terminal assumptions, because most of the value sits in the terminal year.

## The follow-ups

- **"Why subtract cash?"** Equity holders own the cash on top of the operating business that the DCF valued. See
  [why subtract cash from enterprise value](/questions/why-do-you-subtract-cash-from-enterprise-value/).
- **"What if growth is higher than WACC?"** The Gordon formula breaks: the denominator turns negative. Long-run growth
  above the discount rate also means the company eventually outgrows the economy.
- **"How would a levered DCF differ?"** Start from levered free cash flow (after interest and debt repayments),
  discount at the cost of equity, and you land on equity value with no bridge.
- **"Would you value a company with negative EBITDA this way?"** You can, but nearly all the value lands in the
  terminal year. See [valuing a company with negative EBITDA](/questions/how-do-you-value-a-company-with-negative-ebitda/).
- **"When is a DCF the wrong tool?"** When cash flows can't be forecast with any confidence, comps and precedents
  usually carry more weight. See [how do you value a company?](/questions/how-do-you-value-a-company/)

## Checklist

- [ ] The minute-long answer, said aloud and timed, steps in order
- [ ] Unlevered free cash flow from EBIT, each line with its reason
- [ ] WACC from CAPM and an after-tax cost of debt, on market weights
- [ ] Both terminal value methods, and the growth cap
- [ ] The EV to share price bridge, with the treasury stock method
- [ ] One full example worked by hand, like the one above
- [ ] A sensitivity table, and the one-sentence answer on the biggest driver
- [ ] The levered versus unlevered matching rule

## FAQs

**How long should my answer to "walk me through a DCF" be?**
About a minute. Give the five steps in order and stop. Interviewers would rather ask a follow-up than sit through a
three-minute lecture.

**Should I use the perpetual growth or the exit multiple method?**
Mention both, and say you'd use one to check the other. The growth method keeps the valuation intrinsic, the multiple
ties it to the market, and the implied numbers (an implied multiple, an implied growth rate) show whether they agree.

**What growth rate should the terminal value use?**
Something at or below long-run growth of the economy. Damodaran caps it at the risk-free rate. A rate close to WACC
makes the value explode, which is a sign something's wrong.

**Do I need to know the mid-year convention?**
It's a refinement, not part of the core answer. If you know it, mention it as an adjustment; if you don't, the
five-step walk-through is what's being tested.

## Keep going

The free DCF guide takes this answer further: each step on its own page, both terminal value methods with a
cross-check, the bridge to a share price, the follow-ups interviewers ask next and a one-page summary for the night
before. Get the free DCF guide by email at [/guides/dcf/](/guides/dcf/). The DCF also leans on the accounting, so the
free [three-statements guide](/guides/three-statements/) is the next one to read.

Related questions: [enterprise value vs equity value](/questions/enterprise-value-vs-equity-value/),
[how do you get from equity value to enterprise value?](/questions/how-do-you-get-from-equity-value-to-enterprise-value/),
[what is working capital?](/questions/what-is-working-capital/),
[which valuation method gives the highest value?](/questions/which-valuation-method-gives-the-highest-value/),
[what is a football field chart?](/questions/what-is-a-football-field-chart/)

## Sources

- [Finance interview questions, University of Virginia Department of Economics](https://economics.virginia.edu/node/8811)
- [Investment banking interview guide: process and tips (2026), Yale SOM Career Development Office](https://cdo.som.yale.edu/blog/2026/05/01/investment-banking-interview-guide-process-tips-2026/)
- [Terminal value, Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/country/TerminalValue.pdf)
- [Cash is king (notes on estimating cash flows), Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/dcfcf.pdf)
