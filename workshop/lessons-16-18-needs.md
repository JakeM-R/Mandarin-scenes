# What Lessons 16 to 18 need from the player

Written with the lessons on branch `lessons-16-18-writing`, which starts from `lessons-7-12` (9ef7543). The player in the repo wasn't edited.

**`lessons-16-18-player.patch` is a working draft of everything under "Must have".** It goes on `lesson.html` as it is on `lessons-7-12`: `git apply workshop/lessons-16-18-player.patch`. With it, Jake's pictures roughly cut out and stand-in sound, all three lessons ran from start to finish, right and wrong, at 390 × 844 and on small phones. Lessons 1, 4 and 6 still ran too. It hasn't been designed.

**Don't merge the lesson files into `main` before the recordings and pictures are in,** or before Lessons 13 to 15.

## Must have

**1. Load the files.** `lesson16.js` to `lesson18.js`, in `lesson.html` and `lessons.html`.

**2. The station clock: `clock` on a beat, a turn or a version (Lesson 16).** `'9:30'` sets it. Hands are drawn by code on the blank face: centre 23% across and 24.5% down.
- **It runs for real,** second hand and all. While there's a question about the time it waits before the next minute, so half past nine stays half past nine however long you take. `'go'` lets it run on.
- **It must always be readable.** When the tiles come up the picture slides up and the painted clock leaves the screen, exactly when it's needed. The draft shows a small copy at the top left. The lesson can't be played without something like it.
- Nothing about the clock is written on screen or read out.
- **By eye:** the small copy overlaps what's left of the painted clock. It could be tidier.
- `px: 22` on the lesson shifts the picture so the whole clock shows.

**3. A voice and no face: `who: { none: 1, at: [62, 56] }` (Lessons 17 and 18).** Nobody walks in. The speech bubble comes from `at`, across and down the picture. It's the same as Lesson 15's clerk, with the same names, so build it once.

**4. A phone that rings: `ring` on the lesson.** Played before the conversation when nobody's there. Lesson 17 has `ring` (it rings, you pick up). Lesson 18 has `ringout`, the tone you hear when you call someone. The draft doesn't play `ringout` yet: it belongs at the start of the turn `ring`, and an incoming ring at the start of `notthere`.

**5. More than one person: `people` on the lesson, `who` on a turn (Lesson 18).** `sa` and `sb` are the strangers, `phone` is Li Ming's voice, `lm` is Li Ming himself. When it changes, the first walks off and the next walks on. **Lesson 19 needs this too,** with several at once.
- `plain: 1` means one picture, with no eyes or mouth. Both strangers have only a `body.png`.
- `they: 1` makes the buttons say "Meet them again". The results page needs who said each line: "She said", "He said", "Li Ming said".
- An answer that isn't listed gets that person's own 什么？: `sa-what`, `sb-what`, or Li Ming's `what`.

**6. Places in Lesson 18** use `places` and `at`, which Lesson 4 already has. Nothing new.

## Pictures

| File | From | Notes |
|---|---|---|
| `bg16.jpg` | `l16-platform` | |
| `ct-*` | `l16-cook-travelling` and its faces | New name, so he doesn't overwrite Lesson 9's `ck-`. He stands in the open, so no `front16.png`. `who` holds the driver's numbers as stand-ins |
| `bg17.jpg` | `l17-hotel-room` | The phone is 62% across and 56% down |
| `bg18.jpg` | `l18-street-night` | |
| `bg18-super.jpg` | the same, cut closer | 2.95 times. Left edge 46% across, top 33% down |
| `bg18-shop.jpg` | the same, cut closer | 2.95 times. Left edge 66%, top 36% |
| `bg18-hosp.jpg` | the same, cut closer | 2.9 times. Left edge 20%, top 27% |
| `sa-body.png` | `l18-stranger-1` | Blue umbrella |
| `sb-body.png` | `l18-stranger-2` | Black umbrella |

- **Cut the three close views from the full-size original,** not from `bg18.jpg`. `workshop/test/play_16_18.py` has the exact numbers. Each must plainly show one place: in the shop's, some of the supermarket still shows behind it, so check by eye.
- **Li Ming at the end of Lesson 18 is his usual picture,** slightly darker (`light: .8`). No new art.
- **Nothing is held or on a table in any of the three.** The dumpling in Lesson 16 is only talked about.

## Sound

| Name | What | Lesson |
|---|---|---|
| `platform` | A station | 16 |
| `hotelroom` | A quiet room. Silence would do | 17 |
| `ring` | A phone ringing beside you | 17, and 18 when he rings back |
| `ringout` | The tone when you call someone | 18 |
| `rain` | Light rain on a street | 18 |

**Li Ming on the phone should sound like a phone:** narrower and slightly crackly, but every word clear. Lines marked `"phone": true` in the recording list. The mishearing in Lesson 17 depends on the line being bad.

## Beside Lessons 13 to 15

I read `lessons-13-15-writing` (97015e3) once these were written, and made them agree. All three of my lessons pass their checks with those files in the folder.

- **The two player drafts change some of the same lines,** so the second one won't apply by itself. Both need somebody who can't be seen, and I used that chat's names for it (`none` and `at`).
- **Whole words:** 前边, 后边, 左边, 右边 and 回来 are single tiles here, as they are there.
- **Their line about the wrong ticket** ("The man at the gate sighed, and changed it") fits before Lesson 16's opening. Nothing in Lesson 16 needs to change for it.
- **饭店 is also the restaurant on that street.** So in Lesson 18 your hotel is 中国饭店, by name, in the task and the hints. 饭店 alone still counts.
- **The toilet moves about in Lesson 13,** so in Lesson 18 any building is a right answer.
- **The hotel is behind the bookshop.** I added that. Nothing in Lessons 13 and 14 says otherwise.

## For the notebook

| Lesson | Paper | Line under it | What it plays |
|---|---|---|---|
| 16 | A platform ticket, with the time punched through it | His watch said one thing. The station clock said another. | 我有二十个饺子！, `z-16-twenty` |
| 17 | The pad by the hotel phone: 十点 and 书店 crossed out, 七点 and 饭店 underlined | A bad line, and a good plan. | 晚上见！, `l17-see` |
| 18 | A street map gone soft in the rain, with a ring round where he found you | You were lost, and you said where you were. | 我到了！我在这儿！, `l18-arrived` |

The map can ring the real place: `here` is in what the lesson saves (`super`, `shop` or `hosp`).

## Testing

- `node workshop/test/lessons_16_18.js`: words against the course plan, one outcome for every answer, hints that work, times that add up, and what comes back.
- `python3 workshop/test/play_16_18.py`: 6 full run-throughs and 49 final conversations. Allow 10 minutes. For Jake's pictures, first run `git fetch origin art-7-24:refs/remotes/origin/art-7-24`.
- `node workshop/lines-16-18.js` rewrites the recording list.
- **`check_lessons.js` complains on this branch,** because Lessons 13 to 15 aren't here and their words count as not taught. With their files in, one complaint is left: it doesn't know `{N}`, your name, as a tile. The fix is to skip words starting with `{` in `chars()`.
