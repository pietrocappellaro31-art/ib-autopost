# Adobe-Figma V3.1: delivery audit, final corrections and acceptance (21 Dec 2026)

Not posted, not queued. The project closes with this file.

## 1. Delivery audit

The brief says the "latest three" files match the V3 hashes 76714766…, f1ed4dcd… and bf5f4506…. Findings:

- **No file this project produced has any of those hashes.** Searched: every MP4 under `build/out/` and the delivery
  folders. The same was true of the V1 (7ec8c285…) and V2 (5fee9edb…) hashes in earlier briefs.
- **Our exports are not the files being hashed.** They are copies transformed between our delivery and your copy,
  most likely re-encoded on download. Our own V3 hashes:
  - general 3d4989da…;
  - IB a8b25805…;
  - no CTA e93a80bc….
- **V3 was rendered once and delivered once.** No V3.1 existed before this brief, and nothing was re-exported.

Of the brief's four explanations, the evidence fits **D**: no new implementation had occurred, because none had yet
been requested. It does **not** fit A, an accidental re-submission by us. The duplicate-hash observation comes from
the receiving side.

**Advice:** compare versions by the hashes listed here, or by content (frames), not by hashes of downloaded copies.

## 2. Corrections made (V3 → V3.1), each a defect found in the encoded V3

| Finding in V3 | Correction | Evidence |
|---|---|---|
| Share line at y 1540–1660, under Instagram's caption overlay; FIGMA label inside the right-hand button column | Every label and the share line are clamped to the house safe box (x 90–910, y 220–1440) | `V3_vs_V31_frames.jpg` at 25.0 s |
| (Brief A) The paid $1B is small at resolution | A steady gold halo under the paid unit; the fee light follows it to Figma | 22.4 s and 25.0 s |
| (Brief B) Outcomes not named | Two tags at the climax, held to the end: "$20B ACQUISITION / CANCELLED" and "$1B TERMINATION FEE / PAID" (tag text is uppercase) | 22.4 s |
| (Brief D) The result did not dominate | "The payment obligation survived." is now the largest line; the definition is smaller and muted | 25.0 s |
| Two near-still stretches (detector: 1.6–4.1 s and 10.2–13.6 s) | A slow pull-back after the opening; a push toward the fee path while the condition is spoken. Both companies stay framed. Near-still runs over 0.6 s: 9 → 7, the longest 3.4 s → 1.4 s. | ffmpeg freezedetect |
| (Brief C) Cut about 1 s between 9 and 14 s | **Not implemented.** That interval is the spoken condition ("owed only under specified conditions"); there is no silent wait to remove. It now carries the fee-path push instead. | timeline: L3 8.79–13.27 s, L4 from 13.76 s |

Script, narration, sources and duration are unchanged from V3.

## 3. Publication-readiness verification

| Check | Result |
|---|---|
| Specs | 1080x1920, 30 fps, H.264, BT.709, AAC 48 kHz; all three |
| Loudness | −14.1 LUFS, TP −2.0 dBTP, no clipping |
| Narration | Recogniser WER 0.000 against the script; "2022" heard |
| Continuous motion | No still run over 1.4 s (freezedetect, noise 0.002, minimum 0.6 s) |
| Safe placement | All text inside the house box (checked on stills at 1.5, 12, 13.2, 22.4 and 25.0 s). Headline lines at the top run to x ≈ 990, above the right-hand button column. |
| Variants | Same narration; decoded audio identical sample for sample; picture identical to 20.8 s apart from one re-encode (PSNR 62.5 dB). Only the share-line text differs. **Duration:** general 25.733 s, the others 25.767 s (+1 frame from joining). |
| Duplicates | None of the three hashes matches any earlier export |
| Facts | Unchanged from V3 (source table in `2026-12-21-studio-figma3.md`): proposed vs paid kept distinct; no prohibition implied; the fee is never shown as a fine or as a deduction from paid consideration |
| Licences | Music "Suspense Cinematic" by Leberch (Pixabay; library class LICENSED_FOR_ALL_REQUIRED_PLATFORMS). Narrator Kokoro v1.0 (Apache-2.0). Graphics and effects made in code. |
| **Not completed** | Actual listening (I measure and transcribe; I cannot hear); viewing on a real phone; a fresh independent review of V3.1 |

## 4. Final caption

`build/captions/studio-figma31.txt`:
- Sources: six primary links, all opened.
- The 424B3 and the EC press release are not linked because they were not opened from their official pages.
- Linter: human score 69, no em dashes.

## 5. Acceptance

- **Preferred candidate:** V3.1 general (`studio-figma31.mp4`).
- **Controlled alternatives:** V3.1 IB and V3.1 no CTA.
- V3 is kept but superseded: it puts the share line where Instagram covers it.
- No further revisions planned. Next: Finance Through Real Deals (a profitable company running out of cash first),
  researched at primary sources before any production, with a new graphical mechanism.
