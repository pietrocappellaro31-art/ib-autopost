"""Chapter 3: Valuation: comps, precedents, DCF and WACC (88 questions on the site).
Batch 4 (13 Dec 2026): 3.1 to 3.50. Batch 5 adds 3.51 to 3.88 (more DCF, WACC and its inputs; 3.70 fixed by the sample).
Every number is asserted in checks/check_ch03.py. Conventions: 25% tax rate unless a question says otherwise.
3.32 and 3.46 are printed in the free sample and keep the sample's wording.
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
]
