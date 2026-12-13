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
]
