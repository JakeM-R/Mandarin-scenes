import re
src=open('plan_v1.py').read()
exec(src[:src.index("CH=[")]);exec(re.search(r"^FIX=\{.*\}$",src,re.M).group(0))
from pypinyin import pinyin,Style
FIX.update({'一遍':'yí biàn','会':'huì','中文':'Zhōngwén','没有':'méiyǒu','慢':'màn','百':'bǎi','多':'duō'})
py=lambda w:FIX.get(w) or ''.join(x[0] for x in pinyin(w,style=Style.TONE))
EX={'慢':'slow','一遍':'one more time','辣':'spicy','杯':'cup of','洗手间':'toilet','左':'left','右':'right'}
CH=['First evening','Eating and paying','Getting around','People']
def D(t):
    o=[]
    for l in t.strip().split('\n'):
        a,z,e=[x.strip() for x in l.split('|')];o.append((a,z,e))
    return o
L=[
('Meeting someone','Arrivals hall, dusk','with Li Ming','Say hello, give your name, ask someone theirs, say no','你好 你 我 好 叫 什么 名字 是 不 吗','''
LM|你好！你是王兰吗？|Hello! Are you Wang Lan?
You|不是，我叫{N}。你叫什么名字？|No, I’m called [Name]. What’s your name?
LM|我叫李明。|I’m called Li Ming.
You|你好，李明！|Hello, Li Ming!''','He mistakes you for Wang Lan. This lesson is already built.','A luggage tag'),
('Where are you from?','Walking through the hall','with Li Ming','Say where you’re from and ask back','中国 国 人 哪 也 呢 很 高兴 认识','''
LM|你是哪国人？|Where are you from?
You|我是{C}人。你呢？|I’m from [Country]. And you?
LM|我是中国人。认识你很高兴！|I’m Chinese. Great to meet you!
You|我也很高兴。|I’m very glad too.''','He guesses your country first, and gets it wrong. You pick your country once, the way you typed your name.','A postcard of home'),
('Sorry, say that again?','Information desk, same hall','with the desk woman','Rescue yourself when you can’t follow','对不起 没关系 请 再 说 谢谢 一点儿 会 中文 慢 一遍','''
Desk woman|你好！你会说中文吗？|Hello! Do you speak Chinese?
You|会说一点儿。|A little.
Desk woman|(far too fast) 你是哪国人？|Where are you from?
You|对不起，请再说一遍。请说慢一点儿。|Sorry, please say it again. A bit slower, please.
Desk woman|没关系！你是哪国人？|No problem! Where are you from?
You|我是{C}人。谢谢！|I’m from [Country]. Thank you!''','The line you can’t follow is one you learned in Lesson 2. Slowed down, you know every word of it.','A folded map'),
('The taxi','Back seat at night, city lights going by','with the driver','Say where you’re going and know when you’re there','您 去 哪儿 这 这个 那个 饭店 到 了 不客气 再见','''
Driver|您好！去哪儿？|Hello! Where to?
You|你好！我去这个饭店。|Hello! I’m going to this hotel.
Driver|是这个吗？|This one?
You|不是这个，是那个。|Not this one, that one.
Driver|好！|OK!
You|这是饭店吗？|Is this the hotel?
Driver|是，到了！|Yes, here we are!
You|谢谢！再见！|Thanks! Bye!
Driver|不客气！|You’re welcome!''','Agree to the wrong hotel and he drives you there. You have to notice and say so.','A taxi receipt'),
('The hotel desk','Hotel lobby','with the desk woman again, on her second job','Check in and catch your room number','有 房间 几 天 一 二 三 四 五 号 的','''
You|你好！有房间吗？|Hello! Do you have a room?
Desk woman|有！您叫什么名字？|Yes! What’s your name?
You|我叫{N}。|I’m called [Name].
Desk woman|几天？一天？|How many days? One?
You|不是一天，是三天。|Not one, three.
Desk woman|您的房间是二四五号。|Your room is number 245.
You|二四五号。谢谢！|Number 245. Thanks!''','The room number changes every time and she says it once. You need it in the next lesson. She’s the woman from the airport, and she still got here before your taxi did. The number never has a 1 in it, because people say that as yāo in room numbers.','A room key'),
('ALONE: The wrong room','Hotel corridor, late','with a stranger','Everything so far, without help','','''
Stranger|你好？|Hello?
You|对不起！这是你的房间吗？|Sorry! Is this your room?
Stranger|是。(fast) 你的房间是几号？|Yes. What number is yours?
You|请再说一遍。请说慢一点儿。|Please say it again. A bit slower, please.
Stranger|你的房间是几号？|What number is your room?
You|二四五号。|245.
Stranger|这是二三五号！你会说中文。你叫什么名字？|This is 235! You speak Chinese. What’s your name?
You|会一点儿。我叫{N}。你呢？|A little. I’m called [Name]. And you?
Stranger|我叫王兰。你是哪国人？|I’m Wang Lan. Where are you from?
You|我是{C}人。认识你很高兴！|I’m from [Country]. Great to meet you!
Stranger|我也很高兴。再见！|Me too. Bye!
You|谢谢！再见！|Thanks! Bye!''','She’s the Wang Lan that Li Ming was waiting for. She asks your name first, so you never question a stranger at her door.','A Do Not Disturb sign'),
('How many, how much?','Morning market, fruit stall','with the stallholder','Buy something and understand the price','六 七 八 九 十 多少 钱 块 个 两 要','''
You|你好！这个多少钱？|Hello! How much is this?
Stallholder|七块。|Seven.
You|那个呢？|And that one?
Stallholder|九块。要几个？|Nine. How many do you want?
You|我要两个。|Two, please.
Stallholder|十八块。|Eighteen.''','You pay by picking the notes, so you have to have heard the number. Prices change every time.','A bowl of fruit'),
('Ordering tea','Teahouse','with the owner','Order drinks the way you want them','喝 茶 水 牛奶 想 热 冷 不要 和 杯','''
Owner|你想喝什么？有茶，有水，也有牛奶。|What would you like? There’s tea, water and milk too.
You|我想喝茶。|I’d like tea.
Owner|要热的吗？|Hot?
You|要热的，不要冷的。|Hot, not cold.
Owner|要几杯？|How many cups?
You|一杯茶和一杯水，谢谢。|One tea and one water, thanks.''','He brings exactly what you asked for, right or wrong.','A teacup'),
('The noodle shop','Small steamy noodle shop','with the cook','Order food, ask if it’s spicy, say it’s good','没有 吃 面条儿 饺子 米饭 菜 好吃 有点儿 非常 太 辣','''
You|你好！我想吃饺子。|Hello! I’d like dumplings.
Cook|对不起，没有饺子。有面条儿，也有米饭。|Sorry, no dumplings. There are noodles, and rice too.
You|面条儿辣吗？|Are the noodles spicy?
Cook|有点儿辣。|A little.
You|好，我要面条儿。|OK, I’ll have noodles.
Cook|好吃吗？|Is it good?
You|很好吃！太辣了！|Very good! Too spicy!
Cook|我的菜非常好吃！|My food is delicious!''','What you wanted is sold out, so you have to change your mind out loud.','A bowl and chopsticks'),
('Breakfast','Street breakfast stall, early sun','with Li Ming','Say what you like and what you don’t','早上 早饭 包子 鸡蛋 水果 喜欢 我们 都 吧 大','''
LM|早上好！我们吃早饭吧。|Morning! Let’s have breakfast.
You|早上好！有什么？|Morning! What is there?
LM|有包子，有鸡蛋，也有水果。你喜欢鸡蛋，是吗？|Buns, eggs and fruit. You like eggs, right?
You|我不喜欢鸡蛋。我喜欢大包子。|I don’t like eggs. I like big buns.
LM|好，我们都吃包子！|OK, buns for both of us!''','He orders for you and gets it wrong, so you have to say what you do like.','A steamer basket'),
('Too expensive','Night market, clothes stall','with the same stallholder, in the evening','Ask for a size and bargain','买 贵 便宜 衣服 件 小 看 一下 可以 好看 百','''
You|你好！我想买衣服。可以看一下吗？|Hello! I’d like to buy some clothes. Can I have a look?
Stallholder|可以！这件很好看。|Of course! This one’s lovely.
You|这件太小了。有大一点儿的吗？|This one’s too small. Is there a bigger one?
Stallholder|有。一百二十块。|Yes. A hundred and twenty.
You|太贵了！便宜一点儿吧。|Too expensive! A bit cheaper?
Stallholder|九十块。|Ninety.
You|好，我买这件。|OK, I’ll buy this one.''','Her price depends on how you push. Walking away with 再见 works too.','The jacket you bought'),
('ALONE: Dinner','Busy restaurant','with a waitress','Order, react and pay, without help','','''
Waitress|您好！想吃什么？|Hello! What would you like to eat?
You|可以看一下吗？|Can I have a look?
Waitress|可以。饺子很好吃，也很便宜。|Sure. The dumplings are good, and cheap.
You|我喜欢饺子。饺子辣吗？|I like dumplings. Are they spicy?
Waitress|不辣。面条儿有点儿辣。|No. The noodles are a bit spicy.
You|不要面条儿。我要饺子和两个大包子。|No noodles. Dumplings and two big buns.
Waitress|喝什么？|And to drink?
You|我想喝茶，要热的。我也要一杯水。|I’d like tea, hot. And a glass of water.
Waitress|好吃吗？|Is it good?
You|非常好吃！多少钱？|Delicious! How much is it?
Waitress|一百八十块。|A hundred and eighty.
You|太贵了！这个鸡蛋不是我的。|Too much! These eggs aren’t mine.
Waitress|对不起！六十块。|Sorry! Sixty.''','There’s a dish on the bill that you never ordered.','A paper lantern'),
('Where is it?','City street, midday','with the waitress, on her day off','Ask where something is and follow the answer','请问 在 这儿 那儿 里 前 后 边 超市 商店 洗手间','''
You|请问，洗手间在哪儿？|Excuse me, where’s the toilet?
Waitress|在那儿，在超市里。|Over there, in the supermarket.
You|超市在哪儿？在前边吗？|Where’s the supermarket? In front?
Waitress|不在前边，在商店后边。|Not in front, behind the shop.
You|是这儿吗？|Is it here?
Waitress|是！|Yes!''','You tap the right place in the picture, so you must have understood.','A shopping bag'),
('Directions','Same street, further on','with the teahouse owner, out with his bird cage','Ask the way and check you got it','怎么 上 下 这边 那边 那 医院 书店 知道 左 右','''
You|请问，你知道书店怎么去吗？|Excuse me, do you know how to get to the bookshop?
Owner|知道。去那边。|Yes. Go that way.
You|是这边吗？|This way?
Owner|不是这边，是那边！|Not this way, that way!
You|那是医院吗？在左边吗？|Is that the hospital? Is it on the left?
Owner|不在左边，在医院右边。上边是书店，下边是商店。|Not on the left, to the right of the hospital. The bookshop’s upstairs, the shop’s downstairs.
You|在右边。谢谢！|On the right. Thank you!''','He points one way and says the other. Trust the words.','A book'),
('The train station','Station hall, ticket window','with the clerk, only a voice behind the glass','Say where and when you want to go','火车 车 坐 今天 明天 上午 下午 回 来 时候','''
You|你好！我想坐火车去上海。|Hello! I’d like to take the train to Shanghai.
Clerk|什么时候去？今天吗？|When? Today?
You|不是今天，是明天。|Not today, tomorrow.
Clerk|上午的车，可以吗？|A morning train, is that OK?
You|可以。|Yes.
Clerk|什么时候回来？|When are you coming back?
You|明天下午回来。|Tomorrow afternoon.''','She reads your booking back with one mistake in it.','A train ticket, pinned up'),
('Telling the time','Station platform','with the cook, off to see his family','Ask the time and know if you’re late','现在 点 分 半 分钟 小时 时间 开 还 晚','''
You|请问，现在几点？|Excuse me, what time is it?
Cook|九点半。|Half past nine.
You|九点半！火车几点开？|Half past nine! When does the train leave?
Cook|九点四十五分。|Nine forty-five.
You|太晚了吗？|Is it too late?
Cook|不晚，还有时间！还有十五分钟。|No, there’s still time! Fifteen minutes left.
You|到上海要几个小时？|How many hours to Shanghai?
Cook|两个小时。|Two hours.''','The station clock is real and it’s running.','A wall clock, showing the real time'),
('Making plans','Your hotel room, on the phone','with Li Ming','Take a phone call and arrange to meet','喂 打电话 给 晚上 中午 忙 饭 找 见 星期 怎么样','''
LM|喂！上海怎么样？|Hello! How was Shanghai?
You|喂！上海非常好！|Hello! Shanghai was great!
LM|今天晚上忙吗？|Are you busy tonight?
You|中午很忙，晚上不忙。今天是星期五！|Busy at midday, not tonight. It’s Friday!
LM|我们去吃饭吧。七点我去找你。|Let’s go and eat. I’ll come and find you at seven.
You|好！给我打电话。|Great! Call me.
LM|好，晚上见！|OK, see you tonight!
You|晚上见！|See you tonight!''','You only have his voice. There’s no face to help you.','A phone by the bed'),
('ALONE: Lost','City at night, light rain','with strangers under umbrellas, faces hidden, then Li Ming on the phone','Find your way back, without help','','''
You|请问，你知道饭店怎么去吗？|Excuse me, do you know how to get to the hotel?
Stranger 1|对不起，我不知道。|Sorry, I don’t know.
You|请问，现在几点？|Excuse me, what time is it?
Stranger 2|(fast) 六点四十五分。|Quarter to seven.
You|请再说一遍。|Please say it again.
Stranger 2|六点四十五分。|Quarter to seven.
You|太晚了！饭店在这边吗？在左边吗？|It’s so late! Is the hotel this way? On the left?
Stranger 2|不在左边，在医院右边。|Not on the left, to the right of the hospital.
You|喂，李明！我在超市前边。|Hello, Li Ming! I’m in front of the supermarket.
LM|好，我去找你！|OK, I’ll come and find you!
You|你坐车来吗？|Are you coming by car?
LM|坐车。五分钟！|Yes. Five minutes!
You|好，晚上见！|OK, see you tonight!''','The first person can’t help and the second talks too fast. Li Ming is waiting at seven.','An umbrella by the door'),
('Li Ming’s friends','A dinner table, warm and loud','with Li Ming, Wang Lan and the driver from Lesson 4','Say who people are and ask who’s who','他 她 谁 朋友 男朋友 女朋友 他们 你们 大家 真','''
LM|大家好！这是我的朋友，{N}。|Hi everyone! This is my friend [Name].
WL|我们认识！你是王兰吗？|We’ve met! Are you Wang Lan?
You|不是！她是王兰！|No! She’s Wang Lan!
LM|你们认识？对不起！|You’ve met? Sorry!
You|他是谁？|Who’s he?
LM|他是我的朋友。|He’s my friend.
Driver|您好！去哪儿？|Hello! Where to?
You|李明是你的男朋友吗？|Is Li Ming your boyfriend?
WL|不是！他有女朋友。他们都是我的朋友。|No! He has a girlfriend. They’re both my friends.
You|认识你们真高兴！|It’s really great to meet you all!''','Wang Lan asks you Li Ming’s very first question, to tease him. The friend you ask about turns out to be your taxi driver.','A group photo'),
('Family','Same table, later','with Wang Lan','Talk about your family','爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 家 孩子 口 岁 多','''
WL|你家有几口人？|How many are in your family?
You|我家有五口人。爸爸、妈妈、姐姐、弟弟和我。|Five. Dad, Mum, my sister, my brother and me.
WL|你弟弟多大？|How old is your brother?
You|二十岁。你呢？你有孩子吗？|Twenty. And you? Do you have children?
WL|没有！我有一个哥哥和一个妹妹。|No! I have an older brother and a younger sister.''','Any true answer works. She remembers it, and asks about them on your last night.','A framed family photo'),
('Work','Tea after dinner','with Wang Lan','Say what you do','做 工作 公司 上班 下班 老师 学生 医生 学','''
WL|你做什么工作？|What do you do?
You|我在公司工作。你呢？你是医生吗？|I work at a company. And you? Are you a doctor?
WL|不是。我有很多学生。|No. I have a lot of students.
You|你是老师！|You’re a teacher!
WL|是！你明天上班吗？|Yes! Are you working tomorrow?
You|不上班。我在中国学中文。|No. I’m learning Chinese in China.
WL|我五点下班。我们喝茶吧！|I finish at five. Let’s have tea!''','She never tells you her job. You work it out from what she says.','A notebook on the desk'),
('What you like','Outside a cinema, neon','with Wang Lan','Talk about what you enjoy and give an opinion','爱 电影 电影院 听 唱 歌 好听 觉得 玩','''
WL|我们去玩吧！你喜欢做什么？|Let’s go out! What do you like doing?
You|我爱看电影。|I love watching films.
WL|好，去电影院！你觉得中国电影怎么样？|OK, the cinema! What do you think of Chinese films?
You|我觉得很好看。你爱唱歌吗？|I think they’re great. Do you like singing?
WL|爱！你听！|Yes! Listen!
You|真好听！|That’s lovely!''','Disagree with her and you have to say what you think instead.','A film poster'),
('Feeling ill','Your hotel room, grey morning','with Li Ming','Say what’s wrong and what you need','生病 看病 休息 睡觉 昨天 天气 下雨 没事 能','''
LM|你怎么了？|What’s wrong?
You|我生病了。昨天下雨，天气太冷了。|I’m ill. It rained yesterday and it was too cold.
LM|去看病吧。|Go and see a doctor.
You|没事。我想睡觉。|It’s nothing. I want to sleep.
LM|能吃饭吗？|Can you eat?
You|能吃一点儿。|I can eat a little.
LM|好，你休息吧。|OK, you rest.''','He keeps offering things. You have to turn him down kindly.','A flask of hot water'),
('ALONE: The last night','The arrivals hall again','with Li Ming, Wang Lan, then someone new','Say goodbye, then help someone else','','''
LM|你昨天生病了。今天怎么样？|You were ill yesterday. How are you today?
You|没事！今天天气真好。|I’m fine! The weather’s lovely today.
WL|你弟弟怎么样？|How’s your brother?
You|很好！他在家。他也爱看电影。|Great! He’s at home. He loves films too.
WL|他做什么工作？|What does he do?
You|他在公司工作。|He works at a company.
LM|你什么时候回来？|When are you coming back?
You|我也不知道。我觉得中国非常好。认识你们真高兴！|I don’t know either. I think China’s wonderful. I’m so glad I met you both!
WL|给我们打电话！|Call us!
Newcomer|你好！你是李明吗？|Hello! Are you Li Ming?
You|不是。他是李明。你叫什么名字？|No. He’s Li Ming. What’s your name?
Newcomer|对不起，请说慢一点儿。|Sorry, a bit slower, please.
You|没关系！|No problem!''','Someone who has just landed asks you the question you were once asked, and needs you to slow down. This time you’re the one who can help.','The view from the window, at dawn'),
]
L=[(a,b,c,d,w.split(),D(t),e,f) for a,b,c,d,w,t,e,f in L]
NAMES={'李明','王兰','上海','{N}','{C}'};NUM=set('一 二 三 四 五 六 七 八 九 十'.split())
def seg(t,V):
    t=re.sub(r'\([^)]*\)|[，。！？、\s]','|',t);o=[];i=0
    while i<len(t):
        if t[i]=='|':i+=1;continue
        for n in(3,2,1):
            if t[i:i+n] in V:o.append(t[i:i+n]);i+=n;break
        else:o.append('??'+t[i]);i+=1
    return o
known=set();bad=[];home={};uses=[];yous=[]
for k,x in enumerate(L,1):
    for w in x[4]:
        if w not in HSK and w not in EX:bad.append((k,'list',w))
        if w in home:bad.append((k,'dup',w))
        home[w]=k
    known|=set(x[4]);U=set();Y=set()
    for a,z,_ in x[5]:
        s=seg(z,known|NAMES);bad+=[(k,z,u) for u in s if u[0]=='?'];U|=set(s)
        if a=='You':Y|=set(s)
    uses.append(U);yous.append(Y)
print('problems',bad)
say={w for w,k in home.items() if w in yous[k-1] or (w in NUM) or k==1};
print('own-lesson missing',[ (k,[w for w in x[4] if w not in uses[k-1] and w not in NUM]) for k,x in enumerate(L,1) if [w for w in x[4] if w not in uses[k-1] and w not in NUM]])
back={k:[] for k in range(1,25)}
later=lambda w:sorted({k for k in range(home[w]+1,25) if w in uses[k-1] or w in back[k]})
short=[]
order=sorted(say,key=lambda w:home[w])
for w in order:                                   # once in the chapter's ALONE lesson
    a=(home[w]+5)//6*6
    if w not in uses[a-1]:back[a].append(w)
for gap in(1,3,7,12):                             # then soon, and again at wider gaps
    for w in order:
        h=home[w];room=24-h
        if len(later(w))>=min(5,room):continue
        t=h+gap
        if t>24 or any(abs(x-t)<=(0 if gap<3 else 1) for x in later(w)):continue
        c=[k for k in range(max(h+1,t-1),min(24,t+3)) if k%6 and k not in later(w)]
        c=sorted(c,key=lambda k:(len(back[k])>=16,abs(k-t),len(back[k])))
        if c and len(back[c[0]])<16:back[c[0]].append(w)
for w in order:
    need=min(4,24-home[w]-1) if home[w]<23 else 1
    for k in sorted((k for k in range(home[w]+1,25) if k not in later(w)),key=lambda k:len(back[k])):
        if len(later(w))>=need:break
        if len(back[k])<20:back[k].append(w)
    if len(later(w))<need:short.append((w,len(later(w)),need))
print('say',len(say),'understand',len(home)-len(say),'short',short)
print('say per lesson',[(k,sum(w in say for w in x[4]),len(x[4])) for k,x in enumerate(L,1) if x[4]])
print('from memory load',{k:len(v) for k,v in back.items()})
conv=[w for w in home if any(w in uses[j] for j in range(home[w],24))]
print('return in conversations',len(conv),'of',len(home),'; never appear',[w for w in home if not any(w in u for u in uses)])
hs=[w for w in home if w in HSK];print('HSK',len(hs),'extras',[w for w in home if w not in HSK])
for a in(6,12,18,24):
    c=[w for w in home if a-6<home[w]<a];print(a,sum(w in uses[a-1] for w in c),'of',len(c),'| say',sum(w in uses[a-1] for w in c if w in say),'of',sum(w in say for w in c))
rest=[w for w in HSK if w not in home]
W=lambda ws:' · '.join(f'{x} {py(x)}'+(f' ({EX[x]})' if x in EX else '') for x in ws)

hsk=len(hs);o=[f"""# Course 1: a trip to China (24 lessons)

*Draft 2, 28 December 2026, after an AI critique of draft 1. **Chapter 1 is ready for Jake to approve. Chapters 2 to 4 are an outline:** each is approved once the chapter before has been used. This replaces the lesson order in `mandarin-audio-curriculum.md`, whose word list is still the source. How a lesson works is in `scene-app-prd.md`.*

## The shape

- **One trip, start to finish,** in four chapters of six lessons. It begins and ends at the same window in the arrivals hall.
- **20 lessons teach, 4 don't.** Lessons 6, 12, 18 and 24 have no new words and no help.
- **{hsk} of the 300 HSK 1 words,** plus {len(home)-hsk} a traveller needs. Call it a trip to China, not an HSK 1 course. The flashcards carry the rest.
- **Every lesson has a catch,** so you can't get through it on autopilot.

## Rules a lesson can't break

A script checks these against the whole plan.

1. **No conversation uses a word before it's taught.**
2. **Every new word is used in its own lesson's conversation.** (Numbers vary, so they're exempt.)
3. **Words split in two.** *You'll say:* {len(say)} words you have to produce. *You'll understand:* {len(home)-len(say)} you only need to follow.
4. **Every word you say comes back in at least four later lessons:** soon, then at wider gaps, and once in the ALONE lesson that ends its chapter. Words from the last few lessons have less room, so they come back as often as there are lessons left. "Comes back" lists what a lesson has to bring back because its conversation doesn't. A short sentence carries three or four of these, so that's about four to six quick "From memory" lines.
5. **The small words need no plan.** 吗, 我, 你, 是 and 不 turn up in nearly every conversation.

The conversations are targets, not full scripts. Each one gets variations, wrong turns and reactions when it's written.

**Checking the Mandarin.** Nobody else is available to read the lines, so Claude checks them. Lines stick to common patterns, anything doubtful is looked up in published examples before it's recorded, tones are checked in the voice engine's own output, and every clip is run through speech recognition. That catches wrong Mandarin well. It's weaker on lines that are correct but slightly stiff, so if a line ever sounds off to a Chinese speaker, it gets changed.
"""]
for k,(t,pl,who,can,w,d,c,room) in enumerate(L,1):
    if k%6==1:o.append(f"\n---\n\n# Chapter {k//6+1}: {CH[k//6]}\n")
    o.append(f"## {k}. {t}\n\n**{pl}, {who}.** {can}.\n")
    for a,z,e in d:
        nm={'LM':'Li Ming','WL':'Wang Lan'}.get(a,a);o.append(f"- **{nm}:** {z.replace('{N}','[Name]').replace('{C}','[Country]')} *{e}*")
    o.append(f"\n**The catch:** {c}\n")
    if w:
        o.append(f"**You'll say ({sum(x in say for x in w)}):** {W([x for x in w if x in say])}\n")
        u=[x for x in w if x not in say]
        if u:o.append(f"**You'll understand ({len(u)}):** {W(u)}\n")
    else:o.append("**New words:** none.\n")
    if back[k]:o.append(f"**Comes back:** {' · '.join(back[k])}\n")
    o.append(f"**Leaves in your room:** {room[0].lower()+room[1:]}.\n")
o.append(f"""
---

# The cast: nine people

Li Ming is drawn. That leaves eight new faces, and meeting someone twice makes the city feel real.

| Who | Lessons |
|---|---|
| Li Ming | 1, 2, 10, 17 (voice), 18 (voice), 19, 23, 24 |
| Wang Lan | 6, 19, 20, 21, 22, 24 |
| Desk woman | 3 at the airport, 5 at the hotel |
| Driver | 4, then 19 as Li Ming's friend |
| Stallholder | 7 in the morning, 11 at night |
| Teahouse owner | 8, then 14 with his bird cage |
| Cook | 9, then 16 on the platform |
| Waitress | 12, then 13 on her day off |
| Newcomer | 24 |

The ticket clerk (15) is only a voice. The strangers in 18 are under umbrellas, faces hidden. Li Ming keeps Bronze's voice. The rest come from the same free voice model, and Jake picks by ear.

# Places

- **Chapter 1:** the hall is done. New: the way out, the information desk, taxi back seat, hotel lobby, hotel corridor. Prompts: https://claude.ai/artifact/L96cf3hauPyfU7DvCjpy8E
- **Chapter 2:** market, teahouse, noodle shop, breakfast street, restaurant. The market is redrawn at night for 11.
- **Chapter 3:** city street, station hall, platform, hotel room. The street is redrawn at night for 18.
- **Chapter 4:** dinner table, cinema front. The hotel room and the hall return.

# What this needs the app to do

- **Your country,** entered once like your name and never preloaded. It's taught as a word of your own.
- **Your family** (20), remembered for the finale.
- **Tap the picture** to answer: notes to pay with, places on a street.
- **More than one person** in a scene (19, 24).
- **Voice only,** no face (15, 17).

# Left out on purpose ({len(rest)} words)

Mostly near-duplicates, sets and classroom words. They stay on the flashcards.

{' · '.join(rest)}

# Build order

1. The proper site, with Lesson 1 on it, working offline.
2. Lessons 2 and 3. One new person (the desk woman) and one new feature (choosing your country).
3. Baseline role play, then one week using lessons 1 to 3.
4. **Nothing from Lesson 4 on until that week is over.** What it teaches will change how lessons are written.
5. If it holds up: lessons 4 to 6 and the room. Then chapters 2, 3 and 4, one at a time.
""")
open('course.md','w').write('\n'.join(o))
if __name__=='__main__':
    import collections
    n={w:sum(w in uses[k-1] or w in back[k] for k in range(home[w]+1,25)) for w in home}
    print('TOP',sorted(((v,w) for w,v in n.items()),reverse=True)[:22])
    early=[w for w in say if home[w]<18]
    print('per lesson back',{k:len(v) for k,v in back.items()});print('是 in',sum('是' in u for u in uses),'吗',sum('吗' in u for u in uses),'我',sum('我' in u for u in uses),'不',sum('不' in u for u in uses));print('early say words',len(early),collections.Counter(min(n[w],6) for w in early))
    0 and print('ids',[ (w,n[w]) for w in early if n[w]<=2][:60])
