"""Drawings and everyday examples for the first 86 questions (25 Dec 2026). addfigs.py puts them into the question files."""
F = {}


def add(slug, fig, day):
    assert slug not in F, slug
    F[slug] = (fig, day)


def bars(title, note, *rows, **k):
    return dict(type="bars", title=title, rows=[list(r) for r in rows], note=note, **k)


def bridge(title, note, *rows, **k):
    return dict(type="bridge", title=title, rows=[list(r) for r in rows], note=note, **{"pre": "$", **k})


def split(title, note, *rows, **k):
    return dict(type="split", title=title, rows=[[n, [list(s) for s in segs]] for n, segs in rows], note=note, **{"pre": "$", **k})


def flow(title, note, *steps):
    return dict(type="flow", title=title, steps=[list(s) for s in steps], note=note)


def two(title, note, left, right):
    return dict(type="two", title=title, left=[left[0], list(left[1:])], right=[right[0], list(right[1:])], note=note)


# ------------------------------------------------------------------ accounting
add("walk-me-through-the-three-financial-statements",
    flow("One company, three questions", "Learn the question each one answers, and the contents follow.",
         ("Income statement", "Did we make a profit this year?"), ("Cash flow statement", "Where did the cash come from and go?"), ("Balance sheet", "What do we own and owe today?")),
    "Your payslip and bills for the year are the income statement. Your bank statement is the cash flow. A list of what you own and owe tonight is the balance sheet.")
add("how-are-the-three-financial-statements-linked",
    flow("Follow the net income", "Net income also goes straight into retained earnings, which is why the two sides still match.",
         ("Income statement", "Ends in net income."), ("Cash flow statement", "Starts with net income and ends in cash."), ("Balance sheet", "Takes the ending cash and adds the profit to equity.")),
    "You earn money, the bank account changes, and so does what you are worth. Three papers, one story. If they disagree, somebody made a mistake.")
add("depreciation-goes-up-by-10",
    bridge("Why cash goes up by $2.50", "The $2.50 is the tax you did not pay.", ("Profit before tax", -10, "+"), ("Tax saved", 2.5, "+"), ("Add back, no cash left", 10, "+"), ("Change in cash", 2.5, "t"), dec=2),
    "A taxi loses value every year. The driver pays nothing for that, but may count it as a cost and pays less tax. More cash in the pocket, less profit on paper.")
add("inventory-goes-up-by-10",
    flow("Cash turns into goods, then into more cash", "Nothing reaches the income statement until the sale.",
         ("Buy the goods", "Cash down $10, inventory up $10. No profit."), ("Sell them for $15", "Pre-tax profit $5, net income $3.75."), ("After the sale", "Cash up $13.75, inventory down $10.")),
    "You buy ten bottles of water to sell at a match. Until the match, you are not poorer. You swapped money for bottles.")
add("company-raises-100-of-debt",
    split("What is left of the $100 after one year", "$80 still owed, less $7.50 of lost equity, equals the $72.50 of cash.",
          ("Cash the company has", [("Cash", 72.5, "k")]), ("Debt it still owes", [("Debt", 80, "r")]), ("Interest cost, after tax", [("Equity down", 7.5, "g")]), dec=2),
    "Borrowing from a friend does not make you richer. You have the money and you owe the money. Only the interest makes you poorer.")
add("asset-write-down-of-10",
    bridge("A loss on paper, more cash in the bank", "If the write-down is not deductible for tax, the $2.50 disappears and cash does not move.",
           ("Write-down", -10, "+"), ("Tax saved", 2.5, "+"), ("Add back, no cash left", 10, "+"), ("Change in cash", 2.5, "t"), dec=2),
    "Your phone falls and the screen cracks. It is worth less today, but no money left your account. A write-down is the crack.")
add("stock-based-compensation-walk-through",
    split("Equity goes down and up at the same time", "Up $10, down $7.50. The difference is the $2.50 of cash from lower tax.",
          ("New shares given to staff", [("Common stock up", 10, "k")]), ("Lower profit", [("Retained earnings down", 7.5, "r")]), ("What is left", [("Equity up", 2.5, "g")]), dec=2),
    "A bakery pays its helper with a slice of the business instead of cash. The till is still full, but the owner now holds a smaller piece of the cake.")
add("deferred-revenue-walk-through",
    split("A $120 subscription, paid on day one", "The money arrived at once. The profit comes a month at a time.",
          ("Day one", [("Still owed to the customer", 120, "r")]), ("After 1 month", [("Earned", 10, "k"), ("Still owed", 110, "r")]), ("After 12 months", [("Earned", 120, "k")])),
    "Your gym takes the whole year in January. In January it has your money, and it still owes you eleven months of gym.")
add("what-is-working-capital",
    split("What the business has tied up in year 2", "The $40 is money the owners must leave in the business. It was $30 a year earlier.",
          ("Receivables and inventory", [("Current assets", 100, "k")]), ("Paid for by", [("Suppliers", 60, "g"), ("The company itself", 40, "r")])),
    "A flower stall buys roses in the morning and sells them by evening. The cash sitting in the bucket all day is its working capital.")
add("cash-vs-accrual-accounting",
    two("One job, two diaries", "Both add up to $40. Only the date is different.", ("Accrual", "December: profit of $40", "January: nothing"), ("Cash", "December: $60 goes out", "January: $100 comes in")),
    "You paint a friend's flat in December and get paid in January. When did you earn the money? Accrual says December. Your bank says January.")
add("what-is-goodwill",
    split("What the buyer gets for $500", "Goodwill is what is left once you have named everything you can touch or value alone.",
          ("Purchase price", [("Book value of net assets", 300, "k"), ("Write-up", 50, "g"), ("Goodwill", 150, "r")])),
    "You buy a pizzeria for more than its ovens, tables and flour are worth. The extra is for the regulars, the name and the recipe in the chef's head.")
add("if-you-could-only-use-one-statement",
    flow("Why most people pick cash flow", "One page shows you profit, spending and funding.",
         ("Operations", "Does the business make cash?"), ("Investing", "What does it need to spend?"), ("Financing", "Who is paying for the gap?")),
    "If you could see only one thing about a friend's money, you would not ask about the salary. You would look at the bank account.")

# ------------------------------------------------------------------ enterprise value
add("enterprise-value-vs-equity-value",
    split("Who has a claim on this business", "Add the first bar, take off the cash, and you have an enterprise value of $1,000.",
          ("Claims", [("Shareholders", 800, "k"), ("Lenders", 300, "g")]), ("Less cash the buyer gets", [("Cash", 100, "r")])),
    "A flat costs $300,000 and the seller still owes $200,000 to the bank. The seller walks away with $100,000. That is the equity value. The apartment is still worth $300,000.")
add("how-do-you-get-from-equity-value-to-enterprise-value",
    bridge("From $2,140 to $2,590", "Add everyone else who has a claim. Take off what is not the business.",
           ("Equity value", 2140, "t"), ("Debt", 600, "+"), ("Preferred stock", 100, "+"), ("Minority interest", 50, "+"), ("Cash", -250, "+"), ("Stake in another firm", -50, "+"), ("Enterprise value", 2590, "t")),
    "You take over a friend's restaurant. You pay the friend, and you also take on the loan. Then you find cash in the till and a parked van you can sell. Add the first, subtract the second.")
add("why-do-you-subtract-cash-from-enterprise-value",
    split("The same business, with and without a safe", "Company B costs $200 more and hands you $200 back.",
          ("Company A", [("The business", 1000, "k")]), ("Company B", [("The business", 1000, "k"), ("Cash inside", 200, "r")])),
    "You pay $20 for a jacket and find $5 in the pocket. The jacket cost you $15.")
add("why-add-noncontrolling-interest-to-enterprise-value",
    split("All the EBITDA, all the owners", "EBITDA counts 100% of the subsidiary, so the value has to count the other 20% as well.",
          ("Value of the group", [("Parent's shareholders", 1400, "k"), ("Outside owners", 100, "r")]), ),
    "You own 80% of a food truck and your cousin owns 20%. If you count all of its sales, count your cousin's share in its value too.")
add("treasury-stock-method",
    split("What happens to 10 options at a $10 strike", "At $20 a share, the $100 the holders pay buys back 5 of the 10 new shares.",
          ("Options used", [("Bought back", 5, "g"), ("Really new", 5, "r")]), pre="", free=True),
    "Ten people hold coupons to buy a $20 ticket for $10. With the $100 they pay, you buy five tickets back. Only five extra people are in the room.")
add("convertible-bonds-in-diluted-share-count",
    bars("A $100 bond that turns into 4 shares", "Above $25 a share the holder wants the shares. Below it, the holder wants the $100 back.",
         ("Paid back as a bond", 100, "k"), ("As shares, at $30", 120, "r"), ("As shares, at $20", 80, "g"), pre="$"),
    "You hold a voucher worth $100 in cash or four concert tickets. If tickets sell for $30 each you take the tickets. At $20 you take the cash.")
add("which-multiples-use-enterprise-value",
    two("Who gets paid from this number?", "Same owner on the top and on the bottom of the fraction.", ("Everybody", "Revenue, EBITDA, EBIT", "Use enterprise value"), ("Shareholders only", "Net income, book equity", "Use equity value")),
    "To split a dinner bill fairly you count the people who ate. Do not divide the whole table's bill by only two of the guests.")
add("equity-value-vs-book-value-of-equity",
    bars("What the accounts say and what buyers pay", "The market pays 4.0x because it looks at the future. The accounts look at the past.", ("Book value", 500, "k"), ("Market value", 2000, "r"), pre="$"),
    "A painter spent $50 on canvas and paint. That is the book value. What someone pays at the gallery is the market value.")
add("can-enterprise-value-be-negative",
    split("A $80 company with $120 in the bank", "On paper, a buyer gets paid $40 to take the business.", ("What the shares cost", [("Equity value", 80, "k")]), ("What is in the bank", [("Cash", 120, "r")])),
    "Somebody sells a wallet for $80 with $120 inside. Before you grab it, ask why. Perhaps the owner is about to spend the cash.")
add("company-issues-100-of-stock-effect-on-enterprise-value",
    bars("Enterprise value after raising $100 of stock", "New money sits next to the business. Only buying operating assets makes the business bigger.",
         ("Before", 1200, "k"), ("Keep the cash", 1200, "k"), ("Repay debt", 1200, "k"), ("Buy an asset", 1300, "r"), pre="$"),
    "You put more money into your lemonade jar. The stand is worth the same. It changes only when you use the money for a second stand.")
add("company-raises-100-of-debt-effect-on-enterprise-value",
    bars("Enterprise value after borrowing $100", "Funding choices change who owns the pie. Investments change the size of it.",
         ("Before", 1200, "k"), ("Hold the cash", 1200, "k"), ("Buy back stock", 1200, "k"), ("Buy an asset", 1300, "r"), pre="$"),
    "You take a second loan on your house and leave the money in the bank. The house has not changed. Build a new room and it has.")
add("share-buyback-and-dividend-effect-on-enterprise-value",
    split("$100 leaves the company, the business stays the same", "Less equity and less cash cancel out, so enterprise value stays at $1,100.",
          ("Before", [("Equity value", 1000, "k")]), ("After a buyback or a dividend", [("Equity value", 900, "k"), ("Cash with shareholders", 100, "r")])),
    "You move $100 from the shop's till to your own pocket. You are not richer, and the shop still sells the same bread.")

# ------------------------------------------------------------------ valuation
add("how-do-you-value-a-company",
    two("Two ways to find a price", "Good analysts do both and explain the gap.", ("Look around", "Similar listed companies", "Prices paid in past deals"), ("Look inside", "The cash it will make: DCF", "What a fund could pay: LBO")),
    "To price your bike you can check what similar bikes sell for, or work out what it saves you in bus tickets.")
add("walk-me-through-comparable-companies-analysis",
    flow("From other companies to your price", "Every step is simple. The skill is in choosing the peers.",
         ("Peers' multiples", "9.0x to 11.0x EBITDA."), ("Times our EBITDA of $50", "$450 to $550 for the business."), ("Less net debt of $100", "$350 to $450 for shareholders."), ("Per share", "$17.50 to $22.50.")),
    "Three flats on your street sold for about $5,000 a square meter. Yours has 60 square meters. You already have a first price.")
add("how-do-you-choose-comparable-companies",
    flow("Start wide, then cut", "Five good peers beat fifteen weak ones.", ("Same business", "Same products, customers and risks."), ("Same shape", "Similar size, region, growth and margins."), ("Clean numbers", "Remove companies in a takeover or in trouble.")),
    "To see if your rent is fair, you do not ask everyone in the country. You ask people with a similar flat in the same area.")
add("walk-me-through-precedent-transactions-analysis",
    bars("Middle value of the same target, two methods", "Past deals include the extra a buyer pays for control.", ("Trading comps", 500, "k"), ("Past deals", 550, "r"), pre="$", free=True),
    "Ticket prices on a website show what people pay for one seat. Renting the whole theater for a night costs more per seat, because you decide what is on stage.")
add("what-is-a-control-premium",
    split("What a buyer pays for each $20 share", "30% on top, for the right to make the decisions.", ("Offer of $26", [("Market price", 20, "k"), ("Premium", 6, "r")]), free=True),
    "One seat on a boat is cheap. The whole boat costs more than all of its seats added up, because now you choose where it goes.")
add("which-valuation-method-gives-the-highest-value",
    bars("The usual order, on one example target", "Usual, not guaranteed. A DCF can land anywhere, because it depends on your forecast.", ("Trading comps, middle", 500, "k"), ("Past deals, middle", 550, "r"), pre="$"),
    "A shirt has a price in the shop, a higher one at an auction where two people want it, and in your own head any price at all. That last one is the DCF.")
add("what-is-a-football-field-chart",
    dict(type="range", title="Four methods, one share price", pre="$", dec=2, lo=14, hi=28, at=21.25, mark="Middle of the overlap", rows=[["52-week range", 16, 24], ["Trading comps", 17.5, 22.5], ["Past deals", 20, 25], ["DCF", 18, 26]],
         note="All four bars cover $20.00 to $22.50. That is where you would start the talk."),
    "Four friends guess the weight of a pumpkin and each gives a range. The part where all four ranges overlap is your best guess.")
add("pe-vs-ev-ebitda",
    bars("Two companies at 10.0x EBITDA: look at the P/E", "Company B's machines wear out faster. EBITDA does not see it and P/E does.", ("Company A", 14.8, "k"), ("Company B", 22.2, "r"), suf="x", dec=1),
    "Two flats have the same rent. One needs a new roof every few years. Judge by rent alone and they look equal. Judge by what you keep and they are not.")
add("ltm-vs-forward-multiples",
    bars("One company, one price, two multiples", "Say which one you are using before you say the number.", ("Last twelve months", 11, "k"), ("Next year", 10, "r"), suf="x", dec=1),
    "You pay $1,200 for a lemon tree. Measured against last year's lemons it looks dear. Against the lemons it should give next year, less so.")
add("why-do-similar-companies-trade-at-different-multiples",
    bars("Same cash flow next year, different growth", "Two extra points of growth, half as much value again.", ("Grows 3% a year", 16.7, "k"), ("Grows 5% a year", 25, "r"), suf="x", dec=1),
    "Two students earn the same today. One is training to be a surgeon. If you could buy a share of their future pay, you would not offer the same price.")
add("how-do-you-value-a-company-with-negative-ebitda",
    bars("Three answers for one loss-making company", "The gap is the point. Ask whether it will ever earn what its peers earn.", ("4.0x revenue", 800, "k"), ("3.0x revenue", 600, "k"), ("Future EBITDA, discounted", 278, "r"), pre="$"),
    "A new restaurant loses money in its first months. You would not say it is worth nothing. You would ask how full it is and what happens once it is full every night.")
add("sum-of-the-parts-valuation",
    bridge("Two businesses and one head office", "One average multiple would give only $810.", ("Business A", 480, "+"), ("Business B", 600, "+"), ("Head office costs", -108, "+"), ("Enterprise value", 972, "t")),
    "A garage sale: a guitar, a table and a box of books. You would not sell it all at one price per kilo. You price each thing and add up.")

# ------------------------------------------------------------------ DCF
add("walk-me-through-a-dcf",
    split("Where the value comes from", "Most of it is after year 5, so spend your time on the terminal value.", ("Enterprise value of $466.3", [("Years 1 to 5", 119.1, "k"), ("After year 5", 347.2, "r")]), dec=1),
    "What would you pay for a coffee machine that gives you some cash every year? Add up the years, count far ones for less, and you have a DCF.")
add("how-do-you-calculate-unlevered-free-cash-flow",
    bridge("From EBITDA of $50 to free cash flow of $26", "No interest anywhere. This cash belongs to lenders and shareholders together.",
           ("EBITDA", 50, "t"), ("Tax on EBIT", -10, "+"), ("Capex", -12, "+"), ("Working capital", -2, "+"), ("Free cash flow", 26, "t")),
    "You run a food truck. After ingredients, tax, a new fridge and stock for next week, what is left in the till? Loan payments come after that.")
add("levered-vs-unlevered-free-cash-flow",
    split("Who gets the $26", "Unlevered is the whole bar. Levered is what is left for shareholders.", ("Unlevered free cash flow", [("Lenders: interest after tax", 6, "k"), ("Lenders: repayment", 5, "g"), ("Shareholders", 15, "r")])),
    "Your flat brings in $1,000 a month after costs. That is unlevered. After the mortgage payment you keep $400. That is levered.")
add("how-do-changes-in-working-capital-affect-free-cash-flow",
    bars("Free cash flow, with and without growth in working capital", "The missing $12 is sitting in customers' unpaid bills and on the shelves.", ("Working capital flat", 28, "k"), ("Working capital up $12", 16, "r"), pre="$"),
    "Your lemonade stand is a hit, so you buy more lemons and let regulars pay on Friday. Sales are up and your pocket is empty.")
add("how-do-you-calculate-wacc",
    split("How 9.0% comes together", "Equity is 60% of the money and 80% of the cost.", ("WACC", [("Equity: 60% x 12%", 7.2, "r"), ("Debt: 40% x 4.5%", 1.8, "k")]), pre="", suf="%", dec=1),
    "You mix juice: 60% orange at $12 and 40% apple at $4.50. The mix costs $9.00. WACC is the price of the mix.")
add("how-do-you-calculate-cost-of-equity",
    split("What makes up 10.0%", "The first part is for waiting. The second part is for worrying.", ("Cost of equity", [("Risk-free rate", 4, "k"), ("Beta of 1.2 x 5.0%", 6, "r")]), pre="", suf="%", dec=1),
    "You lend to the government for 4%. To put the same money into a friend's bar you want more. How much more is the whole question.")
add("how-do-you-unlever-and-relever-beta",
    flow("Take their debt out, put yours in", "You compare the businesses first and the borrowing second.", ("Peers as you find them", "Betas of 1.17, 1.15 and 1.76."), ("Without their debt", "0.90, 1.00 and 1.10. Now they look alike."), ("With our debt", "1.00 becomes 1.30.")),
    "To compare three runners fairly, take off their backpacks first. Then put your own backpack on the average runner.")
add("does-adding-debt-lower-wacc",
    bars("WACC with no, some and a lot of debt", "Debt is cheap until there is so much of it that everybody gets nervous.", ("No debt", 9, "k"), ("Some debt", 8.75, "r"), ("A lot of debt", 9.9, "g"), suf="%", dec=2),
    "A little salt makes the soup better. A lot of salt and nobody wants it.")
add("how-do-you-calculate-terminal-value",
    bars("Terminal value today, two methods", "Close answers are a good sign. A big gap means one assumption is off.", ("Grows 3% forever", 347.2, "k"), ("Sold at 8.0x EBITDA", 327.8, "r"), pre="$", dec=1),
    "How much is an apartment worth to you after five years? Either you keep collecting rent forever or you sell it. Work out both.")
add("perpetuity-growth-vs-exit-multiple-method",
    two("Each method checks the other", "If one of these looks silly, change it before you show the model.", ("Growth of 3%", "Implies a multiple of 8.5x", "Do peers trade near that?"), ("Multiple of 8.0x", "Implies growth of 2.6%", "Is that below the economy?")),
    "You measure a table with a tape and with your hand. If one says two meters and the other says five, you measure again.")
add("how-much-of-a-dcf-comes-from-terminal-value",
    split("Enterprise value of $466.3", "About three quarters of the answer sits beyond the forecast.", ("In today's money", [("Years 1 to 5", 119.1, "k"), ("Everything after", 347.2, "r")]), dec=1),
    "If you buy an apple tree, the first five harvests are a small part of what you pay for. You pay for all the ones after them.")
add("what-is-the-mid-year-convention",
    bars("The same five cash flows, two dates", "Cash that comes in all year is worth a bit more than cash on December 31.", ("Counted at year end", 119.1, "k"), ("Counted mid-year", 125, "r"), pre="$", dec=1),
    "Your salary comes every month and not in one pile on New Year's Eve. On average you get it in the middle of the year.")
add("how-do-you-use-sensitivity-tables-in-a-dcf",
    bars("Value per share when you move two inputs", "The base case is one point on this list. Show the list.", ("Best corner: 9% WACC, 4% growth", 26.81, "k"), ("Base case: 10%, 3%", 18.32, "r"), ("Worst corner: 11%, 2%", 13.58, "k"), pre="$", dec=2),
    "Before a road trip you ask how long it takes with no traffic, normal traffic and bad traffic. One number would be a promise you cannot keep.")
add("what-happens-to-a-dcf-if-the-discount-rate-goes-up",
    bars("Value per share, one point apart", "One point more, 16% less. Debt stays the same, so shareholders take the whole hit.", ("Discount rate 10%", 18.32, "k"), ("Discount rate 11%", 15.32, "r"), pre="$", dec=2),
    "The further away the mountain, the smaller it looks. A higher discount rate moves every mountain further away.")

# ------------------------------------------------------------------ M&A
add("walk-me-through-a-merger-model",
    flow("Two companies become one", "If the last number is higher than the buyer's old EPS of $2.50, the deal is accretive.",
         ("Add the profits", "$250 + $40, less $11.70 of interest."), ("Add the new shares", "100 + 5.2."), ("Divide", "$278.30 / 105.2 = $2.65 a share.")),
    "Two flatmates move in together. Add both salaries, take off the new loan for the sofa, then ask what each person has left.")
add("what-makes-a-deal-accretive-or-dilutive",
    bars("What the target earns and what the money costs", "The target yields more than any of the three costs, so every mix adds to EPS.", ("Target's yield", 7.7, "r"), ("Paying in stock", 5, "k"), ("Paying with debt", 4.5, "k"), ("Paying in cash", 3, "k"), suf="%", dec=1),
    "You borrow at 4.5% to buy a parking spot that earns 7.7%. You come out ahead. Turn the numbers around and you do not.")
add("cash-vs-stock-in-an-acquisition",
    bars("Rise in EPS from the same deal", "Cash is the cheapest money this buyer has. Its stock is the most expensive.", ("All cash", 9.8, "r"), ("All new debt", 6.6, "k"), ("All stock", 5.1, "k"), suf="%", dec=1),
    "You can buy your friend's half of the bar with savings, with a loan, or by giving them part of your own shop. Only the last one leaves you with a partner.")
add("is-an-accretive-deal-always-a-good-deal",
    bars("Value of one buyer share", "EPS went up by 0.7% and shareholders lost about 6%.", ("Before the deal", 50, "k"), ("After the deal", 46.88, "r"), pre="$", dec=2),
    "You buy a car with cheap credit, and the monthly payment looks great. You still paid twice what the car is worth.")
add("what-are-synergies-in-m-and-a",
    bars("How much the deal adds to EPS", "Savings take time. In year one you may see only half of them.", ("No synergies", 5.1, "k"), ("Half of them", 7.8, "g"), ("All of them", 10.5, "r"), suf="%", dec=1),
    "Two neighbors both own a lawnmower. If they share, one can be sold. That saving exists only because they got together.")
add("how-much-synergy-is-needed-to-break-even",
    flow("Work backwards from the old EPS", "$12 after tax is $16 before tax, because a quarter goes to the tax office.", ("Net income needed", "$2.50 x 120.8 shares = $302."), ("Net income we have", "$290."), ("The gap", "$12 after tax, or $16 before.")),
    "You share a taxi and the ride costs $2 more than you have. You need to find $2, and if a quarter of what you find is taken, you need a bit more.")
add("walk-me-through-purchase-price-allocation",
    split("Where the $520 price goes", "The write-ups add $100, and $25 of that is future tax.", ("Purchase price", [("Book value", 300, "k"), ("Write-ups less tax", 75, "g"), ("Goodwill", 145, "r")]), free=True),
    "You buy a house full of furniture for one price. First you list what each thing is really worth. What you cannot explain is what you paid for the location.")
add("how-are-transaction-fees-treated-in-a-merger-model",
    two("Two kinds of fees", "Ask what the fee was for, and you know where it goes.", ("Advice", "Bankers and lawyers", "Expensed at once"), ("Funding", "Fees to the lenders", "Spread over the loan's life")),
    "The agent who found your flat is paid once, and it is gone. The fee for your mortgage is part of the price of a loan you use for years.")
add("asset-purchase-vs-stock-purchase",
    two("Buying the things or buying the company", "Buyers usually like the left side and sellers the right.", ("Assets", "Choose what you take", "Leave old problems behind", "New tax basis"), ("Stock", "Take everything", "Old problems included", "Old tax basis stays")),
    "You can buy the ovens and the recipe from a pizzeria, or buy the pizzeria. With the second you also get the unpaid parking tickets.")
add("fixed-vs-floating-exchange-ratio",
    two("The buyer's stock falls from $50 to $45", "Someone carries the risk. The contract says who.", ("Fixed: 0.52 shares", "Now worth $23.40", "Target's holders lose"), ("Floating: $26 of value", "Now takes 0.578 shares", "Buyer's holders lose")),
    "A friend abroad promises you ten of their coins, or whatever is worth ten dollars. If their currency drops, you want the second promise.")
add("why-do-companies-make-acquisitions",
    flow("Is it worth more than it costs?", "If you cannot name the source of the value, the deal is a bet.", ("Buy faster", "Products, customers or regions that take years to build."), ("Save together", "One head office in place of two."), ("Check the price", "The value created must beat the premium.")),
    "You can grow a hedge for ten years or buy one at the garden center. Buying is quicker, and you pay for the ten years.")
add("why-do-mergers-fail",
    two("Two different failures", "Ask which one the interviewer means.", ("It never closes", "Regulators say no", "Shareholders vote no", "The money falls through"), ("It closes and disappoints", "Price was too high", "Savings did not come", "Good people left")),
    "Some weddings are called off. Others happen, and then the couple cannot agree on where to live.")

# ------------------------------------------------------------------ LBO
add("walk-me-through-an-lbo-model",
    split("The fund's share after five years", "$250 became $570, which is 2.28x.", ("Bought for $500", [("Debt", 250, "k"), ("Fund", 250, "r")]), ("Sold for $700", [("Debt", 130, "k"), ("Fund", 570, "r")]), free=True),
    "You buy an apartment, half with a loan, and the tenants pay the loan down. When you sell, most of the price is yours.")
add("walk-me-through-a-paper-lbo",
    flow("Five steps on one sheet", "Round early and say your numbers out loud.", ("Entry", "$500 price, $250 debt, $250 equity."), ("Cash", "$120 over five years pays down debt."), ("Exit", "$700 less $130 of debt is $570."), ("Return", "About 2.3x, close to 18% a year.")),
    "It is the sum you would do on a napkin before buying an apartment to rent out. If the napkin says no, you do not need a spreadsheet.")
add("what-is-a-sources-and-uses-table",
    split("Both bars must be $510", "The fund's money is the plug: whatever the lenders do not cover.",
          ("Uses", [("Buy the equity", 400, "k"), ("Repay old debt", 100, "g"), ("Fees", 10, "r")]), ("Sources", [("Bank loan", 150, "k"), ("Other debt", 100, "g"), ("Fund", 260, "r")])),
    "Planning a trip: flights, hotel and food on one side. Savings, a gift from your aunt and your card on the other. The two sides have to match.")
add("why-do-private-equity-firms-use-debt-in-an-lbo",
    bars("Yearly return on the same company", "Less profit in dollars, but on half the money.", ("Bought without debt", 12.3, "k"), ("Bought with half debt", 17.9, "r"), suf="%", dec=1),
    "You flip a $100,000 flat for a $20,000 gain. With your own $100,000 that is 20%. With $50,000 of yours and a loan, it is close to 40%, less the interest.")
add("what-are-the-debt-tranches-in-an-lbo",
    flow("Who gets paid first", "The longer you wait in line, the more you ask for.", ("Senior loan, 7%", "First in line, with the assets as security."), ("Other debt, 9.5%", "Paid after the senior lenders."), ("Fund's equity", "Last in line, with no promise and all the upside.")),
    "After a dinner, the restaurant is paid first, then the friend who lent you cash. If something is left, it is yours.")
add("what-drives-returns-in-an-lbo",
    split("Where a $320 gain comes from", "No help from the multiple here. That is the honest base case.", ("The fund's gain", [("Earnings grew", 200, "r"), ("Debt repaid", 120, "k")])),
    "Your flat made you money because you raised the rent and paid off the loan. If the whole city got dearer too, that part was luck.")
add("irr-vs-moic",
    bars("The same 2.28x, over three or five years", "The multiple tells you how much. The IRR tells you how fast.", ("In 3 years", 31.6, "r"), ("In 5 years", 17.9, "k"), suf="%", dec=1),
    "Two friends both double their money. One waited a year and the other waited ten. Same multiple, very different story.")
add("how-do-you-estimate-irr-in-your-head",
    bars("Five years: learn two of these and guess between them", "2.28x sits about halfway, so say 18%.", ("2.0x your money", 14.9, "k"), ("2.28x your money", 17.9, "r"), ("2.5x your money", 20.1, "k"), suf="%", dec=1),
    "You know it takes ten minutes to the station and twenty to the park. The bakery is halfway, so you say fifteen.")
add("what-is-a-dividend-recap",
    split("New loan of $290 in year 2", "The fund gets money back early and still owns the company, now with more debt.", ("Where the new loan goes", [("Repays the old loan", 211, "k"), ("Paid to the fund", 79, "r")])),
    "Your flat went up in value, so the bank lends you more. You take the extra in cash, keep the apartment and have a bigger mortgage.")
add("what-makes-a-good-lbo-candidate",
    flow("Can it carry the debt?", "A boring business with steady cash often beats an exciting one.", ("Steady cash", "Customers who come back in bad years too."), ("Small needs", "Little spending on machines."), ("A way out", "Someone will want to buy it later.")),
    "Would you lend to a friend with a steady job or to one who sometimes wins at poker? Lenders think the same way about companies.")
add("how-do-you-use-an-lbo-to-value-a-company",
    bars("The most a fund can pay", "The more it wants to earn, the less it can offer.", ("Wants 15% a year", 533, "k"), ("Wants 20% a year", 479, "r"), ("Wants 25% a year", 437, "k"), pre="$"),
    "You know you can sell a restored bike for $200. If you want to make $80 on it, you know the most you can pay today.")
add("strategic-buyer-vs-financial-sponsor",
    split("The most each buyer could pay", "A company can save costs that a fund cannot, so it can go higher.", ("Company in the same industry", [("The business", 500, "k"), ("Savings", 80, "r")]), ("Private equity fund", [("At a 20% return", 479, "g")])),
    "Your neighbor will pay more for the garden next to theirs than a stranger will. They can take the fence down.")

# ------------------------------------------------------------------ fit
add("walk-me-through-your-resume",
    flow("Each step explains the next", "End on why you are sitting in that chair today.", ("Where it started", "The first thing that made you curious."), ("What you did next", "Studies, clubs, jobs, each with a reason."), ("Why this job now", "The next logical step.")),
    "A good film trailer does not show every scene. It shows enough for you to want the next one.")
add("why-investment-banking",
    flow("Three reasons, three proofs", "If you cannot prove a reason, leave it out.", ("The work", "Something you did that felt like the job."), ("The learning", "A skill you saw bankers use and want."), ("The people", "A team you enjoyed under pressure.")),
    "Saying you love cooking is easy. Saying what you cooked last night is convincing.")
add("why-investment-banking-and-not-consulting",
    two("What fills the day", "Neither is better. Say which one you would rather do.", ("Banking", "A deal with a price and a date", "Valuing and raising money", "Ends when it closes"), ("Consulting", "A problem with many answers", "Improving how a company runs", "Ends with a plan")),
    "One friend sells houses and another redesigns kitchens. Both know a lot about homes. They have very different Mondays.")
add("why-our-firm",
    flow("The swap test", "Put another bank's name in your answer. If it still works, start again.", ("Something they do", "A sector or a deal that few others have."), ("Someone you met", "What they told you, in their words."), ("Why it matters to you", "Link it to how you want to learn.")),
    "A love letter that would work for anybody is not a love letter.")
add("what-are-your-strengths-and-weaknesses",
    flow("How to say a weakness", "The fix is the part they remember.", ("Name it", "One plain sentence."), ("Show it", "One time it cost you something."), ("Fix it", "What you do now, and how it is going.")),
    "I am always late is a confession. I am always late, so I set my watch ten minutes ahead is an answer.")
add("tell-me-about-a-time-you-worked-in-a-team",
    flow("Your part in the story", "Say I for what you did and we for what the team reached.", ("The problem", "What went wrong, in one sentence."), ("Your job", "What was yours to solve."), ("Your move", "What you did that others did not."), ("The end", "What happened, and what you learned.")),
    "When friends tell a holiday story, you want to know what went wrong and who fixed it. Interviewers want the same.")
add("do-you-have-any-questions-for-us",
    two("Which question would you enjoy answering?", "Ask what only this person can tell you.", ("Good", "What did you learn on your last deal?", "What do strong new analysts do?"), ("Not here", "What does the firm do?", "How much is the bonus?")),
    "At the end of a good first date nobody says they have no questions.")

# ------------------------------------------------------------------ markets
add("tell-me-about-a-deal-you-have-followed",
    split("How the buyer pays for each $50 share", "Price, multiple, premium, payment. Four facts, then your opinion.", ("Offer per share", [("Cash", 30, "k"), ("Stock", 20, "r")]), free=True),
    "When you tell a friend about a match, you give the score first and then what you thought of the referee.")
add("what-is-going-on-in-the-markets",
    flow("Zoom in, one step at a time", "Check the numbers that same morning.", ("The big picture", "Rates, inflation and growth."), ("The markets", "What stocks and bonds did about it."), ("The deals", "What it means for the people interviewing you.")),
    "The weather report starts with the country, then your region, then whether you need an umbrella today.")
add("pitch-me-a-stock",
    flow("One minute, four parts", "A pitch without a risk is an ad.", ("Your view", "Buy or sell, in one sentence."), ("Why the market is wrong", "The thing others miss."), ("What will change it", "An event and a rough date."), ("What could go wrong", "And what would change your mind.")),
    "You tell a friend to try a restaurant. You say what to order, why it is still easy to get a table, and that the service is slow.")
add("how-do-interest-rates-affect-valuations",
    bars("Value of $10 a year, growing 3%", "One point on the rate takes off a sixth of the value.", ("Rate of 8%", 200, "k"), ("Rate of 9%", 166.67, "r"), pre="$", dec=2),
    "When your bank pays you nothing, an apartment to rent out looks great. When the bank pays you 5% for doing nothing, the same flat looks less exciting.")
add("what-happens-to-bond-prices-when-interest-rates-rise",
    bars("Fall in price when yields go up by one point", "The longer you wait for your money, the more it hurts.", ("10-year bond with coupons", 7.4, "k"), ("10-year bond, all paid at the end", 9, "r"), suf="%", dec=1),
    "You hold a voucher that pays you $50 a year. New vouchers pay $60. Nobody will pay you full price for yours any more.")
