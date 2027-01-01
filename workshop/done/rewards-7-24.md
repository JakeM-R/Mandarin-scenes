# Rewards for Lessons 7 to 24

Branch `rewards-7-24`, from `main` at a26b992, with `main` at fa2ddab (the new look of Lessons 1 to 6) joined in. 1 January 2027. Everything asked for is built. Waiting for Jake's yes before it goes to `main`.

Jake's private page, which runs the real room and notebook: https://claude.ai/artifact/FXeyC3Wjkd7BGtcLhdryUZ

## Done

- **All 18 papers,** in the new file `papers.js`. Names, lines and recordings follow the "For the notebook" tables. Exceptions are under "Changed from the tables".
- **The red paper lantern** for chapter 2, in `rewards.js`. It hangs between the window and the bookshelf, is lit at dusk, at night and in rain, and swings a little when tapped. Up close it plays 您好！想吃什么？ (`x-hi`). Its dashed outline replaces the teacup's.
- **Li Ming's umbrella** for chapter 3, by the door. Plays 我到了！我在这儿！ (`l18-arrived`). When it's raining outside there are drips under it.
- **A framed photo of Li Ming and Wang Lan** for chapter 4, on the bookshelf by the window. Plays 再见，王兰！ (`l24-fin`) and 我们也很高兴！给我们打电话！ (`w-24-wetoo`). `workshop/room/photo.py` makes the picture from the lessons' art.
- The dashed outlines for chapters 3 and 4 now match.
- **People who have already finished** get the papers without replaying. Anyone who'd finished a chapter is shown its object once.
- **Lessons 13 to 24 stay hidden.** `live` is still 12. Raising it shows their papers, the umbrella (18) and the photo (24), and saves their recordings, with nothing else to do.
- **A new paper's chapter now comes first** when you come back from a lesson. Before, a chapter 2 paper opened below all of chapter 1.
- **A small bug fixed in `index.html`:** with all four chapters finished, two stray dashed outlines showed (clock and photo).

## Not done

- Nothing is live. The main chat merges this when Jake says so.

## Approved by Jake

- The umbrella and the photo, chosen from pictures on 1 January, and the lantern as an idea before this started.
- Not yet: how the lantern looks, the finished umbrella and photo, or any of the 18 papers.

## Showing what really happened

| Paper | Shows | To show the real one, save |
|---|---|---|
| 15, train ticket | The real ticket, the line under it and the recording, from `ticket` | Already saved |
| 20, drawing | Only the people named, from `fam`. Nobody named: you and a cup of tea | Already saved |
| 24, boarding pass | The name you typed | Already saved |
| 07, fruit bag | Fixed: two for 18 | `unit` and how many |
| 08, teahouse bill | Fixed: one hot tea, one cold water, 26 | The order and its total |
| 11, price tag | Fixed: 120, then 90 | `deal`, and the price itself |
| 12, restaurant bill | Fixed: the eggs came off | `bill` |
| 13, shopping list | Fixed: eight eggs | `eggs` |
| 16, platform ticket | Fixed: 8:30 | The clock's time |
| 18, street map | Fixed: the ring is round the supermarket | `here` |

These would join the list in `save()` in `lesson.html`, which this chat was told not to change.

## Changed from the tables

- **19:** the photo shows the other three, with your cup on the table, not four people. Nobody knows what the learner looks like. It reuses the lesson art of Li Ming, Wang Lan and the driver. Li Ming's indoor pictures (`ln-`) aren't cut out yet, so he's in his coat and scarf: swap `body.png` and `eyes1.png` in `papers.js` once they are.
- **20:** the line is "She drew it while you talked", not "drew them", because there may be nobody else in it.
- **15:** if you agreed to a wrong ticket, the line under it says what you'd asked for.

## Checked

- `workshop/test/papers.py`: 221 checks at 393 x 852 and 375 x 667. Every paper opens in view and plays its table's recording, every kind of ticket and family works, and so do all three objects, the lantern at four times of day, an older saved copy and playing offline. Every Chinese character is in the app's font.
- The older tests still pass: `rewards.py` (key, paintings, cat), `notebook.py`, `ways.py`, `roomfixes.py`, `room.py`.
- Chinese on the papers uses only words the course teaches, in ordinary short forms. Nobody who speaks Chinese has read them.

## Unsure of

- **Not tested on a real iPhone,** only simulated Chrome. On a slow computer with no graphics chip, the lantern made each frame about an eighth slower. Worth checking that the room still turns smoothly.
- **08** is written top to bottom, right to left, as an old teahouse bill would be. It's the hardest to read for a beginner.
- On the smallest phone, the "Hear" link under some papers sits at the very bottom edge and needs a small scroll.
