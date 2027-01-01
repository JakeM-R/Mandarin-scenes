# Lessons 1 to 6: the new look goes live

*1 January 2027, branch `lessons-1-6-live`, then `main`. Jake said yes to both parts.*

## What went live

- **Lessons 1 to 6** with whole pictures at Jake's sizes: `sizes-1-6` (ad4361b) merged into `main` (a26b992). Only `sw.js` clashed, and it was rebuilt. What changed in the lessons: `sizes-1-6.md`.
- **Lesson 7** at person 110, background 111 (`s: 1.1, w: 1.11`). Lessons 8 to 12 aren't changed.
- `live: 12` and `tools/build.py` are as they were on `main`. Lessons 13 to 24 stay closed, and 469 files only they use stay off phones.
- **Build `scenes-2096f55913`:** 770 files, 35.8 MB on a phone (34.8 before).

## Checked, in simulated Chrome at 393 x 852 and 375 x 667

- Measured sizes match Jake's in 1 to 7, and the photographs were looked at. Lesson 7: no gaps at the sides, fruit on the counter, no bubble over her eyes.
- Lesson 6: the picture goes from 1.14 to 1.24 screens wide as the door opens, and Wang Lan, in Jake's full drawing, fades in with it.
- Lessons 1 to 7 play from start to finish, right and wrong answers, no errors. `catches.py`, with the wrong hotel: all good.
- Every line of 1 to 7 in a bubble at four screen setups: none off the screen or over anyone's eyes.
- Lessons 8 to 12 against the old `main`, the first 45 seconds of each: the same, apart from one progress dot caught a moment apart.
- `life.py`: no errors. What moves in 4 to 12 was photographed partway, and is where it belongs.
- `ways.py`, `notebook.py`, `rewards.py`, `room.py`: all good. Finishing Lesson 12 doesn't open 13.
- Updating from the version that was live (`scenes-7f2df110dd`): the button appears, all saved progress is kept, and all 12 lessons then open with no internet.
- Nothing in the app asks for `desk3.png`, `front5.png` or `front6.png`.

## Tests fixed

- **`compare_main.py` compared nothing** after this merge, and still looked like a pass ("compared 0 different 0"). It told screens apart by two values that `lesson.html` now writes differently.
- `bubbles.py` stopped with an error on Lessons 1 to 6.

## Not checked, or left as it is

- A real iPhone, Safari, or the sound by ear.
- **Lesson 6 opens with a flash of the open door,** under a second, before the shut one fades in. It was already live before this and isn't changed.
- `test/deskwoman.html` still points at the old desk picture. It isn't part of the app.
