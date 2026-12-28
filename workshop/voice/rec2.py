src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out3/');exec(src)
inf={}
C=[r.split() for r in '''au Australia 澳大利亚 Àodàlìyà
br Brazil 巴西 Bāxī
ca Canada 加拿大 Jiānádà
cl Chile 智利 Zhìlì
co Colombia 哥伦比亚 Gēlúnbǐyà
cz Czechia 捷克 Jiékè
dk Denmark 丹麦 Dānmài
eg Egypt 埃及 Āijí
fi Finland 芬兰 Fēnlán
fr France 法国 Fǎguó
de Germany 德国 Déguó
gr Greece 希腊 Xīlà
hu Hungary 匈牙利 Xiōngyálì
in India 印度 Yìndù
id Indonesia 印度尼西亚 Yìndùníxīyà
ie Ireland 爱尔兰 Ài’ěrlán
it Italy 意大利 Yìdàlì
jp Japan 日本 Rìběn
ke Kenya 肯尼亚 Kěnníyà
my Malaysia 马来西亚 Mǎláixīyà
mx Mexico 墨西哥 Mòxīgē
nl Netherlands 荷兰 Hélán
nz New_Zealand 新西兰 Xīnxīlán
ng Nigeria 尼日利亚 Nírìlìyà
no Norway 挪威 Nuówēi
pk Pakistan 巴基斯坦 Bājīsītǎn
ph Philippines 菲律宾 Fēilǜbīn
pl Poland 波兰 Bōlán
pt Portugal 葡萄牙 Pútáoyá
ro Romania 罗马尼亚 Luómǎníyà
ru Russia 俄罗斯 Éluósī
sg Singapore 新加坡 Xīnjiāpō
za South_Africa 南非 Nánfēi
kr South_Korea 韩国 Hánguó
es Spain 西班牙 Xībānyá
se Sweden 瑞典 Ruìdiǎn
ch Switzerland 瑞士 Ruìshì
th Thailand 泰国 Tàiguó
tr Türkiye 土耳其 Tǔ’ěrqí
ua Ukraine 乌克兰 Wūkèlán
gb UK 英国 Yīngguó
us USA 美国 Měiguó
vn Vietnam 越南 Yuènán'''.split('\n')]
LN=dict(where='你是哪国人？',cn='我是中国人。',cnne='我是中国人，你呢？',iamne='我叫李明，你呢？',yescn='是，我是中国人。',cnq='你也是中国人吗？',glad='认识你很高兴！',metoo='我也很高兴！',me='我很高兴！',happyq='你高兴吗？')
jobs=[(k,t,1) for k,t in LN.items()]+[(k+'-s',LN[k],.88) for k in('where','cn','cnne','iamne','glad','metoo','cnq','happyq')]
for id,_,z,_ in C:jobs+=[('c-'+id,f'你是{z}人！',1),('k-'+id,f'你是{z}人吗？',1)]
raw={}
for k,t,sp in jobs:
    v=line(t,sp);save(k,v[0],t,'','',v[1])
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out3/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    raw[k]=dict(t=t,m=''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e))
    if not k.startswith('k-'):print(k,t,v[1],inf[k]['d'])
json.dump(raw,open('out3/clips.json','w'),ensure_ascii=False);json.dump(C,open('out3/countries.json','w'),ensure_ascii=False)
