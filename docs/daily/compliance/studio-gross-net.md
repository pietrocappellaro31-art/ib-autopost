# Creative Compliance Report: studio-gross-net (26 Dec 2026 slot A, built 25 Dec 13:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: gross vs net returns in a private equity fund (pillar B; slot A's previous pillar was A; not an LBO mechanism, so no clash with LBO V6 of 23 Dec). Binary numeric opening ("$100M in. Deals: 2.0x. Fees 2% x 5 yrs, carry 20%. You get back? 1.8x or 1.64x"). Five angles scored in the docstring of build/studio/grossnet.py (47/55 over hurdle and catch-up, dividend recap (LBO, ruled out), fees on committed vs invested capital, IRR vs MOIC (used 14 Nov)). Never used (topics.md).
2. Share motivation: a friend about to talk "2 and 20" in a PE interview gets gross vs net, and why 1.8x is a trap, as one picture.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (deep wine; a fund TANK of $2M units, five fee units flying to the manager's basin, 45 units splitting in two (the doubling), a gate that releases units one by one into the investors' basin (gold capital back) and, through an 80/20 splitter, mint profit units to investors and sky carry units to the manager in groups of five that land on one frame). No real images, brand fonts only.
5. Opening: question, fund terms and both answers on screen by 1.0 s; the $100M of units falls into the tank from 0.3 s.
6. Attention timeline: 0 to 7.9 s question; 8.3 to 13 s fees ($10M, counted in step with five units landing); 13.6 to 18 s $90M invested, units split to $180M ("= 2.0x gross"); 18.5 to 24 s whole-fund waterfall step 1, $100M back; 24.6 to 31.5 s step 2, $80M splits 80/20 (counters $100M + $64M and $16M, 4:1 on every frame); 32.2 s $164M on $100M, 1.64x net; 36.6 to 40.5 s the trap worked on a card (carry only, no management fee: $100M x 2 = $200M, - $20M carry = $180M = 1.8x) and struck through; 40.7 s Gross 2.0x ($180M / $90M invested), Net 1.64x ($164M / $100M paid in), outlines on the tank then the investors' basin; 44.4 s ask.
7. Hero frames: build/out/studio-gross-net/gn_*.jpg and review sheets (not committed).
8. Signature moment: the units splitting in two, then the 80/20 splitter sending every fifth unit to the manager.
9. Duration: 47.7 s.
10. Why: every step of the waterfall is a separate visible transfer, so the viewer can repeat it in an interview.
11. Ending: one ask over the final machine (GROSS: $180M on $90M, NET: $164M), "2.0x gross, 1.64x net", footnote "Hypothetical; 5 fee years, no hurdle."
12. Factual verification: hypothetical model, asserted in code: fees 2% x 5 x $100M = $10M; $90M x 2 = $180M (2.0x gross on invested); capital back $100M including fees; profit $80M, 80/20 = $64M / $16M; investors $164M on $100M = 1.64x net; manager $10M fees + $16M carry; trap 1.8x = ($200M - $20M) / $100M (carry, no management fee). Re-derived by every reviewer. Simplifications stated on screen and in the caption (5 fee years, no hurdle). The caption makes no claim about hurdle effects (removed: it depends on fund duration).
13. Asset rights: music "Corporate" by Eliveta (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 afd687f9... checked after joining the two parts from the IB Music Library artifact); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.4 LUFS, true peak -2.2 dBTP, 0 clipped samples, voice about 11.6 dB over the music; recogniser transcript matches the script word for word; freezedetect: no hold of 1.9 s or more; programmatic safe-area audit of every text box at 4 fps (1,547 boxes): all inside x 120 to 860, y 240 to 1450.
15. Review: fresh general-purpose subagents, contact sheets (2 fps) and transcript only. Rounds: 72 (gate: "1.8x skips fees" contradicted 180/100) -> 78 -> 78 -> 82 (no gate; a later audit found "CARRY ONLY" at x 111) -> 80 (gate: "NO MGMT FEE" at x 90) -> 81 (no gate; tag left-aligned, zoom removed, audit clean). Queued: round 6, SHA-256 7f27ffd4618d5dbc6a9bea9520bac71f9cbb0b6d619b2a7ee8818333fcbc50a8.
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 81/100, every hard gate passed. Cover 82/100 (build/covers/gross_net_cover.py; cover_check mechanical gates OK; headline readable at 120 px).
Repetition register row added: yes.

16. Polish (26 Dec 05:49 ET run): round 7 scored 84 by a fresh subagent (sheets and transcript only), no hard gate; arithmetic re-checked by the reviewer. Safe-area audit of 1,646 text boxes at 4 fps clean; freezedetect clean; specs 1080x1920 30 fps H.264/AAC 48 kHz, -14.5 LUFS, -2.2 dBTP, narration WER 0.000. Re-queued SHA-256 3011503e262ef1bf73b8fbc16a38fd0b4585ea1c61bcbee6c9c9b0b6568702fb (differs from every earlier Reel). Checker fix: build/studio/film.py now treats sixty to ninety as number words (they had counted as recogniser errors). Same AI-disclosure recommendation (AI label on: synthetic narration).
