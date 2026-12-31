# Recording Lessons 22 to 24: notes

*31 December 2026. In progress: nothing is recorded yet.*

**Done**

- Checked the pronunciation the voice model is given for every line (`workshop/voice/g2p22.py` prints it). 一, 不, 一遍, 一点儿, 怎么了 and all the names are right. Two things are wrong and are corrected in `FIX` in `rec22.py`: 也 has to rise before 很 in 我也很忙, and 吃大包子 was split as 吃大 / 包子.
- `rec22.py` and `put22.py`, copied from `rec10.py` and `put10.py`. **Not run yet.** `rec22.py` skips the five sung lines, which need their own script.
- `node workshop/test/lessons_22_24.js` passes before recording.

**Not done**

- All 122 recordings: Wang Lan 54 (five sung), Li Ming 47, newcomer 21.
- Checking them, mouth movements, the play test, and the page for Jake to listen to.

**Why it stopped**

- The step that installs the speech checker and downloads the voice model from Hugging Face was blocked by a permission check in the chat, not by the network. It needs Jake's yes.
