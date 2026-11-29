# w3-real-return (Instagram Reel, full-frame animated, interview room)

- Platform: Instagram Reel, posted automatically by publish.py on 29 Nov 2026 at 12:30 ET (slot A, Pietro 28 Nov: "two reels and one carousel per day"), with the AI label and the first comment. Not a Trial Reel.
- Concept: savings at 4% with 3% inflation and 25% tax on the interest leave you no richer: $10,000 earns $400, tax $100, you keep $300 ($10,300); prices up 3% make $10,000 of goods cost $10,300; richer by $0. The wrong answer (4% - 3% = 1%) is the rough real return before tax. Close (asked, not answered): inflation 4% (prices $10,400 against $10,300: poorer). Comment bonus: a tax-free account (10,400 against 10,300: about 1% richer). An invented example stated as such in the caption (one year, interest taxed as income at 25%); no market data, statistic, quote or real company. US-style taxation of nominal interest is the example's assumption.
- Our arithmetic: episode docstring and _check() in build/reelf_real_return.py (asserted at build time).
- Script: ours (build/reelf_real_return.py). Story and characters invented: a candidate (new trouser-suit look, cine.LOOKS modern_suit_f) and an interviewer in an invented bank's interview room.
- Voice: EMMA, synthetic (Kokoro bf_emma, Apache 2.0, speed 0.97), the 27 Nov to 4 Dec narrator (Pietro, 27 Nov). Imitates nobody. New PHONEMES entry: poorer.
- Master: one clean master, voice, room tone and effects (-16.0 LUFS, -1.8 dBTP, 0 clipped samples, DNSMOS SIG 3.67, recogniser word error 0 on every line and on the whole master).
- Music: in the file, Pietro's library: "Finance Money Trading Investment" by MondaMusic, Pixabay Content License (class LICENSED_FOR_ALL_REQUIRED_PLATFORMS), ducked under the voice (voice 2.7 dB over the music, word check 0, -14.0 LUFS, -1.8 dBTP). Credited in the caption. No Instagram track on top. The audio is never committed (public repository).
- Sound effects: synthesised in build/sfx.py (marker, paper, stamp, tap, hit, room tone).
- Visuals and fonts: ours, drawn in build/reel_film.py (interview_room) and the episode (cine.py engine). Source Serif 4, IBM Plex Sans (SIL OFL). No logos, no photos, no real person's likeness.
- Educational only; no advice, forecast or promised return.
- Disclosure: caption ends with "Narration: AI-generated voice; script is our original work."; Instagram's AI label set at publishing (realistic synthetic voiceover; recommended ON).
- Approval: automatic posting per Pietro's 16 Nov decision; format, cadence and library music per his 26 to 28 Nov decisions (docs/decisions-log.md).

Release checklist: original value PASS (after-tax real return not used before); facts PASS; rights PASS; music licensed for all platforms PASS (4b); voice EMMA (recorded window) PASS; reconstructions N/A; AI label recommended ON PASS; sponsorship N/A; title, cover, caption, hashtags accurate PASS; caption ig-human 91.8 PASS; Pietro's approval: standing (16 Nov).
