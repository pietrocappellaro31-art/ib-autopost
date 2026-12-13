"""Chapter 1: Accounting and the three statements (97 questions on the site; this file holds them as they are written).
Every number is asserted in checks/check_ch01.py. Conventions: 25% tax rate, tax paid in cash in the same period,
unless a question says otherwise. Fields: id, lvl, part, q, a (the answer to say out loud, then the reasoning),
walk (optional rows for the three statements), fu (follow-up), trap, note (region or assumption note)."""

CHAPTER = dict(n=1, title="Accounting and the three statements", planned=97,
               intro="Every technical interview starts here. Know the three statements cold, then practise the "
                     "walk-throughs until you can do any of them in under a minute: income statement, cash flow "
                     "statement, balance sheet, and a check that the balance sheet balances.")

IS, CF, BS = "Income statement", "Cash flow statement", "Balance sheet"

Q = [
    # ---------------- Part A ----------------
    dict(id="1.1", lvl="BASIC", part="The three statements",
         q="What are the three financial statements, and what does each one tell you?",
         a="The income statement shows profit over a period: revenue less expenses, ending in net income. The balance "
           "sheet is a snapshot at one date: what the company owns (assets), what it owes (liabilities) and what is "
           "left for shareholders (equity), with assets always equal to liabilities plus equity. The cash flow "
           "statement shows how cash moved over the period, split into operating, investing and financing "
           "activities. Profit and cash are different things, which is why you need both the income statement and "
           "the cash flow statement.",
         fu="Which statement is a point in time rather than a period? The balance sheet."),
    dict(id="1.2", lvl="BASIC", part="The three statements",
         q="How do the three statements connect?",
         a="Net income from the income statement is the first line of the cash flow statement. The cash flow "
           "statement adjusts it for non-cash items and working capital, then adds investing and financing flows to "
           "arrive at the net change in cash. That change, added to beginning cash, gives ending cash on the balance "
           "sheet. Net income (less dividends) also rolls into retained earnings in shareholders' equity, and items "
           "such as capex, depreciation, debt issuance and repayment move the matching balance sheet accounts. A "
           "useful check: every line on the cash flow statement is the change in a balance sheet account, so if the "
           "balance sheet balances after all your entries, the links are right.",
         fu="Where does balance sheet cash come from? It is the ending cash balance from the cash flow statement, "
            "never a typed-in number."),
    dict(id="1.3", lvl="BASIC", part="The three statements",
         q="If you could look at only one statement to judge a company's health, which would you pick?",
         a="The cash flow statement. It starts from net income, so you still see profitability, and it shows whether "
           "that profit turns into cash, how much the business reinvests and how it is funded. Profit can be shaped by "
           "accounting choices; cash is much harder to dress up. For a company close to distress you could argue for "
           "the balance sheet instead, because what matters most then is how much debt there is, when it is due and "
           "what liquid assets can cover it.",
         fu="And if you had two? Balance sheet and income statement, because you can rebuild most of the cash flow "
            "statement from two balance sheets and the income statement between them."),
    dict(id="1.4", lvl="BASIC", part="The three statements",
         q="Why is net income different from the cash a company generates?",
         a="Because the income statement uses accrual accounting: revenue is recorded when it is earned and expenses "
           "when they are incurred, not when cash moves. Three things open the gap. Non-cash charges such as "
           "depreciation, amortisation and stock-based compensation reduce profit without using cash. Working capital "
           "timing: a sale on credit is revenue today and cash later. And investing and financing flows such as capex, "
           "borrowing and dividends move cash without touching the income statement.",
         trap="Saying depreciation is the only difference. Working capital swings can be just as large, especially in "
              "growing companies."),
    dict(id="1.5", lvl="BASIC", part="The three statements",
         q="Walk me through the income statement.",
         a="Revenue, less cost of goods sold, gives gross profit. Less operating expenses (selling, general and "
           "administrative costs, research and development, and depreciation and amortisation if they are shown "
           "separately) gives operating income, or EBIT. Less net interest expense, plus or minus other non-operating "
           "items, gives pre-tax income. Less income tax gives net income. Below that you may see earnings per share: "
           "net income divided by the weighted average share count, basic and diluted.",
         fu="Where is depreciation? Often embedded in cost of goods sold and operating expenses rather than on its own "
            "line, which is why you take it from the cash flow statement when you calculate EBITDA."),
    dict(id="1.6", lvl="BASIC", part="The three statements",
         q="Walk me through the cash flow statement.",
         a="Three sections. Cash from operations starts with net income, adds back non-cash charges such as "
           "depreciation, amortisation and stock-based compensation, removes non-cash gains, and adjusts for changes "
           "in working capital. Cash from investing covers capex, acquisitions, asset sales and purchases or sales of "
           "investments. Cash from financing covers issuing and repaying debt, issuing and buying back shares, and "
           "dividends. The three add up to the net change in cash, which links to the balance sheet.",
         note="US GAAP puts interest paid and dividends received in operations. IFRS lets companies choose where "
              "interest and dividends sit, so check before you compare two companies."),
    dict(id="1.7", lvl="BASIC", part="The three statements",
         q="What are the main items on a balance sheet?",
         a="Assets: cash, accounts receivable, inventory and prepaid expenses (current), then property, plant and "
           "equipment, intangible assets, goodwill and long-term investments. Liabilities: accounts payable, accrued "
           "expenses and deferred revenue (current), then debt, lease liabilities and deferred tax liabilities. "
           "Equity: common stock and additional paid-in capital, retained earnings, treasury stock and accumulated "
           "other comprehensive income. Assets equal liabilities plus equity, always.",
         fu="What makes an item current? It is expected to turn into cash, or be settled, within a year."),
    dict(id="1.8", lvl="BASIC", part="The three statements",
         q="What is working capital, and why do bankers usually exclude cash and debt from it?",
         a="The textbook definition is current assets less current liabilities. In a model we normally use operating "
           "working capital: receivables, inventory and prepaid expenses, less payables, accrued expenses and deferred "
           "revenue. Cash and short-term debt come out because they are financing items, not part of running the "
           "business, and they are already counted elsewhere in valuation (in net debt). An increase in operating "
           "working capital uses cash; a decrease releases it.",
         trap="Getting the sign wrong. If receivables rise, cash falls, so the change in an asset goes into the cash "
              "flow statement with the opposite sign."),
    dict(id="1.9", lvl="INTERMEDIATE", part="The three statements",
         q="Can working capital be negative? Is that a bad sign?",
         a="Yes, and often it is a good sign. Supermarkets and many online retailers sell their stock and collect cash "
           "from customers before they pay their suppliers, so payables exceed receivables and inventory. "
           "Subscription businesses collect cash up front and book deferred revenue. In both cases suppliers or "
           "customers are funding the business. It is a warning sign only when it reflects a company that cannot pay "
           "its bills on time, so look at why it is negative before you judge it.",
         fu="What happens to cash when a negative working capital business grows? It generates cash, because the "
            "liabilities that fund it grow with sales."),
    dict(id="1.10", lvl="BASIC", part="The three statements",
         q="When is revenue recognised?",
         a="When the company has delivered what it promised and earned the right to be paid, not when cash arrives. "
           "Under both US GAAP (ASC 606) and IFRS 15 the test is the transfer of control of a good or service to the "
           "customer. So a one-year software subscription paid up front is recognised month by month as the service "
           "is provided, and a sale on 60-day credit terms is recognised on delivery even though the cash comes later.",
         fu="What is the balance sheet entry for cash received before the revenue is earned? Deferred revenue, a "
            "liability. See 1.21."),
    dict(id="1.11", lvl="BASIC", part="The three statements",
         q="Why do we add depreciation back on the cash flow statement?",
         a="Because it reduced net income without any cash leaving the business that year. The cash went out when the "
           "asset was bought, and that purchase was recorded as capex in investing. Depreciation spreads that cost "
           "over the asset's useful life on the income statement, so to get from net income to cash you add it back. "
           "The only cash effect of depreciation is the tax it saves.",
         trap="Saying depreciation is added back because it is a source of cash. It is not a source; it was simply "
              "never a use in that period."),
    dict(id="1.12", lvl="INTERMEDIATE", part="The three statements",
         q="If depreciation is non-cash, why does it matter in a valuation?",
         a="Two reasons. It lowers taxable income, so it saves real cash in taxes. And it is a rough proxy for the "
           "capex needed to keep the asset base going: a business with heavy depreciation usually has to keep "
           "spending on equipment. That is why a DCF adds depreciation back but also deducts capex, and why "
           "EV/EBITDA can make a capital-intensive company look cheaper than EV/EBIT would.",
         fu="When is depreciation a poor guide to future capex? In a fast-growing company, where capex runs well "
            "above depreciation, or an ageing one that is under-investing."),

    # ---------------- Part B ----------------
    dict(id="1.13", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="Walk through what happens when depreciation goes up by $10.",
         a="Operating income falls $10 and net income falls $7.50; cash rises $2.50, the tax saving.",
         walk=[(IS, "Operating income falls $10. With a 25% tax rate, net income falls $7.50."),
               (CF, "Net income is down $7.50, but you add back the $10 of depreciation since it is non-cash, so cash "
                    "from operations rises $2.50 (the tax saving)."),
               (BS, "Cash up $2.50, net PP&E down $10, so assets fall $7.50. Retained earnings fall $7.50, so equity "
                    "falls $7.50. Both sides balance.")],
         fu="So higher depreciation is good for cash? Only through the tax shield, and only if there is taxable income "
            "to shelter; it always lowers reported profit."),
    dict(id="1.14", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company buys $100 of equipment with cash. Walk me through the statements.",
         a="Nothing on the income statement yet; cash moves into equipment on the balance sheet.",
         walk=[(IS, "No change. Buying an asset is not an expense."),
               (CF, "Capex of $100 in investing, so cash falls $100."),
               (BS, "Cash down $100, PP&E up $100. Total assets unchanged, so it balances.")],
         fu="When does the income statement feel it? Through depreciation over the asset's life. See 1.15."),
    dict(id="1.15", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="That $100 of equipment is depreciated straight line over five years. What happens in year one?",
         a="Depreciation of $20 cuts net income by $15 and raises cash by $5.",
         walk=[(IS, "Depreciation $100 / 5 = $20. Pre-tax income falls $20; at 25% tax, net income falls $15."),
               (CF, "Net income down $15, add back $20 of depreciation: cash from operations up $5."),
               (BS, "Cash up $5, net PP&E down $20, so assets down $15. Retained earnings down $15. Balanced.")],
         fu="What is the net book value of the equipment after year one? $80."),
    dict(id="1.16", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company buys $10 of inventory with cash. Walk me through it.",
         a="Cash turns into inventory; no profit effect until the goods are sold.",
         walk=[(IS, "No change. Inventory becomes an expense (cost of goods sold) only when it is sold."),
               (CF, "The $10 increase in inventory is a use of cash in operations: cash from operations down $10."),
               (BS, "Cash down $10, inventory up $10. Assets unchanged.")],
         trap="Putting the purchase in investing. Inventory is working capital, so it sits in operations."),
    dict(id="1.17", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company makes a $10 sale on credit, with no cost attached. Walk me through it.",
         a="Net income rises $7.50 but cash falls $2.50, because tax is paid now and the customer pays later.",
         walk=[(IS, "Revenue up $10, pre-tax income up $10, net income up $7.50."),
               (CF, "Net income up $7.50, less the $10 increase in accounts receivable: cash from operations "
                    "down $2.50."),
               (BS, "Cash down $2.50, receivables up $10, so assets up $7.50. Retained earnings up $7.50. Balanced.")],
         fu="Is it realistic that cash falls on a sale? It follows from our assumption that tax is paid in the same "
            "period. The point to make is that profit arrives before cash."),
    dict(id="1.18", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="The customer then pays the $10 receivable. What changes?",
         a="Only the balance sheet mix and cash from operations.",
         walk=[(IS, "No change. The revenue was recorded when it was earned."),
               (CF, "The $10 decrease in receivables is a source of cash: cash from operations up $10."),
               (BS, "Cash up $10, receivables down $10. Assets unchanged.")]),
    dict(id="1.19", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company sells inventory that cost $10 for $15 in cash. Walk me through it.",
         a="Net income rises $3.75 and cash rises $13.75.",
         walk=[(IS, "Revenue $15, cost of goods sold $10, pre-tax income up $5, tax $1.25, net income up $3.75."),
               (CF, "Net income up $3.75, plus the $10 decrease in inventory: cash from operations up $13.75."),
               (BS, "Cash up $13.75, inventory down $10, so assets up $3.75. Retained earnings up $3.75. Balanced.")],
         fu="Why is the cash gain so much bigger than the profit? The $10 of inventory was already paid for, so "
            "selling it releases cash that was tied up, on top of the $3.75 of profit."),
    dict(id="1.20", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company writes down $10 of inventory. Walk me through it.",
         a="Net income falls $7.50 and cash rises $2.50 from the tax saving, if the write-down is tax-deductible.",
         walk=[(IS, "A $10 charge (usually inside cost of goods sold). Pre-tax income down $10, net income down "
                    "$7.50."),
               (CF, "Net income down $7.50, add back the $10 non-cash write-down: cash from operations up $2.50."),
               (BS, "Cash up $2.50, inventory down $10, so assets down $7.50. Retained earnings down $7.50. "
                    "Balanced.")],
         fu="What if the tax authority only allows the deduction when the goods are sold or scrapped? Then there is no "
            "cash tax saving yet: cash taxes stay the same, and the $2.50 sits as a deferred tax asset instead. See "
            "1.36."),
    dict(id="1.21", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A customer prepays $120 for a 12-month subscription. Walk me through the day of payment and the first "
           "month.",
         a="Cash and deferred revenue both rise $120 on day one; each month $10 becomes revenue.",
         walk=[(IS, "Day one: nothing. Month one: revenue up $10, net income up $7.50."),
               (CF, "Day one: the $120 increase in deferred revenue is a source of cash, so cash from operations is up "
                    "$120. Month one: net income up $7.50, less the $10 fall in deferred revenue: down $2.50."),
               (BS, "Day one: cash up $120, deferred revenue (a liability) up $120. Month one: cash down $2.50 "
                    "against deferred revenue down $10 and retained earnings up $7.50. Balanced both times.")],
         note="This taxes the income as it is earned. Some tax systems, including parts of the US rules, tax certain "
              "advance payments when they are received. State the assumption you are using."),
    dict(id="1.22", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company accrues $10 of wages that it will pay next month. Walk me through it.",
         a="Net income falls $7.50 and cash rises $2.50 this period, because the wages are expensed but not yet "
           "paid.",
         walk=[(IS, "Operating expenses up $10, net income down $7.50."),
               (CF, "Net income down $7.50, plus the $10 increase in accrued liabilities: cash from operations "
                    "up $2.50."),
               (BS, "Cash up $2.50. Accrued liabilities up $10 and retained earnings down $7.50, so liabilities "
                    "and equity are up $2.50. Balanced.")],
         fu="What happens when the wages are paid? Accrued liabilities fall $10 and cash falls $10. No income "
            "statement effect."),
    dict(id="1.23", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company prepays $12 for a year of insurance. Walk me through the payment and the first month.",
         a="The payment turns cash into a prepaid asset; each month $1 is expensed.",
         walk=[(IS, "Payment: nothing. Month one: $1 of insurance expense, net income down $0.75."),
               (CF, "Payment: the $12 increase in prepaid expenses uses cash in operations. Month one: net income "
                    "down $0.75, plus the $1 fall in prepaid expenses: up $0.25."),
               (BS, "Payment: cash down $12, prepaid expenses up $12. Month one: cash up $0.25, prepaid down $1, "
                    "so assets down $0.75, matching retained earnings down $0.75.")],
         fu="What is the mirror image of a prepaid expense? Deferred revenue on the other company's books."),
    dict(id="1.24", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company records $10 of stock-based compensation. Walk me through it.",
         a="Net income falls $7.50, cash rises $2.50 if the expense is deductible, and equity rises $2.50 net.",
         walk=[(IS, "Operating expenses up $10, net income down $7.50."),
               (CF, "Net income down $7.50, add back $10 of non-cash compensation: cash from operations up $2.50."),
               (BS, "Cash up $2.50. Equity: retained earnings down $7.50, additional paid-in capital up $10 for the "
                    "shares granted, so equity up $2.50. Balanced.")],
         note="Simplified. In the US the tax deduction usually comes when awards vest or are exercised, at that "
              "day's value, so the tax effect in a given year differs from 25% of the expense."),
    dict(id="1.25", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company raises $100 of debt. Walk me through it.",
         a="Cash and debt both rise $100; no income statement effect until interest is charged.",
         walk=[(IS, "No change."),
               (CF, "Debt issued: cash from financing up $100."),
               (BS, "Cash up $100, debt up $100. Balanced.")]),
    dict(id="1.26", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="The company pays $10 of interest on that debt. Walk me through it.",
         a="Net income and cash both fall $7.50.",
         walk=[(IS, "Interest expense up $10, pre-tax income down $10, net income down $7.50."),
               (CF, "Net income down $7.50 flows through cash from operations; nothing to add back."),
               (BS, "Cash down $7.50, retained earnings down $7.50. Balanced.")],
         note="Under US GAAP interest paid sits in operations. Under IFRS a company may show it in financing; the "
              "total change in cash is the same."),
    dict(id="1.27", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="The company repays $20 of debt principal. Walk me through it.",
         a="Cash and debt both fall $20; principal repayment is not an expense.",
         walk=[(IS, "No change."),
               (CF, "Debt repaid: cash from financing down $20."),
               (BS, "Cash down $20, debt down $20. Balanced.")],
         trap="Running principal through the income statement. Only interest is an expense."),
    dict(id="1.28", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company issues $100 of new shares. Walk me through it.",
         a="Cash and equity both rise $100.",
         walk=[(IS, "No change."),
               (CF, "Shares issued: cash from financing up $100."),
               (BS, "Cash up $100. Common stock and additional paid-in capital up $100. Balanced.")]),
    dict(id="1.29", lvl="BASIC", part="Walk-throughs: one change, three statements",
         q="A company pays a $10 dividend. Walk me through it.",
         a="Cash and retained earnings both fall $10; a dividend is not an expense.",
         walk=[(IS, "No change. Dividends are a distribution of profit, not a cost of earning it."),
               (CF, "Dividends paid: cash from financing down $10."),
               (BS, "Cash down $10, retained earnings down $10. Balanced.")],
         trap="Putting the dividend on the income statement, or forgetting it reduces retained earnings."),
    dict(id="1.30", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company buys back $50 of its own shares. Walk me through it, and say what happens to EPS.",
         a="Cash and equity both fall $50; earnings per share usually rise because there are fewer shares.",
         walk=[(IS, "No change to net income in the period of the buyback."),
               (CF, "Share repurchase: cash from financing down $50."),
               (BS, "Cash down $50. Treasury stock, a negative line within equity, grows by $50, so equity is down "
                    "$50. Balanced.")],
         fu="Does a buyback always raise EPS? Not if it is funded with cash or debt whose after-tax cost is higher "
            "than the company's earnings yield. See 1.50."),
    dict(id="1.31", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company records a $10 goodwill impairment. Walk me through it.",
         a="Net income falls $10 and cash does not change, because the charge is usually not tax-deductible.",
         walk=[(IS, "Impairment charge $10. Pre-tax income down $10; with no tax deduction, net income down $10."),
               (CF, "Net income down $10, add back the $10 non-cash charge: no change in cash."),
               (BS, "Goodwill down $10, retained earnings down $10. Balanced.")],
         fu="When could it be deductible? When the goodwill is also recognised for tax, for example after some US "
            "asset purchases. Then it is amortised for tax over time, and the cash saving follows that tax schedule "
            "rather than the impairment."),
    dict(id="1.32", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="A company sells equipment with a book value of $50 for $70 in cash. Walk me through it.",
         a="A $20 gain lifts net income $15; total cash rises $65.",
         walk=[(IS, "Gain on sale $20, tax $5, net income up $15."),
               (CF, "Operations: net income up $15, less the $20 non-cash gain, so down $5 (the tax). Investing: "
                    "proceeds of $70. Net change in cash up $65."),
               (BS, "Cash up $65, PP&E down $50, so assets up $15. Retained earnings up $15. Balanced.")],
         fu="Why subtract the gain in operations? The whole $70 of proceeds already sits in investing. Leaving the "
            "$20 gain inside net income as well would count it twice."),
    dict(id="1.33", lvl="INTERMEDIATE", part="Walk-throughs: one change, three statements",
         q="Same equipment, book value $50, sold for $40 instead. What changes?",
         a="A $10 loss cuts net income $7.50; total cash rises $42.50.",
         walk=[(IS, "Loss on sale $10, net income down $7.50."),
               (CF, "Operations: net income down $7.50, add back the $10 non-cash loss: up $2.50. Investing: "
                    "proceeds of $40. Net change in cash up $42.50."),
               (BS, "Cash up $42.50, PP&E down $50, so assets down $7.50. Retained earnings down $7.50. "
                    "Balanced.")]),
    dict(id="1.34", lvl="ADVANCED", part="Walk-throughs: one change, three statements",
         q="A company buys $100 of equipment funded entirely with debt at 10% interest. The equipment is depreciated "
           "straight line over five years. Walk me through the purchase and then year one.",
         a="At purchase, nothing on the income statement and no net change in cash. In year one net income falls "
           "$22.50 and cash falls $2.50.",
         walk=[(IS, "Year one: depreciation $20 and interest $10, so pre-tax income down $30 and net income down "
                    "$22.50."),
               (CF, "Purchase: capex $100 in investing, debt $100 in financing, net zero. Year one: net income down "
                    "$22.50, add back $20 of depreciation: cash from operations down $2.50."),
               (BS, "End of year one: cash down $2.50 and PP&E up $80, so assets up $77.50. Debt up $100 and "
                    "retained earnings down $22.50, so liabilities and equity up $77.50. Balanced.")],
         fu="Why does cash fall by only $2.50 when $10 of interest was paid? The $30 of expenses saved $7.50 of "
            "tax, which offsets most of the $10 interest payment."),

    # ---------------- Part C ----------------
    dict(id="1.35", lvl="INTERMEDIATE", part="Taxes",
         q="What is a deferred tax liability, and how does one arise?",
         a="It is tax the company will pay later because its tax return has, so far, shown less income than its "
           "accounts. The classic cause is accelerated depreciation for tax. Say EBITDA is $100, book depreciation "
           "is $10 and tax depreciation is $30. Book tax expense is 25% of $90, or $22.50. Cash tax is 25% of $70, "
           "or $17.50. The $5 difference is a deferred tax liability; it is added back in cash from operations, and "
           "it reverses in later years when tax depreciation falls below book depreciation.",
         fu="Why does it matter in M&A? Writing up assets in an acquisition usually creates a new deferred tax "
            "liability when the write-up is not deductible for tax. See Chapter 4."),
    dict(id="1.36", lvl="INTERMEDIATE", part="Taxes",
         q="What is a deferred tax asset? Give two examples.",
         a="It is tax the company has effectively prepaid, or a tax saving it expects to use later, so it will pay "
           "less tax in future. Example one: net operating losses that can be carried forward against future "
           "profits. Example two: costs expensed in the accounts before they are deductible for tax, such as warranty "
           "reserves or inventory write-downs, which create a deduction when the cost is actually paid or the stock "
           "is scrapped. If it is unlikely the company will earn enough to use the asset, a valuation allowance "
           "reduces it.",
         trap="Treating a deferred tax asset as cash. It only has value if there will be taxable profit to use it "
              "against."),
    dict(id="1.37", lvl="ADVANCED", part="Taxes",
         q="A company has a $100 net operating loss carryforward and earns $60 of pre-tax income next year. How "
           "much tax does it save at a 25% rate?",
         a="In the simple case it uses $60 of the losses, pays no tax and saves $15, leaving $40 of losses for later. "
           "Under the current US federal rules, though, losses arising after 2017 can offset only 80% of taxable "
           "income. Then it uses $48, pays tax on the remaining $12 ($3), saves $12, and carries $52 forward.",
         note="Rules on loss carryforwards differ by country and change over time. Say which regime you are assuming, "
              "and in a deal remember that a change of ownership can limit their use."),

    # ---------------- Part D ----------------
    dict(id="1.38", lvl="BASIC", part="Metrics and analysis",
         q="What is EBITDA, and why do bankers use it?",
         a="Earnings before interest, taxes, depreciation and amortisation. It approximates operating cash profit "
           "before the effects of capital structure, tax jurisdiction and accounting choices about asset lives, so it "
           "lets you compare companies with different debt levels and asset bases, and it drives EV/EBITDA "
           "multiples and leverage ratios such as debt/EBITDA. Its limits: it ignores capex, working capital needs, "
           "taxes and, usually, stock-based compensation, so it is not cash flow.",
         trap="Calling EBITDA cash flow. A capital-intensive business can have strong EBITDA and little free cash."),
    dict(id="1.39", lvl="BASIC", part="Metrics and analysis",
         q="Net income is $60, tax expense $20, interest expense $15 and D&A $25. What are EBIT and EBITDA?",
         a="Pre-tax income is $60 + $20 = $80. EBIT adds back interest: $80 + $15 = $95. EBITDA adds back D&A: "
           "$95 + $25 = $120.",
         fu="What tax rate does that imply? $20 / $80 = 25%."),
    dict(id="1.40", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="Revenue is $500, cost of goods sold $300, operating expenses $120, interest $20 and the tax rate 25%. "
           "What are the gross, operating and net margins?",
         a="Gross profit $200, a 40% gross margin. Operating income $200 − $120 = $80, a 16% operating margin. "
           "Pre-tax income $60, net income $45, a 9% net margin.",
         fu="Which margin tells you most about pricing power? Gross margin, because it shows how far price exceeds "
            "the direct cost of the product."),
    dict(id="1.41", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="What is free cash flow? Cash from operations is $150 and capex is $60. What is free cash flow?",
         a="Free cash flow is the cash a business generates after the investment needed to sustain and grow it: cash "
           "from operations less capex, here $150 − $60 = $90. That is levered free cash flow, because interest has "
           "already been paid. Unlevered free cash flow, used in a DCF, is measured before interest; see Chapter 3.",
         trap="Mixing the two. Levered free cash flow goes with equity value, unlevered with enterprise value."),
    dict(id="1.42", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="A company spends $100 on software development. Compare year one if it expenses the cost with year one if "
           "it capitalises it and amortises it over five years. Assume tax follows the accounts.",
         a="Capitalising flatters every profit line and cash from operations, while total cash is worse in year one "
           "because the tax saving is smaller.",
         walk=[(IS, "Expensed: pre-tax income down $100, net income down $75. Capitalised: amortisation $20, "
                    "pre-tax income down $20, net income down $15. EBITDA is $100 higher when capitalised."),
               (CF, "Expensed: cash from operations down $75, nothing in investing, cash down $75. Capitalised: "
                    "operations −$15 + $20 = up $5, investing down $100, cash down $95."),
               (BS, "Expensed: cash down $75, retained earnings down $75. Capitalised: cash down $95, intangible "
                    "asset up $80, so assets down $15, retained earnings down $15. Both balance.")],
         fu="Why should you care in an interview? Two companies doing the same work can report very different EBITDA "
            "and cash from operations, so check capitalised costs before comparing multiples."),
    dict(id="1.43", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="How do US GAAP and IFRS treat leases differently, and why does it matter for EBITDA?",
         a="Both put a right-of-use asset and a lease liability on the balance sheet for most leases. Under US GAAP "
           "(ASC 842) an operating lease still shows one straight-line lease cost inside operating expenses, so it "
           "reduces EBITDA. Under IFRS 16 almost every lease is split into depreciation of the asset and interest on "
           "the liability, both below EBITDA. The same company therefore reports higher EBITDA under IFRS.",
         fu="How do you keep a multiple consistent? Match the numerator and denominator: if EBITDA excludes lease "
            "costs, include lease liabilities in enterprise value; if it includes them, leave the liabilities out."),
    dict(id="1.44", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="A company buys one unit for $10, then another for $14, and sells one unit for $20. What is gross profit "
           "under FIFO and under LIFO?",
         a="FIFO sells the oldest unit first: cost of goods sold $10, gross profit $10, ending inventory $14. LIFO "
           "sells the newest first: cost of goods sold $14, gross profit $6, ending inventory $10. When prices are "
           "rising, LIFO gives lower profit, lower tax and a lower inventory value.",
         note="IFRS does not allow LIFO. US GAAP does, which is one reason US and European retailers are not "
              "directly comparable."),
    dict(id="1.45", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="How can a growing, profitable company run out of cash?",
         a="Growth absorbs cash before it produces it. If customers pay on credit, receivables rise with sales; "
           "inventory has to be bought ahead of demand; and new capacity needs capex. For example, if receivables run "
           "at 20% of revenue and revenue grows from $100 to $150, receivables grow from $20 to $30, so $10 of cash is "
           "tied up even though every sale is profitable. If debt or equity is not raised in time, the company can "
           "fail to pay its bills.",
         fu="Which statement shows this? The cash flow statement: cash from operations well below net income, "
            "driven by the working capital lines."),
    dict(id="1.46", lvl="INTERMEDIATE", part="Metrics and analysis",
         q="Revenue is $365, cost of goods sold $365, receivables $50, inventory $40 and payables $30. What are DSO, "
           "DIO, DPO and the cash conversion cycle?",
         a="Days sales outstanding = $50 / $365 × 365 = 50 days. Days inventory outstanding = $40 / $365 × 365 = 40 "
           "days. Days payables outstanding = $30 / $365 × 365 = 30 days. Cash conversion cycle = 50 + 40 − 30 = 60 "
           "days: the time between paying suppliers and collecting from customers.",
         fu="Which ratios use cost of goods sold rather than revenue? Inventory and payables days, because both are "
            "carried at cost."),
    dict(id="1.47", lvl="ADVANCED", part="Metrics and analysis",
         q="A company with $1,000 of annual revenue cuts its days sales outstanding by 10 days. Roughly how much "
           "cash does that release?",
         a="About $27. Receivables equal revenue × DSO / 365, so a 10-day cut lowers them by $1,000 × 10 / 365, about "
           "$27.40. It is a one-time release, not a recurring gain.",
         trap="Treating it as extra cash every year. Once receivables settle at the lower level, the benefit stops."),

    # ---------------- Part E ----------------
    dict(id="1.48", lvl="INTERMEDIATE", part="Goodwill and capital returns",
         q="What is goodwill, and when is it created? A buyer pays $500 for a company whose identifiable net assets "
           "have a fair value of $350. How much goodwill is recorded?",
         a="Goodwill is the part of an acquisition price above the fair value of the target's identifiable net "
           "assets: what the buyer pays for things it cannot separate and value, such as the workforce, expected "
           "synergies and market position. Here goodwill = $500 − $350 = $150. It only arises in an acquisition; "
           "a company cannot record goodwill it builds itself.",
         fu="Would a deferred tax liability on asset write-ups change the answer? Yes, it adds to goodwill. Chapter 4 "
            "works through it."),
    dict(id="1.49", lvl="INTERMEDIATE", part="Goodwill and capital returns",
         q="Is goodwill amortised?",
         a="Under IFRS and US GAAP for public companies, no: it is tested for impairment at least once a year and "
           "written down if the business it relates to is worth less than its carrying value. US private companies "
           "may elect to amortise it, generally over up to ten years. UK GAAP (FRS 102) does amortise goodwill over "
           "its useful life, and if that life cannot be estimated reliably it may not exceed ten years.",
         fu="Why does it matter for comparing companies? Amortisation lowers reported profit every year, so earnings "
            "multiples are not comparable across these regimes without an adjustment."),
    dict(id="1.50", lvl="ADVANCED", part="Goodwill and capital returns",
         q="Net income is $200, there are 100 shares and the share price is $20. The company borrows $100 at 6% to buy "
           "back shares. What happens to EPS at a 25% tax rate?",
         a="It buys back $100 / $20 = 5 shares, leaving 95. After-tax interest is $100 × 6% × 0.75 = $4.50, so net "
           "income falls to $195.50. EPS goes from $2.00 to $195.50 / 95 = $2.058, about 2.9% accretive. The quick "
           "test: the company's earnings yield is $2 / $20 = 10%, well above the 4.5% after-tax cost of debt, so the "
           "buyback adds to EPS.",
         fu="Does higher EPS mean shareholders are better off? Not necessarily. The extra debt adds risk, and the "
            "market may lower the multiple it pays for each dollar of earnings."),

    # ---------------- Part F ----------------
    dict(id="1.51", lvl="BASIC", part="More walk-throughs",
         q="A company buys $10 of inventory on credit from a supplier. Walk me through it.",
         a="Inventory and accounts payable both rise $10; nothing else changes.",
         walk=[(IS, "No change. The inventory is not an expense until it is sold."),
               (CF, "The $10 increase in inventory uses cash and the $10 increase in accounts payable provides it, so "
                    "cash from operations is unchanged."),
               (BS, "Inventory up $10, accounts payable up $10. Balanced.")],
         fu="Compare 1.16, where the same inventory was bought with cash. The supplier is now funding it."),
    dict(id="1.52", lvl="BASIC", part="More walk-throughs",
         q="The company then pays the $10 it owes that supplier. What changes?",
         a="Cash and accounts payable both fall $10.",
         walk=[(IS, "No change."),
               (CF, "The $10 decrease in accounts payable is a use of cash: cash from operations down $10."),
               (BS, "Cash down $10, accounts payable down $10. Balanced.")]),
    dict(id="1.53", lvl="ADVANCED", part="More walk-throughs",
         q="A company writes down $100 of equipment that is no longer worth its book value. Walk me through it, "
           "assuming the loss is deductible for tax only when the equipment is sold or scrapped.",
         a="Net income falls $75 and cash does not change. The $25 of tax relief is real but deferred, so it sits as "
           "a deferred tax asset until the equipment is sold.",
         walk=[(IS, "Impairment charge $100, pre-tax income down $100. Tax expense falls $25 through a deferred tax "
                    "benefit, so net income is down $75."),
               (CF, "Net income down $75, add back the $100 non-cash impairment, less the $25 non-cash deferred tax "
                    "benefit: no change in cash."),
               (BS, "PP&E down $100, deferred tax asset up $25, so assets down $75. Retained earnings down $75. "
                    "Balanced.")],
         trap="Claiming an immediate $25 cash saving. That only holds if the tax authority allows the deduction now; "
              "the simplified answer in 1.20 makes that assumption on purpose.",
         note="US GAAP first tests whether undiscounted future cash flows cover the book value, then writes the asset "
              "down to fair value. IFRS writes it down to the recoverable amount, the higher of fair value less costs "
              "of disposal and value in use."),
    dict(id="1.54", lvl="INTERMEDIATE", part="More walk-throughs",
         q="A company expects $10 of its receivables will never be collected and records an allowance for doubtful "
           "accounts. Walk me through it.",
         a="Net income falls $7.50 and, with tax following the accounts, cash rises $2.50.",
         walk=[(IS, "Bad debt expense of $10 in operating expenses. Net income down $7.50."),
               (CF, "Net income down $7.50, add back the $10 non-cash provision: cash from operations up $2.50."),
               (BS, "Cash up $2.50. Net receivables down $10, because the allowance is a negative line against gross "
                    "receivables, so assets are down $7.50. Retained earnings down $7.50. Balanced.")],
         note="In the US the tax deduction for bad debts usually comes when a specific debt is written off, not when "
              "the allowance is built. Then cash does not move yet and a $2.50 deferred tax asset appears instead, as "
              "in 1.53."),
    dict(id="1.55", lvl="INTERMEDIATE", part="More walk-throughs",
         q="A $10 receivable is later confirmed as lost and written off against that allowance. What changes?",
         a="Nothing on the income statement or the cash flow statement. Gross receivables and the allowance both fall "
           "$10, so net receivables do not change.",
         fu="Why no expense now? It was expensed when the allowance was built (1.54). Writing it off only confirms the "
            "estimate. If the tax deduction comes at write-off, this is when the $2.50 of cash tax is saved."),
    dict(id="1.56", lvl="ADVANCED", part="More walk-throughs",
         q="A company issues a five-year bond with a $100 face value and a 5% coupon, but investors pay only $90 for "
           "it. Walk me through the issue and year one, amortising the discount straight line.",
         a="Day one: cash and debt both rise $90. In year one interest expense is $7, the $5 coupon plus $2 of "
           "discount amortisation; net income falls $5.25 and cash falls $3.25.",
         walk=[(IS, "Year one: interest expense $5 + $2 = $7. Pre-tax income down $7, net income down $5.25."),
               (CF, "Issue: cash from financing up $90. Year one: net income down $5.25, add back the $2 of non-cash "
                    "amortisation: cash from operations down $3.25."),
               (BS, "Issue: cash up $90, debt up $90. End of year one: cash down $3.25. Debt carrying value up $2, to "
                    "$92, and retained earnings down $5.25, so liabilities and equity are down $3.25. Balanced.")],
         fu="What is the carrying value at maturity? $100. The discount is fully amortised, so the company repays "
            "exactly the face value.",
         note="Both US GAAP and IFRS require the effective interest method, which charges a constant rate on the "
              "carrying value (about 7.5% here). Straight line is the interview shortcut; the totals are the same."),
    dict(id="1.57", lvl="ADVANCED", part="More walk-throughs",
         q="A company borrows $100 on a three-year term loan and pays $3 of fees to arrange it. Leaving the cash "
           "interest aside, walk me through day one and year one.",
         a="Day one: cash and the debt's carrying value both rise $97. Each year $1 of fees is amortised into "
           "interest expense: net income falls $0.75 and cash rises $0.25.",
         walk=[(IS, "Year one: $1 of fee amortisation in interest expense, net income down $0.75."),
               (CF, "Day one: financing up $97, the $100 borrowed less $3 of fees. Year one: net income down $0.75, add "
                    "back the $1 non-cash amortisation: cash from operations up $0.25."),
               (BS, "Day one: cash up $97, debt up $97 (shown net of the fees). Year one: cash up $0.25, debt carrying "
                    "value up $1 and retained earnings down $0.75, so liabilities and equity up $0.25. Balanced.")],
         note="Under US GAAP term loan fees reduce the carrying value of the debt; fees on a revolving credit facility "
              "are often shown as an asset instead. IFRS folds them into the effective interest rate."),
    dict(id="1.58", lvl="INTERMEDIATE", part="More walk-throughs",
         q="A company has $100 of PIK notes at 10%: the interest is paid in kind, added to the principal instead of "
           "paid in cash. Walk me through year one.",
         a="Net income falls $7.50 and cash rises $2.50, because the $10 of interest is a non-cash expense that "
           "still saves tax.",
         walk=[(IS, "Interest expense $10, pre-tax income down $10, net income down $7.50."),
               (CF, "Net income down $7.50, add back the $10 of non-cash PIK interest: cash from operations up $2.50."),
               (BS, "Cash up $2.50. Debt up $10, to $110, and retained earnings down $7.50, so liabilities and equity "
                    "are up $2.50. Balanced.")],
         fu="What is year two's interest? $11, 10% of $110. PIK debt compounds, which is why it sits in riskier "
            "parts of a capital structure.",
         note="This assumes the interest is deductible as it accrues. US rules can delay or limit that, for example "
              "the cap on net interest deductions at 30% of adjusted taxable income."),
    dict(id="1.59", lvl="ADVANCED", part="More walk-throughs",
         q="A company repays $100 of debt early and has to pay a 2% prepayment premium. Walk me through it.",
         a="A $2 loss on extinguishment cuts net income by $1.50; cash falls $101.50.",
         walk=[(IS, "Loss on extinguishment of debt $2, net income down $1.50."),
               (CF, "Operations: net income down $1.50, add back the $2 loss: up $0.50. Financing: $102 paid, the "
                    "principal plus the premium. Net change in cash down $101.50."),
               (BS, "Cash down $101.50. Debt down $100 and retained earnings down $1.50, so liabilities and equity "
                    "down $101.50. Balanced.")],
         fu="What else goes into the loss? Any unamortised fees or discount on that debt (1.56, 1.57) are written off "
            "at the same time.",
         note="US GAAP puts prepayment premiums in financing. The tax saving on the loss is in operations, which is "
              "why operations rise $0.50."),
    dict(id="1.60", lvl="ADVANCED", part="More walk-throughs",
         q="A company borrows $100 at 8% to build a new plant, and the year's $8 of interest is capitalised into the "
           "cost of the plant. Walk me through the interest. Assume tax follows the accounts.",
         a="Nothing on the income statement this year. The $8 paid is treated as part of capex, so cash falls $8 and "
           "PP&E rises $8.",
         walk=[(IS, "No interest expense: it is capitalised because the plant is still being built."),
               (CF, "Capitalised interest is part of capex: cash from investing down $8."),
               (BS, "Cash down $8, PP&E (construction in progress) up $8. Balanced.")],
         fu="When does it reach the income statement? Through depreciation once the plant is in use. Until then "
            "EBIT, interest coverage and cash from operations all look better than they would if the interest were "
            "expensed.",
         note="US GAAP and IFRS (IAS 23) both require it for assets that take a long time to build. US tax rules also "
              "capitalise interest on self-built property, so the assumption here is a fair one."),
    dict(id="1.61", lvl="INTERMEDIATE", part="More walk-throughs",
         q="Depreciation goes up by $10 at a company that is losing money and cannot use any tax losses. What "
           "happens?",
         a="Net income falls the full $10 and cash does not change, because there is no taxable profit to shelter.",
         walk=[(IS, "Depreciation up $10, net income down $10. No tax effect."),
               (CF, "Net income down $10, add back $10 of depreciation: no change in cash."),
               (BS, "PP&E down $10, retained earnings down $10. Balanced.")],
         fu="Compare 1.13: the $2.50 of extra cash there is the tax shield, and it only exists when there is tax to "
            "save."),
    dict(id="1.62", lvl="ADVANCED", part="More walk-throughs",
         q="A company signs a five-year lease, paying $10 at the end of each year, with a 6% discount rate. Ignoring "
           "tax, compare year one under US GAAP (operating lease) and IFRS 16.",
         a="Both record a lease liability and right-of-use asset of $42.12, the present value of the payments, and "
           "cash falls $10 under both. Under US GAAP net income and cash from operations both fall $10. Under IFRS "
           "net income falls $10.95, EBITDA is $10 higher than under US GAAP and only the $2.53 of interest sits in "
           "operations.",
         walk=[(IS, "US GAAP: one straight-line lease cost of $10 in operating expenses. IFRS: depreciation $42.12 / 5 "
                    "= $8.42 and interest 6% × $42.12 = $2.53, total $10.95, both below EBITDA."),
               (CF, "US GAAP: net income down $10, all in operations. IFRS: net income down $10.95, add back $8.42 of "
                    "depreciation: operations down $2.53 (the interest); financing down $7.47 (the principal). Cash "
                    "down $10 either way."),
               (BS, "Liability: $42.12 + $2.53 interest − $10 paid = $34.65, down $7.47 under both. US GAAP: "
                    "right-of-use asset also down $7.47, so assets down $17.47 = liabilities down $7.47 + equity down "
                    "$10. IFRS: asset down $8.42, so assets down $18.42 = $7.47 + $10.95. Both balance.")],
         fu="Why is the IFRS cost higher in year one? Interest is charged on a balance that is largest at the start, "
            "so the cost is front-loaded; it falls below $10 later in the lease. See 1.43 for keeping multiples "
            "consistent."),
    dict(id="1.63", lvl="INTERMEDIATE", part="More walk-throughs",
         q="A company expects to lose a lawsuit and records a $40 provision for the settlement. Ignoring tax, walk "
           "me through it. When does a company have to record one?",
         a="Net income falls $40 and cash does not change until the settlement is paid.",
         walk=[(IS, "Litigation expense $40, net income down $40."),
               (CF, "Net income down $40, add back the $40 non-cash provision: no change in cash."),
               (BS, "Accrued liabilities up $40, retained earnings down $40. Balanced.")],
         note="US GAAP records a loss contingency when it is probable (likely to occur) and can be reasonably "
              "estimated; if only a range is known and no amount in it is a better estimate, it records the low "
              "end. IFRS (IAS 37) uses a lower bar, more likely than not, and records the best estimate. Possible "
              "but not probable losses are disclosed in the notes, not recorded."),

    # ---------------- Part G ----------------
    dict(id="1.64", lvl="BASIC", part="Investments, subsidiaries and consolidation",
         q="How does a company account for a stake in another company?",
         a="It depends on how much influence the stake gives. Below about 20% there is usually no significant "
           "influence, so the stake is carried at fair value. Between about 20% and 50% the investor normally has "
           "significant influence and uses the equity method: one line on the balance sheet and its share of the "
           "investee's profit on the income statement. Above 50% it controls the company and consolidates it: 100% "
           "of the subsidiary's assets, liabilities, revenue and costs, with a noncontrolling interest for the part "
           "it does not own.",
         note="The percentages are guides, not rules. Control and influence are judged on the facts, such as board "
              "seats, voting agreements and, in the US, variable interest entity rules."),
    dict(id="1.65", lvl="INTERMEDIATE", part="Investments, subsidiaries and consolidation",
         q="A company owns 30% of an associate. The associate earns $50 and pays $20 of dividends in total. Ignoring "
           "tax on the investor's share, walk me through the investor's statements.",
         a="The investor records $15 of income, receives $6 of cash and its investment grows $9.",
         walk=[(IS, "Equity income of 30% × $50 = $15, net income up $15."),
               (CF, "Net income up $15, less the $15 of non-cash equity income, plus $6 of dividends received "
                    "(30% × $20): cash from operations up $6."),
               (BS, "Cash up $6, investment in associate up $15 − $6 = $9, so assets up $15. Retained earnings up "
                    "$15. Balanced.")],
         fu="How does the stake show up in an enterprise value bridge? It is subtracted, because none of the "
            "associate's EBITDA is in the investor's EBITDA. Chapter 2 covers it."),
    dict(id="1.66", lvl="INTERMEDIATE", part="Investments, subsidiaries and consolidation",
         q="A parent owns 80% of a subsidiary that earns $50 of net income. How does that appear in the consolidated "
           "accounts?",
         a="All of the subsidiary's revenue and costs are consolidated, so the full $50 is inside consolidated net "
           "income. Then $10, the 20% belonging to the other shareholders, is shown as net income attributable to "
           "the noncontrolling interest, leaving $40 attributable to the parent. On the balance sheet the "
           "noncontrolling interest, a line within equity, grows by $10 less any dividends paid to those "
           "shareholders.",
         fu="Why add noncontrolling interest to enterprise value? Consolidated EBITDA includes 100% of the "
            "subsidiary, so enterprise value must include the part of it the parent does not own."),
    dict(id="1.67", lvl="ADVANCED", part="Investments, subsidiaries and consolidation",
         q="A parent sells goods that cost it $20 to its subsidiary for $30, and the subsidiary still holds them at "
           "year end. What happens on consolidation?",
         a="The sale is eliminated: $30 of revenue and $20 of cost of goods sold come out, and the subsidiary's "
           "inventory is cut from $30 to $20 so that the $10 of profit is not recognised. A group cannot make a "
           "profit by selling to itself; the profit counts only when the goods are sold outside the group.",
         fu="What if the subsidiary sells the goods to an outside customer the next year? The $10 is then recognised, "
            "along with the profit on the outside sale."),

    # ---------------- Part H ----------------
    dict(id="1.68", lvl="INTERMEDIATE", part="Pensions, convertibles and preferred stock",
         q="What is the difference between a defined benefit and a defined contribution pension, and how do you "
           "treat an underfunded plan? Say the obligation is $500 and the plan assets are $420.",
         a="In a defined contribution plan the company pays a set amount into each employee's account and has no "
           "further obligation; the expense is the contribution. In a defined benefit plan it promises a level of "
           "retirement income, so it carries the investment and longevity risk. The balance sheet shows the gap "
           "between the obligation and the plan assets: here $500 − $420 = an $80 deficit. Bankers usually treat the "
           "deficit as a debt-like item in the bridge from enterprise value to equity value, often after tax, since "
           "contributions to fill it are tax-deductible: $80 × (1 − 25%) = $60.",
         note="Whether to deduct the deficit before or after tax varies by bank and by country. Defined benefit "
              "plans are more common in UK and European companies than in younger US ones."),
    dict(id="1.69", lvl="ADVANCED", part="Pensions, convertibles and preferred stock",
         q="Net income is $50 and there are 20 shares. The company also has $100 of 4% convertible bonds that convert "
           "into 4 shares. What are basic and diluted EPS?",
         a="Basic EPS is $50 / 20 = $2.50. For diluted EPS use the if-converted method: assume conversion, so the "
           "4 shares are added and the interest disappears. After-tax interest is $100 × 4% × 0.75 = $3, so earnings "
           "become $53 over 24 shares: diluted EPS of about $2.21. That is below basic EPS, so the bonds are "
           "dilutive and are included.",
         fu="When would you leave them out? When including them would raise EPS (anti-dilutive). In valuation, a "
            "convertible that is out of the money is treated as debt and one that is in the money as shares.",
         note="US GAAP (after the 2020 simplification, ASU 2020-06) generally records a convertible as a single liability. IFRS splits it into a debt "
              "component and an equity component, so reported interest expense is higher under IFRS."),
    dict(id="1.70", lvl="INTERMEDIATE", part="Pensions, convertibles and preferred stock",
         q="Is preferred stock debt or equity?",
         a="It sits between the two. Like debt it usually carries a fixed dividend, ranks ahead of common shares and "
           "often has no vote; like equity it rarely has a fixed repayment date and missing a dividend is not a "
           "default. Accounting follows the terms: preferred stock the company must redeem for cash is a liability, "
           "otherwise it is equity (in the US, shares the holder can force the company to redeem sit between "
           "liabilities and equity). In valuation it is added to enterprise value like debt, because its holders "
           "are paid before common shareholders.",
         fu="What about convertible preferred? Treat it like a convertible bond (1.69): as shares if it is in the "
            "money, otherwise at its liquidation value."),

    # ---------------- Part I ----------------
    dict(id="1.71", lvl="ADVANCED", part="Revenue and inventory in depth",
         q="A US company reports inventory of $300 under LIFO and discloses a LIFO reserve of $60, up from $50 a year "
           "earlier. Its LIFO cost of goods sold is $1,000. Restate to FIFO.",
         a="FIFO inventory is LIFO inventory plus the reserve: $300 + $60 = $360. FIFO cost of goods sold is LIFO "
           "cost of goods sold less the increase in the reserve: $1,000 − $10 = $990. Pre-tax income is $10 higher "
           "under FIFO, net income $7.50 higher.",
         fu="Why bother? To compare a LIFO company with peers on FIFO or IFRS, which does not allow LIFO (1.44)."),
    dict(id="1.72", lvl="INTERMEDIATE", part="Revenue and inventory in depth",
         q="A company signs a $1,000 fixed-price contract expected to cost $800. In year one it incurs $300 of cost "
           "and bills the customer $250. Revenue is recognised over time on costs incurred. What does it report?",
         a="The contract is $300 / $800 = 37.5% complete, so revenue is 37.5% × $1,000 = $375 against $300 of cost: "
           "gross profit of $75. It has billed only $250, so the $125 earned but not yet billed is a contract asset "
           "on the balance sheet.",
         fu="What if it had billed $450? Then it has billed $75 more than it has earned, and that sits as a contract "
            "liability.",
         note="ASC 606 and IFRS 15 use the same model. Recognising revenue over time needs the customer to control "
              "the work as it is done, or a right to payment for work completed."),
    dict(id="1.73", lvl="ADVANCED", part="Revenue and inventory in depth",
         q="On that $1,000 contract, the expected total cost rises to $1,100. What happens?",
         a="The whole expected loss of $100 is recognised as soon as it is foreseen, not spread over the remaining "
           "work. Under US GAAP it is a provision for an anticipated loss on the contract; under IFRS it is an "
           "onerous contract provision.",
         trap="Recognising the loss only as the work is done. Profits are spread over the contract; expected losses "
              "are booked at once."),
    dict(id="1.74", lvl="INTERMEDIATE", part="Revenue and inventory in depth",
         q="An online platform sells a $100 concert ticket and keeps $15. Should it report $100 or $15 of revenue?",
         a="It depends on whether it is the principal or the agent: whether it controls the ticket before the "
           "customer gets it. A principal reports $100 of revenue and $85 of cost, a 15% gross margin. An agent "
           "reports only its $15 commission as revenue. Gross profit is $15 either way.",
         trap="Comparing EV/revenue multiples between a company that reports gross and one that reports net. Compare "
              "on gross profit or EBITDA instead."),

    # ---------------- Part J ----------------
    dict(id="1.75", lvl="INTERMEDIATE", part="US GAAP and IFRS",
         q="Can a company revalue its property upwards? A building's fair value is $50 above its book value.",
         a="Under IFRS (IAS 16) it may choose the revaluation model for a whole class of assets: the building goes "
           "up $50 and, ignoring deferred tax, a revaluation surplus in equity rises $50 through other comprehensive "
           "income, not net income. Depreciation is then higher in later years. US GAAP does not allow upward "
           "revaluation of property, plant and equipment.",
         fu="What would deferred tax do? The tax base has not changed, so a deferred tax liability of 25% of the $50 "
            "would come out of the surplus."),
    dict(id="1.76", lvl="INTERMEDIATE", part="US GAAP and IFRS",
         q="How do US GAAP and IFRS treat research and development costs?",
         a="Under US GAAP research and development is expensed as incurred, with exceptions for some software costs. "
           "Under IFRS (IAS 38) research is expensed but development must be capitalised once the company can show "
           "the project is technically feasible, that it intends and is able to finish and use or sell it, that it "
           "will bring future benefits and that the cost can be measured reliably. The capitalised cost is then "
           "amortised.",
         fu="Why does it matter for comps? An IFRS company that capitalises development reports higher EBITDA than a "
            "US peer doing the same work (1.42)."),
    dict(id="1.77", lvl="INTERMEDIATE", part="US GAAP and IFRS",
         q="Can an impairment be reversed?",
         a="Under IFRS, yes for most assets except goodwill: if the value recovers, the write-down is reversed, but "
           "only up to the book value the asset would have had with no impairment. IFRS also reverses inventory "
           "write-downs when values recover. Under US GAAP, impairments of assets held and used and write-downs of "
           "inventory are not reversed. Goodwill impairments are never reversed under either.",
         fu="What does this do to earnings? IFRS earnings can swing back up after a recovery; US GAAP earnings "
            "cannot."),
    dict(id="1.78", lvl="INTERMEDIATE", part="US GAAP and IFRS",
         q="What is other comprehensive income?",
         a="Gains and losses that change equity without passing through net income. The main ones: currency "
           "translation of foreign subsidiaries, some unrealised gains and losses on investments in debt securities, "
           "the effective part of cash flow hedges, and remeasurements of defined benefit pensions. They build up in "
           "accumulated other comprehensive income within equity. Net income plus other comprehensive income is "
           "comprehensive income.",
         trap="Leaving it out of a balance sheet roll. Retained earnings move with net income and dividends; "
              "accumulated other comprehensive income moves separately."),

    # ---------------- Part K ----------------
    dict(id="1.79", lvl="INTERMEDIATE", part="Share count and EPS",
         q="A company has 100 shares at the start of the year and issues 20 more on 1 October. Net income is $210. "
           "What is EPS?",
         a="EPS uses the weighted average share count. The 20 new shares were outstanding for a quarter of the year, "
           "so the average is 100 + 20 × 3 / 12 = 105 shares and EPS is $210 / 105 = $2.00.",
         trap="Dividing by the 120 shares at year end, which gives $1.75 and understates EPS."),
    dict(id="1.80", lvl="BASIC", part="Share count and EPS",
         q="What does a 2-for-1 stock split do? The company has 100 shares at $40.",
         a="Each share becomes two: 200 shares, and the price should move to about $20. Market capitalisation stays at "
           "$4,000, and no statement changes apart from the share count. EPS halves, and prior periods are restated "
           "on the new share count so they stay comparable.",
         fu="So why split? To bring the share price into a range that suits buyers. It creates no value."),
    dict(id="1.81", lvl="INTERMEDIATE", part="Share count and EPS",
         q="How can a company have negative shareholders' equity, and is it always a bad sign?",
         a="Equity goes negative when cumulative losses, dividends and buybacks exceed the capital raised plus "
           "retained profits. Some mature, very cash-generative companies get there on purpose by returning more "
           "cash than they have booked as profit, funded with debt. Leveraged recapitalisations do it too. So it is "
           "not always a bad sign; judge it by cash flow and the ability to service debt, not by book equity.",
         fu="What multiple is meaningless then? Price to book value, and return on equity."),

    # ---------------- Part L ----------------
    dict(id="1.82", lvl="INTERMEDIATE", part="Taxes, continued",
         q="Pre-tax income is $200 and tax expense is $44. What is the effective tax rate, and why might it differ "
           "from the statutory rate?",
         a="$44 / $200 = 22%. It can differ from the statutory rate (21% US federal, 25% UK main rate) because of "
           "state and foreign taxes at other rates, tax credits such as research credits, expenses that are not "
           "deductible, changes in valuation allowances on deferred tax assets, and one-off items.",
         fu="Which rate goes in a DCF? A normalised rate you expect the company to pay over the long run, not one "
            "year's effective rate if that year had one-offs."),
    dict(id="1.83", lvl="ADVANCED", part="Taxes, continued",
         q="A company has a $50 deferred tax liability measured at a 25% tax rate. The rate is cut to 20%. Walk me "
           "through it.",
         a="The liability is remeasured to $50 × 20 / 25 = $40. The $10 reduction is a deferred tax benefit: net "
           "income rises $10 and cash does not change.",
         walk=[(IS, "Tax expense falls $10, net income up $10."),
               (CF, "Net income up $10, less the $10 non-cash deferred tax benefit: no change in cash."),
               (BS, "Deferred tax liability down $10, retained earnings up $10. Balanced.")],
         fu="And a company with net deferred tax assets? A rate cut lowers their value and reduces net income."),

    # ---------------- Part M ----------------
    dict(id="1.84", lvl="BASIC", part="Ratios and quality of earnings",
         q="EBITDA is $200, debt $600, cash $100 and interest expense $40. What are the leverage and coverage ratios?",
         a="Gross leverage is $600 / $200 = 3.0x. Net leverage is ($600 − $100) / $200 = 2.5x. Interest coverage is "
           "$200 / $40 = 5.0x.",
         fu="Which one do lenders watch? Usually net leverage and coverage, with covenant definitions that set out "
            "exactly which adjustments to EBITDA count."),
    dict(id="1.85", lvl="BASIC", part="Ratios and quality of earnings",
         q="Cash is $50, receivables $100, inventory $150 and current liabilities $200. What are the current and "
           "quick ratios?",
         a="Current ratio = ($50 + $100 + $150) / $200 = 1.5x. The quick ratio leaves out inventory, which is "
           "slowest to turn into cash: ($50 + $100) / $200 = 0.75x.",
         fu="Is a quick ratio below 1.0x a problem? Not for a business with negative working capital (1.9); context "
            "matters."),
    dict(id="1.86", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="Net income is $45, revenue $500, total assets $600 and equity $300. Break return on equity into its parts.",
         a="ROE = $45 / $300 = 15%. In DuPont form: net margin 9% ($45 / $500) × asset turnover about 0.83x "
           "($500 / $600) × equity multiplier 2.0x ($600 / $300) = 15%.",
         fu="Why split it? It shows whether returns come from margins, efficient use of assets or leverage. Two "
            "companies with the same ROE can be very different businesses."),
    dict(id="1.87", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="EBIT is $80, the tax rate 25% and invested capital $400. What is the return on invested capital?",
         a="NOPAT = $80 × (1 − 25%) = $60. ROIC = $60 / $400 = 15%. If the company's cost of capital is, say, 9%, "
           "each dollar it invests at that return creates value.",
         fu="Why use ROIC rather than ROE? It is unaffected by how the company is financed, so it compares operating "
            "performance across different capital structures."),
    dict(id="1.88", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="Reported EBITDA is $100 after a $15 restructuring charge and including a $5 gain on selling a building. "
           "What is adjusted EBITDA?",
         a="Add back the one-off charge and remove the one-off gain: $100 + $15 − $5 = $110.",
         trap="Accepting every add-back. If a company restructures every year, the charge is a cost of doing business, "
              "not a one-off."),
    dict(id="1.89", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="Is stock-based compensation a real cost? Should you add it back to EBITDA?",
         a="It is a real cost: employees are paid in shares instead of cash, which dilutes existing shareholders. "
           "It is added back on the cash flow statement because no cash leaves, and many companies add it back in "
           "adjusted EBITDA. In a valuation you should count it once, either as an expense in cash flow or through "
           "the dilution in the share count, but never ignore it in both places.",
         trap="Adding it back to cash flow and then valuing the company on today's share count. That counts the "
              "benefit and ignores the cost."),
    dict(id="1.90", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="What signs suggest a company's earnings are lower quality than they look?",
         a="Cash from operations persistently below net income. Receivables growing faster than revenue, or "
           "inventory building up. More costs being capitalised, or asset lives lengthened to cut depreciation. "
           "One-off charges that recur every year. Large gains from asset sales inside operating income. Frequent "
           "changes in accounting policies or segments. Each one has innocent explanations, so treat them as "
           "questions to ask, not conclusions."),
    dict(id="1.91", lvl="INTERMEDIATE", part="Ratios and quality of earnings",
         q="What are discontinued operations, and how do you treat them?",
         a="A business the company has sold or plans to sell or close, where that is a major change for the group, "
           "such as exiting a line of business. Its results are shown net of tax on one line below income from "
           "continuing operations, and its assets and liabilities are shown separately as held for sale. In a model "
           "or comps you leave them out of projections and multiples, because they will not be part of the company "
           "you are valuing.",
         note="US GAAP (ASC 205-20) and IFRS (IFRS 5) are close here; assets held for sale are no longer depreciated "
              "under either."),

    # ---------------- Part N ----------------
    dict(id="1.92", lvl="INTERMEDIATE", part="Rebuilding the statements",
         q="Net income is $50 and D&A $20. Over the year receivables rose $15, inventory fell $5, payables rose $8 "
           "and deferred revenue fell $3. What is cash from operations?",
         a="$50 + $20 − $15 + $5 + $8 − $3 = $65. An increase in an operating asset uses cash; an increase in an "
           "operating liability provides it, and the reverse for decreases.",
         trap="Getting the signs backwards on the asset lines. Rising receivables lower cash (1.8)."),
    dict(id="1.93", lvl="INTERMEDIATE", part="Rebuilding the statements",
         q="Net PP&E goes from $400 to $430 over the year. Depreciation is $50 and the company sold equipment with a "
           "book value of $10. What was capex?",
         a="Roll the account forward: beginning + capex − depreciation − book value of disposals = ending. So capex "
           "= $430 − $400 + $50 + $10 = $90.",
         fu="Which other accounts roll forward the same way? Retained earnings (1.94), debt (1.95), goodwill and "
            "intangibles."),
    dict(id="1.94", lvl="BASIC", part="Rebuilding the statements",
         q="Retained earnings go from $300 to $340 and net income is $70. How much was paid in dividends?",
         a="Beginning retained earnings + net income − dividends = ending, so dividends = $300 + $70 − $340 = $30.",
         fu="What else can move retained earnings? Some accounting changes applied to past periods, and in some "
            "countries buybacks that are charged against them."),
    dict(id="1.95", lvl="BASIC", part="Rebuilding the statements",
         q="Debt goes from $500 to $450, and the company issued $100 of new debt during the year. How much did it "
           "repay?",
         a="$500 + $100 − repayments = $450, so repayments = $150.",
         fu="Where do you check it? Cash from financing should show $100 issued and $150 repaid."),
    dict(id="1.96", lvl="INTERMEDIATE", part="Rebuilding the statements",
         q="Your three-statement model's balance sheet is out by $20. How do you find the error?",
         a="Start with the size of the gap. Look for an item of exactly $20 that is in one statement but not linked "
           "to another, then for an item of $10 entered with the wrong sign, because a sign error doubles the gap. "
           "Check that balance sheet cash comes from the cash flow statement, that every balance sheet line that "
           "changes has a matching cash flow line, and that retained earnings roll forward with net income and "
           "dividends. Then find the first year it goes wrong and work only on that year.",
         fu="What is the fastest way to see whether a new link broke it? Add the check row (assets minus liabilities "
            "and equity) at the top of the sheet so it is always in view."),
    dict(id="1.97", lvl="INTERMEDIATE", part="Rebuilding the statements",
         q="Net income is $80, D&A $30, working capital increased by $20 and capex was $50. What are cash from "
           "operations and free cash flow, and how much of the profit turned into free cash?",
         a="Cash from operations = $80 + $30 − $20 = $90. Free cash flow = $90 − $50 = $40, so only 50% of net "
           "income turned into free cash.",
         fu="Is 50% conversion bad? Not by itself. A growing company investing in capacity and working capital "
            "converts less; the question is whether that investment earns a good return (1.87)."),
]
