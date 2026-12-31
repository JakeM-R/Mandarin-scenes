# Life in the background, Lessons 4 to 12

*31 December 2026, branch `background-life`, from `lessons-7-12` at 1cc0ba4.* Jake chose each thing on a private page (https://claude.ai/artifact/2zgvmC3HiYVBhan4VM2jgi) over two looks, with notes. His answers are in its database: `life/answers`, `life/round2`, and `life/round3` for the last fixes.

## What's in the app

| Lesson | All the time | Between parts |
|---|---|---|
| 4 | Rain and lights on the bridge, at the taxi rank only | A cat runs behind the driver: a chance of a half before "Goodbye", and again at the final goodbye. So never more than twice, never close together, a different cat each time |
| 5 | Curtain stirs, clock ticks | A guest passes the back room |
| 6 | | The wall light flickers once; someone looks through the peephole before the door opens |
| 7 | | Shoppers; a sparrow on the awning |
| 8 | Leaves, steam | A cat outside the door sits, then goes back |
| 9 | Lamps, steam | A flame flares behind the pot |
| 10 | | A bicycle; birds |
| 11 | Bulb, clothes, moths | |
| 12 | Lanterns | A waiter crosses, twice at most: four different trays, and every other time empty-handed |

Cut by Jake: rain at the hotels, headlights on the airport windows, the umbrella, the car at the wrong hotel.

## How it works

- **`life.js`** draws it all on one canvas, `#life`, inside `#pan` after `#shut`. The person and the counter are drawn after `#pan`, so nothing can pass in front of them. `a/life5`, `8`, `9`, `11`, `12.webp` are the cut-out pieces.
- **When:** `cue` in `life.js` says what each moment sets off. `lesson.html` only calls `alive(...)`: `arrive`, a break's number, `meet`, `ok` (a right answer in the last conversation), `open`, `end`.
- **The longest ones** (the cat in 8, the birds, the sparrow) only happen in the opening lines or while you're alone with the "Walk out" button. Nothing starts while he's asking; like Lesson 1's travellers, whatever has started finishes.
- **Reduced motion:** the canvas stays empty. **Practice rounds:** none of it runs.
- **To change it:** edit `workshop/life/life.src.js`, then `python3 workshop/life/put.py` and `python3 tools/build.py`. `workshop/life/README.md` has the rest.

## Joining

- `lessons-7-12` has moved on since (the simpler faces). They only touch pictures and `who` numbers, so the one clash to expect is `sw.js`: rebuild it.
- The changes to `lesson.html` are small: the canvas, one script, one CSS rule, and the `alive(...)` calls.

## Checked

- `python3 workshop/test/life.py`: each thing starts at its moment, stops when you leave, stays off with reduced motion, and isn't in other lessons.
- `play.py` for Lessons 5 to 9 and `play_10_12.py` finish with no errors on this version. Lesson 4 was played through just before two small last changes to when things start.
- They mention the speech bubble sitting 10 to 16 px from the top in Lesson 8, and sometimes 10. In Lesson 8 it did the same before this work.
- `workshop/life/shots.py`: pictures of everything partway, at 393 x 852 and 375 x 667.

**Not checked:** a real iPhone.
