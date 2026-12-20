# Adobe-Figma V2: verification and accountability report (20 Dec 2026)

Pietro's brief "Adobe-Figma reverse break fee V2" plus master prompt v9.6. Graphics only. Not posted, not queued.

## Deliverables (rendered files)

| # | Requested | File | SHA-256 (first 16) |
|---|---|---|---|
| 1 | Transaction-structure style frames | `style_frames.jpg` (8 renders from `build/studio/deal.html`) | n/a |
| 2 | Three opening tests | `opening_tests_A_B_C.mp4` (A payment unit macro / B two companies + payment / C agreement separates) | 5dabc503845cea85 |
| 3 | Contractual signature test, two treatments | `signature_tests_A_B.mp4` (A bridge collapses, conduit pays / B agreement plate splits) | bc231b203da6e239 |
| 4 | V2, general-audience CTA | `studio-figma2.mp4`, 31.6 s | 581d8e961ff03e86 |
| 5 | IB CTA variant | `studio-figma2-ib.mp4`, 32.3 s | 7ded643257b59fbb |
| 6 | No-CTA variant | `studio-figma2-nocta.mp4`, 29.0 s | dacc139efe62bdf9 |
| 7 | Verification report | this file + `before_after_V1_V2.jpg` | n/a |

**Preserved V1:** `studio-breakfee.mp4`, SHA-256 `67d153205fa5319726d3c59809641ceed676e3a79db1659c5d1ea96dda5bce9f`.
The brief lists `7ec8c285…`, which does not match our copy of the delivered file. The delivered copy may have been
re-encoded on download.

**Variants:** 5 and 6 reuse 4's frames up to the principle line (0 to 26.0 s). They were measured at PSNR 68 dB
against the main film: identical apart from one re-encode. Only the ending differs.

## Choices made on the rendered tests

- **Opening: B.** Two identifiable parties and a payment with no bridge between them. Then, after review 1, it was
  refined to open on the $1B already landed at Figma, large in frame.
  - A (macro) loses the two parties.
  - C (contract) loses Figma off-frame and reads as a document.
- **Signature: A.** The ghost bridge (proposed $20B) collapses; the separate conduit then pays $1B.
  - It is one continuous cause and effect.
  - B (plate splits) was weaker: the fee plate slides into empty space.

## Requested improvement → actual modification (before/after frames in `before_after_V1_V2.jpg`)

- **Beige single surface → a navy stage with distinct states:**
  - Adobe: a machined tower.
  - Figma: an ivory cluster with its own ownership keystone, which never moves.
  - Proposed consideration: a translucent two-lane bridge of 20 x $1B (cash lane, stock lane), drawn from one data
    model (`DATA` in `dealv2.py`).
  - Regulatory review: amber gates whose barriers lower (EC, UK CMA). Not a prohibition.
  - Condition: an antitrust-approval gate wired to the fee's clasp.
  - Actual payment: one solid gold $1B unit that crosses only after the wire snaps.
- **Contract participates:** on "if antitrust approval failed" a wire draws from the locked $1B to the approval gate.
  On "the promise survived" the wire snaps and the clasp opens.
- **Deal dies as an event:** the 20 segments fall and fade (a crack, then a falling sound); the music cuts out for the
  interruption.
- **Magnitude:** "5% of the price. 0% of the company.", with "$1B fee ÷ about $20B announced".
- **Definition corrected:** "Reverse break fee: the buyer pays if the deal fails under agreed conditions." The
  insurance wording is retired.
- **Typography:**
  - The narration is the caption; there is no competing subtitle box.
  - Each text beat fades out before the next starts (no overlap).
  - The CTA is shown whole at once.
- **CTA variants:**
  - A: "Send this to someone who thinks failed deals cost nothing."
  - B: "Send this to someone preparing for an IB interview." (spoken as "investment banking").
  - C: none (an explicit `REEL_NO_ASK=1` opt-out added to the narration guard).
- **Sound:**
  - The clasp locks on "owe".
  - The approval lamps glow.
  - A crack and the music cut when the deal dies, then a shard and the unlock on "promise".
  - The slide and a warm bloom on the payment.
  - Effects are synthesised in code; music is "Suspense Cinematic" by Leberch (Pixabay). **Not verified by listening:**
    I can measure and transcribe audio but cannot hear it.

## Source ledger (opened 20 Dec 2026)

| Claim (final wording) | Source | Date | On screen |
|---|---|---|---|
| Proposed acquisition: about $20 billion, half cash, half stock | Adobe release 15 Sep 2022; Adobe 10-K FY2023 Note 3 ("approximately half cash and half stock") | 15 Sep 2022 | Ghost two-lane bridge, 20 units |
| $1B reverse termination fee in cash if antitrust conditions fail (outside date / antitrust restraint) | Adobe 8-K, 15 Sep 2022 (merger agreement summary) | 15 Sep 2022 | Wire from fee to approval gate; "set in the merger agreement" |
| EC Statement of Objections | EC press release, Brussels 17 Nov 2023 (read via a verbatim reproduction; ec.europa.eu itself not opened) | 17 Nov 2023 | "EUROPEAN COMMISSION · objections, 17 Nov 2023" |
| CMA provisional competition concerns | gov.uk CMA case page | 28 Nov 2023 | "UK CMA · provisional findings, 28 Nov 2023" |
| Mutual termination agreement | Adobe 8-K, 18 Dec 2023; 10-K Note 3 | 17 Dec 2023 | "mutual termination agreement, 17 Dec 2023" |
| Public announcement; "no clear path" to EC and CMA approvals | Adobe and Figma release | 18 Dec 2023 | Narration "walked away" |
| Adobe paid Figma the $1B fee | Adobe 10-K FY2023 Note 3: "on December 20, 2023, we paid Figma a termination fee of $1 billion" (subsequent event; recorded in Q1 FY2024 opex) | 20 Dec 2023 | "paid 20 Dec 2023 · Adobe 10-K, fiscal 2023" |
| 5% | Arithmetic: 1 / 20, labelled "about $20B announced" | n/a | Full-size line |

**Not opened:** the 424B3 and Figma's 2025 10-K listed in the brief. No claim depends on them. No quotation marks are
used on screen.

## Technical verification

| Variant | Loudness | True peak | Recogniser |
|---|---|---|---|
| Main | −14.2 LUFS | −2.0 dBTP | WER 0.000 |
| IB | −14.2 LUFS | −1.8 dBTP | WER 0.000 |
| No CTA | −14.1 LUFS | −1.8 dBTP | WER 0.000 |

All three: 1080x1920, 30 fps, H.264, BT.709 tags, AAC 48 kHz, no clipping.

## Independent reviews (fresh subagents, frames and transcript only)

- **Review 1 (first V2):** 55 creative / 53 of 90 assessed production (about 59/100). Verdict: cleaner but not better
  than V1. Problems:
  - a static 7 s close-up;
  - a payoff that repeats the opening;
  - scale lost.
- **One corrective pass:**
  - the approval-gate wire;
  - falling segments;
  - the brick landed in the opening;
  - full-size 5%/0% line;
  - larger labels.
- **Review 2 (corrected V2):** **65 creative / 55 of 90 assessed production (about 61/100)**; sound design unassessed.
  "Materially better: yes, moderately" than V1. Rejection conditions: only "ending disproportionately long" (mild).
- **For reference, V1's last review:** 68 / about 63 by a different reviewer. On scores the two versions are level; the
  improvement is in structure and accuracy, not yet in the numbers.

## Outstanding limitations (review 2)

- The first frame relies on the words.
- A label collision ("paid by Adobe" against "FIGMA") at 1 to 4 s.
- "proposed, not paid" is on screen too briefly.
- 10.5 to 15.5 s still holds one angle.
- The regulator labels are small.
- Headlines sit over the tower at 8.5, 16, 22 and 23.5 s.
- The 5%/0% line deserves to be the end card.
- The principle line repeats "the promise survived", and the static ending runs about 6.5 s.
- The company tokens are generic primitives.
- Duration: 31.6 s, not 20 to 24 s. At the house narrator's pace the script needs about 26 s of speech. Reaching
  24 s means cutting the principle line (review 2's first fix).

## Proposed caption (sources in full)

Adobe paid $1 billion for a company it never bought. The deal died; the contract's reverse termination fee survived.
Send this to someone who thinks failed deals cost nothing.

Sources:
- https://news.adobe.com/news/news-details/2022/adobe-to-acquire-figma
- https://www.sec.gov/Archives/edgar/data/796343/000114036122033413/ny20005310x2_8k.htm
- https://www.gov.uk/cma-cases/adobe-slash-figma-merger-inquiry
- https://www.sec.gov/Archives/edgar/data/796343/000079634323000254/adbe-20231217.htm
- https://news.adobe.com/news/news-details/2023/adobe-and-figma-mutually-agree-to-terminate-merger-agreement
- https://www.sec.gov/Archives/edgar/data/796343/000079634324000006/adbe-20231201.htm

Music: Suspense Cinematic by Leberch (Pixabay). Narration: AI-generated voice; script is our original work.
