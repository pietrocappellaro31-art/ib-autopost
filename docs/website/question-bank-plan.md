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

- [x] Q1 Accounting (12): three statements links, walk-throughs (depreciation, inventory, debt raise, write-down,
      stock-based compensation, deferred revenue), working capital, cash vs accrual, goodwill
- [x] Q2 EV and equity value (12): bridge, why subtract cash, dilution (treasury stock method), which multiples
      match, effect of transactions on EV
- [x] Q3 Valuation (12): comps, precedents, control premium, which method gives the highest value, P/E vs EV/EBITDA,
      negative EBITDA companies, sum of the parts
- [ ] Q4 DCF (14): walk-through, UFCF, WACC, CAPM, beta relevering, terminal value methods, mid-year convention,
      sensitivity, discount rate effects, cash flow sign checks (the walk-through MUST use slug walk-me-through-a-dcf:
      Q3 pages already link to it via PLANNED in checks/_validate.py; remove it from PLANNED once the file exists)
- [ ] Q5 M&A (12): accretion/dilution, cash vs stock, synergies, purchase price allocation, why deals fail
- [ ] Q6 LBO (12): walk-through, returns drivers, paper LBO, debt tranches, IRR vs MOIC, dividend recap
- [ ] Q7 Fit and markets (12): walk me through your resume, why IB, why this firm, strengths and weaknesses, a
      recent deal (method, not a specific deal), market questions method
- [ ] Q8 Index page copy, category intros and internal-link check across all files

## Run log

| Run (ET) | Item | Files | Checks | Next |
|---|---|---|---|---|
| 12 Dec 21:24 | Q1 Accounting | 12 json (three statements, links, depreciation, inventory, debt raise, write-down, SBC, deferred revenue, working capital, cash vs accrual, goodwill, one statement) + 9 checks, shared checks/_bs.py, validator checks/_validate.py | 9/9 checks pass, validator clean; ig-human 69.9 (only hit: 'leverage' as the finance term, kept) | Q2 EV and equity value |
| 12 Dec 21:41 | Q2 EV and equity value | 12 json (EV vs equity value, bridge, why subtract cash, treasury stock method, convertibles, which multiples match, noncontrolling interest, equity vs book value, negative EV, stock issue / debt raise / buyback and dividend effects on EV) + 12 checks | 12/12 checks pass, validator clean (24 files); ig-human 69.2 (burstiness 48, numbers-heavy reference prose, same band as Q1) | Q3 Valuation |
| 13 Dec 01:26 | Q3 Valuation | 12 json (how to value a company, comps walk-through, choosing comps, precedents walk-through, control premium, highest method, P/E vs EV/EBITDA, negative EBITDA, sum of the parts, football field, LTM vs forward, why similar companies trade differently) + 10 checks, shared checks/_val.py | 10/10 checks pass, validator clean (36 files); ig-human 69.6 (voice 44, reference prose, same band as Q1 and Q2) | Q4 DCF |

Run notes, 13 Dec 01:26 (Pietro away, readings taken): Q3 pages use category "valuation" and guide "dcf"; comps, precedents, control premium, highest-method and football-field pages share one target (LTM EBITDA $50, net debt $100, 20 diluted shares) so they read as a set; percentiles use linear interpolation (checks/_val.py); one forward link, walk-me-through-a-dcf, added to PLANNED for Q4; no control premium "typical range" quoted, since no source was checked.

Run notes, 12 Dec (first run, Pietro away, readings taken): tax rate 25% in every walk-through; worked_example is {inputs: [str], steps: [str], result: str}; follow_ups are [{question, answer}]; checked_by is null only on pages with no numbers; related links only to existing slugs (add any forward link to PLANNED in checks/_validate.py); run `python3 content/questions/checks/_validate.py` from the repo root before every push.

Run notes, 12 Dec 21:41 (Pietro away, readings taken): Q2 pages use category "ev" and guide "dcf"; leases follow IFRS 16 vs US GAAP ASC 842 (lease liabilities in the bridge only when lease costs sit below EBITDA); convertibles show the if-converted test plus net share settlement; transaction-effect pages share one base case (equity value $1,000, debt $300, cash $100) so they read as a set. No forward links, so PLANNED stays empty.
