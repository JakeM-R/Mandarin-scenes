# Sizing check

A private page where Jake sets how big each person is and how much of the background shows. It runs the real player (`lesson.html`), so it looks like the app. Do it for every new lesson as soon as its portraits and places exist.

1. Put the pictures in a folder's `a/`: `w<N>.jpg` (whole place) and `wf<N>.webp` (its counter, cut out).
2. Add the lesson to `SET` in `build.py`: name, person %, background %, picture shape, how far down the counter is.
3. `python3 workshop/sizing/build.py OUT PICS`, then publish OUT as a private artifact with a database.
4. His answers are in the database under `sizes/real`: `s07` is the person in Lesson 7, `w07` the background (100 is the whole picture).
5. Put them in the lesson file as `view: {s, w, ar}`.

## Lessons 2 to 6, which were live before the page

- `art/whole_1_6.py` makes their whole pictures into `pics/a/`, with `numbers.json` saying where the counter, the horizon and the old crop are. It runs the scripts that made the live pictures, so their fixes come along. For Lesson 4 that's `lesson04.py` and the `l4-*.jpg` files: `taxi_signs.py`, `wrong_hotel.py` and the `-fixed` and `-soft` pictures are from an older set the app no longer uses.
- `OLD` in `build.py` holds how each gets from the live crop to the whole picture. `inside.js` is the page's part inside the player.
- They open exactly as the live app. In the database, nothing saved means 'as the live app has it', and so does any `w` at or over the slider's top (139 on a 393-wide phone; 110 in Lesson 5, 133 in Lesson 6).
- Lesson 4 has `s04`, and `w04` (taxi rank), `w04b` (China Hotel), `w04c` (Hello Hotel).
- **Lesson 3's live picture has its wall made taller** (`desk.py`), 302 of its 941-wide pixels. `inside.js` takes that out bit by bit as the slider goes down, so at 100 the desk is where it was painted. The lesson's own picture has to be made at the size he picks.
- **Lesson 6** has two backgrounds: `w06` with the door open and `w06s` with it shut (Jake, 31 December). In the lesson, `w` in the `view`, and `shut: { w }` inside it. The picture moves from one to the other as the door opens.
- **Lesson 6:** Wang Lan is Jake's full drawing, `art/l6-wanglan-full.webp`, made into `wl-full.webp` by `whole_1_6.py wanglan`, with her own face put back so her eyes and mouths fit. `who.full` holds the picture, its height and where her feet are. 100% makes her 84% of the doorway's height. Her feet are always at one spot on the wooden floor (`floor` in the view). **Never draw a missing part of a person in code (Jake, 31 December): ask him for a picture.**

## Lessons 13 to 24, set before anyone is cut out

- `art_13_24.py` makes their pictures into `pics/a/`, with `numbers-13-24.json`. People (`p*.webp`) only have the grey taken away: one flat picture each, no faces. **They aren't the finished cut-outs.** Places keep everything that was painted. Only the ground, or the plain front of a counter, is carried on downwards so it reaches the bottom of a tall phone.
- `NEW` in `build.py` holds what each lesson needs on top of its lesson file. `swap()` changes the page's own copy of the player. `lesson.html` and the lesson files aren't touched.
- `modes` are the buttons over the sliders: each opens the real conversation at a moment worth seeing. `UI` says which size each one sets.
- **When a portrait is redrawn:** change its line in `P`, run `art_13_24.py`, then `build.py`.
- `beside_li_ming.py` makes `everyone-beside-li-ming.png`.
- Names in the database, and what 100 means: `workshop/done/sizes-13-24.md`.

`page.html`, `screens.py` and `places-7-12.json` are the old mock-up. Don't use them.
