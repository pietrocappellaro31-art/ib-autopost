# Creative Compliance Report: studio-mid-year (RESERVE, built 25 Dec 2026 05:49 ET run)

Evidence from the actual files only. Not queued: a reserve fills an empty slot only (reserve.md).

1. Angle chosen and why: the mid-year convention in a DCF (pillar C, accounting and corporate finance). Binary numeric opening ("$100M this year, 10% rate. PV? $90.9M or $95.3M"). Five angles scored in the docstring of build/studio/midyear.py (46/55 over IRR vs MOIC, used 14 Nov; dividend recap, too close to LBO; rule of 40; equity-method investments). Never used (topics.md).
2. Share motivation: a friend building a DCF for a case study gets the "t minus a half" rule and the terminal-value trap as one picture (a balance).
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (deep green; a one-year balance beam, a $100M stack, twelve monthly coins, a gold fulcrum whose tilt is computed from the coins' torque; then five PV bars, coral at year-end, that slide back half a year and turn gold, with coral outlines left behind). No real images, brand fonts only.
5. Opening: question and both answers on screen by 0.4 s; the stack slides to Dec 31 on "$90.9M" and back to mid-year on "$95.3M".
6. Attention timeline: 0 to 7.6 s question; 7.7 to 14 s year-end (stack lands on Dec 31, fulcrum at t = 1.0, 100 / 1.1 = $90.9M); 14.4 to 20 s the stack splits into twelve coins, the beam tips, the fulcrum slides to t = 0.5, formula exponent follows; 20.4 to 24 s $95.3M, both answers tagged YEAR-END / MID-YEAR; 24.6 to 31 s five coral year-end bars ($379M) slide back and grow gold ($398M, counted in step); 31.6 s "discount at t - 0.5", +4.9%; 37 s interview trap: Gordon growth TV at N - 0.5, exit multiple TV at N, usually; 45.2 s ask.
7. Hero frames: build/out/studio-mid-year/my_*.jpg and review sheets (not committed).
8. Signature moment: the beam tipping as the coins spread, then settling when the fulcrum reaches mid-year.
9. Duration: 49.0 s.
10. Why: the five-year beat makes the convention a valuation number; the TV beat is the interview trap.
11. Ending: one ask over a clean recap card (year-end $90.9M, mid-year $95.3M, the balanced beam).
12. Factual verification: hypothetical model. 100 / 1.1 = 90.91; 100 / 1.1^0.5 = 95.35; five years of 100 at 10%: 379.08 vs 397.58 (+4.88%); 100 / 1.1^5 = 62.09, 100 / 1.1^4.5 = 65.13. Asserted in code and re-derived by every reviewer. The TV treatment is hedged ("usually") as standard practice.
13. Asset rights: music "Inspiring Minimal" by PenguinMusic (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 a454cc9a... checked); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.2 dBTP, no clipped samples; the recogniser's transcript matches the script word for word (its WER flag is number formatting: "31st", digits).
15. Review: fresh general-purpose subagents, contact sheets (2 fps), full frames and transcript only. Rounds: 77 (safe-area gates), 74, 75 (legend colour gate), 81 (no gate). SHA-256 f1dae944eb2e48f27f85b33c298e6ac84e3e74faf269eebd9619451cb8cc3faf, on branch reserve/studio-mid-year with its cover.
16. AI disclosure: recommended ON; caption carries the narration line.

Scores: reel rubric 81/100, every hard gate passed (borderline: the "$100M" stack label ends about 2 px past x 860 at 4.8 and 11 s). Cover 81/100 (build/covers/mid_year_cover.py; cover_check mechanical gates OK).
Repetition register row added: yes.
