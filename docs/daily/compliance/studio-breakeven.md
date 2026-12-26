# Creative Compliance Report: studio-breakeven (RESERVE, built 26 Dec 2026 05:49 ET run)

Evidence from the actual files only. Not queued: a reserve fills an empty slot only (reserve.md).

1. Angle chosen and why: breakeven units in a consulting case (pillar D, consulting; the reserve held only pillar C). Binary numeric opening ("Fixed costs $600k, price $50, variable cost $30. Breakeven units? 12,000 or 30,000"). Five angles scored in the docstring of build/studio/breakeven.py (47/55 over market sizing, price/volume (used 29 Nov), payback vs NPV, customer lifetime value). Never used (topics.md; operating leverage 17 Nov is a different lesson).
2. Share motivation: case interviews ask for breakeven and the price-division slip is the common one; a friend with a superday gets the rule as one picture.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (espresso and copper; a coin splitter cutting each $50 coin into a $30 coral shard that leaves as variable cost and a $20 mint chip that slots into a 30-slot fixed-cost roll of $20k slots; for the $60 case the roll re-slots into 20 slots of $30k). No real images, brand fonts only.
5. Opening: the figures build in the first 4 s, question and both answer chips by about 7 s; the chips pulse as each is spoken.
6. Attention timeline: 0 to 8 s question; 9 to 16 s one coin cut in slow motion ($50 = $30 + $20); 16 to 22 s "x 1,000 units = 1 slot", the first chip slots in; 22 to 24 s eleven more batches; 24 to 31 s the trap: 12,000 units, revenue $600k, covered $240k, uncovered slots pulse coral; 31 to 35 s the rest fill, BREAKEVEN, frame lights gold; 36 to 40 s the formula and the resolved chips ($600k / $50 struck, $600k / $20); 40 to 47 s price $60: the roll re-slots, 20 batches refill it, $600k / $30 = 20,000; 47 s ask.
7. Hero frames: build/out/studio-breakeven/be_*.jpg and review sheets (not committed).
8. Signature moment: the coin cut, the shard leaving and only the chip slotting in; then twelve slots filled while revenue already reads $600k.
9. Duration: 51.0 s.
10. Why: the trap beat makes the wrong answer visible (revenue equals fixed costs, contribution does not); the $60 beat is the standard follow-up.
11. Ending: one ask over a clean card ("Divide by $20, not $50.", "Hypothetical example.").
12. Factual verification: hypothetical model, asserted in code: 600 / 20 = 30 (thousand units); 600 / 50 = 12; 12 x 20 = 240; 600 / (60 - 30) = 20. Every counter counts landed chips; reviewers re-derived the running counters (e.g. 16k: $800k revenue, $320k covered; at $60, 14k: $840k, $420k).
13. Asset rights: music "Finance Vision" by JoyInSound (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 5b362b0f... checked against library.json); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.1 dBTP, no clipped samples; narration WER 0.000 (checker now treats "break even" as "breakeven"); freezedetect clean; safe-area audit of every text box at 4 fps clean (no box outside x 120 to 860, y 240 to 1450, none under 40 px).
15. Review: fresh general-purpose subagents, contact sheets (2 fps) and transcript only. Rounds: 81 (no gate) -> 77 (no gate; round 2 changes reverted, the source reproduces round 1 byte for byte). SHA-256 2750f47e793882642c3aa9051a446054685f2d7039d5c34accd316009dc0127e, on branch reserve/studio-breakeven with its cover and library report.
16. AI disclosure: recommended ON; caption carries the narration line.

Scores: reel rubric 81/100, every hard gate passed. Cover 82/100 (build/covers/breakeven_cover.py; cover_check mechanical gates OK; espresso palette distinct from the wine, violet and indigo neighbours).
Repetition register row added: yes.
