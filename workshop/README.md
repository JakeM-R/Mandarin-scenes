# Workshop

Source material and working files. Not part of the app: `tools/build.py` leaves this folder out of the offline copy.

- `art/`: original pictures. `desk-bg.png` is the Lesson 3 desk with its front already carried down to the bottom of the picture. `deskwoman-faces.png` is six faces, 2 rows of 3; the faces line up to within about 7 px once each cell is cropped. `wayout.py` made the Lesson 2 background.
- `voice/`: scripts for Li Ming's recordings (Kokoro v1.1-zh, voice `zm_010`). `rec2.py` recorded Lesson 2. `asr3.py` checks clips by speech recognition. Run with `HF_HUB_DISABLE_XET=1`. Paths inside are from the original machine.
- `lesson02/`: background, window frames and voice clips (`voice/clips.json` has each line and its mouth movements, `voice/countries.json` the 43 countries). In `frames2.png`, one upper window pane still needs cutting out so planes show through it.
- `room/index.html`: the first rough 3D room. The one in the app is `room.html`, one folder up from here.
- `test/`: scripts that play the lessons on a simulated phone and check offline use. `room.py` checks the room.
- `plan2.py`: builds and checks the course plan.

## The desk woman (Lesson 3)

`art/deskwoman.py` makes `a/dw-*.png` and `art/desk.py` makes `a/bg3.jpg` and `a/desk3.png`. Try her at `test/deskwoman.html`; `test/shoot_deskwoman.py FOLDER` photographs every expression.

Same files and same rules for showing them as Li Ming. What differs, in the player's CSS pixels:

| | Li Ming | Desk woman |
|---|---|---|
| `#li` bottom | -46px | -16px |
| `.e` left, top, width, height | 138, 71.5, 118.5, 80.5 | 138, 75, 116, 61 |
| `.m` left, top, width, height | 167, 160.5, 68, 42 | 156, 142, 78, 44 |
| Lean-in scale | 1.08 | 1.06 |

- **Layer order:** `#pan` (bg3.jpg), `#li`, then `#desk` (desk3.png), then `#floor`. `#desk` has the same size, position and movement as `#pan`.
- **Lining up the desk:** its back edge is at 1180 of 1688 in `bg3.jpg` and crosses her 345px down her 455px picture, so `--by = min(0, H - tilt - ((455-345)*k - 16) - bh*1180/1688)`. Leave out Li Ming's lower limit (`H-bh`): with a tall answer panel it would pull the desk away from her. The panel covers the gap.
- `#floor` starts lower than his (650px tall, not 704), so the desk front shows.
- `bg3.jpg` has the desk in it but not the plant. No window frames picture is needed unless planes fly past.

## Lesson 3's voice

The desk woman is `zf_099`. `voice/rec3.py` recorded her; `voice/alt.py` made the better take of 没关系. Clips ending `-f` are 1.55 times normal speed, on purpose.

## The room's chosen style

`room/style/` holds the "Painted film" samples: one corner of the room with four window views, and the scripts that painted them (`st2.py` is the modern version Jake chose). They are still pictures. The live room doesn't look like this yet.
