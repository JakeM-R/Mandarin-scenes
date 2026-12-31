# The sizing check

Jake sets how big each person is, and how close the background is, on a page that looks like his phone. It's done for every new set of lessons as soon as the portraits and places exist. It doesn't need faces, recordings or a finished player.

- **`page.html`** is the page used for Lessons 7 to 12. The list `D` near the top holds one entry for each person. Copy it and change `D`.
  - `n` name, `l` lesson, `zh` and `py` a line for the speech bubble
  - `w`, `cx`, `top`, `cut`: the cut-out's width, middle, top of the head, and the height that meets the counter, in its own pixels
  - `k`: size at 100%, in CSS pixels per picture pixel on a 390 wide phone. New 1280 wide portraits: .167 to .2. Old 780 wide bodies: .33
  - `cy`, `h`: where the counter's back edge is, and the picture's height, when the whole picture is 390 wide
  - `a`, `b`: where the buttons start, without and with word tiles
- **`screens.py`** photographs the real buttons and word tiles from the player, to lay over the picture.
- **Files the page loads:** `v/NN-b.jpg` the whole background, `v/NN-f.webp` the same with everything behind the person cut away, `w/NN-p.webp` the person, `w/NN-a.webp` and `w/NN-b.webp` the buttons and tiles.
- **Answers** are saved in the page's database at `sizes/jake`: `p07` is the person in Lesson 7, `b07` the background. 100 is the whole picture's width.

How it lays things out, which the player has to match: the background starts at the top of the screen and fills the width. Bringing it closer lowers the counter. The scene moves up for the word tiles, but never so far that the speech bubble leaves the top.

**What Jake wants to see (31 December):** the whole phone screen at once, with no scrolling, with the answers at the bottom of the screen where they always are, over the lower part of the picture. Counters stay where they were painted, higher in some lessons than others: nothing moves to even them out. The sliders fold away behind "Sizes". Tapping the picture switches between speaking and word tiles. The page scales the phone screen down to fit when the browser's own bars take up room, so proportions are always right.
