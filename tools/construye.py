import os
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construye la ROM en castellano: fuente + ancho variable + textos
import sys,json,glob,re,hashlib;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tabla import *
import zlib
B=RAIZ+'/'
R=bytearray(D)
F8,F10=0x31580,0x34170
INV={}
for k,v in T.items(): INV.setdefault(v,k)
ES=dict(zip("áéíóúüñÁÉÍÓÚÜÑ¿¡",[0x6a,0x6b,0x6c,0x6d,0x4c,0x4d,0x4e,0x4f,0xbf,0xc1,0xc4,0xc5,0xc6,0x119,0x11b,0x11e]))
ESP=0x21                                   # espacio estrecho
AS={'-':'－','+':'＋','?':'？','!':'！','/':'／','.':'．',',':'，',':':'：','%':'％','(':'（',')':'）','=':'＝','&':'＆','"':'”',"'":'’','*':'＊','<':'＜','>':'＞','@':'＠','#':'＃','~':'～','«':'「','»':'」','■':'■'}
def code(c):
    if c==' ':return ESP
    if c in ES:return ES[c]
    if c=='　':return 0
    c=AS.get(c,c)
    if c not in INV: raise ValueError('sin glifo: %r'%c)
    return INV[c]
def enc(s):
    o=[];i=0
    while i<len(s):
        m=re.match(r'\{([xyvc])([0-9a-f]+)\}',s[i:])
        if m:
            k,n=m.groups();o.append({'x':0x8000,'y':0x8100,'c':0x8300}[k]+int(n) if k!='v' else 0x8200+int(n,16));i+=m.end();continue
        if s[i]=='\n':o.append(0xfffe)
        else:o.append(code(s[i]))
        i+=1
    return o+[0xffff]
# ---------- glifos: filas como enteros con bit alto = columna 0
def get(f,c): return [R[f+c*8+r] for r in range(8)] if f==F8 else [R[f+c*20+2*r]<<8|R[f+c*20+2*r+1] for r in range(10)]
def put(f,c,g):
    for r,v in enumerate(g):
        if f==F8:R[f+c*8+r]=v&255
        else:R[f+c*20+2*r]=v>>8;R[f+c*20+2*r+1]=v&255
def art(rows,w): return [int(x.replace('.','0').replace('#','1').ljust(w,'0'),2) for x in rows]
A8={
'á':"...#. ..#.. .###. ....# .#### #...# .####",'é':"...#. ..#.. .###. #...# ##### #.... .###.",
'í':".# #. .. #. #. #. #.",'ó':"...#. ..#.. .###. #...# #...# #...# .###.",'ú':"...#. ..#.. #...# #...# #...# #...# .####",
'ü':".#.#. ..... #...# #...# #...# #...# .####",'ñ':".#### ..... ####. #...# #...# #...# #...#",
'Á':"..#.. ..... .###. #...# ##### #...# #...#",'É':"..#.. ..... ##### #.... ####. #.... #####",'Í':".#. ... ### .#. .#. .#. ###",
'Ó':"..#.. ..... .###. #...# #...# #...# .###.",'Ú':"..#.. ..... #...# #...# #...# #...# .###.",'Ü':".#.#. ..... #...# #...# #...# #...# .###.",
'Ñ':".##.# #.##. #...# ##..# #.#.# #..## #...#",'¿':"..#.. ..... ..#.. .#... #.... #...# .###.",'¡':"#. .. #. #. #. #. #."}
for k,v in {'g':"..... ..... .#### #...# #...# .#### ....# .###.",'l':"#. #. #. #. #. #. ## ..",'p':"..... ..... ####. #...# #...# ####. #.... #....",'y':"..... ..... #...# #...# #...# .#### ....# .###.",'q':"..... ..... .#### #...# #...# .#### ....# ....#"}.items(): put(F8,INV[k],art(v.split(),8))
for k,v in A8.items(): put(F8,ES[k],art(v.split()+['0'],8))
def left(g,w):
    m=0
    for v in g:m|=v
    if not m:return g
    s=w-m.bit_length();return [(v<<s)&((1<<w)-1) for v in g]
g=lambda c:left(get(F10,INV[c]),16)
def acc(base,drop,mark,col):
    b=[v for i,v in enumerate(g(base)) if i not in drop]        # cuerpo recortado
    b=b[:-1];top=[v for v in b if v]
    n=9-len(top);m=art(mark,16);m=[v>>col for v in m]
    return [ (m[i] if i<len(m) else 0) for i in range(n)]+top+[0]
AG=['.#','#.'];TI=['.##.#','#.##.'];DI=['##..##'] 
for k,b,dr,mk,col in [('á','a',(7,),AG,3),('é','e',(6,),AG,3),('ó','o',(5,),AG,3),('ú','u',(5,),AG,3),('ü','u',(),DI,1),('ñ','n',(5,),TI,1),
  ('Á','A',(1,3,4),AG,3),('É','E',(2,3,6),AG,3),('Ó','O',(3,4,5),AG,3),('Ú','U',(2,3,4),AG,3),('Ü','U',(3,4),DI,1),('Ñ','N',(3,6,7),TI,1)]:
    put(F10,ES[k],acc(b,dr,mk,col))
put(F10,ES['í'],art(".# #. .. #. #. #. #. #. #. ..".split(),16))
put(F10,ES['Í'],art("..# .#. ### .#. .#. .#. .#. .#. ### ...".split(),16))
def rot(c,w=16):
    x=g(c)[:9][::-1];o=[int(format(v,'016b')[::-1],2) for v in x];return left(o,16)+[0]
put(F10,ES['¿'],rot('？'));put(F10,ES['¡'],rot('！'))
# letras latinas y signos pegados a la izquierda
lat=[INV[c] for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]+[INV[AS[c]] for c in "?!.,:%()-+/\"'*&=<>"]+[INV[c] for c in "「」…"]
W8=bytearray([8]*1024);W10=bytearray([10]*1024)
for f,W,w in((F8,W8,8),(F10,W10,16)):
    for c in lat+list(ES.values()):
        x=left(get(f,c),w);put(f,c,x);m=0
        for v in x:m|=v
        low=(m&-m).bit_length()-1; W[c]=min(w-low+1,8 if w==8 else 10)
    dg=[INV[c] for c in '0123456789']
    if f==F8:
        for c in dg: # cifras a 6 px, todas iguales
            x=get(f,c);put(f,c,[(v<<1)&255 if INV['1']==c else (v<<2)&255 for v in x])
            W[c]=6
        W[0]=6;W[ESP]=4
    else:
        for c in dg: put(f,c,[(v<<1)&0xffff for v in get(f,c)]);W[c]=8
        W[0]=8;W[ESP]=5
# ---------- fuentes estrechas: mismas letras españolas
AC,TL,DI='..#','###','#.#'
CU={'a':"##. ..# .## #.# .##",'e':".#. #.# ### #.. .##",'i':".#. .#. .#. .#. .#.",'o':".#. #.# #.# #.# .#.",'u':"#.# #.# #.# #.# .##",'n':"##. #.# #.# #.# #.#",
    'A':".#. #.# ### #.# #.# #.#",'E':"### #.. ##. #.. #.. ###",'I':"### .#. .#. .#. .#. ###",'O':".#. #.# #.# #.# #.# .#.",'U':"#.# #.# #.# #.# #.# ###",'N':"#.# ### ### ### #.# #.#"}
for k,(m,b) in {'á':(AC,'a'),'é':(AC,'e'),'í':(AC,'i'),'ó':(AC,'o'),'ú':(AC,'u'),'ü':(DI,'u'),'ñ':(TL,'n'),
                'Á':(AC,'A'),'É':(AC,'E'),'Í':(AC,'I'),'Ó':(AC,'O'),'Ú':(AC,'U'),'Ü':(DI,'U'),'Ñ':(TL,'N')}.items():
    rows=[m]+([ '...'] if b.islower() else [])+CU[b].split()
    put(0x32B78,ES[k],[v>>1 for v in art((rows+['...']*8)[:8],8)]) if False else None
    g8=[v>>1 for v in art((rows+['...']*8)[:8],8)]
    for r,v in enumerate(g8): R[0x32B78+ES[k]*8+r]=v
R[0x32B78+ES['¿']*8:0x32B78+ES['¿']*8+8]=bytes(v>>1 for v in art(".#. ... .#. #.. #.# .#. ... ...".split(),8))
R[0x32B78+ES['¡']*8:0x32B78+ES['¡']*8+8]=bytes(v>>1 for v in art(".#. ... .#. .#. .#. .#. ... ...".split(),8))
# ---------- parche de ancho variable
P=0x3a0000
def h(a,*v):
    for i,x in enumerate(v): struct.pack_into('<H',R,a+2*i,x)
def bl(a,t):
    o=t-(a+4);assert -(1<<22)<=o<(1<<22);h(a,0xf000|(o>>12&0x7ff),0xf800|(o>>1&0x7ff))
assert set(R[P:P+0x50000])=={0xff}
W8a,W10a=P+0x100,P+0x500
R[W8a:W8a+1024]=W8;R[W10a:W10a+1024]=W10
def tramp(a,fn): h(a,0x1c0e,0x4d00,0x4728,0x46c0);struct.pack_into('<I',R,a+8,0x8000001+fn)   # mov r6,r1; ldr r5,=fn; bx r5
def adv(a,t): h(a,0x4902,0x5d89,0x7ca0,0x1840,0x4770,0x46c0);struct.pack_into('<I',R,a+12,0x8000000+t)
tramp(P,0x3cb48);adv(P+0x10,W8a);tramp(P+0x20,0x3c81c);adv(P+0x30,W10a)
h(P,0x1c0e,0x4d01);h(P+0x20,0x1c0e,0x4d01)
assert R[0x3cee2:0x3cee6]==bytes.fromhex('a07c0830') and R[0x3cef8:0x3cefc]==bytes.fromhex('a07c0a30')
bl(0x3cede,P);bl(0x3cee2,P+0x10);bl(0x3cef4,P+0x20);bl(0x3cef8,P+0x30)
# ---------- nombres largos (ver nombres.s)
import subprocess
subprocess.run(['arm-none-eabi-as','-mcpu=arm7tdmi','-mthumb','-o','/tmp/n.o',B+'tools/nombres.s'],check=True)
subprocess.run(['arm-none-eabi-objcopy','-O','binary','/tmp/n.o','/tmp/n.bin'],check=True)
SY={l.split()[2]:int(l.split()[0],16) for l in subprocess.run(['arm-none-eabi-nm','/tmp/n.o'],capture_output=True,text=True).stdout.splitlines() if len(l.split())==3}
NB=open('/tmp/n.bin','rb').read();NP=P+0x900;assert len(NB)<0x700;R[NP:NP+len(NB)]=NB
def salta(a,s): assert a%4==0;h(a,0x4b00,0x4718);struct.pack_into('<I',R,a+4,0x8000001+NP+SY[s])
salta(0x3d738,'copia');salta(0x3d70c,'mide');salta(0x3c21c,'letra')
# nombre al azar: el juego genera 3 katakana al pulsar START con el nombre vacío
assert struct.unpack_from('<H',D,0x544ba)[0]==0x2502
h(0x54492,0x4669);bl(0x54494,NP+SY['nombre2']);o=0x544b6-(0x54498+4);h(0x54498,0xe000|((o>>1)&0x7ff))
for a in range(0x5449a,0x544b6,2): h(a,0x46c0)
h(0x544ba,0x1c05)
NOMBRES=['Alonso','Beatriz','Rodrigo','Jimena','Sancho','Elvira','Gonzalo','Urraca','Inés','Diego','Leonor','Martín','Teresa','Álvaro','Blanca','Nuño']
TN=0x3F8000;assert set(D[TN:TN+512])=={0xff}
for k,n in enumerate(NOMBRES):
    e=enc(n);assert len(e)<=9,n;struct.pack_into('<%dH'%len(e),R,TN+32*k,*e)
assert R[0x3c082:0x3c086]==bytes.fromhex('8046161c') and R[0x3c156:0x3c15a]==bytes.fromhex('8046171c')
bl(0x3c082,NP+SY['pon1']);bl(0x3c156,NP+SY['pon2'])
def destino(i):
    a,b=struct.unpack_from('<HH',D,i)
    if a>>11==0x1e and b>>11==0x1f:
        o=(a&0x7ff)<<12|(b&0x7ff)<<1
        return i+4+(o-0x800000 if o&0x400000 else o)
for i in range(0x40000,0x69000,2):
    if destino(i) in (0x3c078,0x3c14c):
        for k in range(1,12):
            x=struct.unpack_from('<H',D,i-2*k)[0]
            if x>>8==0x23:
                if x&255==12: h(i-2*k,0x230f)
                if x&255==5: h(i-2*k,0x2309)
                break
# ---------- textos
TX=json.load(open(B+'build/textos.json'));tr={}
for f in sorted(glob.glob(B+'build/es_*.json')): tr.update(json.load(open(f)))
def ancho(s,W):
    m=x=0
    for c in enc(s):
        if c==0xffff:break
        if c==0xfffe or 0x8100<=c<0x8200:x=0
        elif 0x8000<=c<0x8100:x=c&255
        elif 0x8200<=c<0x8300:x+=0
        elif c<0x8000:x+=W[c]
        m=max(m,x)
    return m
if __name__=='__main__':
    q=P+0x3000;pool={}
    for o in TX: struct.pack_into('<I',R,P+0x1000+4*o['id'],0x8000000+int(o['dir'],16));n=0;err=[]
    for o in TX:
        s=tr.get(str(o['id']))
        if s is None: continue
        if sorted(re.findall(r'\{v..\}',s))!=sorted(re.findall(r'\{v..\}',o['jp'])): err.append((o['id'],'variables',o['jp'],s))
        e=enc(s);b=struct.pack('<%dH'%len(e),*e)
        if b not in pool:
            struct.pack_into('<HH',R,q,o['id'],0);q+=4;pool[b]=q;R[q:q+len(b)]=b;q=(q+len(b)+3)&~3
        struct.pack_into('<I',R,P+0x1000+4*o['id'],0x8000000+pool[b])
        for p in o['ptr']: struct.pack_into('<I',R,int(p,16),0x8000000+pool[b])
        n+=1
    assert q<0x3e0000 and len(R)==len(D)
    import intro_es
    print('intro: %d bloques'%intro_es.aplica(R))
    import pulsa; pulsa.aplica(R); pulsa.firma(R)
    open(B+'build/wizardry-summoner-es.gba','wb').write(R)
    print('textos puestos %d de %d (%.0f%%); espacio usado %d KB'%(n,len(TX),100*n/len(TX),(q-P)//1024))
    for e in err: print('AVISO',e)
