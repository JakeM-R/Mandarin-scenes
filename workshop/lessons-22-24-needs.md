# What Lessons 22 to 24 need from the player

Written with the lessons on branch `lessons-22-24-writing`, from `lessons-7-12` (73401bc). `tray`, `set`, `keep`, `pick`, `quiet`, `then`, `later`, `people`, `who` and `txt.met.by` all mean what they already mean. The player in the repo wasn't edited.

**`lessons-22-24-player.patch` is a working draft of everything below, and of what Lessons 16 to 18 asked for.** The Lessons 16 to 18 patch no longer applies by itself, because Lessons 13 to 15's changes are in `lesson.html` now. I merged the two by hand, then added mine. It goes on `lesson.html` and `lessons.html` as they are at 73401bc: `git apply workshop/lessons-22-24-player.patch`. If you've already merged the Lessons 16 to 18 player your own way, take only the four things under "New".

**Don't merge the lesson files into `main` before the recordings and pictures are in,** or before Lessons 19 to 21.

## New

**1. A word on a painted board: `sign: ['电影院', 34, 28, 33, 7]` (Lesson 22).** The word, then left, top, width and height as a percentage of the background. Written in code, inside `#pan`, in the course's own handwriting font. It moves with the picture.

**2. Rain: `rain: 1` on a turn (Lesson 22's last).** Thin falling lines over the background, and the `rain` sound from Lesson 18 for two seconds before the turn. It stops when the lesson starts again. The draft's rain is plain: it could be prettier.

**3. The closing lines: `close` on the lesson (Lesson 24).** Shown after the last goodbye and before the results, one at a time, the way `arrive` shows the opening. The third value plays that plane from `sky`. The person walks off first. **This is how the course ends, so give it room.** The draft has no sound under it. Something quiet would help.

**4. Things standing on your blanket (Lesson 23).** Nothing new in the player: `desk: 'front23.png'` and `tray` do it. See the pictures below.

## Small changes that came with them

- `fade: 1` now works for somebody in the open who has no `back`. Wang Lan needs it in Lesson 24, or she ends in a straight line.
- `label` on each of `people` is who the results page says was speaking: "Li Ming said", "Wang Lan said", "She said".
- Both are in the draft.

## From Lesson 20, for Lesson 24

- It reads `famask`: one of `gege`, `jiejie`, `didi`, `meimei`, `haizi`, `baba`, `mama`.
- **Anything else, or nothing at all, plays the version `none`.** She asks what time you get home. That works because every other version is marked `later`, so none of them can come up by chance.
- **`famask` has to be cleared if someone plays Lesson 20 again and names nobody.** Lesson 24 doesn't check it against `fam`.
- `fam` and `famask` need to be in the list in `save()`.

**Never saved beyond the lesson:** `need` and `got` (23), `lin` and `nc` (24).

## Pictures

| File | From | Notes |
|---|---|---|
| `bg22.jpg` | `l22-cinema` | **Keep the full width, as for `bg13` and `bg14`.** The posters are near the edges, and the lesson is about which one you want. My rough version cut them. `sign` is measured from mine, so check it |
| `bg23.jpg` | `l23-hotel-room-grey` | Lines up with `bg17` |
| `front23.png` | New, simple | **The only new picture asked for.** Your own blanket along the bottom: a white sheet folded over the red one, in the painted bed's colours, with a clear background. `play_22_24.py` draws a stand-in, so the shape is there |
| `i23-flask.png` | `l19-sharing-dishes`, bottom right | Remove its shadow |
| `nc-*` | `l24-newcomer` and its faces | The usual eight |
| `ln-*` | `l19-liming-indoors` and its faces | **If the Lessons 19 to 21 chat has another name for him, use theirs** and change `who.img` in `lesson23.js` |
| `i12-dumplings.png` | Lesson 12 | Already on that list |

- `who` in Lesson 23 and `nc` in Lesson 24 hold Li Ming's numbers as stand-ins.
- Wang Lan in Lesson 22 has her Lesson 6 numbers, with `back: .6` and `cross: 131`. It looked right with the board above her.
- Lesson 24 uses the hall, Li Ming and the window frames exactly as in Lesson 1.

**On your blanket, in Lesson 23's conversation:**

| Turn | What's there |
|---|---|
| `wrong` to `doctor` | Nothing |
| `food` | `i12-dumplings`, once you've said you can eat a little |
| `flask` | `i23-flask`, and the dumplings too if you said yes to all twenty |
| After `flask` | What you said yes to. If you turned him down, the flask goes |

## Sound

| Name | What | Lesson |
|---|---|---|
| `street` | Exists | 22 |
| `rain` | Asked for by Lesson 18 | 22 |
| `hotelroom` | Asked for by Lesson 17 | 23 |
| `noise` | Exists, the hall in Lesson 1 | 24 |

**Five lines are sung.** They're marked `sung` in the recording list, with the tune in numbers. The words are ordinary ones, so say them with the model, then move each syllable to its note. The tunes are made up for this, so there's nothing to license. "Badly" has to be plain on a phone speaker: that's the joke, and it's the only clue.

**`wang`, `hiwang`, `younot` and `yes2` in Lesson 24 are Li Ming's recordings from Lesson 1.** Use the same files. It only works if it's the same voice saying the same thing the same way.

**The newcomer** is about 25 and has just landed. She should sound careful and a little unsure. If the voice is fluent, slow her down. Her seven greetings are for the names people can be called.

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 22 | A cinema ticket, with a raindrop across the ink | She'd seen it once. She wanted to see it again. | 我看了一遍，还想再看一遍！, `w-22-again` |
| 23 | A note he left by the bed: 休息！, and 喝热水！ underlined twice | He was worried. He said it was nothing. | 没事，没事！, `l23-nothing` |
| 24 | Your boarding pass home. On the back, in his writing, 王兰 crossed out and your name under it | He knows exactly who you are. | 再见，王兰！, `l24-fin` |

`words` is ready in all three. Lesson 24 has none.

## After Lesson 24

- The results page offers "Meet them again" and "Back to your room". There's no next lesson, so nothing points on.
- **The room's reward for chapter 4** should probably be the first thing you see when you go back.

## Testing

- `node workshop/test/lessons_22_24.js`: words against the course plan, one outcome for every answer, hints that work, and every catch: all four pairs of films, every way through the three offers, every name she could have, and that she never says a word from after Lesson 3.
- `python3 workshop/test/play_22_24.py`: 7 full run-throughs and 67 final conversations. Give it a lesson number to play one. Allow 40 minutes for all of it.
- `node workshop/lines-22-24.js` rewrites the recording list.
- **`check_lessons.js` complains on this branch** that words from Lessons 19 to 21 aren't taught yet, that nothing saves `famask`, and about `{N}` and the newcomer's three names. The first goes when those lessons are in. The rest are harmless: `famask` needs Lesson 20 to save it with `set` or `keep`, and names aren't taught words.
