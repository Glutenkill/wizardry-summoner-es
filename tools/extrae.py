import os
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Extrae todos los textos: punteros -> cadena con controles legibles
import sys,json;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tabla import *
LO,HI=0x11000,0x21c00
def stream(t):
    i=t//2;o=[]
    while i<HI//2 and len(o)<900:
        c=U[i]
        if c==0xffff: return o,i*2+2
        if not(c<0x2bf or c==0xfffe or 0x8000<=c<0x8400): return None
        o.append(c);i+=1
def txt(o):
    s=''
    for c in o:
        if c==0xfffe:s+='\n'
        elif 0x8000<=c<0x8100:s+='{x%d}'%(c&255)
        elif c<0x8200 and c>=0x8100:s+='{y%d}'%(c&255)
        elif 0x8200<=c<0x8300:s+='{v%02x}'%(c&255)
        elif 0x8300<=c<0x8400:s+='{c%d}'%(c&255)
        else:s+=T.get(c,'<%x>'%c)
    return s
if __name__=='__main__':
    P={}
    for i in range(0,len(D)-3,4):
        t=struct.unpack_from('<I',D,i)[0]-0x8000000
        if LO<=t<HI and t%2==0: P.setdefault(t,[]).append(i)
    out=[];cov=bytearray(HI)
    for t in sorted(P):
        r=stream(t)
        if not r or not r[0] or not any(0<c<0x8000 for c in r[0]): continue
        k=t//2-1
        if U[k]==0 and U[k-1]==0xffff: k-=1
        if U[k]!=0xffff and any(U[k-1]==x for x in ()) or (U[k]<0x2bf and U[k]>0) or U[k]==0xfffe or (U[k]==0 and U[k-1]<0x2bf and U[k-1]>0): continue
        out.append(dict(id=len(out),dir=hex(t),ptr=[hex(p) for p in P[t]],jp=txt(r[0])))
        for k in range(t,r[1]):cov[k]=1
    json.dump(out,open(RAIZ+'/build/textos.json','w'),ensure_ascii=False,indent=0)
    print(len(out),'cadenas; unicas',len({o['jp'] for o in out}))
    # texto sin puntero
    i=LO//2;nc=[]
    while i<HI//2:
        if not cov[i*2] and 0x6e<=U[i]<0x2bd and U[i+1]<0x2bd:
            j=i
            while U[j]!=0xffff and j<HI//2 and not cov[j*2]:j+=1
            nc.append((hex(i*2),txt(U[i:j])[:30]));i=j
        i+=1
    print('sin puntero',len(nc),nc[:12])
    import re
    bad=[o for o in out if re.search('<[0-9a-f]+>',o['jp'])];print('desconocidos',len(bad),[b['jp'][:40] for b in bad[:6]])
    for o in out[::110]: print(o['id'],o['dir'],len(o['ptr']),repr(o['jp'][:150]))
