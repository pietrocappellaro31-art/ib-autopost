---
title: 'The Paper LBO: A Step-by-Step Method With Numbers'
description: "A six-step method for the paper LBO, one full deal worked on paper to 3.1x and 25%, IRR shortcuts, the max-price variant and what moves the return."
category: "lbo"
guide: dcf
updated: 2026-12-14
slug: paper-lbo
checked_by: content/articles/checks/paper-lbo.py
---

# The paper LBO: a step-by-step method

**Short answer:** a paper LBO is a leveraged buyout done with a pen, usually in 5 to 15 minutes. You work out the
price and how much of it is debt, add up the cash the business throws off each year, use that cash to repay debt,
then sell the company at the end. What's left for the equity, divided by what the equity put in, is the multiple.
Turn that into an IRR with a few memorized anchors. Round every number and say every shortcut out loud.

## What an LBO is, and why they test it on paper

Tuck's note on leveraged buyouts defines one as "the acquisition of a company or division of a company with a
substantial portion of borrowed funds." The same note explains the engine: "The bought-out business generates cash
flows that are used to service the debt incurred in its buyout." That's the whole model. Borrow a lot, let the
company pay the debt down, sell it, keep the difference.

Why a pen and not Excel? A private equity guide reposted by Yale SOM's Career Development Office says "LBOs are the
core of private equity investing" and that "Most interviews begin with a time-pressured LBO modeling test, often
giving you less than 60 minutes." A paper LBO checks the same skills with no spreadsheet to hide behind. Banks ask it
too, because analysts build these models for sponsor clients.

## The method in six steps

1. **Write the prompt down.** EBITDA, entry multiple, debt as a multiple of EBITDA, interest rate, tax rate, growth,
   D&A, capex, working capital, holding period, exit multiple. Read it back. Most wrong answers start with a misheard
   input.
2. **Entry.** Enterprise value = EBITDA x entry multiple. Debt = EBITDA x leverage. Your equity is the rest, plus any
   fees.
3. **Yearly cash.** EBITDA, minus D&A, minus interest, gives pre-tax income. Take off tax for net income. Add back
   D&A, subtract capex and any increase in working capital. That's free cash flow to repay debt.
4. **Debt at exit.** Opening debt minus all the free cash flow you've generated.
5. **Exit equity.** Exit EBITDA x exit multiple, minus the debt that's still there.
6. **Returns.** Multiple of money (MOIC) = exit equity / equity in. IRR = MOIC to the power of 1 / years, minus 1,
   which you estimate from anchors.

Two shortcuts make paper LBOs fast, and you'll use them every time. If D&A equals capex and working capital doesn't move, free cash flow equals net
income. And charging interest on the opening debt every year saves you a calculation per year. Say both out loud.

## Worked example 1: the full deal

These numbers are made up for practice. Amounts in $m.

- EBITDA today $100m, bought at 8.0x. Debt 5.0x EBITDA at 10%. Tax 25%.
- EBITDA grows $10m a year. D&A and capex are both $20m a year. No working capital change, no fees.
- Hold for 5 years, exit at 8.0x.

**Entry.** Enterprise value is $100m x 8.0 = $800m. Debt is $100m x 5.0 = $500m. Equity is $800m - $500m = $300m.

**Interest.** $500m x 10% = $50m a year. You're charging it on the opening debt.

**Each year.** Year 1: $110m - $20m - $50m = $40m pre-tax, so net income is $40m x 75% = $30m. Pre-tax income rises
$10m a year with EBITDA, so net income rises $7.5m a year.

| Year | EBITDA | D&A | Interest | Pre-tax income | Net income = free cash flow | Debt at year end |
|---|---|---|---|---|---|---|
| 1 | 110 | 20 | 50 | 40 | 30.0 | 470.0 |
| 2 | 120 | 20 | 50 | 50 | 37.5 | 432.5 |
| 3 | 130 | 20 | 50 | 60 | 45.0 | 387.5 |
| 4 | 140 | 20 | 50 | 70 | 52.5 | 335.0 |
| 5 | 150 | 20 | 50 | 80 | 60.0 | 275.0 |

On paper you won't need every row. Free cash flow is 30, 37.5, 45, 52.5, 60: an even step, so the total is 5 x the
middle year, 5 x $45m = $225m. Debt at exit is $500m - $225m = $275m.

**Exit.** EBITDA of $150m x 8.0 = $1,200m. Equity is $1,200m - $275m = $925m.

**Returns.** $925m / $300m = 3.08x. Over 5 years that's an IRR of 25.3%.

**Where the gain came from.** The equity made $925m - $300m = $625m. EBITDA growth gives ($150m - $100m) x 8.0 =
$400m. The exit multiple equals the entry multiple, so that adds nothing. Debt paydown gives $225m. And $400m + $0m +
$225m = $625m. Being able to split the gain this way is often the follow-up question.

## Turning a multiple into an IRR in your head

When all the money comes back at exit, the IRR depends only on the multiple and the years. Learn five anchors.

| Multiple | Years | IRR |
|---|---|---|
| 2.0x | 3 | 26.0% |
| 2.0x | 5 | 14.9% |
| 2.5x | 5 | 20.1% |
| 3.0x | 3 | 44.2% |
| 3.0x | 5 | 24.6% |

Our 3.08x over 5 years sits just above the 3.0x anchor, so say "about 25%." The exact figure is 25.3%. Between two
anchors, interpolate in a straight line, which slightly understates the true IRR. If they ask how precise
you're being, say that. These anchors break if there's a dividend or a partial exit along the way, because early cash lifts the IRR.

## Worked example 2: what moves the return

Interviewers love "now change one thing." Same deal as above, one input at a time:

| Case | Equity in | Debt at exit | Exit equity | MOIC | IRR |
|---|---|---|---|---|---|
| Base: 5.0x debt, exit 8.0x | 300 | 275.0 | 925.0 | 3.08x | 25.3% |
| Exit at 7.0x | 300 | 275.0 | 775.0 | 2.58x | 20.9% |
| Exit at 9.0x | 300 | 275.0 | 1,075.0 | 3.58x | 29.1% |
| Debt 4.0x, exit 8.0x | 400 | 137.5 | 1,062.5 | 2.66x | 21.6% |

One turn of exit multiple is worth $150m of equity and about 4 points of IRR in each direction. That's why Tuck's
note warns that projections which "rely solely on 'multiple arbitrage' to build enterprise value are suspect." A
careful paper LBO assumes the exit multiple equals the entry multiple, or lower.

Less debt cuts the return even though it leaves you more cash each year. With 4.0x debt, interest falls to $40m, net
income is $7.5m higher every year and debt at exit is only $137.5m. But the equity cheque grows from $300m to $400m, and
the IRR drops from 25.3% to 21.6%. That's leverage doing its job. The cost sits on the other side: Damodaran's slides
on private equity note that "Default risk increase as debt increases as % of value and cash flows."

## Worked example 3: the most you can pay

The other common variant runs backwards: "the fund needs 20% over 5 years. What's the highest price?"

1. A 20% IRR over 5 years means a multiple of 1.2 to the power of 5 = 2.488, call it 2.49x.
2. Keep the debt at $500m, so the yearly cash and the $925m of exit equity don't change.
3. Maximum equity in = $925m / 2.488 = $372m.
4. Maximum enterprise value = $372m + $500m = $872m, which is 8.7x the $100m of EBITDA.

So the fund could pay up to about 8.7x. That isn't much above the 8.0x in the base case. If you're short on time, say the
multiple, get the equity, add the debt. Then flag the catch: at 8.7x in, an exit at 8.0x is multiple contraction,
so the whole return now rests on growth and paydown.

## The refinement: interest on the actual balance

Charging $50m of interest every year ignores the debt you've repaid. Run it on each year's opening balance instead and
interest falls from $50m to $47m, $43m, $38m and $32m. Free cash flow rises to about $255m over the 5 years, debt at
exit falls to about $245m and exit equity rises to about $955m. That's 3.18x and 26.1%, against 3.08x and 25.3% on
paper. The shortcut understates the return a little, which is the right direction to err in. One sentence is enough.

## A walk-through in under 40 seconds

> I'd start with the entry: enterprise value from EBITDA times the multiple, debt from the leverage, and equity as
> the rest plus fees. Then each year I take EBITDA, subtract D&A and interest, tax it, and adjust for capex and
> working capital to get free cash flow, which repays debt. At exit I value the company on exit EBITDA times the
> multiple, subtract the remaining debt, and divide by the equity I put in for the multiple. I'd convert that to an
> IRR using anchors, like 2x in 5 years being about 15%.

That's 93 words, about 37 seconds at a normal pace.

## Mistakes that cost the round

- Forgetting to subtract the debt at exit, so your "equity" is really enterprise value.
- Taking tax off EBITDA instead of off pre-tax income after interest.
- Repaying debt with EBITDA instead of free cash flow.
- Assuming a higher exit multiple when you can't say why.
- Going silent while you calculate. Narrate each step.

## Checklist

- [ ] Say the six steps from memory
- [ ] Redo worked example 1 on paper in under 10 minutes
- [ ] Split the $625m gain into growth, multiple and paydown
- [ ] Recite the five IRR anchors
- [ ] Rerun the deal at 7.0x and 9.0x exit and at 4.0x debt
- [ ] Solve the 20% maximum-price question backwards
- [ ] Time the walk-through: under 40 seconds, without reading

## FAQs

**How long does a paper LBO take in an interview?**
Usually 5 to 15 minutes, depending on how many years and variants the interviewer adds. A full modeling test is a
different thing and can run to an hour or more.

**What IRR counts as good?**
It depends on the fund and the market. Tuck's 2003 note listed a target return of 25 to 40% for equity. Jenkinson,
Kim and Weisbach's 2021 primer on buyouts says the most common hurdle rate in fund agreements is an 8% IRR, the
return investors get before the managers earn carried interest. That's a floor, not a target. In an interview, compare your result with the target in the prompt. More on
[how to estimate IRR in your head](/questions/how-do-you-estimate-irr-in-your-head/).

**Why do sponsors use so much debt?**
Because debt shrinks the equity cheque, so the same gain is a bigger multiple of it, and interest is tax-deductible.
The same primer notes that near-zero rates "have reduced the cost of debt" and pushed buyout prices up, to an average
of 11.4x EBITDA in 2020. See [why private equity firms use debt in an LBO](/questions/why-do-private-equity-firms-use-debt-in-an-lbo/).

**Is a paper LBO asked in banking interviews or only in private equity?**
It's standard in private equity and comes up in banking, especially for groups that cover sponsors. Tuck's note lists
"Steady and predictable cash flow" first among the traits of a good candidate, a useful line for the follow-up on
[what makes a good LBO candidate](/questions/what-makes-a-good-lbo-candidate/).

## Keep going

The free DCF guide covers the other side of the price: what the business is worth on its own cash flows, so you can
tell whether 8.0x is cheap before you work out the return. Get it by email at [/guides/dcf/](/guides/dcf/).

Related questions: [walk me through a paper LBO](/questions/walk-me-through-a-paper-lbo/),
[walk me through an LBO model](/questions/walk-me-through-an-lbo-model/),
[what drives returns in an LBO?](/questions/what-drives-returns-in-an-lbo/),
[IRR vs MOIC](/questions/irr-vs-moic/),
[what are the debt tranches in an LBO?](/questions/what-are-the-debt-tranches-in-an-lbo/),
[how do you use an LBO to value a company?](/questions/how-do-you-use-an-lbo-to-value-a-company/),
[what is a dividend recap?](/questions/what-is-a-dividend-recap/),
[strategic buyer vs financial sponsor](/questions/strategic-buyer-vs-financial-sponsor/)

## Sources

- [Note on Leveraged Buyouts, Tuck School of Business at Dartmouth (2003)](https://cpevc.tuck.dartmouth.edu/uploads/centers/files/LBO_Note_(1).pdf)
- [How to get into private equity, Yale SOM Career Development Office (Leland)](https://cdo.som.yale.edu/blog/2025/01/31/how-to-get-into-private-equity-the-ultimate-guide-2025/)
- [Buyouts: A Primer, Jenkinson, Kim and Weisbach, NBER Working Paper 29502 (2021)](https://nber.org/system/files/working_papers/w29502/w29502.pdf)
- [Private equity slides, Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/privateequity.pdf)
