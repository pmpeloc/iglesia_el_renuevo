"""Tapa el cemento a la vista con baldosa sana de la misma foto, espejada. Solo piso: nunca personas."""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
# polígonos en una foto de 720 de ancho
P={1:[(0,893),(62,893),(62,905),(48,915),(0,975)],3:[(0,897),(86,897),(86,1010),(60,1045),(0,1100)]}  # la 2 no tiene cemento
src,dst,prev=sys.argv[1:]; H=[]
for i,pol in P.items():
    im=Image.open(f'{src}/o{i}.jpg').convert('RGB'); k=im.width/720; a=np.asarray(im).astype(float)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in pol],fill=255); m=np.asarray(m)>0
    b=np.asarray(im.filter(ImageFilter.GaussianBlur(1.5))).astype(float); rojo=b[...,0]-b[...,1]; azul=b[...,2]-b[...,0]; lum=b.mean(2)
    cem=m&(rojo<40)&(azul<12)&(lum>62)
    mk=Image.fromarray((cem*255).astype('u1')).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(3)); mk=np.asarray(mk.filter(ImageFilter.GaussianBlur(1.6))).astype(float)[...,None]/255
    f=np.roll(a[:,::-1],-int(34*k) if i==3 else 0,0).copy(); q=cem
    ys=np.where(cem.any(1))[0]; y0,y1=ys.min(),ys.max()+20
    ref=a[y0:y1,:int(90*k)]; r=(ref[...,0]-ref[...,1]>45); g=ref[r].mean(0)/f[q].mean(0); f*=np.clip(g,.7,1.4)
    o=Image.fromarray((a*(1-mk)+np.clip(f,0,255)*mk).clip(0,255).astype('u1')); o.save(f'{dst}/familia-{i}.jpg',quality=94)
    bx=(0,int(840*k),int(400*k),int(1120*k)); H+=[im.crop(bx).resize((900,630)),o.crop(bx).resize((900,630))]
    print(i,int(cem.sum()),g.round(2))
z=Image.new('RGB',(1810,1910)); [z.paste(h,(j%2*910,j//2*640)) for j,h in enumerate(H)]; z.save(prev,quality=90)
