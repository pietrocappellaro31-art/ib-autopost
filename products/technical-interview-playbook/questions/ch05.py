"""Chapter 5: Leveraged buyouts (61 questions on the site).
Batch 7 (13 Dec 2026): 5.1 to 5.31 (LBO basics, structuring the deal, cash flow and the debt schedule, returns and
paper LBOs). 5.25 is printed in the free sample and keeps the sample's wording; its promised follow-up, the same LBO
at a 9.0x exit, is 5.32.
Batch 8 (14 Dec 2026): 5.32 to 5.61, Chapter 5 complete (a paper LBO year by year, building the model, the balance
sheet at closing, exits, fund economics, take-privates, credit and distress).
Every number is asserted in checks/check_ch05.py. Conventions: 25% tax rate unless a question says otherwise.
Powers are written 1.2^5 or 3^(1/5); build.py sets them as superscripts.
Fields: id, lvl, part, q, a, walk, fu (follow-up), trap, note (region or assumption note)."""

CHAPTER = dict(n=5, title="Leveraged buyouts", planned=61,
               intro="LBO questions test whether you think like an owner who borrows to buy. Know why debt raises "
                     "returns and risk, size the debt the way a lender would, follow the cash from EBITDA to debt "
                     "repayment, and do a paper LBO in your head: entry, exit, multiple of money and IRR.")

IS, CF, BS = "Income statement", "Cash flow statement", "Balance sheet"
A = "LBO basics"
B = "Structuring the deal"
C = "Cash flow and the debt schedule"
D = "Returns and paper LBOs"
E = "A paper LBO, year by year"
F = "Building the LBO model"
G = "The balance sheet at closing"
H = "Exits"
I = "Fund economics"
J = "Take-privates, credit and distress"

Q = [
    # ---------------- Part A: LBO basics ----------------
    dict(id="5.1", lvl="BASIC", part=A,
         q="What is a leveraged buyout?",
         a="An acquisition in which a financial sponsor, usually a private equity firm, buys a company using a large "
           "amount of borrowed money and a smaller amount of its own equity. The debt is raised against the "
           "company's own cash flows and assets, not the sponsor's. Over the holding period, typically several "
           "years, the company's cash flow pays the interest and repays debt, the sponsor works to grow earnings, "
           "and then it sells the company or lists it. The return comes from selling for more than it put in.",
         fu="Why does the company, not the fund, carry the debt? Lenders are repaid from the company's cash flows, "
            "and the fund wants its losses limited to the equity it invested in that one deal."),
    dict(id="5.2", lvl="BASIC", part=A,
         q="Why use debt? A sponsor buys a business for $1,000 and sells it for $1,300 after five years. Compare all "
           "equity with $600 of debt. Ignore interest and interim cash flows for now.",
         a="With all equity, $1,000 becomes $1,300: 1.3x, an IRR of about 5.4%. With $600 of debt, the sponsor puts in "
           "only $400; at the exit it repays the $600 and keeps $700: 1.75x, an IRR of about 11.8%. The same $300 "
           "gain is earned on a smaller cheque. Debt also costs less than equity, and its interest is tax-deductible. "
           "The other side: if the business falls in value, the loss also lands on the smaller cheque, and the "
           "interest must be paid whatever happens.",
         fu="What would interest do to the example? Paying it uses cash that would otherwise repay debt or go to "
            "the sponsor, so the levered return is lower than 11.8%, but still above the unlevered one as long as "
            "the business earns more than the debt costs after tax.",
         note="Interest deductions are capped: in the US, net interest above 30% of adjusted taxable income is not "
              "deductible in the year; the UK's corporate interest restriction caps it at 30% of tax-EBITDA above a "
              "£2m allowance. Heavily levered buyouts can hit both."),
    dict(id="5.3", lvl="BASIC", part=A,
         q="What makes a company a good LBO candidate?",
         a="Stable, predictable cash flow that can service debt: recurring revenue, loyal customers, products that "
           "do not go out of date quickly. Low capital spending needs and modest working capital, so cash reaches "
           "the lenders. A strong market position that protects margins. Room to improve: costs to cut, prices to "
           "raise, add-on acquisitions to make. A sound management team. Assets that lenders can lend against. A "
           "reasonable entry price. And a believable exit: a buyer or an IPO market in five years' time.",
         fu="Which of these matters most? Cash flow stability. A business with volatile cash flow cannot carry much "
            "debt, and without debt there is little leverage to drive the return.",
         trap="Saying \"high growth\". Fast growth that consumes cash, as in many young technology companies, is a "
              "poor fit for heavy debt. Growth helps, but only if it does not eat the cash flow."),
    dict(id="5.4", lvl="BASIC", part=A,
         q="Where do the returns in an LBO come from?",
         a="Three sources. EBITDA growth: higher revenue or margins make the company worth more at the same "
           "multiple. Multiple expansion: selling at a higher multiple of EBITDA than the entry multiple. Debt "
           "paydown: cash flow repays debt, so more of the exit value belongs to the equity. Leverage itself is "
           "not a fourth source of value; it magnifies the three. Interviewers like candidates who say the first "
           "and third are the ones a sponsor controls, while the second depends on the market at exit. See 5.27.",
         fu="Which source is the most reliable? Debt paydown, because it only needs the business to keep "
            "generating cash. Multiple expansion is the least reliable, which is why sponsors usually model an "
            "exit at or below the entry multiple."),
    dict(id="5.5", lvl="BASIC", part=A,
         q="Who are the parties in an LBO and what does each want?",
         a="The sponsor (the private equity firm) invests its fund's equity and wants a high return within the "
           "fund's life. The fund's investors, the limited partners, want returns above what they could earn "
           "elsewhere. The lenders, banks and credit funds, want their interest and their money back, so they "
           "care about cash flow, covenants and security. Management runs the company and usually invests "
           "alongside the sponsor, so they share in the upside. The seller wants the highest price and certainty "
           "that the deal will close.",
         fu="Where do the interests clash? Sponsor and lenders: the sponsor wants more debt and fewer restrictions, "
            "the lenders less risk. Sponsor and seller: price and conditions such as financing certainty."),
    dict(id="5.6", lvl="INTERMEDIATE", part=A,
         q="Why do sponsors look at both IRR and the multiple of money (MOIC)? Compare 2.0x in three years with 2.0x in "
           "seven years.",
         a="MOIC says how much money came back for each dollar invested; IRR says how fast. Doubling money in three "
           "years is an IRR of 2^(1/3) − 1, about 26.0%; doubling it in seven is only about 10.4%. IRR rewards "
           "quick exits, but a quick 2.0x on a small cheque can return less cash than a slower 3.0x, and the fund's "
           "investors ultimately want cash back. So sponsors set both: a common interview rule of thumb is an IRR "
           "of 20% or more and a MOIC of 2.0x to 3.0x over about five years.",
         trap="Treating a high IRR on a short hold as better in all cases. An early exit means the money has to be "
              "reinvested, maybe at a lower return."),

    # ---------------- Part B: structuring the deal ----------------
    dict(id="5.7", lvl="INTERMEDIATE", part=B,
         q="Build the sources and uses. EBITDA is $100 and the purchase price is 9.0x, cash-free and debt-free. Advisory "
           "fees are $15, financing fees $10, and the company needs $10 of cash on its balance sheet. Lenders "
           "provide 5.0x EBITDA of debt.",
         a="Uses: $900 to buy the company (the equity plus refinancing its existing debt), $15 of advisory fees, $10 "
           "of financing fees and $10 of cash, $935 in total. Sources: $500 of debt (5.0x $100), and the sponsor's "
           "equity fills the rest: $935 − $500 = $435, about 46.5% of the total. Sources always equal uses; the "
           "sponsor's equity is the balancing figure.",
         fu="How might the $500 of debt be split? For example into a senior term loan and high-yield notes, with an "
            "undrawn revolving credit facility for working capital. See 5.8.",
         trap="Forgetting the fees and minimum cash. They are funded at closing, mostly by the sponsor's equity, "
              "and lower the return."),
    dict(id="5.8", lvl="INTERMEDIATE", part=B,
         q="What kinds of debt fund an LBO, and how do they differ?",
         a="From safest to riskiest. A revolving credit facility: drawn and repaid as needed for working capital, "
           "secured, the cheapest. Senior secured term loans: secured on the company's assets, floating rate, often "
           "repayable early without penalty; some amortise, others (term loan B) mostly repay at maturity. "
           "Unitranche loans from private credit funds combine senior and junior debt in one loan. High-yield "
           "bonds: often unsecured or second-lien, fixed rate, longer, with call protection. Mezzanine and PIK "
           "notes: subordinated, the most expensive, often with interest paid in more debt instead of cash. The "
           "riskier the layer, the higher the rate and the looser the terms.",
         fu="Why would a sponsor use expensive mezzanine debt? To borrow more than senior lenders will provide "
            "without putting in more equity. See 5.17."),
    dict(id="5.9", lvl="INTERMEDIATE", part=B,
         q="How do lenders decide how much to lend? EBITDA is $100. Lenders allow at most 5.0x leverage and want "
           "EBITDA to cover interest at least 2.0x. Compare an 8% interest rate with 11%.",
         a="They test leverage and coverage, and the tighter one wins. At 8%, $500 of debt (5.0x) costs $40 of "
           "interest, so coverage is $100 / $40 = 2.5x: both tests pass and $500 is available. At 11%, the same $500 "
           "costs $55 and coverage drops to about 1.82x, below 2.0x. The most interest allowed is $100 / 2.0 = $50, "
           "which at 11% supports about $455 of debt, roughly 4.5x. Higher rates shrink how much a buyer can "
           "borrow, which pushes up the equity needed and pulls prices down.",
         fu="What else do lenders look at? Free cash flow after capex and how fast the debt can be repaid, the "
            "value of the assets, the sponsor's track record and how much equity sits below them."),
    dict(id="5.10", lvl="INTERMEDIATE", part=B,
         q="What are management rollover and a management incentive plan?",
         a="Rollover: managers who own shares in the company reinvest part of their sale proceeds into the new "
           "structure instead of taking all of it in cash. It shows they believe in the plan and keeps them aligned "
           "with the sponsor. A management incentive plan gives the team options or shares that pay off only if the "
           "sponsor earns a good return, often a pool of the equity at exit. Both dilute the sponsor at exit, so "
           "the sponsor's return is always lower than the headline return on the whole equity. See 5.30.",
         note="In UK buyouts the team's shares are often called sweet equity: ordinary shares bought cheaply "
              "alongside the sponsor's loan notes or preference shares, so a small investment gives a large share "
              "of the upside."),
    dict(id="5.11", lvl="BASIC", part=B,
         q="What fees come with an LBO, and how do they affect the sponsor?",
         a="Advisory and transaction fees for banks, lawyers and accountants, paid at closing and expensed. "
           "Financing fees to arrange the debt, capitalised and amortised over the life of the loans. In some "
           "deals, monitoring or transaction fees charged by the sponsor to the company, often offset against the "
           "fund's management fee. All of them are funded at closing, mostly with the sponsor's equity, so they "
           "increase the cheque without increasing what the company is worth at exit. See 5.31.",
         fu="Why do models show returns before and after fees? Before fees shows how good the business case is; "
            "after fees shows what the fund really earns."),
    dict(id="5.12", lvl="ADVANCED", part=B,
         q="In the 5.25 deal, the company borrows $200 more in year two and pays it to the sponsor as a dividend. The "
           "extra debt costs $12 a year of interest after tax, so the debt repaid by year five falls by $36. What "
           "happens to IRR and MOIC?",
         a="Exit equity falls from $1,200 to $1,200 − $200 − $36 = $964. The sponsor's cash flows are −$400 today, "
           "+$200 in year two and +$964 in year five. MOIC = ($200 + $964) / $400 = 2.91x, below 3.0x, but the IRR "
           "rises to about 28.2% from about 24.6%, because half the equity came back early. That is a dividend "
           "recapitalisation: it lifts IRR and locks in some return, at the cost of a little MOIC and a more "
           "indebted company.",
         fu="Why might lenders agree? If the company has paid down debt and grown, it can carry more. In weak "
            "credit markets they may not, and the recap fails."),
    dict(id="5.13", lvl="INTERMEDIATE", part=B,
         q="Why doesn't a sponsor fund the deal with as little equity as possible?",
         a="Because lenders will not allow it and the risk would be too high. Lenders cap leverage and coverage "
           "(see 5.9) and want enough equity below them to absorb losses, so they insist on a meaningful "
           "equity cushion; how much depends on the business and on credit markets at the time. More debt also means more interest, "
           "less room for a bad year and a higher chance of breaching covenants or defaulting, which would wipe "
           "out the equity. Rating agencies and regulators also watch very high leverage.",
         fu="When did buyouts use much more debt? Before the 2008 financial crisis, many deals had much thinner "
            "equity cushions, and some of them failed when earnings fell."),

    # ---------------- Part C: cash flow and the debt schedule ----------------
    dict(id="5.14", lvl="INTERMEDIATE", part=C,
         q="An LBO company has EBITDA of $120, D&A of $20, interest of $40, capex of $25 and a $5 increase in working "
           "capital. How much cash is available to repay debt?",
         a="EBIT is $120 − $20 = $100; after $40 of interest, pre-tax income is $60 and tax is $15, so net income is "
           "$45. Cash available for debt repayment = net income $45 + D&A $20 − capex $25 − increase in working "
           "capital $5 = $35. The same result from the top: $120 − $40 − $15 − $25 − $5 = $35. This is levered free "
           "cash flow: after interest, because the lenders must be paid first.",
         trap="Starting from unlevered free cash flow. In an LBO the interest is paid before any debt is repaid, so "
              "the cash available for repayment is levered."),
    dict(id="5.15", lvl="INTERMEDIATE", part=C,
         q="The company in 5.14 has a $400 term loan with 1% mandatory amortisation and a 75% excess cash sweep. How "
           "much debt does it repay this year?",
         a="Mandatory repayment is 1% × $400 = $4. That leaves $35 − $4 = $31 of excess cash, of which 75% goes to "
           "the lenders: $23.25. Total repayment is $4 + $23.25 = $27.25, so the loan falls to $372.75. The rest "
           "of the cash, $7.75, stays in the company or, if allowed, goes to other uses.",
         fu="Why would a sponsor accept a cash sweep? It is the price of cheaper or larger loans, and repaying debt "
            "raises the equity value anyway. Lenders often step the sweep down as leverage falls."),
    dict(id="5.16", lvl="ADVANCED", part=C,
         q="Why is an LBO model circular, and how do you deal with it? Debt starts the year at $500 at 8% and $50 is "
           "repaid during the year.",
         a="Interest depends on the debt balance, the debt repaid depends on cash flow, and cash flow depends on "
           "interest. Charged on the opening balance, interest is $500 × 8% = $40. Charged on the average balance "
           "($500 + $450) / 2 = $475, it is $38, which is more accurate, but the repayment now depends on the "
           "interest that depends on the repayment. Models either use the opening balance to avoid the loop, or "
           "allow iterative calculation in Excel with a switch to break the circularity if it errors.",
         fu="Is the difference material? Usually small for one year, but it compounds over a five-year model, so "
            "banks often model average balances with a circuit breaker."),
    dict(id="5.17", lvl="INTERMEDIATE", part=C,
         q="A $100 PIK note carries 12% interest that is added to the principal each year. What is owed after five "
           "years?",
         a="Payment-in-kind interest is not paid in cash; it compounds. After five years the note is $100 × 1.12^5 = "
           "about $176.23. The company's cash flow is spared, which helps it repay senior debt, but the claim "
           "ahead of the equity grows every year. The interest usually still reduces taxable income as it accrues, "
           "subject to the interest caps.",
         walk=[(IS, "Year one: $12 of PIK interest (12% × $100) is expensed, pre-tax income falls $12, tax falls "
                    "$3 and net income falls $9."),
               (CF, "Net income down $9, add back the $12 of non-cash PIK interest: cash from operations up $3, the "
                    "tax saved."),
               (BS, "Cash up $3. The note grows by the $12 to $112, and retained earnings fall $9, so liabilities "
                    "and equity rise $3. Balanced.")],
         trap="Treating PIK interest as free. It is the most expensive money in the structure; it simply defers "
              "payment to the exit."),
    dict(id="5.18", lvl="INTERMEDIATE", part=C,
         q="In year one the company draws $30 on its revolver to fund a $30 build-up in inventory. Walk through the "
           "statements.",
         a="Nothing hits the income statement; the cash comes in from the revolver and goes out into inventory.",
         walk=[(IS, "No change: buying inventory is not an expense until it is sold, and the drawing is not income."),
               (CF, "Cash from operations falls $30 for the increase in inventory; cash from financing rises $30 for "
                    "the revolver drawing. Net change in cash: $0."),
               (BS, "Inventory up $30, so assets rise $30. Revolver up $30, so liabilities rise $30. Balanced.")],
         fu="Why use the revolver and not the term loan? The revolver is designed for working capital swings that "
            "reverse; the term loan is drawn once at closing."),
    dict(id="5.19", lvl="INTERMEDIATE", part=C,
         q="A company has $500 of debt and a covenant that debt must stay below 6.0x EBITDA. EBITDA falls from $100 "
           "to $80. What happens?",
         a="Leverage rises from 5.0x to $500 / $80 = 6.25x, above the 6.0x covenant, so it is breached unless the "
           "company repays debt first. EBITDA can fall to $500 / 6.0 = about $83.33 before a breach, about 16.7% "
           "below $100. After a breach, lenders can demand repayment, so the company usually negotiates a waiver "
           "or amendment, paying a fee or a higher rate, or the sponsor injects equity to cure it.",
         fu="What are maintenance and incurrence covenants? A maintenance covenant is tested regularly, for example "
            "every quarter. An incurrence covenant is tested only when the company takes an action, such as "
            "borrowing more or paying a dividend. Many large syndicated term loans are covenant-lite, with only "
            "incurrence tests, though the revolver may carry a maintenance test that applies when it is drawn."),
    dict(id="5.20", lvl="INTERMEDIATE", part=C,
         q="A $400 term loan pays SOFR plus 3.5%. Assume SOFR is 4.0%. What is the interest, and what if SOFR rises "
           "by 1%?",
         a="The rate is 4.0% + 3.5% = 7.5%, so interest is $400 × 7.5% = $30 a year. If SOFR rises by 1%, interest "
           "rises by $400 × 1% = $4, $3 after tax, cash that would otherwise repay debt. Floating-rate debt moves "
           "risk onto the borrower, so sponsors often hedge part of it with interest rate swaps or caps. Loans may "
           "also have a floor, a minimum rate for the benchmark.",
         note="SOFR is the US benchmark. Sterling loans use SONIA and euro loans usually use EURIBOR. The rates "
              "here are illustrative."),

    # ---------------- Part D: returns and paper LBOs ----------------
    dict(id="5.21", lvl="BASIC", part=D,
         q="What IRR shortcuts should you know for a paper LBO?",
         a="Memorise a few multiples and periods. 2.0x in three years is about 26%; 2.0x in five years is about 15%; "
           "2.5x in five years is about 20%; 3.0x in five years is about 25%. In general IRR = MOIC^(1/years) − 1. "
           "The rule of 72 helps too: money doubles in about 72 / IRR years, so at 15% about every 4.8 years.",
         fu="How do you estimate an IRR between the anchors? Interpolate: 2.2x in five years sits between 15% and "
            "20%, at about 17%. Precision to a percentage point is enough in an interview."),
    dict(id="5.22", lvl="BASIC", part=D,
         q="A sponsor buys a company with $50 of EBITDA at 8.0x, with 50% debt. EBITDA does not grow, no debt is "
           "repaid and it exits at 8.0x after five years. What is the return?",
         a="Entry enterprise value is $400, with $200 of debt and $200 of equity. At exit the enterprise value is "
           "still $400 and the debt still $200, so the equity is $200: 1.0x, an IRR of 0%. Leverage on its own does "
           "not create a return. It only magnifies growth, debt paydown or multiple expansion, and here there are "
           "none: the cash flow all went to interest.",
         trap="Thinking a highly levered deal must earn a high return. With no growth and no paydown, leverage only "
              "adds risk."),
    dict(id="5.23", lvl="INTERMEDIATE", part=D,
         q="Paper LBO: EBITDA $100, entry at 8.0x with 5.0x debt. By year three EBITDA is $130 and $150 of debt has "
           "been repaid. Exit at 8.0x in year three. What are MOIC and IRR?",
         a="Entry: enterprise value $800, debt $500, equity $300. Exit: enterprise value $130 × 8.0x = $1,040, debt "
           "$500 − $150 = $350, equity $690. MOIC = $690 / $300 = 2.3x. IRR = 2.3^(1/3) − 1, about 32.0%. From "
           "the shortcuts: 2.0x in three years is 26%, so 2.3x being a little above 30% makes sense.",
         fu="How much of the $390 gain came from each source? EBITDA growth $30 × 8.0x = $240 and debt paydown $150. "
            "See 5.27."),
    dict(id="5.24", lvl="ADVANCED", part=D,
         q="A sponsor invests $400 of equity, expects $300 of debt to remain at the exit in five years and assumes a "
           "10.0x exit multiple. It needs a 20% IRR. What EBITDA must the company reach?",
         a="A 20% IRR over five years means 1.2^5 = about 2.49x, so the equity must be worth $400 × 1.2^5 = about "
           "$995.33 at exit. Add the $300 of debt: the enterprise value must be about $1,295.33. At 10.0x, EBITDA "
           "must reach about $129.53. Working backwards like this tells the sponsor whether the plan is realistic "
           "before it commits.",
         fu="What if the exit multiple is 9.0x? EBITDA would have to reach about $143.93, so the deal leans much "
            "harder on growth."),
    dict(id="5.25", lvl="INTERMEDIATE", part=D,
         q="Paper LBO: EBITDA $100, entry at 10.0x, 60% debt. After 5 years EBITDA is $150, cumulative debt paydown "
           "is $300 and exit is at 10.0x. What are MOIC and IRR?",
         a="Entry EV $1,000; debt $600; equity $400 (ignoring fees). Exit EV $1,500; remaining debt $300; exit "
           "equity $1,200. MOIC = 1,200 / 400 = 3.0x. IRR = 3^(1/5) − 1, about 24.6%. Check with the shortcut: "
           "3.0x in five years is roughly 25%.",
         fu="What if the exit multiple is 9.0x? See 5.32. Always state your assumptions aloud (no fees, no interim "
            "dividends, no management dilution) and then say how fees or a management pool would trim the "
            "result."),
    dict(id="5.26", lvl="INTERMEDIATE", part=D,
         q="Same entry as 5.25, but the sponsor sells in year three, when EBITDA is $130 and $180 of debt has been "
           "repaid. Exit at 10.0x. Which exit is better?",
         a="Exit enterprise value is $1,300, debt $600 − $180 = $420, equity $880. MOIC = $880 / $400 = 2.2x and IRR "
           "= 2.2^(1/3) − 1, about 30%. The early exit has the higher IRR (about 30% against about 24.6%) but the "
           "lower MOIC (2.2x against 3.0x). Which is better depends on what the fund can do with the money from "
           "year three: if it can reinvest at a high return, the early exit; if not, holding on returns more cash.",
         fu="Why do funds often sell earlier than the model's base case? IRR drives the headline track record, and "
            "a good offer today removes the risk of the next two years."),
    dict(id="5.27", lvl="INTERMEDIATE", part=D,
         q="Break down the $800 equity gain in 5.25 by source.",
         a="EBITDA growth: $50 more EBITDA at the 10.0x multiple is $500. Multiple expansion: entry and exit are both "
           "10.0x, so $0. Debt paydown: $300. Total $500 + $0 + $300 = $800, the gain from $400 to $1,200. So "
           "62.5% of the gain came from growth and 37.5% from paydown.",
         fu="How would you show multiple expansion if the exit were 11.0x? Value the exit EBITDA at the change in "
            "multiple: $150 × 1.0x = $150 more, and keep EBITDA growth measured at the entry multiple, so the "
            "three parts still add up."),
    dict(id="5.28", lvl="ADVANCED", part=D,
         q="What if the 5.25 deal used 70% debt and the same $300 of debt were repaid?",
         a="Entry debt $700, equity $300. Exit: $1,500 − ($700 − $300) = $1,100 of equity. MOIC = $1,100 / $300 = "
           "about 3.67x, IRR about 29.7%, up from 24.6%. More debt raises the return on a smaller cheque. But the "
           "assumption is generous: $100 more debt costs more interest, so less debt would be repaid, and the "
           "company has less room if EBITDA disappoints. The return gain is partly the reward for more risk.",
         trap="Holding debt paydown constant as leverage rises. A careful answer notes that higher interest cuts "
              "the cash available to repay debt."),
    dict(id="5.29", lvl="INTERMEDIATE", part=D,
         q="In 5.25, what if EBITDA reaches only $120 by year five, with the same $300 of paydown and a 10.0x exit?",
         a="Exit enterprise value $1,200, debt $300, equity $900. MOIC = $900 / $400 = 2.25x, IRR about 17.6%. A "
           "$30 shortfall in EBITDA, 20% of the $150 plan, cuts the equity value by $300, 25%, because the debt "
           "does not shrink when the business does. That is leverage working in reverse.",
         fu="What would a sponsor do if the plan slipped like this? Hold longer to grow into the price, cut costs, "
            "make add-on acquisitions, or accept a lower return."),
    dict(id="5.30", lvl="INTERMEDIATE", part=D,
         q="In 5.25, management's incentive pool is 10% of the exit equity. What does the sponsor earn?",
         a="Management takes 10% × $1,200 = $120, so the sponsor receives $1,080. MOIC = $1,080 / $400 = 2.7x, IRR "
           "about 22.0%, down from about 24.6%. If instead the pool were 10% of the gain, management would take "
           "$80, and the sponsor would receive $1,120, 2.8x and about 22.9%.",
         fu="Why tie the pool to the gain or to return hurdles? So management is paid only for value created, "
            "not for the equity the sponsor put in. Many plans pay more as the sponsor's return clears higher "
            "hurdles."),
    dict(id="5.31", lvl="INTERMEDIATE", part=D,
         q="In 5.25, the sponsor also pays $30 of fees at entry, funded with equity. What happens to the returns, "
           "with and without the 10% pool from 5.30?",
         a="The equity cheque rises to $400 + $30 = $430, but the exit equity is still $1,200. MOIC = $1,200 / $430 "
           "= about 2.79x, IRR about 22.8%. With the pool too, the sponsor receives $1,080 on $430: about 2.51x and "
           "an IRR of about 20.2%. Together, fees and the management pool take the headline 24.6% down by more than "
           "four points, which is why 5.25 asks you to state those assumptions aloud.",
         trap="Adding the fees to enterprise value and then also to equity. Fees are a use of funds paid by the "
              "sponsor; they do not make the company worth more."),
    dict(id="5.32", lvl="INTERMEDIATE", part=D,
         q="The 5.25 deal exits at 9.0x instead of 10.0x. What are MOIC and IRR?",
         a="Exit enterprise value is $150 × 9.0x = $1,350. Debt is still $300, so exit equity is $1,050. MOIC = "
           "$1,050 / $400 = 2.625x and IRR = 2.625^(1/5) − 1, about 21.3%, down from about 24.6%. One turn of "
           "multiple on $150 of EBITDA is $150 of value, and all of it comes off the equity: the gain falls from "
           "$800 to $650, which is $500 of growth plus $300 of paydown less $150 of multiple contraction.",
         fu="What exit multiple still gives a 20% IRR? The equity must reach $400 × 1.2^5, about $995.33, so the "
            "enterprise value must be about $1,295.33: about 8.64x the $150 of EBITDA. See 5.24.",
         trap="Changing the entry multiple too. The entry price has been paid; only the exit multiple moves."),

    # ---------------- Part E: a paper LBO, year by year ----------------
    dict(id="5.33", lvl="INTERMEDIATE", part=E,
         q="A sponsor buys a company with $100 of EBITDA at 8.0x, funded with 5.0x debt at 8% and the rest in equity "
           "(ignore fees). EBITDA grows by $10 a year, D&A and capex are both $15 a year, working capital does not "
           "change and the tax rate is 25%. Interest is charged on the opening balance and every dollar of free cash "
           "flow repays debt. What happens in year one?",
         a="Entry: enterprise value $800, debt $500, equity $300. Year one: EBITDA of $110 less $15 of D&A is EBIT of "
           "$95. Interest is $500 × 8% = $40, so pre-tax income is $55, tax $13.75 and net income $41.25. Add back "
           "the $15 of D&A and take off $15 of capex: $41.25 of free cash flow, all of it used to repay debt. Debt "
           "ends the year at $458.75 and leverage falls from 5.0x to about 4.17x ($458.75 / $110), because debt "
           "falls and EBITDA rises at the same time.",
         fu="Why does net income equal free cash flow here? D&A and capex are equal and working capital does not "
            "move, so the add-back and the spending cancel. In most real models they do not."),
    dict(id="5.34", lvl="INTERMEDIATE", part=E,
         q="Carry the 5.33 deal through to year five. What does the debt schedule look like?",
         a="Each year the opening debt is lower, so interest falls and more cash goes to repayment. Interest runs at "
           "about $40.0, $36.7, $32.6, $27.7 and $21.8; free cash flow at $41.25, then about $51.2, $61.8, $73.0 and "
           "$84.9; and debt ends each year at $458.75, then about $407.5, $345.7, $272.7 and $187.8. In total about "
           "$312.2 of the $500 is repaid. Leverage falls from 5.0x to about 4.2x, 3.4x, 2.7x, 1.9x and 1.3x, so it "
           "drops below 3.0x during year three.",
         fu="Why does repayment speed up? Two effects compound: EBITDA grows, and every dollar repaid saves 8% "
            "interest, 6% after tax, in every later year.",
         trap="Holding interest at the entry level of $40 for five years. That understates the paydown by more "
              "than $30 here."),
    dict(id="5.35", lvl="INTERMEDIATE", part=E,
         q="The 5.33 deal exits at 8.0x in year five. What are MOIC and IRR?",
         a="Exit enterprise value is $150 × 8.0x = $1,200. Less about $187.8 of debt, the exit equity is about "
           "$1,012.2. MOIC = $1,012.2 / $300, about 3.37x, and IRR = 3.37^(1/5) − 1, about 27.5%. Sanity check with "
           "the shortcuts: 3.0x in five years is about 25%, so a little more than 3.0x landing in the high 20s makes "
           "sense. See 5.21."),
    dict(id="5.36", lvl="INTERMEDIATE", part=E,
         q="Break down the 5.35 gain by source.",
         a="The equity grows from $300 to about $1,012.2, a gain of about $712.2. EBITDA growth: $50 more EBITDA at "
           "the 8.0x entry multiple is $400. Multiple expansion: none, entry and exit are both 8.0x. Debt paydown: "
           "about $312.2. $400 + $0 + $312.2 = $712.2. Growth gives about 56% of the gain and paydown about 44%. In "
           "5.27, growth gave 62.5%: at a lower multiple each extra dollar of EBITDA is worth less, so paydown "
           "carries more of the return.",
         fu="Why can paydown be the safer source? It needs only steady cash, not a buyer willing to pay for "
            "growth at the exit."),
    dict(id="5.37", lvl="INTERMEDIATE", part=E,
         q="Sensitise the 5.35 returns to an exit at 7.0x and at 9.0x.",
         a="Debt at exit is about $187.8 whatever the multiple, so each turn on $150 of EBITDA moves the exit equity "
           "by $150 and the MOIC by $150 / $300 = 0.5x. At 7.0x: equity about $862.2, 2.87x, IRR about 23.5%. At "
           "8.0x: about $1,012.2, 3.37x, about 27.5%. At 9.0x: about $1,162.2, 3.87x, about 31.1%. In a model this "
           "is a data table with exit multiples across the top and a second driver down the side. See 5.43.",
         fu="Why are the IRR steps uneven, 4.0 points then 3.6? IRR is the fifth root of MOIC, so each extra 0.5x "
            "adds a little less to it."),
    dict(id="5.38", lvl="ADVANCED", part=E,
         q="In 5.33, what if the debt costs 10% instead of 8%?",
         a="Year-one interest rises from $40 to $50, $7.50 more after tax, so less debt is repaid, which raises the "
           "next year's interest too. Debt at exit is about $223.1 instead of about $187.8, about $35.3 higher, and "
           "the exit equity is about $976.9: 3.26x and an IRR of about 26.6%, against about 27.5%. Two points on "
           "the rate cost under one point of IRR here because the business repays debt quickly; with more debt or "
           "slower growth the hit is larger.",
         fu="Does the rate change the entry as well? Often. At 10% lenders' coverage tests may cap the debt below "
            "5.0x (see 5.9), so the sponsor needs more equity or must pay less."),
    dict(id="5.39", lvl="ADVANCED", part=E,
         q="Rerun 5.33 at the same price with 4.0x and with 6.0x of debt. What happens to returns and risk?",
         a="At 4.0x: debt $400 and equity $400. Less interest means faster paydown, and debt is down to about $54.0 "
           "by year five. Exit equity is about $1,146.0: 2.86x and about 23.4%. At 6.0x: debt $600 and equity $200. "
           "Debt at exit is about $321.7 and exit equity about $878.3: 4.39x and about 34.4%. More debt lifts the "
           "return on a smaller cheque, as in 5.28. The cost is risk: at 6.0x, year-one interest is $48 against $110 "
           "of EBITDA, coverage of about 2.3x, and a fall in EBITDA leaves much less room before a covenant breach. "
           "See 5.19.",
         trap="Quoting only the IRR. At 6.0x the equity is a thin slice of an $800 company, and a modest miss on "
              "EBITDA can wipe it out."),

    # ---------------- Part F: building the LBO model ----------------
    dict(id="5.40", lvl="BASIC", part=F,
         q="Walk me through an LBO model.",
         a="Five steps. First, the transaction: purchase price, the debt and equity that fund it, and the sources "
           "and uses. Second, the operating model: revenue, EBITDA, D&A, capex and working capital for about five "
           "years. Third, the debt schedule: interest, mandatory repayment and the cash sweep, linked to the cash "
           "flow and back. Fourth, the exit: an exit multiple on final-year EBITDA, less the remaining net debt, "
           "gives the exit equity. Fifth, returns: IRR and MOIC for the sponsor, then sensitivity tables on the "
           "drivers that matter. Fuller models also adjust the target's balance sheet at closing and project all "
           "three statements.",
         fu="How is that different from a DCF? A DCF asks what the business is worth at a given discount rate. An "
            "LBO model asks what return a buyer earns at a given price, or what it can pay for a target return. "
            "See 5.59."),
    dict(id="5.41", lvl="INTERMEDIATE", part=F,
         q="What goes on the assumptions tab of an LBO model, and how should it be laid out?",
         a="Transaction: entry multiple or price, closing date, fees and minimum cash. Financing: each tranche's size "
           "(often a multiple of EBITDA), rate, floor, amortisation, maturity, fees and the cash sweep. Operating "
           "cases: revenue growth, margins, D&A, capex and working capital, often with a switch between a base, an "
           "upside and a downside case. Exit: year and multiple. Keep every input in one place and in one colour "
           "(blue for hard-coded inputs and black for formulas is the common convention), never type a number into "
           "a formula, and label every unit.",
         trap="Hiding an assumption inside a formula, such as =B12*1.05. Nobody can find it, sensitise it or check "
              "it."),
    dict(id="5.42", lvl="ADVANCED", part=F,
         q="How do you build the debt schedule so the cash goes to the right place?",
         a="Start with the cash available for debt repayment: opening cash, less the minimum cash the company must "
           "keep, plus the year's levered free cash flow. Pay mandatory amortisation first. If what is left is "
           "negative, draw the revolver, up to its limit. If it is positive, repay any revolver balance, then sweep "
           "the agreed share of the rest into the term loans in order of seniority. In Excel the optional repayment "
           "is a MIN of the cash available and the loan balance, and the revolver drawing a MAX of zero and the "
           "shortfall, so no balance goes negative. Interest then runs off the opening or average balance. See 5.15 "
           "and 5.16.",
         fu="Why repay the revolver before the term loans? Credit agreements usually require it, and an undrawn "
            "revolver is the company's cushion for a bad quarter."),
    dict(id="5.43", lvl="INTERMEDIATE", part=F,
         q="Which sensitivity tables belong in an LBO model, and how are they built?",
         a="Two-way tables on the inputs that matter most and are least certain: entry multiple against exit "
           "multiple; leverage against exit multiple; EBITDA growth or margin against exit multiple; and exit year "
           "against exit multiple, which shows the IRR and MOIC trade-off from 5.26. In Excel they are data tables, "
           "which rerun the model for each pair of inputs. Show both IRR and MOIC, highlight the base case, and "
           "check that the base-case cell matches the returns tab.",
         fu="Why can a data table misbehave? Its input cells must sit on the same sheet as the table, and it slows "
            "a large model, so many people set Excel to calculate automatically except for data tables and "
            "recalculate the tables before checking them."),
    dict(id="5.44", lvl="INTERMEDIATE", part=F,
         q="How do you check an LBO model before you send it?",
         a="Sources equal uses. The balance sheet balances in every year, including at closing after the deal "
           "adjustments. Cash never falls below the minimum and no debt balance goes negative. The change in cash on "
           "the cash flow statement matches the balance sheet. The IRR roughly agrees with MOIC^(1/years) − 1. "
           "Returns move the right way when you flex an input: a higher exit multiple raises the IRR, more interest "
           "lowers it. And the circularity switch works both ways without errors.",
         trap="Checking only that the balance sheet balances. A plug can make it balance while the cash flows are "
              "wrong."),
    dict(id="5.45", lvl="BASIC", part=F,
         q="What does an LBO modelling test look like, and how do you prepare?",
         a="Formats vary by firm and role. Some interviews ask for a paper LBO with pen and paper; others set a timed "
           "case in Excel, from a short build to several hours, or a take-home case with a short write-up. Prepare by "
           "building a full model from a blank sheet more than once, until you can lay out the assumptions, "
           "operating model, debt schedule and returns without a template, and by practising paper LBOs until you "
           "land within a point or two of the IRR. Under time pressure, finish a simple model that works before "
           "adding detail.",
         trap="Spending the first half of the test on formatting. A plain model that calculates returns beats a "
              "beautiful one that does not."),

    # ---------------- Part G: the balance sheet at closing ----------------
    dict(id="5.46", lvl="ADVANCED", part=G,
         q="A target has $450 of assets, $200 of debt and $250 of equity. A sponsor buys it for an $800 enterprise "
           "value, cash-free and debt-free, refinances the debt, pays $10 of financing fees and $15 of advisory fees, "
           "and raises $500 of new debt. Build the closing balance sheet, assuming no fair value write-ups.",
         a="The equity purchase price is $800 − $200 = $600. Uses: $600 for the shares, $200 to repay the old debt "
           "and $10 and $15 of fees, $825 in total. Sources: $500 of new debt and $325 of sponsor equity. Goodwill is "
           "the price paid above the net assets acquired: $600 − $250 = $350. The old debt and old equity disappear. "
           "Closing balance sheet: the $450 of assets, $350 of goodwill and $10 of capitalised financing fees, $810 "
           "in total; $500 of new debt, and equity of $325 less the $15 of advisory fees expensed at closing, $310. "
           "$500 + $310 = $810, so it balances. See 4.29.",
         note="Interview models often show financing fees as an asset. Under US GAAP and IFRS, fees on a term loan "
              "are usually deducted from the loan's carrying amount instead: debt of $490 and total assets of $800. "
              "The equity is $310 either way."),
    dict(id="5.47", lvl="ADVANCED", part=G,
         q="Same deal as 5.46, but $100 of the target's PP&E is written up to fair value in a stock deal, with a "
           "25% tax rate. What changes?",
         a="In a stock deal the tax basis does not step up, so the $100 write-up creates a deferred tax liability of "
           "$25. The net assets acquired rise by $100 − $25 = $75, so goodwill falls to $600 − ($250 + $75) = $275. "
           "Assets: $450 + $100 + $275 + $10 = $835. Liabilities: $500 of debt plus the $25 deferred tax liability, "
           "$525. Equity is still $310, and $525 + $310 = $835. The write-up changes the mix of assets and future "
           "book earnings, not the cash the sponsor paid. See 4.31 and 4.32.",
         fu="Does the write-up change the LBO's returns? Not in a stock deal: the extra depreciation is not "
            "deductible, so cash tax and the cash that repays debt are unchanged."),
    dict(id="5.48", lvl="INTERMEDIATE", part=G,
         q="The headline price is an $800 enterprise value, cash-free and debt-free, on a normal level of working "
           "capital. At closing the target has $30 of cash, $200 of debt, and working capital $10 below the agreed "
           "normal level. What does the seller receive for the shares?",
         a="Start from the enterprise value and adjust to what is actually delivered: $800 + $30 of cash − $200 of "
           "debt − $10 working capital shortfall = $620. Cash-free and debt-free means the buyer pays for the "
           "business, then the price moves dollar for dollar with the cash and debt left in it. "
           "The working capital adjustment stops a seller from collecting receivables early or delaying payments "
           "to take out cash before closing.",
         note="US deals usually use completion accounts: the adjustments are calculated after closing and the price "
              "is trued up. UK and European deals often use a locked box instead: the price is fixed on a past "
              "balance sheet, and the seller promises that no value has leaked out since, for example through "
              "dividends or fees."),

    # ---------------- Part H: exits ----------------
    dict(id="5.49", lvl="BASIC", part=H,
         q="How can a sponsor exit an LBO?",
         a="A sale to a strategic buyer, which may pay more because it can count synergies. A sale to another "
           "sponsor, a secondary buyout. An IPO, then selling the remaining shares over time. A dividend "
           "recapitalisation, which returns cash without selling (see 5.12). A sale to a continuation fund managed "
           "by the same sponsor (see 5.52). And if the deal fails, the lenders take the company. The right route "
           "depends on market conditions, the size and shape of the business and how much time is left in the "
           "fund's life."),
    dict(id="5.50", lvl="ADVANCED", part=H,
         q="In the 5.25 deal the company lists instead of being sold. The sponsor sells 25% of its shares in the IPO "
           "in year five for $300 and the other 75% a year later for $975. Compare the returns with the $1,200 sale.",
         a="The IPO values the equity at $300 / 25% = $1,200, the same as the sale, and the later sale implies "
           "$975 / 75% = $1,300. Cash flows: −$400 today, +$300 in year five and +$975 in year six. MOIC = $1,275 / "
           "$400, about 3.19x, above 3.0x, but the IRR is about 22.4%, below the 24.6% of the full sale, because "
           "most of the money comes back a year later. Sponsors rarely sell everything at the IPO: the market can "
           "absorb only part of a large stake, and a lock-up, often around six months, blocks further sales for a "
           "while.",
         trap="Treating the IPO price as the exit value of the whole stake. The rest is sold later at whatever the "
              "share price is then, which can be lower."),
    dict(id="5.51", lvl="INTERMEDIATE", part=H,
         q="Why would one private equity firm buy a company from another?",
         a="The buyer believes it can still earn its target return. It may have a different plan, such as add-on "
           "acquisitions, a new market or sector expertise. The company may also be able to borrow again: it is "
           "larger and has repaid debt, so re-levering restarts the paydown engine. The seller gets a quick, clean "
           "exit for cash, which helps when its fund is near the end of its life. The criticism is that the easy "
           "gains have often been taken already, and investors who sit in both funds pay two sets of fees for the "
           "same company."),
    dict(id="5.52", lvl="ADVANCED", part=H,
         q="What is a continuation fund, and why is it controversial?",
         a="A new vehicle, managed by the same sponsor, that buys one or more companies from an older fund nearing "
           "the end of its life. The old fund's investors choose to take cash or roll into the new vehicle, and new "
           "secondary investors fund those who sell. It lets the sponsor keep a company it believes has more to give "
           "without a forced sale. The controversy is the conflict of interest: the sponsor sits on both sides, "
           "influences the price and usually earns new fees and carry. So these deals typically come with a price "
           "tested by a third party, through a competitive process run by an adviser or a fairness opinion, and the "
           "approval of the fund's investor advisory committee.",
         fu="Why would an investor roll? If it trusts the plan and the price, it keeps exposure to a company it "
            "already knows, often on improved terms."),
    dict(id="5.53", lvl="INTERMEDIATE", part=H,
         q="Why does a strategic buyer often outbid a sponsor at the exit, and when does the sponsor win?",
         a="A strategic can pay for synergies, often has a lower cost of capital and has no fixed holding period, so "
           "it can justify a higher price. A sponsor is capped by its target return and the debt it can raise (see "
           "4.67). The sponsor wins when strategics are absent (antitrust problems, weak balance sheets, a business "
           "that fits no one), when credit is cheap and plentiful, when management prefers a sponsor, or when speed "
           "and certainty matter most to the seller."),

    # ---------------- Part I: fund economics ----------------
    dict(id="5.54", lvl="BASIC", part=I,
         q="How does a private equity firm make money?",
         a="Two ways. A management fee: a percentage of the money investors committed, or later of the money "
           "invested, paid every year to run the firm; the traditional figure is about 2%, and large funds often "
           "charge less. Carried interest: a share of the fund's profits, traditionally 20%, usually paid only after "
           "investors have their money back plus a preferred return, the hurdle, often 8% a year. Terms vary by "
           "fund. The firm's partners also invest their own money alongside the investors. In a successful fund the "
           "carry is the larger prize, which ties the firm to returns rather than to size.",
         fu="Who are the investors? Limited partners: pension funds, insurers, endowments, sovereign wealth funds, "
            "family offices and funds of funds. The firm is the general partner."),
    dict(id="5.55", lvl="ADVANCED", part=I,
         q="A fund invests $100 of investors' money and returns $250 five years later. Terms: an 8% compounding "
           "preferred return, a full catch-up for the firm, then 80/20. How is the $250 split? Ignore management "
           "fees.",
         a="In order. Return of capital: investors get their $100 back. Preferred return: $100 × (1.08^5 − 1), about "
           "$46.93, also to investors. Catch-up: the firm takes 100% of the next distributions until it holds 20% of "
           "the profit paid so far, $46.93 / 4, about $11.73. The rest, about $91.33, is split 80% to investors "
           "(about $73.07) and 20% to the firm (about $18.27). The firm's carry is $11.73 + $18.27 = $30.00, exactly "
           "20% of the $150 profit, and investors receive $220.",
         note="Illustrative terms; real ones vary. This is a whole-fund (European) waterfall with all the money in "
              "on day one and out in year five. A deal-by-deal (American) waterfall pays carry as each deal is sold, "
              "usually with a clawback if later deals lose money."),
    dict(id="5.56", lvl="INTERMEDIATE", part=I,
         q="Why do a fund's investors earn less than the fund's deals? Use 5.55.",
         a="Gross returns are what the deals make; net returns are what investors keep after carry and fees. In "
           "5.55 the deals turn $100 into $250: 2.5x, an IRR of about 20.1% over five years. Investors keep $220: "
           "2.2x, about 17.1%. Management fees, ignored here, widen the gap further, which is why investors compare "
           "funds on net returns."),
    dict(id="5.57", lvl="INTERMEDIATE", part=I,
         q="In the 5.55 fund, what if it returns only $140? And $160?",
         a="At $140 investors take everything: their $100 back plus $40, short of the $46.93 preferred return, so "
           "the firm earns no carry. At $160 investors get $100 and $46.93, the catch-up takes the next $11.73, and "
           "the last $1.33 is split 80/20: about $1.07 to investors and $0.27 to the firm. The firm ends with $12.00, "
           "20% of the $60 profit. The hurdle protects investors from paying carry on mediocre results; the catch-up "
           "means that once the fund clears it, the firm's share is the full 20%."),

    # ---------------- Part J: take-privates, credit and distress ----------------
    dict(id="5.58", lvl="INTERMEDIATE", part=J,
         q="A sponsor offers a 30% premium for a listed company whose unaffected share price is $40. It has 50 million "
           "diluted shares at the offer price, $400 million of net debt and $300 million of EBITDA. What is the price, "
           "and what is different about a take-private?",
         a="The offer is $40 × 1.3 = $52 a share, so the equity value is $52 × 50 million = $2.6 billion and the "
           "enterprise value $3.0 billion, 10.0x EBITDA. What differs from buying a private company: the price must "
           "beat the market by enough to win shareholders over, the board needs advice that the price is fair, "
           "everything is disclosed publicly, and the sponsor works from public information plus the diligence the "
           "board allows. In the US the deal is usually a merger approved by a shareholder vote, or a tender offer "
           "followed by a merger; a go-shop clause may let the board look for a better offer for a few weeks after "
           "signing.",
         note="In the UK, take-privates follow the Takeover Code. Most run as a scheme of arrangement, which needs "
              "75% by value of the shares voted at a court meeting, a majority in number of those voting and the "
              "court's sanction, and the bidder's financial adviser must confirm that the cash to pay is available "
              "when the firm offer is announced."),
    dict(id="5.59", lvl="ADVANCED", part=J,
         q="Why do LBO values fall when credit tightens? Take 4.67 (exit EBITDA $140 at 9.0x, a 20% IRR), but lenders "
           "now offer $400 instead of $500. Assume the same $250 is still repaid.",
         a="The exit equity rises to $1,260 − ($400 − $250) = $1,110, but the sponsor must fund more of the price "
           "itself. The most it can invest is $1,110 / 1.2^5, about $446.08, so the most it can pay is about "
           "$846.08, roughly 8.5x EBITDA, against about $905.90 with $500 of debt: about $60 less. That is why the "
           "LBO bar in a football field, what a financial buyer could pay for its target return, moves with credit "
           "markets. It is often read as a floor: if the market valued the company far below it, a sponsor could "
           "step in and still earn its return.",
         fu="What else raises the LBO value? Cheaper debt, a higher exit multiple, faster growth or a lower target "
            "return."),
    dict(id="5.60", lvl="ADVANCED", part=J,
         q="An LBO company has $600 of debt. EBITDA falls to $60 and similar companies are valued at 7.0x. What is "
           "the equity worth, and what happens next?",
         a="Enterprise value is about $60 × 7.0x = $420, less than the $600 of debt, so the equity is worth nothing "
           "on paper and the lenders would recover about 70% of face value. Leverage is 10.0x, so covenants are "
           "almost certainly breached. The options: an amendment that buys time (waivers, longer maturities, "
           "interest paid in kind), new equity from the sponsor if it believes in a recovery, or a restructuring in "
           "which lenders swap part of their debt for the equity and the sponsor loses control. The restructuring "
           "chapter later in this book goes further.",
         trap="Saying the sponsor must put in more money. Its loss is limited to the equity it invested; it adds "
              "more only if it judges the recovery worth paying for."),
    dict(id="5.61", lvl="INTERMEDIATE", part=J,
         q="You have two minutes for a paper LBO. What is your method?",
         a="Write the givens down first. One, entry: enterprise value, debt and the equity cheque, and say what you "
           "ignore (fees, minimum cash). Two, cash: EBITDA each year less interest, taxes, capex and working "
           "capital, rounded, and add up the debt repaid. Three, exit: final EBITDA times the exit multiple, less the "
           "remaining debt. Four, returns: MOIC, then IRR from the shortcuts (see 5.21), to the nearest point or "
           "two. Five, one sentence on what drives the result and one risk. Talk while you write, so the interviewer "
           "can follow and help if you go off track."),
]
