# Mandarin Scenes

Stand in front of someone in China and talk to them. Free Mandarin speaking practice that runs in the browser, works offline, and has no accounts, tracking or running cost.

**Open it:** https://jakem-r.github.io/Mandarin-scenes/

On an iPhone, open that in Safari, then Share, then Add to Home Screen.

## Working on it

- `index.html`: the 3D room, which is the menu. `room/`: its shapes, light and views, made by `workshop/room/build`. `lib/`: three.js r128, which draws it. `lessons.html`: a plain list, if 3D can't start. `lesson.html?l=02`: plays any lesson. `lesson01.js` and so on: what each one teaches. `countries.js`: countries you can be from. `a/`: pictures and sound. `fonts/`: fonts.
- `course.js`: the course's chapters and lesson titles, names people can say aloud, and the "new version" button. `python3 workshop/test/ways.py` tests getting in and out of lessons.
- `notebook.js`: the notebook on the desk. `progress.js`: what the app remembers about each word. Every lesson lists its words in `words`. Practice rounds are `lesson.html?practise=1`. Test with `python3 workshop/test/notebook.py`.
- `fonts/lxgw-wenkai.woff2` also holds only the course's characters.
- After changing a lesson, run `node workshop/test/check_lessons.js`, then `python3 workshop/test/play.py`. For the room, `python3 workshop/test/room.py`.
- After changing a lesson, run `node workshop/test/check_lessons.js`, then `python3 workshop/test/play.py`.
- Run `python3 tools/build.py` before every push. It rebuilds `sw.js`, which saves the app for offline use. Without it, people keep the old version.
- `fonts/noto-serif-sc.woff2` holds only the characters the course uses. A lesson with a new character needs it rebuilt.
- To try it locally: `python3 -m http.server`, then open http://localhost:8000.

## Credits

Voice made with [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh) (Apache 2.0). The room is drawn with [three.js](https://threejs.org) (MIT). Fonts are Outfit, Libre Baskerville, Noto Serif SC and LXGW WenKai (Open Font License, in `fonts/`).
