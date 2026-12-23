# Creative benchmark: LBO, Double Your Money V6 (archived 23 Dec 2026)

Pietro's constitution v1.0 names this film the Interview Gazette's creative reference. Reproduce its quality,
never its story or its mechanism.

- Final master: studio-lbo-double-v6.mp4, 14.1 s, SHA-256
  930f7bc545e416d806ed637cf67e21b4a906c27c13efd6174896cc17f8256cdb (re-rendered 23 Dec after the final
  synchronization fix below; earlier V6 renders are superseded).
- Source: build/studio/lbo6.py (film entry "lbo6" in build/studio/film.py). Cover: build/covers/lbo_v6_cover.py.
  Caption: build/captions/studio-lbo-double-v6.txt. The MP4 is not in main (repo rule); rebuild with
  `python3 build/studio/lbo6.py` after `source ~/voice-tools/env.sh`.
- Final fix (Pietro, constitution §1, "around 8.20 seconds"): the owners' band and the gold units now move in whole
  $1M units, so the last unit of each year turns gold on the same frame as every label (year, equity, debt, implied
  multiple, lender status, repaid count). Encoded frames 8.10 to 8.30 s checked: a whole burgundy unit is visible
  beside Year 4 / $90M / $10M / 1.8x / OWED $10M until the commit frame, where all of them change to Year 5 /
  $100M / $0 / 2.0x / PAID IN FULL / 5 x $10M REPAID together.
- Checks: 1080 x 1920, 30 fps, H.264 Rec.709, AAC stereo 48 kHz, -14.1 LUFS, true peak -2.3 dBTP, 0 clipped samples,
  narration recogniser WER 0.000; voice about 12.9 dB over the music. Music: Motivation by Atlas Audio (Pixabay,
  library rights class LICENSED_FOR_ALL_REQUIRED_PLATFORMS). Voice: Kokoro af_heart (approved). No real images.

## What made it work (reuse the method, not the content)

1. One authoritative state model drives every number, label and graphic; labels change only on a commit, and the
   graphic completes on that same frame (whole-unit steps). Verify on encoded frames either side of every commit.
2. One hero object that holds the whole idea (the 100-unit EV medallion: claims sit on the units, never in them),
   with neutral treatment before the concept splits it.
3. Causality shown in order: source of the change, the transfer, the consequence, the updated state.
4. The explanation arrives before or with the first consequence; old-state headlines are labelled (AT ENTRY).
5. A comparison at the end that uses the same scale and geometry for before and after, with labels that only claim
   a completed state once it is complete (DEBT REPAYMENT, then EXIT).
6. Repetition that progresses (years quicken, the last one is bigger), and a hook whose numbers are on screen within
   half a second.
