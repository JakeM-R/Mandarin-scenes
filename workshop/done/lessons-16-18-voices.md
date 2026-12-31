# Lessons 16 to 18: recording, 31 December 2026

Branch `lessons-16-18-voices`, from `lessons-7-12` (11d8c02).

## Done

- **All 123 lines recorded,** in `a/`, with their mouth movements in `lesson16.js` to `lesson18.js`: cook `zm_096` 34, Li Ming `zm_010` 63, first stranger `zf_004` 8, second stranger `zm_058` 18. The script says 124 and 35 for the cook. The list has 123 and 34, and nothing in it was left out.
- **Six sounds:** `platform`, `hotelroom`, `rain` and `rain-bed` (12 seconds each, they loop without a jump), `ring` (3 seconds, two rings) and `ringout` (4 seconds). All made by code, so free of any licence. `rain` and `hotelroom` are ready for Lessons 19 to 24.
- **`bed: 'rain-bed'` is set in `lesson18.js`.** Nothing else in the lesson files changed apart from the mouth movements.
- **A page to hear them:** https://claude.ai/artifact/VGbTDBkZFv4G2pLDb1953U (private to Jake).

## Checks

- **Every finished file was heard by two Mandarin speech recognisers, and both wrote all 123 lines word for word.** The fast lines were heard slowed down, with the pitch kept.
- **上海** came out right in all of them, for the cook and for Li Ming.
- **The fast lines** are 1.55 times normal speed (one of them 1.49), with hardly a gap between the two sentences.
- `node workshop/test/lessons_16_18.js`: all good. `check_lessons.js` has no complaints about 16 to 18.
- **All three lessons play through with the recordings in:** `play_16_18.py`, 6 full run-throughs and every final conversation, right and wrong, all good.
- **Not checked by a person.** Claude can't hear. Speech recognition is weak on tone, so tones were checked in what the model was given, and by measuring the pitch of 喂.

## Tones corrected

The model's dictionary got these wrong. They're in `FIX` in `rec16.py`.

| Words | Now |
|---|---|
| 喂 on the phone | wéi, rising. The dictionary says wèi |
| 我也喜欢, 我也很忙 | 也 rises |
| 中午很忙 | 午 rises |
| 给我打电话, 我给你打电话 | 我 and 你 rise before 打 |
| 六点五十分 | 点 rises, as it already did in 九点五十分 |

## For the main chat

- **The player never plays `ringout`.** It only plays a lesson's `ring` when nobody can be seen at the start, and Lesson 18 starts with a person. It belongs at the start of the turn `ring` in Lesson 18. `ring` belongs at the start of `notthere`, and Lesson 18 doesn't load that sound yet, so add it to the files. The player was not changed here.
- **The phone sound is gentle on purpose.** A narrower one swallowed the m in 忙, and 明天忙吗 was heard as 明天晚晚.
- Li Ming's last three lines in Lesson 18 have no phone sound, because he's there in person.
- Pictures were stand-ins in the play test.

## Unsure

- 中午忙吗？ was the hardest line. It was said after 今天, which was then cut off.
- Slow lines are only 10 to 30% longer than the natural ones, which is what the speeds in the lines file give.

## To record again

In a copy of `workshop/voice/` outside the repo, after `pip install sherpa-onnx` on top of section 9's list:

1. `rec16.py "Li Ming" zm_010 [line names]` records and checks.
2. `fix16.py "Li Ming" zm_010 line names` tries more takes, and asks for the exact words. Run it after `rec16.py` has recorded the natural version of any slow line.
3. `verify16.py` hears every finished file again.
4. `sounds16.py` makes the sounds.
5. `put16.py` copies it all in. `hear_page16.py` makes the page.

**Worth using for the other recording chats:** these scripts use SenseVoice and Paraformer (through `sherpa-onnx`, free, run here) in place of Whisper. They're quicker and much better on short lines: Whisper called several good takes wrong. Compare the characters as well as the pinyin, as `fix16.py` does: that caught 不晚 said like 不玩, and 七点 like 起点. Run one recording script at a time, or the machine runs out of memory.
