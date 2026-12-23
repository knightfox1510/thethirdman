import os,sys,json,subprocess,re
sys.path.insert(0,'/home/user/thethirdman');os.environ["MODNET"]="/tmp/ccw/modnet.onnx"
import numpy as np,cutout
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from multiprocessing import Pool
FB="/home/user/thethirdman/fonts/Bebas.ttf"
W,H,FPS=1080,1920,30;RED=(225,6,0);CY=(0,230,230)
SRC={"A":"/mnt/user-data/uploads/84ff6340-cffc-4cc4-83a9-8a38f80b3823/videoplayback.mp4","B":"/mnt/user-data/uploads/58171fd6-5d6f-4161-a2de-2c1995767132/videoplayback (2).mp4","C":"/mnt/user-data/uploads/39a42ed7-78e3-4016-9cda-1d75f9d5880c/videoplayback (3).mp4","H":"/mnt/user-data/uploads/8f310c04-e641-4af4-bdd5-e32321f962ae/videoplayback (4).mp4"}
U="/root/.claude/uploads/b63c6f12-fc30-5042-880f-7e854ae0ae66";SRC["R"]=[os.path.join(U,f) for f in os.listdir(U) if f.startswith("35c4b1f7")][0]
shots=json.load(open("shots.json"));ELIG=json.load(open("elig_final.json")) if os.path.exists("elig_final.json") else {}
def start(sid):
    if sid[0]=="H":return float(sid[1:])
    return shots[sid[0]][int(sid[1:])][0]+0.12
def frames(sid,n,cx=.5,zoom=1.0,bar=False):
    k=sid[0];d=f"fin/{sid}";os.makedirs(d,exist_ok=True)
    if not os.path.exists(f"{d}/001.png"):subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{start(sid):.2f}","-i",SRC[k],"-t",f"{n/FPS+.2:.2f}","-vf",f"fps={FPS}",f"{d}/%03d.png"])
    out=[]
    for j in range(1,n+1):
        p=f"{d}/{j:03d}.png";
        while not os.path.exists(p) and j>1:j-=1;p=f"{d}/{j:03d}.png"
        im=Image.open(p).convert("RGB");w,h=im.size
        hh=int(h*(0.875 if bar else 1.0)/zoom);cw=int(hh*9/16);x=int(cx*w-cw/2);x=max(0,min(w-cw,x));out.append(im.crop((x,0,x+cw,hh)).resize((W,H),Image.LANCZOS))
    return out
def tl(txt,size,rot=0):
    f=ImageFont.truetype(FB,size);t=Image.new("L",(7000,size*2),0);ImageDraw.Draw(t).text((20,20),txt,font=f,fill=255);m=t.crop(t.getbbox())
    return m.rotate(rot,expand=True) if rot else m
def fit(m,mw,mh=99999):
    s=min(1,mw/m.width,mh/m.height);return m if s>=1 else m.resize((int(m.width*s),int(m.height*s)),Image.LANCZOS)
def put(base,m,c,col,s=1.0,a=1.0):
    if s*m.width>1050:s=1050/m.width
    if s!=1:m=m.resize((max(1,int(m.width*s)),max(1,int(m.height*s))),Image.LANCZOS)
    base.paste(Image.new("RGB",m.size,col),(int(c[0]-m.width/2),int(c[1]-m.height/2)),m.point(lambda v:int(v*a)))
def pop(t,d=.14):return 0.05 if t<0 else (1.45-.45*t/d if t<d else 1.0)
def dim(im,k=.75):return Image.eval(im,lambda v:int(v*k))
def halftone(im,size=9):
    g=ImageOps.autocontrast(im.convert("L"),cutoff=2);sm=g.resize((W//size,H//size),Image.BILINEAR);o=Image.new("L",(W,H),255);d=ImageDraw.Draw(o);px=sm.load()
    for y in range(sm.height):
        for x in range(sm.width):
            r=(1-px[x,y]/255)*size*.72
            if r>.6:d.ellipse((x*size+size/2-r,y*size+size/2-r,x*size+size/2+r,y*size+size/2+r),fill=0)
    return o.convert("RGB")
def render_frame(im,j,eff,word,popt,words2=None):
    t=j/FPS-popt;im=im
    if eff=="none":return im
    if j/FPS<popt and eff!="punch":return dim(im,.9)
    if eff=="behind":
        a=cutout.matte(im).filter(ImageFilter.GaussianBlur(1.2));bg=dim(im,.55);m=fit(tl(word,700),1000,900);put(bg,m,(W*.6,H*.38),RED,pop(t));return Image.composite(im,bg,a)
    if eff=="one":
        b=dim(im);put(b,fit(tl(word,640),1000,900),(W/2,H*.42),RED,pop(t));return b
    if eff=="stack":
        b=dim(im);m=fit(tl(word,520),1000,560)
        for r in range(3):
            if t>=.08*r:put(b,m,(W/2,H*.27+r*m.height*.95),RED,pop(t-.08*r))
        return b
    if eff=="vert":
        b=dim(im,.8);m=tl(word,760,90);m=fit(m,900,1650);put(b,m,(W-m.width/2-30+max(0,1-t/.25)**2*700,H/2),RED);return b
    if eff=="bw":
        if t<.17:b=halftone(im);put(b,fit(tl(word,640),1000,900),(W/2,H*.42),RED,pop(t));return b
        b=dim(im);put(b,fit(tl(word,640),1000,900),(W/2,H*.42),RED);return b
    if eff=="wash":
        k=max(0,1-t/.5)*.72+.2;b=Image.blend(im,Image.new("RGB",(W,H),(255,255,255)),k);put(b,fit(tl(word,600),1000,900),(W/2,H*.4),(10,10,10),pop(t));return b
    if eff=="rgb":
        b=dim(im,.7);m=fit(tl(word,640),1000,900);jit=int(14*max(0,1-t/.4));put(b,m,(W/2-jit,H*.42),CY,pop(t),.9);put(b,m,(W/2+jit,H*.42),RED,pop(t));return b
    if eff=="punch":
        z=1+.18*min(1,max(0,j/FPS)/.45);w2,h2=int(W*z),int(H*z);zi=im.resize((w2,h2),Image.LANCZOS).crop(((w2-W)//2,(h2-H)//2,(w2-W)//2+W,(h2-H)//2+H));b=dim(zi,.85)
        if t>=0:put(b,fit(tl(word,420),700),(W/2,H*.8),(255,255,255),pop(t))
        return b
    return im
def job(a):
    idx,sid,n,cx,zoom,bar,eff,word,popt,flash=a
    out=f"seg/{idx:03d}.mp4";
    if os.path.exists(out):return out
    if eff=="behind" and not ELIG.get(sid,{}).get("ok",False):eff="one"
    fr=frames(sid,n,cx,zoom,bar)
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    for j,im in enumerate(fr):
        if flash and j<2:im=Image.blend(im,Image.new("RGB",(W,H),(255,255,255)),.6-.25*j)
        p.stdin.write(render_frame(im,j,eff,word,popt).tobytes())
    p.stdin.close();p.wait();return out
if __name__=="__main__":
    plan=json.load(open("plan.json"));jobs=[tuple(x) for x in plan]
    with Pool(4) as pl:
        for o in pl.imap(job,jobs):print(o,flush=True)
