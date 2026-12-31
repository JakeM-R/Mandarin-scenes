# What Lessons 19 to 21 need from the player

Written with the lessons on branch `lessons-19-21-writing`, from `lessons-7-12` (73401bc). The player in the repo wasn't edited.

**`lessons-19-21-player.patch` is a working draft of everything under "Must have".** It goes on `lesson.html` and `lessons.html` as they are at 73401bc: `git apply workshop/lessons-19-21-player.patch`. With it, Jake's pictures roughly cut out and stand-in sound, all three lessons ran from start to finish, right and wrong, at 390 × 844 and on small phones. Lessons 1, 2, 4 and 6 still ran too. Not on a real phone.

**It doesn't include what Lessons 16 to 18 need.** It only loads their files, for their words. That patch no longer applies to 73401bc by itself, because Lessons 13 to 15 changed the same lines. Both touch the `WHO` line, `turn()` and the results page.

**Don't merge the lesson files into `main` before the recordings and pictures are in,** or before Lessons 7 to 18.

## Must have

**1. Load the files.** `lesson19.js` to `lesson21.js`, in `lesson.html` and `lessons.html`.

**2. Several people at one table (Lesson 19).** `people` and a turn's `who` are Lesson 18's. New here:
- **`seat` on a person** means they sit together instead of taking turns to walk on. It's their place, left to right. `s` is their size next to the others and `y` how far down they sit, because each portrait is drawn at a different scale.
- **`table` on a part or a turn** says who's there. Anyone new walks in, anyone missing walks off, and the rest move up.
- **Who's speaking comes from the recording's name:** `w-` Wang Lan, `t-` the driver, anything else Li Ming. They're lit, the others are dimmer, and the bubble sits over them. So one line can be answered by somebody else, as when all three react.
- **`who` on a turn or a beat** is who you're talking to when nobody has spoken.
- The results page uses each person's `name`: "Wang Lan said".
- Buttons say "Meet them again" and "Show me the words" (`they: 1`).

**3. Answers with no fixed list: `read` on a turn (Lesson 20).** A function given what you said. It returns an outcome like any in `r`, plus `e`, its meaning in English, or nothing if it makes no sense. `r` is looked at afterwards. Families can't be listed: there are too many true answers.

**4. A version chosen from what's been said: `which` on a turn (Lesson 20).** Returns the version and its hints. Used with `only`, the turn is skipped when there's no such version, so nobody is asked about a person they haven't named.

**5. Tiles that don't run out: `many` on a turn (Lesson 20).** For 二十二, or 我有 twice.

**6. Hints that are only examples: `eg: 1` on a turn.** "For example: 四口人。" instead of "Say…". A wrong answer there doesn't cost words a stroke in the notebook.

**7. Save `fam` and `famask`.** They join the list in `save()`. Everything else these lessons set (`gf`, `mix`, `thinks`, `gfsaid`, `fn`, `recap`, `recapok`, `job`, `clue21`, `g21`, `bro21`, `b21`, `fin21`, `m21`) only matters inside a lesson.

**8. An ending worked out from several things: `txt.met` can be a function** of the saved data.

**9. A recording with your name in it: a clip ending in `-!`.** `l19-!` plays `l19-n-jake`, or `l19-hi2` if your name isn't one that can be said.

**10. 他 and 她 count as the same in a conversation.** They sound the same, so picking the wrong one isn't a mistake.

**11. `edge` on `who`:** how far down the picture things on the table stand. 62% here.

## Should have

- **Chatter behind them.** Nobody else is drawn, so the sound has to fill the room.
- **More life in the others:** in the draft they blink and nothing else. They could look pleased when something funny is said.

## Pictures

| File | From | Notes |
|---|---|---|
| `bg19.jpg` | `l19-dinner-table` | All three lessons. The sides are cropped to 780 × 1688 |
| `front19.png` | the same | From the table's back edge, 57% down, to the bottom |
| `ln-*` | `l19-liming-indoors` and its faces | The usual eight. **Lesson 23 needs him too** |
| `i19-fish`, `i19-duck`, `i19-greens`, `i19-soup` | `l19-sharing-dishes` | The empty rice bowl isn't used here |

- **Wang Lan and the driver are the files already in `a/`.** Nothing new.
- **Tea in Lesson 21** uses `i12-pot` and `i8-tea`.
- `e` and `m` for Li Ming are his Lesson 1 numbers, as stand-ins. `s` and `y` for all three are by eye.

**What's on the table, and when**

| Lesson | When | Table |
|---|---|---|
| 19 | Until Li Ming comes back with the driver | Empty |
| 19 | `who19` | Fish, duck |
| 19 | `glad19` | Fish, duck, greens, soup |
| 20 | Throughout | Empty |
| 21 | Teaching, part 1 | Teapot, cup |

It would be nice to keep the teapot and cup through all of Lesson 21. The player clears the table for each new step, so that needs a default for a whole lesson.

## Sound

`dinner`: a warm restaurant room with voices, for all three. Lesson 12's `restaurant` would do if it's too much to make.

## For Lesson 24

- **`fam`** is a list from `gege`, `jiejie`, `didi`, `meimei`, `haizi`, `baba`, `mama`, always in that order. Only people the learner said they have.
- **`famask`** is one of them, or `null`. `null` if they named nobody, and missing if they've never reached that question. A brother, sister or child if they named one, or else a parent.
- Playing Lesson 20 again replaces both.

## For Lesson 22

- In Lesson 21 Wang Lan asks you to tea **tomorrow**, at the time she finishes work. Lesson 22 is another evening, so they don't clash, but she can mention the tea.
- She's a **teacher**, she's 哥哥 and 妹妹's sister, and she has no children. Li Ming has a girlfriend Wang Lan has never met.

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 19 | A photo of the four of you round the table, with Li Ming's eyes shut | Everyone already knew you. Only Li Ming was surprised. | 大家吃吧！, `l19-fin` |
| 20 | A napkin with your family drawn on it as stick figures. Draw it from `fam`; if it's empty, you and a cup of tea | She drew them while you talked. | 好，我知道了！, `w-20-got` |
| 21 | The bill for dinner, creased from being pulled at, signed 王兰 | Two people fought over it. Somebody else paid. | 他们太慢了！我给钱了！, `w-21-paid` |

## Testing

- `node workshop/test/lessons_19_21.js`: words against the course plan, one outcome for every answer, tones of 一 and 不, what comes back, and hundreds of families, including none.
- `python3 workshop/test/play_19_21.py`: six full run-throughs and about 60 final conversations. Add lesson numbers to play only those. Allow 20 minutes.
- `node workshop/lines-19-21.js` rewrites the recording list.
- **`check_lessons.js` has some false complaints about these:** it doesn't know 不认识 or 上 as made of taught words, or `{N}` as a tile. Everything else it says is missing recordings and pictures.
