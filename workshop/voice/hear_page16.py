"""python3 hear_page16.py: a page to hear a few finished lines from each person in Lessons 16 to 18, and the sounds. Writes hear/index.html. Look and script are sample_page.py's."""
import base64,json,os,re
C=json.load(open('out16/clips.json'));A=os.environ.get('REPO','/home/claude/mandarin-scenes')+'/a/'
P=[('The cook','Lesson 16, on the platform',[('z-16-hi2','It’s you! You like my noodles!'),('z-16-oh930','Half past nine! Is it too late?'),('z-16-pretty','Shanghai people are all really good-looking!'),('z-16-twenty','I’ve got twenty dumplings!'),('z-16-gone','Where’s the train?!')]),
('Li Ming, on the phone','Lesson 17',[('l17-me','Hello! It’s Li Ming!'),('l17-good','Good! I like Shanghai too!'),('l17-noonq','Are you busy at midday?'),('l17-book','The bookshop! I’ll come and find you!'),('l17-praise','You can speak Chinese now!')]),
('The woman under the umbrella','Lesson 18',[('sa-no2','I don’t know either!'),('sa-super','Excuse me, where’s the supermarket?'),('sa-thanks','Thank you! Goodbye!')]),
('The man in a hurry','Lesson 18. Fast is meant to be too fast',[('sb-t45-f','Quarter to seven! My train leaves at seven!'),('sb-t45-s','Quarter to seven. (slow)'),('sb-both-f','Right of the hospital! Behind the bookshop!'),('sb-both-s','Right of the hospital, behind the bookshop. (slow)')]),
('Li Ming, found','The end of Lesson 18',[('l18-arrived','I’m here! I’m right here!'),('l18-found','It’s not late, there’s still time! Let’s go and eat!')]),
('Sounds','Behind the talking, or before it',[('platform','Station platform'),('ring','The phone by your bed'),('ringout','Calling Li Ming'),('rain','Light rain'),('hotelroom','Hotel room, nearly silent')])]
def row(k,e):
    b=f'<b lang="zh-CN">{C[k]["t"]}</b><em>{e}</em>' if k in C else f'<b>{e}</b>'
    return f'<li><button type="button"><span>{b}</span><i aria-hidden="true"></i></button><audio preload="none" src="data:audio/mpeg;base64,{base64.b64encode(open(A+k+".mp3","rb").read()).decode()}"></audio></li>'
h=''.join(f'<section><h2>{n}</h2><p class="d">{l}</p><ul>'+''.join(row(k,e) for k,e in L)+'</ul></section>' for n,l,L in P)
src=open('sample_page.py').read();css=re.search(r'<style>(.*?)</style>',src,re.S)[1];js=re.search(r'<script>(.*?)</script>',src,re.S)[1]
css+='button b{display:block;width:auto;font:400 20px/1.5 system-ui,sans-serif;color:#efe6df}button em{display:block;font-style:normal;font-size:15px;color:#b7b0ba}button{padding:10px 18px}'
T='Lessons 16 to 18, recorded'
os.makedirs('hear',exist_ok=True);open('hear/index.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{T}</title><meta name="claude:search" content="Finished Mandarin recordings from Lessons 16 to 18 of a scene app. Tap a line to hear it: a few from each person, then the background sounds. Dark page with amber play marks."><meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style></head><body><main><h1>{T}</h1><p class="d">A few finished lines from each person, then the sounds. Tap to play, tap again to stop.</p>{h}</main><script>{js}</script></body></html>')
