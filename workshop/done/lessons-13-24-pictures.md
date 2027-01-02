# Lessons 13 to 24: pictures, faces and the player

*2 January 2027, branch `lessons-13-24-pictures`, from `sizes-13-24` with `main` and `wang-lan-singing` joined. Not on `main`. `live` is still 12, so nobody can open these lessons. Jake said to carry on with this after setting his sizes, including the laptop call and the walk to the door. **He hasn't seen it yet.***

**Preview, private to Jake:** see the link at the bottom. Made by `workshop/preview/build.py`.

## What's here

- **People,** `python3 workshop/art/people_13_24.py`: `wd-` waitress on her day off, `tc-` teahouse owner with `tc-point`, `tk-` clerk, `ct-` cook travelling, `ln-` Li Ming indoors, `nc-` newcomer, `sa-` and `sb-` strangers. Same size and place as on the sizing page. Numbers for `who`: `people_13_24.json`.
- **Places and dishes,** `python3 workshop/art/places_13_24.py`: `bg13` to `bg23`, `front15`, `front19`, `front23`, Lesson 18's three closer views, `i19-` fish, duck, greens, soup, and `walk23-*`, the walk to the door.
- **Lesson files:** `view`, `who`, `map`, Lesson 16's clock (`ck`) and 22's `sign`, all at Jake's sizes. English in 17 and 23 as agreed in `sizes-13-24.md`. No Chinese line or recording changed.
- **Lesson 24** uses Lesson 1's whole hall, its glass and its planes.

## New in the player (`lesson.html`)

| | |
|---|---|
| `who.box` | a picture wider than 390 (the cage and the pointing hand) |
| `who.soft`, `who.size` | how the bottom edge fades; someone's own size when several people share a lesson |
| `who.screen` | someone on a laptop (17). The screen shows 李明 until you answer. `freeze`: his picture stops on the four lines where he mishears you |
| `walk` | across your room, the knock, up to the door as it opens (23). Before the first part and before the final conversation. He's drawn into the doorway at his size |
| `sign`, `rain`, `close`, `label` | refitted from `lessons-22-24-player.patch`, which is finished with |
| Tapping places | measured from the whole picture when there's a `view` |
| The small station clock | now top right, so it doesn't sit on the painted one |

`tools/build.py` keeps the new people and the walk off phones until their lessons open. **`sw.js` isn't rebuilt.**

## Checked, in simulated Chrome

- Every face on its body, close up. Every lesson at 393 x 852 and 375 x 667, with buttons and with tiles.
- `play_13_15`, `play_16_18`, `play_19_21`, `play_22_24`: all pass but one. **Run them one at a time:** several at once makes them miss taps.
- **The one that fails fails on `main` too:** Lesson 18, "send her the wrong way and nobody says so".
- Lessons 1 to 4 against `main` with `compare_main.py`: people and places are in the same spots. 16 of about 1,160 compared moments differed, each a single picture among matching ones. I took those as timing and didn't chase them. 5 to 12 weren't compared.

**Not checked:** a real iPhone, or Safari.

## For whoever merges

- The notebook's paper for 17 should be a pad by the laptop, and for 23 a note pushed under the door (`rewards-7-24`).
- Lesson 23 shows nothing on a table: `i12-dumplings` and `i23-flask` are only talked about.
- Lesson 21 still has an empty table. A teapot and cup would be nice: see `lessons-19-21-needs.md`.
- Lesson 18's three close views are enlarged almost three times, so they're softer than the street.
- `front23.png`, `bg17` as a hotel room and the two `l23-door-` pictures aren't needed.

## Link

https://claude.ai/artifact/5exumR42GN2rj2fjUtQb7K
