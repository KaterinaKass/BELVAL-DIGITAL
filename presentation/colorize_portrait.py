"""Colours a black-and-white portrait with natural skin and hair tones (sampled from a colour photo of the same person).
Run from presentation/:  .venv/bin/python colorize_portrait.py scenes/src/team/jeanpaul-bw.jpg scenes/crew-jeanpaul.jpg
"""
from PIL import Image, ImageFilter, ImageChops
import sys
bw=Image.open(sys.argv[1]).convert('L'); w,h=bw.size
def gmap(stops):
    lut=[]
    for ch in range(3):
        for v in range(256):
            for (a,ca),(b,cb) in zip(stops,stops[1:]):
                if a<=v<=b:
                    t=(v-a)/(b-a); lut.append(round(ca[ch]+(cb[ch]-ca[ch])*t)); break
    return Image.merge('RGB',[bw]*3).point(lut)
skin=gmap([(0,(20,14,12)),(50,(48,32,26)),(95,(98,64,48)),(135,(160,108,88)),(170,(205,145,124)),(205,(232,184,164)),(240,(247,224,212)),(255,(252,244,238))])
neutral=gmap([(0,(16,17,20)),(80,(44,46,52)),(160,(120,124,132)),(230,(232,234,238)),(255,(244,245,248))])
# background: very light pixels, softened
bg=bw.point(lambda v: 255 if v>226 else 0).filter(ImageFilter.GaussianBlur(3))
# shirt: dark pixels in the lower part of the frame
shirt=Image.new('L',(w,h),0); px=bw.load(); sp=shirt.load()
for y in range(h):
    for x in range(w):
        v=px[x,y]
        if 0.43*w<x<0.62*w and y<0.50*h: continue   # beard and chin stay warm
        if y>h*0.44 and v<120: sp[x,y]=255
        elif y>h*0.40 and v<90: sp[x,y]=200
shirt=shirt.filter(ImageFilter.GaussianBlur(2))
mask=ImageChops.lighter(bg,shirt)
out=Image.composite(neutral,skin,mask)
# swap the white studio backdrop for a dark violet one, to match the other crew cards
grad=Image.new('RGB',(w,h)); gp=grad.load()
for y in range(h):
    for x in range(w):
        t=min(1,(x/w*0.6+y/h*0.7)); gp[x,y]=tuple(round(a+(b-a)*t) for a,b in zip((74,40,140),(11,18,48)))
from PIL import ImageDraw
fill=bw.point(lambda v: 255 if v>200 else 0)
for seed in [(0,0),(w-1,0),(0,h//2),(w-1,h//2),(w//2,0),(0,h-1),(w-1,h-1)]:
    if fill.getpixel(seed)==255: ImageDraw.floodfill(fill,seed,128)
edge=fill.point(lambda v: 255 if v==128 else 0).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))
out=Image.composite(grad,out,edge)
out.save(sys.argv[2],quality=92)
