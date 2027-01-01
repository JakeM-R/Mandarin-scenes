# Lessons 1 to 6: whole pictures at Jake's sizes

*31 December 2026, branch `sizes-1-6`, with `lessons-7-12` (835fe19) merged in. Not on `main`. Finished. Waiting for Jake to play the preview and say yes.*

**1 January:** Lesson 6's shut and open doors have their own backgrounds, as he asked: `shut: { w }` in the `view`. The picture moves from one to the other as the door opens, and Wang Lan fades in with it instead of showing in front of the shut door.

- **Preview, private to Jake:** https://claude.ai/artifact/3XzcFd7DrWG6CBDGLhZjdb
- **Sizing page, Lessons 1 to 12:** https://claude.ai/artifact/DomqK8pqpLn7nkHqMUBxMn. How it works: `workshop/sizing/README.md`.

## His sizes, 1 January, 07:01

| Lesson | Person | Background | |
|---|---|---|---|
| 1 | 125 | 121 | |
| 2 | 105 | 122 | |
| 3 | 105 | 123 | |
| 4 | 115 | 135 at the taxi rank | He didn't touch either hotel's background, so they're as the live app has them |
| 5 | 100 | 106 | |
| 6 | 90 | 124 door open, 114 door shut | |

**For the hub: he changed Lesson 7.** Person **110** (was 115), background **111** (was 100). `lesson07.js` isn't edited: it needs `s: 1.1, w: 1.11`. The preview of 7 to 12 has the old numbers. He changed nothing in 8 to 12.

## What's new

- **Pictures:** `art/whole_1_6.py` makes them whole, `art/final_1_6.py` puts them in `a/` and prints the numbers for each `view`. New or changed: `bg1.jpg`, `glass1.webp`, `bg2`, `bg3`, `desk3.webp`, `bg4`, `bg5`, `front5.webp`, `bg6`, `bg6s`, `front6.webp`, `wl-full.webp`. Gone: `desk3.png`, `front5.png`, `front6.png`. Still used elsewhere: `bg.jpg` and `frames.png` (Lesson 24), `bg4b`, `bg4c` and the taxis (Lesson 4 and its ride).
- **Wang Lan in Lesson 6** is Jake's full drawing, `art/l6-wanglan-full.webp`, with her own face put back. Her feet stay on the wooden floor. **Never draw a missing part of a person in code: ask him for a picture.**
- **`lesson.html`:** the extra `view` fields are explained above `fit()`. Sideways shifts and Lesson 2's walking closer shrink as more of the picture shows. `who.full` is someone drawn head to toe. Someone with no counter slides down for a tall bubble, which fixes the driver's covered eyes in Lesson 4 (the live app has that fault).

## Joining

**This branch already holds everything on `lessons-7-12` up to 835fe19, moving backgrounds included, with the clashes sorted.** If that branch hasn't moved since, it can go straight to this one. If it has, only the newer commits need joining.

- Checked after joining 814aa0d: Lessons 1 to 6 have the same layout numbers as before, 7 to 21 the same as on `lessons-7-12`, and 1 to 12 all play to the end.
- Checked after joining the moving backgrounds: `test/life.py` has no errors and nothing bad, and 4 to 6 play to the end. The bridge lights, rain, clock, guest, wall light and peephole land in the right places on the whole pictures. `life.py` now allows for the layer being wider than the picture in 5 and 6.
- Still to do in the hub: his new Lesson 7 numbers, then `python3 tools/build.py`.

## Checked, in simulated Chrome

- All six against the sizing page at his sizes, 393 x 852 and 375 x 667: the same.
- `play.py` 01 to 06 start to finish, right and wrong answers, no errors. `catches.py`: all good. It used to fail now and then on the wrong hotel, on every version: it dropped its answer when a tap timed out. Fixed. All six again in the preview itself.
- Every line of all six in a bubble at four screen setups: none leaves the screen or covers anyone's eyes.
- Lessons 7 to 21 open with the same layout numbers as on `lessons-7-12`. Checked before the bubble change, which only touches lessons with `q` in their `view`.

**Not checked:** a real iPhone, Safari, or the sound by ear. `test/deskwoman.html` no longer lines up with the new desk.
