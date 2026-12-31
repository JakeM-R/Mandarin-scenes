# Sizes for Lessons 1 to 6 (branch `sizes-1-6`, from `lessons-7-12` at a37452b)

**Now: the sizing page is ready for Jake. Waiting for him to say "done".** Nothing is in the lesson files yet.

- Page: https://claude.ai/artifact/DomqK8pqpLn7nkHqMUBxMn, Lessons 1 to 12, made by `workshop/sizing/build.py`. His sizes are in its database under `sizes/real`. How it works: `workshop/sizing/README.md`.
- Whole pictures: `workshop/art/whole_1_6.py`, into `workshop/sizing/pics/a/`.

## Changed in `lesson.html`

All in how the scene is laid out. Lessons without the new `view` fields get exactly the numbers they got before: checked for Lessons 1 to 21 against `lessons-7-12`.

- `view` can also have `q`, `up`, `o`, `back`, `mid`, `end`, `cx`, `floor`, `grow` (explained above `fit()`), and each place in `spots` can have its own `view`.
- Sideways shifts (`px`) and Lesson 2's walking closer shrink as more of the picture shows.
- `who.legs`: the rest of someone whose portrait stops at the hips.

## Checked

- Opening view of 2 to 6, and all three places in 4 and both doors in 6, against the live app at 393 x 852 and 375 x 667: same positions to the pixel. What's left is slightly sharper edges, because the new pictures are bigger.
- Both ends of the background slider at both sizes, with and without the answers showing.

## Can't work, or worth knowing

- 375 x 667, Lesson 4: with three rows of answers the driver's bubble covers his face. The live app does this too.
- Lesson 6: over 125% her head goes through the top of the door, so the slider stops there.
- Lesson 2 walks closer to the doors as the lesson goes on. At the whole picture there's nothing to walk into, so that goes.
- Li Ming's drawing (`body.png`) stops 58px short of the bottom. In Lesson 2 he now moves down as he grows, so the edge never shows. In Lesson 1 at 125% the edge is just behind the top of the answers.
- Lessons 7 to 12 (for the hub): the pictures at or near 100 end about 147px above the bottom of a 393 x 852 screen. The answers cover that, but there's nothing behind when no answers are showing. Not changed here.
