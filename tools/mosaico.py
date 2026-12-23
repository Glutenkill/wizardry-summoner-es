import sys
from PIL import Image
f=sys.argv[2:];c=5;o=Image.new('RGB',(c*244,((len(f)+c-1)//c)*164),(90,0,90))
for i,x in enumerate(f):o.paste(Image.open(x),(i%c*244,i//c*164))
o.save(sys.argv[1])
