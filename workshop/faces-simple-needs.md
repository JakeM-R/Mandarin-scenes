# New faces: stallholder, teahouse owner, cook

Jake had these three redrawn more simply. Their bodies are cut out. Their eyes and mouths are not, so they can't blink or talk yet.

| | Lessons | Letters | Portrait, in `workshop/art/` | Six faces | Body, already cut out |
|---|---|---|---|---|---|
| Stallholder, day | 7 | `st-` | `l7-stallholder-simple` | `l7-stallholder-simple-faces` | `workshop/sizing/pics/a/st-body.png` |
| Stallholder, night | 11 | `sn-` | No hat: `l11-stallholder-nohat` | `l11-stallholder-nohat-faces` | None yet. `sn-body.png` there has the hat on: use it only for position and light |
| Teahouse owner | 8 | `to-` | `l8-teahouse-owner-simple` | `l8-teahouse-owner-simple-faces` | `workshop/sizing/pics/a/to-body.png` |
| Cook | 9 | `ck-` | `l9-cook-simple` | `l9-cook-simple-faces` | `workshop/sizing/pics/a/ck-body.png` |

## What to make, in `a/`

For each one, replacing the old files of the same name: `body`, `eyes1`, `eyes4`, `eyes5`, `mouth2`, `mouth3`, `mouth4`, `mouth5` (all `.png`).

The six faces run: top row 0 calm, 1 blink, 2 slightly open; bottom row 3 wide open, 4 delighted, 5 puzzled. The number in a file's name is the face it comes from.

## Rules

- **Keep each body's size and position exactly.** 780 x 910, person where they are now. Jake set his sizes against these bodies.
- `workshop/art/stallholder.py` did all this for the old stallholder: cut-out, lining up, light, eyes, mouths. Copy its method.
- Line faces up on hat, hair and clothes, never on the parts that move.
- Roughly, the owner's sheet needs to be 1.94 to 1.97 times bigger to match his portrait, and the cook's 1.70 to 1.72. Almost no turning.
- Eyes and mouths must have the same light and colour as the body, with no visible edge.
- The cook: no line between his eyebrows, in the body or the eyes.
- Night stallholder: she's drawn bigger in her no-hat portrait than in the hat one, so don't reuse the scale. Match her eyes, chin and shoulders to `sn-body.png`, so she's the same size and in the same place as by day. Light her with `night()` from `stallholder.py`, without the bright hat rim.
- Only touch `a/` pictures, `workshop/art/` and your notes. The hub chat edits the lesson files and the player.
- Don't push to `main`.

## Numbers the hub needs

For each: `head`, `e`, `m`, as in `workshop/pictures-8-9-12.md`. Half of body.png's pixels.
