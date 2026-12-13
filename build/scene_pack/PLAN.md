# Scene pack (new animation scenes for the Reels)

Job "Scene pack". LOCK: build/scene_pack/LOCK. Folder: build/scene_pack/ ONLY (never edit build/reel_film.py, cine.py,
cinefx.py or any existing file: the 05:49 Reel run depends on them). Skills: ib-voiced-reel.

Pietro, 3 Dec: "make sure also the visuals are improved daily". This job builds new, reusable scenes, sets, props,
character poses and drawn diagrams in the same drawing style as build/reel_film.py and build/cine.py, as separate
modules the daily run can import (build/scene_pack/<name>.py, each with a docstring showing how to use it in a film
shot). For each: a still PNG preview at 1080x1920 in build/scene_pack/previews/ (committed, under 1 MB), a test that
renders it without errors, and a line in build/scene_pack/README.md. Original art only.

## Backlog
- [x] SP1 Interview room set: desk, two chairs, window with city at night, interviewer and candidate poses (asking, thinking, answering)
- [x] SP2 Trading floor set: rows of screens with moving tickers, characters looking up
- [ ] SP3 Whiteboard diagrams: EV bridge, three statements links, DCF waterfall, LBO returns bars (animated draw-on)
- [ ] SP4 Boardroom set with a deal-signing moment (two companies' logos invented, never real brands)
- [ ] SP5 Phone and laptop screens: spreadsheet with typing formulas, email inbox (superday invite), calendar
- [ ] SP6 Expressions pack: surprise, confidence, panic, relief for the existing characters
- [ ] SP7 Transitions pack: whip, page turn, zoom through a number, match cut
- [ ] SP8 README with every scene, preview, import line and an example shot list; propose in the run log (for Pietro) how
      the daily run should adopt them

## Run log
| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 13 Dec 01:50 | SP1 | `interview_room_night.py`: night interview room (glass wall on an invented skyline with flickering windows, moon, blinking mast light, a plane; desk, banker's lamp, laptop, CV, water; two office chairs, clock, plant); seated poses candidate listen/think/answer/nervous, interviewer listen/ask/note/nod; `talk()`, `think_keys()`, `stack()`, `cam()`; demo of 4 shots; preview PNG 0.4 MB; README line | `test_interview_room_night.py` 5/5 pass: renders 6 stills with no page error, no blur layer (check_shots), no near-black frame, pose fields all known to the rig, think hand 3 px from the chin (worked from the arm angles), preview under 1 MB | SP2 trading floor set |
| 13 Dec 11:40 | SP2 | `trading_floor_rows.py`: a daytime dealing floor raked like a stand (3 rows, 15 seats) under a glass wall on a daytime skyline; every desk has 3 moving screens (tape, drifting line, bars, blinking quote, quote grid) and a dealer turret; a hanging market wall with a centre panel for `flash(text, t)` (FLASH bar, pop-in, fitted to 2 lines), ticker band and 4 world clocks set from one NY time by zoneinfo; poses type / watch / look_up / point_up / phone / hands_head / cheer / lean_back (hands placed by two-bone IK); `crowd(t_cue, react=...)` sends the heads up in a ripple; cameras floor / wall / row / reveal / trader; demo of 4 shots; preview PNG 0.44 MB; README line. Stale lock (13:09 UTC run never finished) taken over at 16:29 UTC | `test_trading_floor_rows.py` 8/8 pass: no page error, no blur layer, no near-black frame, pose fields known to the rig, IK hands within 2 units of ear and head top, clocks equal zoneinfo (Dec, Jul and the 15 Mar 2027 DST gap), floor-shot faces at screen y 762 / 1002 / 1240 (all above ACTION_BOTTOM 1390, worked from cine's camera formula), seats a desk depth apart, headline fits its panel, no clipPath id repeated across shots, ticker colours present in every still, over 1% of pixels change in 0.5 s of a held floor shot; the blank-screen check fails when the id fix is switched off; SP1 test still 5/5 | SP3 whiteboard diagrams. For Pietro / the daily run: found while building SP2 and checked on the live sets: `reel_film.ticker_strip` (deal_room, trading_floor with board=) shows its tickers only in the FIRST shot that uses the set; every later shot has an empty strip (7,395 ticker pixels in shot 1, 0 in shot 2), because a clipPath in a hidden shot clips everything and repeated ids resolve to it. Fix without touching the set: in an episode, `[lay(z, TF.unique_clips(svg, f's{i}')) ...]` per shot, or give ticker_strip a per-call id in reel_film.py (outside this job's folder, so not done here) |
