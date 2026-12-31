# Creative Compliance Report: studio-rate-match (31 Dec 2026 slot B, built 30 Dec 21:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: match the cash flow to the discount rate (pillar F, practical interview prep; slot B ran A on 30 Dec, so F is allowed; no LBO). Complements the same day's slot A (unlevering beta feeds the WACC). Five angles scored in the docstring of build/studio/ratematch.py (48/55 over the after-tax cost of debt, relevering for a target, the equity risk premium and terminal value share). Not in topics.md "Used" (9 Nov UFCF and 10 Nov WACC Reels taught the pieces, not the pairing).
2. Share motivation: pairing levered cash with the WACC is the classic DCF slip; the picture shows both roads meeting at $100M.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (deep teal; glass slots whose width is the rate, sand whose area is one year of cash; the people hook drawing from build/studio/hooks.py). No real images, no logos, no real building; brand fonts only.
5. Opening: the approved people hook `goldman` (Pietro, 30 Dec, docs/production/reel-hooks.md, first use): "Wanna get into Goldman Sachs? Try this one." with "Not affiliated with Goldman Sachs" on screen (42 px), then the question in one line.
6. Attention timeline: 0 to 3.4 s hook; 3.4 to 10.3 s givens card and $100M / $125M pills; 10.3 to 18 s rule (value = cash / rate), first slot grows from the base, width / sand / height legend, the pour starts on "pour"; pour to $100M lands on "a hundred million" (25.4 s) with the pill tick and $125M struck; 26.5 s "$125M is the trap", WACC formula line, second (8%) slot, pour to $125M with the hatched +$25M; 36 s third slot, "$10M + ?" then $12M after the add-back, pour to $150M EV; debt band turns sky (Debt $50M) over $100M equity; 47 s summary, mint level line at $100M across the matched slots, "$100M = $100M" on "both roads"; ask and end card.
7. Hero frames: build/out/studio-rate-match/sp_*.jpg and review sheets (not committed).
8. Signature moment: the same $10M of sand standing 25% higher in the narrower WACC slot, the excess hatched coral.
9. Duration: 56.9 s.
10. Why: the trap has a visible cause (a narrower slot for the same cash) and the payoff is a rule the viewer can repeat (levered with cost of equity, unlevered with WACC) plus the check that both roads agree.
11. Ending: one ask ("Send this to a friend with a superday coming up."), two rows ($125M: equity cash at the WACC; $100M either way, when matched), assumptions (hypothetical; no growth, no cash, debt constant; WACC at market weights 2/3 x 10% + 1/3 x 5% x 80% = 8%), "Not affiliated with Goldman Sachs."
12. Factual verification: hypothetical model asserted in code (10 / 0.10 = 100; 10 / 0.08 = 125; 50 x 5% x 0.8 = 2; 12 / 0.08 = 150; 150 - 50 = 100; WACC (100/150) x 10% + (50/150) x 4% = 8%). Standard DCF relations; the add-back UFCF = LFCF + interest x (1 - t) holds with no net borrowing (debt constant). No real company, statistic or market-practice claim; Goldman Sachs is named only in the approved hook, with the disclaimer.
13. Asset rights: music "Cinematic Piano Orchestral" by Draganov89 (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 25c6e0e3... checked after loading from the IB Music Library artifact); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py. Instagram's trending track is attached at posting by trending_audio.py on the music-free copy.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.4 LUFS, true peak -2.1 dBTP, no clipped samples, voice 10.2 dB over the music bed (measured before ducking); recogniser heard every word (0.028 film check is figure formatting; "WACC" heard as "whack" and "pour" as "poor" are now normalised in film.check); safe-area audit 0 text boxes outside x 120 to 860, y 240 to 1450 or under 36 px (film part); freezedetect (0.001, 2 s): none.
15. Review: a fresh general-purpose subagent each round, contact sheets (2 fps) and the transcript only: 79 (round 1, no gate), 81 (round 2, no gate; one borderline: the firm slot kept "$12M" over $100M after the debt lifted away), 80 (round 3, no gate; debt now stays in the slot), 80 (round 4, no gate; queued: it carries every fix).
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 80/100, every hard gate passed. Cover 82/100 (build/covers/rate_match_cover.py; cover_check mechanical gates OK). Caption ig-human PASS 78.5.
Repetition register row added: yes.
SHA-256 cb7f20c595c136e59c27b7767a004ced3f28a38998dcc14f40dd2774e6bb1658 (library-music file) and music-free copy a5e5a2ebe66de0f1b57fe9fb4b7532544de6631f19925d741837c99f9191f497 on branch reel/studio-rate-match with its cover.
