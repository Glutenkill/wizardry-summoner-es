import os
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import glob,struct
ROM=glob.glob(RAIZ+'/rom/*.gba')[0]
T={}
def put(a,s):
    for i,c in enumerate(s):
        if c!='□': T[a+i]=c
put(0,"　■－＋×＊？÷＝：％！／。”’＠＆＄～●○＞＜「」（）｛｝、．・")
put(0x24,"…“‘＃0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ")
put(0x50,"abcdefghijklmnopqrstuvwxyz")
K="あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもや□ゆ□よらりるれろわ□を□んがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽぁぃぅぇぉゃ□ゅ□ょっ"
put(0x6e,K);T[0xc7]='ー'
put(0xc8,''.join(chr(ord(c)+0x60) if 'ぁ'<=c<='ん' else c for c in K));T[0x121]='ヴ'
put(0x122,"①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳")
put(0x140,"咍□町戦闘変更全滅通信相手準備押受側送転完了発生度同名存在接続中左右決定内容選択")
put(0x168,"闇恐怖者一人旅現代子太陽無情見習前頭領駆出世切裂")
put(0x180,"大国城主馬罷段下訓練場商店寺院宿屋酒王宮消幕易冥台集仲間図鉛迷冒険洞時空断疲状態罪源再開異常強利")
put(0x1b0,"的初期化設呪文削除離使去道具身守唱解深祈願回息失敗複上放正体識別明照呼罪助逃引寄地階吸放深以友好")
put(0x1e0,"弱□頭入力組足装備詠念成功次経験恒必要動行金何格拾持物預宝箱立気召喚用方老衰死亡喚残敵手可能売却")
put(0x210,"元字予試作移運演火柱蝶歩音玉録則刀短弓悪鉄吊吹書水刃非返即他祇攻天悪既知先□率少追牙，泉陣休来□")
put(0x240,"品命心向色土古封所住打印近男私任目黒白分床光伝幽倒仕木巨井女今冷赤役性飲礼緊込待良財血長永悟本当")
put(0x270,"血共丈夫不形眠唯投伯笑多充日界面白常限己挑門包探公殺件若理叶民安宮ヶ取外未朝辺党々部列長早彼曲商")
put(0x2a0,"泉洋秘追求連称号与我救忌病底訪付途羽配久平和合塔支狂展程村▲▼")
CTRL={0xfffe:'\n',0xffff:''}
D=open(ROM,'rb').read()
import hashlib
assert hashlib.sha1(D).hexdigest()=='c4ddb35319b8ed0f2e3d281ad93e42a0db757cd5','La ROM no es Wizardry Summoner (Japan) (Rev 1)'
U=struct.unpack('<%dH'%(len(D)//2),D)
def dec(codes): return ''.join(T.get(c,CTRL.get(c,'<%x>'%c)) for c in codes)
for a,c in {0x185:'鹿',0x186:'殿',0x195:'簡',0x197:'寝',0x19d:'鑑',0x1a8:'電',0x1af:'制',0x1b9:'職',0x1c9:'復',0x1cb:'敵',0x1dc:'済',0x1e8:'囁',0x1f0:'値',0x1f7:'捨',0x201:'余',0x20a:'散',0x216:'還',0x21a:'撃',0x21e:'鍵',0x21f:'剣',0x223:'裏',0x225:'爪',0x227:'雪',0x22a:'跳',0x23f:'口',0x251:'思',0x252:'自',0x257:'座',0x263:'紙',0x278:'扱',0x279:'伺',0x288:'会',0x290:'含',0x296:'迎',0x297:'覚',0x2a0:'東',0x2a5:'達',0x2ba:'戻'}.items(): T[a]=c
