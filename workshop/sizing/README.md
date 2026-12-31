# Sizing check

A private page where Jake sets how big each person is and how much of the background shows. It runs the real player (`lesson.html`), so it looks like the app. Do it for every new lesson as soon as its portraits and places exist.

1. Put the pictures in a folder's `a/`: `w<N>.jpg` (whole place) and `wf<N>.webp` (its counter, cut out).
2. Add the lesson to `SET` in `build.py`: name, person %, background %, picture shape, how far down the counter is.
3. `python3 workshop/sizing/build.py OUT PICS`, then publish OUT as a private artifact with a database.
4. His answers are in the database under `sizes/real`: `s07` is the person in Lesson 7, `w07` the background (100 is the whole picture).
5. Put them in the lesson file as `view: {s, w, ar}`.

`page.html`, `screens.py` and `places-7-12.json` are the old mock-up. Don't use them.
