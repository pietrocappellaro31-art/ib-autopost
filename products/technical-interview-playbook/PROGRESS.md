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

Next batch: Chapter 4, 4.51 to 4.69 (19 questions, Chapter 4 complete). Chapter 4 parts so far: Why companies buy
and sell (4.1 to 4.5), The deal process (4.6 to 4.9), Accretion and dilution (4.10 to 4.22; 4.11 keeps the sample
wording, 4.15 the promised breakeven synergies), Synergies (4.23 to 4.28), Purchase accounting (4.29 to 4.40; 4.31 is
the deferred tax liability on write-ups promised by 1.35 and 1.48), Paying for the deal (4.41 to 4.50).
Suggested for 4.51 to 4.69: tax structures (stock vs asset deals, 338(h)(10) and 336(e), goodwill tax deduction,
NOL limits after a deal, UK share vs asset sales and SDLT/stamp duty notes), building the merger model step by step
(pro forma share count, interest, fees, synergies, the full accretion test on two years), contribution analysis and
exchange ratio negotiation in a merger of equals, spin-offs and carve-outs (stranded costs, TSAs), minority stakes
and joint ventures, and M&A for private equity buyers vs strategics. 4.31 already says an asset deal steps up tax
basis; the tax part should give the worked numbers.
Fixed by the free sample in Chapter 5: 5.25 paper LBO (3.0x, about 24.6%) and its promised follow-up 5.32 (the same LBO
at a 9.0x exit).
Powers are written 1.08^5 in the source; build.py sets them as superscripts (the brand fonts lack superscript digits).
Page count: 77 pages for 285 questions (Chapter 4's first 50 took 14 pages). At that density the full book runs to
about 160 pages, not the 143 the site states. Recheck at the end and correct site/content.py's LENGTH line with
Pietro's yes.
