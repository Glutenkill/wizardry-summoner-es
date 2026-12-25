# Rehace los textos de la intro (sprites 4bpp) con letra latina
import struct,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=0x38f198;DEST=0x3E0000
FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed.ttf',12)
X=[46,30,36,34,32,24,24,24,24,72,40,24,60,44,54]   # x fija de cada linea en pantalla
def linea(t,x=None):
    tw=int(FONT.getlength(t))+2
    off=0 if x is None else max(0,min(120-x-tw//2,236-x-tw))
    W=(off+tw+7)//8*8
    assert W<=240 and (x is None or x+off+tw<=238),(t,x,tw)
    im=Image.new('L',(W*4,64));d=ImageDraw.Draw(im)
    big=ImageFont.truetype(FONT.path,48);d.text((off*4+2*4,4),t,font=big,fill=255)
    a=np.array(im.resize((W,16),Image.LANCZOS)).astype(int)
    return np.clip((a*15+127)//255,0,15).astype(np.uint8)
def aplica(R):
    B=bytes(R);n=struct.unpack_from('<H',B,A+2)[0];L=struct.unpack_from('<%dI'%(2*n),B,A+8)
    ch=[(L[2*i],L[2*i+1]) for i in range(n)]
    txt=[l.rstrip('\n') for l in open(RAIZ+'/guion/intro.txt',encoding='utf-8') if l.strip()]
    lin=[(o,l) for o,l in ch[:-1] if l!=0x20];assert len(txt)==len(lin)
    T=[bytes(32)];idx={T[0]:0};mapas=[]
    for n,(t,(o,l)) in enumerate(zip(txt,lin)):
        im=linea(t,X[n]);w=im.shape[1]//8;m=[]
        for r in range(2):
            for c in range(w):
                p=im[r*8:r*8+8,c*8:c*8+8];b=(p[:,0::2]|(p[:,1::2]<<4)).tobytes()
                if b not in idx: idx[b]=len(T);T.append(b)
                m.append(idx[b])
        h=list(struct.unpack_from('<4H',B,A+o));h[3]=0x200|w
        mapas.append(struct.pack('<4H',*h)+struct.pack('<%dH'%len(m),*m))
    assert len(T)<=1000,len(T)
    q=DEST;nuevo=[];k=0
    for o,l in ch[:-1]:
        if l==0x20: nuevo.append((o,l));continue
        b=mapas[k];k+=1;R[q:q+len(b)]=b;nuevo.append((q-A,len(b)));q=(q+len(b)+3)&~3
    tb=b''.join(T);R[q:q+len(tb)]=tb;nuevo.append((q-A,len(tb)));q+=len(tb)
    assert q<0x400000
    for i,(o,l) in enumerate(nuevo): struct.pack_into('<II',R,A+8+8*i,o,l)
    return len(T)
