import os
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,glob,struct
from capstone import *
d=open(sys.argv[3] if len(sys.argv)>3 else glob.glob(RAIZ+'/rom/*.gba')[0],'rb').read()
a,b=int(sys.argv[1],16),int(sys.argv[2],16)
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB);md.skipdata=True
for i in md.disasm(d[a:b],0x8000000+a):
    x=''
    if i.mnemonic=='ldr' and '[pc' in i.op_str:
        o=int(i.op_str.split('#')[1].rstrip(']'),0);p=((i.address+4)&~3)+o-0x8000000;x=' ; =%x'%struct.unpack_from('<I',d,p)[0]
    print('%x %s %s%s'%(i.address&0xffffff,i.mnemonic,i.op_str,x))
