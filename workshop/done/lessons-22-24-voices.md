# Recording Lessons 22 to 24: notes

*31 December 2026, branch `lessons-22-24-voices`, from `lessons-7-12` (11d8c02).*

**Done**

- All 122 lines recorded: Wang Lan 54 (`zf_083`, five sung), Li Ming 47 (`zm_010`), newcomer 21 (`zf_001`). They're in `a/`, with mouth movements in `lesson22.js` to `lesson24.js`. Nothing else in the lesson files changed.
- Every clip was understood, by pinyin, by at least one of two speech recognisers.
- The newcomer is slowed to 0.86 on every line, so she sounds careful.
- Li Ming's four Lesson 1 recordings, and every other reused line, weren't touched.
- `lessons_22_24.js` passes. `play_22_24.py` passes for all three lessons with these recordings, in a scratch copy.
- A page for Jake to hear them: https://claude.ai/artifact/2WSNvi64xgzrVcEPrWNgQ1. **Jake hasn't approved the recordings yet.**

**The play test used the older player.** `lessons-22-24-player.patch` doesn't apply to today's `lesson.html` (all 12 parts fail). The test used `lesson.html` and `lessons.html` from 73401bc, which it was written for. Run it again once the player is refitted. Pictures, `rain` and `hotelroom` were stand-ins.

**The sung lines** (`sing22.py`)

- The model says the words on level tones, then each syllable is stretched and moved to its note. The good ones are within 2 cents of the tune.
- `w-22-songbad`: starts right, flat from the third note, down to half a tone-step and more off, and the last note cracks.
- `w-22-songbad2`: faster, louder, some notes flat and some sharp, last note about two semitones sharp and held.
- `w-24-songbad`: flat on every note by 90 to 450 cents, unevenly on purpose. Evenly flat only sounds like a lower key.
- 好听吗？ is spoken.

**Pronunciation corrected** (`FIX` in `rec22.py`): 也 rises before 很 in 我也很忙; 吃大包子 was split as 吃大 / 包子.

**Least sure of**

- `w-22-listen` (爱！你听！): recognisers kept hearing 爱 as "hey", so it was re-made with a pause added (`retry22.py`).
- `l23-wrong-s` (slow 你怎么了？): the model turns 了 into "lai" when slow, so a clear take was stretched. One recogniser heard 啦 for 了.
- `w-22-songbad`, `w-22-songbad2`, `w-24-songbad`: only a person can say if they're funny.
- Nobody has listened to any of this. The checks are speech recognition and measured pitch, which can't judge tone or feeling.

**Not in this job:** `rain` and `hotelroom` (Lessons 16 to 18 chat), pictures, the player, `tools/build.py`.

**To record again,** from a copy of `workshop/voice/` outside the repo: `rec22.py "Wang Lan" zf_083`, `rec22.py "Li Ming" zm_010`, `SP=0.86 rec22.py Newcomer zf_001`, `retry22.py`, `sing22.py`, then `put22.py`. Add names to `rec22.py` or `sing22.py` to redo only those lines. Run songs one at a time if memory is short. `g2p22.py` prints the pronunciation the model is given. `hear_page22.py FOLDER` makes the page.
