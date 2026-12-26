# Creative Compliance Report: studio-dilution-rounds (26 Dec 2026 slot B, built 25 Dec 21:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: dilution across funding rounds compounds (pillar E, venture capital; slot B's previous pillar was A; complement to slot A's gross vs net the same day: what investors keep after fees, then what a founder keeps after rounds). Binary numeric opening ("You own 50%. 2 rounds each sell 20%. You end with? 30% / 32%"). Five angles scored in the docstring of build/studio/dilution.py (47/55 over hurdle and catch-up 36, down round 37; IRR vs MOIC and pre/post-money rejected as used inside 60 days).
2. Share motivation: VC and startup interviews ask "you own X, after two rounds what's left?"; 30% is the common slip.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (deep violet; a SHARE TOWER of 1M-share bricks inside a fixed 100% bracket: new rounds land on top and the tower grows past the old 100% line, then it is squeezed back into the frame and every band thins; ghost outlines for 50 / 40 / 32 and a dashed 25.6% for a third round).
5. Opening: question and both answers on screen from frame 0 (pills in by 0.4 s); the 16 bricks cascade in during the first second, a light sweep runs up the tower during the question.
6. Attention timeline: 0 to 7.3 s question; 7.7 to 14.8 s "16M shares, 8M are yours" (the 8 gold bricks counted), round 1 issues 4M (counter 16M to 20M in step with each landing); 15.2 to 20.4 s squeeze, 8 of 20 = 40%; 20.9 to 24.7 s round 2 issues 5M, squeeze, 8 of 25 = 32%; 26.3 to 33 s why not 30%: "Adding: 50 - 10 - 10 = 30%" struck through, "Real: 50 - 10 - 8 = 32%", the 8-point slice under "was 40%"; 33.9 to 38.8 s multiply, don't add: 50% x 0.8 x 0.8 = 32% with 50/40/32 ghost lines; 39.3 to 44 s third round: 32% x 0.8 = 25.6%; 44.9 s one ask.
7. Hero frames: build/out/studio-dilution-rounds/dl_*.jpg and review sheets (not committed).
8. Signature moment: the tower growing past its 100% line and being squeezed back, so the founder's 8M bricks visibly thin while their count never changes.
9. Duration: 48.7 s.
10. Why: ownership is shown only when the tower sits in its 100% frame (the completed state); during growth the bands show share counts, so no percentage is ever claimed for an unfinished state.
11. Ending: one ask over the final tower, "50% to 32%, not 30%", footnote "Hypothetical; no option pool."
12. Factual verification: hypothetical model, asserted in code: 16M shares, 8M yours (50%); round 1 issues 4M (4 / 20 = 20%), you 8 / 20 = 40%; round 2 issues 5M (5 / 25 = 20%), you 8 / 25 = 32%, round 1 4 / 25 = 16%, others 32%; 0.5 x 0.8 x 0.8 = 0.32; trap 0.5 x (1 - 0.2 - 0.2) = 0.30; third round 0.32 x 0.8 = 0.256. Re-derived by every reviewer. No real-world figures, so no sources needed.
13. Asset rights: music "Epic Motivation" by NastelBom (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 a0afe305... checked after joining the two parts from the IB Music Library artifact); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.2 dBTP, 0 clipped samples, voice about 12 dB over the music bed; recogniser transcript matches the script word for word (numbers excluded); freezedetect: no hold of 1.9 s or more; programmatic safe-area audit of every text box at 4 fps (python3 build/studio/dilution.py --audit): all inside x 120 to 860, y 240 to 1450.
15. Review: fresh general-purpose subagents, contact sheets (2 fps) and transcript only. Rounds: 80 (no gate; borderline "over 100%" label, CTA footnote crowding) -> round 2 not reviewed -> 76 (no gate; stale 100% marker, the 10 never shown, static stretches) -> 81 (no gate). Queued: round 4, SHA-256 652ef5ab9a8955b33dc46bbe57ad4e5a9a502cd31b111c1d00a46a88d3491417.
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 81/100, every hard gate passed. Cover 82/100 (build/covers/dilution_cover.py; cover_check mechanical gates OK; headline readable at 120 px).
Repetition register row added: yes.
