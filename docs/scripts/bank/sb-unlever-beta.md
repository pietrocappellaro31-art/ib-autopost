# Peer beta 1.5, your company has no debt: still 1.5?

- Slug for the daily run: sb-unlever-beta
- Kind: main, "Superday in 40s" (slot A or B)
- Family: DCF, cost of equity (unlevering a peer's beta)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 114 spoken words in 8 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: factory (two identical machines; one bolted to a heavy loan anchor that makes it shake harder)

## Hook (frame 0)

Spoken: "Peer beta one point five. Your company has no debt. Still one point five? No."

On screen: `Peer beta: 1.5` / `Your debt: $0` / `Still 1.5?`

Why this hook: a number, a twist and a flat "No", 15 words; hookscore 73.0 STRONG (first draft 52.2). Distinct from
the 24 Nov beta Reel (what beta does in CAPM): this is the step before, taking a peer's debt out of its beta, which
every DCF of a private company needs.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Peer beta one point five. Your company has no debt. Still one point five? No. | Peer beta: 1.5 / Your debt: $0 / Still 1.5? | Two identical machines on a factory floor; the left one (PEER) shakes on a gauge reading 1.5; the right one (YOU) sits still with a tag DEBT $0 |
| 2 | Your target is private, so you borrow a beta from a listed peer. | Private: no beta / Borrow the peer's | A worker unscrews the 1.5 gauge from the peer machine and carries it toward yours |
| 3 | But that peer is half debt, and debt makes shares swing harder. | Peer: debt = equity | He stops: the peer machine is chained to a heavy anchor labelled DEBT, the same size as its EQUITY block; the chain makes it rattle |
| 4 | Take the debt out: divide by one, plus one minus tax, times debt over equity. | Unlevered = 1.5 / [1 + (1 - tax) x D/E] | The formula is chalked on a board beside the machines, each term lighting as it's said |
| 5 | Tax at twenty five percent gives one point seven five. | 1 + 0.75 x 1 = 1.75 | 0.75 and 1 drop into the bracket; it closes on 1.75 |
| 6 | One point five over one point seven five: about point eight six. | 1.5 / 1.75 = 0.86 | The chain is cut; the gauge settles at 0.86 and is screwed onto your machine (the payoff circled) |
| 7 | Cost of equity drops from eleven and a half percent to about eight point three. | Say: safe 4%, premium 5% / 4% + 1.5 x 5% = 11.5% / 4% + 0.86 x 5% = 8.3% | Two price boards above the machines: 11.5% on the peer, 8.3% on yours |
| 8 | Your turn: your company's debt is half its equity. Relever it. Comment below, and follow for a new interview question every day. | Your D/E = 0.5 / Beta? | A smaller DEBT anchor is wheeled toward your machine; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: relever at D/E 0.5: 0.857 x [1 + 0.75 x 0.5] = 0.857 x 1.375 = about 1.18.
- Bonus comment: why does tax appear at all? Interest is tax-deductible, so the government carries part of the debt's
  risk (the (1 - tax) in the formula). At a 0% tax rate the peer unlevers to 1.5 / 2 = 0.75.

## Caption

```text
Superday in 40s #N: Your peer's beta is 1.5. Your company has no debt. Do you still use 1.5? No.

Your target is private, so it has no beta of its own. You borrow one from a listed peer.

But this peer's debt equals its equity, and debt makes its shares swing harder. So strip the debt out first:

Unlevered beta = levered beta / [1 + (1 - tax rate) x debt/equity]
= 1.5 / [1 + 0.75 x 1]
= 1.5 / 1.75, about 0.86

That's your company's beta with no debt.

Say the safe rate is 4% and the market premium is 5% (our assumptions). Cost of equity: 4% + 1.5 x 5% = 11.5% with the peer's beta, 4% + 0.86 x 5% = about 8.3% with yours. Use the wrong one and you've discounted every cash flow in the DCF at a rate that's three points too high.

Our numbers are invented companies.

Your turn: your company's debt is half its equity. Relever the beta. Tell me below.

Send this to a friend who's about to build their first DCF.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #dcf #ibinterview #finance
```

## Bonus comment

Bonus: with a 0% tax rate, what does the peer unlever to?

(Answer: 1.5 / [1 + 1 x 1] = 0.75.)

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "Levered vs. Unlevered Beta": "Unlevered Beta = Levered Beta / [1 + (1 - Tax Rate) * (Debt /
  Equity)]" and "Levered Beta = Unlevered Beta x [1 + (1 - Tax Rate) x (Debt / Equity)]"; unlevering is used for a
  private company with no public beta, then relevered at the target's own D/E. Their Company C: 0.80 / [1 + 0.65 x 0.5]
  = about 0.60. https://www.wallstreetprep.com/knowledge/beta-levered-unlevered/
- Our numbers (1.5, D/E 1.0, 25% tax, 4% safe rate, 5% premium) are invented; the 4% and 5% are assumptions said on
  screen and in the caption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-unlever-beta.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 73.0 STRONG (weakest: length); drafts "Peer beta: one point five.
Your company: no debt. Is yours one point five, or point eight six?" 52.2 OK; with "Still one point five, or point
eight six?" 55.8 OK.
