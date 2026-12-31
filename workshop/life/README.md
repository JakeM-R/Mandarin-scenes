# What moves in the background, Lessons 4 to 12

What it is, when each thing happens and how to join it: `workshop/done/background-life.md`. This folder is where it's made.

- `life.src.js`: draws everything, on one canvas inside `#pan`, over the place and under the person and the counter. `V` lists each lesson's things: `q` goes on all the time, the rest play once with `LIFE.play(key)`. Coordinates are the picture's own pixels.
- `cut.py`: cuts out the lamps, lanterns, leaves, curtain, bulb and clothes and fills the wall behind them. Makes `a/life<N>.webp` and `art.json`.
- `python3 workshop/life/build.py OUT`: the private page. It runs the real player. Publish OUT as a private artifact with a database.
- `python3 workshop/life/shots.py OUT FOLDER`: photographs everything partway at 393 x 852 and 375 x 667, and checks reduced motion, errors and saving.
- His answers are in the database under `life/answers`: `a07cat` is `keep`, `less` or `cut`, `n07cat` is his note. No answer means he hasn't chosen.
- **Second look, 31 December:** seven things changed after his first notes (`CH` in `shell.html`). His answers to those are in `life/round2`, and to the last three in `life/round3`; everything else keeps its answer from `life/answers`. The driver's cat runs at most twice: turn 0 is the sleek one, turn 1 the fluffy one.

- `python3 workshop/life/put.py`: writes `/life.js` from `life.src.js`. Run it, then `tools/build.py`, after any change.

Jake's page: https://claude.ai/artifact/2zgvmC3HiYVBhan4VM2jgi (private to him).
