import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); o=Image.new('RGB',(1840,1500),'#888'); x=y=0;rh=0
for f in fs:
    im=Image.open(f).convert('RGB'); im.thumbnail((600,360)); 
    if x+im.width>1840: x=0;y+=rh+8;rh=0
    o.paste(im,(x,y)); x+=im.width+8; rh=max(rh,im.height)
o.crop((0,0,1840,y+rh)).save(sys.argv[2],quality=88); print([f.split('\\')[-1] for f in fs])
