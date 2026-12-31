# Pictures for Lessons 7, 10 and 11

`stallholder.py`, `places_7_10_11.py` and `things_10_11.py`, in `workshop/art/`, make everything here. `python3 workshop/test/shoot_7_10_11.py FOLDER` photographs it in the real player at 375, 390 and 430 wide. The lesson files and `lesson.html` weren't edited: **`git apply workshop/lessons-7-10-11-player.patch` makes every change below.**

## Numbers for `who`

`back: 1180 / 1688` and `cross: 345` are right for all three.

| | 07 stallholder `st-` | 10 Li Ming `lm-` | 11 stallholder `sn-` |
|---|---|---|---|
| `under`, `lean` | 16, 1.06 | 38, 1.06 | 16, 1.06 |
| `head` | 39 | 2 | 39 (new) |
| `e` | 129, 104, 131, 52 | leave out | as Lesson 7 |
| `m` | 156, 168, 78, 39 | leave out | as Lesson 7 |
| `desk` | `front7.png` | `front10.png` | `front11.png` |
| New | | `li: 1` | `tall: 233` |

- **Lesson 11 uses `sn-`, not `st-`.** It's the same cut-out and faces, lit by the bulb. `light` on its own only dims her; this keeps her face warm and her sides blue.
- **Lesson 10 needs a `who` now**, for the table. `lm-` is Li Ming in early light. Keep `under` at 38: any higher and a long bubble goes off the top of a 375 x 667 phone.

## Two small changes to the player

1. **Clothes beside her, `tall` (Lesson 11).** The tray draws everything 74px tall, which makes a jacket doll-sized. With `tall`, things are that high in her own pixels and stand at the sides: the first on the left, a second on the right. Neither touches her face. One CSS rule after `#tray img`, one line in `dress()`. `dress()` runs before `root()` exists, so it sets the property itself.
2. **`li: 1`.** Practice rounds take any lesson with a `who` to be someone else's and drop his replies. `mine=!X.who||X.who.li` keeps Lesson 10's.

**It clashes with `lessons-19-21-player.patch` in one place:** both change `dress()`. Whichever goes in second, add that line by hand: `$('tray').classList.toggle('tall',!!WHO.tall);$('app').style.setProperty('--tall',WHO.tall||0);` after `$('desk').hidden=!WHO.desk;`.

## Files, all in `a/`

- Places: `bg7.jpg`, `bg10.jpg`, `bg11.jpg`, with `front7.png`, `front10.png`, `front11.png` drawn over the person. The fruit, crates and leaves are in `front7.png`. The clothes rails are only in the background.
- People: `st-`, `sn-` and `lm-`, each with `body`, `eyes1`, `eyes4`, `eyes5`, `mouth2` to `mouth5`.
- Things: `i10-bigbun`, `i10-bun`, `i10-eggs`, `i10-fruit`, `i10-steamer`, `i10-plate`; `i11-small`, `i11-big`, `i11-jumper`. The breakfast things are sized like Lessons 8, 9 and 12: 74px tall, standing 3px above the bottom.

## Changed from the originals

- All three have more at the top, awning or sky, because the table has to land at 1180.
- The small bun is half as wide as the big one.
- The clothes' crossbars and the pole above each collar are gone, and the pole below is shorter.
- The steamer's steam is whiter and squashed to fit 74px.

## Checked, and not

- With the patch, Lessons 7, 10 and 11 ran from start to finish at 390 x 844 and 375 x 667, and `play_10_12.py 10 11` passed. Not on a real phone.
- Lesson 10's speech bubble is close in colour to its pale sky. The words are clear, the bubble's edge is faint.
- `tools/build.py` hasn't been run, so `sw.js` doesn't list these files yet.
