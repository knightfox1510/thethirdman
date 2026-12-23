"""Anthems Ep02 'SAU' (Kohli 100th hundred, fans' wish): packs the pop-word render (segments from the owner's clips, built by the working renderer) + the owner's song 'The Centurion' into the YouTube Short + Instagram version.
Usage: python3 make_anthem_sau.py <body.mp4> <song.mp3>   (writes deliver/sau_kohli_anthem/*)"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SLUG = "sau_kohli_anthem"; OUT = "deliver/" + SLUG; os.makedirs(OUT, exist_ok=True); W_, H_ = 1080, 1920
BASE = "Anthems_Ep02_Kohli_Sau_Short_9x16"; BODY = 83.0; END = 2.5; TOT = BODY + END
GOLD = (250, 200, 60); WHITE = (255, 255, 255); NAVY = (10, 18, 46); FB = "fonts/Inter-Bold.otf"; FBEB = "fonts/Bebas.ttf"
LINES = [(0.8, 3.6, "Sirf ek aankda nahi, ye ek zidd hai"), (4.9, 6.3, "Log kehte hain, waqt nikal gaya"), (7.4, 9.8, "Unhein kya pata, tune waqt ko hi badal diya"),
 (16.7, 19.4, "Jab scoreboard pe haar ka saaya tha, tab tune"), (19.5, 21.9, "Akele har toofan ko haraaya tha"), (22.0, 24.9, "Melbourne ki woh raat, Hobart ka woh toofan, tune"), (25.0, 27.7, "Akele sambhala hai sau karod ka swabhimaan"),
 (38.3, 40.8, "Saamne koi bhi ho, tujhe farq nahi padta"), (40.8, 43.6, "Tu aankdon ke liye nahi, us jazbe ke liye ladta"), (43.7, 46.3, "Har cover drive pe ek poori peedhi jhoomi hai"), (46.3, 49.0, "Tune sirf run nahi banaaye, tune ye zameen choomi"),
 (49.0, 51.6, "Daadhi mein safedi hai aur aankhon mein sukoon, par"), (51.8, 54.1, "Aaj bhi ragon mein daudta hai wahi junoon"), (54.2, 56.5, "Pata hai humein ye safar ab dhalne laga hai"), (56.9, 60.0, "Isliye tera har match ab aakhiri sa lagne laga hai"),
 (65.5, 68.0, "Sau poora ho ya na ho, ye sawaal hi bekaar hai"), (68.5, 71.3, "Tune jo diya hai humein, woh har record ke paar hai"), (72.4, 75.2, "Bas ek aakhiri baar, woh balla aasmaan mein utha dena"), (75.3, 80.2, "Aur hum sabko, phir se, usi bachpan mein pahuncha dena")]
def font(p, s): return ImageFont.truetype(p, s)
def end_card(path, ig):
    im = Image.new("RGB", (W_, H_), NAVY); d = ImageDraw.Draw(im)
    for y in range(H_): d.line([(0, y), (W_, y)], fill=(int(10 + 14 * y / H_), int(18 + 24 * y / H_), int(46 + 40 * y / H_)))
    f = font(FBEB, 300); t = "SAU"; d.text(((W_ - d.textlength(t, font=f)) / 2, 280), t, font=f, fill=GOLD)
    fh = font(FB, 78); lines = ["FULL BREAKDOWN", "ON YOUTUBE"] if ig else ["WANT THE FULL", "BREAKDOWN?"]
    for k, ln in enumerate(lines): d.text(((W_ - d.textlength(ln, font=fh)) / 2, 640 + k * 96), ln, font=fh, fill=WHITE if k == 0 else GOLD)
    logo = Image.open("brand/youtube_logo_red.png").convert("RGBA"); lw = 300; logo = logo.resize((lw, int(logo.height * lw / logo.width))); im.paste(logo, ((W_ - lw) // 2, 900), logo)
    fn = font(FB, 64); t = "THE THIRD MAN"; d.text(((W_ - d.textlength(t, font=fn)) / 2, 1090), t, font=fn, fill=WHITE)
    fs = font(FB, 40); t = "@thethirdman.angle" if ig else "@thethirdman_angle"; d.text(((W_ - d.textlength(t, font=fs)) / 2, 1190), t, font=fs, fill=GOLD)
    f3 = font(FB, 34); t = "LINK IN BIO" if ig else "SUBSCRIBE  ·  INSTAGRAM @thethirdman.angle"; d.text(((W_ - d.textlength(t, font=f3)) / 2, 1270), t, font=f3, fill=(190, 200, 230)); im.save(path, quality=95)
def srt(path):
    ts = lambda x: "%02d:%02d:%06.3f" % (int(x // 3600), int(x % 3600 // 60), x % 60)
    open(path, "w").write("".join("%d\n%s --> %s\n%s\n\n" % (k, ts(a).replace(".", ","), ts(b).replace(".", ","), t) for k, (a, b, t) in enumerate(LINES, 1)))
def build(body, song, ig):
    out = f"{OUT}/{BASE}{'_IG' if ig else ''}.mp4"; end = f"/tmp/ccw/sau_end{'_ig' if ig else ''}.jpg"; end_card(end, ig)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", body, "-loop", "1", "-framerate", "30", "-t", str(END), "-i", end, "-i", song, "-filter_complex",
        f"[1:v]fps=30,setpts=PTS+{BODY}/TB[e];[0:v][e]overlay=0:0:enable='gte(t,{BODY})'[v]", "-map", "[v]", "-map", "2:a", "-af", f"apad=whole_dur={TOT},afade=t=out:st={BODY - .3}:d=1.2", "-t", str(TOT),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True); return out
if __name__ == "__main__":
    body, song = sys.argv[1:3]; a = build(body, song, False); b = build(body, song, True); srt(f"{OUT}/{BASE}.srt"); srt(f"{OUT}/{BASE}_IG.srt")
    for suf in ("", "_IG"): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "66.2", "-i", a, "-frames:v", "1", "-q:v", "2", f"{OUT}/{BASE}{suf}_cover.jpg"], check=True)
    print(a, b)
