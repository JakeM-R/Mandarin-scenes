# What Lessons 13 to 15 need from the player

> **Changed 31 December: the clerk in Lesson 15 is drawn now** (Jake). `who.none` and `who.at` stay in the player for the phone in Lesson 17. New pictures: `tk-*` (the usual eight), a closer `bg15.jpg` with no grille, chair or screen where she sits, and `front15.png`, the counter and lower window frame drawn over her. Give the main chat her numbers for `who`.

Written with the lessons on branch `lessons-13-15-writing`, from `lessons-7-12`. `tray`, `slip`, `set`, `keep`, `pick`, `quiet` and `then` all mean what they already mean.

**`lessons-13-15-player.patch` is a working version of everything under "Must have"**, for `lesson.html` and `lessons.html` as they are at 9ef7543 (`git apply workshop/lessons-13-15-player.patch`). With it, the painted places, rough cut-outs and stand-in sound, all three lessons ran from start to finish, right and wrong. The player in the repo wasn't edited. Take it or rewrite it.

**Don't merge the lesson files into `main` before the recordings and pictures are in.**

## Must have

**1. Load the files.** `lesson13.js` to `lesson15.js`, in `lesson.html` and `lessons.html`.

**2. Tapping a place: `map` on the lesson, `tap: 1` on a turn, `k: 'place'` for a beat.**
- `map` has the left, top, width and height of each place, as a percentage of the background. Its keys are Chinese: `去超市`, `去书店`. A tapped place comes back as that answer and is looked up in `r` like any other.
- While you're choosing, the picture shrinks until its whole width shows, and each place gets a soft white outline. No words on them. The person stays, because in Lesson 14 you have to see his hand.
- On a turn, "Say something" opens the ordinary tiles, as with money. You can ask to hear it again, or say where you're going.
- A beat has `a`, the right place, and `see`, what to say about each wrong one.
- Tapping right isn't saying it, so it shouldn't give words a stroke in the notebook.
- Results say "You went", not "You said".

**3. Going there: `see` on an answer.** The person steps out of view, the picture moves in on the place you tapped, and one English line says what's there. Then you're back. It never says "wrong".

**4. Being somewhere: `near` on a version of a turn.** The same close-up, but it stays while you answer, with nobody in front of you. The person comes back before they reply. Lesson 13 uses it at the shop door and at the egg shelf.

**5. Pointing: `point: 'left'` or `'right'`, on a beat, a version, or the third thing in an `ear` line; `tp` for the line after a beat.** Swaps the body picture for `tc-point.png` and turns it over to point right. Without it, he's standing. `who.point: 1` says this person has one.

**6. Nobody there: `who.none` and `who.at` (Lesson 15).** No person. Speech bubbles come from `at`, the round grille in the glass, and the picture shifts so it's in the middle.

**7. The ticket is saved.** `ticket` joins the list in `save()`. It's `ok`, `city`, `day`, `half`, `back` or `oneway`. `book`, `err`, `wc`, `eggs`, `way` and `li` only matter inside a lesson.

**8. Asking again: `slow: 1` on a version** plays its line at the slow speed, so these lines don't need a second recording.

**9. Two characters for the fonts: 北 and 京.** They're missing from both Chinese fonts in `fonts/`. Everything else in these lessons is there. Until they're added, 北京 shows in the phone's own font.

## Should have

- **The ticket covers the speech bubble** when the tiles are up in Lesson 15. It's drawn with `slip`, top right. Lower or smaller would fix it.
- **A little birdsong** when the owner's on screen.

## For the pictures chat

- **`bg13.jpg` and `bg14.jpg` must keep the full width of the painting.** The restaurant and the small shop reach its edges, so cropping the sides would cut off places you tap. I scaled each painting to 780 wide, put it at the top, and filled the space below with more pavement. `map` is measured from that. If you place them differently, change the numbers.
- **`bg15.jpg`:** the same way, full width. The grille is 55% across and 42% down. The board above the window stays blank.
- **Waitress on her day off: `wd-`** (`wt-` is her in uniform). The usual eight files.
- **Teahouse owner outdoors: `tc-`,** the usual eight, plus **`tc-point.png`**, the same size and with his head in the same spot, so the eyes and mouth fit both. Don't make a turned-over copy: the app does that.
- Neither stands behind anything, so there's no `front13.png` or `front14.png`.
- `who` in 13 and 14 holds the driver's numbers as stand-ins.
- **Nothing on a counter, in a hand or on a table is needed** for any of the three.

## What's where

| Lesson | Place | What it's for |
|---|---|---|
| 13 | Supermarket | Behind the small shop. The toilet, sometimes. The water and the eggs, always |
| 13 | Small shop | In front of the supermarket. The toilet, sometimes. The towels |
| 13 | Restaurant | Where she works. The toilet, sometimes |
| 13 | Park gate | "Behind the restaurant". The toilet, sometimes |
| 14 | Hospital, bookshop, shop | Li Ming's in one of them. It changes |

## For Lesson 16 (the other chat, or the main one)

**Assume the ticket is right, as planned. Nothing in Lesson 16 has to change.** If you agreed to a wrong one, it gets put right on the way to the platform. One line of English before Lesson 16's own opening does it, chosen by `ticket`:

| `ticket` | Line |
|---|---|
| `ok`, or nothing saved | None |
| `city` | Your ticket said Beijing. The man at the gate sighed, and changed it. |
| `day` | Your ticket was for yesterday. The man at the gate sighed, and changed it. |
| `half` | Your ticket was for the afternoon. The man at the gate sighed, and changed it. |
| `back` | Your ticket brought you home before lunch. The man at the gate sighed, and changed it. |
| `oneway` | Your ticket didn't bring you home at all. The man at the gate sighed, and changed it. |

So a wrong day never means a missed train. The main chat can add this when both sets are in.

**For Lesson 18:** the buildings are where these lessons say. Hospital left, bookshop upstairs and shop downstairs on the right (14). Supermarket behind the small shop on the right, restaurant and park gate on the left (13).

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 13 | Her shopping list, in her handwriting: 鸡蛋, and the number she wanted | She wanted eggs. She won't buy them where she works. | 谢谢！饭店的鸡蛋太贵了！, `x-13-thx` |
| 14 | A map he drew: every word right, every arrow wrong | He knew the way. You only had to ask the right question. | 知道。, `o-14-know` |
| 15 | The train ticket | Shanghai in the morning, back in the afternoon. | 明天上午去上海，明天下午回来，是吗？, `tk-r-ok` |

The ticket could show the one you really got: `ticket` is saved. The list needs a fixed number unless `eggs` is saved too.

`words` teaches 前边, 后边, 左边, 右边, 上边 and 下边 whole, where the plan lists 前, 后, 边, 左, 右, 上 and 下. Nobody says them alone here, and the notebook counts whole tiles. 回来, 上海 and 北京 are extra entries.

## Testing

- `node workshop/test/check_lessons.js` passes, apart from missing recordings and pictures. I didn't change it.
- `node workshop/test/lessons_13_15.js` checks words against the plan, that no answer has two outcomes, that every place has something there, that his hand is wrong three times in four, and that the ticket always matches what she said.
- `python3 workshop/test/play_13_15.py` plays all three, right, wrong and on three phone sizes. Add lesson numbers to play only those. Allow 15 minutes.
- `node workshop/lines-13-15.js` rewrites the recording list from the lesson files.
