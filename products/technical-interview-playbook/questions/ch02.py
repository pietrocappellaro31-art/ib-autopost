"""Chapter 2: Enterprise value and equity value (50 questions on the site; all 50 written in batch 3, 13 Dec 2026).
Every number is asserted in checks/check_ch02.py. Conventions: 25% tax rate unless a question says otherwise.
2.1 and 2.17 are printed in the free sample and keep the sample's wording.
Fields: id, lvl, part, q, a, walk (unused here), fu (follow-up), trap, note (region or assumption note)."""

CHAPTER = dict(n=2, title="Enterprise value and equity value", planned=50,
               intro="Most valuation questions are really questions about this chapter. Know what each measure "
                     "includes, walk the bridge from one to the other item by item, count diluted shares without "
                     "a calculator, and say at once which transactions move which value.")

A = "The two values"
B = "The bridge, item by item"
C = "Diluted shares"
D = "Matching multiples"
E = "What moves which value"
F = "Putting it together"

Q = [
    # ---------------- Part A: the two values ----------------
    dict(id="2.1", lvl="BASIC", part=A,
         q="What is the difference between enterprise value and equity value?",
         a="Equity value is the value of the company that belongs to common shareholders: share price times diluted "
           "shares. Enterprise value is the value of the core operating business to all capital providers (debt, "
           "preferred, minority holders and equity), net of non-operating assets such as excess cash. Pair EV with "
           "metrics available to all capital providers and measured before interest (revenue, EBITDA, EBIT) and pair "
           "equity value with metrics that belong to shareholders alone (net income, EPS, book value).",
         fu="Which is bigger? EV exceeds equity value when the company has net debt, and is smaller when it has net "
            "cash."),
    dict(id="2.2", lvl="BASIC", part=A,
         q="Why do we need enterprise value at all? Why not just use market capitalisation?",
         a="Because equity value depends on how the business is financed, and enterprise value does not. Two "
           "identical shops, one funded entirely with equity and one half with debt, have very different equity "
           "values but the same operating business. Enterprise value strips out the financing so you can compare "
           "the businesses themselves, and it is closer to what a buyer of the whole company must fund: it buys the "
           "shares, takes on or repays the debt, and gets the cash.",
         fu="So is enterprise value completely independent of capital structure? In the simple model, yes. In "
            "practice, very high debt raises the risk of distress, which can lower the value of the business "
            "itself."),
    dict(id="2.3", lvl="BASIC", part=A,
         q="Share price $20, 100 diluted shares, $500 of debt and $200 of cash. What are equity value and enterprise "
           "value?",
         a="Equity value = $20 × 100 = $2,000. Enterprise value = equity value + debt − cash = $2,000 + $500 − $200 "
           "= $2,300. The company has $300 of net debt, which is exactly the gap between the two.",
         trap="Adding cash instead of subtracting it. Cash is a non-operating asset that a buyer effectively gets "
              "back, so it reduces what the business costs."),
    dict(id="2.4", lvl="BASIC", part=A,
         q="Explain enterprise value and equity value using a house.",
         a="You buy a house for $500, with a $400 mortgage and $100 of your own money. The $500 is the enterprise "
           "value: what the asset is worth, whoever funded it. Your $100 is the equity value: what is left for you "
           "after the lender's claim. If the house rises to $550, the mortgage is still $400, so your equity rises "
           "to $150. A 10% move in the asset is a 50% move in your equity, which is leverage at work.",
         fu="Someone buying the house from you pays $550, but how much of it do you keep? $150, because $400 goes to "
            "repay the mortgage. That is why a buyer thinks in enterprise value and a seller's shareholders think in "
            "equity value."),
    dict(id="2.5", lvl="BASIC", part=A,
         q="Why do you subtract cash when you calculate enterprise value?",
         a="Enterprise value measures the operating business. Cash is not part of operations: it earns little, it "
           "is not what the multiple's EBITDA comes from, and a buyer of the whole company effectively gets it back "
           "on day one, either to keep or to repay debt. So the cost of the business is the price of the shares plus "
           "the debt, less the cash that comes with them. The same logic applies to other non-operating assets, "
           "such as short-term investments and stakes in other companies.",
         trap="Saying you subtract cash because cash is risk-free or because it lowers the share price. The reason "
              "is that it is not part of the business you are valuing."),
    dict(id="2.6", lvl="INTERMEDIATE", part=A,
         q="Can enterprise value be negative? Equity value is $300, debt is $50 and cash is $500.",
         a="Yes. Enterprise value = $300 + $50 − $500 = −$150. The market is paying less for the whole company than "
           "the cash it holds, so it is putting a negative value on the operating business. That usually means "
           "investors expect the business to burn through the cash, doubt the cash can reach shareholders (trapped "
           "abroad, needed for obligations not on your list), or the balance sheet figure is out of date. It can "
           "also simply be a mispricing.",
         fu="Can you use EV/EBITDA for this company? No: a negative multiple means nothing. Value it on its "
            "liquidation value or its cash, and use equity value measures."),
    dict(id="2.7", lvl="INTERMEDIATE", part=A,
         q="Can equity value be negative?",
         a="Market equity value cannot. Shareholders have limited liability, so a share can fall to zero but no "
           "lower. Book equity can be negative, and often is in healthy companies: large buybacks, debt-funded "
           "dividends or years of accumulated losses can push shareholders' equity on the balance sheet below zero "
           "while the market still values the shares highly. Negative book equity alone is not a sign of distress.",
         trap="Treating a negative book value as a negative equity value. In valuation, equity value means market "
              "value unless you say otherwise."),
    dict(id="2.8", lvl="INTERMEDIATE", part=A,
         q="In the bridge, do you use the book value or the market value of debt? A company's $1,000 of bonds trades "
           "at 70% of face value.",
         a="For a healthy company the two are close, so in practice you use the book value from the latest balance "
           "sheet. When they diverge, think about who you are. The market value here is $1,000 × 70% = $700, and "
           "that is the better measure of the debt's economic claim for comparing companies. A buyer, though, often "
           "has to repay the bonds at face value or more when control changes: at a typical change-of-control price "
           "of 101% of face, that is $1,010. So a buyer's enterprise value uses the repayment amount.",
         note="For equity, always use market value: the share price times diluted shares. Book equity is an "
              "accounting residual, not a price."),

    # ---------------- Part B: the bridge ----------------
    dict(id="2.9", lvl="INTERMEDIATE", part=B,
         q="Walk me through the full bridge from equity value to enterprise value. Equity value $1,000, debt $400, "
           "preferred stock $100, noncontrolling interest $50, cash $150 and a 30% stake in an associate worth $80.",
         a="Enterprise value = equity value + debt + preferred stock + noncontrolling interest − cash − non-operating "
           "assets such as equity investments. Here: $1,000 + $400 + $100 + $50 − $150 − $80 = $1,320. The rule "
           "behind every line: add claims that someone other than common shareholders has on the operating "
           "business, and subtract assets that are not part of it.",
         fu="What else can go in? Debt-like items such as pension deficits and, depending on how EBITDA is defined, "
            "lease liabilities. See 2.13 and 2.14."),
    dict(id="2.10", lvl="BASIC", part=B,
         q="Why do you add preferred stock to get enterprise value?",
         a="Preferred stock is a claim on the business that ranks ahead of common shareholders: it usually has a "
           "fixed dividend and a fixed amount repaid on a sale or liquidation, much like debt. It is not part of "
           "common equity value, so to capture everyone who funds the business you add it, normally at its "
           "liquidation preference or market value.",
         fu="What if the preferred stock can convert into common shares? Then it depends on the share price. See "
            "2.26."),
    dict(id="2.11", lvl="INTERMEDIATE", part=B,
         q="Why do you add noncontrolling interest? A parent owns 80% of a subsidiary with $50 of EBITDA, and the "
           "parent's own EBITDA is $100.",
         a="Because of consolidation. The parent controls the subsidiary, so it reports 100% of the subsidiary's "
           "results: consolidated EBITDA is $100 + $50 = $150. But the parent's share price only reflects the 80% it "
           "owns. The other 20%, worth $10 of that EBITDA, belongs to outside shareholders. Adding noncontrolling "
           "interest puts their claim into enterprise value, so the numerator and the denominator both cover 100% of "
           "the subsidiary. See 1.66 for how it appears in the accounts.",
         note="UK and European filings often still call it minority interest. Use its market value if you can "
              "estimate one; book value is the common shortcut."),
    dict(id="2.12", lvl="INTERMEDIATE", part=B,
         q="Why do you subtract equity investments? A company has $200 of EBITDA, $1,500 of equity value, $300 of net "
           "debt and a minority stake in an associate worth $120.",
         a="A stake with significant influence but not control, typically 20% to 50%, uses the equity method (see "
           "1.65): the company records its share "
           "of the associate's net income below EBITDA, and none of the associate's EBITDA is in its own. The share "
           "price, however, includes the value of the stake. To compare like with like you take it out. Enterprise "
           "value = $1,500 + $300 − $120 = $1,680, so EV/EBITDA = $1,680 / $200 = 8.4x. Forget the stake and you get "
           "$1,800 / $200 = 9.0x, and the business looks more expensive than it is.",
         trap="Subtracting the stake at book value when a market value exists. If the associate is listed, use the "
              "market value of the stake."),
    dict(id="2.13", lvl="INTERMEDIATE", part=B,
         q="What is a debt-like item? How would you treat a pension plan with a $500 obligation and $420 of assets?",
         a="A debt-like item is an obligation that will take cash from the business, is not in EBITDA, and is not "
           "already counted as debt. The underfunded pension is the classic case: the deficit is $500 − $420 = $80. "
           "Because contributions to fill it are usually tax-deductible, many bankers add it after tax: $80 × "
           "(1 − 25%) = $60 (see 1.68). Other examples are declared but unpaid dividends, provisions for lawsuits or "
           "restructuring already announced, deferred consideration for past acquisitions and environmental clean-up "
           "obligations.",
         note="Whether to tax-effect the deficit, and which items count as debt-like, varies by bank and country. "
              "Pension deficits matter more for UK and European companies. In a deal, the buyer and seller negotiate "
              "this list line by line."),
    dict(id="2.14", lvl="ADVANCED", part=B,
         q="Do you include lease liabilities in enterprise value? Take a company with $1,000 of enterprise value "
           "before leases, $200 of lease liabilities, and $30 of annual lease cost. Its EBITDA is $100 under US GAAP, "
           "where operating lease cost sits inside EBITDA, and $130 under IFRS 16.",
         a="It depends on the EBITDA you divide by, and the rule is consistency. Under US GAAP the lease cost is "
           "already deducted from EBITDA, so leave the leases out: $1,000 / $100 = 10.0x. Under IFRS 16 the lease "
           "cost is below EBITDA (depreciation and interest), so the leases are financing and belong in enterprise "
           "value: ($1,000 + $200) / $130 = about 9.2x. Both are correct; they are just different measures, so "
           "compare each only with peers measured the same way. The real error is mixing them: $1,000 / $130 = about "
           "7.7x makes the company look far cheaper than it is. See 1.43 and 1.62.",
         trap="Comparing a US company's multiple with a European peer's without adjusting either for leases."),
    dict(id="2.15", lvl="ADVANCED", part=B,
         q="Do you always subtract all of a company's cash? It holds $300 and needs about $50 on hand to run the "
           "business day to day.",
         a="The standard interview answer is yes, subtract it all. A more careful answer subtracts only excess cash: "
           "$300 − $50 = $250 here, since the $50 is as much a part of operations as inventory. Restricted cash, "
           "cash held as collateral and customer money a company holds on others' behalf should not be subtracted "
           "either, and cash trapped abroad may only be worth its amount after the tax due to bring it home. Say "
           "the standard answer, then offer the refinement.",
         note="Practice varies: trading comps usually subtract all reported cash and equivalents for consistency "
              "across peers, while a buyer's diligence looks at minimum cash and trapped cash item by item."),

    # ---------------- Part C: diluted shares ----------------
    dict(id="2.16", lvl="BASIC", part=C,
         q="Why do you use diluted shares rather than basic shares to calculate equity value?",
         a="Because other people hold rights to become shareholders: employee options, restricted stock units, "
           "warrants and convertible securities. If they are in the money, they will turn into shares, and those new "
           "shareholders will own part of the company. Basic shares understate how many slices the equity is cut "
           "into, and in an acquisition the buyer has to pay every holder. Diluted shares count the rights that are "
           "in the money today.",
         fu="Which method do you use for options? The treasury stock method. See 2.17."),
    dict(id="2.17", lvl="INTERMEDIATE", part=C,
         q="Share price $50, 100 basic shares, 10 options with a $30 strike. What is the diluted share count and "
           "equity value?",
         a="Proceeds = 10 × $30 = $300. Shares repurchased = 300 / 50 = 6. Net new shares = 4. Diluted shares = 104. "
           "Equity value = 104 × $50 = $5,200.",
         fu="What if the options had a $60 strike? They are out of the money at $50, so they are ignored: 100 "
            "diluted shares and $5,000 of equity value. Another follow-up: what if the share price were $60? Net new "
            "shares rise to 5, which is why dilution grows with the share price."),
    dict(id="2.18", lvl="INTERMEDIATE", part=C,
         q="Share price $25 and 200 basic shares. Options: 10 with a $10 strike, 8 with a $20 strike and 5 with a $30 "
           "strike. What are the diluted shares and equity value?",
         a="Take each tranche separately. The $30 options are out of the money, so ignore them. The $10 tranche "
           "raises 10 × $10 = $100, which buys back $100 / $25 = 4 shares: 6 net new. The $20 tranche raises 8 × $20 "
           "= $160, which buys back 6.4 shares: 1.6 net new. Diluted shares = 200 + 6 + 1.6 = 207.6, and equity value "
           "= 207.6 × $25 = $5,190.",
         trap="Using the weighted average strike of all 23 options. That lets the out-of-the-money tranche change "
              "the answer when it should be excluded."),
    dict(id="2.19", lvl="INTERMEDIATE", part=C,
         q="Should you count all options outstanding, or only those that have vested and can be exercised?",
         a="It depends on why you are counting. In a takeover, use all in-the-money options outstanding, because "
           "many plans let unvested awards vest early, or be rolled over, when the company is sold, and the buyer has "
           "to deal with all of them. For trading comps, practice differs: many use all outstanding options for a "
           "conservative count, some use only exercisable ones. Pick one convention, state it and apply it to every "
           "company in the set.",
         note="The table of options outstanding and exercisable, with their weighted average strikes, is in the "
              "stock compensation note of the annual report (the 10-K for US companies)."),
    dict(id="2.20", lvl="INTERMEDIATE", part=C,
         q="How do restricted stock units affect diluted shares? A company has 100 basic shares, 6 RSUs and a $50 "
           "share price.",
         a="An RSU is a promise to deliver a share with no exercise price, so the treasury stock method raises no "
           "proceeds and nothing is bought back: each RSU adds a full share. Diluted shares = 100 + 6 = 106 and equity "
           "value = 106 × $50 = $5,300. Performance share units work the same way, counted at the number expected to "
           "vest.",
         trap="Running the treasury stock method on RSUs as if they had a strike. With no strike there is nothing to "
              "repurchase."),
    dict(id="2.21", lvl="INTERMEDIATE", part=C,
         q="Why does the treasury stock method assume the company buys back shares? Show it on 20 warrants with a $40 "
           "strike and a $50 share price.",
         a="When holders exercise, they pay the strike price to the company. The method assumes that cash is used "
           "to buy back shares at today's price, so you count only the shares the company could not fund. Here the "
           "proceeds are 20 × $40 = $800, which buys back $800 / $50 = 16 shares, so dilution is 4 net new shares. "
           "Without the buyback assumption you would count 20 new shares and ignore $800 of cash coming in. Warrants "
           "are treated exactly like options.",
         fu="Is the buyback real? No, it is a convention for keeping cash and shares consistent. With 100 basic "
            "shares, counting all 20 new shares and subtracting the $800 the company receives gives the same equity "
            "value: 104 × $50 and 120 × $50 − $800 are both $5,200."),
    dict(id="2.22", lvl="INTERMEDIATE", part=C,
         q="A company has 100 shares at $50 and a $200 convertible bond that converts at $40 a share. How do you "
           "treat it? And if the share price were $30?",
         a="Compare the conversion value with the face value. The bond converts into $200 / $40 = 5 shares. At $50 "
           "those shares are worth 5 × $50 = $250, more than the $200 face, so holders would convert: treat it as "
           "shares, not debt. Diluted shares = 105, equity value = $5,250, and the $200 leaves the debt line. At $30 "
           "the 5 shares are worth $150, less than $200, so holders would rather be repaid: keep $200 in debt and use "
           "100 shares, for equity value of $3,000. This is the if-converted method; see 1.69 for its effect on EPS.",
         trap="Counting the bond both as debt and as new shares. It is one or the other."),
    dict(id="2.23", lvl="ADVANCED", part=C,
         q="Take the bond in 2.22 at a $50 share price, but it is net share settled: the company repays the $200 "
           "face in cash and delivers shares only for the value above it. How does that change the numbers?",
         a="The conversion value is $250, so the excess over face is $250 − $200 = $50, which is $50 / $50 = 1 new "
           "share. Diluted shares = 101, equity value = 101 × $50 = $5,050, and the $200 principal stays in the bridge "
           "as debt, because it will be paid in cash. Notice the total claim is unchanged: $5,050 + $200 = $5,250, the "
           "same as the equity value under full conversion in 2.22. Settlement terms change how the claim is split "
           "between debt and equity, not its size.",
         note="Accounting rules for diluted EPS and valuation practice do not always count these instruments the same "
              "way. For valuation, follow how the bond's terms say it will actually be settled."),
    dict(id="2.24", lvl="ADVANCED", part=C,
         q="A buyer offers $60 a share for a company with 100 basic shares and 10 options at a $30 strike. The share "
           "price before the offer was $50. What is the equity purchase price?",
         a="Run the treasury stock method at the offer price, not the market price, because that is the price "
           "option holders will be paid at. Proceeds = 10 × $30 = $300, which buys back $300 / $60 = 5 shares, so 5 "
           "net new and 105 diluted shares. Equity purchase price = 105 × $60 = $6,300. At the old $50 price you would "
           "have counted 104 shares, which understates the cost.",
         fu="What makes this circular? When you solve for the price instead, the price sets the share count and "
            "the count sets the price. See 2.48."),
    dict(id="2.25", lvl="INTERMEDIATE", part=C,
         q="Which share count do you start from: the weighted average diluted shares on the income statement, or "
           "something else?",
         a="Something else. The weighted average count is an average over a past period, built for EPS. For a "
           "valuation you want the basic shares outstanding at the latest possible date, usually from the cover of "
           "the most recent annual or quarterly report, adjusted for any buyback or issuance since. Then add dilution "
           "yourself from the options, RSUs and convertibles in the notes, at the share price you are using.",
         trap="Taking diluted EPS shares straight off the income statement. They are stale, and they were diluted at "
              "a different share price."),
    dict(id="2.26", lvl="INTERMEDIATE", part=C,
         q="A company has $100 of convertible preferred stock that converts into 4 shares. How do you treat it at a "
           "share price of $30, and at $20?",
         a="Same test as a convertible bond. At $30 the conversion value is 4 × $30 = $120, above the $100 "
           "preference, so holders convert: add 4 shares to the diluted count and leave the preferred out of the "
           "bridge. At $20 the conversion value is $80, below $100, so they keep the preference: add $100 of preferred "
           "in the bridge and no new shares.",
         trap="Adding the preferred in the bridge and the 4 shares to the count at the same time."),

    # ---------------- Part D: matching multiples ----------------
    dict(id="2.27", lvl="BASIC", part=D,
         q="Which multiples use enterprise value, and which use equity value?",
         a="Match the numerator to the people the denominator belongs to. Metrics before interest belong to all "
           "capital providers, so they go with enterprise value: EV/revenue, EV/EBITDA, EV/EBIT and EV/unlevered free "
           "cash flow. Metrics after interest belong to shareholders alone, so they go with equity value: price to "
           "earnings (P/E), price to book value, and price to levered free cash flow.",
         fu="Where does a dividend yield fit? With equity value: dividends go only to shareholders."),
    dict(id="2.28", lvl="BASIC", part=D,
         q="Why is EV/net income a mismatch? And what is wrong with equity value / EBITDA?",
         a="Net income is what is left after the debt holders have been paid their interest, so it belongs to "
           "shareholders only, while enterprise value includes the debt holders' claim. Dividing one by the other "
           "mixes two groups. Equity value / EBITDA fails the other way: EBITDA is earned for everyone, but equity "
           "value is only one group's slice. Either way, two companies with identical businesses and different debt "
           "would show different multiples for no operating reason.",
         fu="Can you show it with numbers? See 2.30."),
    dict(id="2.29", lvl="BASIC", part=D,
         q="Enterprise value is $1,200, EBITDA $150, EBIT $100, equity value $800 and net income $50. Calculate "
           "EV/EBITDA, EV/EBIT and P/E.",
         a="EV/EBITDA = $1,200 / $150 = 8.0x. EV/EBIT = $1,200 / $100 = 12.0x. P/E = $800 / $50 = 16.0x. The P/E is "
           "the highest because net income is the smallest number, after depreciation, interest and tax, not because "
           "the shares are expensive in any deeper sense.",
         trap="Comparing a P/E with an EV/EBITDA multiple. They measure different things and are never compared "
              "directly."),
    dict(id="2.30", lvl="INTERMEDIATE", part=D,
         q="Two companies each have $100 of EBITDA, $20 of D&A and $800 of enterprise value. A has no debt and no "
           "cash. B has $400 of debt at 5%. Compare their EV/EBITDA and P/E.",
         a="EV/EBITDA is 8.0x for both: same business, same multiple. P/E differs. A: net income = $80 × 75% = $60, "
           "equity value $800, so P/E = about 13.3x. B: interest is $400 × 5% = $20, so net income = ($80 − $20) × "
           "75% = $45, equity value = $800 − $400 = $400, and P/E = about 8.9x. B is not cheaper as a business; its "
           "P/E is lower because its earnings are leveraged and therefore riskier.",
         fu="Which multiple would you lead with in a comps table of companies with very different debt levels? "
            "EV/EBITDA, because it is not affected by capital structure."),
    dict(id="2.31", lvl="BASIC", part=D,
         q="When would you use EV/revenue instead of EV/EBITDA?",
         a="When EBITDA is negative or too small to be meaningful: early-stage and fast-growing companies, or a "
           "business at the bottom of a cycle. It is also a quick cross-check. Its weakness is that it ignores "
           "margins entirely, so two companies with the same revenue multiple can be very differently priced on "
           "the profit they actually make. Pair it with growth and margin so the comparison means something.",
         trap="Pairing revenue with equity value. Revenue is earned for all capital providers, so it goes with "
              "enterprise value."),
    dict(id="2.32", lvl="INTERMEDIATE", part=D,
         q="Which is better, EV/EBITDA or P/E?",
         a="Neither in general; it depends on the company. EV/EBITDA ignores capital structure, tax and depreciation "
           "policy, so it compares businesses with different leverage and accounting fairly, and it is the default "
           "for most industrial and services companies. But it ignores capex, so capital-heavy businesses look "
           "cheaper than they are. P/E captures everything down to the bottom line and is what most investors quote, "
           "but it is distorted by leverage, one-off items and tax. Say which you would lead with for the company in "
           "front of you, and why.",
         fu="What would you use for a capital-heavy business? EV/EBIT or EV/(EBITDA − capex), which charge for the "
            "assets it has to keep replacing."),
    dict(id="2.33", lvl="INTERMEDIATE", part=D,
         q="Why don't you use enterprise value and EV/EBITDA for banks?",
         a="For a bank, debt and deposits are not financing; they are the raw material of the business, and interest "
           "is its main operating cost. Separating the operating business from its financing makes no sense, so "
           "enterprise value is not meaningful. Banks are valued on equity measures: P/E, price to book value and "
           "price to tangible book value, often alongside return on equity. Insurers are treated similarly.",
         fu="Why price to tangible book? Regulators and investors focus on capital that could absorb losses, and "
            "goodwill cannot."),
    dict(id="2.34", lvl="INTERMEDIATE", part=D,
         q="What is a free cash flow yield? Equity value is $1,000 and levered free cash flow $60; enterprise value is "
           "$1,400 and unlevered free cash flow $84.",
         a="It is the free cash flow divided by the matching value, the inverse of a cash flow multiple. Levered free "
           "cash flow is after interest, so it goes with equity value: $60 / $1,000 = 6.0%, equivalent to a price to "
           "free cash flow of about 16.7x. Unlevered free cash flow is before interest, so it goes with enterprise "
           "value: $84 / $1,400 = 6.0%. Investors like yields because they compare directly with bond yields and the "
           "company's cost of capital.",
         trap="Dividing unlevered free cash flow by market capitalisation. It is the same mismatch as EV/net income."),
    dict(id="2.35", lvl="ADVANCED", part=D,
         q="Should EBITDA add back stock-based compensation? Enterprise value is $2,000, EBITDA after the stock "
           "compensation charge is $160, and the charge is $40.",
         a="Many companies report an adjusted EBITDA that adds it back: $160 + $40 = $200, so EV/adjusted EBITDA = "
           "$2,000 / $200 = 10.0x, against $2,000 / $160 = 12.5x on EBITDA after the charge. The argument against the "
           "add-back is strong: shares are paid to employees instead of cash, so it is a real cost to shareholders. "
           "If you add it back, at least count the resulting dilution fully in the share count. Whatever you do, "
           "treat every company in the comps set the same way.",
         note="Practice differs most in technology, where stock compensation is large. Some analysts show both "
              "versions."),

    # ---------------- Part E: what moves which value ----------------
    dict(id="2.36", lvl="BASIC", part=E,
         q="A company raises $100 of debt and keeps the cash. What happens to enterprise value and equity value?",
         a="Neither changes, in the simple case. Debt goes up by $100 and cash goes up by $100, so net debt is "
           "unchanged and enterprise value is the same. Equity value does not change either: the company has not "
           "done anything with the money yet.",
         fu="And when it spends the cash on a factory? See 2.41."),
    dict(id="2.37", lvl="BASIC", part=E,
         q="A company issues $100 of new shares for cash. What happens to enterprise value and equity value?",
         a="Equity value rises by $100: there are more shares, and in theory the price per share does not move "
           "because the new money is worth exactly what was paid for it. Enterprise value does not change: the $100 "
           "added to equity value is offset by the $100 of extra cash you subtract.",
         trap="Saying the share price falls because of dilution. Issuing at a fair price brings in value equal to the "
              "new shares; dilution only hurts if shares are sold too cheaply."),
    dict(id="2.38", lvl="BASIC", part=E,
         q="A company uses $100 of cash to repay $100 of debt. What happens to enterprise value and equity value?",
         a="Neither changes. Debt falls by $100 and cash falls by $100, so net debt, enterprise value and equity value "
           "all stay where they were. Leverage is lower, but the operating business is the same and shareholders own "
           "the same thing.",
         fu="Could the share price still react? In practice it can, if the market thinks the company was over- or "
            "under-levered. The simple answer ignores that."),
    dict(id="2.39", lvl="BASIC", part=E,
         q="A company pays a $50 dividend. What happens to enterprise value and equity value?",
         a="Equity value falls by $50: that cash has left the company and is now in shareholders' pockets, so the "
           "shares are worth $50 less in total (this is why a share price drops on the ex-dividend date). Enterprise "
           "value does not change: equity value is down $50, cash is down $50, and subtracting $50 less cash adds the "
           "$50 back.",
         trap="Saying shareholders are worse off. They hold $50 less in shares and $50 more in cash."),
    dict(id="2.40", lvl="INTERMEDIATE", part=E,
         q="A company with 100 shares at $10 buys back $100 of its shares. What happens to equity value, the share "
           "price and enterprise value?",
         a="It buys 10 shares at $10. Equity value falls by $100, from $1,000 to 90 × $10 = $900, because cash has "
           "gone to the selling shareholders. The share price stays at $10 in theory: the remaining shares own a "
           "company with $100 less cash, and there are proportionally fewer of them. Enterprise value is unchanged, "
           "since equity value and cash both fell by $100.",
         fu="Then why do buybacks often lift EPS? Fewer shares share the earnings, and the cash used was earning "
            "little interest. But a higher EPS bought that way is not the same as more value."),
    dict(id="2.41", lvl="INTERMEDIATE", part=E,
         q="A company spends $100 of cash on a new factory. What happens to enterprise value and equity value?",
         a="Enterprise value rises by $100 and equity value is unchanged, assuming the factory is worth what was "
           "paid. Cash, a non-operating asset subtracted from enterprise value, has turned into an operating asset "
           "inside the business. Shareholders still own the same total value: $100 less cash, $100 more factory.",
         fu="What if the market thinks the factory is a bad investment, worth only $70? Equity value falls by $30 "
            "and enterprise value rises by only $70."),
    dict(id="2.42", lvl="INTERMEDIATE", part=E,
         q="A company buys another business, with an enterprise value of $300, for $300 of cash. What happens to its "
           "enterprise value and equity value? What if it pays in shares, or with new debt?",
         a="With cash, enterprise value rises by $300 and equity value is unchanged: cash falls by $300 and the "
           "company now owns $300 more of operating business. With new shares, equity value rises by $300 and "
           "enterprise value rises by $300. With new debt, debt rises by $300, enterprise value rises by $300 and "
           "equity value is unchanged. The funding decides what happens to equity value; enterprise value rises by "
           "the value of the business bought in every case.",
         note="All three assume the buyer paid fair value. Overpay, and equity value falls by the overpayment."),
    dict(id="2.43", lvl="INTERMEDIATE", part=E,
         q="A company borrows $100 and pays it all out as a dividend. What happens to enterprise value and equity "
           "value?",
         a="Equity value falls by $100 and enterprise value is unchanged. Debt rises by $100, the cash raised leaves "
           "as the dividend, so net debt is up $100, and equity value is down $100. The business is the same; it is "
           "simply funded with more debt and less equity. This is a dividend recapitalisation, common in private "
           "equity.",
         trap="Forgetting that shareholders received the $100. Their shares are worth less, but they hold the cash."),
    dict(id="2.44", lvl="INTERMEDIATE", part=E,
         q="Holders convert $200 of convertible bonds into shares. What happens to enterprise value and equity value?",
         a="Debt falls by $200 and equity value rises by $200, so enterprise value does not change. The claim on the "
           "business has moved from the debt line to the equity line. If your diluted share count already treated the "
           "bond as in the money (see 2.22), nothing changes at all: you were already counting it as shares.",
         fu="Why might the share price still dip on conversion? If the market had not fully priced the dilution. In "
            "the simple model it does not."),
    dict(id="2.45", lvl="INTERMEDIATE", part=E,
         q="Equity value is $1,000 and net debt is $500. The share price rises 10%. What happens to enterprise value? "
           "And if the company had $200 of net cash instead?",
         a="Equity value rises by $100 to $1,100, and enterprise value rises by the same $100, from $1,500 to "
           "$1,600: about 6.7%. With net cash of $200, enterprise value goes from $800 to $900, a rise of 12.5%. The "
           "dollar change is identical, but the percentage change in enterprise value is smaller than the share "
           "price move when there is net debt and larger when there is net cash.",
         fu="So which moves more in percentage terms for a leveraged company, its equity or its enterprise value? "
            "Its equity. That is leverage, as in the house in 2.4."),
    dict(id="2.46", lvl="INTERMEDIATE", part=E,
         q="A company records a $50 goodwill impairment. What happens to enterprise value and equity value?",
         a="Nothing, in theory. The impairment is a non-cash accounting charge that admits a past acquisition was "
           "worth less than was paid; it moves no cash and, since it is usually not tax-deductible, saves no tax. "
           "Book equity falls by $50, but market values were already based on what the business is expected to earn. "
           "If the announcement tells investors something new about the business, the share price may still move.",
         trap="Confusing book equity with equity value. The balance sheet changes; the market value need not."),

    # ---------------- Part F: putting it together ----------------
    dict(id="2.47", lvl="INTERMEDIATE", part=F,
         q="Your DCF gives an enterprise value of $2,000. The company has $600 of debt, $100 of cash, $50 of preferred "
           "stock, $50 of noncontrolling interest and 50 diluted shares. What is the implied share price?",
         a="Walk the bridge backwards. Equity value = $2,000 − $600 + $100 − $50 − $50 = $1,400. Implied share price "
           "= $1,400 / 50 = $28. Every item you added to go from equity value to enterprise value, you subtract to go "
           "back, and the cash you subtracted, you add.",
         fu="What if some of those 50 diluted shares come from options? Then the count itself depends on the price. "
            "See 2.48."),
    dict(id="2.48", lvl="ADVANCED", part=F,
         q="Implied equity value is $1,400. There are 50 basic shares and 5 options with a $20 strike. What is the "
           "implied share price?",
         a="The share count depends on the price, and the price depends on the count. Avoid iterating with a "
           "shortcut: if all the options are in the money, assume they are exercised, add the strike proceeds to "
           "equity value and divide by all the shares. Price = ($1,400 + 5 × $20) / (50 + 5) = $1,500 / 55 = about "
           "$27.27. Check it with the treasury stock method at that price: $100 of proceeds buys back about 3.67 "
           "shares, so about 51.33 diluted shares, and 51.33 × $27.27 is about $1,400. It ties.",
         trap="Using the shortcut when some options are out of the money at the answer. Drop those options and solve "
              "again with the rest."),
    dict(id="2.49", lvl="INTERMEDIATE", part=F,
         q="A target has 100 diluted shares at $40, $1,000 of net debt and $500 of EBITDA. A buyer offers a 25% "
           "premium. What are the equity purchase price, the transaction value and the multiple paid?",
         a="Offer price = $40 × 1.25 = $50 a share, so the equity purchase price is 100 × $50 = $5,000. Transaction "
           "value (the purchase enterprise value) = $5,000 + $1,000 = $6,000, so the buyer pays $6,000 / $500 = 12.0x "
           "EBITDA. Before the offer the company traded at ($4,000 + $1,000) / $500 = 10.0x. That gap is why "
           "precedent transaction multiples usually sit above trading multiples: they include a control premium.",
         note="With options outstanding, recount diluted shares at the $50 offer price before multiplying. See 2.24."),
    dict(id="2.50", lvl="INTERMEDIATE", part=F,
         q="Is enterprise value what a buyer actually pays? Equity value is $5,000, debt $1,000 and cash $200.",
         a="Close, but not exactly. Enterprise value is $5,000 + $1,000 − $200 = $5,800. To own the company outright "
           "the buyer pays shareholders $5,000 (plus any premium), usually has to repay or refinance the $1,000 of "
           "debt because of change-of-control clauses, and gets the $200 of cash, so the net cost is about $5,800. On "
           "top come the premium, advisory and financing fees, any debt repaid above face value (see 2.8) and other "
           "costs triggered by the sale, such as payments to management.",
         fu="So why quote enterprise value at all? Because it is the best single figure for what the business "
            "itself costs, whatever its financing."),
]
