"""MYHM grid grade. Edit edits.json, then run: python3 grade.py  (writes out/NN.jpg + grid_preview.jpg)"""
import json, numpy as np
from PIL import Image, ImageFilter, ImageOps
OUT_W, OUT_H = 1080, 1350

def rgb2hsv(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; mx=a.max(-1); mn=a.min(-1); d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    s=np.where(mx>0,(mx-mn)/(mx+1e-6),0); return h,s,mx
def hsv2rgb(h,s,v):
    c=v*s; x=c*(1-np.abs((h/60)%2-1)); m=v-c; z=np.zeros_like(h); i=(h//60).astype(int)%6
    r=np.select([i==0,i==1,i==2,i==3,i==4,i==5],[c,x,z,z,x,c]); g=np.select([i==0,i==1,i==2,i==3,i==4,i==5],[x,c,c,x,z,z]); b=np.select([i==0,i==1,i==2,i==3,i==4,i==5],[z,z,x,c,c,x])
    return np.stack([r+m,g+m,b+m],-1)
def band(h,c,w): d=np.abs((h-c+180)%360-180); return np.clip(1-d/w,0,1)
def blur(a,r): return np.asarray(Image.fromarray((np.clip(a,0,1)*65535).astype(np.uint16) if False else (np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255

def grade(e, seed):
    im=ImageOps.exif_transpose(Image.open(e['src'])).convert('RGB')
    if e.get('flip'): im=ImageOps.mirror(im)
    x0,y0,x1,y1=e['crop']; im=im.crop((x0,y0,x1,y1)).resize((OUT_W,OUT_H),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255
    # 1 white balance + exposure (per image match)
    a=a*np.array(e.get('wb',[1,1,1]),np.float32)*2**e.get('ev',0)
    base=a.copy()
    # 2 highlight roll-off (lights, windows, pale surfaces)
    k=e.get('knee',0.68); a=np.where(a>k,k+(1-k)*np.tanh((a-k)/(1-k)*1.15)/np.tanh(1.15),a); a=np.clip(a,0,1)
    # 3 selective colour
    h,s,v=rgb2hsv(a)
    skin=band(h,22,16)*np.clip((s-0.12)/0.1,0,1)*np.clip((0.62-s)/0.1,0,1)*np.clip((v-0.18)/0.1,0,1)
    yel=band(h,55,24); grn=band(h,110,50); red=band(h,350,26)*np.clip((s-0.32)/0.15,0,1)
    org=band(h,24,14)*np.clip((s-0.6)/0.1,0,1); blu=band(h,226,30)
    s=s*(1-0.78*yel)*(1-0.7*grn)*(1-e.get('red',0.86)*red)*(1-0.2*org)
    v=v*(1-0.16*yel)
    s=np.where(blu>0,s*(1-0.18*blu),s)*np.where(skin>0,1-0.12*skin,0.86+0.14*blu)
    a=hsv2rgb(h,np.clip(s,0,1),np.clip(v,0,1))
    # 4 clarity on cotton (mid/shadow local contrast)
    L=a@np.array([.2126,.7152,.0722],np.float32); lb=blur(a,18); m=np.clip(1-np.abs(L-0.3)/0.35,0,1)[...,None]
    a=a+e.get('clarity',0.35)*m*(a-lb)
    # 5 filmic curve: deep but open blacks
    c=e.get('contrast',1.08); a=np.clip(a,0,1); a=0.5+(a-0.5)*c; a=0.028+0.955*np.clip(a,0,1)**e.get('gamma',1.0)
    # 6 split tone: cool slate shadows, gentle warmth up top, skin protected
    L=a@np.array([.2126,.7152,.0722],np.float32); ws=(1-np.clip(L/0.55,0,1))**1.6*(1-0.75*skin); wh=np.clip((L-0.55)/0.45,0,1)**1.5
    a=a+ws[...,None]*np.array([-0.022,0.0,0.028])*e.get('slate',1)+wh[...,None]*np.array([0.012,0.004,-0.01])
    # 6b print protect: keep the blue skyline ink true to the garment, only slightly muted
    bh,bs,bv=rgb2hsv(np.clip(base,0,1)); pm=band(bh,226,26)*np.clip((bs-0.22)/0.12,0,1)*np.clip((bv-0.2)/0.1,0,1)
    pm=blur(pm[...,None].repeat(3,-1),1.2)[...,0]*e.get('protect',0.8)
    bl=(base@np.array([.2126,.7152,.0722],np.float32))[...,None]; tgt=bl+e.get('print_sat',0.86)*(base-bl)
    a=a*(1-pm[...,None])+tgt*pm[...,None]
    # 7 local light: draw the eye to face / print, vignette edges
    yy,xx=np.mgrid[0:OUT_H,0:OUT_W].astype(np.float32); fx,fy,fr=e.get('focus',[0.5,0.45,0.35])
    d2=((xx/OUT_W-fx)**2+((yy/OUT_H-fy)*1.25)**2)/fr**2
    a=a*(1+e.get('lift',0.10)*np.exp(-d2))[...,None]
    rr=((xx/OUT_W-0.5)**2+((yy/OUT_H-0.5))**2)/0.5; a=a*(1-e.get('vig',0.22)*rr**1.5)[...,None]
    # 8 fine grain (luminance), final pass
    rng=np.random.default_rng(seed); g=rng.normal(0,1,(OUT_H,OUT_W)).astype(np.float32)
    g=np.asarray(Image.fromarray(((g*40)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.55))).astype(np.float32)/255-0.5
    a=a+g[...,None]*e.get('grain',0.05)*(0.6+0.4*(1-L))[...,None]
    return Image.fromarray((np.clip(a,0,1)*255+0.5).astype(np.uint8))

if __name__=='__main__':
    import sys,os
    args=sys.argv[1:]; f='edits.json'
    if args and args[0].endswith('.json'): f=args.pop(0)
    E=json.load(open(f)); only=args
    out='out' if f=='edits.json' else 'out2'; os.makedirs(out,exist_ok=True)
    for i,e in enumerate(E):
        if only and e['pos'] not in only: continue
        grade(e,e.get('seed',i)).save(f"{out}/{e['pos']}.jpg",quality=95,subsampling=0); print('done',e['pos'],e['name'])
    if f=='edits.json' and not only:
        tiles=[Image.open(f"{out}/{e['pos']}.jpg") for e in E]
        gap=6; tw,th=360,450; G=Image.new('RGB',(tw*3+gap*2,th*3+gap*2),(255,255,255))
        for i,t in enumerate(sorted(zip([e['pos'] for e in E],tiles))):
            G.paste(t[1].resize((tw,th),Image.LANCZOS),((i%3)*(tw+gap),(i//3)*(th+gap)))
        G.save('grid_preview.jpg',quality=95)
