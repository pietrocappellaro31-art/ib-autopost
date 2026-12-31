# Creative Compliance Report: studio-wc-peg (1 Jan 2027 slot A, built 31 Dec 13:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: cash-free, debt-free pricing with a working capital peg (pillar A, investment banking / M&A; slot A ran C on 30 and 31 Dec; no LBO). Five angles scored in the docstring of build/studio/wcpeg.py (47/55 over accretion / dilution, P/E under leverage and the treasury stock method, all used within 60 days, and locked box vs completion accounts, kept as an idea). Not in topics.md "Used".
2. Share motivation: EV minus net debt is widely taught; the peg is the step that changes the answer, and the early-collection move shows why it exists.
3. Alternatives: above.
4. Visual world: our own 3D render (build/studio3d, three.js in headless Chrome) and flat type; aubergine room, a column of gold $10M bars (the price), cash coins on a plinth, a five-slot working capital rack whose top edge is the mint peg line. The people hook drawing from build/studio/hooks3d.py. No real images, no logos, brand fonts only.
5. Opening: approved people hook `night` (Pietro, 30 Dec), first use, drawing as it is: "Your interview is tomorrow. Can you answer this?", then the question in one line with $420M / $410M keys and the givens on a board.
6. Attention timeline (round 4 file): 0 to 3.3 s hook; 3.3 to 9.8 s givens arrive on their words, keys pulse; column of 50 bars builds; debt bars turn sky and fly off ($400M); two bars rise from the coins ($420M), "That's the trap", key struck; rack slides in, peg line lights on "fifty", empty slot coral on "short", a coral bar drops ($410M), key ticks mint; a crate lifts, turns into a coin in the air and lands with the cash (cash $30M, working capital $30M); +$10M bar in, -$10M bar out, "500 - 100 + 30 - 20 = $410M"; no-peg case: two coral ghost bars rise out of the empty slots, the column reads "No peg $430M", "buyer refills $20M", then they leave; recap line; ask and end card.
7. Hero frames: build/out/studio-wc-peg/sp_*.jpg and review sheets (not committed).
8. Signature moment: the crate turning into a coin, and the column taking one gold bar and giving one coral bar back.
9. Duration: 53.3 s.
10. Why: the trap ($420M) has a visible cause (an empty slot under the peg line) and the payoff is a bridge the viewer can say in an interview.
11. Ending: one ask ("Send this to a friend with a superday coming up."), two rows ($420M forgets the peg; $410M = 500 - 100 + 20 - 10), "Hypothetical figures. No debt-like items, fees or tax."
12. Factual verification: hypothetical model asserted in code (500 - 100 + 20 - (50 - 40) = 410; trap 420; early collection 500 - 100 + 30 - (50 - 30) = 410; no peg 500 - 100 + 30 = 430). The mechanic (cash-free, debt-free price adjusted for net working capital against an agreed target, dollar for dollar) is standard M&A practice; no statistic, real company or market-practice frequency is claimed.
13. Asset rights: music "Interstellar" by Leberch (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 3bfaf24e... checked after loading from the IB Music Library artifact); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py. Instagram's trending track is attached at posting by trending_audio.py on the music-free copy.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.0 dBTP, no clipped samples, voice 11.6 dB over the music bed (before ducking); recogniser WER 0.000 (numbers excluded); safe-area audit (round 1 code; later labels checked on stills and by reviewers) and the bar-count model check: clean after the one fix; freezedetect (0.001, 2 s): none.
15. Review: a fresh general-purpose subagent each round, contact sheets (2 fps) and the transcript only: 76 with gates (r1: small type; "no peg" line over the with-peg column), 77 with a gate (r2: no-peg case drawn on $410M), 76 with a gate (r3: "Still $410M" under "No peg" for 2 s), 82 with no gate (r4, queued).
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 82/100, every hard gate passed. Cover 82/100 (build/covers/wc_peg_cover.py; cover_check mechanical gates OK, self-scored). Caption ig-human PASS 84.9.
Repetition register row added: yes.
SHA-256 42c99934646ca85393484bb099a2318784698a642f5b4859e2d899e5dc94a6d2 (library-music file) and music-free copy 59f6acceade110caad5e6927cfb38023b0e5a19d2bf773570d2f62160486aba2 on branch reel/studio-wc-peg with its cover.
