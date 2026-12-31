# Lessons 7 to 12: new faces in, everything tested together

*31 December 2026, branch `lessons-7-12`. Not on `main`. Waiting for Jake to play the preview and say yes.*

**Preview, private to Jake:** https://claude.ai/artifact/MntAxiWtpSAVgrMgXPptSF (replaces https://claude.ai/artifact/Hn5AvPQuVEcVk5oMdedVsk, which has the old faces and backgrounds). Made from e80ddb8 with `workshop/preview/build.py`.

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
