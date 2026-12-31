# Recording Lessons 19 to 21

Branch `lessons-19-21-voices`, from `lessons-7-12` at 11d8c02. For the main chat.

## Done

- **All 121 lines recorded** and in `a/`: Wang Lan 92 (`zf_083`), Li Ming 19 (`zm_010`), driver 10 (`zm_053`).
- **Mouth movements** (`m`) filled in for all 121 in `lesson19.js` to `lesson21.js`. Nothing else in those files changed.
- **`a/dinner.mp3`**, a warm restaurant room, 16 seconds, -28 dB, and **`a/dinner-bed.mp3`**, the same loop at -40 dB. Made by code from voices nobody in the app has. Speech recognition hears no words in it.
- **A page to hear some of them,** private to Jake: https://claude.ai/artifact/RbxXCoT5VrPjpsQDKPeqDd

## Not done, and for the main chat

- **`bed: 'dinner-bed'` isn't set** in the three lessons, because the brief only asked for the file. Add it beside `noise: 'dinner'` if you want the quiet room under the talking.
- **`sw.js` isn't rebuilt.** Run `tools/build.py` after joining, or the new sounds won't work offline.
- The player, `main`, `workshop/README.md` and the task file weren't touched.

## How it was checked

- **Two speech recognisers** (Whisper small and medium) heard every line. For all 121, both matched the script's pinyin. That ignores tone.
- **Tones given to the voice model** were read through for every line. Corrected, in `FIX` in `rec19.py`: 有 rises before 女朋友, 姐姐 and 很多; 也 rises before 很忙; 两口 is liáng kǒu; 知道 ends light, as the lessons write it.
- **Nine lines re-made** by choosing from about 20 takes each. Odd pauses: `l19-all`, `t-19-gfq`, `t-19-gfwhere`, `w-20-sorry`. A word heard with the wrong tone: `t-19-wow`, `w-20-a-didi`, `w-20-c10`, `w-20-s-jiejie`, `w-20-fin` (慢 sounded like 满).
- **Every clip measured** for loudness, speed, pauses, pitch and clipped edges.
- `node workshop/test/lessons_19_21.js`: all good.
- `python3 workshop/test/play_19_21.py`, with these recordings, the player patch and stand-in pictures: all good: six full run-throughs and 69 checks in the final conversations, on a simulated phone. `t-19-gfq` was swapped for a slightly slower take after that run began.
- `check_lessons.js` still has its known false complaints about 不认识 and 上.

## Not certain

- **Nobody has listened to these.** Claude can't hear, so the checks above are all there is until Jake plays them. Not tried on a real phone.
- **Worth a listen:** `t-19-know` (认识，认识！, a little slow), `w-20-fin` (好！他们太慢了！, no pause after 好), `t-19-gfq` (a very short pause before 女朋友).
- Three very short lines sit lower than the rest of Wang Lan's: `w-20-nokids`, `w-20-oh`, `w-21-busyq`.

## Recording a line again

In a copy of `workshop/voice/` outside the repo: `rec19.py "Wang Lan" zf_083 w-20-fin` makes it again; `fix19.py w-20-fin` makes 20 takes to compare; `pick19.py w-20-fin=3_0.94` chooses one; `put19.py` puts everything in the app; `check19.py` measures it. `dinner.py` makes the room. `report19.json` has the take and pinyin kept for each line. Voice model, recognisers and mouth sums together need about 5 GB of memory: run nothing heavy beside them.
