# What Lessons 10 to 12 need from the player

Written with the lessons on branch `lessons-10-12-writing`, to the same rules as `lessons-7-9-needs.md`. **Build that first: it covers nearly everything here.** `tray`, `served`, `set`, `pick` with a list, `only`, `quiet` and a version's own `task` all mean what they mean there.

**`lessons-10-12-player.patch` is a working version of everything under "Must have".** It goes on top of `lessons-7-9-player.patch`, on `lesson.html` at 87b0dc5. With both, stand-in pictures and stand-in sound, all three lessons ran from start to finish, right and wrong. The player in the repo wasn't edited.

**Don't merge the lesson files into `main` before the recordings and pictures are in,** or before Lessons 7 to 9. They use words, four recordings and pictures from those lessons.

## A bug in the Lessons 7 to 9 patch

**Opening Lesson 7 would overwrite the hotel room number from Lesson 5.** The start page looks for any turn with `pick`, takes it to be the room number, and saves a new one. In Lesson 7 that saves a pair of fruit prices as your room and tells you "You're in room 79". Lessons 10 to 12 crash there. The fix, in `home()`, is in the patch:

    const pk=L.turns.find(t=>t.pick=='hotel');

The tests check that the room number is still the same after every conversation.

## Must have

**1. Load the files.** `lesson10.js` to `lesson12.js`, in `lesson.html` and `lessons.html`.

**2. The bill: `slip` on a version of a turn (Lesson 12).** A list of dishes and what each costs, such as `[['饺子', 30], ['鸡蛋', 20], ['包子', 12], ['茶', 18]]`. Drawn by code as a slip of paper, top right.
- It appears just before she says the total and stays while you answer. It goes when the version has no `slip`, so it's taken away as soon as you point out the mistake.
- **Never show the total.** She says it, and the dishes add up to it.
- Dish names follow the "Show words as" setting. No English, and nothing to tap.
- On a short phone it gets smaller, so it doesn't cover the tiles.

**3. An ending that depends on what you did (Lesson 11).** `txt.met` can be `{ by: 'deal', full: …, some: …, low: … }`: show the one named by the saved value `deal`.

**4. Practice rounds.** Leave out turns marked `here: 1`. They only make sense with something on the table in front of you.

## Should have

- **Walking away (Lesson 11).** An answer with `away: 1` is you saying 再见 and leaving. Slide the picture sideways, as if you'd turned to go, then back when she calls 好，好！ It works without it.
- **Sold (Lesson 11).** When you buy the jacket, a small bounce or a paper bag. Optional.

## For the pictures chat

- **Lesson 10: Li Ming stands behind a table for the first time.** He needs `front10.png` drawn over him, and early light from the left. `lesson10.js` has no `who`, so he's in his usual place until it gets one: `desk: 'front10.png'` plus his own positions.
- **Lesson 11:** the stallholder in night light, with `front11.png`. The clothes stand to one side of her face, not in front of it. There can be two side by side.
- **Lesson 12:** `front12.png`. Up to six things on the table at once (dumplings, buns, teapot, cup, water, and the dish you never ordered), so they have to shrink to fit the width.
- `who` in Lessons 11 and 12 holds the desk woman's numbers as stand-ins.
- **Background sound:** `street` for 10 and 11 (Lesson 7's `market` would suit 11 better, if it's made). `restaurant` for 12 is new, and it matters: nobody else is drawn, so the sound has to make the place busy.

**Pictures used:** `i10-bigbun`, `i10-bun`, `i10-eggs`, `i10-fruit`, `i10-steamer`, `i10-plate`, `i11-small`, `i11-big`, `i11-jumper`, `i12-dumplings`, `i12-buns` (two on a plate), `i12-eggs`, `i12-plate`, `i12-pot`, `i12-cup`, `i12-water`, `i12-menu`. From Lessons 8 and 9: `i8-teacold`, `i9-noodles`, `i9-rice`.

**The rice is needed after all.** `lessons-7-9-needs.md` says it isn't, because nobody serves it there. In Lesson 12 it's one of the dishes you never ordered.

**Check these by eye:** the big bun and the small one side by side, because Lesson 10 depends on seeing the difference. The same for the two jackets.

## What's on the table, and when

**Lesson 10,** teaching:

| Part | When | Table |
|---|---|---|
| 1 | He tells you what there is | `i10-steamer`, `i10-eggs`, `i10-fruit` |
| 3 | 大包子 | `i10-bun`, `i10-bigbun` |
| 3 | You've asked for two | `i10-bigbun` twice |
| 4 | He's ordered eggs anyway | `i10-eggs`, then empty once you send them back |
| 4 | You've said what you like | `i10-bigbun` twice |

**Lesson 10,** final conversation:

| Turn | Table |
|---|---|
| `morning` | Empty |
| `menu` | `i10-steamer`, `i10-eggs`, `i10-fruit` once you've asked |
| `days` | Empty: you're waiting for the food |
| `check` | Two `i10-bigbun`, or only one. Or whatever you agreed to: `i10-eggs`, `i10-fruit` or `i9-noodles`. Then two `i10-bigbun` once you've put it right |
| `tasty` | The same until you answer, then `i10-plate` |

**Lesson 11,** teaching: `i11-small` when she finds you a jacket, `i11-big` once you've asked for a bigger one, and `i11-big` while you bargain.

**Lesson 11,** final conversation:

| Turn | Table |
|---|---|
| `again11` | Empty |
| `look` | `i11-small` once you've asked to look |
| `size` | `i11-small`, then `i11-big` when you say it's too small. Buy the small one and it stays |
| `more` | Your jacket and `i11-jumper` |
| `bye` | Empty |

**Lesson 12:**

| Turn | Table |
|---|---|
| `menu` | `i12-menu` once you've asked. Still there while you order |
| `size` to `coat` | Empty |
| `eat` | Everything at once: `i12-dumplings` or `i9-noodles`; `i12-buns`, or two `i10-bun` if you agreed to small ones; `i12-pot` and `i12-cup`, or `i8-teacold`; `i12-water` if you asked for it; and one dish you never ordered: `i12-eggs`, `i9-rice`, `i10-fruit`, or whichever of the dumplings and noodles you didn't choose. Send that back and it goes |
| `howmuch` | `i12-plate`, and the stray dish if it's still there |
| `bill` | The same, plus the slip. `i12-plate` alone once the mistake's put right |

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 10 | A paper napkin in Li Ming's writing: 鸡蛋, 水果 and 面条儿 crossed out, 大包子 with a tick | He ordered for you, and got it wrong. He's written it down for next time. | 好，我们都吃包子！, `l10-all` |
| 11 | The jacket's price tag, with the first price crossed out | She named a price, and you talked about it. | 便宜 in 不贵！很便宜了！, `s-11-low` |
| 12 | The restaurant bill, with one line crossed out | There was a dish on it you never ordered. | 对不起，对不起！, `x-sorry` |

The tag and the bill can show the real ones: `deal` and `bill` are in what `set` saves, if the main chat decides to keep them. Otherwise fixed ones will do.

## Testing

- `node workshop/test/check_lessons.js`, in the version on `lessons-7-9-writing`, passes with all twelve lessons in one folder, apart from missing recordings and pictures. I didn't change it, so nothing clashes. On this branch alone it complains about words from Lessons 7 to 9.
- `node workshop/test/lessons_10_12.js` checks what that one doesn't: word lists against the course plan, no answer with two outcomes, every line said somewhere, and bills that add up before and after.
- `python3 workshop/test/play_10_12.py` plays all three: 6 full run-throughs and 36 final conversations, right, wrong and in between. It fetches Lessons 7 to 9 from their branch if they aren't in yet, so run `git fetch origin lessons-7-9-writing:refs/remotes/origin/lessons-7-9-writing` first. Allow 15 minutes.
- `node workshop/lines-10-12.js` rewrites the recording list from the lesson files.
