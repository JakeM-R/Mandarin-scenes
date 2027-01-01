# Wang Lan's singing, made again: notes

*1 January 2027, branch `wang-lan-singing`, from `main` (a26b992). Nobody but Jake can judge the sound: everything here is measured, not heard.*

**Status: done. Jake chose A (1 January).** All five are in `a/` under the same names, with their mouth movements in `lesson22.js` and `lesson24.js`. Nothing else in the lesson files changed. Jake hasn't heard the last three yet: they're at https://claude.ai/artifact/7jae2R2cNUnUDzsJqYKro6

**For the main chat:** `tools/build.py` hasn't been run, so run it after merging. `check_lessons.js` gives the same 14 complaints with and without this work.

## The five, as finished

| | Clarity | Same person | Loudness |
|---|---|---|---|
| `w-22-song` | 3.28 | 0.68 | -20.5 dB |
| `w-22-songbad` | 3.18 | 0.66 | -20.4 dB |
| `w-22-songbad2` | 3.08 | 0.66 | -17.6 dB, louder on purpose |
| `w-24-song` | 3.27 | 0.68 | -20.5 dB |
| `w-24-songbad` | 3.36 | 0.60 | -20.5 dB |

Her other lines are at -20.5 to -21.9 dB. Speech recognition hears every word of all five.
**Least sure of `w-24-songbad`:** 0.60 is the bottom of her spoken range. Seven takes landed between 0.56 and 0.60: other samples of her voice, three semitones higher, and wrong notes written as a score.
The two Lesson 22 clips Jake heard are used exactly as they were. The takes used are named in `put5.py`; `mkA.py p3 20 name:mode:seed` makes one.

## Where the phone-line sound came from

| | Clarity score (DNSMOS, 1 to 5) | Same person (0 to 1) | 5.5 to 8 kHz |
|---|---|---|---|
| Her speech, flat tones | 3.37 | 0.67 | -24.6 dB |
| The same through WORLD, nothing changed | 3.19 | 0.67 | -25.3 dB |
| The same through WORLD, pitch up by half | 2.69 | 0.57 | -24.4 dB |
| `w-22-song` as it was | 2.65 | 0.48 | -32.6 dB |

WORLD alone costs a little. Most of the damage is from moving the pitch a long way and holding each vowel still.
Her real lines score 0.60 to 0.86 for same person; other women in the app 0.17 to 0.52.

## The three to choose from (finished mp3s, sung part)

| | Clarity, good / bad | Same person, good / bad | How |
|---|---|---|---|
| A | 3.28 / 3.18 | 0.68 / 0.66 | SoulX-Singer sings it from the notes in her voice |
| B | 3.17 / 3.30 | 0.59 / 0.58 | Her speech moved by PSOLA, then SoulX-Singer-SVC sings it again in her voice |
| C | 2.88 / 3.31 | 0.63 / 0.61 | Her speech moved by PSOLA only |
| Now | 2.53 / 2.60 | 0.48 / 0.54 | WORLD |

Speech recognition (Whisper medium) hears every word of A, B and C. Good: every note within 50 cents, most within 11. Bad: up to 3.4 semitones flat, and the high note is missed by about 3.
All three get one smooth tone match towards her speech: half the difference, 4 dB at most.

**Tried and dropped:** her voice model (Kokoro) given the tune from inside. Nearest in brightness, but long vowels fade out or break up. Code is in `ksing()`.

## Licences

SoulX-Singer, code and weights: Apache 2.0. Kokoro: Apache 2.0. Her voice sample is Kokoro's own speech, so no real person is copied. The tunes are ours. Only mp3s go in the app.

## How to run it

Scripts are in `workshop/voice/sing/`. Copy `workshop/voice/` and that folder into one folder outside the repo, with `r.py` loading `zf_083`. SoulX-Singer needs `soulx-transformers4.57.patch` on Python 3.13. Paths inside are from this machine.
Kokoro's sounds start 65 ms before the times it reports. Correcting that raised A from 0.65 to 0.69.
