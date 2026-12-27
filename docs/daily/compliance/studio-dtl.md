# Creative Compliance Report: studio-dtl (28 Dec 2026 slot A, built 27 Dec 13:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: the deferred tax liability from faster tax depreciation (pillar C, accounting and corporate finance; slot A's last pillar was A). A technical tutorial with a binary numeric opening ("Deferred tax liability after year 1? $2.5M or $5M"). Five angles scored in the docstring of build/studio/dtl.py (47/55 over unlevering beta, operating leverage, goodwill in a PPA and the interest tax shield). Never used (topics.md has no DTL line).
2. Share motivation: "walk me through a DTL" is a standard accounting technical; the Reel gives the mechanism (two depreciation speeds, a gap, times the rate) and the unwinding as one picture and one formula.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (midnight navy ledger grid; a $40M machine column; dashed projections of the two depreciation paths; book value (sky) and tax basis (coral) lines that advance year by year; the lavender gap bar cut into $2.5M quarters with one in four turning gold and flying into a gold DTL column; tiles leaving the column as the gap closes; a stepped recap cursor). No real images, brand fonts only.
5. Opening: question and both answers on screen at frame 0, the machine column rises in the first second, each depreciation path draws as its input is spoken.
6. Attention timeline: 0 to 16 s question and inputs; 17 s year 1 lands (books $30M, tax $20M), gap $10M; 22.5 s the gap is cut into quarters, x 25%, one gold quarter flies into the DTL column (24.5 s: DTL $2.5M, quiz closed, "$5M = 25% x all $20M, not the $10M gap"); 29 s "a liability"; 32.8 s year 2, gap $20M, second tile (34.6 s, DTL $5M); 39.4 s year 3 (gap $10M, a tile leaves, DTL $2.5M); 41.4 s year 4 (gap $0, DTL $0); 44 s formula and the year-by-year recap; 50 s "Same total tax, just later."; 52 s ask.
7. Hero frames: build/out/studio-dtl/sp_*.jpg and review sheets (not committed).
8. Signature moment: one quarter of the gap (the 25% rate) turning gold and flying into the DTL column; the column fills to two tiles and empties as the books catch up.
9. Duration: 54.1 s.
10. Why: the trap ($5M = 25% of the whole tax deduction) has a visible cause, and the payoff is a formula the viewer can repeat: DTL = (book value - tax basis) x tax rate.
11. Ending: one ask ("Send this to a friend with a superday coming up."), the formula, "Hypothetical: one machine, one 25% rate."
12. Factual verification: hypothetical model asserted in code: book value 40 - 10k, tax basis max(0, 40 - 20k); gaps 10, 20, 10, 0; DTL 25% of the gap = 2.5, 5, 2.5, 0; wrong answer 25% x 20 = 5. Rule checked against standard practice (a taxable temporary difference, book carrying amount above tax basis, times the enacted rate, gives a deferred tax liability; ASC 740 / IAS 12). Every reviewer re-derived the table.
13. Asset rights: music "Finance" by Paul Yudin (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 633a2062... checked after joining the two artifact parts); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.1 dBTP, no clipped samples; recogniser WER 0.000 (numbers excluded; "half" added to the number words in film.check, since "two and a half" is heard as "2.5"); safe-area audit 0 text boxes outside x 120 to 860, y 240 to 1450 or under 36 px; freezedetect (0.001, 2 s) flags 4.2 to 6.3 s (pills pulsing only) and 35.6 to 37.7 s (DTL $5M held while the line ends); encoded frames before, at and after every commit checked (17.04, 24.48, 32.77, 34.62, 39.39, 41.38 s): labels change on the landing frame, the leaving tile stays visible until it.
15. Review: fresh general-purpose subagents, contact sheets (2 fps) and transcript only, a new one each round: 74 with two gates (round 2: a recap cursor over a "$0" readout; only one of two gold quarters shown in year 2; fixed), 76 (round 4), 78 (round 5), 82 (round 6), 80 (round 7 = round 6 plus the leaving tile kept visible to its landing frame; queued). No gate in rounds 4 to 7. SHA-256 8f1d746208006ea890828a579fff9c48604285540992fc76ccbbc3587fed3d76 on branch reel/studio-dtl with its cover.
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 80/100, every hard gate passed. Cover 82/100 (build/covers/dtl_cover.py; cover_check mechanical gates OK).
Repetition register row added: yes.
