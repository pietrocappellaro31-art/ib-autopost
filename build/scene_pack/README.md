# Scene pack

New reusable scenes, sets, props, poses and diagrams for the Reels, in the drawing style of build/reel_film.py and
build/cine.py. Each module is standalone (it imports cine and reel_film, never changes them). Use from an episode:

    import sys; sys.path.insert(0, "build/scene_pack")

| Scene | Module and import | Preview | Test | What it gives |
|---|---|---|---|---|
| Interview room at night (SP1) | `build/scene_pack/interview_room_night.py`, `import interview_room_night as IR` | `previews/interview_room_night.png` | `python3 build/scene_pack/test_interview_room_night.py` | Night skyline through a glass wall (flickering windows, moon, blinking mast light, a plane crossing), desk with a banker's lamp, laptop, CV, water; two office chairs. Seated poses: candidate listen / think (hand to chin) / answer / nervous, interviewer listen / ask / note / nod; `talk()` and `think_keys()` key a person speaking or going quiet; `stack()` layers, `cam("two" / "cand" / "intv" / "window", d)` framings. Same anchors as `reel_film.interview_room`. |
| Trading floor, rows (SP2) | `build/scene_pack/trading_floor_rows.py`, `import trading_floor_rows as TF` | `previews/trading_floor_rows.png` | `python3 build/scene_pack/test_trading_floor_rows.py` | A daytime dealing floor raked like a stand: three rows of desks (back, mid, front; 15 seats) under a glass wall on a daytime skyline, each desk with three moving screens (scrolling tape, drifting price line, flickering bars, blinking quote, quote grid) and a dealer turret; a hanging market wall (index line, quote grid, a centre panel for `flash(text, t)`, ticker band) and four world clocks set from one New York time with zoneinfo. Seated poses type / watch / look_up / point_up / phone / hands_head / cheer / lean_back (hands placed by `reach()` IK); `type_keys()`, `look_keys()`, `crowd(t_cue, react=...)` fills every seat and sends the heads up in a `ripple()` from one trader. `stack()` layers by row and gives every shot its own clip ids (`unique_clips()`, see the note below); `cam("floor" / "wall" / "row" / "reveal" / "trader", d)`. Invented tickers only. |

Previews are four stills of each module's demo tiled 2 x 2 at 1080 x 1920 (`python3 build/scene_pack/<module>.py`).

Clip paths across shots (13 Dec, found on SP2): cine hides the shots that are not playing with visibility:hidden, and a clipPath whose element is hidden clips everything away, while a repeated id resolves to the first copy in the page. So a set that clips (any `reel_film.ticker_strip`) loses its clipped content in every shot after the first that uses it. Scene pack sets give each shot its own ids; for the reel_film sets, `TF.unique_clips(svg, tag)` on each layer does the same.
