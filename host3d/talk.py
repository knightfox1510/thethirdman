"""Talking 3D host: python3 host3d/talk.py <audio> <out.mp4> [seconds] [cues.json]
Audio envelope -> mouth openness/roundness, blinks, head motion; expression cues {"t": sec, "expr": name}.
Frames come from host3d/index.html (three.js, software WebGL via Playwright), composited on a bokeh background."""
import sys, os, json, math, subprocess, shutil, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import host_anim

HERE = os.path.dirname(os.path.abspath(__file__))
EXPR = {  # resting face per expression (lids 0.8 = neutral)
    "smirk": dict(smile=.55, skew=1, browR=1.0, tiltR=-.35, lidL=.72, lidR=.85),
    "neutral": dict(smile=.3),
    "shock": dict(smile=0, browL=1.6, browR=1.6, lidL=1.2, lidR=1.2, base_open=.35),
    "think": dict(smile=.0, browL=-.2, browR=.9, tiltL=.4, lidL=.65, lidR=.8, lookX=-.5, lookY=.5, ry=.18, rz=.06),
    "busted": dict(smile=-.3, sad=.8, browL=-.6, browR=-.6, tiltL=.5, tiltR=.5, lidL=.55, lidR=.55),
    "point": dict(smile=.6, skew=1, browR=.8, tiltR=-.3, arm=1),
    "laugh": dict(smile=1, browL=.8, browR=.8, lidL=.5, lidR=.5, base_open=.5),
}
P = {k: 0 for k in "open round wide smile sad skew blink browL browR tiltL tiltR lookX lookY rx ry rz bob sway arm".split()}


def bg(w, h, seed=2):
    r = random.Random(seed); im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=(int(20 + 40 * t), int(26 + 14 * t), int(64 + 20 * t)))
    L = Image.new("RGB", (w, h), (0, 0, 0)); dl = ImageDraw.Draw(L)
    for _ in range(26):
        x, y, rad = r.randint(0, w), r.randint(0, int(h * .7)), r.randint(18, 60)
        c = r.choice([(255, 190, 110), (255, 150, 90), (120, 170, 255), (255, 220, 160)]); k = r.uniform(.25, .7)
        dl.ellipse([x - rad, y - rad, x + rad, y + rad], fill=tuple(int(v * k) for v in c))
    L = L.filter(ImageFilter.GaussianBlur(9))
    return Image.fromarray(np.clip(np.asarray(im, np.float32) + np.asarray(L, np.float32), 0, 255).astype(np.uint8))


def main(audio, out, dur=None, cues=None, fps=25, w=540, h=960):
    tmp = out + ".frames"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    wav = out + ".wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", audio, "-ac", "1", "-ar", "16000"] + (["-t", str(dur)] if dur else []) + [wav], check=True)
    import wave; d = wave.open(wav); total = d.getnframes() / d.getframerate(); d.close()
    op, rd = host_anim.envelope(wav, fps, total); n = len(op)
    cues = sorted(cues or [{"t": 0, "expr": "smirk"}], key=lambda c: c["t"])
    rng = random.Random(4); blinks = []; t = 1.0
    while t < total: blinks.append(int(t * fps)); t += 2.2 + rng.random() * 2.6
    poses = []; cur = dict(P); cur.update(EXPR["smirk"])
    for i in range(n):
        tt = i / fps; ex = [c for c in cues if c["t"] <= tt][-1:] or [cues[0]]; tgt = dict(P); tgt.update(EXPR["neutral"]); tgt.update(EXPR[ex[0]["expr"]])
        for k in P: cur[k] += (tgt.get(k, 0) - cur[k]) * .25            # ease between expressions
        p = dict(cur); e = float(op[i]); base_open = tgt.get("base_open", 0)
        p["open"] = min(max(e * 1.1, base_open), 1); p["round"] = float(rd[i]) * .9; p["smile"] = cur["smile"] * (1 - .55 * min(e * 1.5, 1))
        b = 0
        for s in blinks:
            k = i - s
            if 0 <= k < 5: b = [.5, 1, 1, .6, .2][k]
        p["blink"] = b
        p["rx"] = cur["rx"] + .03 * math.sin(tt * 1.7) + .05 * (e - .3); p["ry"] = cur["ry"] + .07 * math.sin(tt * 1.1); p["rz"] = cur["rz"] + .03 * math.sin(tt * 1.4 + 1)
        p["bob"] = .02 * math.sin(tt * 2.3) + .03 * e; p["sway"] = .05 * math.sin(tt * .8)
        p["lookX"] = cur["lookX"] + .12 * math.sin(tt * .7); p["lookY"] = cur["lookY"] + .05 * math.sin(tt * 1.3)
        poses.append({k: round(v, 4) for k, v in p.items()})
    pj = os.path.join(tmp, "poses.json"); json.dump(poses, open(pj, "w"))
    env = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
    subprocess.run(["node", os.path.join(HERE, "shot.js"), pj, os.path.join(tmp, "f%d.png"), str(w), str(h)], check=True, env=env, stdout=subprocess.DEVNULL)
    B = bg(w, h).convert("RGBA")
    for i in range(n):
        f = Image.open(os.path.join(tmp, f"f{i:04d}.png")).convert("RGBA"); c = B.copy(); c.alpha_composite(f); c.convert("RGB").save(os.path.join(tmp, f"c{i:04d}.jpg"), quality=92)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "c%04d.jpg"), "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out], check=True)
    shutil.rmtree(tmp); os.remove(wav)


if __name__ == "__main__":
    a = sys.argv
    main(a[1], a[2], float(a[3]) if len(a) > 3 else None, json.load(open(a[4])) if len(a) > 4 else None)
