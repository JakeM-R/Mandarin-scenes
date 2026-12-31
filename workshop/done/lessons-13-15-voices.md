# Lessons 13 to 15: recording, done

*31 December 2026. Branch `lessons-13-15-voices`, from `lessons-7-12` at 11d8c02. For the main chat.*

## Done

- **All 97 lines recorded** and in `a/`: waitress `zf_086` (31), teahouse owner `zm_025` (30), ticket clerk `zf_022` (36). Mouth movements are filled in in `lesson13.js` to `lesson15.js`. Nothing else in those files changed.
- **`a/station.mp3`**, the only background sound that was missing: a big, echoing ticket hall, 12 seconds, loops without a click. Made entirely by `voice/station.py`. 13 and 14 use `street`, which exists.
- **A few lines from each person:** https://claude.ai/artifact/CxPNRMYneNAPSn3Yr5BtdW (private to Jake). He hasn't listened yet.

## How they were checked

Nobody has listened to them: Claude can't hear. Three speech recognisers did (SenseVoice, Whisper small, Whisper medium), comparing pinyin.

- **95 of 97 were understood by all three.** The other two were understood by two of three: `tk-good` 好，好。 and `tk-yes` 是，是。 Both are very short. Worth a listen, and they're on Jake's page.
- **上海 is right.** I also recorded a deliberate "shenghai" in her voice. In 明天上午去上海，是吗？ all three heard that as a different word (圣海, 盛海), and heard the real one as 上海.
- **前边 and the other 边 words:** the recognisers often write 前面 for 前边, so that counted as understood. Instead I measured the b itself: the lips close, as they don't for an m.
- **Recognisers can't judge tone well,** so I read the pinyin and tones the voice model was given for every line. Corrected: 早上, 不便宜, 上边 (light last syllable, as the app shows), 知道 (the same), and third tones that rise in 不可以买, 买九个 and 我也很喜欢.

## Worth knowing

- **The clerk's six read-backs are all at 0.95 speed,** with the same pauses. The first takes differed in pace, which would have given the mistake away.
- **`tk-hi-s` and `o-14-where-s`** are the natural takes slowed to 0.85, pitch unchanged. Recorded slowly, the last word grew an extra syllable.
- Lines of two or three characters are said several times running with one kept.
- Loudness matches Lessons 7 to 12.

## Tests

- `play_13_15.py`: all good. All three lessons play start to finish with these recordings, right and wrong, on three phone sizes, with stand-in pictures.
- `lessons_13_15.js`: all good.
- `check_lessons.js`: nothing missing or wrong in 13 to 15. What it still lists is Lessons 16 to 24's recordings, pictures, and its known false alarms.

## Not done, and for the main chat

- `sw.js` isn't rebuilt: run `tools/build.py` after merging, or the new sounds won't work offline.
- `bed`: none of these lessons sets one. `station` could have a quiet copy, as `restaurant-bed` does.
- I left `workshop/README.md` alone so two recording chats don't clash. Everything it needs is here.
- Nothing has been tried on a real phone.

## To record again

Copy `workshop/voice/` somewhere outside the repo and run there, with `HF_HUB_DISABLE_XET=1`. As section 9 of the tasks file says, plus `pip install sherpa-onnx cn2an`.

1. `rec13.py` records everything, or only the lines you name. `base13.py` and `dip13.py` go with it.
2. `fix13.py`, `fix13b.py` and `slow13.py` are the second goes at rushed or unclear lines.
3. `REPO=stage python3 station.py` makes the station (create `stage/a` first).
4. `put13.py` copies it all in and fills in the mouths. `hear_page13.py` makes the listening page.

`control13.py` and `shanghai13.py` are the 上海 tests. It needs about 5 GB of memory: run nothing heavy beside it.
