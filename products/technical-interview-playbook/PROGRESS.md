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

Next batch: Chapter 3, 3.51 to 3.88 (38 questions; finishes Chapter 3). Written so far: parts The valuation methods
(3.1 to 3.9), Trading comparables (3.10 to 3.22), Precedent transactions (3.23 to 3.27), Unlevered free cash flow
(3.28 to 3.31), The DCF, step by step (3.32 to 3.42), Terminal value (3.43 to 3.50). Fixed by the free sample in the
next batch: 3.70 WACC (60/40, 10%, 6%, 25%: 7.8%; variant 70/30, 11%, 5%: 8.825%). Suggested parts for 3.51 to 3.88:
WACC and its inputs (cost of equity and CAPM, beta levering and unlevering, risk-free rate and equity risk premium,
cost of debt, target vs current weights; 3.70 sits here), more DCF judgement (changes to inputs and what they do to
value, DCF for a private company, currency and country risk), and a closing part on putting the valuation together.
Promised by batch 4: 3.33 says WACC and its inputs are covered later in this chapter; 3.42 mentions APV.
Powers are written 1.08^5 in the source; build.py sets them as superscripts (the brand fonts lack superscript digits).
Page count: 53 pages for 197 questions (Chapter 3's first 50 took 13 pages). At that density the full book runs to
about 165 pages, not the 143 the site states. Recheck at the end and correct site/content.py's LENGTH line with
Pietro's yes.
