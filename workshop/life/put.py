"""python3 workshop/life/put.py: puts what moves into the app. Writes /life.js from life.src.js and art.json. cut.py has already put the cut-out pieces in a/. Then run tools/build.py."""
import pathlib
H=pathlib.Path(__file__).resolve().parent;R=H.parents[1]
(R/'life.js').write_text('// Made by workshop/life/put.py from workshop/life/life.src.js. Change that one, not this.\n'+(H/'life.src.js').read_text().replace('/*ART*/{}',(H/'art.json').read_text()));print('life.js',(R/'life.js').stat().st_size//1024,'KB')
