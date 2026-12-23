"""Crea el parche BPS y lo comprueba: python3 tools/parche.py salida.bps"""
import os,sys,glob,zlib
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def num(n):
    o=bytearray()
    while True:
        x=n&127;n>>=7
        if not n:o.append(x|128);return bytes(o)
        o.append(x);n-=1
def crea(a,b):
    o=bytearray(b'BPS1')+num(len(a))+num(len(b))+num(0);i=0
    while i<len(b):
        j=i;eq=i<len(a) and a[i]==b[i]
        if eq:
            while j<len(b) and a[j]==b[j]:j+=1
            o+=num((j-i-1)<<2)
        else:
            k=i;ult=i
            while k<len(b) and k-ult<8:
                if a[k]!=b[k]:ult=k
                k+=1
            j=ult+1;o+=num((j-i-1)<<2|1)+b[i:j]
        i=j
    for d in(a,b):o+=zlib.crc32(d).to_bytes(4,'little')
    return bytes(o+zlib.crc32(o).to_bytes(4,'little'))
def aplica(a,p):
    q=4
    def rd():
        nonlocal q
        d=0;s=1
        while True:
            x=p[q];q+=1;d+=(x&127)*s
            if x&128:return d
            s<<=7;d+=s
    assert rd()==len(a);n=rd();rd();o=bytearray()
    while q<len(p)-12:
        x=rd();l=(x>>2)+1
        if x&3==0:o+=a[len(o):len(o)+l]
        else:o+=p[q:q+l];q+=l
    assert len(o)==n and zlib.crc32(o)==int.from_bytes(p[-8:-4],'little');return bytes(o)
a=open(glob.glob(RAIZ+'/rom/*.gba')[0],'rb').read();b=open(RAIZ+'/build/wizardry-summoner-es.gba','rb').read()
p=crea(a,b);assert aplica(a,p)==b
open(sys.argv[1],'wb').write(p);print('Parche correcto: %d bytes. CRC32 original %08X, traducida %08X'%(len(p),zlib.crc32(a),zlib.crc32(b)))
