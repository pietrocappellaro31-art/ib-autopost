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
- [x] Q4 DCF (14): walk-through, UFCF, WACC, CAPM, beta relevering, terminal value methods, mid-year convention,
      sensitivity, discount rate effects, cash flow sign checks (the walk-through MUST use slug walk-me-through-a-dcf:
      Q3 pages already link to it via PLANNED in checks/_validate.py; remove it from PLANNED once the file exists)
- [x] Q5 M&A (12): accretion/dilution, cash vs stock, synergies, purchase price allocation, why deals fail
- [x] Q6 LBO (12): walk-through, returns drivers, paper LBO, debt tranches, IRR vs MOIC, dividend recap
- [x] Q7 Fit and markets (12): walk me through your resume, why IB, why this firm, strengths and weaknesses, a
      recent deal (method, not a specific deal), market questions method
- [ ] Q8 Index page copy, category intros and internal-link check across all files

## Run log

| Run (ET) | Item | Files | Checks | Next |
|---|---|---|---|---|
| 12 Dec 21:24 | Q1 Accounting | 12 json (three statements, links, depreciation, inventory, debt raise, write-down, SBC, deferred revenue, working capital, cash vs accrual, goodwill, one statement) + 9 checks, shared checks/_bs.py, validator checks/_validate.py | 9/9 checks pass, validator clean; ig-human 69.9 (only hit: 'leverage' as the finance term, kept) | Q2 EV and equity value |
| 12 Dec 21:41 | Q2 EV and equity value | 12 json (EV vs equity value, bridge, why subtract cash, treasury stock method, convertibles, which multiples match, noncontrolling interest, equity vs book value, negative EV, stock issue / debt raise / buyback and dividend effects on EV) + 12 checks | 12/12 checks pass, validator clean (24 files); ig-human 69.2 (burstiness 48, numbers-heavy reference prose, same band as Q1) | Q3 Valuation |
| 13 Dec 01:26 | Q3 Valuation | 12 json (how to value a company, comps walk-through, choosing comps, precedents walk-through, control premium, highest method, P/E vs EV/EBITDA, negative EBITDA, sum of the parts, football field, LTM vs forward, why similar companies trade differently) + 10 checks, shared checks/_val.py | 10/10 checks pass, validator clean (36 files); ig-human 69.6 (voice 44, reference prose, same band as Q1 and Q2) | Q4 DCF |
| 13 Dec 06:21 | Q4 DCF | 14 json (DCF walk-through, UFCF, levered vs unlevered, WACC, cost of equity (CAPM), unlever and relever beta, terminal value, perpetuity growth vs exit multiple, mid-year convention, sensitivity tables, discount rate up, does debt lower WACC, working capital and FCF, terminal value share) + 14 checks, shared checks/_dcf.py | 14/14 checks pass, validator clean (50 files); ig-human 70.7 (voice 43.6, reference prose, same band as Q1 to Q3) | Q5 M&A |
| 13 Dec 08:06 | Q5 M&A | 12 json (merger model walk-through, accretive or dilutive test, cash vs stock, is accretive always good, synergies, breakeven synergies, purchase price allocation, transaction fees, why mergers fail, fixed vs floating exchange ratio, asset vs stock purchase, why companies acquire) + 10 checks, shared checks/_ma.py | 10/10 checks pass, validator clean (62 files); ig-human 75.1 PASS (voice 58.2; only hit: 'synergy' as the finance term, kept) | Q6 LBO |
| 13 Dec 11:27 | Q6 LBO | 12 json (LBO model walk-through, paper LBO, returns drivers, why debt, IRR vs MOIC, IRR in your head, debt tranches, dividend recap, good LBO candidate, LBO as a valuation floor, sources and uses, strategic vs sponsor) + 11 checks, shared checks/_lbo.py | 11/11 checks pass, validator clean (74 files); ig-human 68.3 (voice 44.3, reference prose, same band as Q1 to Q4; only hit: 'leverage' as the finance term, cut where 'debt' read better) | Q7 Fit and markets |
| 13 Dec 16:21 | Q7 Fit and markets | 12 json (resume, why IB, why our firm, strengths and weaknesses, why IB and not consulting or S&T, teamwork (STAR), questions for us, a deal you followed, what is going on in the markets, pitch me a stock, rates and valuations, bond prices and rates) + 3 checks | 3/3 checks pass, validator clean (86 files); ig-human 39.5 FLAGGED, only because SPECIFICITY is 0: the fit pages carry no figures by design (any digit needs a check script), slop 100, fingerprint 100, voice 67.5, burstiness 62 | Q8 Index page copy and link check |

Run notes, 13 Dec 01:26 (Pietro away, readings taken): Q3 pages use category "valuation" and guide "dcf"; comps, precedents, control premium, highest-method and football-field pages share one target (LTM EBITDA $50, net debt $100, 20 diluted shares) so they read as a set; percentiles use linear interpolation (checks/_val.py); one forward link, walk-me-through-a-dcf, added to PLANNED for Q4; no control premium "typical range" quoted, since no source was checked.

Run notes, 12 Dec (first run, Pietro away, readings taken): tax rate 25% in every walk-through; worked_example is {inputs: [str], steps: [str], result: str}; follow_ups are [{question, answer}]; checked_by is null only on pages with no numbers; related links only to existing slugs (add any forward link to PLANNED in checks/_validate.py); run `python3 content/questions/checks/_validate.py` from the repo root before every push.

Run notes, 12 Dec 21:41 (Pietro away, readings taken): Q2 pages use category "ev" and guide "dcf"; leases follow IFRS 16 vs US GAAP ASC 842 (lease liabilities in the bridge only when lease costs sit below EBITDA); convertibles show the if-converted test plus net share settlement; transaction-effect pages share one base case (equity value $1,000, debt $300, cash $100) so they read as a set. No forward links, so PLANNED stays empty.

Run notes, 13 Dec 06:21 (Pietro away, readings taken): Q4 pages use category "dcf" and guide "dcf"; walk-through, terminal value, mid-year, sensitivity, discount-rate and terminal-share pages share one base case (checks/_dcf.py: EBIT $40 to $56, UFCF $26 to $38, WACC 10%, growth 3%, exit 8.0x, net debt $100, 20 shares, $18.32 a share) so they read as a set; the equity risk premium is shown as an assumption, never as a market figure; beta relevering uses the zero-debt-beta formula, with the alternative named; mid-year page says how the terminal value is treated under each method rather than prescribing one; walk-me-through-a-dcf now exists, so PLANNED in checks/_validate.py is empty.

Run notes, 13 Dec 08:06 (Pietro away, readings taken): Q5 pages use category "ma"; guide "statements" for purchase price allocation, fees and asset vs stock purchase, "dcf" for the rest; merger-model pages share one base case (checks/_ma.py: buyer 100 shares at $50, net income $250; target 20 shares at $20, net income $40, the same target as what-is-a-control-premium, bought at $26 for $520; debt 6%, cash 4%, tax 25%) so they read as a set; the accretion test is stated as target earnings yield against the after-tax cost of funding, and the check proves it matches the full model; no merger failure rate or typical premium is quoted, since no source was checked; US tax points (Section 197, 338(h)(10), 336(e), tax-free reorganization) are named without rates beyond the 25% model rate, and the UK note is limited to 0.5% stamp duty on shares. No forward links, so PLANNED stays empty.

Run notes, 13 Dec 11:27 (Pietro away, readings taken): Q6 pages use category "lbo" and guide "dcf"; every LBO page shares one base case (checks/_lbo.py: private company, EBITDA $50 bought at 10.0x for $500 cash-free and debt-free, debt 5.0x at 8%, equity $250, EBITDA $54 to $70 over 5 years, D&A = capex $10, tax 25%, exit 10.0x, so exit equity $570, 2.28x, 17.9%) so they read as a set; the paper-LBO convention (interest on the entry debt every year) is stated on the pages, and the full-schedule figure (2.33x, 18.5%) is shown on the walk-through; debt tranche rates and the $10 of fees are labelled illustrative, never market figures; the strategic page compares the sponsor's 20% ceiling ($479) with an illustrative strategic buyer valuing $8 of savings at 10.0x; tax points limited to naming Section 163(j) and the European interest caps without rates, and US GAAP fee treatment (financing fees netted against debt, advisory fees expensed); 'what-makes-a-good-lbo-candidate' has no numbers, so checked_by is null. No forward links, so PLANNED stays empty.

Run notes, 13 Dec 16:21 (Pietro away, readings taken): lock was a stale 11:41 ET entry, taken over. Q7 pages use category "fit" for the seven behavioural pages and "markets" for the deal, market, stock pitch, rates and bond pages; guide "why" for fit, market-summary and stock-pitch pages, "dcf" for the three numeric pages. Fit pages answer with a structure plus a worked example of a fictional candidate (labelled "an example candidate", no digits, so checked_by is null); no salaries, hours, acceptance rates or firm-specific facts quoted; the deal page uses a labelled hypothetical deal, never a real one; market pages tell the reader to check live levels on the day instead of quoting any; the rates page reuses the Q4 DCF and Q6 LBO base cases (WACC 10% to 11%: $18.32 to $15.32; LBO debt 8% to 10%: IRR 17.9% to 17.1%); UK notes: CV, spring weeks and insight programmes, assessment centres, commercial awareness. No forward links, so PLANNED stays empty.
