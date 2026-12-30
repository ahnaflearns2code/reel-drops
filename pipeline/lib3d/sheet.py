import sys,glob
from PIL import Image,ImageDraw
d,out,*ts=sys.argv[1:]
fs=[f'{d}/st/{float(t):05.2f}.jpg' for t in ts];n=6;r=(len(fs)+n-1)//n
o=Image.new('RGB',(n*300,r*533))
for i,f in enumerate(fs):
    m=Image.open(f).resize((300,533));ImageDraw.Draw(m).text((5,515),ts[i],fill='yellow');o.paste(m,(i%n*300,i//n*533))
o.save(out,quality=85)
