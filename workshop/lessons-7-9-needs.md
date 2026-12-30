# What Lessons 7 to 9 need from the player

Written with the lessons on branch `lessons-7-9-writing`. The player wasn't edited. **`lessons-7-9-player.patch` is a working version of everything under "Must have"**, made in a scratch copy of `lesson.html` at 87b0dc5 (`git apply workshop/lessons-7-9-player.patch`). With it, stand-in pictures and stand-in sound, all three lessons ran from start to finish, right and wrong, and Lessons 4 to 6 still did. Take it or rewrite it. It hasn't been designed: the money is plain coloured buttons.

**Don't merge the lesson files into `main` before the recordings and pictures are in.** The room and the notebook count a lesson as made once its file is there. The lessons also don't play on today's player: paying has no tiles to fall back on.

## Must have

**1. Load the files.** `lesson07.js` to `lesson09.js`, in `lesson.html` and `lessons.html`.

**2. Things on the counter: `tray`.** A list of pictures standing on the counter in front of the person, left to right, bottoms on one line. New ones fade in, ones that stay don't move.
- On a beat: shown when the beat starts. No `tray` means an empty counter. `served` is what it changes to as the person says the `then` line.
- On a turn, a version of a turn, or an answer: replaces what's there. No `tray` means leave it alone. `tray: []` clears it. The version's own `tray` beats the turn's.
- When an answer has `then`, the new version's `tray` appears before its line is spoken.
- Never shown in practice rounds.

**3. Paying: `pay: 1` on a turn, `k: 'pay'` for a beat.** You tap notes of 1, 5, 10 and 20 kuai, take one back by tapping it, then "Put it down". The answer comes back as Chinese, such as 十八块, and is looked up in `r` like any other, so nothing else changes. 60 kuai is the most you can put down.
- On a turn, "Say something" opens the ordinary tiles, so you can say 请再说一遍. Then you're back to the money, and the price is said slowly.
- A beat has `sum`, the right amount, and no "Say something". Wrong means it says what you put down, and you hear the price again.
- Say "That's 12 kuai. Listen again." Never show the right number.
- Paying right isn't saying it, so it shouldn't give the number words a stroke in the notebook.

**4. Carrying things from one turn to the next.**
- `set` on an answer saves values, such as `{ teas: 2, waters: 1 }`. They only matter within the lesson, so don't add them to `save()`.
- `pick` can be a list. The saved values are joined with dots: `['goal', 'teas', 'temp']` finds version `tw.2.h`.
- `only: 1` on a turn: skip it if there's no version for what's saved. Lesson 8 uses it when nobody wants water.
- `keep` and `pick` already work between turns.

**5. A mistake nobody mentions: `quiet: 1` on an answer.** It counts as not right first time, but there's no red note and no wrong sound. The person says their line and the conversation goes on. It's what already happens in Lesson 4 when you agree to the wrong hotel. The results page still shows it with the better answer, which is where you find out.

**6. A task for each version.** `task` on a version replaces the turn's. Lesson 8 can't be played without it, because what you're ordering changes.

**7. `why` on an answer.** Shown in place of "You said…", without "Say it again" after it.

**8. A line said twice.** When an answer has `asked` and only one line in `say`, the player says it, then says it again as the question. Say it once. Lessons 1 to 6 have no answer like this.

**9. Hurt feelings.** `mood` on a right answer, and `tm` on a beat, are the face for the line that follows. The cook looks `puzzled` when you say 太辣了, not happy. If the pictures chat can make him look hurt instead of puzzled, better still.

**10. Positions and voices.** `who` in all three holds the hotel owner's numbers as stand-ins. Background sounds are named `market`, `teahouse` and `kitchen`; silence would do.

## What's on the counter, and when

**Lesson 7:** nothing. The peaches and pears are in the background picture. The money is on your side of the screen.

**Lesson 8,** teaching:

| Part | When | Counter |
|---|---|---|
| 2 | He brings you a cold tea nobody asked for | `i8-teacold` |
| 3 | You said 茶 and no number | `i8-pot`, then `i8-tea` when you say 一杯茶 |
| 3 | 两杯茶 | `i8-tea` twice |
| 3 | 一杯茶和一杯水 | `i8-tea`, `i8-hotwater` |
| 3 | You ask for cold water | `i8-tea`, `i8-water` |

**Lesson 8,** final conversation:

| Turn | Counter |
|---|---|
| `order`, `temp`, `find` | Empty |
| `tea` | What you asked for: one or two `i8-tea`, one or two `i8-teacold`, or `i8-pot` |
| `water` | Your tea, now right, plus `i8-hotwater` for each water you ordered. `i8-water` once you've asked for it cold |
| `bill`, `pay` | Stays |

**Lesson 9:**

| Where | Counter |
|---|---|
| Part 1, 没有饺子 | `i9-steamer`, empty |
| Part 3 | `i9-noodles` |
| `sold` | `i9-steamer` |
| `chilli` | Empty |
| `taste`, `water` | `i9-noodles` |
| `pay` | `i9-empty`, `i8-water` |

**Pictures used:** `i8-tea`, `i8-teacold`, `i8-water` (cold), `i8-hotwater`, `i8-pot`, `i9-noodles`, `i9-empty`, `i9-steamer`. If the pictures chat uses other names, change them in the lesson files. The milk and the rice are only talked about, so they aren't needed.

**Check these by eye:** cold tea and hot tea differ only by steam, so the steam has to be clear at phone size. The same goes for hot and cold water. On a small phone, a tall bowl must not cover the cook's face.

## Should have

- **Lesson 7: show which fruit is which.** When a turn's words are about 这个, glow the peaches; for 那个, the pears. The text says it either way.
- **A 50 note** would look natural in the row, but isn't needed. The highest price is 59.

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 07 | A paper fruit bag, with the price in pencil | You found out both prices, and paid in cash. She gave you one for nothing. | 这个不要钱, `s-gift` |
| 08 | The teahouse bill | He brought exactly what you asked for. You put it right. | 您的茶, `o-tea` |
| 09 | An order slip, with 饺子 crossed out | The dumplings had sold out. The noodles were “not spicy”. | 我的菜非常好吃, `z-proud` |

`words` in each lesson is ready for the notebook. 不要 is in Lesson 8's list but you hear it in Lesson 7, in 不要钱.

## Testing

- `node workshop/test/check_lessons.js` now also checks Lessons 7 on: every combination that can be saved has a version, every hint is an accepted answer, every amount matches its line, and no word is used before it's taught. It lists missing recordings and pictures once each. `-v` adds answers that can't be built from the tiles.
- `workshop/test/play.py` can pay, and plays Lessons 7 to 9. It needs item 3.
- `node workshop/lines-7-9.js` rewrites the recording list from the lesson files.
