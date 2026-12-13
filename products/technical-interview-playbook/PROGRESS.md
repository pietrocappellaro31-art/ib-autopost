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

Next batch: Chapter 2, 2.1 to 2.50 (enterprise value and equity value, the whole chapter). Keep 2.1 (EV vs equity
value) and 2.17 (options, treasury stock method: $50, 100 shares, 10 options at $30: 104 shares, $5,200, with the $60
strike follow-up) exactly as the free sample prints them. Topics: the bridge and each item in it (cash, debt,
preferred, noncontrolling interest from 1.66, associates from 1.65, pension deficits from 1.68, leases from 1.43 and
1.62, convertibles from 1.69), which multiples go with which value, transactions that move EV vs equity value,
negative EV, RSUs and the TSM variants, diluted shares with several tranches.
Page count: 28 pages for 97 questions (Chapter 1 complete). At that density the full book runs to about 175 pages,
not the 143 the site states. Recheck at the end and correct site/content.py's LENGTH line with Pietro's yes.
