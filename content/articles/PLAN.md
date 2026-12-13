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
- [ ] A3 How to answer "walk me through a DCF"
- [ ] A4 Enterprise value vs equity value, explained with numbers
- [ ] A5 How to answer "why investment banking?" (with a worksheet)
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

Run notes, 12 Dec: links use site paths /questions/<slug>/ and /guides/<dcf|three-statements|why-ib>/; each article's check script also verifies front matter lengths, the 1,200 to 2,000 word count (body minus URLs), no em/en dashes and 3 to 5 FAQs. Front matter adds slug and checked_by.
