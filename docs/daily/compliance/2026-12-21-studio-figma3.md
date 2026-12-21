# Adobe-Figma V3: script, sources and implementation report (21 Dec 2026)

Editorial consolidation of V2 (Pietro's V3 brief + master prompt v9.8). Graphics only. Not posted, not queued.

## Final script (59 spoken words; the CTA is on screen only)

1. Adobe paid one billion dollars for a company it never bought.
2. In twenty twenty two, it agreed to buy Figma for twenty billion dollars.
3. But the contract included a fee, owed only under specified conditions.
4. European and UK regulators raised concerns. The companies called off the deal, and the fee came due.
5. The deal died. The payment obligation survived.

**On screen:**
- "about $20 billion", "20 × $1B", "half cash, half stock";
- "a reverse termination fee, set in the merger agreement";
- "European Commission: objections, 17 Nov 2023", "UK CMA: provisional findings, 28 Nov 2023", "concerns, not a final
  ruling";
- "mutual termination agreement, 17 Dec 2023", "$1B paid to Figma, 20 Dec 2023 (Adobe 10-K)";
- the definition: "Reverse termination fee: an agreed payment the buyer may owe if specified conditions prevent
  closing."

**Wording choices:**
- The brief's line 3, "included a reverse termination fee", was changed because the reviewer found that the spoken
  script never said the fee was conditional (the brief's §10). The term moved to the on-screen line.
- "the fee came due" rests on Section 5 of the termination agreement below. It is not a claim that walking away
  automatically triggers a fee.

## Source verification (opened for V2 on 20 Dec and V3 on 21 Dec 2026)

| Claim | Source |
|---|---|
| About $20B, half cash and half stock (proposed) | Adobe release, 15 Sep 2022; Adobe 10-K FY2023 Note 3 |
| Fee owed only under specified conditions | Adobe 8-K, 15 Sep 2022 (merger agreement summary: reverse termination fee on specified antitrust conditions) |
| EC objections 17 Nov 2023; CMA provisional findings 28 Nov 2023 (concerns, not prohibitions) | EC press release (read via a verbatim reproduction); gov.uk CMA case page |
| Mutual termination 17 Dec 2023; $1B payable within three business days, in cash by wire | Mutual termination agreement, Section 5 ("Parent shall pay to the Company, within three (3) Business Days ... One Billion Dollars ($1,000,000,000) ... the Termination Fee") |
| Paid 20 Dec 2023 | Adobe 10-K FY2023 Note 3 ("on December 20, 2023, we paid Figma a termination fee of $1 billion") |

**Not opened:** the 424B3 listed in the brief. No V3 claim depends on it.

## Implementation scorecard (evidence: the rendered files and `before_after_V2_V3.jpg`)

| Requested (V3 brief) | Status | Evidence |
|---|---|---|
| §2 Rewrite the narration first | Implemented | 77 → 59 spoken words; narration generated and timed before the animation |
| §3 A 21 to 24 s edit | **Partially** | 31.6 → **25.7 s**. A reviewed 24.35 s cut existed; speaking the fee's condition (a compliance gap the reviewer found) added 1.4 s. |
| §4 Combined opening | Implemented | Large $1B at frame 0; both companies labelled by 1.5 s; labels never clamp onto the wrong object |
| §5 Hero assets refined | **Not implemented** | Same tower and pillars. Reviewers still find them abstract. |
| §6 Twenty units restored | Implemented | The bridge counts "20 × $1B" as it builds; half cash, half stock |
| §7 Contract compressed, two labelled paths | Implemented | "PROPOSED ACQUISITION" over the bridge, "CONDITIONAL TERMINATION FEE" on the fee path, 3 s |
| §8 Obstruction on the acquisition path only | Implemented | Striped arms lower halfway across the bridge only; "concerns, not a final ruling" |
| §9 Simultaneous climax | Implemented, **small on screen** | The units slide back into Adobe as the fee crosses; the bridge light dims, the fee light rises, and a pulse marks the landing. A tracking close-up was tried and rejected: it lost Adobe and the retracting bridge. |
| §10 Conditional wording | Implemented | Spoken line 3 plus the definition |
| §12 One final composition | Implemented | 6.6 s static in V2 → one composition. Takeaway, definition and CTA together; the source line moved earlier. |
| §13 Controlled CTA variants | Implemented | Identical narration and duration (25.73 s each); bodies identical apart from one re-encode (PSNR 70 dB); only the CTA text differs |
| §15 Listening review | **Not verified** | I can measure and transcribe audio, not hear it |

## Timing, V2 → V3

| Moment | V2 | V3 |
|---|---|---|
| Total | 31.6 s | 25.7 s |
| $20B introduced | 4.5 s | 4.0 s |
| Fee mechanism | 8.0 s | 8.8 s (label at 11.5 s) |
| Payment | 23.5 s | 19.7 to 21.9 s |
| Final composition | about 6.6 s static | 4.8 s, with the CTA on screen for 2.8 s |

## Hashes

- V1 (kept): 67d153205fa5319726d3c59809641ceed676e3a79db1659c5d1ea96dda5bce9f
- V2 general (kept): 581d8e961ff03e86a84e010e8ddfceda62d1c4742b8e1186f3e2ec5ef2450d5a. The brief's 5fee9edb… does not
  match our copy (likely a re-encoded download).
- V3 general: 3d4989da8554f311a3b208c4eb4ba1ee968d05e9da73ed8e3659a6f06f71efc4
- V3 IB: a8b25805092bed6c70ed1423bbefbc7bb7ea67fdbf72281357a47773fb379415
- V3 no CTA: e93a80bcc0f91dfd9eb1af4a9e444ae6160b7c369b7bf15a553eba86c0124e6d

## Technical verification

All three: 1080x1920, 30 fps, H.264, BT.709 tags, AAC 48 kHz; −14.1 LUFS, TP −2.0 dBTP, no clipping; recogniser WER
0.000. Music "Suspense Cinematic" by Leberch (Pixabay, library class LICENSED_FOR_ALL_REQUIRED_PLATFORMS). Effects
synthesised in code.

## Independent review

Fresh subagent, frames and transcript only, on the 24.35 s cut before the last fixes:

- **Scores:** 62 creative; 59 of 90 assessed production (about 66/100).
- **Verdict:** "materially better [than V2] in pacing and ending, not in concept or visual world".

Fixed after the review:
- the spoken condition;
- the half-lowered arms with "concerns, not a final ruling";
- the duplicate $1B label on frame 0;
- the counter starting at 0;
- the caption lag on "The deal died";
- the end-card overload (the source line moved earlier).

The final 25.7 s files were not re-reviewed: **not independently verified**.

## Should Adobe-Figma be revised again?

No. The reviewer judged the remaining opportunities incremental within this execution. A real step up needs a
different, more characterful visual world, which is a new production, not a revision. Recommendation: keep V3 general
as the strongest complete film and move to the next real deal.
