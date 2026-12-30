# What Lessons 4 to 6 need from the player

Written with the lessons on branch `lessons-4-6-writing`. The player wasn't edited. Everything not listed here plays as it is: all three lessons were played to the end in a scratch copy, right and wrong, with stand-in sound and pictures and item 1 patched in. Item 3 (places and the ride) is newer and only described: the lesson plays without it, in one place.

**Don't merge the lesson files into `main` before the recordings and pictures are in.** The room and the notebook count a lesson as made once its file is there.

## Must have

**1. Remember the room number.** Lesson 5's `room` turn has `keep: 'hotel'`: save which version was played (such as `r245`) in the shared data as `hotel`. Lesson 6's `num` and `that` turns have `pick: 'hotel'`: play the saved version, not a random one. Without this, Lesson 6 asks for a number you were never given. Tested in the scratch copy, in `turn()` and `save()`:

    let vk=t.v?(t.pick&&t.v[S[t.pick]]?S[t.pick]:t.wrong&&w.wang?t.wrong:rnd(...)):null
    if(t.keep){S[t.keep]=vk;save()}          // once vk is chosen
    // and add 'hotel' to the list of fields in save()

Lesson 6 opened with nothing saved falls back to a random room. Show the number on its start page in that case.

**2. Load the files.** Add `lesson04.js` to `lesson06.js` to `lesson.html` and `lessons.html`.

**3. Changing place in mid-lesson, and the ride (Lesson 4).**
- `places` names three backgrounds: `rank`, `right` (the small old hotel) and `wrong` (the glass tower).
- `at` says where something happens. It can be on a part, a single beat, a turn, or one version of a turn. The most specific one wins. `at: 'stay'` means wherever you are now.
- Going from `rank` to either hotel plays the cutscene first, then opens on the hotel. In the final conversation that's just before the `check` turn, and the hotel depends on what you agreed to: version `right` or `bad`.
- Going from part 5 back to `rank` for the final conversation is a plain cut, with no ride.
- `ride: 'right'` on an answer: he has admitted the mistake. Play `say`, then a short ride, then `after` in the new place. Today's player ignores `ride` and `after`, so he says sorry and stays where he is.
- When you agree to the wrong hotel, nothing should give it away until you arrive. Today the player shows a red note and plays the wrong sound. For an answer with `wang` in Lesson 4, count it as wrong but skip both, and he just says his line.
- The hotel's picture should be on screen while he says "It's small and old, with a green door and a red lantern", so you can recognise it later.
- Lesson 4 has no `desk`: nothing is drawn over the driver. The player currently shows a broken picture when `desk` is missing.

**4. Positions.** `who` in Lessons 4 and 6 holds the desk woman's numbers as stand-ins, and Lesson 5 has Lesson 3's desk. Replace them with the ones from the pictures chat.

**5. A lesson that is only a conversation (`alone: 1`, Lesson 6).**
- The opening lines (`arrive`) never show, because `start()` goes to the conversation first. Play them.
- Hide "I know these words" on the start page. It does the same as Start.
- No "Show me her words".
- Hints: keep what your words meant. Hold back the first word until the third miss and the answer until the fourth, so nobody gets stuck for good.

**6. Lesson 6 starts with a shut door (`behind: 1` on the `knock` turn).** She answers from inside, unseen, then the door opens and she appears for the next turn. As it is, she stands there while you knock.

**7. Background sound.** `play('noise')` is the airport. Each lesson names its own in `noise`: `street`, `lobby`, `corridor`. Silence would do.

## Should have

**8. Said once (`once: 1`, Lesson 5's `room` turn).** Tapping the bubble shouldn't replay it, and "Show me her words" should go. 请再说一遍 is how you hear it again, and it works.

**9. Punctuation in your own lines.** `nice()` doesn't know the new sentences, so results and hints show 不是这个是那个 with no comma. When the words match one of the turn's `good` sentences, show that sentence as written.

**10. "Say it again" after half an answer.** Saying only 对不起 or 谢谢 gets “You said “Sorry”. Say it again.” It should ask for the rest.

## A bug that's already live, in Lesson 3

`look()` answers anything it doesn't recognise with the clip `what`, which is Li Ming's voice. So the desk woman says 什么？ as Li Ming. Use `(WHO.voice||'')+'what'`. `d-what`, `t-what` and `w-what` exist or are on the list to record.

## Testing

`play.py` picks any sentence that fits the tiles, so it guesses at room numbers. Expose the current turn's `good` list (`window.__G=good` at the top of the loop in `turn()`) and choose from that.
