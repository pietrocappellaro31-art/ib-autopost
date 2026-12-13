# Scene pack

New reusable scenes, sets, props, poses and diagrams for the Reels, in the drawing style of build/reel_film.py and
build/cine.py. Each module is standalone (it imports cine and reel_film, never changes them). Use from an episode:

    import sys; sys.path.insert(0, "build/scene_pack")

| Scene | Module and import | Preview | Test | What it gives |
|---|---|---|---|---|
| Interview room at night (SP1) | `build/scene_pack/interview_room_night.py`, `import interview_room_night as IR` | `previews/interview_room_night.png` | `python3 build/scene_pack/test_interview_room_night.py` | Night skyline through a glass wall (flickering windows, moon, blinking mast light, a plane crossing), desk with a banker's lamp, laptop, CV, water; two office chairs. Seated poses: candidate listen / think (hand to chin) / answer / nervous, interviewer listen / ask / note / nod; `talk()` and `think_keys()` key a person speaking or going quiet; `stack()` layers, `cam("two" / "cand" / "intv" / "window", d)` framings. Same anchors as `reel_film.interview_room`. |

Previews are four stills of each module's demo tiled 2 x 2 at 1080 x 1920 (`python3 build/scene_pack/<module>.py`).
