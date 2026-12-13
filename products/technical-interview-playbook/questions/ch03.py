"""Chapter 3: Valuation: comps, precedents, DCF and WACC (88 questions on the site).
Batch 4 (13 Dec 2026): 3.1 to 3.50. Batch 5 (13 Dec 2026): 3.51 to 3.88 (DCF judgement, WACC and its inputs,
putting the valuation together; 3.70 keeps the free sample wording).
Every number is asserted in checks/check_ch03.py. Conventions: 25% tax rate unless a question says otherwise.
3.32, 3.46 and 3.70 are printed in the free sample and keep the sample's wording.
Powers are written with ^ (1.08^5); the builder sets them as superscripts.
Fields: id, lvl, part, q, a, walk (unused here), fu (follow-up), trap, note (region or assumption note)."""

CHAPTER = dict(n=3, title="Valuation: comps, precedents, DCF and WACC", planned=88,
               intro="Every valuation question comes back to three methods and one discount rate. Know what each "
                     "method measures and why their answers differ, build unlevered free cash flow without notes, "
                     "walk a DCF from the first cash flow to the share price, and test your terminal value before "
                     "an interviewer does.")

A = "The valuation methods"
B = "Trading comparables"
C = "Precedent transactions"
D = "Unlevered free cash flow"
E = "The DCF, step by step"
F = "Terminal value"
G = "What moves a DCF"
H = "WACC and its inputs"
I = "Putting the valuation together"

Q = [
    # ---------------- Part A: the methods ----------------
    dict(id="3.1", lvl="BASIC", part=A,
         q="What are the main ways to value a company?",
         a="Three are used in almost every pitch and fairness analysis. Trading comparables value the company at the "
           "multiples similar listed companies trade at today. Precedent transactions value it at the multiples paid "
           "to buy similar companies in the past. A discounted cash flow analysis values it on its own projected cash "
           "flows. The first two are relative valuation, the third is intrinsic. Around them sit others used when the "
           "situation calls for it: an LBO analysis (what a financial buyer could pay), sum-of-the-parts for "
           "companies with distinct divisions, liquidation value for distressed companies, and dividend discount "
           "models for banks and insurers.",
         fu="Which would you trust most? None on its own. Bankers show several side by side and look for where they "
            "overlap. See 3.4."),
    dict(id="3.2", lvl="BASIC", part=A,
         q="Which valuation method usually gives the highest value, and which the lowest?",
         a="Precedent transactions usually come out highest, because the multiples include a control premium and "
           "often some of the buyer's expected synergies. Trading comparables reflect the price of small minority "
           "stakes, with no premium, so they usually sit lower. The DCF can land anywhere: it is the most sensitive to "
           "assumptions, so its range is often the widest. An LBO analysis often sets a floor in a sale, because it "
           "shows the price a financial buyer could pay and still earn its target return. Say \"usually\": a hot "
           "market can push trading multiples above older deals.",
         trap="Stating the ranking as a rule. The interviewer wants the reasons (control premium, synergies, "
              "sensitivity), not a memorised order."),
    dict(id="3.3", lvl="BASIC", part=A,
         q="What is the difference between intrinsic and relative valuation?",
         a="Intrinsic valuation asks what the company is worth on its own cash flows and risk, whatever the market "
           "thinks: the DCF is the standard example. Relative valuation asks what the market is paying for similar "
           "companies and applies that price: comps and precedents. Relative valuation is quick and anchored in real "
           "prices, but if the whole sector is overvalued it carries that error straight into your answer. Intrinsic "
           "valuation is independent of the market's mood, but it is only as good as your projections.",
         fu="Is a DCF completely independent of the market? No. The discount rate uses market inputs (the risk-free "
            "rate, beta, the equity risk premium), and an exit multiple terminal value is a relative valuation "
            "inside the DCF."),
    dict(id="3.4", lvl="INTERMEDIATE", part=A,
         q="What is a football field? Comps suggest 8.0x to 10.0x EBITDA for a company with $200 of EBITDA, $400 of "
           "net debt and 50 diluted shares. What bar would you draw?",
         a="A football field is a chart with one horizontal bar per method, each showing the range of value it "
           "implies, usually per share, often with the current share price and the 52-week trading range drawn "
           "across it. It shows at a glance where the methods agree. For this bar: enterprise value is 8.0x × $200 = "
           "$1,600 to 10.0x × $200 = $2,000. Less $400 of net debt, equity value is $1,200 to $1,600. Divided by 50 "
           "shares, the bar runs from $24.00 to $32.00 per share.",
         fu="How do you pick a final number from the chart? You do not average the bars mechanically. You weigh the "
            "methods that suit the situation (precedents in a sale, comps for a listed company's day-to-day value) "
            "and look for the range most bars overlap.",
         trap="Converting the multiple range straight to a share price without bridging from enterprise value to "
              "equity value first."),
    dict(id="3.5", lvl="INTERMEDIATE", part=A,
         q="When would a DCF not be the right tool?",
         a="When the cash flows cannot be projected with any confidence, or when free cash flow is not the right "
           "measure of value. Early-stage companies with no profits, where almost all the value sits in a distant "
           "terminal value; highly cyclical businesses at an extreme of the cycle; companies in distress, where the "
           "question is what creditors recover; and banks and insurers, where debt is raw material rather than "
           "financing, so unlevered free cash flow means little. For financials you use a dividend discount model or "
           "price-to-book and the return on equity instead.",
         fu="So should you never run a DCF on a start-up? You can, but say it is a check on the story rather than "
            "the answer: show how much of the value depends on the terminal years."),
    dict(id="3.6", lvl="INTERMEDIATE", part=A,
         q="When would you use a liquidation valuation?",
         a="When the company is worth more dead than alive, or may soon have no choice: distressed companies and "
           "restructurings, asset-heavy businesses trading below the value of their assets, and as a floor in any "
           "valuation. You take each asset at what it would fetch in a sale (cash in full, receivables and inventory "
           "at a discount, property and equipment at what a buyer would pay), subtract the costs of winding down, "
           "and pay the claims in order of priority: secured creditors, then unsecured, then preferred, and common "
           "shareholders last. Chapter 7 covers how recoveries are worked out."),
    dict(id="3.7", lvl="INTERMEDIATE", part=A,
         q="A company has two divisions: one with $100 of EBITDA, whose peers trade at 8.0x, and one with $50 of "
           "EBITDA, whose peers trade at 12.0x. Net debt is $300. What is it worth on a sum-of-the-parts basis?",
         a="Value each division on its own peers' multiple and add them up. Division one is $100 × 8.0x = $800 and "
           "division two is $50 × 12.0x = $600, so enterprise value is $1,400. Less $300 of net debt, equity value is "
           "$1,100. A blended multiple would miss this, because the faster-growing division deserves a higher "
           "multiple than the group as a whole.",
         fu="The shares are worth $1,000 in total on the market. What does that tell you? The market applies a "
            "discount of ($1,100 − $1,000) / $1,100 = about 9.1% to the parts. That gap is the case activists make "
            "for a spin-off or a sale of one division.",
         note="Subtract the costs the divisions share (head office, for example) if they are not already inside "
              "each division's EBITDA, or the sum overstates the whole."),
    dict(id="3.8", lvl="INTERMEDIATE", part=A,
         q="How would you value a company that has no earnings?",
         a="Move up the income statement until you reach a positive number, and look further ahead. EV/revenue or "
           "EV/gross profit work for young companies that are growing fast; use forward years if the company is "
           "expected to turn profitable. In some sectors the market uses operating metrics, such as value per "
           "subscriber or per user, but only alongside a path to profit. A DCF can still work if you project far "
           "enough for the business to mature, though most of the value then sits in the terminal value. Always "
           "compare to peers at a similar stage: a profitable mature company is not a fair comparison.",
         trap="Using P/E or EV/EBITDA when the denominator is negative. A negative multiple has no meaning, and a "
              "tiny positive one gives an absurdly high number."),
    dict(id="3.9", lvl="ADVANCED", part=A,
         q="Your comps say the company is worth $30 a share and your DCF says $45. What is going on, and what do you "
           "do?",
         a="A gap that large is a sign that the two methods are making different assumptions, so find the "
           "assumption. Common causes: the DCF projects faster growth or higher margins than the market expects of "
           "the peers; the discount rate is too low; the terminal value implies a multiple well above where the "
           "peers trade (see 3.47); or the peer set is wrong, for example slower-growing companies. Check each in "
           "turn. If the DCF still holds up after that, the answer is a view: either the company really is "
           "undervalued, or your projections are more optimistic than the market's.",
         fu="Which would you show a client? Both, with the reasons for the gap. A football field exists precisely to "
            "show where the methods disagree."),

    # ---------------- Part B: trading comparables ----------------
    dict(id="3.10", lvl="BASIC", part=B,
         q="Walk me through a trading comparables analysis.",
         a="First, choose a set of comparable listed companies. Second, gather the data for each: share price, diluted "
           "shares, the items in the enterprise value bridge, and the financial metrics for the last twelve months "
           "and the next one or two years. Third, calculate the multiples: EV/revenue, EV/EBITDA and EV/EBIT, and "
           "P/E for the equity side. Fourth, look at the spread and pick a range, usually around the median and the "
           "upper and lower quartiles, adjusted for how your company compares on growth and margins. Finally, apply "
           "the range to your company's metrics and bridge from enterprise value to equity value and a share price.",
         fu="Why the median rather than the mean? Because one outlier can pull the mean a long way. See 3.17."),
    dict(id="3.11", lvl="BASIC", part=B,
         q="How do you choose comparable companies?",
         a="Start with the business: same industry, same products, same customers, and so the same drivers of "
           "growth and risk. Then narrow by financial profile: size, growth rate, margins and returns. Geography "
           "matters where markets differ in growth or regulation. In practice you rarely find perfect peers, so you "
           "build a core group of the closest companies and a wider group, and you explain why each one is there. "
           "Five to ten is a typical number; quality matters more than quantity.",
         trap="Choosing peers by industry label alone. A luxury carmaker and a mass-market carmaker share a "
              "classification but not a multiple."),
    dict(id="3.12", lvl="INTERMEDIATE", part=B,
         q="What if there are no good comparable companies?",
         a="Widen the search in steps and explain each step. Look at companies with the same business model in a "
           "different industry, the same industry in other countries, or listed companies that own a similar "
           "business inside a larger group. Lean more on the methods that do not need peers: the DCF, and precedent "
           "transactions if private deals exist. Say clearly in the output that the comps are a weak check rather "
           "than a main method."),
    dict(id="3.13", lvl="BASIC", part=B,
         q="Which multiples would you show in a comps table, and why?",
         a="A standard table has EV/revenue, EV/EBITDA and EV/EBIT, and P/E, each for the last twelve months and the "
           "next one or two forecast years. Add whatever the industry uses: EV/EBITDAR for airlines and retailers "
           "with large lease costs, price to book and price to tangible book for banks, P/FFO for property "
           "companies. Next to the multiples, show the operating figures that explain them: revenue growth, EBITDA "
           "margin and return on capital. Without those, a reader cannot tell why one company trades higher than "
           "another.",
         fu="Why not EV/net income? Because net income belongs to shareholders alone. Pair enterprise value with "
            "metrics before interest. See 2.28."),
    dict(id="3.14", lvl="INTERMEDIATE", part=B,
         q="What is LTM, and how do you calculate it? Last fiscal year's revenue was $1,000, revenue in the first nine "
           "months of this year was $800, and in the same nine months last year it was $720.",
         a="LTM means the last twelve months: the most recent four quarters, whatever the fiscal year. Take the last "
           "full fiscal year, add the year-to-date period, and subtract the same period of the prior year: $1,000 + "
           "$800 − $720 = $1,080. It gives the most up-to-date annual figure without waiting for the year to end.",
         trap="Adding the nine months to the full year without taking out the prior nine months, which counts "
              "those months twice.",
         note="US companies file quarterly figures, so LTM is easy to build. Many UK and European companies report "
              "half-yearly, so LTM is usually built from two halves."),
    dict(id="3.15", lvl="INTERMEDIATE", part=B,
         q="What is calendarisation? A peer's fiscal year ends on 31 March. Its EBITDA was $100 for the year to March "
           "2026 and is forecast at $120 for the year to March 2027. What is its EBITDA for calendar 2026?",
         a="Calendarisation restates every peer onto the same twelve months, so the multiples compare like with like. "
           "Calendar 2026 takes three months (January to March) from the year to March 2026 and nine months (April "
           "to December) from the year to March 2027: 3/12 × $100 + 9/12 × $120 = $25 + $90 = $115.",
         fu="What is the weakness of this method? It assumes the profit is spread evenly over the year. For "
            "seasonal businesses, such as retailers with most profit in the last quarter, you use the quarterly "
            "figures instead.",
         note="Fiscal years ending in March are the norm in Japan and India and common among UK companies, so "
              "this matters more for cross-border peer groups."),
    dict(id="3.16", lvl="INTERMEDIATE", part=B,
         q="Should you use trailing or forward multiples?",
         a="Show both, but forward multiples usually carry more weight. A share price reflects what investors expect "
           "the company to earn, so forward earnings are the better match, and forward figures strip out one-off "
           "items that distort the past year. Trailing figures have the advantage of being reported fact rather than "
           "forecasts. For fast-growing companies the difference between the two is large, so state which you use. "
           "Precedent transactions are usually on LTM figures, because that is what is known when the deal is "
           "announced.",
         trap="Mixing years in one table: one peer on next year's EBITDA and another on last year's."),
    dict(id="3.17", lvl="INTERMEDIATE", part=B,
         q="Five peers trade at 7.0x, 8.0x, 9.0x, 10.0x and 16.0x EBITDA. Your company has $50 of EBITDA. What is it "
           "worth?",
         a="The mean is (7.0 + 8.0 + 9.0 + 10.0 + 16.0) / 5 = 10.0x and the median is 9.0x. The 16.0x company is an "
           "outlier and pulls the mean up, so lead with the median: $50 × 9.0x = $450 of enterprise value, against "
           "$500 on the mean. Without the outlier the mean of the other four would be 8.5x.",
         fu="Would you drop the outlier? Only with a reason. Find out why it trades at 16.0x (a takeover rumour, a "
            "very different growth rate, depressed EBITDA). If it is not really comparable, take it out and say so.",
         trap="Presenting a single number. Comps give a range, here from around the 8.0x lower quartile to the 10.0x "
              "upper quartile."),
    dict(id="3.18", lvl="INTERMEDIATE", part=B,
         q="Peers trade at a median 9.0x EBITDA and 15.0x earnings. Your company has $200 of EBITDA, $90 of net "
           "income, $500 of net debt and 100 diluted shares. What share price do the comps imply?",
         a="On EV/EBITDA: enterprise value = $200 × 9.0x = $1,800, less $500 of net debt gives equity value of $1,300, "
           "so $13.00 a share. On P/E: equity value = $90 × 15.0x = $1,350, so $13.50 a share. The P/E multiple "
           "gives equity value directly, so there is no bridge. The two answers are close, which suggests your "
           "company's leverage is similar to the peers'.",
         trap="Subtracting net debt from the P/E answer as well. P/E already gives equity value."),
    dict(id="3.19", lvl="INTERMEDIATE", part=B,
         q="Why might one company trade at a higher multiple than its peers?",
         a="Because investors expect more from it or see less risk in it. Faster expected growth is the biggest "
           "driver. Then higher or more stable margins, higher returns on capital (it needs less investment to "
           "grow), recurring revenue, a stronger market position, and less leverage or a safer business. Something "
           "temporary can also do it: depressed current earnings that the market expects to recover, or a takeover "
           "rumour.",
         fu="How would you show this in a comps table? Plot each peer's multiple against its expected growth or "
            "margin. If the relationship is clear, read off where your company should sit."),
    dict(id="3.20", lvl="INTERMEDIATE", part=B,
         q="Company A trades at 20.0x earnings and is expected to grow earnings 10% a year. Company B trades at 30.0x "
           "and is expected to grow 20%. Which is cheaper?",
         a="On P/E, A looks cheaper. Adjusting for growth with the PEG ratio (P/E divided by the growth rate in "
           "percent) changes the answer: A's PEG is 20.0 / 10 = 2.0 and B's is 30.0 / 20 = 1.5, so B is cheaper per "
           "unit of growth. The PEG ratio is a rough tool, but it makes the point interviewers look for: a high "
           "multiple can be justified by high growth.",
         trap="Treating PEG as precise. It ignores risk, how long the growth lasts and how much investment it "
              "needs."),
    dict(id="3.21", lvl="INTERMEDIATE", part=B,
         q="A peer reports EBITDA of $90 after a one-off $15 restructuring charge. Its enterprise value is $945. What "
           "multiple goes in your comps table?",
         a="Use EBITDA before the one-off item, so the multiple reflects the ongoing business: adjusted EBITDA is $90 "
           "+ $15 = $105, and the multiple is $945 / $105 = 9.0x. On the reported figure it would be $945 / $90 = "
           "10.5x, making the peer look more expensive than it is. Normalise every peer the same way and note each "
           "adjustment.",
         fu="Would you also add back a restructuring charge that appears every year? No. A charge that recurs is a "
            "cost of the business. Adjusting it away flatters the multiple."),
    dict(id="3.22", lvl="ADVANCED", part=B,
         q="Which multiples are specific to particular industries, and why?",
         a="Each industry measures value against the figure that best captures its economics. Banks: price to book "
           "and price to tangible book, alongside the return on equity, because their debt is part of operations "
           "and their assets are mostly financial. Airlines and retailers: EV/EBITDAR, which adds back rent so "
           "companies that lease and own their assets compare fairly. Property companies (REITs in the US): price to "
           "funds from operations and the discount or premium to net asset value. Oil and gas producers: value per "
           "unit of reserves or of production. Software and subscription businesses: EV/revenue or EV/annual "
           "recurring revenue, because many are not yet profitable.",
         note="Since IFRS 16, UK and European EBITDA already excludes most lease costs, so EV/EBITDAR is less "
              "needed there. US GAAP still puts operating lease cost in EBITDA. See 2.14."),

    # ---------------- Part C: precedent transactions ----------------
    dict(id="3.23", lvl="BASIC", part=C,
         q="Walk me through a precedent transactions analysis.",
         a="Find past acquisitions of companies like yours. For each deal, collect the purchase price for the equity, "
           "the target's net debt and other bridge items at the time, and its LTM revenue, EBITDA and EBIT. "
           "Calculate the transaction value (purchase equity value plus net debt) and the multiples paid. Look at "
           "the spread, pick a range, apply it to your company's LTM figures and bridge to equity value and a share "
           "price. Sources are the merger documents, press releases and data providers.",
         fu="Why LTM figures? Because forecasts at the time of a deal are often not public, while the last twelve "
            "months are."),
    dict(id="3.24", lvl="BASIC", part=C,
         q="How do you choose precedent transactions, and what are their weaknesses?",
         a="Choose deals in the same industry, for targets of a similar size and profile, recent enough to reflect "
           "today's market (often the last three to five years), and of a similar kind: control acquisitions rather "
           "than minority stakes. The weaknesses: deals are fewer than listed peers; disclosure is often limited, "
           "especially for private targets; every deal has its own story (a bidding war, a forced seller, large "
           "synergies); and market conditions change, so a deal done at the top of a cycle may say little about "
           "today.",
         trap="Including a deal from a different cycle without comment. If credit was much cheaper then, say so or "
              "drop it."),
    dict(id="3.25", lvl="INTERMEDIATE", part=C,
         q="Why do precedent transactions usually give a higher value than trading comps?",
         a="Because a buyer pays for control. A share price is what investors pay for a small minority stake with no "
           "say over the business. An acquirer gets control of the cash flows, the strategy and the balance sheet, "
           "and often expects synergies, so it has to pay a premium to persuade shareholders to sell. That premium "
           "is built into every precedent multiple. See 2.49 for an example where a 25% premium moves the multiple "
           "from 10.0x to 12.0x.",
         fu="Can precedents ever come out lower? Yes, when the deals were done in a weaker market than today's, or "
            "when today's trading multiples are unusually high."),
    dict(id="3.26", lvl="INTERMEDIATE", part=C,
         q="A target has $100 of EBITDA. A private equity firm can pay 9.0x. A competitor expects $20 of annual cost "
           "savings from combining the two businesses and is willing to pay the same 9.0x on EBITDA including those "
           "savings. What does each offer, and what multiple will the precedent table show?",
         a="The private equity firm offers $100 × 9.0x = $900. The competitor values EBITDA of $100 + $20 = $120 at "
           "9.0x, so it can offer $1,080. The precedent table records the price over the target's own LTM EBITDA: "
           "$1,080 / $100 = 10.8x. That is why deals by strategic buyers often show higher multiples than deals by "
           "financial buyers.",
         fu="Would the competitor really pay for all the synergies? Not if it can avoid it, because then all the "
            "value goes to the seller. In practice it pays for part of them, depending on the competition for the "
            "asset.",
         trap="Using a strategic deal's headline multiple as a benchmark for a sale to financial buyers without "
              "saying it includes synergies."),
    dict(id="3.27", lvl="INTERMEDIATE", part=C,
         q="What is a premiums paid analysis? A target's share price was $40 before any news of the deal, rumours "
           "lifted it to $46, and the buyer offers $52.",
         a="It measures the premium over the target's share price that buyers paid in similar public deals, and "
           "applies the typical range to your target's share price. The premium is measured against the unaffected "
           "price, before any rumour or leak: $52 / $40 − 1 = 30%. Measured against the rumoured price, it would be "
           "$52 / $46 − 1 = about 13.0%, which understates what the buyer is paying.",
         fu="Why look at the price over several dates? Because one day's price can be noisy, so analyses usually "
            "also show the premium to the one-day, one-month and 52-week average prices before the unaffected "
            "date.",
         note="In the UK, the Takeover Code requires an announcement once there is rumour or an untoward move "
              "in the share price after an approach, so the unaffected date is usually the last day before the "
              "offer period begins."),

    # ---------------- Part D: unlevered free cash flow ----------------
    dict(id="3.28", lvl="BASIC", part=D,
         q="What is unlevered free cash flow, and how do you calculate it? EBIT is $200, depreciation and "
           "amortisation $50, capex $70 and net working capital rises by $20.",
         a="Unlevered free cash flow is the cash the operating business generates for all its capital providers, "
           "before any interest or debt payments. Start from EBIT, take off tax as if the company had no debt, add "
           "back non-cash charges, and subtract the investment the business needs. Tax at 25% gives NOPAT of $200 × "
           "(1 − 25%) = $150. Then $150 + $50 − $70 − $20 = $110.",
         fu="Why subtract an increase in working capital? Because growing receivables or inventory ties up cash "
            "that the income statement counts as profit but the company has not collected. A fall in working "
            "capital releases cash and adds to free cash flow.",
         trap="Taking tax from the income statement, which is after the interest deduction. Unlevered free cash "
              "flow uses tax on EBIT, as if there were no debt."),
    dict(id="3.29", lvl="INTERMEDIATE", part=D,
         q="Same company: interest expense is $40, so net income is $120. Get to unlevered free cash flow starting "
           "from net income.",
         a="Add back interest after tax, because unlevered cash flow is before financing: $40 × (1 − 25%) = $30. Then "
           "add back depreciation and amortisation and subtract the investment: $120 + $30 + $50 − $20 − $70 = $110. "
           "It matches the answer from EBIT in 3.28, as it must: EBIT of $200 less $40 of interest is $160 of pre-tax "
           "income, $40 of tax and $120 of net income.",
         trap="Adding back the full $40 of interest. The company saved $10 of tax by paying it, and unlevered free "
              "cash flow must not keep that saving; the tax shield is counted in WACC instead."),
    dict(id="3.30", lvl="INTERMEDIATE", part=D,
         q="Should you add back stock-based compensation when you calculate free cash flow?",
         a="It is a debate, and the honest answer is to be consistent. Stock-based compensation is a non-cash "
           "expense, so the cash flow statement adds it back, and many models do the same. But it is a real cost: "
           "employees are paid in shares instead of cash, and existing shareholders are diluted. If you add it back "
           "to free cash flow, you must count the new shares it will create, or you overstate value per share. The "
           "cleaner approach, and the one many practitioners prefer, is to treat it as a cash cost and leave it in.",
         fu="Why does this matter more for some companies? Large technology companies can pay a sizeable part of "
            "pay in shares, so the choice changes their value a lot. See 2.35 for the effect on multiples."),
    dict(id="3.31", lvl="INTERMEDIATE", part=D,
         q="What is the difference between levered and unlevered free cash flow? Use the same company.",
         a="Unlevered free cash flow is before interest and belongs to all capital providers: $110 here. Levered free "
           "cash flow is after interest and belongs to shareholders alone. Cash from operations is $120 of net "
           "income + $50 of depreciation − $20 of working capital = $150; less $70 of capex, levered free cash flow "
           "is $80 (the measure in 1.41). The $30 gap is exactly the interest after tax. Discount unlevered free cash "
           "flow at WACC to get enterprise value, and levered free cash flow at the cost of equity to get equity "
           "value.",
         note="Some definitions also subtract mandatory debt repayments from levered free cash flow: with $20 of "
              "scheduled repayments it would be $60. State the definition you use."),

    # ---------------- Part E: the DCF ----------------
    dict(id="3.32", lvl="BASIC", part=E,
         q="Walk me through a DCF.",
         a="Project unlevered free cash flow for a period, usually five to ten years. Estimate a terminal value at "
           "the end of the projection, using either the perpetuity growth method or an exit multiple. Discount the "
           "cash flows and terminal value to today at WACC, and add them up to get enterprise value. Then move to "
           "equity value by subtracting net debt and other claims, and divide by diluted shares for a price per "
           "share. Finish with sensitivity tables on WACC and the terminal assumptions, and sanity checks: the "
           "share of value in the terminal value and the implied exit multiple or growth rate.",
         fu="Which assumptions matter most? WACC, terminal growth or multiple, and the margin and growth path."),
    dict(id="3.33", lvl="BASIC", part=E,
         q="Why do you discount unlevered free cash flow at WACC?",
         a="Because the discount rate has to match the cash flow. Unlevered free cash flow is available to every "
           "provider of capital, lenders and shareholders alike, so it is discounted at their blended required "
           "return, the weighted average cost of capital, and the result is enterprise value. Levered free cash flow "
           "belongs to shareholders alone, so it is discounted at the cost of equity, and the result is equity "
           "value. WACC and its inputs are covered later in this chapter.",
         trap="Discounting unlevered free cash flow at the cost of equity, or levered free cash flow at WACC. "
              "Either one mixes two different claims."),
    dict(id="3.34", lvl="INTERMEDIATE", part=E,
         q="How long should the projection period be?",
         a="Long enough for the company to reach a steady state, where growth and margins have settled at levels "
           "it can sustain for ever, because the terminal value assumes exactly that. For a mature business five "
           "years is usually enough. For a company still growing fast, or one in a long investment phase, use ten "
           "years or more, so the terminal value does not start while growth is still far above the long-run "
           "rate.",
         fu="What if you cannot forecast ten years with any confidence? Project five years in detail and then fade "
            "growth and margins towards their long-run levels over the next five. See 3.49."),
    dict(id="3.35", lvl="INTERMEDIATE", part=E,
         q="Free cash flow is $100 in year 1, $110 in year 2 and $121 in year 3. What is it worth today at a 10% "
           "discount rate?",
         a="Discount each year by (1 + 10%) raised to the number of years: $100 / 1.1 = $90.91, $110 / 1.1^2 = "
           "$90.91 and $121 / 1.1^3 = $90.91, a total of $272.73. Each year is worth the same today because the "
           "cash flow grows at 10%, exactly the discount rate.",
         trap="Discounting every year by the same factor. Each cash flow is discounted for the number of years "
              "until it arrives."),
    dict(id="3.36", lvl="INTERMEDIATE", part=E,
         q="What is the mid-year convention, and what does it do to value? Take $100 of free cash flow in year 1 at "
           "a 10% discount rate.",
         a="A DCF normally assumes each year's cash arrives on the last day of the year. In reality it comes in "
           "through the year, so the mid-year convention discounts each year by half a year less: 0.5 years for "
           "year 1, 1.5 for year 2, and so on. Here: $100 / 1.1 = $90.91 at year end, and $100 / 1.1^0.5 = $95.35 at "
           "mid-year. The mid-year convention raises the value of every cash flow by the same factor, 1.1^0.5, "
           "about 4.9% at a 10% discount rate.",
         fu="Does the terminal value move to mid-year too? An exit multiple terminal value is a price at the end of "
            "the final year, so it is discounted the full number of years. Practice differs for the perpetuity "
            "growth method; state what you do.",
         trap="Forgetting the convention when you check someone else's model. The same inputs give a different "
              "answer."),
    dict(id="3.37", lvl="ADVANCED", part=E,
         q="You value a company on 30 September. Its fiscal year ends on 31 December. Free cash flow is $120 for this "
           "year and $130 for next year, and the discount rate is 10%. How do you handle the stub period?",
         a="Only the cash still to come belongs in the valuation. Assuming the year's cash flow is spread evenly, "
           "three months remain: the stub is 3/12 × $120 = $30, discounted 0.25 years: $30 / 1.1^0.25 = $29.29. "
           "Next year's $130 arrives 1.25 years from now, so $130 / 1.1^1.25 = $115.40. Every later year's discount "
           "period is shifted the same way: 2.25, 3.25 and so on.",
         fu="And with the mid-year convention? Discount the stub to the middle of the three months, 0.125 years "
            "($30 / 1.1^0.125 = $29.64), and next year to 0.25 + 0.5 = 0.75 years ($130 / 1.1^0.75 = $121.03).",
         trap="Including the full year's $120. The first nine months of cash have already been earned and sit in "
              "the 30 September cash balance you are bridging from."),
    dict(id="3.38", lvl="INTERMEDIATE", part=E,
         q="Your DCF gives an enterprise value of $2,400. The company has $600 of debt, $200 of cash and 50 diluted "
           "shares. What is the share price?",
         a="Equity value = $2,400 − $600 + $200 = $2,000, so $2,000 / 50 = $40.00 per share. Use the same bridge as in "
           "Chapter 2: subtract every claim that ranks ahead of common shareholders (preferred stock, "
           "noncontrolling interest, debt-like items) and add non-operating assets.",
         fu="How do you count diluted shares if the answer depends on the share price? The treasury stock method "
            "makes the calculation circular. Solve it as in 2.48, or iterate until the price stops moving."),
    dict(id="3.39", lvl="INTERMEDIATE", part=E,
         q="Your DCF says the company is worth 60% more than its share price. Do you believe it?",
         a="Not until you have checked it. Start with the assumptions the market is likely to disagree with: growth "
           "and margins well above the company's history or its peers, a WACC lower than peers', or a terminal "
           "value with an implied multiple far above where comparable companies trade (see 3.47). Then check the "
           "mechanics: discounting periods, the bridge, the share count. If the gap survives all of that, you "
           "have a view that the market is wrong, and you should be able to say exactly which assumption it is "
           "pricing differently.",
         trap="Defending the number because the model produced it. Interviewers want to hear you test it."),
    dict(id="3.40", lvl="INTERMEDIATE", part=E,
         q="Next year's free cash flow is $100 and it grows at 2% a year for ever. What is the business worth at a "
           "WACC of 8%? What happens at 7% and at 9%?",
         a="Value = $100 / (8% − 2%) = $1,667, about. At a 9% WACC it is $100 / 7% = $1,429, about 14% less. At 7% it "
           "is $100 / 5% = $2,000, 20% more. One percentage point of WACC moves the value by 14% to 20%, and the effect "
           "is not symmetrical: a lower rate adds more than a higher rate takes away. That is why every DCF "
           "comes with a sensitivity table, usually WACC on one axis and terminal growth or the exit multiple on the "
           "other.",
         fu="What else would you sensitise? The operating assumptions behind the cash flows: revenue growth and "
            "margins."),
    dict(id="3.41", lvl="INTERMEDIATE", part=E,
         q="What is a levered DCF, and why is it less common?",
         a="A levered DCF projects levered free cash flow, after interest and debt repayments, and discounts it at "
           "the cost of equity, which gives equity value directly. It is less common because it needs a full debt "
           "schedule, and because the cost of equity changes as leverage changes, so a company paying down debt has "
           "a different cost of equity each year. The unlevered DCF keeps operations and financing apart, which is "
           "simpler and easier to compare across companies. Levered approaches are used for banks and other "
           "financial companies, where debt is part of the business.",
         fu="Should a levered and an unlevered DCF give the same equity value? In theory, with consistent "
            "assumptions, yes. In practice they rarely match exactly."),
    dict(id="3.42", lvl="ADVANCED", part=E,
         q="Unlevered free cash flow ignores interest. So where does the value of the interest tax shield go in a "
           "DCF?",
         a="Into the discount rate. Unlevered free cash flow is calculated as if the company paid no interest, so it "
           "carries no tax saving. WACC then uses the after-tax cost of debt, which lowers the rate and raises the "
           "value. The tax benefit of debt is counted once, in WACC, and nowhere else. That is why 3.29 adds back "
           "only the after-tax interest.",
         fu="Is there another way to do it? Yes: adjusted present value. Value the business as if it had no debt, "
            "discounting at the unlevered cost of equity, and then add the present value of the tax shields "
            "separately. It is used where debt changes a lot over time, as in LBOs."),

    # ---------------- Part F: terminal value ----------------
    dict(id="3.43", lvl="BASIC", part=F,
         q="What are the two ways to calculate terminal value, and which do you prefer?",
         a="The perpetuity growth method assumes the final year's free cash flow grows at a constant rate for ever "
           "and values it with the growing perpetuity formula. The exit multiple method assumes the business is sold "
           "at the end of the projection for a multiple of its final-year EBITDA, taken from today's comps or "
           "precedents. Use both and check each against the other. Bankers often lead with the exit multiple, "
           "because it is anchored in market prices; the perpetuity method is more theoretical but does not depend "
           "on today's market mood.",
         fu="Why might the exit multiple method be circular? Because it puts a relative valuation inside what is "
            "supposed to be an intrinsic one. If peers are overpriced today, the DCF inherits it."),
    dict(id="3.44", lvl="INTERMEDIATE", part=F,
         q="Final-year EBITDA is $200 and you use an exit multiple of 8.0x. The final year is year 5 and the discount "
           "rate is 10%. What is the present value of the terminal value?",
         a="Terminal value = $200 × 8.0x = $1,600 at the end of year 5. Discounted five years: $1,600 / 1.1^5 = "
           "$1,600 / 1.611 = about $993.",
         trap="Applying the multiple to the year-6 figure, or discounting by 4.5 years under the mid-year "
              "convention. The exit is assumed to happen at the end of year 5. See 3.36."),
    dict(id="3.45", lvl="INTERMEDIATE", part=F,
         q="What growth rate would you use in the perpetuity growth method? Why must it be below WACC?",
         a="A rate the company can sustain for ever, which means no faster than the economy it operates in. In "
           "practice that is usually around long-run inflation to long-run nominal GDP growth, often 2% to 3% for a "
           "developed market. It must be below WACC because the formula divides by WACC minus growth: as the two "
           "get close, the value explodes. At a WACC of 8% and growth of 7%, $100 of next-year free cash flow would "
           "be worth $100 / 1% = $10,000, and the formula breaks down entirely at 8%.",
         trap="Using a growth rate above the long-run growth of the economy. A company that grew faster than the "
              "economy for ever would eventually become the economy."),
    dict(id="3.46", lvl="INTERMEDIATE", part=F,
         q="Final year FCF is $100, WACC is 8% and long-term growth is 2%. What is the terminal value with the "
           "perpetuity growth method? What is its present value if the final year is year 5?",
         a="TV = FCF × (1 + g) / (WACC − g) = 100 × 1.02 / 0.06 = $1,700. Note that the next year's cash flow goes "
           "in the numerator. Present value = 1,700 / 1.08^5 = about $1,157. The terminal value is calculated at "
           "the end of year 5 and so is discounted five years.",
         fu="What if the growth rate were 3%? TV = 100 × 1.03 / 0.05 = $2,060, 21% higher, showing how sensitive the "
            "answer is to the growth assumption."),
    dict(id="3.47", lvl="INTERMEDIATE", part=F,
         q="How do you cross-check the two terminal value methods? Take the $1,700 from 3.46 with final-year EBITDA "
           "of $170. Then reverse it: an exit multiple gives a terminal value of $1,600, with final-year free cash "
           "flow of $100 and a WACC of 8%. What growth rate is implied?",
         a="Turn each method's answer into the other's input. The perpetuity value implies an exit multiple of $1,700 "
           "/ $170 = 10.0x EBITDA; compare it with where peers trade. For the reverse, rearrange the formula: g = "
           "(TV × WACC − FCF) / (TV + FCF) = ($1,600 × 8% − $100) / ($1,600 + $100) = $28 / $1,700 = about 1.6%. A "
           "growth rate in a sensible range and a multiple close to the peers' mean the two methods agree.",
         fu="What if the exit multiple implies 6% growth for ever? Then the multiple is too high for this company, "
            "or the WACC too low. Revisit one of them."),
    dict(id="3.48", lvl="INTERMEDIATE", part=F,
         q="In a DCF, the projected cash flows are worth $400 today and the terminal value is worth $1,157 today. What "
           "share of the value is in the terminal value, and is that a problem?",
         a="Enterprise value is $400 + $1,157 = $1,557, and $1,157 / $1,557 = about 74.3% of it comes from the terminal "
           "value. A share this high is common: a five-year projection captures only the first years of a "
           "business that is expected to last much longer. The share rises with the growth rate and the "
           "length of time before the company reaches a steady state.",
         fu="When does a high share become a warning? When nearly all the value is in the terminal value because "
            "the projection stops before the business matures. Extend the projection rather than trust the "
            "terminal value."),
    dict(id="3.49", lvl="ADVANCED", part=F,
         q="At the end of your five-year projection the company is still growing at 15% a year. What do you do about "
           "the terminal value?",
         a="Do not apply a perpetuity growth rate of 2% to a business growing at 15%: the step down is too abrupt and "
           "usually means the final-year cash flow is not a steady-state figure. Extend the projection, or add a "
           "fade period in which growth steps down each year towards the long-run rate and margins and investment "
           "move to sustainable levels. Then calculate the terminal value at the end of the fade. If you use an "
           "exit multiple instead, choose one that suits a business with the growth it will have then, not the "
           "growth it has now.",
         fu="Why does capex matter here? A business growing fast is investing heavily. In the steady state, "
            "investment should be just enough to support the long-run growth rate, or the final-year free cash "
            "flow is too low."),
    dict(id="3.50", lvl="ADVANCED", part=F,
         q="Can the perpetuity growth rate be negative? Final-year free cash flow is $100, WACC is 10% and the "
           "business is expected to shrink 2% a year for ever.",
         a="Yes. A business in structural decline can be valued with a negative growth rate, and the formula still "
           "works because WACC minus growth stays positive: TV = $100 × (1 − 2%) / (10% + 2%) = $98 / 12% = about "
           "$817. That is about 8.2 times the final-year cash flow, against 10.0 times with zero growth.",
         fu="What else would you consider for a declining business? Whether it is worth more wound down than run "
            "for ever. Compare the DCF with a liquidation value. See 3.6."),
    # ---------------- Part G: what moves a DCF ----------------
    dict(id="3.51", lvl="INTERMEDIATE", part=G,
         q="EBIT is $200 a year. The tax rate rises from 25% to 30%. What happens to unlevered free cash flow and to "
           "the DCF value?",
         a="Unlevered free cash flow starts from EBIT after tax, so it falls by the extra tax: $200 × 75% = $150 "
           "before, $200 × 70% = $140 after, $10 less every year. Depreciation, capex and working capital do not "
           "change. If the $10 is lost every year for ever with no growth, at an 8% discount rate that is $10 / 8% = "
           "$125 of value. A higher tax rate also makes the interest tax shield worth more, so the after-tax cost of "
           "debt and WACC fall slightly, which usually offsets only a small part of the loss.",
         trap="Saying the tax rate only matters for net income. Unlevered free cash flow is after tax; only the tax "
              "effect of interest is left out of it."),
    dict(id="3.52", lvl="BASIC", part=G,
         q="Depreciation rises by $10, with no change to capex or anything else. What happens to unlevered free "
           "cash flow? Use a 25% tax rate.",
         a="It rises by $2.50. EBIT falls by $10, so tax falls by $10 × 25% = $2.50 and EBIT after tax falls by "
           "$7.50. Depreciation is then added back in full, +$10. Net: −$7.50 + $10 = +$2.50, the tax saving. "
           "The DCF value rises by the present value of those tax savings.",
         fu="So should a company always depreciate faster? For tax, faster depreciation brings the saving forward, "
            "which is worth something. The total deduction over the asset's life is the same, so the gain is "
            "timing, not extra deductions. Book depreciation in the accounts can differ from tax depreciation; "
            "the cash effect comes from the tax figure.",
         trap="Saying unlevered free cash flow rises by $10, or that nothing happens because depreciation is "
              "non-cash. The add-back cancels the expense; the tax saving is real cash."),
    dict(id="3.53", lvl="INTERMEDIATE", part=G,
         q="Revenue is $1,000 and receivables are 20% of revenue. The company starts collecting faster and "
           "receivables fall to 15% of revenue. Next year revenue grows to $1,100. What does this do to free cash "
           "flow?",
         a="Two effects. In the year it happens, receivables fall from $200 to $150, which releases $50 of cash: a "
           "one-off boost to free cash flow. After that, growth needs less working capital. When revenue grows by "
           "$100, receivables now rise by 15% × $100 = $15 instead of 20% × $100 = $20, so free cash flow is $5 "
           "higher next year, and the gap grows with revenue. Both raise the DCF value.",
         trap="Treating the $50 release as recurring. Cash comes out of working capital once; only the lower "
              "investment needed for growth repeats."),
    dict(id="3.54", lvl="INTERMEDIATE", part=G,
         q="You add $20 of capex to every year of a five-year DCF, including the final year, with nothing else "
           "changing. WACC is 8% and terminal growth is 2%. How much value do you lose?",
         a="Two pieces. The five projected years lose $20 a year, worth about $80 today ($20 × the five-year "
           "annuity factor at 8%, 3.993). The final-year free cash flow also falls by $20, and the terminal value "
           "with it: $20 × 1.02 / (8% − 2%) = $340 at the end of year 5, or $340 / 1.08^5 = about $231 today. "
           "Total: about $311, and three quarters of it comes through the terminal value.",
         fu="Is extra capex always bad for value? No. Capex that funds growth with a return above WACC adds value "
            "(see 3.57). Model the revenue and margin it buys, not just the cost.",
         trap="Changing only the projected years and forgetting that the final year's capex feeds the terminal "
              "value."),
    dict(id="3.55", lvl="INTERMEDIATE", part=G,
         q="Your cash flows are projected in today's prices, with no inflation. Your WACC is 8% in nominal terms and "
           "inflation is 2%. What rate should you use?",
         a="A real rate, because real cash flows must be discounted at a real rate. (1 + nominal) = (1 + real) × "
           "(1 + inflation), so real = 1.08 / 1.02 − 1 = about 5.9%. Discounting real cash flows at a nominal 8% "
           "would understate the value. Most DCFs avoid the problem by projecting nominal cash flows, with prices "
           "and costs rising, and using a nominal WACC.",
         trap="Mixing the two: nominal growth in the cash flows and a real discount rate overstates value; real "
              "cash flows and a nominal rate understate it. 8% − 2% = 6% is only an approximation."),
    dict(id="3.56", lvl="ADVANCED", part=G,
         q="What is a reverse DCF? A company's enterprise value at today's share price is $2,000, next year's free "
           "cash flow is $100 and WACC is 9%. What growth is the market pricing in?",
         a="A reverse DCF starts from the market price and solves for the assumption that justifies it, instead of "
           "starting from assumptions and solving for value. Here, with a growing perpetuity: $2,000 = $100 / (9% − "
           "g), so 9% − g = $100 / $2,000 = 5% and g = 4%. Check: $100 / (9% − 4%) = $2,000. Growth of 4% for "
           "ever is above the 2% to 3% range in 3.45, so either the market expects years of faster growth before "
           "a slowdown, or it applies a lower discount rate than yours.",
         fu="Why do investors like it? It turns a vague debate about value into one question: is that growth rate "
            "believable?"),
    dict(id="3.57", lvl="ADVANCED", part=G,
         q="Next year's after-tax operating profit (NOPAT) is $100, WACC is 8% and the company grows 3% a year for "
           "ever. What is it worth if it earns a 15% return on new investment? And at 8%, or with no growth?",
         a="Growth has to be paid for. To grow at g with a return on new capital of ROIC, a company reinvests g / "
           "ROIC of its NOPAT, and free cash flow is the rest. At 15%: it reinvests 3% / 15% = 20%, free cash flow "
           "is $80 and value is $80 / (8% − 3%) = $1,600. At 8%: it reinvests 37.5%, free cash flow is $62.50 and "
           "value is $62.50 / 5% = $1,250. With no growth: no reinvestment, $100 / 8% = $1,250. Growth at a return "
           "equal to WACC adds nothing; only growth above WACC creates value.",
         fu="And at a 6% return? It reinvests 50%, free cash flow is $50, value $1,000. Growth below WACC destroys "
            "value.",
         trap="Raising the growth rate in a model without raising the investment needed to deliver it."),
    dict(id="3.58", lvl="ADVANCED", part=G,
         q="A company has $100 of tax losses carried forward (NOLs) and expects to use them evenly over the next "
           "two years. The tax rate is 25%. How do you value them, at a 10% discount rate?",
         a="Value them as the tax they save, kept separate from the operating DCF so the assumption is visible. "
           "$100 × 25% = $25 of tax saved, $12.50 a year. Present value: $12.50 / 1.1 = $11.36 plus $12.50 / 1.1^2 "
           "= $10.33, about $21.69 in total. Add it to enterprise value. The rate should reflect how sure you are "
           "that the losses will be used; the cost of equity or higher is a common choice.",
         note="US: losses arising after 2017 carry forward without limit but can offset at most 80% of taxable "
              "income, and after a change of ownership Section 382 caps how much can be used each year, which "
              "matters in M&A. UK: carried-forward losses can be set against the first £5 million of profits a year in "
              "full, but against only 50% of profits above that.",
         trap="Valuing the losses at their face amount, $100, or at the full $25 of tax without discounting."),
    dict(id="3.59", lvl="INTERMEDIATE", part=G,
         q="How does a DCF change for a private company?",
         a="The mechanics are the same; the inputs are harder to find. There is no share price, so there is no "
           "beta of its own: borrow the betas of listed peers, unlever them and relever at a capital structure "
           "that suits the company (see 3.71 and 3.72). Normalise the accounts: owners' salaries, one-off costs "
           "and related-party deals often need adjusting before the cash flows are a fair base. Many practitioners "
           "also apply a discount for lack of marketability, because a private stake is harder to sell, or add a "
           "premium for size or company-specific risk. State any such adjustment openly and do not count the same "
           "risk twice.",
         fu="Where does the risk adjustment belong: the cash flows or the rate? Either, but not both. See 3.76."),
    dict(id="3.60", lvl="INTERMEDIATE", part=G,
         q="Should interest income on the company's cash be included in unlevered free cash flow?",
         a="No. Unlevered free cash flow measures the cash the operations produce. Interest earned on cash comes "
           "from a non-operating asset, and the cash itself is added in the bridge from enterprise value to "
           "equity value. Counting both the interest and the cash would count the same asset twice. The same "
           "logic applies to income from equity investments: leave it out of the cash flows and add the value of "
           "the investment in the bridge, as in Chapter 2.",
         trap="Starting from net income or pre-tax profit without stripping out interest income and income from "
              "associates."),
    dict(id="3.61", lvl="ADVANCED", part=G,
         q="In the final year of a model, capex equals depreciation and working capital does not change, so free "
           "cash flow equals NOPAT of $120. You use 3% growth and a 9% WACC. New investment earns 12%. What is "
           "wrong, and by how much?",
         a="The model grows for ever without investing. To grow 3% at a 12% return, the company must reinvest 3% / "
           "12% = 25% of NOPAT, as in 3.57. The model's terminal value is $120 × 1.03 / (9% − 3%) = $2,060. With "
           "reinvestment, next year's free cash flow is $120 × 1.03 × 75% = $92.70 and the terminal value is "
           "$92.70 / 6% = $1,545. The model overstates it by $515, a third.",
         fu="So what should final-year capex look like? Above depreciation for a growing company, by enough to "
            "fund the growth, and working capital should rise with revenue.",
         trap="Setting capex equal to depreciation in the final year and calling it the steady state while "
              "assuming positive growth."),

    # ---------------- Part H: WACC and its inputs ----------------
    dict(id="3.62", lvl="BASIC", part=H,
         q="What is WACC, and what does it represent?",
         a="The weighted average cost of capital: the return the company's lenders and shareholders require, "
           "together, weighted by how much of each the company uses. WACC = cost of equity × E / (D + E) + cost of "
           "debt × (1 − tax rate) × D / (D + E), with preferred stock added as a third term if the company has "
           "any. It is an opportunity cost: the return investors could expect elsewhere for the same risk. It is "
           "the rate at which unlevered free cash flow is discounted, because that cash flow belongs to both "
           "groups (see 3.33).",
         fu="Is it the company's actual borrowing cost? No. It blends a market-based cost of equity with the "
            "after-tax cost of debt."),
    dict(id="3.63", lvl="BASIC", part=H,
         q="Why is the cost of equity higher than the cost of debt?",
         a="Shareholders are paid last. Lenders have a contractual interest rate and a prior claim on the assets "
           "if things go wrong; shareholders get whatever is left, which may be nothing, so they demand a higher "
           "return. Interest is also tax-deductible in most countries, which lowers the after-tax cost of debt "
           "further.",
         fu="So why not fund everything with cheap debt? Each extra unit of debt makes the equity riskier and "
            "eventually the debt too, so the cheaper source raises the cost of both. See 3.74."),
    dict(id="3.64", lvl="BASIC", part=H,
         q="How do you calculate the cost of equity? The risk-free rate is 4%, beta is 1.2 and the equity risk "
           "premium is 5%.",
         a="With the capital asset pricing model (CAPM): cost of equity = risk-free rate + beta × equity risk "
           "premium. Here: 4% + 1.2 × 5% = 4% + 6% = 10%. The risk-free rate pays for time, the equity risk "
           "premium for owning shares rather than government bonds, and beta scales that premium to this "
           "company's market risk.",
         fu="Are there alternatives to CAPM? Yes, such as multi-factor models or a dividend-based estimate (see "
            "3.84 run in reverse), but CAPM is what interviewers expect."),
    dict(id="3.65", lvl="INTERMEDIATE", part=H,
         q="What is beta, and where does it come from?",
         a="Beta measures how much a stock tends to move with the overall market: 1.0 moves with it, above 1.0 "
           "swings more, below 1.0 less. It only captures market risk, the kind investors cannot diversify away; "
           "risk specific to one company is ignored because a diversified investor does not need to be paid for "
           "it. It is estimated by regressing the stock's returns against an index, commonly over two to five "
           "years, and data providers publish it. A beta measured this way is levered: it reflects the company's "
           "current debt.",
         fu="What is an adjusted beta? Raw betas tend to drift towards 1.0 over time, so some providers report "
            "two thirds of the raw beta plus one third of 1.0. A raw beta of 1.5 becomes about 1.33.",
         trap="Using a single noisy regression beta for one company. Most valuations use the median of peers' "
              "unlevered betas instead. See 3.73."),
    dict(id="3.66", lvl="INTERMEDIATE", part=H,
         q="Which risk-free rate do you use?",
         a="The yield on a long-dated government bond in the same currency as the cash flows, most often the "
           "10-year: US Treasuries for dollars, gilts for sterling, German Bunds for euros. Long-dated, because "
           "the cash flows run for decades; the same currency, because the rate must carry the same expected "
           "inflation as the cash flows. Some practitioners use a longer bond or a normalised rate when current "
           "yields look unusually low or high.",
         trap="Using a short-term rate, or the US rate for cash flows in another currency."),
    dict(id="3.67", lvl="INTERMEDIATE", part=H,
         q="What is the equity risk premium, and how is it estimated?",
         a="The extra return investors expect for holding the stock market rather than risk-free government bonds. "
           "It cannot be observed directly, so it is estimated. Historical estimates average past excess returns "
           "of shares over bonds, and the answer depends on the period and averaging method chosen. Implied "
           "estimates work backwards from today's index level and expected cash flows to the return the market "
           "is pricing in, the same idea as a reverse DCF (see 3.56). Banks and valuation firms each publish a "
           "house figure; use the one your team uses and say so.",
         fu="Why does it matter so much? It is multiplied by beta, so a small change in the premium moves the cost "
            "of equity, and the value, a lot."),
    dict(id="3.68", lvl="BASIC", part=H,
         q="How do you estimate the cost of debt? A company's bonds yield 6% to maturity. The tax rate is 25%.",
         a="Use the rate the company would pay to borrow today, not the coupon on old debt. For traded bonds that "
           "is the yield to maturity; otherwise use the yield on bonds of companies with the same credit rating, "
           "or the rate on recent loans. Then take off the tax shield: 6% × (1 − 25%) = 4.5% after tax.",
         fu="A bond with a 3% coupon trades well below par. Which rate do you use? The yield, which is above 3%. "
            "The coupon reflects market conditions when the bond was issued.",
         trap="Using the coupon, or forgetting to tax-affect the rate. Do not tax-affect it if the company has no "
              "taxable profit to shield."),
    dict(id="3.69", lvl="INTERMEDIATE", part=H,
         q="Do you weight WACC by book values or market values? A company's book equity is $300, its market "
           "capitalisation $900 and its debt $300.",
         a="Market values, because WACC is the return investors require on what their stakes are worth today, "
           "not on what was paid in years ago. Here the book weights would be 50% equity and 50% debt; the market "
           "weights are $900 / $1,200 = 75% equity and $300 / $1,200 = 25% debt. Using book values would load the "
           "cheaper debt too heavily and understate WACC. For debt, book value is often an acceptable proxy unless "
           "the bonds trade far from par.",
         fu="Current weights or target weights? See 3.75."),
    dict(id="3.70", lvl="INTERMEDIATE", part=H,
         q="A company has $600 of equity, $400 of debt, a cost of equity of 10%, a pre-tax cost of debt of 6% and a "
           "25% tax rate. What is WACC?",
         a="0.6 × 10% + 0.4 × 6% × 0.75 = 6.0% + 1.8% = 7.8%. Variant: equity $700, debt $300, cost of equity 11%, "
           "pre-tax cost of debt 5%: 0.7 × 11% + 0.3 × 5% × 0.75 = 7.70% + 1.125% = 8.825%.",
         trap="Forgetting to tax-affect the cost of debt, or weighting by book values rather than market values, "
              "are the two classic slips."),
    dict(id="3.71", lvl="ADVANCED", part=H,
         q="What is the difference between a levered and an unlevered beta? A peer's levered beta is 1.2, its "
           "debt-to-equity ratio is 50% and its tax rate is 25%. What is its unlevered beta?",
         a="A levered (equity) beta reflects both the business risk and the extra risk debt puts on shareholders. "
           "An unlevered (asset) beta strips out the debt and shows business risk alone. With the common formula "
           "that assumes debt carries no market risk: unlevered beta = levered beta / (1 + (1 − tax rate) × D/E) "
           "= 1.2 / (1 + 0.75 × 0.5) = 1.2 / 1.375 = about 0.873.",
         fu="Why does debt raise the equity beta? Interest comes first, so the shareholders' slice of the cash flow "
            "swings more when the business swings.",
         trap="Unlevering a peer's beta with your own company's debt-to-equity ratio instead of the peer's, or "
              "using book equity in the ratio instead of market value."),
    dict(id="3.72", lvl="ADVANCED", part=H,
         q="Take the unlevered beta of 0.873 from 3.71. Your company's target debt-to-equity ratio is 30% and its "
           "tax rate is 25%. The risk-free rate is 4% and the equity risk premium is 5%. What is its cost of "
           "equity?",
         a="Relever at the company's own structure: levered beta = 0.873 × (1 + 0.75 × 0.3) = 0.873 × 1.225 = about "
           "1.069. Cost of equity = 4% + 1.069 × 5% = about 9.35%. The peer had more debt, so the company's equity "
           "is less risky than the peer's and its beta is lower.",
         fu="Would you use one peer? No. Unlever the betas of the whole peer group, take the median, and relever "
            "once. See 3.73."),
    dict(id="3.73", lvl="INTERMEDIATE", part=H,
         q="Why do you unlever and relever peers' betas instead of using the company's own beta?",
         a="Three reasons. A single company's regression beta is noisy: change the period or the index and it "
           "moves. The company may have no usable beta at all: private, recently listed or thinly traded. And "
           "peers carry different amounts of debt, so their levered betas mix business risk with financial risk. "
           "Unlevering puts every peer on the same all-equity footing, the median gives a steadier estimate of "
           "business risk, and relevering at the company's own target structure adds back its financial risk.",
         trap="Taking the average of peers' levered betas, which mixes different capital structures."),
    dict(id="3.74", lvl="ADVANCED", part=H,
         q="What happens to WACC as a company adds debt? Start all equity: the risk-free rate is 4%, the unlevered "
           "beta 1.0 and the equity risk premium 5%. Then move to a debt-to-equity ratio of 50%, borrowing at 5% "
           "before tax with a 25% tax rate.",
         a="All equity, WACC is the cost of equity: 4% + 1.0 × 5% = 9.0%. At 50% debt-to-equity, debt is a third "
           "of capital and equity two thirds. The levered beta is 1.0 × (1 + 0.75 × 0.5) = 1.375, so the cost of "
           "equity rises to 4% + 1.375 × 5% = 10.875%. WACC = 2/3 × 10.875% + 1/3 × 5% × 75% = 7.25% + 1.25% = "
           "8.5%. WACC falls, because cheap after-tax debt replaces equity faster than the equity's cost rises. "
           "The fall does not go on for ever: with more debt the cost of debt itself rises and the risk of "
           "financial distress grows, so WACC flattens and then turns up. The lowest point is the optimal "
           "capital structure in theory.",
         fu="And with no taxes? In Modigliani and Miller's theory the cheaper debt is then exactly offset by the "
            "riskier equity, and WACC does not change with leverage at all. The tax shield is what lets debt lower "
            "WACC."),
    dict(id="3.75", lvl="INTERMEDIATE", part=H,
         q="Should WACC use the company's current capital structure or a target one?",
         a="Usually a target: the mix the company is expected to hold over the long run, often based on peers' "
           "median or management's stated policy. A DCF discounts cash flows for decades, so the rate should "
           "reflect the structure over that time, not a snapshot that may be temporarily high or low. Use the same "
           "target to relever beta (see 3.72) and to weight the costs, so the two match.",
         fu="When does the structure change too much for one WACC? In an LBO, where debt is paid down quickly. "
            "That is when adjusted present value (see 3.42) or a year-by-year rate is used."),
    dict(id="3.76", lvl="ADVANCED", part=H,
         q="Would you add a size premium or a company-specific risk premium to the cost of equity?",
         a="Some practitioners add a premium for small companies, citing evidence that small stocks have earned "
           "more than CAPM predicts, and some add a company-specific premium for risks such as reliance on one "
           "customer. Both are judgement calls and both are debated: CAPM says only market risk should be paid "
           "for, and the size evidence varies by period. If you use one, keep it modest, explain it, and make "
           "sure the same risk is not also in the cash flows. A risk that hits the cash flows, such as losing a "
           "big customer, is usually better shown there, in a lower case or a probability-weighted forecast, "
           "than hidden in the rate.",
         trap="Cutting the cash flow forecast for a risk and then adding a premium for the same risk."),
    dict(id="3.77", lvl="INTERMEDIATE", part=H,
         q="How would you estimate WACC for a private company?",
         a="Build each input from the market instead of the company's own data. Beta: unlever listed peers' "
           "betas, take the median and relever at a target structure (3.71 to 3.73). Weights: a target structure "
           "from peers or what lenders would provide, since there is no market value of equity. Cost of debt: the "
           "rate the company actually borrows at, or the yield for its likely credit rating. Then decide whether "
           "a size or illiquidity adjustment is warranted (see 3.59 and 3.76).",
         trap="Using book values of equity for the weights because no market value exists."),
    dict(id="3.78", lvl="ADVANCED", part=H,
         q="Your WACC in US dollars is 8%. The cash flows are in Brazilian reais. Expected inflation is 2% in the "
           "US and 5% in Brazil. What discount rate do you use?",
         a="Keep currency and rate consistent: either convert the cash flows to dollars at forecast exchange rates "
           "and use 8%, or keep them in reais and use a rate in reais. To convert the rate, adjust for the "
           "inflation difference: (1 + 8%) × (1 + 5%) / (1 + 2%) − 1 = about 11.2%. The shortcut 8% + 3% = 11% is "
           "close but understates it slightly. Done consistently, both routes give the same value.",
         fu="Where does country risk go? Many practitioners add a country risk premium to the cost of equity for "
            "emerging markets, often based on the spread on the government's dollar bonds. Again, do not also "
            "cut the cash flows for the same risk.",
         trap="Discounting cash flows in reais at a dollar WACC. The higher Brazilian inflation is in the cash "
              "flows but not in the rate, which overstates value."),
    dict(id="3.79", lvl="INTERMEDIATE", part=H,
         q="How does preferred stock enter WACC? Equity is $500 at a cost of 11%, preferred stock $100 with an 8% "
           "dividend, and debt $400 at 6% before tax. The tax rate is 25%.",
         a="As a third source of capital with its own weight and cost. Preferred dividends are paid from after-tax "
           "profit, so there is no tax shield. Weights: 50%, 10% and 40% of $1,000. WACC = 50% × 11% + 10% × 8% + "
           "40% × 6% × 75% = 5.5% + 0.8% + 1.8% = 8.1%.",
         trap="Tax-affecting the preferred dividend as if it were interest."),
    dict(id="3.80", lvl="ADVANCED", part=H,
         q="A company has two divisions with very different risks. Do you use one WACC?",
         a="Not if the gap is large. A single company-wide WACC overstates the value of the riskier division and "
           "understates the safer one, and over time it steers investment towards the riskier one. Value each "
           "division with a WACC built from its own peers (unlevered betas, target structure), which suits a "
           "sum-of-the-parts (see 3.7). The company's overall WACC should then be roughly the value-weighted "
           "blend of the divisions' rates.",
         fu="Is the same true of a single project? Yes. The discount rate belongs to the risk of the cash flows, "
            "not to the company that owns them."),

    # ---------------- Part I: putting the valuation together ----------------
    dict(id="3.81", lvl="INTERMEDIATE", part=I,
         q="Your DCF, trading comps and precedents give three different ranges. How do you bring them together?",
         a="First explain the differences, then weigh them. Precedents above comps is expected: control premiums "
           "and synergies (3.2). A DCF far from both points to an assumption to test: growth, margins, WACC or the "
           "terminal value (3.39). Then weigh by situation: in a sale, precedents and what a buyer can pay "
           "(including an LBO) count most; for a listed company's standalone value, comps and the DCF. Show the "
           "ranges side by side on a football field (3.4) and settle on the range where most methods overlap, "
           "with the reasons.",
         trap="Averaging the three midpoints. It hides why they differ, which is what the interviewer wants to "
              "hear."),
    dict(id="3.82", lvl="INTERMEDIATE", part=I,
         q="How would you value a company with negative EBITDA?",
         a="EBITDA and earnings multiples mean nothing when they are negative, so move up the income statement or "
           "out in time. Revenue multiples (EV / revenue, often on next year's figures) against peers at a similar "
           "growth rate and gross margin. Operating metrics where they drive value, such as subscribers or users, "
           "used with care. A DCF long enough for the company to reach a steady margin, with the terminal value "
           "carrying most of the value and tested hard. And precedents, if similar companies have been bought.",
         fu="What is the weakness of a revenue multiple? It ignores profitability. Two companies with the same "
            "revenue can be worth very different amounts if one will never reach a decent margin."),
    dict(id="3.83", lvl="ADVANCED", part=I,
         q="How do you value a bank with a price-to-book multiple? A bank earns a 12% return on equity, its cost of "
           "equity is 10% and it grows 3% a year. Book value per share is $40.",
         a="For banks, equity is the right base, because debt and deposits are part of the business (see 3.5). "
           "The justified price-to-book multiple ties the multiple to returns: P/B = (ROE − g) / (cost of equity "
           "− g) = (12% − 3%) / (10% − 3%) = 9% / 7% = about 1.29x. Value per share = 1.29x × $40 = about $51.43 "
           "(using the unrounded multiple). A bank earning exactly its cost of equity is worth 1.0x book; one "
           "earning less is worth less than book.",
         fu="What do you look at when comparing banks' P/B multiples? Return on tangible equity against the cost "
            "of equity. A higher multiple should come with higher returns."),
    dict(id="3.84", lvl="INTERMEDIATE", part=I,
         q="What is a dividend discount model? Next year's dividend is $2.00 per share, the cost of equity is 9% and "
           "dividends grow 4% a year for ever.",
         a="It values a share as the present value of its future dividends, discounted at the cost of equity, "
           "which gives equity value directly. With constant growth it is the Gordon growth formula: $2.00 / (9% − "
           "4%) = $40.00 per share. It suits companies that pay out most of what they earn on a stable policy, "
           "such as banks, insurers and utilities. If earnings per share are $4.00, the price implies a P/E of "
           "10.0x.",
         fu="Why not use it for a company that pays no dividend? It would value the shares at zero. For those, "
            "value the cash flows instead."),
    dict(id="3.85", lvl="INTERMEDIATE", part=I,
         q="How do you value a company for an IPO? Comps imply $25 per share and the bankers suggest a 10% "
           "discount.",
         a="Mostly with trading comps, since the company is about to join them, cross-checked with a DCF. The "
           "comps-implied value is then usually discounted so new investors have room for gains and the shares "
           "trade well after listing; how large a discount is a judgement on demand and market conditions. Here "
           "the offer price would be about $25 × (1 − 10%) = $22.50 per share, often set as a range around it "
           "for the bookbuild.",
         fu="Who bears the cost of the discount? The existing shareholders who sell, and the company if it issues "
            "new shares: they receive less per share than the market will pay once trading starts."),
    dict(id="3.86", lvl="BASIC", part=I,
         q="How would you value the coffee shop down the street?",
         a="It is private and small, so start with what it earns for an owner. Normalise the profit: pay the owner "
           "a market salary, strip out personal costs and one-offs. Apply a multiple from sales of similar small "
           "businesses, which are usually far lower than listed companies' multiples, because the business is "
           "small, depends on its owner and is hard to sell. Cross-check with a simple DCF at a high discount rate "
           "and with the value of its assets (equipment, the lease, any stock) as a floor.",
         fu="What single thing matters most? Whether the profit survives the owner leaving: the location, the "
            "lease terms and the regular customers."),
    dict(id="3.87", lvl="INTERMEDIATE", part=I,
         q="Which methods would you lead with for: a listed company being sold, a company preparing an IPO, a "
           "distressed retailer, a bank and an early-stage technology company?",
         a="Listed company being sold: precedents and the premiums paid, an LBO analysis for what a financial "
           "buyer can pay, with comps and a DCF alongside. IPO: trading comps, cross-checked with a DCF (3.85). "
           "Distressed retailer: liquidation value and what each class of creditor recovers, plus a DCF of the "
           "restructured business (3.6). Bank: price-to-book against return on equity and a dividend discount "
           "model (3.83, 3.84). Early-stage technology company: revenue multiples against growth peers and a long "
           "DCF tested hard (3.82).",
         trap="Giving the same three methods for every case. The point of the question is the match."),
    dict(id="3.88", lvl="ADVANCED", part=I,
         q="What are the most common mistakes in a valuation, and how do you catch them?",
         a="Mismatches: an enterprise value multiple on net income, or an equity value multiple on EBITDA "
           "(Chapter 2); unlevered cash flow at the cost of equity (3.33); nominal cash flows at a real rate or "
           "the wrong currency (3.55, 3.78). Double counting: cash in the cash flows and the bridge (3.60), the "
           "tax shield in both cash flow and WACC (3.42), a risk in both the forecast and the rate (3.76). A "
           "terminal value that grows without reinvesting (3.61) or implies an unrealistic multiple (3.47). The "
           "wrong share count or a missed debt-like item in the bridge. Catch them by cross-checking: the implied "
           "multiple against comps, the share of value in the terminal value, and a reverse DCF against today's "
           "price.",
         fu="Which one do interviewers test most? The mismatches: which multiple, which cash flow, which rate. "
            "They show whether you understand the logic or memorised the steps."),
]
