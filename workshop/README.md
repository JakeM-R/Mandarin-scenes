# Workshop

Source material and working files. Not part of the app: `tools/build.py` leaves this folder out of the offline copy.

- `art/`: original pictures. `desk-bg.png` is the Lesson 3 desk with its front already carried down to the bottom of the picture. `deskwoman-faces.png` is six faces, 2 rows of 3; the faces line up to within about 7 px once each cell is cropped. `wayout.py` made the Lesson 2 background.
- `voice/`: scripts for Li Ming's recordings (Kokoro v1.1-zh, voice `zm_010`). `rec2.py` recorded Lesson 2. `asr3.py` checks clips by speech recognition. Run with `HF_HUB_DISABLE_XET=1`. Paths inside are from the original machine.
- `lesson02/`: background, window frames and voice clips (`voice/clips.json` has each line and its mouth movements, `voice/countries.json` the 43 countries). In `frames2.png`, one upper window pane still needs cutting out so planes show through it.
- `room/index.html`: the first rough 3D room. The one in the app is `room.html`, one folder up from here.
- `test/`: scripts that play the lessons on a simulated phone and check offline use. `room.py` checks the room.
- `plan2.py`: builds and checks the course plan.

## The desk woman (Lesson 3)

`art/deskwoman.py` makes `a/dw-*.png` and `art/desk.py` makes `a/bg3.jpg` and `a/desk3.png`. Try her at `test/deskwoman.html`; `test/shoot_deskwoman.py FOLDER` photographs every expression.

Same files and same rules for showing them as Li Ming. What differs, in the player's CSS pixels:

| | Li Ming | Desk woman |
|---|---|---|
| `#li` bottom | -46px | -16px |
| `.e` left, top, width, height | 138, 71.5, 118.5, 80.5 | 138, 75, 116, 61 |
| `.m` left, top, width, height | 167, 160.5, 68, 42 | 156, 142, 78, 44 |
| Lean-in scale | 1.08 | 1.06 |

- **Layer order:** `#pan` (bg3.jpg), `#li`, then `#desk` (desk3.png), then `#floor`. `#desk` has the same size, position and movement as `#pan`.
- **Lining up the desk:** its back edge is at 1180 of 1688 in `bg3.jpg` and crosses her 345px down her 455px picture, so `--by = min(0, H - tilt - ((455-345)*k - 16) - bh*1180/1688)`. Leave out Li Ming's lower limit (`H-bh`): with a tall answer panel it would pull the desk away from her. The panel covers the gap.
- `#floor` starts lower than his (650px tall, not 704), so the desk front shows.
- `bg3.jpg` has the desk in it but not the plant. No window frames picture is needed unless planes fly past.

## The backgrounds' style

Match Lessons 1 to 3: hardly any ink lines, smooth light, soft blurred reflections, indigo shadows and amber light. The people have the dark outlines, so they stand out. New pictures drift towards comic-book ink; `art/soften.py` brings them back.

## The driver (Lesson 4)

`art/driver.py` makes `a/dr-*.png` from `driver.jpg` and `driver-faces.jpg`; `driver-patch.json` is the outline of the eye and mouth patches. `art/taxi_signs.py` puts real characters on the signs, `art/wrong_hotel.py` does the same for the wrong hotel, `art/soften.py` repaints all three in the airport's style, then `art/lesson04_places.py` makes `a/bg4.jpg` (taxi rank) and `a/bg4b.jpg` (outside the hotel). `a/bg4c.jpg` is outside the wrong hotel. Try him at `test/driver.html`; `test/shoot_driver.py FOLDER` photographs every expression.

Same files and rules as Li Ming. In the player's CSS pixels:

| | Driver |
|---|---|
| `#li` bottom | -16px |
| `.e` left, top, width, height | 135, 63, 125, 55 |
| `.m` left, top, width, height | 150, 116, 95, 58 |
| Lean-in scale | 1.06 |

- **Layer order:** `#pan`, `#li`, `#floor`. Nothing is drawn over him, so there is no `front4.png`. `#floor` is 650px tall, as for the desk woman.
- **Height of the background:** `--by = min(0, H - tilt - ((455-92)*k - 16) - bh*.4)`. The player only uses this form when a lesson has a desk, so it needs to allow a person with `back` (.4) and `cross` (92) but no desk. The same numbers suit all three places.
- **Arriving at the hotel:** start with the background 75px to the right, so the green door and its 中国饭店 sign show, then drift to the middle over 3.4 seconds while he walks in. "Arrive" on the test page does this.
- **Arriving at the wrong hotel:** the same, but keep drifting until the background is 60px to the left. The taxi is further right in `bg4c.jpg`, and only half of it shows in the middle position.
- The inside of the taxi isn't used.

## Lesson 3's voice

The desk woman is `zf_099`. `voice/rec3.py` recorded her; `voice/alt.py` made the better take of 没关系. Clips ending `-f` are 1.55 times normal speed, on purpose.

## Lessons 4 to 6: voices, places and catches

- Driver `zm_053`, Wang Lan `zf_083`, the hotel owner not chosen yet. The lines are in `lessons-4-6-lines.json`. A few unclear ones were re-made, some from two halves.
- `places` and `at`: `travel()` in `lesson.html` changes place, with a ride when it leaves `rank`. The ride is only passing lights for now; a drawn cutscene can replace what's inside `#veil`.
- `behind: 1` hides the person and darkens the picture until the next turn.
- `test/catches.py` tests the wrong hotel, the room number and the shut door. Until the pictures are in, run the tests in a copy with stand-ins for `bg5.jpg`, `front5.png`, `bg6.jpg`, `front6.png`, `ho-*.png`, `wl-*.png` and the owner's `h-*.mp3`.

## The room

- `room/style/`: the "Painted film" samples Jake chose, still pictures of one corner.
- `room/build/scene.py`: the room, modelled in code. `make.py` works out the light and writes `/room/`. `views.py` paints the four views and four skies outside the window, in daylight colours; the page tints them for dusk, night and rain.
- To change the room: `gcc -O3 -march=native -ffast-math -o /tmp/bake bake.c -lm -lpthread`, then `python3 make.py 24` for a quick look (3 minutes) or `python3 make.py 200` for the real thing (about 25).
- The page only colours the stored light, so time of day and the lamp cost nothing. Red is daylight and shade, green is sun, blue is the lamp.
- The page draws the dark lines and paper grain. It only redraws when something moves, and drops to fewer pixels if a phone can't keep up.
- Dashed outlines are `ghosts` in `index.html`. A finished lesson shows its own part (`k01`, `k02`, `k03`) instead.
- A wall with a hole in it gets one light map for the whole wall (`only=True`), and its pieces borrow from it (`of=`). Without that, joins show.
- `make.py` smooths the speckle out of the light. Keep it: the speckle, not the paint, is what made the first room look blotchy.
- 福 on the door is a drawn outline in `index.html`, because the fonts hold only the course's characters.
- Keepsakes that open up close are in `O` in `index.html`, with `of` (the lesson) and `hear` (its words and recording). A new one also needs a box in `BIG`.
- Sharpness: the page softens only while moving, and only if that's faster. Low Power Mode holds pages to 30 frames a second, which isn't a slow phone.
- Rain is drawn over a kept picture of the room. The outline pass tells it where outside is.
- `--gap` stretches the room over the strip an iPhone's Home Screen app leaves at the bottom.
- `python3 workshop/test/roomfixes.py` checks all this.
- `room/index.html` is the first rough room, kept for reference.
