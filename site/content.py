"""Content for ib-interviews.pages.dev. Copied from the live site on 5 Dec 2026, with fixes.
No em dashes anywhere. Never present Pietro as a banker."""

import os

SITE = "https://ib-interviews.pages.dev"
MOTTO = "Don't just memorize. Understand."   # the brand line (24 Dec 2026); change it here only
KIT = "https://app.kit.com/forms/{}/subscriptions"
KIT_LANDING_DCF = "https://investment-banking-interviews.kit.com/c67cc65695"
INSTAGRAM = "https://www.instagram.com/investmentbankinginterviews/"
EMAIL = "pietrocappellaro10@gmail.com"

FORMS = {"dcf": 10238361, "statements": 10238380, "why": 10238410, "brief": 10238425}

# ---------------- free guides ----------------
GUIDES = [
    dict(slug="dcf", hash="p-dcf", go="go-dcf", form="dcf", tag="Valuation", kind="Free starter guide",
         title="Walk me through a DCF.",
         blurb="A clear five-step answer, a worked example, and the follow-ups that come next.",
         inside=[("The idea, with a coffee cart", "Page 3"), ("The ninety-second answer", "Page 4"), ("Free cash flow, line by line", "Page 5"),
                 ("Terminal value, two ways", "Pages 6-7"), ("The discount rate, with a worked WACC", "Page 8"),
                 ("From enterprise value to a share price", "Page 9"), ("A full worked example", "Pages 10-11"),
                 ("Eight follow-up questions with answers", "Pages 12-13"), ("The whole thing on one page", "Page 14")],
         sample_q="Walk me through a DCF.",
         sample=["1. I project the company's unlevered free cash flow for five to ten years.",
                 "2. I estimate a terminal value for all the years after that, with a perpetuity growth rate or an exit multiple.",
                 "3. I discount the cash flows and the terminal value back to today at the weighted average cost of capital.",
                 "4. I add them up. That is enterprise value.",
                 "5. I subtract net debt and other claims to get equity value, and divide by diluted shares for a value per share."],
         meta=[("Format", "PDF, in A4 and for your phone"), ("Length", "14 pages"), ("Region", "US + UK/EU"), ("Role", "Investment banking, Private equity"),
               ("Stage", "First round, Final round"), ("Last updated", "December 25, 2026")],
         next="tech-400", region="US + UK/EU",
         headline="Answer the DCF question in <em>ninety</em> seconds.",
         outcomes=[("The ninety-second answer", "Five steps, in an order that is easy to follow out loud."),
                   ("A full worked example", "From unlevered free cash flow to a value per share, every line shown."),
                   ("Eight follow-ups, answered", "The questions that come next, so the first answer is never the last.")]),
    dict(slug="three-statements", hash="p-statements", go="go-statements", form="statements", tag="Accounting", kind="Free starter guide",
         title="How the three statements link.",
         blurb="Trace one change through the income statement, cash flow statement and balance sheet without losing the thread.",
         inside=[("The idea, with a bakery", "Page 3"), ("The sixty-second answer, with the four links", "Page 4"), ("A method for any question", "Page 5"),
                 ("Six \"what happens if\" walk-throughs", "Pages 6-8"), ("Your turn: practice on your own", "Page 9"),
                 ("Six follow-up questions with answers", "Page 10"), ("The whole thing on one page", "Page 11")],
         sample_q="Depreciation goes up by $10. What happens to the three statements?",
         sample=["Assume a 25% tax rate for clean numbers (illustrative).",
                 "Income statement: pre-tax income falls by $10, so net income falls by $7.50.",
                 "Cash flow statement: net income is down $7.50, but the $10 of depreciation is added back, so cash rises by $2.50.",
                 "Balance sheet: PP&E falls by $10 and cash rises by $2.50, so assets fall by $7.50. Retained earnings fall by $7.50, so it balances."],
         meta=[("Format", "PDF, in A4 and for your phone"), ("Length", "11 pages"), ("Region", "US + UK/EU"), ("Role", "Investment banking, Private equity, Asset management"),
               ("Stage", "First round"), ("Last updated", "December 25, 2026")],
         next="tech-400", region="US + UK/EU",
         headline="Link the three statements <em>without</em> losing the thread.",
         outcomes=[("The sixty-second answer", "The four links, and one method that works for any question."),
                   ("Six walk-throughs", "Six \"what happens if\" changes traced through all three statements."),
                   ("Six follow-ups, answered", "The harder questions that test whether you really understand it.")]),
    dict(slug="why-ib", hash="p-why-ib", go="go-why", form="why", tag="FIT", kind="Free fit starter",
         title="Why investment banking?",
         blurb="A three-part structure for the question every interview opens with, plus what weak answers have in common.",
         inside=[("What the question is testing", "Page 3"), ("Origin, fit, proof: the three-part structure", "Page 4"),
                 ("Two worked examples", "Pages 5-6"), ("Six follow-up questions with answers", "Page 7"),
                 ("A worksheet for your own answer", "Page 8")],
         sample_q="Why investment banking?",
         sample=["A strong answer has three parts and takes about a minute.",
                 "First, the origin: one specific moment that pointed you at finance.",
                 "Second, the fit: why banking in particular. The deal work, the pace of learning, the client side.",
                 "Third, the proof: what you have already done about it, such as a class, a deal you followed or a conversation with an analyst."],
         meta=[("Format", "PDF, in A4 and for your phone"), ("Length", "9 pages"), ("Region", "US + UK/EU"), ("Role", "Investment banking"),
               ("Stage", "Online assessments, First round, Final round"), ("Last updated", "December 25, 2026")],
         next="behavioral", region="US + UK/EU",
         headline="Own the <em>first</em> question of every interview.",
         outcomes=[("A three-part structure", "Origin, fit, proof: a one-minute answer to why investment banking."),
                   ("Two worked examples", "Full answers, so you can see the structure working."),
                   ("Six follow-ups and a worksheet", "What they ask next, and a page to draft your own answer.")]),
]

# ---------------- paid products (finished; on sale once `buy` is filled) ----------------
PRODUCTS = [
    dict(slug="technical-interview-playbook", key="tech-400", hash="p-tech-400", tag="Technicals", kind="Question bank", price="$24",
         fmt="PDF", title="The Technical Interview Playbook.", blurb="650 questions with model answers, pictures and plain examples, across eleven chapters, plus study plans and three full interviews.",
         buy="https://payhip.com/b/6QNfr",  # Payhip checkout URL; while empty the page shows the launch sign-up instead of a Buy button
         free_sample="/downloads/technical-interview-playbook-free-sample.pdf", free_sample_phone="/downloads/technical-interview-playbook-free-sample-phone.pdf",
         inside=[("Accounting and the three statements", "97 questions"), ("Enterprise value and equity value", "50 questions"),
                 ("Valuation: comps, precedents, DCF and WACC", "88 questions"), ("Mergers and acquisitions", "69 questions"),
                 ("Leveraged buyouts", "61 questions"), ("Brain teasers and mental math", "50 questions"), ("Restructuring basics", "47 questions"),
                 ("Fit and behavioral questions", "42 questions"), ("Capital markets", "40 questions"), ("Rapid-fire round", "61 questions"), ("How sectors are valued", "45 questions")],
         included=[("Study plans", "for the last 30, 14 or 7 days"), ("Three technical interviews", "written out, with the interviewer's notes and marks"),
                   ("A formula sheet", "every line points to the question that explains it"), ("A glossary", "94 terms in plain words"),
                   ("650 flashcards", "a CSV file you can import into Anki")],
         sample_q="Share price $50, 100 basic shares, 10 options with a $30 strike. What is the diluted share count and equity value?",
         sample=["Proceeds = 10 × $30 = $300. Shares repurchased = 300 / 50 = 6. Net new shares = 4.",
                 "Diluted shares = 104. Equity value = 104 × $50 = $5,200.",
                 "Follow-up: what if the options had a $60 strike? They are out of the money at $50, so they are ignored: 100 diluted shares and $5,000 of equity value."],
         meta=[("Format", "PDF, in A4 and for your phone"), ("Length", "650 questions, 332 pages"), ("Levels", "Basic, intermediate, advanced"), ("Region", "US + UK/EU"),
               ("Role", "Investment banking, Private equity"), ("Stage", "First round, Superday, Final round")],
         free="dcf", form="brief", region="US + UK/EU"),
    dict(slug="behavioral-question-bank", key="behavioral", hash="p-behavioral", tag="FIT", kind="Question bank", price="$19",
         buy="https://payhip.com/b/OIV1r", fmt="PDF", title="The behavioral question bank.", blurb="180 fit questions, what each one is really asking, a way to answer it and a sample to learn from.",
         inside=[("Your story and motivation", "25 questions"), ("Teamwork and conflict", "30 questions"), ("Leadership and initiative", "25 questions"),
                 ("Failure, pressure and feedback", "25 questions"), ("Questions to ask your interviewer", "15 questions"), ("Alone with the camera", "15 questions"),
                 ("What would you do?", "20 questions"), ("You and the business", "25 questions")],
         included=[("Eighteen sample stories", "from three invented people, and one story told four ways"), ("Three full interviews", "with the interviewer's notes and marks"),
                   ("A sheet to mark yourself", "after each practice round"), ("Six story cards", "to fill in with your own")],
         sample_q="Tell me about a time you disagreed with a teammate.",
         sample=["Use four beats and keep it under two minutes.", "Situation: one sentence of context.",
                 "Tension: what you disagreed on, stated fairly for both sides.", "Action: what you did to resolve it. This is most of the answer.",
                 "Result: what happened, and what you would do the same way again."],
         meta=[("Format", "PDF, in A4 and for your phone"), ("Length", "180 questions, 130 pages"), ("Region", "US + UK/EU"),
               ("Role", "Investment banking, Sales and trading, Private equity, Asset management"), ("Stage", "Online assessments, First round, Final round")],
         free="why-ib", form="brief", region="US + UK/EU"),
    dict(slug="lbo-model", key="lbo", hash="p-lbo-model", tag="LBO", kind="Excel model", price="$29",
         buy="https://payhip.com/b/WIXD2", fmt="Excel workbooks and PDF walk-through", title="LBO model template.", blurb="Three linked LBO models you can rebuild from a blank sheet, ten on paper, and the reason behind every number.",
         inside=[("Assumptions and transaction summary", "Tab 1"), ("Sources and uses", "Tab 2"), ("Operating model", "Tab 3"),
                 ("Debt schedule", "Tab 4"), ("Returns: IRR and multiple of money", "Tab 5"), ("Sensitivity tables", "Tab 6")],
         included=[("Three companies", "a packaging maker, a group of clinics and a deal that goes badly on purpose, each with a solved and a practice workbook"),
                   ("Ten paper LBOs", "no Excel, with worked answers"), ("When deals get complicated", "a dividend, a second purchase, shares for the managers and how much debt fits"),
                   ("Forty interview questions", "with answers"), ("A 57-page walk-through", "PDF, in A4 and for your phone")],
         sample_q="What drives returns in an LBO?",
         sample=["Three things.", "EBITDA growth: the business earns more by the time it is sold.",
                 "Multiple expansion: it is sold at a higher multiple than it was bought for.",
                 "Debt paydown: cash flow repays debt during the holding period, so more of the exit value belongs to equity."],
         meta=[("Format", "Excel workbooks and PDF walk-through"), ("Length", "6 workbooks, 57-page walk-through"), ("Region", "US + UK/EU"),
               ("Role", "Private equity, Investment banking"), ("Stage", "Final round")],
         free="three-statements", form="brief", region="US + UK/EU"),
    dict(slug="resume-networking-pack", key="resume", hash="p-resume-pack", tag="Applications", kind="Template pack", price="$12",
         buy="https://payhip.com/b/nC7bS", fmt="Word, Excel and PDF", title="Resume and networking email pack.", blurb="A one-page banking resume, four finished examples, twenty emails and three cover letters, with notes on how each one is built.",
         inside=[("Blank templates: US resume and A4 CV", "Word"), ("Four finished pages", "Word"), ("Bullets, before and after", "40 bullets"),
                 ("Networking emails", "20 emails"), ("Cover letters", "3 letters"), ("LinkedIn, a call and a 30-day plan", "PDF"), ("Networking tracker", "Excel")],
         sample_q="Cold email to an analyst (sample template)",
         sample=["Subject: [University] student interested in [group]", "Hi [First name],",
                 "I'm a [year] at [University] studying [major]. I saw that you moved from [their background] into [group], which is the path I'm working toward.",
                 "Would you have 15 minutes in the next two weeks for a quick call? I'd like to ask how you prepared for recruiting.",
                 "Thank you,", "[Your name]"],
         meta=[("Format", "Word, Excel and PDF"), ("Length", "9 Word files, 20 emails, 57-page guide"), ("Region", "US + UK"),
               ("Role", "Investment banking, Sales and trading, Private equity, Asset management"), ("Stage", "Application")],
         free="why-ib", form="brief", region="US + UK"),
    dict(slug="all-access", key="all-access", hash="p-all-access", tag="Everything", kind="Bundle", price="$69",
         buy="https://payhip.com/b/D302a", fmt="PDF, Excel and Word", title="All-access bundle.", blurb="The Playbook, the behavioral bank, the LBO model and the resume pack in one purchase, for less than buying them one by one.",
         inside=[("The Technical Interview Playbook", "Question bank"), ("The behavioral question bank", "Question bank"), ("LBO model template", "Excel model"),
                 ("Resume and networking email pack", "Template pack")],
         sample_q=None, sample=[],
         meta=[("Format", "PDF, Excel and Word"), ("Length", "4 products, 25 files, 576 pages"), ("Region", "US + UK/EU"),
               ("Role", "Investment banking, Sales and trading, Private equity, Asset management"), ("Stage", "Application, Online assessments, First round, Final round")],
         free="dcf", form="brief", region="US + UK/EU"),
]

# ---------------- question of the day ----------------
QUESTIONS = [
    ("Valuation", "Why might two companies with the same earnings trade at different multiples?",
     ["Growth. Investors pay more today for earnings they expect to be larger tomorrow.",
      "Risk. Steadier, more predictable earnings are discounted at a lower rate, so they are worth more.",
      "Returns on capital. A business that needs less reinvestment to grow turns more of its earnings into cash.",
      "Capital structure and earnings quality. Leverage, one-off items and accounting choices all change what a dollar of reported earnings is worth.",
      "Say the first two, then offer the others if they ask for more."]),
    ("Accounting", "Depreciation goes up by $10. What happens to the three statements?",
     ["Assume a 25% tax rate for clean numbers (illustrative).",
      "Income statement. Pre-tax income falls by $10, so net income falls by $7.50.",
      "Cash flow statement. Net income is down $7.50, but the $10 of depreciation is added back, so cash rises by $2.50.",
      "Balance sheet. PP&E falls by $10 and cash rises by $2.50, so assets fall by $7.50. Retained earnings fall by $7.50, so it balances."]),
    ("Valuation", "What is the difference between enterprise value and equity value?",
     ["Equity value. The value of the company to its shareholders.",
      "Enterprise value. The value of the core business to everyone who has funded it.",
      "The bridge. Start at equity value and add net debt, preferred stock and noncontrolling interests."]),
    ("M&A", "A buyer trading at 20x earnings pays all stock for a target at 15x. Accretive or dilutive?",
     ["Accretive, before synergies and other adjustments.",
      "The buyer pays with shares valued at 20x earnings to buy earnings priced at 15x. Each new share brings in more earnings than an existing share earns, so earnings per share rise."]),
    ("LBO", "What drives returns in an LBO?",
     ["EBITDA growth. The business earns more by the time it is sold.",
      "Multiple expansion. It is sold at a higher multiple than it was bought for.",
      "Debt paydown. Cash flow repays debt during the holding period, so more of the exit value belongs to equity."]),
    ("DCF", "How do you calculate unlevered free cash flow?",
     ["Start with EBIT and take off taxes: EBIT x (1 - tax rate).",
      "Add back non-cash charges such as depreciation and amortization.",
      "Subtract capital expenditures and the increase in net working capital.",
      "It is unlevered because it is before interest, so it belongs to all capital providers."]),
    ("DCF", "Why do you discount unlevered free cash flow at WACC?",
     ["Unlevered free cash flow is available to both debt and equity holders.",
      "So the discount rate has to reflect the cost of both: WACC weights the cost of equity and the after-tax cost of debt by their market values.",
      "The result is enterprise value. Discount levered free cash flow at the cost of equity instead and you get equity value."]),
    ("Valuation", "A company raises $100 of debt and keeps the cash. What happens to enterprise value?",
     ["Nothing, in the simple case.", "Debt goes up by $100 and cash goes up by $100, so net debt is unchanged.",
      "Equity value does not change either: the company has not done anything with the money yet."]),
    ("Accounting", "A company buys $10 of inventory with cash. Walk me through the statements.",
     ["Income statement. No change: buying inventory is not an expense until it is sold.",
      "Cash flow statement. The increase in inventory reduces cash from operations by $10.",
      "Balance sheet. Cash falls by $10 and inventory rises by $10, so total assets are unchanged and it balances."]),
    ("Valuation", "What are the two ways to calculate terminal value?",
     ["Perpetuity growth. Take the final year's cash flow, grow it one year at a long-term rate g, and divide by (discount rate - g).",
      "Exit multiple. Apply a multiple, often EV/EBITDA, to the final year's metric.",
      "Cross-check them: the multiple implied by your growth rate, and the growth rate implied by your multiple, should look sensible."]),
    ("Valuation", "Why is the cost of equity higher than the cost of debt?",
     ["Equity holders are paid last if things go wrong, and their returns are not fixed, so they demand more.",
      "Debt holders have a prior claim and a contractual interest rate.",
      "Interest is also tax-deductible in most countries, which lowers the after-tax cost of debt further."]),
    ("Valuation", "What is beta, and where does it show up?",
     ["Beta measures how much a stock tends to move with the overall market.",
      "It feeds the cost of equity through CAPM: risk-free rate + beta x equity risk premium.",
      "A beta above 1 means more market risk than average, so a higher cost of equity."]),
    ("M&A", "Why is goodwill created in an acquisition?",
     ["The buyer pays more than the fair value of the target's identifiable net assets.",
      "That excess, which reflects things like brand, customer relationships and expected synergies, is recorded as goodwill on the balance sheet."]),
    ("Valuation", "Why do precedent transactions usually show higher multiples than trading comps?",
     ["Precedents are prices paid to buy whole companies, so they include a control premium.",
      "Buyers may also pay up for expected synergies.",
      "Trading comps reflect the price of small, minority stakes traded on the market."]),
    ("LBO", "What makes a company a good LBO candidate?",
     ["Stable, predictable cash flow to service the debt.",
      "Low capital needs, so cash can go to paying down debt.",
      "A strong market position, and room to improve operations or grow.",
      "A reasonable entry price and a credible exit."]),
]

# ---------------- 30-day Superday prep ----------------
SUPERDAY = [
    ("Week 1: foundations", [
        ("Know the format", "A superday is several back-to-back interviews, usually 30 to 45 minutes each, mixing fit and technicals. Write down what you know about the format at the firms you are interviewing with, and ask your recruiter anything you do not know.", "List your interviews, their dates and who you might meet."),
        ("Your story in 60 seconds", "Walk me through your resume is almost always first. Cover where you started, the two or three steps that led you to banking, and why now. Keep it to about a minute.", "Write it, then say it out loud three times with a timer."),
        ("Why banking, why this firm", "Use origin, fit and proof for why banking. For why this firm, name something specific: a group, a recent deal, a conversation you had. Generic praise does not count.", "Draft one sentence of firm-specific reasons for each firm on your list."),
        ("The three statements", "Know what each statement shows and the links: net income flows to the cash flow statement and retained earnings, and the change in cash flows to the balance sheet.", "Explain the links out loud in under 60 seconds."),
        ("Walk-throughs, part 1", "Practice one-line changes: depreciation, inventory bought with cash, a new loan. Always go income statement, then cash flow, then balance sheet, and check it balances.", "Do three walk-throughs on paper with a 25% tax rate."),
        ("Walk-throughs, part 2", "Add harder ones: an asset write-down, stock-based compensation, a debt repayment. Say what is cash and what is not before you start.", "Do three more walk-throughs, then explain one to a friend."),
        ("Review and rest", "Re-read your notes from the week and mark anything you could not explain cleanly. Rest matters: you learn faster when you are not exhausted.", "Pick the two weakest topics and put them on next week's list."),
    ]),
    ("Week 2: valuation", [
        ("Enterprise value vs equity value", "Equity value belongs to shareholders. Enterprise value is the business, available to all funders. Bridge: equity value + debt + preferred + noncontrolling interests - cash.", "Work one bridge with your own numbers."),
        ("Multiples", "Match the metric to the value: EV goes with metrics before interest (EBITDA, revenue), equity value with metrics after interest (net income, so P/E).", "Explain why EV/net income is a mismatch."),
        ("Trading comps", "Pick similar companies by sector, size and growth, calculate their multiples, and apply a range to your company.", "Write the four steps of a comps analysis from memory."),
        ("Precedent transactions", "Prices paid for whole companies. They usually show higher multiples than comps because of the control premium and synergies.", "Name one recent deal in your target sector and its rough rationale."),
        ("DCF, the walk-through", "Project unlevered free cash flow, add a terminal value, discount both at WACC, sum to enterprise value, bridge to equity value per share.", "Say the walk-through in under 90 seconds."),
        ("WACC and terminal value", "WACC weights cost of equity (CAPM) and after-tax cost of debt. Terminal value: perpetuity growth or exit multiple, and cross-check one against the other.", "Write the CAPM and Gordon growth formulas from memory."),
        ("Review and rest", "Run through every valuation question you have seen this week, out loud, without notes.", "Record yourself answering three and listen back once."),
    ]),
    ("Week 3: deals", [
        ("M&A basics", "Why companies buy: growth, synergies, capabilities, scale. How they pay: cash, stock or a mix, each with trade-offs.", "List two reasons a buyer might prefer stock over cash."),
        ("Accretion and dilution", "Compare what the buyer pays for each dollar of earnings with what its own shares earn. In an all-stock deal, buying a lower P/E target with a higher P/E stock is accretive before adjustments.", "Work one accretion example with simple numbers."),
        ("LBO basics", "A sponsor buys a company with mostly debt, uses its cash flow to repay debt, and sells it later. Returns come from EBITDA growth, multiple expansion and debt paydown.", "Explain why more debt can raise returns, and why it adds risk."),
        ("Paper LBO", "Practice a simple paper LBO: entry price, debt and equity, a few years of cash flow, exit value, then the multiple of money.", "Do one paper LBO with round numbers in under 10 minutes."),
        ("A deal you can discuss", "Pick one recent deal you find interesting. Know the buyer, the target, the rough price and why it made sense. Use reliable financial press, and only facts you have checked.", "Write five bullet points on your deal."),
        ("Markets", "Know roughly where major indexes, interest rates and one sector you care about stand, and one reason why. Check figures on the day.", "Write a two-sentence market view you could say in an interview."),
        ("Review and rest", "Mix questions from all three weeks in one session, in random order.", "Answer ten mixed questions out loud."),
    ]),
    ("Week 4: performance", [
        ("Behavioral stories", "Prepare four or five stories: teamwork, conflict, leadership, failure, pressure. Use situation, tension, action, result, and keep each under two minutes.", "Write one line per story so you can recall them fast."),
        ("Questions to ask", "Ask about the person's work, the team and how analysts learn. Avoid questions the firm's website answers.", "Write three questions for each interview."),
        ("Mock interview 1", "Ask a friend to run 30 minutes: story, why banking, two technicals, one behavioral.", "Note the one answer that felt weakest and fix it today."),
        ("Mock interview 2", "Same format, different questions. Focus on short, structured answers and stopping when you are done.", "Time every answer and cut any that run past two minutes."),
        ("Fix your weak spots", "Go back to the topics you marked at the end of each week. Spend today only on those.", "Answer each weak topic out loud until it takes under two minutes."),
        ("Logistics", "Confirm times, locations or video links, what to wear and what to bring. Plan to arrive or log in early.", "Lay everything out the night before."),
    ]),
    ("Final days", [
        ("Light review", "Skim your notes and your one-line story list. Do not try to learn anything new.", "Say your story and why banking once each, then stop."),
        ("Superday", "Treat each interview as a fresh start: one tough room does not decide the day. Be warm with everyone, including recruiters and assistants.", "After each interview, write down who you met for thank-you notes."),
        ("Follow-up", "Send short, specific thank-you emails within a day where appropriate. Then take a real break.", "Send your notes and log what you were asked for next time."),
    ]),
]

# ---------------- weekly brief: issues in docs/email/issues/, oldest first; the last one is the page ----------------
BRIEF_ISSUES = [("2026-12-12-weekly-brief-01.md", "Week of 7 December 2026")]

# ---------------- recommended courses. url stays empty until the affiliate program accepts us; then the link is marked #ad ----------------
AFFILIATES = [
    dict(name="Corporate Finance Institute: Self-Study", site="https://corporatefinanceinstitute.com/pricing", url="",
         what="A yearly subscription with more than 250 courses on demand, including the financial modeling and valuation certificate (FMVA).",
         price="A yearly subscription. The provider's page shows today's price and how to stop it renewing.",
         good="You want to build models from scratch over several months, with exercises and a certificate at the end.",
         skip="Your interview is in the next few weeks. A subscription is slow help, and interviewers test what you can explain."),
]

HOW_MADE = ("With the help of AI tools, from public sources and standard finance methods. The numbers in the worked examples are recalculated by scripts. "
            "Mistakes are still possible, so check anything that matters to you.")
FAQ = [
    ("How do I get a free guide?", ["Tap the button on any free guide and enter your email. You get an email to confirm. Click the button in it and the PDF is yours.",
                                     "The page with your guide also has four short lessons. After that you get our weekly interview-prep email, and some emails mention our paid guides. Every email has an unsubscribe link."]),
    ("How do paid products reach me?", ["Checkout runs on Payhip. Right after paying you see a download page, and the same link arrives in your receipt email.",
                                         "Guides and question banks are PDFs, each in A4 and for your phone. The LBO models are Excel workbooks. The resume pack adds Word files and an Excel tracker."]),
    ("Can I get a refund?", ["Yes. Write to us within 30 days of buying and we refund you in full. You don't have to give a reason.",
                              "See the <a href=\"/refunds/\">full refund policy</a>."]),
    ("Who are the materials for?", ["University students, Master's and MBA students, and people switching into finance who are preparing for investment banking interviews. The site is written for US recruiting first. Each item shows whether it also fits the UK and Europe."]),
    ("Is sales tax or VAT included?", ["Prices are shown before tax. Payhip adds US sales tax, or VAT in the UK and EU, at checkout where it applies, and pays it to the tax authority."]),
    ("Are you connected to a bank?", ["No. Investment Banking Interviews is independent and is not affiliated with, sponsored by or endorsed by any bank or firm."]),
    ("How is the weekly brief made?", ["It is compiled each week with AI assistance from central banks, company announcements and the financial press. Every story is summarized in our own words and links to its source, and each figure is checked against the source before it goes up."]),
    ("How is the material made?", [HOW_MADE, "Found a mistake? Write to us and we correct it."]),
    ("Will this get me an offer?", ["Nothing can promise that. These materials help you prepare well. The interview is still yours to do."]),
]

# ---------------- who sells. Pietro fills in the empty ones; the launch gate stays shut until then ----------------
SELLER = dict(name="Pietro Cappellaro", country="Italy", address="Contra' Pedemuro San Biagio 25, 36100 Vicenza", vat="", phone="")

# ---------------- after a purchase, and test builds ----------------
GUARANTEE_DAYS = 30
BUNDLE_KEY = "all-access"
NOT_IN_BUNDLE = set()   # keys of products sold on their own, so the bundle does not promise them
PAIR = {"tech-400": "behavioral", "behavioral": "tech-400", "lbo": "tech-400", "resume": "behavioral"}

if os.environ.get("IB_TEST_BUY"):   # QA only: builds every page in its "on sale" state with a link that goes nowhere real
    for _p in PRODUCTS:
        _p["buy"] = f"https://payhip.com/b/TEST-{_p['key']}"


# False: the Payhip listings are still hidden, so every Buy button gives way to "tell me when it's on sale". Set to True the moment the listings are visible.
SALES_OPEN = False
for _p in PRODUCTS:
    _p["listing"] = _p["buy"]
    if not SALES_OPEN and not os.environ.get("IB_TEST_BUY"):
        _p["buy"] = ""

# Reels whose full working already sits on a free question page: (posted, the question as asked in the Reel, question slug). Newest first.
# The page people reach from the Instagram bio (/links/) lists them, so a caption can end with "The full working is in our bio."
REELS = [
    ("2026-12-24", "How much of a DCF's value comes from the first five years?", "how-much-of-a-dcf-comes-from-terminal-value"),
    ("2026-12-23", "How can a private equity firm double its money without growth?", "what-drives-returns-in-an-lbo"),
    ("2026-12-16", "A $40 bonus, booked now, paid next year. Does cash fall?", "cash-vs-accrual-accounting"),
    ("2026-12-12", "Buy the shares or the assets, both for $100M?", "asset-purchase-vs-stock-purchase"),
    ("2026-12-12", "Customers now pay in 60 days, not 30. What happens to cash?", "how-do-changes-in-working-capital-affect-free-cash-flow"),
    ("2026-12-11", "Staff paid $10M in stock. Does it cost $0 or $10M?", "stock-based-compensation-walk-through"),
    ("2026-12-11", "It lost $20M last year. What's it worth?", "how-do-you-value-a-company-with-negative-ebitda"),
    ("2026-12-08", "A $100M bond becomes $160M of stock. Who pays?", "convertible-bonds-in-diluted-share-count"),
    ("2026-12-07", "The market says $500M. Past deals say $650M. Why?", "what-is-a-control-premium"),
    ("2026-12-06", "It raises $100M. Enterprise value goes up $0. Why?", "company-issues-100-of-stock-effect-on-enterprise-value"),
    ("2026-12-05", "Sell for $600M, make 3x. What can you pay today?", "how-do-you-use-an-lbo-to-value-a-company"),
    ("2026-12-05", "Same EBITDA. One is worth $1B, the other $500M. Why?", "why-do-similar-companies-trade-at-different-multiples"),
    ("2026-12-03", "Can you value a company in 30 seconds?", "walk-me-through-a-dcf"),
]
