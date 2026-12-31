"""python3 g2p22.py: prints the pronunciation and tones the voice model is given for every line in Lessons 22 to 24. Needs misaki, not the voice model."""
import sys,types,json
for m in('misaki.en','misaki.espeak'): sys.modules[m]=types.ModuleType(m)
import misaki; misaki.en=sys.modules['misaki.en'];misaki.espeak=sys.modules['misaki.espeak']
misaki.en.MToken=object;misaki.en.G2P=object
from misaki import zh
g=zh.ZHG2P(version='1.1')
seen=set()
for r in json.load(open('/home/claude/mandarin-scenes/workshop/lessons-22-24-lines.json'))['record']:
    if r['text'] in seen: continue
    seen.add(r['text']);print(r['text'],g(r['text'])[0])
