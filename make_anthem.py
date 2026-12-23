"""Anthems Ep01 'ATHAARAH' (Virat Kohli fan anthem): renders the Short + Instagram version from stylised stills + the song.
Stills: data/licensed/ref/anthem/s01..s11.jpg (generated, upscaled). Song: athaarah_song_v1.mp3 (ElevenLabs music) with word timings from speech-to-text.
Usage: python3 make_anthem.py   (writes deliver/athaarah_kohli_anthem/*)"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SLUG = "athaarah_kohli_anthem"; OUT = "deliver/" + SLUG; W_, H_ = 1080, 1920; FPS = 30
BASE = "Anthems_Ep01_Kohli_Athaarah_Short_9x16"
TMP = "/tmp/ccw/anthem"; os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SONG = "data/licensed/ref/anthem/athaarah_song_v1.mp3"
GOLD = (250, 200, 60); WHITE = (255, 255, 255); NAVY = (10, 18, 46)
FB = "fonts/Inter-Bold.otf"; FBEB = "fonts/Bebas.ttf"
TOTAL = 52.0; END0 = 47.5
# scene windows (start, end) per still, matched to the sung line boundaries (speech-to-text word times)
SCENES = [(0, 7.9), (7.9, 12.5), (12.5, 15.0), (15.0, 17.6), (17.6, 20.1), (20.1, 22.5), (22.5, 25.1), (25.1, 30.1), (30.1, 35.0), (35.0, 40.0), (40.0, END0)]
# (start, end, text with *accent*)
CAPS = [(3.7, 8.0, "Number *athaarah*. Ek naam, ek aag."), (9.7, 12.4, "Gali ke kone mein ek ladka tha, *balla* haath mein"), (12.5, 15.0, "Peeth pe likha tha *athaarah*, jeb mein kuch nahi"),
        (15.0, 17.5, "Dilli ki dhoop ne sikhaya, *mehnat* ka koi shortcut nahi"), (17.6, 20.0, "Jo gira, wahi to utha, *zidd* se likhi kahani yahi"), (20.1, 22.5, "Aankhon mein *aag*, peeth pe athaarah"),
        (22.5, 25.0, "Jab bhi ghira *toofan*, usne chhoda nahi kinara"), (25.1, 27.5, "Bharat ka *jazba*, ek naam ki pehchaan"), (27.5, 30.0, "Jeetne ki *bhookh* mein poora stadium jaan"),
        (30.1, 32.6, "Aankhon mein *aag*, peeth pe athaarah"), (32.5, 35.0, "Number ek ka *taaj*, sar pe sajaya yaaron ne"), (35.0, 37.3, "Ladka gali ka, ban gaya *sher* maidan ka"),
        (37.3, 40.0, "Aur sab bole, *King* aaya hai, raasta de do"), (42.8, 45.0, "Records toh kal bhi *tootenge*"), (45.1, 48.0, "Par jo jazba tha... *wohi* rahega")]


def font(path, size): return ImageFont.truetype(path, size)


def cover_fit(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; return im.crop((l, t, l + w, t + h))


def prep_stills():
    for i in range(1, 12):
        dst = f"{TMP}/s{i:02d}.jpg"
        if os.path.exists(dst): continue
        im = Image.open(f"data/licensed/ref/anthem/s{i:02d}.jpg").convert("RGB"); im = cover_fit(im, 2160, 3840); im.save(dst, quality=93)


def scene_clip(i, a, b):
    """animated Canva clip (data/licensed/ref/anthem/clips/cNN.mp4) trimmed to the scene window, upscaled to 1080x1920; falls back to the still push-in"""
    dst = f"{TMP}/c{i:02d}.mp4"; n = int(round((b - a) * FPS)); src = f"data/licensed/ref/anthem/clips/c{i + 1:02d}.mp4"
    if os.path.exists(src):
        vf = f"scale={W_}:{H_}:flags=lanczos,fps={FPS},format=yuv420p"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", dst], check=True)
        return dst
    zin = i % 2 == 0
    z = f"'1.0+0.14*on/{n}'" if zin else f"'1.14-0.14*on/{n}'"
    dx = (-1 if i % 3 == 0 else 1) * 40
    vf = f"zoompan=z={z}:x='iw/2-(iw/zoom/2)+{dx}*(on/{n}-0.5)':y='ih/2-(ih/zoom/2)':d={n}:s={W_}x{H_}:fps={FPS},format=yuv420p"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", f"{TMP}/s{i + 1:02d}.jpg", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", dst], check=True)
    return dst


def tokens(text):
    """-> list of (word, accent) honouring *accent* markers even when punctuation follows"""
    out = []; acc = False
    for w in text.split(" "):
        cur = ""; parts = []
        for ch in w:
            if ch == "*":
                if cur: parts.append((cur, acc)); cur = ""
                acc = not acc
            else: cur += ch
        if cur: parts.append((cur, acc))
        out.append(parts)
    return out


def caption_png(text, path):
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(FB, 74)
    words = tokens(text); lines = []; cur = []
    for w in words:
        t = " ".join("".join(s for s, _ in x) for x in cur + [w])
        if d.textlength(t, font=f) > 920 and cur: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur); y = 1480 - (len(lines) - 1) * 44
    for ln in lines:
        total = sum(d.textlength("".join(s for s, _ in w) + " ", font=f) for w in ln) - d.textlength(" ", font=f); x = (W_ - total) / 2
        for w in ln:
            for s, a in w:
                d.text((x, y), s, font=f, fill=GOLD if a else WHITE, stroke_width=8, stroke_fill=(5, 10, 30)); x += d.textlength(s, font=f)
            x += d.textlength(" ", font=f)
        y += 92
    im.save(path)


def shade_png(path):
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); px = im.load()
    for y in range(H_):
        a = 0
        if y > 1050: a = int(190 * min(1, (y - 1050) / 600))
        if y < 420: a = max(a, int(120 * (1 - y / 420)))
        for x in range(0, W_, 1): px[x, y] = (5, 10, 30, a)
    im.save(path)


def title_png(path):
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(FBEB, 300); t = "ATHAARAH"; w = d.textlength(t, font=f); d.text(((W_ - w) / 2, 340), t, font=f, fill=GOLD, stroke_width=8, stroke_fill=(60, 30, 0))
    d.line([(190, 690), (890, 690)], fill=GOLD, width=6)
    f2 = font(FB, 44); t2 = "VIRAT KOHLI FAN ANTHEM"; d.text(((W_ - d.textlength(t2, font=f2)) / 2, 730), t2, font=f2, fill=WHITE, stroke_width=5, stroke_fill=(5, 10, 30))
    f3 = font(FB, 36); t3 = "01  /  THE LEADER"; d.text(((W_ - d.textlength(t3, font=f3)) / 2, 800), t3, font=f3, fill=GOLD, stroke_width=4, stroke_fill=(5, 10, 30))
    im.save(path)


def end_card(path, ig):
    im = Image.new("RGB", (W_, H_), NAVY); d = ImageDraw.Draw(im)
    for y in range(H_): d.line([(0, y), (W_, y)], fill=(int(10 + 14 * y / H_), int(18 + 24 * y / H_), int(46 + 40 * y / H_)))
    f = font(FBEB, 150); t = "ATHAARAH"; d.text(((W_ - d.textlength(t, font=f)) / 2, 330), t, font=f, fill=GOLD)
    fh = font(FB, 78); lines = ["FULL BREAKDOWN", "ON YOUTUBE"] if ig else ["WANT THE FULL", "BREAKDOWN?"]
    for k, ln in enumerate(lines): d.text(((W_ - d.textlength(ln, font=fh)) / 2, 640 + k * 96), ln, font=fh, fill=WHITE if k == 0 else GOLD)
    logo = Image.open("brand/youtube_logo_red.png").convert("RGBA"); lw = 300; logo = logo.resize((lw, int(logo.height * lw / logo.width))); im.paste(logo, ((W_ - lw) // 2, 900), logo)
    fn = font(FB, 64); t = "THE THIRD MAN"; d.text(((W_ - d.textlength(t, font=fn)) / 2, 1090), t, font=fn, fill=WHITE)
    fs = font(FB, 40); t = "@thethirdman_angle" if not ig else "@thethirdman.angle"; d.text(((W_ - d.textlength(t, font=fs)) / 2, 1190), t, font=fs, fill=GOLD)
    f3 = font(FB, 34); t = "SUBSCRIBE  ·  INSTAGRAM @thethirdman.angle" if not ig else "LINK IN BIO"; d.text(((W_ - d.textlength(t, font=f3)) / 2, 1270), t, font=f3, fill=(190, 200, 230))
    im.save(path, quality=95)


def srt(path):
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return "%02d:%02d:%06.3f" % (h, m, s)
    with open(path, "w") as f:
        for k, (a, b, t) in enumerate(CAPS, 1): f.write("%d\n%s --> %s\n%s\n\n" % (k, ts(a).replace(".", ","), ts(b).replace(".", ","), t.replace("*", "")))


def build(ig):
    suffix = "_IG" if ig else ""; out = f"{OUT}/{BASE}{suffix}.mp4"
    clips = [scene_clip(i, a, b) for i, (a, b) in enumerate(SCENES)]
    end = f"{TMP}/end{'_ig' if ig else ''}.jpg"; end_card(end, ig)
    open(f"{TMP}/list.txt", "w").write("".join(f"file '{c}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/list.txt", "-c", "copy", f"{TMP}/body.mp4"], check=True)
    shade_png(f"{TMP}/shade.png"); title_png(f"{TMP}/title.png")
    inputs = ["-i", f"{TMP}/body.mp4", "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL - END0), "-i", end, "-i", f"{TMP}/shade.png", "-loop", "1", "-framerate", str(FPS), "-t", "4", "-i", f"{TMP}/title.png"]
    ov = []                                                            # (input idx, start, end)
    for k, (a, b, t) in enumerate(CAPS):
        p = f"{TMP}/cap{k:02d}.png"; caption_png(t, p); inputs += ["-loop", "1", "-framerate", str(FPS), "-t", "%.2f" % (b - a), "-i", p]; ov.append((4 + k, a, b))
    fc = [f"[0:v]fps={FPS}[v0]", f"[1:v]fps={FPS},setpts=PTS+{END0}/TB[end]", f"[v0][2:v]overlay=0:0:shortest=0[v1]", f"[v1][end]overlay=0:0:enable='gte(t,{END0})'[v2]"]
    fc.append(f"[3:v]format=rgba,fade=t=out:st=3.1:d=0.5:alpha=1,setpts=PTS+0/TB[tt]"); fc.append(f"[v2][tt]overlay=0:0:enable='between(t,0,3.7)'[v3]")
    cur = "v3"
    for n, (idx, a, b) in enumerate(ov):
        d = b - a; fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={max(d - .12, .1):.2f}:d=0.12:alpha=1,setpts=PTS+{a:.2f}/TB[k{n}]")
        fc.append(f"[{cur}][k{n}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{n}]"); cur = f"o{n}"
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-i", SONG, "-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-map", f"{4 + len(ov)}:a", "-af", f"apad=whole_dur={TOTAL},afade=t=out:st=49.5:d=2.5", "-t", str(TOTAL),
                                                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True); return out


def cover(path):
    im = cover_fit(Image.open("data/licensed/ref/anthem/s01.jpg").convert("RGB"), W_, H_); im = im.convert("RGBA")
    im.alpha_composite(Image.open(f"{TMP}/shade.png")); im.alpha_composite(Image.open(f"{TMP}/title.png")); im.convert("RGB").save(path, quality=92)


if __name__ == "__main__":
    prep_stills(); a = build(False); print(a); b = build(True); print(b)
    shade_png(f"{TMP}/shade.png"); title_png(f"{TMP}/title.png"); cover(f"{OUT}/{BASE}_cover.jpg"); cover(f"{OUT}/{BASE}_IG_cover.jpg")
    srt(f"{OUT}/{BASE}.srt"); srt(f"{OUT}/{BASE}_IG.srt"); print("done")
