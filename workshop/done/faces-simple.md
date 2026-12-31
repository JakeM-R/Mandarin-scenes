# Simpler faces: stallholder, teahouse owner, cook

*31 December 2026, branch `faces-simple`, from `lessons-7-12` (77ba01f).* **Jake approved all the faces on 31 December, including the points at the end.**

`python3 workshop/art/faces_simple.py` makes all 32 pictures in `a/` (about 2 minutes) and prints the numbers. The lesson files, `lesson.html` and `main` weren't touched.

## Numbers for `who`

Half of body.png's pixels. Change only `head`, `e` and `m`.

| | 07 stallholder, day `st-` | 11 stallholder, night `sn-` | 08 teahouse owner `to-` | 09 cook `ck-` |
|---|---|---|---|---|
| `head` | 42 | 60 | 87 | 88 |
| `e` | 143, 118, 100, 56 | 143, 117, 100, 57 | 152, 139, 89, 53 | 145, 137, 95, 48 |
| `m` | 166, 178, 64, 40 | 166, 178, 64, 40 | 169, 199, 63, 37 | 165, 194, 62, 42 |

- Lesson 11's `alt` in `lesson11.js` doesn't mention a hat, so it still fits.
- The new numbers and pictures must go in together: the old numbers put the new eyes in the wrong place.

## How it was done

- **Bodies:** `st-`, `to-` and `ck-` are the ones in `sizing/pics/a`, same size and place. Two things changed: a thin grey line left round their edges is gone, and so is the grey that filled the gaps between arm and apron. That trims up to about a pixel off the outline. The cook also lost the line between his eyebrows.
- **Night stallholder:** cut from the no-hat portrait. That portrait turned out to be the same size as the hat one; only its sheet of six faces is drawn bigger. So the portrait uses the same scale (0.6058), and her eyes and chin are within 0.2 px of the day body.
- **Her light** is `night()` from `stallholder.py` without the hat rim. It's more orange on the face and bluer on the arms than the flat tint on the sizing page.
- **Lining up:** hat, hair and clothes first, then a small slide so the nose lands on the body's nose, because the heads sit up to 6 px differently on the sheets. The owner's eyes are lined up on his glasses, and the glasses always come from the body.
- **Blinks** change the eyes only. The eyebrows stay still.

## Checked

- All 24 faces close up on their bodies.
- All 24 at 390 x 844 in the real player, with the new places and Jake's sizes. Only the face area changes. These were still pictures of each face, not the lesson playing with sound.

## Not fully happy with

- **Wide open mouths** come close to the chin on both stallholders and the cook. The sheets drop the jaw, but here the jaw stays still.
- **The cook's moustache** moves a little with his mouth, most when delighted or puzzled.
- **Puzzled teahouse owner:** small stray marks by his eyebrows, which are in the drawing. Not noticeable at phone size.
- **A sliver of grey** a few pixels long is left at the top of the gap by the stallholder's left sleeve. It's behind the counter.
- **The cook's body** stops 30 px above the bottom of its picture, as supplied. The counter covers it.
