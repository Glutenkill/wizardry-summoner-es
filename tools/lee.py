import os
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# es/*.txt: "id=texto"  ( / = salto de línea, \ = barra, _ inicial = hueco del cursor ) -> es/*.json
import glob,json
for f in glob.glob(RAIZ+'/guion/*.txt'):
    d={}
    for l in open(f):
        l=l.rstrip('\n')
        if '=' not in l or l[0]=='#':continue
        k,v=l.split('=',1)
        if v.startswith('_'):v='{x8}'+v[1:]
        d[k]=v.replace('/','\n').replace('\\','/')
    json.dump(d,open(RAIZ+'/build/es_'+os.path.basename(f)[:-3]+'json','w'),ensure_ascii=False)
