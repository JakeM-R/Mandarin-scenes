# Sizing page for Lessons 13 to 24

*1 January 2027, branch `sizes-13-24`, started from `sizes-1-6` (ad4361b). Not on `main`. Nobody is cut out or animated.*

**The page, private to Jake:** https://claude.ai/artifact/DomqK8pqpLn7nkHqMUBxMn. The same one as for Lessons 1 to 12, and it opens on Lesson 13. How it's made: `workshop/sizing/README.md`.

## His sizes

**He finished on 1 January, 3 pm.** Read from `sizes/real`, version 249. Lessons 1 to 12 are unchanged. *Left* means nothing was saved, so it stays where it started.

| Lesson | Who | Saved as | Person | Saved as | Background |
|---|---|---|---|---|---|
| 13 | Waitress, day off | `s13` | **130** | `w13` | 100, left |
| 14 | Teahouse owner, both poses | `s14` | **125** | `w14` | 100, left |
| 15 | Ticket clerk | `s15` | **75** | `w15` | **100** |
| 16 | Cook, travelling | `s16` | **140** | `w16` | 100, left |
| 17 | Li Ming on the laptop | `s17` | Not set. Starts at 100: his head is 62% of the screen's height | `w17` | Not set |
| 18 | Woman | `s18a` | **130** | `w18` | 100, left |
| 18 | Man | `s18b` | 115, left. **Ask him:** he may not have opened it | | |
| 19 | Li Ming | `s19l` | **100** (`s: .86`) | `w19` | 100, left |
| 19 | Wang Lan | `s19w` | **105** (`s: .987`) | | |
| 19 | Driver | `s19d` | 100, left (`s: .82`) | | |
| 20 and 21 | Wang Lan | `s20` | 115, left | `w20` | 100, left |
| 22 | Wang Lan | `s22` | **120** | `w22` | 100, left |
| 23 | Li Ming, indoors | `s23b` | Not set. The old scene's `s23` was 105 | `w23b` | Not set. Ignore `w23` |
| 24 | Li Ming | `s24l` | **125** | `w24` | **119** |
| 24 | Wang Lan | `s24w` | 115, left. **Ask him** | | |
| 24 | Newcomer | `s24n` | **Not set.** He didn't find her: she's behind a button over the sliders | | |

## What he said, 1 January

- **Ticket clerk:** the style is wrong. Redraw, simpler.
- **Cook in travelling clothes:** doesn't look like his simple self from Lesson 9. Redraw.
- **Teahouse owner:** he asked if this matches the one in the teahouse. It doesn't: same man and jacket, but the old wrinkled face. Both poses need redrawing from `l8-teahouse-owner-simple`.
- **Lessons 17 and 23 change (Jake, 1 January).** See the next section.
- **His sizes were set against the old drawings.** Fit each redraw to the same scale and eye height as below, and his numbers still hold.

## Lessons 17 and 23, rethought by Jake

**Jake's:**

- **The room in the menu is your hotel room.** No lesson may show a different room as yours. So `l17-hotel-room`, `l23-hotel-room-grey` and the two `l23-door-` pictures aren't used.
- **17:** you're at a desk in the library, and Li Ming rings you on your laptop, like FaceTime.
- **23:** he isn't in your room. You open the door, look out and see him.

**How 23 starts (Jake, 2 January, from a screen recording of the menu).** Exactly the menu's own move: you're across your room with the shut door, the coat and the slippers in view. "Someone's knocking." You tap "Open the door" and walk up to it as it swings open, and Li Ming is in the hallway where the lessons would be.

- It's filmed in the menu's real room by `workshop/sizing/room_walk.py`, by day like his recording, at the menu's own speed (1.3 s). Lesson 6's corridor stands outside the door as a wall in the 3D room. 39 steps, 1.3 MB, in `workshop/sizing/walk/`. If the room changes, run it again, then `art_13_24.py`.
- Li Ming isn't in the film. The page draws him into the doorway at whatever size Jake sets, behind the door as it swings, and the last step is exactly the lesson's picture. The code is `walk` in `inside.js`.
- **The player can't do this yet.** It needs `walk` from `inside.js`, or the real 3D room. There's no knock sound yet: the page only says it.
- The lesson file calls it a grey morning. The room is now a bright one, so that line in the picture's description changes.

Every Chinese line and recording stays. Only English text, pictures and `who` change:

| | 17, video call in the library | 23, at your door |
|---|---|---|
| Pictures | `l17-library`. Li Ming indoors (`ln-`) inside the screen, cut off at its edges | The walk to the door, then `w23.jpg`, with `wf23.webp`, the door frame, drawn over him |
| Opening | "The phone by the bed is ringing." becomes "You're in the library, and your laptop's ringing." | "Li Ming has come to see why you aren't at breakfast." becomes "Someone's knocking." |
| Other English | The note "No face to help you this time. Only his voice." goes. "It's a bad line" becomes a bad connection: his picture freezes when he mishears you, which keeps the catch. "Pick it up" becomes "Answer" | "In bed" and "Sit up" become "At the door" and "Open the door" |
| Things | The notebook paper, a pad by the hotel phone, becomes a pad by the laptop | The flask and dumplings aren't shown: he says what they are. The note he left by the bed is pushed under the door |

- **17, where you are:** he asks 你在哪儿？ and you say 我在饭店, which isn't true in a library, and 图书馆 isn't taught. Chinese has no tense, so keep both lines and change the English: "Where will you be?" and "I'll be at the hotel." The task becomes "You'll be back at the hotel by seven. Tell him." The intro's "You're at the hotel" changes the same way. Check `says`, `en` and the results text for the rest.
- **17, sound:** `hotelroom` is playing now. Listen to whether it passes for a library.
- **17, the player** needs one new thing: a person inside a rectangle. What's behind him on the screen is a plain warm wall for now.
- **23, the player:** Li Ming is only drawn to the hips, and he's fixed to the doorway. With no buttons up, his lower edge can show for a moment. Keep the dark strip at the bottom on in this lesson.
- Lesson 18's call stays voice only. You're out in the rain, on your phone.

## The redraws, 1 January, 4 pm

Jake made all of them from `workshop/art/PROMPT-redraws-13-24.md`: clerk, cook, teahouse owner (both poses) and newcomer, as `-simple`, with `-simple-faces`. They're on the page at the same head size as before, so **his sizes still hold**. All match Li Ming now. The clerk's `s15` of 75 was set against the old drawing and looks small: ask him.

- All in `sizes/real`, beside Lessons 1 to 12. 
- People start at the same person's size in Lessons 8, 9 and 12, or at about his average. Lesson 24's hall and Li Ming start at his Lesson 1 sizes.
- **What 100 means for a person:** the player's own size, with the portrait at the scale below. In Lesson 19, 100 is the `s` already in `lesson19.js` (.86, .94, .82), so multiply: 110 for Wang Lan is `s: 1.034`.
- **What 100 means for a background:** the whole painting's width is the screen's width.

**Scales.** `box` in `pics/a/numbers-13-24.json` is where the portrait sits in the player's 390 x 455 box. Cut each person out at the same scale, or his sizes won't mean the same thing. The waitress, teahouse owner, cook and Li Ming were matched to their finished bodies by their faces. The clerk, strangers and newcomer are by eye.

| Portrait | Scale, in that box | Eyes at |
|---|---|---|
| Waitress | .27 | 163.5 |
| Teahouse owner | .305 | 172.6 |
| Clerk | .30 | 125 |
| Cook | .2575 | 167 |
| Woman, man | .28, .29 | hidden |
| Li Ming, indoors | .3725 | 123.3 |
| Newcomer | .26 | 130 |

## Who is too detailed beside Li Ming

Picture: `workshop/sizing/everyone-beside-li-ming.png`. The clerk, cook, teahouse owner and newcomer were. All four are redrawn.

- **Borderline:** the waitress has small eyes, shaded lips and bunched sleeves, but he kept her as she is in Lesson 12 and this matches. The driver has small eyes and lines round his eyes and mouth. He's live in Lesson 4, and sits next to Li Ming in 19.
- **Fine:** everyone else.

## Worked around on the page only

`lesson.html` and the lesson files aren't changed. For the main chat, when it refits the player:

1. **Lessons 22 to 24 aren't loaded by `lesson.html` yet.** The page loads them itself.
2. **`sign` (22):** the page writes 电影院 on the board. On the whole picture it's at 34% across, 22.1% down, 33% wide, 5.5% high, with the picture 2.25 times as tall as it's wide.
3. **`rain` (22) and `close` (24)** aren't shown. They don't affect size.
4. **Tapping places (13 and 14):** `whole()` in the player still works from the old cropped picture (`W0 + 150`, 780 x 1688). With whole pictures it must use the `view`'s `w` and `ar`. The page does. The `map` numbers need scaling to the new picture too: down and height times .9618.
5. **A voice with no face (the phone in 18):** the player shifts the picture to centre the phone, which would leave a gap at the side of a whole picture. The page stops at the picture's edge and points the bubble at the phone instead.
6. **Different sizes for different people (18, 24):** the player has one `s` for the whole lesson. Each of `people` needs its own, and it has to apply when they walk on.
7. **The clock (16):** its height on the picture is set for the longer picture.
8. **The close-up places in 18** show the whole street. They aren't made yet.
9. **Food in 19 and the flask in 23** are left out, because they aren't cut out yet.
10. **Lesson 23's blanket** isn't needed any more.
11. **Everyone in the open** (13, 14, 16, 18, 22) has `q: 1` in the `view`, so a tall bubble doesn't cover their eyes, and stands with their eyes near the horizon.

## Checked, in simulated Chrome

- Every lesson and every button at 393 x 852 and 375 x 667, with the word tiles up and with the words showing, and at very large and small sizes. I looked at the pictures.
- The sliders save, only the one that moved is written, and the sizes come back when the page is opened again. This was with a copy of his database, not the real one.
- Lessons 1 to 12: the same starting sizes, and the person, picture, counter, bubble and buttons are in the same places as on the page before this.

**Not checked:** a real iPhone or Safari.

## Unsure, or not right yet

- **On a short phone (375 x 667), in 21 and 22:** with four rows of tiles and Wang Lan's words showing, the task's text lands on her face. There's no room left. It's fine at 393 x 852. Fewer tiles or a shorter task would fix it.
- **Lesson 16:** the small copy of the clock overlaps the painted one, and on a short phone it covers the start of a long bubble. The needs file already mentions the first.
- **Lesson 19:** if he makes one person much smaller than the others, that person's bubble can cover a neighbour's eyes.
- **Lesson 13 and 14, while tapping:** the player always shows the picture's whole width, so nothing is cut off then, whatever size he picks. The page warns about the size the rest of the time.
- **The clerk** sits inside the window, so above about 115 her hair goes behind the top of it at background 100.
- The waitress keeps her loose strands of hair here. `NOTES-lessons-13-24.md` says to remove them in the real cut-out.
