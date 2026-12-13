# Guide articles for Google

Job "Article writer". LOCK: content/articles/LOCK. Folder: content/articles/ ONLY. Skills: humanizer, ig-human.

Long-form, original guides that rank for what students search, each ending on the free-guide signup. One Markdown file
per article: content/articles/<slug>.md with front matter (title under 60 characters, description under 155, category,
guide: dcf | statements | why, updated date) and 1,200 to 2,000 words: a short answer up top, sections with H2s, worked
examples (numbers checked by content/articles/checks/<slug>.py), a checklist, FAQs (3 to 5), links to related questions
in content/questions/ where they exist. The website job renders them under /guides/articles/.

## Backlog
- [x] A1 How to prepare for an investment banking superday
- [x] A2 Investment banking interview questions: the complete map (technical and fit, how to study them)
- [x] A3 How to answer "walk me through a DCF"
- [x] A4 Enterprise value vs equity value, explained with numbers
- [x] A5 How to answer "why investment banking?" (with a worksheet)
- [ ] A6 The three financial statements for interviews
- [ ] A7 Accretion and dilution in 10 minutes
- [ ] A8 The paper LBO: a step-by-step method
- [ ] A9 Networking for investment banking: emails that get replies
- [ ] A10 The investment banking recruiting timeline (US), with dates only from official pages or stated as typical
- [ ] A11 How to answer "walk me through your resume"
- [ ] A12 Behavioral questions in banking interviews: the STAR method done well

## Run log
| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 12 Dec 21:41 | A1 Superday | investment-banking-superday.md (1,984 words: short answer, 10 H2s, 3 worked examples: prep-hours split, chained depreciation + $100 debt walk-through that balances, words-per-minute timing; checklist, 5 FAQs, 6 question-page links, ends on the three-statements guide signup; 4 sources opened in the run: Duke, Yale SOM, Cambridge, Lafayette) + checks/investment-banking-superday.py | check passes (numbers, title 49, description 149, word count, no dashes, FAQ count); ig-human 76.5 PASS | A2 Interview questions map |
| 13 Dec 01:22 | A2 Interview questions map | investment-banking-interview-questions.md (1,940 words: short answer, 10 H2s, the four question types from Yale SOM, UVA and Cambridge, a map table, five technical areas with 10 question-page links, 2 worked examples: treasury stock method to EV/EBITDA 12.0x and P/E 20.0x, and a 28-day spaced plan from CMU's 10 to 20% gap rule (3 to 5 days, 6 to 10 passes, 12 to 20 questions a day); checklist, 4 FAQs, ends on the DCF guide signup; 5 sources opened in the run: Yale SOM, UVA, Cambridge, Rochester, CMU) + checks/investment-banking-interview-questions.py | check passes (numbers, every /questions/ link exists, title 52, description 149, word count, no dashes, FAQ count); ig-human 76.4 PASS; humanizer density pass | A3 Walk me through a DCF |
| 13 Dec 06:27 | A3 Walk me through a DCF | walk-me-through-a-dcf.md (1,894 words: short answer, a 151-word spoken answer, 12 H2s, each step explained (unlevered FCF from EBIT, WACC from CAPM on market weights, both terminal value methods with Damodaran's growth cap and exit-multiple caution, the EV bridge), a full 5-year worked DCF (UFCF 120 to 180, WACC 9.0% from illustrative inputs, TV $2,838m, EV $2,418m, TV 76% of EV, $38.36 a share, implied exit 8.4x), a 3x3 WACC/growth sensitivity table, 5 follow-ups, checklist, 4 FAQs, 9 question-page links, ends on the DCF guide signup; 4 sources opened in the run: UVA, Yale SOM, Damodaran terminal value, Damodaran cash flow notes) + checks/walk-me-through-a-dcf.py | check passes (every number and table cell, spoken-answer length and timing, every /questions/ link exists, title 52, description 144, word count, no dashes, FAQ count); ig-human 78.3 PASS; humanizer density pass | A4 EV vs equity value (note: the 01:39 ET run took the lock and left nothing; its lock was stale by this run) |
| 13 Dec 11:23 | A4 EV vs equity value | enterprise-value-vs-equity-value.md (1,932 words: short answer with Yale SOM's definitions and its $140M example, the house analogy, FINRA's market cap definition, a treasury stock method worked example (105m diluted shares, equity value $2,100m), a six-line bridge table to EV $2,850m with Damodaran's operating vs non-operating split, EV/EBITDA 9.5x and P/E 20.0x, what goes wrong without NCI (9.0x) or the stake (9.7x), a two-company table (same EV/EBITDA 10.0x, P/E 16.7x vs 14.3x), a five-move table (four financing moves leave EV at $2,850m, an acquisition takes it to $3,050m), traps (debt definition and leases, contingent liability $20m, negative EV, book vs market, what a buyer pays), an 82-word spoken answer, checklist, 4 FAQs, 16 question-page links, ends on the DCF guide signup; 4 sources opened in the run: Yale SOM, FINRA, Damodaran multiple calculation, Damodaran session 11) + checks/enterprise-value-vs-equity-value.py | check passes (every number and table row, spoken-answer length, every /questions/ link exists, title 56, description 151, word count, no dashes, FAQ count); all article checks pass; ig-human 73.0 PASS; humanizer density pass | A5 Why investment banking (with a worksheet) |
| 13 Dec 11:43 | A5 Why investment banking | why-investment-banking.md (1,949 words: short answer, 9 H2s, UVA's four interview questions as the frame, the CFA Institute's description of the job, the origin/fit/proof structure set against Rady's (Leland) spark/skills/alignment and 60 to 90 s, worked example 1: a one-minute word budget at 150 words a minute (16/24/20 s = 40/60/50 words) and a trim from 270 words in 1:48 to 188 words at 75 s (cut 82, about 30%), worked example 2: an original weak answer (75 words) and rewrite (144 words) for a fictional biology student, a four-test scorecard (1 of 8 vs 7 of 8), six follow-ups (targetjobs on why this firm, CSUN on the hours), mistakes, a worksheet with word budgets (40/60/40/10) and a timing log, checklist, 4 FAQs, 5 question-page links, ends on the why-IB guide signup; 6 sources opened in the run: UVA economics, Yale SOM (Leland), UCSD Rady (Leland), CSUN (Aced), targetjobs, CFA Institute) + checks/why-investment-banking.py | check passes (budget and worksheet tables, trim arithmetic, both answers' word counts, scorecard sums, six follow-ups, every /questions/ link exists, title 58, description 141, word count, no dashes, FAQ count); all five article checks pass; ig-human 74.3 PASS (burstiness 56.4 is the weakest check); humanizer kill-list scan clean | A6 The three financial statements |

Run notes, 12 Dec: links use site paths /questions/<slug>/ and /guides/<dcf|three-statements|why-ib>/; each article's check script also verifies front matter lengths, the 1,200 to 2,000 word count (body minus URLs), no em/en dashes and 3 to 5 FAQs. Front matter adds slug and checked_by.

Run notes, 13 Dec: titles that contain double quotes use single-quoted YAML (title: 'How to Answer "Walk Me Through a DCF" (With Numbers)'); the renderer should parse front matter as YAML, not with a double-quote regex.
