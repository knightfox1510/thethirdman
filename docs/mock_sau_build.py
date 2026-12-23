import subprocess,json,os,re
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
SRCD={"A":"/mnt/user-data/uploads/84ff6340-cffc-4cc4-83a9-8a38f80b3823/videoplayback.mp4","B":"/mnt/user-data/uploads/58171fd6-5d6f-4161-a2de-2c1995767132/videoplayback (2).mp4","C":"/mnt/user-data/uploads/39a42ed7-78e3-4016-9cda-1d75f9d5880c/videoplayback (3).mp4"}
U="/root/.claude/uploads/b63c6f12-fc30-5042-880f-7e854ae0ae66";SRCD["R"]=[os.path.join(U,f) for f in os.listdir(U) if f.startswith("35c4b1f7")][0]
shots=json.load(open("shots.json"))
# (song time, hindi, hinglish, popword(s), style, shot id, crop cx)
S=[(0.8,"सिर्फ़ एक आंकड़ा नहीं, ये एक ज़िद है","Sirf ek aankda nahi, ye ek zidd hai","ZIDD","one","A36",.62),
(4.9,"लोग कहते हैं, वक़्त निकल गया","Log kehte hain, waqt nikal gaya","WAQT","one","B22",.5),
(7.4,"उन्हें क्या पता, तूने वक़्त को ही बदल दिया","Unhein kya pata, tune waqt ko hi badal diya","BADAL DIYA","stack","R21",.5),
(16.7,"जब scoreboard पे हार का साया था","Jab scoreboard pe haar ka saaya tha","SAAYA","one","C0",.5),
(19.5,"तब तूने अकेले हर तूफ़ान को हराया था","Tab tune akele har toofan ko haraaya tha","TOOFAN","vert","C44",.3),
(22.0,"Melbourne की वो रात, Hobart का वो तूफ़ान","Melbourne ki woh raat, Hobart ka woh toofan","MELBOURNE","one","C57",.5),
(25.0,"सौ करोड़ का स्वाभिमान","Sau karod ka swabhimaan","SWABHIMAAN","one","A39",.5),
(38.3,"सामने कोई भी हो, तुझे फ़र्क नहीं पड़ता","Saamne koi bhi ho, tujhe farq nahi padta","FARQ NAHI","stack","R24",.5),
(40.8,"तू आंकड़ों के लिए नहीं, उस जज़्बे के लिए लड़ता","Tu aankdon ke liye nahi, us jazbe ke liye ladta","JAZBA","one","B99",.5),
(43.7,"हर cover drive पे एक पूरी पीढ़ी झूमी है","Har cover drive pe ek poori peedhi jhoomi hai","COVER DRIVE","stack","A16",.45),
(46.3,"तूने सिर्फ़ रन नहीं बनाए, तूने ये ज़मीन चूमी","Tune sirf run nahi banaaye, tune ye zameen choomi","ZAMEEN","vert","B79",.5),
(49.0,"दाढ़ी में सफ़ेदी है और आँखों में सुकून","Daadhi mein safedi hai aur aankhon mein sukoon","SUKOON","one","A34",.7),
(51.8,"पर आज भी रगों में दौड़ता है वही जुनून","Par aaj bhi ragon mein daudta hai wahi junoon","JUNOON","stack","B101",.5),
(54.2,"पता है हमें ये सफ़र अब ढलने लगा है","Pata hai humein ye safar ab dhalne laga hai","SAFAR","one","B109",.5),
(56.9,"इसलिए तेरा हर match अब आख़िरी सा लगने लगा है","Isliye tera har match ab aakhiri sa lagne laga hai","AAKHRI","vert","B96",.5),
(65.5,"सौ पूरा हो या ना हो, ये सवाल ही बेकार है","Sau poora ho ya na ho, ye sawaal hi bekaar hai","SAU","stack","B70",.5),
(68.5,"तूने जो दिया है हमें, वो हर record के पार है","Tune jo diya hai humein, woh har record ke paar hai","RECORD","one","R45",.55),
(72.4,"बस एक आख़िरी बार वो बल्ला आसमान में उठा देना","Bas ek aakhiri baar, woh balla aasmaan mein utha dena","AASMAAN","vert","B89",.5),
(75.3,"और हम सबको फिर से उसी बचपन में पहुँचा देना","Aur hum sabko, phir se... usi bachpan mein pahuncha dena","BACHPAN","one","A8",.7)]
FD="/home/user/thethirdman/fonts/NotoSansDevanagari-Bold.ttf";FI="/home/user/thethirdman/fonts/Inter-Bold.otf";FB="/home/user/thethirdman/fonts/Bebas.ttf"
fs=ImageFont.truetype(FI,13);fd=ImageFont.truetype(FD,13)
def mixed(d,xy,text,fill):
    x,y=xy
    for run in re.findall(r"[\u0900-\u097F]+|[^\u0900-\u097F]+",text):
        f=fd if re.match(r"[\u0900-\u097F]",run) else fs
        d.text((x,y),run,font=f,fill=fill);x+=d.textlength(run,font=f)
CW,CH=270,480
def card(i,s):
    t0,hi,en,pw,style,sid,cx=s;k=sid[0];n=int(sid[1:]);a,b=shots[k][n];t=(a+b)/2
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",SRCD[k],"-frames:v","1","mk/f.jpg"])
    im=Image.open("mk/f.jpg").convert("RGB");w,h=im.size;cw=int(h*9/16);x=int(cx*w-cw/2);x=max(0,min(w-cw,x));im=im.crop((x,0,x+cw,h)).resize((CW,CH),Image.LANCZOS).convert("RGBA")
    ov=Image.new("RGBA",(CW,CH),(0,0,0,0));d=ImageDraw.Draw(ov)
    red=(225,6,0,255)
    if style=="one":
        sz=118 if len(pw)<8 else 74; f=ImageFont.truetype(FB,sz);w_=d.textlength(pw,font=f)
        if w_>CW-16: f=ImageFont.truetype(FB,int(sz*(CW-16)/w_));w_=d.textlength(pw,font=f)
        d.text(((CW-w_)/2,CH*.40),pw,font=f,fill=red)
    elif style=="stack":
        words=pw.split();f=ImageFont.truetype(FB,110 if max(len(x) for x in words)<7 else 84)
        reps=words if len(words)>1 else [pw]*3
        for r,wd in enumerate(reps):
            w_=d.textlength(wd,font=f);d.text(((CW-w_)/2,CH*.26+r*f.size*.82),wd,font=f,fill=red)
    else:
        f=ImageFont.truetype(FB,150);txt=Image.new("RGBA",(CH,190),(0,0,0,0));td=ImageDraw.Draw(txt);w_=td.textlength(pw,font=f)
        if w_>CH-20: f=ImageFont.truetype(FB,int(150*(CH-20)/w_));w_=td.textlength(pw,font=f)
        td.text(((CH-w_)/2,0),pw,font=f,fill=red);txt=txt.rotate(90,expand=True);ov.alpha_composite(txt,(CW-190-20,0))
    im.alpha_composite(ov);im=im.convert("RGB")
    out=Image.new("RGB",(CW,CH+86),(12,16,30));out.paste(im,(0,0));d=ImageDraw.Draw(out)
    d.text((6,CH+4),f"{i+1}.  {t0:.1f}s  shot {sid}  [{style}]",font=fs,fill=(250,200,60));mixed(d,(6,CH+24),hi,(255,255,255));d.text((6,CH+46),en[:44],font=fs,fill=(190,200,230))
    return out
cards=[card(i,s) for i,s in enumerate(S)]
for part in range(2):
    sub=cards[part*10:(part+1)*10];sh=Image.new("RGB",(5*CW,2*(CH+86)))
    for k,c in enumerate(sub): sh.paste(c,((k%5)*CW,(k//5)*(CH+86)))
    sh.save(f"mock2_{part}.jpg",quality=88)
