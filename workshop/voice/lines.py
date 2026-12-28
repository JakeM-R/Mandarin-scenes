# id, text, english, speed, group
L=[
('hi1','你好！','Hello!',1,'1 · Hello'),('hi2','你好，你好！','Hello, hello!',1,'1 · Hello'),
('wang','你是王兰吗？','Are you Wang Lan?',1,'2 · Who are you?'),('name','你叫什么名字？',"What's your name?",1,'2 · Who are you?'),('called','你叫什么？','What are you called?',1,'2 · Who are you?'),('hiwang','你好，王兰！','Hello, Wang Lan! (you said yes by mistake)',1,'2 · Who are you?'),
('what','什么？','What?',1,"3 · He didn't catch it"),('whatname','什么名字？','What name?',1,"3 · He didn't catch it"),
('yes1','是，我是李明。',"Yes, I'm Li Ming.",1,'4 · You ask him'),('yes2','是，我是李明！你好！',"Yes, I'm Li Ming! Hello!",1,'4 · You ask him'),('yes3','是，我叫李明。',"Yes, I'm called Li Ming.",1,'4 · You ask him'),('iam','我叫李明。',"I'm called Li Ming.",1,'4 · You ask him'),('younot','你不是李明！我是李明！',"You're not Li Ming! I'm Li Ming!",1,'4 · You ask him'),('tease1','不是，我不是李明。',"No, I'm not Li Ming. (teasing)",1,'4 · You ask him'),('tease2','是，我是李明！',"Yes, I'm Li Ming! (the reveal)",1,'4 · You ask him'),
('notme','不是！我叫李明。',"No! I'm called Li Ming. (you got it backwards)",1,'4 · You ask him'),
('iamlm','我是李明！',"I am Li Ming! (you said he wasn't)",1,'4 · You ask him'),
('wangq','你叫王兰，是吗？',"You're called Wang Lan, right?",1,'5 · Last check'),('end','好！你好，你好！','Good! Hello, hello!',1,'5 · Last check'),('endwang','好！你好，王兰！','Good! Hello, Wang Lan!',1,'5 · Last check'),
('n-jake','好！你好，杰克！','Jake or Jack',1,'Names he can say'),('n-mark','好！你好，马克！','Mark',1,'Names he can say'),('n-anna','好！你好，安娜！','Anna',1,'Names he can say'),('n-tom','好！你好，汤姆！','Tom',1,'Names he can say'),('n-emma','好！你好，艾玛！','Emma',1,'Names he can say'),('n-lisa','好！你好，丽莎！','Lisa',1,'Names he can say'),]
S=[('hi1','你好！'),('hi2','你好，你好！'),('wang','你是王兰吗？'),('name','你叫什么名字？'),('called','你叫什么？'),('what','什么？'),('whatname','什么名字？'),('wangq','你叫王兰，是吗？'),('iam','我叫李明。'),('yes1','是，我是李明。'),('lmq','你是李明吗？'),('iamlm','我是李明。'),('tease1','不是，我不是李明。')]
E={a:c for a,_,c,_,_ in L};E['lmq']='Are you Li Ming?'
L+=[(a+'-s',t,E[a].split(' (')[0],.88,'Slow versions, for repeats and teaching') for a,t in S]
