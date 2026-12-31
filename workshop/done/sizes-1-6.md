# Sizes for Lessons 1 to 6 (branch `sizes-1-6`, from `lessons-7-12` at a37452b)

**Now (31 December, 22:30):** Lessons 1 to 5 are in the lesson files at Jake's sizes, and this branch has the newest `lessons-7-12` (e80ddb8) merged in. Lesson 6 has a new Wang Lan on the sizing page, from Jake's full drawing. Waiting for him to look at Lesson 6 and say "done" again. Then: read `s06` and `w06`, put Lesson 6 in, play all six, make the preview.

His sizes at 22:02, person then background: Lesson 1 125, 121. Lesson 2 105, 122. Lesson 3 105, 123. Lesson 4 115, and 135 at the taxi rank; he left both hotels' backgrounds as the live app has them. Lesson 5 100, 106. Lesson 6 95, 133 (as live). **He changed none of 7 to 12.**

`lesson06.js` has `s: .95` with the old half-length Wang Lan for now. `bg.jpg` and `frames.png` stay for Lesson 24, and `bg4b.jpg`, `bg4c.jpg` and the taxis for the ride. `test/deskwoman.html` no longer lines up.

- Page: https://claude.ai/artifact/DomqK8pqpLn7nkHqMUBxMn, Lessons 1 to 12, made by `workshop/sizing/build.py`. His sizes are in its database under `sizes/real`. How it works: `workshop/sizing/README.md`.
- Whole pictures: `workshop/art/whole_1_6.py`, into `workshop/sizing/pics/a/`.

## Changed in `lesson.html`

All in how the scene is laid out. Lessons without the new `view` fields get exactly the numbers they got before: checked for Lessons 1 to 21 against `lessons-7-12`.

- `view` can also have `q`, `up`, `o`, `back`, `mid`, `end`, `cx`, `floor`, `grow` (explained above `fit()`), and each place in `spots` can have its own `view`.
- Sideways shifts (`px`) and Lesson 2's walking closer shrink as more of the picture shows.
- `who.full`: someone drawn head to toe, standing on the picture's floor.
- `old`: where the old crop sits on the new picture. Travellers, planes and `#life` (from `background-life`) are placed on it, so what moves in Lessons 4 and 5 should land in the right spots when the branches join. Not tried yet.

## Checked

- Opening view of 2 to 6, and all three places in 4 and both doors in 6, against the live app at 393 x 852 and 375 x 667: same positions to the pixel. What's left is slightly sharper edges, because the new pictures are bigger.
- Both ends of the background slider at both sizes, with and without the answers showing.

## Can't work, or worth knowing

- 375 x 667, Lesson 4: with three rows of answers the driver's bubble covers his face. The live app does this too.
- Lesson 6: her slider goes from 85 to 110. Smaller looks like a child, bigger fills the doorway.
- Lesson 2 walks closer to the doors as the lesson goes on. At the whole picture there's nothing to walk into, so that goes.
- Li Ming's drawing (`body.png`) stops 58px short of the bottom. In Lesson 2 he now moves down as he grows, so the edge never shows. In Lesson 1 at 125% the edge is just behind the top of the answers.
- Lessons 7 to 12 (for the hub): the pictures at or near 100 end about 147px above the bottom of a 393 x 852 screen. The answers cover that, but there's nothing behind when no answers are showing. Not changed here.
