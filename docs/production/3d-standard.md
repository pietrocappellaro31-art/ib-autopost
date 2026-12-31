# The 3D look (31 Dec 2026)

Pietro, 31 Dec: "animations needs to be in 3d, not in 2d - keep the same format for the rest." So every animated object in every
new Reel (slots A, B and the Playbook trial in D), in the people hooks and on the covers is a lit solid. What does not change:
story, model, voice, timing, sound, captions, headline and number text (flat Source Serif 4 / Plex Sans, same sizes and places),
the safe area, the people hooks, the Playbook format, two Reels plus one trial a day. The carousels use the same look.

**Hard gate: a new Reel whose main animation is drawn flat (cairo shapes, 2D bars, line drawings) does not publish.**

## The look

- Rounded satin blocks with a small bevel, no outlines. Real thickness: about 100 px on a column, 20 to 60 on a board or key.
- Polished gold (`mt="metal"`) for money; glass (`mt="glass"`, a=.1 to .3) for empty places and containers; a soft glowing tube
  (`c.wire(..., em=.8)`) for levels and lines; clay people with round heads and simple faces (Playbook, hooks).
- One dark room per film: tinted ground, a soft glow of the film's colour behind the hero, a dark floor with a soft mirror image.
- Light: large warm key from the upper left with soft shadows, cool rim from behind on the right, soft fill. Same in every film.
- Accents: mint #8BE0BC (right answer, the viewer's win), blue #7FB5F0 (debt), gold #F2C14E (money), coral #FF6F61 (trap, loss).
  Playbook keeps ink, greys, brand red and teal. The ground colour changes per film (register: no repeat of the last days).
- The camera never stops: a slow arc round the hero. That movement is what makes the depth read on a phone.
- Objects that travel leave the plane: they come toward the viewer on the way, turn in the air and land.

Reference frames: `build/studio/unlever.py` (chips), `build/studio/ratematch.py` (glass tanks), `build/studio/hooks3d.py` (six
hooks), `build/playbook/ep_leaseback.py` (people, buildings, props). Covers: `build/covers/unlever_beta_cover.py`.

## How to render it

`build/studio3d/`: three.js in the headless Chrome that Playwright installs (`pip install playwright cairocffi`; set `CHROME` for another
binary). `stage.setup()` runs `npm ci` in build/studio when three is missing. No graphics card needed: 0.4 to 1 s a frame.
World units are frame pixels: x right, y down, z toward the viewer. **z = 0 stays exactly on its pixels wherever the camera is**, so
flat labels drawn afterwards line up with anything whose front is at z = 0.

Studio film (A, B). Keep the model, timing and text code; draw the objects in `solids(c, t)`:

    from studio3d import film3d as S3
    SET = S3.Set(bg=(30, 21, 17), glow=COPPER, floor=BASE + 21, floor_col=(26, 17, 13), cut=HK)
    img = SET.shot(lambda c: solids(c, t), t)        # then the flat text on img, as always
    S3.render(draw, n, vid)                          # four workers, silent H.264; then the usual mix

`c` (`stage.Ctx`): `box(cx, cy, w, h, colour, d=, r=, z=, a=, mt=, em=, turn/tilt through at)`, `frame, rod, cone, ball, disc, ring,
lathe, shape, text, wire, glow`, `with c.at(x, y, z, sc, rot, turn, tilt)`. x and y are the centre, z the FRONT face, `d` goes back
from it. Closing card: the finished scene, blurred and dimmed, behind the ask.

Playbook (D): write the episode as before with the engine's functions (`person, box, money, crate, label ...`); they come out solid.
In a set, two extra tools: `with solid(c, z, depth):` puts what is inside z px nearer, and `person(..., z=70)`.

Cover: `studio3d/cover3d.make(out, solids, kicker, line1, line2, ...)`; a Playbook episode's `cover(c)` renders in 3D by itself.
1080 x 1350 works too: `Stage(1080, 1350)`, `S3.Set(...).shot` with `stage(w, h)`.

`--picture` (unlever.py, ratematch.py, playbook/render.py) renders only the picture, so a queued Reel can keep its sound byte for byte.

## Depth rules (each one was a real mistake on 31 Dec)

1. Something a figure holds, stands behind or shows needs z 60 to 130, or the body hides it (signs, notes, columns before people).
2. A back wall or panel goes to z -200 or less, or it swallows the building in front of it.
3. A flat label on a block: the block's front at z = 0 to 4. A label just above a block needs about 25 px more air: the top face shows.
4. Never put a thing below the floor line: give it a plinth and write on the plinth's front.
5. Two solids that share a space flicker or cut each other: skip the hidden one.
6. Do not make a big face glow (`em` over .1 on a large block looks flat). Glow is for lines, coins and moments.
7. Words stay flat and in front. Raised letters only for signs, price tags, one big number.

8. cairo gradients (`set_source`) do not exist on `c`: use `c.sheet(points, [(colour, opacity), ...])` for beams and `c.glow` for halos.
   Render a still of EVERY beat, state changes included: one missed call stops a ten-minute render near its end.

## Checks before queueing (added to the usual ones)

Stills of every set and state change, looked at at full size, before the full render. Then on the file: a one-frame-a-second sheet
looked at from start to end, labels against model at each state change, no black or frozen stretch, safe-area audit, 1080 x 1920, 30 fps.
A 54 s film takes about 8 to 15 minutes to render on four cores: start it early in the run.
