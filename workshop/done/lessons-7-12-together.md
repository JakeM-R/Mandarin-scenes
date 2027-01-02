# Lessons 7 to 12: new faces in, everything tested together

*31 December 2026, branch `lessons-7-12`. Not on `main`. Waiting for Jake to play the preview and say yes.*

**Preview, private to Jake:** https://claude.ai/artifact/MntAxiWtpSAVgrMgXPptSF (replaces https://claude.ai/artifact/Hn5AvPQuVEcVk5oMdedVsk, which has the old faces and backgrounds). Updated late on 31 December, same link, after his first go. Made with `workshop/preview/build.py`.

## Done

- `faces-simple` (cd2fb7f) merged in a37452b, with the new `head`, `e` and `m` in Lessons 7, 8, 9 and 11 in the same commit. The new backgrounds and Jake's `s`, `w`, `ar` and `back` are unchanged.

## Found and fixed (e80ddb8)

All in `lesson.html`, and only for lessons with a `view`, unless it says otherwise.

1. **Lesson 11's big jacket covered the side of her face, and Lesson 12's dishes were squeezed small.** The counter's side margins were made for the old zoomed-in pictures. They now follow the picture's width (`--off`).
2. **A hard line near the bottom of the screen,** where each picture ends, whenever your words cleared away. The counter's front now carries on down. Its colour is `fill` in each lesson's `view`, which is new.
3. **On a short screen (375 x 667) your words covered the food,** and hid Lesson 9's noodles just as it says to look at them. Tiles, gaps and buttons are a little smaller when there's under 740 px (`#app.sm`). Tiles are still at least 50 px tall.
4. **Tall speech bubbles covered their eyes on a full-screen iPhone,** where the clock takes room. The scene now slides down a little for a tall bubble, and the top of the picture is mirrored above it.
5. **A tall bubble could slide in from under the progress bar.** It now goes straight to its place.
6. **The bill in Lesson 12** touched her bubble and hair. It's smaller.
7. **The progress bar and close button** were hard to see on Lesson 10's pale sky. They have a soft shadow.
8. **Lessons 1 to 6 had gained a soft shadow round the bubbles** that `main` doesn't have. It's now only from Lesson 7 on (`#app.late`).
9. **Every lesson:** tapping another tile just after filling the last gap caused an error nobody would see. That tap is now ignored. The same fault is on `main`.

## Tested, in simulated Chrome

- Lessons 7 to 12 from start to finish at 393 x 852 and 375 x 667, right and wrong answers, and again at 393 x 852 with an iPhone's clock and home bar (59 and 34 px). `play_10_12.py`: all good.
- Everyone close up, eight faces each, at both sizes.
- Every line of every lesson in a bubble, over tall, short and no buttons, at four screen sizes: none leaves the screen or covers their eyes.
- Lessons 1 to 6 against `main`, step by step at both sizes, making the same choices. They match. What differed was rounding nobody can see (up to 12 of 255 on a few dozen pixels) and progress dots caught a moment apart. Eyes, mouths, passers-by and the taxi ride's drawing were left out of the comparison.
- The built preview: all six open, play recordings and move their mouths.

New scripts in `workshop/test/`: `measure.py`, `bubbles.py`, `faces.py`, `compare_main.py`.

## Not checked, or left as it is

- **Not on a real iPhone or in Safari.** Nor has anyone listened to the sound here.
- With four rows of tiles in Lesson 11, the foot of the jacket's stand is behind your words. The jacket isn't.
- Still true from `faces-simple.md`: wide open mouths come close to the chin, and the cook's moustache moves a little.
- `check_lessons.js` reports 14 problems, all in Lessons 19 to 24. None are from this.
- `tools/build.py` hasn't been run. Run it before anything goes to `main`, or phones keep the old version.
- `background-life` wasn't touched. It may clash in `lesson.html` and the lesson files' `view` line.

## After Jake’s first go (31 December, 11:55 pm)

He said: generally good, but the waitress's teeth look weird when she talks, and the food and objects look unnatural in the settings. Fixed with `workshop/art/settle.py`, which remakes everything below. Not approved yet.

- **Waitress:** her lower teeth are gone, and she has none at all while talking. A smile keeps the top row, like everyone else's. Only her own drawing was used: the tongue is stretched to meet the lip, as in her half open mouth. The pictures as they were are in `workshop/art/waitress-teeth/`.
- **Counters in 8, 9, 10 and 12** were thin strips seen almost edge on, while the food was drawn from above, so plates looked propped up on the back edge. The tops are now nearly as deep as Lesson 7's. The back edge, the people and Jake's sizes haven't moved.
- **Food and drink** stand in the middle of the wood, a little flatter, with a shadow where they touch, one falling away from the light, and a faint reflection. Each room tints them (`light`). Four or more are staggered front to back. The big bun is smaller, and the menu lies flat.
- **Lesson 11's clothes** hang from the rails behind her, not on little stands on the counter (`rail`).
- When your words reach high up the screen, things slide back on the counter to stay clear (`--lift`).
- **Checked:** Lessons 8 to 12 from start to finish at 393 x 852 (with and without the clock and home bar) and 375 x 667, though not every lesson at every size after the last small change; `play_10_12.py`, all 37; Lesson 5 against `main`, unchanged.
- **For Lessons 13 to 24:** the pictures of things now have 24 px below the foot for the shadow, so a lesson that shows any (19 does) needs a `view` with `on`. Without it they come out small and too high.
- `background-life` may have its own copies of `bg8`, `bg9`, `bg10`, `bg12` and their `front`s. Run `settle.py` again after joining it; it starts from `workshop/sizing/pics/a/w*.jpg`.

## After his second look (1 January 2027)

He said the empty steamer (9), the steamer (10) and the menu (12) were wrong, and asked for a small piece of paper under the bao buns. Not approved yet. All in `settle.py`.

- **Shadows follow each thing's own round base.** They were flat and at its lowest point, so curved things seemed to hover at the sides.
- **Empty steamer:** the lid leaning in mid-air is gone. What it hid is the steamer's own left half, turned over.
- **Menu:** stands up again, with a shadow along its bottom edge, and a warmer red.
- **Paper** under `i10-bun` and `i10-bigbun`, so it shows in 10 and 12. The two buns on a plate in 12 have none.
- **Lesson 12's light** is less strong, so dishes don't all look the same peach.

## Background movement joined (1 January 2027)

Jake: "all looks good now", except that the background movement wasn't in. `background-life` (7307eb7) is merged in f90dd08. The branch itself wasn't changed.

- Every counter's back edge and everything above it is the same picture it was drawn for, so nothing needed moving. Photographed at 393 x 852 and 375 x 667: all of it stays behind the people and the counters.
- New: Lesson 11's jacket and jumper sway a little with the clothes behind them (`hang` in `lesson.html`). Off with reduced motion.
- `workshop/preview/build.py` now brings the moving pictures along.
- `workshop/test/life.py`: no errors, nothing bad. Lessons 7 to 12 play from start to finish with it on.
- It also adds movement to **Lessons 4 to 6, which are live.** They aren't in this preview, and they change on `main` when this branch goes there.
- `sw.js` is rebuilt. Rebuild it again if anything changes before `main`.

## Live (1 January 2027)

Jake: "Yes put everything live". Lessons 7 to 12, and the movement in Lessons 4 to 12, are on `main`.

- **Lessons 13 to 24 stay closed.** They have no pictures yet, and finishing 12 would have opened 13. `live: 12` in `course.js` stops that. See "Which lessons are open" in `workshop/README.md`.
- **The app on a phone is 34.8 MB,** up from 18.5. Without the limit it would also have held the recordings for 13 to 24.
- **Finishing Lessons 7 to 12 goes back to the room with nothing new,** because their notebook papers and chapter 2's object aren't drawn yet. Finishing one doesn't mark it as seen, so the paper can still arrive later.
- **Checked:** `ways.py`, `notebook.py`, the room, door and list after Lessons 7 and 12, and Lessons 4, 8 and 12 with no internet.
