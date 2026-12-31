"""python3 hear_page10.py: a page to hear a few finished lines from each person in Lessons 10 to 12. Writes hear/index.html. People with nothing recorded yet are left out."""
import base64,json,os
C=json.load(open('out10/clips.json'));A='/home/claude/mandarin-scenes/a/'
P=[('Li Ming','Lesson 10',[('l10-mwang','Good morning, Wang Lan!'),('l10-menu','There are buns, eggs and fruit.'),('l10-youregg-s','Your eggs! (slow)'),('l10-poor','It’s not good? I like it!'),('l10-mine','No, no! I don’t want your money!')]),
('The stallholder','Lesson 11',[('s-11-nofruit','No fruit! There are clothes!'),('s-11-bigger','There is! This one’s a bit bigger.'),('s-11-120','This one’s 120 kuai.'),('s-11-low','It’s not expensive! It’s very cheap already!'),('s-11-jumper','What about this one? It’s lovely too!')]),
('The waitress','Lesson 12',[('x-tired','Good morning! Sorry! Hello! What would you like to eat?'),('x-spicy','The dumplings aren’t spicy. The noodles are a bit spicy.'),('x-coat','Your jacket’s lovely! Was it expensive?'),('x-sorry','Sorry, sorry!'),('x-t98','98 kuai.')]),
('The restaurant','Behind Lesson 12',[('restaurant','A full dining room, 12 seconds')])]
row=lambda k,t,e:f'<li><button type="button"><span><b lang="zh-CN">{t}</b><em>{e}</em></span><i aria-hidden="true"></i></button><audio preload="none" src="data:audio/mpeg;base64,{base64.b64encode(open(A+k+".mp3","rb").read()).decode()}"></audio></li>'
h=''.join(f'<section><h2>{n}</h2><p class="d">{l}</p><ul>'+''.join(row(k,C[k]['t'] if k in C else 'Busy restaurant',e) for k,e in L)+'</ul></section>' for n,l,L in P if all(os.path.exists(A+k+'.mp3') for k,_ in L))
s=open('waitress/index.html').read();a,b=s.split('<main>')[0],s.split('</main>')[1]
a=a.replace('The waitress’s voice','Lessons 10 to 12, recorded').replace('</style>','button b{display:block;width:auto;font:400 20px/1.5 system-ui,sans-serif;color:#efe6df}button em{display:block;font-style:normal;font-size:15px;color:#b7b0ba}button{padding:10px 18px}</style>')
i=a.index('content="Five');j=a.index('">',i);a=a[:i]+'content="Finished Mandarin recordings from Lessons 10 to 12 of a scene app. Tap a line to hear it: a few from each person, and the restaurant’s background sound. Dark page with amber play marks.'+a[j:]
os.makedirs('hear',exist_ok=True);open('hear/index.html','w').write(a+'<main><h1>Lessons 10 to 12, recorded</h1><p class="d">A few finished lines from each person. Tap to play, tap again to stop.</p>'+h+'</main>'+b)
