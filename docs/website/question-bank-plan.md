# Question bank for the website (Pietro, 12 Dec 2026)

Scheduled task "Question bank writer" (hourly). It writes the content of the /questions/ pages (website backlog item
W6) as data; the "Website agency" task renders them. Goal: search traffic from students typing interview questions
into Google, each page ending on the free-guide signup.

One JSON file per question in content/questions/<slug>.json:
{"slug", "category" (accounting | ev | valuation | dcf | ma | lbo | fit | markets), "question", "short_answer" (2 to 3
sentences, the answer to say in the room), "full_answer" (list of paragraphs), "worked_example" (optional: inputs,
steps, result), "follow_ups" (2 to 4 related questions with one-line answers), "mistakes" (1 to 3 common errors),
"related" (slugs), "guide" (dcf | statements | why), "checked_by" (path of the script that verifies the numbers, or
null when there are none), "seo_title" (under 60 characters), "meta_description" (under 155 characters)}

Rules: original wording only (never copied or paraphrased from BIWS, WSP, CFI, M&I or any guide); every number
worked and checked by content/questions/checks/<slug>.py, which must run clean; no invented statistics; no em dashes;
never present Pietro as a banker; US recruiting first, note UK/EU differences where they matter.

## Backlog (first open item is the next run's job; about 12 questions per run)

- [ ] Q1 Accounting (12): three statements links, walk-throughs (depreciation, inventory, debt raise, write-down,
      stock-based compensation, deferred revenue), working capital, cash vs accrual, goodwill
- [ ] Q2 EV and equity value (12): bridge, why subtract cash, dilution (treasury stock method), which multiples
      match, effect of transactions on EV
- [ ] Q3 Valuation (12): comps, precedents, control premium, which method gives the highest value, P/E vs EV/EBITDA,
      negative EBITDA companies, sum of the parts
- [ ] Q4 DCF (14): walk-through, UFCF, WACC, CAPM, beta relevering, terminal value methods, mid-year convention,
      sensitivity, discount rate effects, cash flow sign checks
- [ ] Q5 M&A (12): accretion/dilution, cash vs stock, synergies, purchase price allocation, why deals fail
- [ ] Q6 LBO (12): walk-through, returns drivers, paper LBO, debt tranches, IRR vs MOIC, dividend recap
- [ ] Q7 Fit and markets (12): walk me through your resume, why IB, why this firm, strengths and weaknesses, a
      recent deal (method, not a specific deal), market questions method
- [ ] Q8 Index page copy, category intros and internal-link check across all files

## Run log

| Run (ET) | Item | Files | Checks | Next |
|---|---|---|---|---|
