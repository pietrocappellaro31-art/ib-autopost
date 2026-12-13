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
- [ ] SP2 Trading floor set: rows of screens with moving tickers, characters looking up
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
