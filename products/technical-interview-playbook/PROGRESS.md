# The Technical Interview Playbook: build progress

Product studio item P2. Spec followed: the site's promise (site/content.py, slug technical-interview-playbook):
605 questions in ten chapters (97, 50, 88, 69, 61, 50, 47, 42, 40, 61), basic / intermediate / advanced, US + UK/EU.
The studio plan's older line (400 questions, six chapters) is superseded by the site spec; reading taken 12 Dec.

## How a batch is added

1. Write `questions/chNN.py` (same fields as ch01.py: id, lvl, part, q, a, walk, fu, trap, note). Original text only.
2. Write `checks/check_chNN.py`: compute every figure, assert it, assert it appears in the printed answer (`has`),
   assert every walk-through balances (`balanced`). `done()` fails on any $ or % figure left unchecked, an em dash,
   a banker claim, ids out of order or a cross-reference to a missing question.
3. `python3 products/technical-interview-playbook/checks/run_all.py` then `python3 products/technical-interview-playbook/build.py`,
   and look at the new pages as images.

## Keep consistent with the published free sample (site/static/downloads/technical-interview-playbook-free-sample.pdf)

These ids are printed in the sample and must hold the same question when written:
1.2 three statements connect (done), 1.13 depreciation +$10 (done), 2.1 EV vs equity value, 2.17 options TSM
($50, 100 shares, 10 options at $30: 104 shares, $5,200), 3.32 walk me through a DCF, 3.46 perpetuity TV ($100, 8%, 2%:
$1,700, PV about $1,157 at year 5), 3.70 WACC (60/40, 10%, 6%, 25%: 7.8%; variant 8.825%), 4.11 all-stock deal
(dilutive about 7.7%), 5.25 paper LBO (3.0x, about 24.6%), 6.6 up 20% down 20% (down 4%).
Forward references promised in print: 4.15 breakeven synergies for 4.11; 5.32 the 5.25 LBO at a 9.0x exit;
Chapter 3 unlevered free cash flow (from 1.41); Chapter 4 deferred tax liability on asset write-ups and goodwill
(from 1.35 and 1.48).

## Counter

| Batch | Run (ET) | Questions | Running total |
|---|---|---|---|
| 1 | 12 Dec 2026 21:48 | 1.1 to 1.50 | 50 / 605 |
| 2 | 13 Dec 2026 01:21 | 1.51 to 1.97 (Chapter 1 complete) | 97 / 605 |
| 3 | 13 Dec 2026 06:27 | 2.1 to 2.50 (Chapter 2 complete) | 147 / 605 |
| 4 | 13 Dec 2026 08:07 | 3.1 to 3.50 (Chapter 3, first half) | 197 / 605 |
| 5 | 13 Dec 2026 11:27 | 3.51 to 3.88 (Chapter 3 complete) | 235 / 605 |
| 6 | 13 Dec 2026 16:21 | 4.1 to 4.50 (Chapter 4, first part) | 285 / 605 |
| 7 | 13 Dec 2026 21:21 | 4.51 to 4.69 (Chapter 4 complete) and 5.1 to 5.31 (Chapter 5, first part) | 335 / 605 |
| 8 | 14 Dec 2026 02:21 | 5.32 to 5.61 (Chapter 5 complete) | 365 / 605 |

Next batch: Chapter 6, Brain teasers and mental maths, 6.1 to 6.50 (50 questions, the whole chapter). 6.6 is fixed
by the free sample (up 20% then down 20% is down 4%); check its wording against the sample PDF as check_ch05.py does
for 5.25. Suggested parts: mental arithmetic shortcuts (percentages, multiplying and dividing by 1.x, squares,
compounding and the rule of 72), percentage traps (up then down, averages of rates, weighted averages), finance
mental maths (quick PVs and annuities, IRR from MOIC, implied multiples, yields), estimation and market sizing,
probability and expected value, and classic logic puzzles, each with the method spoken aloud. Every answer worked by
a script; no puzzle copied from a provider.
Chapter 5 parts: LBO basics (5.1 to 5.6), Structuring the deal (5.7 to 5.13), Cash flow and the debt schedule
(5.14 to 5.20), Returns and paper LBOs (5.21 to 5.32; 5.25 keeps the sample wording, 5.32 is its 9.0x exit), A paper
LBO, year by year (5.33 to 5.39, one schedule function in check_ch05.py runs every case), Building the LBO model
(5.40 to 5.45), The balance sheet at closing (5.46 to 5.48), Exits (5.49 to 5.53), Fund economics (5.54 to 5.57,
one waterfall function), Take-privates, credit and distress (5.58 to 5.61). 5.59 builds on 4.67 deliberately
(same sponsor case with less debt), so the two are not duplicates.
Chapter 4 parts: Why companies buy and sell (4.1 to 4.5), The deal process (4.6 to 4.9), Accretion and dilution
(4.10 to 4.22), Synergies (4.23 to 4.28), Purchase accounting (4.29 to 4.40), Paying for the deal (4.41 to 4.50),
Tax structures (4.51 to 4.56), Building the merger model (4.57 to 4.62), Carve-outs, spin-offs and stakes (4.63 to
4.66), Private equity buyers and strategics (4.67 to 4.69).
Powers are written 1.08^5 or 3^(1/5) in the source; build.py sets both as superscripts (the brand fonts lack superscript digits).
Page count: 98 pages for 365 questions (batch 8's 30 took 8 pages). At that density the full book runs to
about 160 pages, not the 143 the site states. Recheck at the end and correct site/content.py's LENGTH line with
Pietro's yes.
