import re
HSK='''你好 你 我 好 叫 什么 名字 是 不 吗 中国 人 国 哪 认识 高兴 很 也 您 呢 对不起 没关系 谢谢 不客气 再见 请 再 说 一下 知道 一 二 三 四 五 六 七 八 九 十 零 两 几 个 多少 百 千 岁 第 半 有 没有 要 不要 对 想 这 那 这个 那个 吃 喝 水 茶 米饭 饭 菜 好吃 饺子 面条儿 包子 面包 鸡蛋 牛奶 水果 苹果 早饭 午饭 晚饭 饭店 钱 块 元 买 卖 贵 便宜 太 了 可以 在 哪儿 哪里 这儿 这里 那儿 那里 商店 超市 医院 前 后 边 外 外边 这边 那边 里 上 下 去 来 回 到 坐 车 出租车 火车 飞机 开车 的 和 都 还 能 给 找 做 吧 正在 现在 点 分 分钟 小时 时间 时候 今天 明天 昨天 上午 中午 下午 早上 晚上 白天 早 晚 年 月 号 日 星期 星期日 星期天 天 今年 明年 去年 开 家 住 房间 睡觉 睡 起床 休息 桌子 椅子 电视 手机 电话 打电话 喂 电脑 问题 事 没事 问 请问 病 生病 看病 忙 冷 热 有点儿 觉得 真 非常 天气 下雨 雨 雪 大 小 多 少 新 漂亮 他 她 我们 你们 他们 她们 朋友 男朋友 女朋友 大家 爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 儿子 女儿 孩子 家人 老师 学生 医生 同学 先生 女士 公司 工作 上班 下班 喜欢 爱 看 看见 听 听见 电影 电影院 玩 好玩儿 学 学习 读 写 字 汉字 汉语 中文 书 会 本 件 只 口 杯子 衣服 穿 东西 些 一些 它 它们 们 谁 怎么 怎么样 一点儿 一半 有些 有的 课 读书 书店 店 唱 歌 好看 好听 猫 狗 学校 大学 小学 中学 大学生 小学生 中学生 上学 上课 下课 这些 那些 哪个 哪些 男 女 小朋友 做饭 见 说话'''.split()
EX={'慢':'slow','英语':'English','辣':'spicy','杯':'cup of','洗手间':'toilet','左':'left','右':'right'}
CH=['First evening','Eating and paying','Getting around','People']
L=[
('Meeting someone','Arrivals hall, dusk','Li Ming','Say hello, give your name, ask someone theirs, say no','你好 你 我 好 叫 什么 名字 是 不 吗','',
 [('LM','你是王兰吗？','Are you Wang Lan?'),('You','不是，我叫{N}。','No, I’m called [Name].')],'He mistakes you for Wang Lan. This lesson is already built.','Luggage tag'),
('Where are you from?','Walking through the hall','Li Ming','Say where you’re from and ask back','中国 国 人 哪 也 呢 很 高兴 认识','',
 [('LM','你是哪国人？','Where are you from?'),('You','我是{C}人。你呢？','I’m from [country]. And you?'),('LM','我是中国人。认识你很高兴！','I’m Chinese. Great to meet you!'),('You','我也很高兴。','You too.')],'He guesses your country first, and gets it wrong. You pick your country once, the way you typed your name.','A postcard of home'),
('Sorry, say that again?','Information desk, same hall','A woman at the desk','Rescue yourself when you can’t follow','对不起 没关系 请 再 说 一下 谢谢 不客气 一点儿','慢 英语',
 [('You','对不起，你说英语吗？','Sorry, do you speak English?'),('Her','对不起，不说。','Sorry, I don’t.'),('You','请再说一下。请说慢一点儿。','Please say it again. A bit slower, please.'),('Her','没关系！','No problem!')],'She really does speak too fast to follow. Getting her to slow down is the whole lesson, and it works on everyone after this.','A folded map'),
('The taxi','Back seat at night, city lights going by','The driver','Say where you’re going and know when you’re there','您 去 哪儿 这 那 这个 那个 饭店 到 了 再见','',
 [('Driver','您好！去哪儿？','Hello! Where to?'),('You','我去这个饭店。','I’m going to this hotel.'),('Driver','是这个吗？','This one?'),('You','不是这个，是那个。','Not this one, that one.'),('Driver','到了！','Here we are!'),('You','谢谢，再见！','Thanks, bye!')],'Agree to the wrong hotel and he drives you there. You have to notice and say so.','A taxi receipt'),
('The hotel desk','Hotel lobby','The receptionist','Check in and catch your room number','有 房间 几 天 一 二 三 四 五 号 的','',
 [('You','你好！有房间吗？','Hello! Do you have a room?'),('Her','有。您叫什么名字？','Yes. What’s your name?'),('You','我叫{N}。','I’m called [Name].'),('Her','几天？','How many days?'),('You','三天。','Three days.'),('Her','您的房间是二三五号。','Your room is number 235.')],'The room number changes every time. She says it once and gives you the key. You need it in the next lesson.','Room key'),
('ALONE: The wrong room','Hotel corridor, late','A stranger','Everything so far, without help','','',
 [('Her','你好？','Hello?'),('You','对不起！这是你的房间吗？','Sorry! Is this your room?'),('Her','是。你的房间是几号？','Yes. What number is yours?'),('You','二三五。你叫什么名字？','235. What’s your name?'),('Her','我叫王兰。','I’m Wang Lan.')],'The woman in the room is the Wang Lan that Li Ming was waiting for.','A Do Not Disturb sign'),
('How many, how much?','Morning market, fruit stall','The stallholder','Buy something and understand the price','六 七 八 九 十 多少 钱 块 个 两 要','',
 [('Her','你好！你要几个？','Hello! How many do you want?'),('You','我要两个。多少钱？','Two, please. How much?'),('Her','十六块。','Sixteen.')],'You pay by picking the notes, so you have to have heard the number.','A bowl of fruit'),
('Ordering tea','Teahouse','The owner','Order drinks the way you want them','喝 茶 水 牛奶 想 热 冷 不要 和','杯',
 [('Him','你想喝什么？','What would you like to drink?'),('You','我想喝茶。','I’d like tea.'),('Him','要牛奶吗？','Do you want milk?'),('You','不要。一杯茶和一杯水，谢谢。','No. One tea and one water, thanks.')],'He brings exactly what you asked for, right or wrong.','A teacup'),
('The noodle shop','Small steamy noodle shop','The cook','Order food, ask if it’s spicy, say it’s good','没有 吃 面条儿 饺子 米饭 菜 好吃 有点儿 非常 太','辣',
 [('You','有饺子吗？','Do you have dumplings?'),('Him','没有。有面条儿。','No. There are noodles.'),('You','面条儿辣吗？','Are the noodles spicy?'),('Him','有点儿辣。','A little.'),('You','非常好吃！','Really delicious!')],'What you wanted is sold out, so you have to change your mind out loud.','Bowl and chopsticks'),
('Breakfast','Street breakfast stall, early sun','Li Ming','Say what you like and agree on something','早上 早饭 包子 鸡蛋 面包 水果 喜欢 我们 都 吧','',
 [('LM','早上好！我们吃早饭吧。','Morning! Let’s have breakfast.'),('You','好！有什么？','Great! What is there?'),('LM','有包子和鸡蛋。你喜欢什么？','Buns and eggs. What do you like?'),('You','我都喜欢！','I like all of it!')],'He remembers your room number trouble and teases you about it.','A steamer basket'),
('Too expensive','Night market, clothes stall','The stallholder','Ask to see something and bargain','买 贵 便宜 衣服 件 大 小 看 可以 好看','',
 [('You','我想看一下这个。','I’d like a look at this one.'),('Her','这件很好看！九十块。','This one’s lovely! Ninety.'),('You','太贵了！便宜一点儿，可以吗？','Too much! A bit cheaper, OK?'),('Her','七十块。','Seventy.'),('You','好，我买。','OK, I’ll take it.')],'Her price depends on how you push. Walking away with 再见 works too.','The jacket you bought'),
('ALONE: Dinner','Busy restaurant','A waitress','Order, react and pay, without help','','',
 [('Her','您好！想吃什么？','Hello! What would you like to eat?'),('You','我要饺子和一杯茶。','Dumplings and a tea.'),('Her','八十块。','Eighty.'),('You','对不起，这个不是我的。','Sorry, this one isn’t mine.')],'There’s a dish on the bill that you never ordered.','A paper lantern'),
('Where is it?','City street, midday','A passer-by','Ask where something is and follow the answer','请问 在 这儿 那儿 里 前 后 边 超市 商店','洗手间',
 [('You','请问，洗手间在哪儿？','Excuse me, where’s the toilet?'),('Her','在超市里。','In the supermarket.'),('You','超市在哪儿？','Where’s the supermarket?'),('Her','在商店后边。','Behind the shop.')],'You tap the right place in the picture, so you must have understood.','A shopping bag'),
('Directions','Same street, further on','An old man with a bird cage','Ask the way and check you got it','怎么 上 下 这边 那边 外边 医院 书店 知道','左 右',
 [('You','请问，书店怎么去？','Excuse me, how do I get to the bookshop?'),('Him','去那边，在医院右边。','That way, to the right of the hospital.'),('You','是这边吗？','This way?'),('Him','不是这边，是那边！','Not this way, that way!')],'He points one way and says the other. Trust the words.','A book'),
('The train station','Station hall, ticket window','The ticket clerk','Say where and when you want to go','火车 车 坐 今天 明天 上午 下午 回 来 时候','',
 [('You','我想坐火车去上海。','I’d like to take the train to Shanghai.'),('Her','什么时候去？','When?'),('You','明天上午。','Tomorrow morning.'),('Her','几个人？','How many people?'),('You','一个人。明天下午回来。','One. Coming back tomorrow afternoon.')],'She reads your booking back with one mistake in it.','Train ticket, pinned up'),
('Telling the time','Station platform','Another traveller','Ask the time and know if you’re late','现在 点 分 半 分钟 小时 时间 开 还 晚','',
 [('You','请问，现在几点？','Excuse me, what time is it?'),('Him','九点半。','Half past nine.'),('You','火车几点开？','When does the train leave?'),('Him','九点四十。还有十分钟！','Nine forty. Ten minutes left!')],'The station clock is real and it’s running.','Wall clock, showing the real time'),
('Making plans','Your hotel room, on the phone','Li Ming','Take a phone call and arrange to meet','喂 打电话 给 晚上 中午 忙 饭 找 见 星期','',
 [('LM','喂！你今天晚上忙吗？','Hello! Are you busy tonight?'),('You','不忙。','No.'),('LM','我们去吃饭吧。七点，我去找你。','Let’s go and eat. Seven, I’ll come and find you.'),('You','好，晚上见！','OK, see you tonight!')],'You only have his voice. There’s no face to help you.','A phone by the bed'),
('ALONE: Lost','City at night, light rain','Three strangers, one after another','Find your way back, without help','','',
 [('You','请问，饭店怎么去？','Excuse me, how do I get to the hotel?'),('Him','对不起，我不知道。','Sorry, I don’t know.'),('You','请问，现在几点？','Excuse me, what time is it?'),('Her','七点。饭店在那边，超市后边。','Seven. The hotel’s that way, behind the supermarket.')],'The first person can’t help and the second talks too fast. Li Ming is waiting at seven.','Umbrella by the door'),
('Li Ming’s friends','A dinner table, warm and loud','Li Ming, Wang Lan and a friend','Introduce people and ask who’s who','他 她 谁 朋友 男朋友 女朋友 他们 你们 大家 真','',
 [('LM','大家好！这是我的朋友，{N}。','Hi everyone! This is my friend [Name].'),('WL','我们认识！','We’ve met!'),('LM','你们认识？她是你的女朋友吗？','You’ve met? Is she your girlfriend?'),('You','不是！他是谁？','No! Who’s he?')],'Wang Lan recognises you from the wrong room and tells everyone.','A group photo'),
('Family','Same table, later','Wang Lan','Talk about your family','爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 家 孩子 口 岁','',
 [('WL','你家有几口人？','How many are in your family?'),('You','五口人。爸爸、妈妈、姐姐、弟弟和我。','Five. Dad, Mum, my sister, my brother and me.'),('WL','你弟弟几岁？','How old is your brother?'),('You','二十岁。','Twenty.')],'Any true answer works. She remembers it and asks about it later.','Framed family photo'),
('Work','Tea after dinner','Wang Lan','Say what you do','做 工作 公司 上班 下班 老师 学生 医生 学 中文','',
 [('WL','你做什么工作？','What do you do?'),('You','我在公司工作。你呢？','I work at a company. And you?'),('WL','我是老师。你明天上班吗？','I’m a teacher. Are you working tomorrow?'),('You','不上班。我在中国学中文。','No. I’m learning Chinese in China.')],'You guess her job from what she says before she tells you.','A notebook on the desk'),
('What you like','Outside a cinema, neon','Wang Lan','Talk about what you enjoy and give an opinion','爱 电影 电影院 听 唱 歌 好听 觉得 玩 好玩儿','',
 [('WL','我们去电影院吧。你喜欢看什么电影？','Let’s go to the cinema. What films do you like?'),('You','我爱看中国电影。','I love Chinese films.'),('WL','你爱唱歌吗？','Do you like singing?'),('You','爱听，不爱唱。','Listening yes, singing no.')],'Disagree with her and you have to say what you think instead.','A film poster'),
('Feeling ill','Your hotel room, grey morning','Li Ming','Say what’s wrong and what you need','生病 看病 怎么样 休息 睡觉 昨天 天气 下雨 没事 能','',
 [('LM','你怎么了？','What’s wrong?'),('You','我生病了。','I’m ill.'),('LM','昨天下雨，天气太冷了。去看病吧。','It rained yesterday and it was too cold. Go and see a doctor.'),('You','没事，我想睡觉。','It’s nothing, I want to sleep.'),('LM','好，你休息吧。','OK, you rest.')],'He keeps offering things. You have to turn him down kindly.','A flask of hot water'),
('ALONE: The last night','The arrivals hall again','Li Ming, Wang Lan, then someone new','Say goodbye, then help someone else','','',
 [('LM','你什么时候回来？','When are you coming back?'),('You','我也不知道。认识你们很高兴！','I don’t know either. I’m so glad I met you both!'),('New','你好！你是李明吗？','Hello! Are you Li Ming?'),('You','不是。他是李明。你叫什么名字？','No. He’s Li Ming. What’s your name?')],'Someone who has just landed asks you the question you once asked. This time you’re the one who can help.','The view from the window, at dawn'),
]
names={'李明','王兰','上海','{N}','{C}'}
known=set();seen={};bad=[];need=[]
def seg(t,V):
    t=re.sub(r'[，。！？、\s]','|',t);out=[];i=0
    while i<len(t):
        if t[i]=='|':i+=1;continue
        for n in(3,2,1):
            w=t[i:i+n]
            if w in V:out.append(w);i+=n;break
        else:out.append('??'+t[i]);i+=1
    return out
for k,(t,pl,who,can,w,ex,d,c,room) in enumerate(L,1):
    ws=w.split();es=ex.split()
    for x in ws:
        if x not in HSK:bad.append((k,'not HSK1',x))
        if x in seen:bad.append((k,'dup',x,seen[x]))
        seen[x]=k
    known|=set(ws)|set(es)
    for _,z,_ in d:
        for u in seg(z,known|names):
            if u.startswith('??'):need.append((k,z,u))
    if ws:
        used={u for _,z,_ in d for u in seg(z,known|names)}
print('bad',bad);print('untaught',need);print('HSK words',len(seen),'extras',len(EX),'of',len(HSK),len(set(HSK)))
print([ (k,len(l[4].split())+len(l[5].split())) for k,l in enumerate(L,1)])
rest=[x for x in HSK if x not in seen];print(len(rest),' '.join(rest))

from pypinyin import pinyin,Style
FIX={'你好':'nǐ hǎo','不客气':'bú kèqi','没关系':'méi guānxi','对不起':'duìbuqǐ','谢谢':'xièxie','名字':'míngzi','什么':'shénme','认识':'rènshi','高兴':'gāoxìng','一下':'yíxià','一点儿':'yìdiǎnr','这个':'zhège','那个':'nàge','多少':'duōshao','不要':'bú yào','面条儿':'miàntiáor','饺子':'jiǎozi','包子':'bāozi','早上':'zǎoshang','晚上':'wǎnshang','喜欢':'xǐhuan','便宜':'piányi','衣服':'yīfu','哪儿':'nǎr','这儿':'zhèr','那儿':'nàr','有点儿':'yǒudiǎnr','知道':'zhīdao','时候':'shíhou','朋友':'péngyou','男朋友':'nán péngyou','女朋友':'nǚ péngyou','他们':'tāmen','你们':'nǐmen','我们':'wǒmen','爸爸':'bàba','妈妈':'māma','哥哥':'gēge','姐姐':'jiějie','弟弟':'dìdi','妹妹':'mèimei','孩子':'háizi','学生':'xuésheng','医生':'yīshēng','觉得':'juéde','好玩儿':'hǎowánr','天气':'tiānqì','休息':'xiūxi','睡觉':'shuìjiào','没事':'méi shì','怎么样':'zěnmeyàng','怎么':'zěnme','外边':'wàibian','这边':'zhèbian','那边':'nàbian','吗':'ma','呢':'ne','吧':'ba','了':'le','的':'de','谁':'shéi','中国':'Zhōngguó','中文':'Zhōngwén','英语':'Yīngyǔ','洗手间':'xǐshǒujiān','打电话':'dǎ diànhuà','还':'hái','都':'dōu','喂':'wéi','没有':'méiyǒu','看':'kàn','分':'fēn','大':'dà','好看':'hǎokàn','好吃':'hǎochī','好听':'hǎotīng','给':'gěi','个':'gè','觉得':'juéde','便宜':'piányi','饭店':'fàndiàn','房间':'fángjiān','里':'lǐ','上':'shàng','要':'yào'}
py=lambda w:FIX.get(w) or ''.join(x[0] for x in pinyin(w,style=Style.TONE))
W=lambda ws:' · '.join(f'{x} {py(x)}' for x in ws)
seen_n=len(seen)
o=[f"""# Course 1: a trip to China (24 lessons)

*28 December 2026. For Jake to approve before anything is built. This replaces the lesson order in `mandarin-audio-curriculum.md`, whose word list is still the source. How a lesson works is in `scene-app-prd.md`.*

## The shape

- **One trip, start to finish,** in four chapters of six lessons. It begins and ends at the same window in the arrivals hall.
- **20 lessons teach, 4 don't.** Lessons 6, 12, 18 and 24 have no new words and no help. They use everything so far.
- **{seen_n} of the 300 HSK 1 words,** plus {len(EX)} a traveller needs that aren't on the list, plus 走 zǒu (walk), which people say in directions and you'll only hear.
- **9 to 11 new words a lesson.** Every conversation below uses only words taught by that point, plus names. A script checks this.
- **Every lesson has a catch:** one thing that goes wrong or has to be noticed, so you can't get through it on autopilot.
- **Old words return in each "From memory" part,** from the last lesson and from earlier ones.

The conversations are the target for each lesson, not the full script. Each one gets variations, wrong turns and reactions when it's written.
"""]
for k,(t,pl,who,can,w,ex,d,c,room) in enumerate(L,1):
    if k%6==1:o.append(f"\n---\n\n# Chapter {k//6+1}: {CH[k//6]}\n")
    n=len(w.split())+len(ex.split())
    o.append(f"## {k}. {t}\n\n**{pl}, with {who[0].lower()+who[1:] if who.split()[0] in('A','The','An','Another','Three') else who}.** {can}.\n")
    for a,z,e in d:
        nm={'LM':'Li Ming','WL':'Wang Lan','New':'Newcomer'}.get(a,a)
        o.append(f"- **{nm}:** {z.replace('{N}','[Name]').replace('{C}','[Country]')} *{e}*")
    o.append(f"\n**The catch:** {c}\n")
    o.append((f"**New words ({n}):** {W(w.split())}"+(f"  \n**Travel extras:** "+' · '.join(f'{x} {py(x)} ({EX[x]})' for x in ex.split()) if ex else '')) if n else '**New words:** none.')
    o.append(f"\n**Leaves in your room:** {room[0].lower()+room[1:] if room.split()[0] in('A','The') else room}.\n")
o.append(f"""
---

# People

| Who | Lessons | Voice |
|---|---|---|
| Li Ming | 1, 2, 10, 17, 19, 23, 24 | Bronze, as now |
| Wang Lan | 6, 19–22, 24 | Porcelain or Lantern, Jake picks by ear |
| Driver, cook, tea-shop owner, old man | 4, 8, 9, 14 | Teak and others from the same free voice model |
| Desk staff, stallholders, clerk, waitress | 3, 5, 7, 11, 12, 15 | Others from the same free voice model |

Wang Lan is usually a woman's name, and she turns out to be a woman. That settles the earlier note about it: Li Ming had never met either of you.

# Pictures needed

Made in Jake's image generator from prompts Claude writes.

- **Chapter 1:** the hall is done. New: taxi back seat, hotel lobby, hotel corridor. New people: desk woman, driver, receptionist, Wang Lan.
- **Chapter 2:** market, teahouse, noodle shop, breakfast street, restaurant. The market returns at night for lesson 11.
- **Chapter 3:** city street, station hall, platform, hotel room. The street returns at night in the rain for lesson 18.
- **Chapter 4:** dinner table, cinema front. The hotel room and the hall return.

# What this needs the app to do

- **Your country,** entered once like your name and never preloaded. Country names aren't HSK 1 words, so yours is taught as a word of your own.
- **Tap the picture** to answer: notes to pay with, places on a street, a room key.
- **More than one person** in a scene (18, 19, 20, 24).
- **Voice only,** no face (17).

# Left out on purpose ({len(rest)} words)

Mostly near-duplicates (哪里 beside 哪儿), sets (大学生, 中学生, 小学生) and classroom words. They stay on the flashcards.

{' · '.join(rest)}

# Build order

1. The proper site, with Lesson 1 on it, working offline.
2. Lessons 2 and 3. Both use the arrivals hall, so the only new art is the desk woman.
3. One week using lessons 1 to 3. Baseline role play before it starts.
4. If it holds up: lessons 4 to 6 and the room.
5. Chapters 2, 3 and 4, a chapter at a time, changed by what the one before taught us.
""")
open('course.md','w').write('\n'.join(o))
