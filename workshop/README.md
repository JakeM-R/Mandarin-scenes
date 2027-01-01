# Workshop

Source material and working files. Not part of the app: `tools/build.py` leaves this folder out of the offline copy.

- `art/`: original pictures. `desk-bg.png` is the Lesson 3 desk with its front already carried down to the bottom of the picture. `deskwoman-faces.png` is six faces, 2 rows of 3; the faces line up to within about 7 px once each cell is cropped. `wayout.py` made the Lesson 2 background.
- `voice/`: scripts for Li Ming's recordings (Kokoro v1.1-zh, voice `zm_010`). `rec2.py` recorded Lesson 2. `asr3.py` checks clips by speech recognition. Run with `HF_HUB_DISABLE_XET=1`. Paths inside are from the original machine.
- `lesson02/`: background, window frames and voice clips (`voice/clips.json` has each line and its mouth movements, `voice/countries.json` the 43 countries). In `frames2.png`, one upper window pane still needs cutting out so planes show through it.
- `room/index.html`: the first rough 3D room. The one in the app is `room.html`, one folder up from here.
- `test/`: scripts that play the lessons on a simulated phone and check offline use. `room.py` checks the room.
- `plan2.py`: builds and checks the course plan.

## The desk woman (Lesson 3)

**Since 1 January 2027, Lessons 1 to 6 show whole pictures at Jake's sizes.** Their `bg` and `front` pictures come from `art/whole_1_6.py`, then `art/final_1_6.py`, and `view` in each lesson file places them. `desk3.png`, `front5.png` and `front6.png` are now `.webp`. Where the sections on Lessons 3 to 6 give a picture's size or a counter's position, that's the older crop: see `done/sizes-1-6.md`.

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

Match Lessons 1 to 3: thin dark outlines, large smooth areas of colour, soft reflections, indigo shadows and amber light. Don't correct drift with a filter; redraw the picture.

## The driver (Lesson 4)

`art/driver.py` makes `a/dr-*.png` from `driver.jpg` and `driver-faces.jpg`; `driver-patch.json` is the outline of the eye and mouth patches. `art/lesson04.py` makes the three places and the taxi from `l4-rank.jpg`, `l4-china.jpg`, `l4-hello.jpg` and `l4-taxi-back.jpg` (30 December; these replace every earlier taxi and hotel picture). Try him at `test/driver.html`; `test/shoot_driver.py FOLDER` photographs every expression.

Same files and rules as Li Ming. In the player's CSS pixels:

| | Driver |
|---|---|
| `#li` bottom | -16px |
| `.e` left, top, width, height | 135, 63, 125, 55 |
| `.m` left, top, width, height | 150, 116, 95, 58 |
| Lean-in scale | 1.06 |

- **Layer order:** `#pan` (background, then the taxi), `#li`, `#floor`. Nothing is drawn over him, so there is no `front4.png`. `#floor` is 650px tall, as for the desk woman.
- **The front taxi:** `a/taxi4b.png` (China Hotel) and `a/taxi4c.png` (Hello Hotel). Lay them inside `#pan`, exactly over the background, same size. At the rank the taxi is part of `bg4.jpg`.
- **Driving off, China Hotel:** `taxi4b` faces you. Scale from 1 to 4 over 2.6s, `cubic-bezier(.6,0,.9,.6)`, `transform-origin` 51.4% 38.4%.
- **The Hello Hotel is mirrored:** the road is on the left, so the lane beside you runs away from you, as it should in China. `taxi4c` is beside you, facing away, with only its front half in the picture.
- **Driving off, Hello Hotel:** swap to `taxi4c-away.png` over .3s and scale that from 2.3 to .05 over 4.2s, `cubic-bezier(.35,0,.25,1)`, `transform-origin` 38.2% 37.9%. "Drive off" on the test page does both hotels.
- **His light:** `brightness(.88)` on `#li` at both hotels. None at the rank.
- **The two hotels on his phone:** `pics` in `lesson04.js` should be `china: ['bg4b.jpg', 75, 420, 230]`, `hello: ['bg4c.jpg', 410, 200, 300]`.
- **Height of the background:** `--by = min(0, H - tilt - ((455-92)*k - 16) - bh*.4)`. The player only uses this form when a lesson has a desk, so it needs to allow a person with `back` (.4) and `cross` (92) but no desk. The same numbers suit all three places.
- **Arriving at the China Hotel:** start with the background 75px to the right, so the door and sign show, then drift until it is 60px to the left over 3.4 seconds while he walks in, so the taxi shows. "Arrive" on the test page does this.
- **Arriving at the Hello Hotel:** the other way round: start 75px to the left, drift until it is 75px to the right.
- The inside of the taxi isn't used.

## Lesson 4's cutscene

`cutscene/index.html` plays it, with a button for each route. It's drawn on one canvas, not a video: `frame(t, route)` draws any moment, so the player can use the same code. `cutscene/record.py` films it.

| Going | Shots | Seconds |
|---|---|---|
| Taxi rank to the Hello Hotel (`hello`) | bridge, right to left; pulls up | 9 |
| Hello Hotel to the China Hotel (`back`) | bridge, left to right; street from the window; pulls up | 15.4 |
| Taxi rank to the China Hotel (`china`) | street from the window; pulls up. No bridge | 11.4 |

- **Why:** the Hello Hotel is across the river, so crossing the bridge means you're going the wrong way.
- **Each ends** on the hotel's sign, 75px to one side, which is where the lesson's arrival starts. Don't play the arrival's own opening after it.
- **Pictures:** `a/cs-bridge.jpg`, `a/cs-street.webp` (its sky is cut out), and the hotels and taxis above. The street passes once, so no building is seen twice. The window, towers, raindrops and the tiny taxi are drawn in code. Originals: `art/l4-bridge.jpg`, `art/l4-street.jpg`.
- **Sounds:** `ride.mp3` over the bridge, `cs-slow.mp3` at the window, `cs-stop-little.mp3` or `cs-stop-big.mp3` from the start of pulling up. `cutscene/sounds.py` makes them; `record.py` has the levels and fades. Keep the stop very quiet: Jake turned down a louder crunch.

## Lesson 5: the hotel's owner, and Lesson 6: Wang Lan

`art/lesson05.py` makes `a/bg5.jpg`, `a/front5.png` and `a/ho-*.png`. `art/lesson06.py` makes `a/bg6.jpg` (door open), `a/bg6s.jpg` (door shut), `a/front6.png` and `a/wl-*.png`. Tried in the real player.

| | Owner | Wang Lan |
|---|---|---|
| `under`, `lean` | 16, 1.06 | 16, 1.06 |
| `e` | 156, 138, 80, 38 | 151, 108, 85, 46 |
| `m` | 168, 175, 56, 33 | 166, 152, 56, 36 |
| `desk` | `front5.png` | `front6.png` |
| `back`, `cross` | 1180 / 1688, 345 | 1180 / 1688, 345 |
| Top of her head, in her 455px picture | 97 | 60 |

- **Speech bubble:** both are smaller than the others in their picture, so the bubble floats too high. Lower it by the last row times `--k`.
- **The shut door:** `bg6s.jpg` lines up exactly with `bg6.jpg`. Show it, at full brightness, while `#app` has `shut`, in place of darkening `bg6.jpg`; fade to `bg6.jpg` when the door opens. Leave `front6.png` hidden until then.
- **The owner's voice** in `lesson05.js` should be `'h-'`, not `'d-'`: her greeting by name plays the airport desk woman.
- The plate says 235, Wang Lan's room. No English points to it.

## Lesson 3's voice

The desk woman is `zf_099`. `voice/rec3.py` recorded her; `voice/alt.py` made the better take of 没关系. Clips ending `-f` are 1.55 times normal speed, on purpose.

## Voices for Lessons 10 to 12

Li Ming `zm_010`, stallholder `zf_040`, waitress `zf_086`. `voice/rec10.py` records one person at a time: it makes each line several ways, checks each with speech recognition and keeps the first that's understood. `FIX` in it corrects tones the model's dictionary gets wrong, such as 早上. `put10.py` copies the clips into `a/` and fills in the mouth movements. `restaurant.py` makes `a/restaurant.mp3`. These run from a copy of `voice/` kept outside the repo.

## Lessons 4 to 6 in the player

- **Voices:** driver `zm_053`, hotel owner `zf_019`, Wang Lan `zf_083`. The lines are in `lessons-4-6-lines.json`. A few unclear ones were re-made, some from two halves.
- **Places:** `places`, `at` and `spots` in the lesson file; `travel()` in `lesson.html` changes place. `spots` holds where the picture starts and settles, his light, and the taxi.
- **The rides:** `ride4.js` is the cutscene's drawing code as one function, with a gradient lamp post because Safari has no canvas blur. The sound is one mixed track per route (`a/cs-hello.mp3`, `cs-back`, `cs-china`) and `cs-pull-*` for the pulling up alone. The separate sounds are in `cutscene/`. A route plays in full once per visit, then only pulls up. After it's been seen once ever, a tap skips it (`rides` in the saved data).
- **The taxi drives off** at the end of the final conversation, or when you don't notice the wrong hotel (`away()`).
- **The shut door:** `who.shut` is the picture, shown while `behind` turns run. `who.head` is the space above a smaller person's head, so the bubble sits lower. `who.fade` softens the bottom edge of someone with nothing in front of them.
- `test/catches.py` tests the wrong hotel, the room number, the shut door and the owner's greeting.

## Which lessons are open

`live` in `course.js` is the last lesson people can open: 12 since 1 January 2027. Later lessons are in the app but closed, in the room, the list, the notebook and at the end of a lesson. `tools/build.py` leaves recordings and pictures only they use off phones. To work on one, open `lesson.html?l=13` directly. To open more: change `live`, run `tools/build.py`.

## Lessons that show the whole picture (7 to 12)

- **`view` in the lesson file:** `s` is the person's size, `w` the picture's width in screens, `ar` its shape, `fill` the colour of the counter's front, which carries on below the picture. `s` and `w` are Jake's.
- **Things on the counter:** `on` is how far down from the counter's back edge they stand (in % of the picture), `light` the room's tint on them, `rail` where clothes hang instead. `art/settle.py` makes the counters and things; the things it starts from are in `art/things/`.
- `fit()` in `lesson.html` places everything. A lesson with a `view` gets `#app.v`; under 740 px of height it also gets `#app.sm`, with smaller tiles and gaps. A bubble too tall for the space slides the scene down, and `#pan::before` mirrors the top of the picture above it.
- **To check a new one:** `test/faces.py`, `test/measure.py`, `test/bubbles.py`, and `test/compare_main.py` to be sure the older lessons haven't changed.

## Lessons 7 to 9: voices and background sounds

- **Voices:** stallholder `zf_040`, teahouse owner `zm_025`, cook `zm_096`. The lines are in `lessons-7-9-lines.json`.
- **To record again,** in `voice/`: `rec7.py` (every line, checked by two speech recognisers), `fix7.py` and `carry7.py` (more takes of unclear ones), then `put7.py`, which copies the clips into `a/` and fills in the mouth movements.
- **Tones the model gets wrong by itself** are corrected in `FIX` in `rec7.py`: 有 rises in 没有饺子 and 也有米饭, and 一 stays first tone in 二十一块.
- **A short line that comes out unclear** is better said at the end of a longer sentence, keeping the end: `carry7.py`.
- `voice/ambience.py` makes `market.mp3`, `teahouse.mp3` and `kitchen.mp3`, 12 seconds each. They loop without a gap in the sound. The murmur is Kokoro voices that nobody in the app has.

## Rewards

- `rewards.js` holds all of it: the notebook's bits of paper (`KEEPS`, `PAPER`), the hotel key, the paintings and the cat. It draws its own objects, so none of it needs the room's light worked out again.
- Chapters: one thing each, on the dashed outlines in `index.html`. Only the next one is outlined. Lessons 1 to 3's keepsakes leave the desk when chapter 1 is finished.
- Days practised (`days` plus the dates of `runs`): a painting on days 3, 21 and 45. Each picture on the wall has three of its own (`WALL`): by the window, over the records, then over the bed. Once one is open you can swap between its three; the cat on 7 (outside), 14 (windowsill) and 30 (stays, gets a name, sleeps on the bed at night and in the rain).
- `room/build/cat.py` makes the cat, `room/build/paintings.py` the paintings. `test/rewards.py` checks everything.

- **Lessons 7 on:** `papers.js` adds to the same `KEEPS` and `PAPER` lists. A paper shows only if its lesson is finished and open (`COURSE.live`), so 13 to 24 stay hidden until `live` goes up. Their recordings don't count as used in `tools/build.py` until then. `p` and `hear` can depend on the saved data: the train ticket (`ticket`) and Wang Lan's drawing (`fam`) do. Every character must be in `fonts/lxgw-wenkai.woff2`.
- **Chapter 2:** the red paper lantern, in `rewards.js`. It's lit at dusk, at night and in rain (`dusk`), and its light on the walls and ceiling is worked out as it's drawn (`pool`), so the stored light is untouched. Anyone who finished chapter 2 before it existed is shown it once (`treat`).
- **Chapter 3:** Li Ming's umbrella by the door, with drips under it when it's raining outside. **Chapter 4:** a framed photo on the bookshelf. `room/photo.py` makes its picture, `room/photo.jpg`, from the lessons' own art. Both are in `rewards.js`, and stay hidden until `live` reaches 18 and 24. The ideas Jake chose from are in `room/ideas/`, not in the app.
- **Tests and preview:** `test/papers.py` checks every paper, the lantern, older saved copies and playing offline. `preview/rewards.py OUT` makes Jake's private page.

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
