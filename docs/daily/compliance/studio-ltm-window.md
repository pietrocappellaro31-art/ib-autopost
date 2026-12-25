# Creative Compliance Report: studio-ltm-window (25 Dec 2026, slot A, QUEUED 12:30 ET)

Evidence from the actual files only. Built in the 24 Dec 13:49 ET run (18 review rounds, best 79, not queued); rebuilt as v2 in the 24 Dec 21:49 ET run (rescue of tomorrow's slot A).

1. Angle chosen and why: LTM EBITDA as a rolling twelve-month window (pillar A, trading comps), a technical tutorial for slot A. Binary numeric opening ("$110M or $130M?"). Five angles scored in the docstring of build/studio/ltmwindow.py (47/55 over unlevering beta, sources and uses, football field, if-converted).
2. Share motivation: a friend spreading comps gets the LTM formula (FY + YTD - prior YTD) as one picture they can redraw.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (navy calendar grid, five quarter bars, a gold four-quarter window that rolls, a coral dashed five-quarter trap, EBITDA chips flying into three EV / EBITDA cards, two calendar rows that snap onto the same LTM). No real images, no library clips, brand fonts only.
5. Opening: question as the first spoken words; "LTM EBITDA?" and the $110M / $130M pills on frame 0, bars rising from frame 1.
6. Attention timeline: 0 to 4.4 s question; 5 to 9 s premise (FY $100M window, new quarter $30M flash); 9.4 to 14 s "four quarters, never five" (coral five-quarter tag struck out); 14 to 19.5 s the window rolls (+30 in, -20 out, running total 100 + 30 = 130 then - 20); 19.8 s LTM = $110M commits, formula lights FY / YTD / prior YTD on the bars; 26.5 s three multiple cards, chips fly in, 10.0x / 11.0x / 8.5x on their words; 38.5 s calendarize (A's December year moves onto B's March LTM); 43 s ask with the formula and a window that rolls once onto LTM.
7. Hero frames: build/out/studio-ltm-window/lw_*.jpg and review sheets (not committed).
8. Signature moment: the window rolling forward one quarter, the old quarter dimming as -20 falls out.
9. Duration: 46.9 s.
10. Why: three beats (window, multiples, calendarize) each carry the interview answer.
11. Ending: formula card with the rolling recap, ask on screen from 43 s.
12. Factual verification: hypothetical model, no real-world figures. FY = 20 + 25 + 25 + 30 = 100; LTM = 25 + 25 + 30 + 30 = 110 = 100 + 30 - 20; five quarters 130; EV 1,100 / 110 = 10.0x, / 100 = 11.0x, / 130 = 8.46x (shown 8.5x, said "about"); B's fiscal year to March 2026 = calendar Q2 25 to Q1 26. Asserted in code; re-derived by both reviewers.
13. Asset rights: music "Motivation" by Paul Yudin (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 85f71305... checked against the library); voice Kokoro af_heart (approved); sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.4 LUFS, true peak -2.07 dBTP, no clipped samples, recogniser WER 0.000 on words, freezedetect (2.5 s) none.
15. Review: fresh general-purpose subagents, contact sheets (2 fps) and transcript only. v1 rounds 1 to 18 (24 Dec 13:49 run): best 79. v2: round 19 80 (no gate), round 20 85 (no gate). Queued file = round 20 render, SHA-256 e998dcd63090d351e748f18ca5568f8990035a484cf9983d999f855f2ec042f4.
16. AI disclosure: recommended ON (AI narration; is_ai_generated set by the publisher), caption carries the narration line.

Scores: reel rubric 85/100, every hard gate passed. Cover 83/100 (drawn from the model, build/covers/ltm_window_cover.py; cover_check mechanical gates OK).
Repetition register row added: yes.

## Polish, 25 Dec 05:49 ET run

Fresh reviewers on the queued file found the kicker running to x 990 (safe-area gate) and "calendarize" used for moving the December company onto the March year (misleading wording). Round 5 (42.3 s) fixes both: kicker "HYPOTHETICAL COMPS" inside x 860, the year-end segment cut, the running total counts in step with the frame's edges, the 5-quarter trap gets its own beat (FY frame hidden), verdict pills USE LTM / STALE / NEVER on their spoken words. Reel 83/100, no gate. Technical: -14.5 LUFS, TP -2.0 dBTP, transcript exact. Replaced on reel/studio-ltm-window, SHA-256 92af78a02a1c69c225dd1e68bfe4dc3f1480564bfa1628fdd5d1d15eb577cc9f. Caption's year-ends sentence reworded (no "calendarize").
