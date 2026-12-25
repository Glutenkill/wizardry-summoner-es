# Rehace el gráfico PUSH START (2 sprites 64x32, 8bpp) como PULSA START
import numpy as np,struct,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR=0x38e698
def pal(R):
    # paleta OBJ tal como la carga el juego (copiada de la VRAM del titulo, guardada en tools/pulsa_pal.bin)
    p=open(RAIZ+'/tools/pulsa_pal.bin','rb').read()
    P=np.array(struct.unpack('<256H',p));return np.stack([(P&31)<<3,(P>>5&31)<<3,(P>>10&31)<<3],-1).astype(int)
def aplica(R):
    W,H=128,32;S=4
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',11*S)
    t='PULSA START';tw=f.getlength(t)
    m=Image.new('L',(W*S,H*S));ImageDraw.Draw(m).text(((8+104/2)*S-tw/2,7.2*S),t,font=f,fill=255)
    fill=np.array(m.resize((W,H),Image.LANCZOS)).astype(float)/255
    glow=np.array(m.filter(ImageFilter.MaxFilter(5)).resize((W,H),Image.LANCZOS)).astype(float)/255
    dark=np.array(m.filter(ImageFilter.MaxFilter(9)).resize((W,H),Image.LANCZOS)).astype(float)/255
    white=np.array([248,248,248]);orange=np.array([200,120,24]);black=np.array([16,8,8])
    img=np.zeros((H,W,3))
    img+=black*dark[...,None]
    img=img*(1-glow[...,None])+orange*glow[...,None]
    img=img*(1-fill[...,None])+white*fill[...,None]
    alpha=dark>0.35
    P=pal(R);use=list(range(96,128))
    d=((img[:,:,None,:]-P[None,None,use,:])**2).sum(-1);idx=np.array(use)[d.argmin(-1)]
    idx[~alpha]=0
    idx[:8]=0;idx[24:]=0;idx[:,:8]=0;idx[:,120:]=0;idx[16:,112:]=0
    T=idx.astype(np.uint8).reshape(4,8,16,8).swapaxes(1,2)        # [fila][columna de 8 px]
    # orden de los bloques en la ROM (los vacios comparten el bloque 47)
    orden=[(1,c) for c in range(1,8)]+[(1,c) for c in range(8,15)]+[(2,c) for c in range(1,8)]+[(2,c) for c in range(8,14)]
    for k,(r,c) in enumerate(orden): R[DIR+(17+k)*64:DIR+(18+k)*64]=T[r,c].tobytes()
    return img
if __name__=='__main__':
    import glob
    R=bytearray(open(glob.glob(RAIZ+'/rom/*.gba')[0],'rb').read());aplica(R)

# ---------- firma en el fondo del título (8bpp; bloques de abajo a la derecha, filas 18-19, columnas 20-29)
def _dir(r,c): return (0x14f424+(c-19)*64) if r==18 else (0x14fa64+(c-20)*64)
def firma(R,lineas=('Traducción:','Glutenkill')):
    p=open(RAIZ+'/tools/titulo_pal.bin','rb').read()
    P=np.array(struct.unpack('<256H',p[:512]));P=np.stack([(P&31)<<3,(P>>5&31)<<3,(P>>10&31)<<3],-1).astype(int)
    t=np.zeros((16,80),np.uint8)
    for r in (18,19):
        for c in range(20,30): t[(r-18)*8:(r-18)*8+8,(c-20)*8:(c-20)*8+8]=np.frombuffer(bytes(R[_dir(r,c):_dir(r,c)+64]),np.uint8).reshape(8,8)
    S=4;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',int(7.5*S))
    m=Image.new('L',(80*S,16*S));d=ImageDraw.Draw(m)
    for k,l in enumerate(lineas): d.text((78*S-f.getlength(l),(k*8-1.5)*S),l,font=f,fill=255)
    fill=np.array(m.resize((80,16),Image.LANCZOS)).astype(float)/255
    sh=np.array(m.filter(ImageFilter.MaxFilter(7)).resize((80,16),Image.LANCZOS)).astype(float)/255
    img=P[t].astype(float);img=img*(1-0.85*sh[...,None]);img=img*(1-fill[...,None])+np.array([248,248,240])*fill[...,None]
    z=sh>0.02;d2=((img[z][:,None,:]-P[None,:,:])**2).sum(-1);t[z]=d2.argmin(-1)
    for r in (18,19):
        for c in range(20,30): R[_dir(r,c):_dir(r,c)+64]=t[(r-18)*8:(r-18)*8+8,(c-20)*8:(c-20)*8+8].tobytes()
