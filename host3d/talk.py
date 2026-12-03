"""Talking 3D host. python3 host3d/talk.py <audio> <out.mp4> [--align audio.align.json] [--cues cues.json] [--seconds N] [--page block.html] [--size 720x1280]
Performance layers: mouth visemes from ElevenLabs character timing (envelope fallback), blinks, eye darts, brow micro-moves, breathing,
weight shift, head follow-through on stressed words, anticipation dips before expression changes, small hand beats, slow push-in.
Cues: [{"t": sec | "word": "Hetmyer", "expr": "think", "look": "stat"}]. Frames come from host3d/<page> (three.js, software WebGL)."""
import sys, os, json, math, subprocess, shutil, random, argparse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import host_anim

HERE = os.path.dirname(os.path.abspath(__file__))
EXPR = {
    "neutral": dict(smile=.3),
    "smirk": dict(smile=.55, skew=1, browR=1.0, tiltR=-.35, lidL=.72, lidR=.85),
    "shock": dict(smile=0, browL=1.6, browR=1.6, lidL=1.2, lidR=1.2, pupil=.7, base_open=.35),
    "think": dict(smile=0, browL=-.2, browR=.9, tiltL=.4, lidL=.65, lidR=.8, lookX=-.8, lookY=.7, ry=.18, rz=.06),
    "busted": dict(smile=-.3, sad=.8, browL=-.6, browR=-.6, tiltL=.5, tiltR=.5, lidL=.55, lidR=.55, nose=1),
    "laugh": dict(smile=1, browL=.8, browR=.8, lidL=.5, lidR=.5, base_open=.5),
    "point": dict(smile=.6, skew=1, browR=.8, tiltR=-.3, armR=1, pointR=1),
    "shrug": dict(smile=-.1, sad=.3, browL=1.2, browR=1.2, tiltL=.4, tiltR=-.4, armL=.9, armR=.9, shrug=1, rz=.1),
    "worry": dict(smile=-.2, sad=.6, browL=.9, browR=.9, tiltL=.7, tiltR=-.7, lidL=.9, lidR=.9, rz=.06),
}
KEYS = ("open round wide smile sad skew blink browL browR tiltL tiltR lookX lookY pupil nose rx ry rz bob sway armR armL pointR pointL shrug breath shift zoom lean lidL lidR").split()
BASE = {k: 0 for k in KEYS}; BASE.update(pupil=1, lidL=.8, lidR=.8)
LOOK = {"stat": (.9, -.3), "camera": (0, 0), "down": (0, -.8), "up": (0, .8)}

# ---- mouth shapes from characters ------------------------------------------------------------------
VOW = {"a": (.9, 0, .15), "e": (.55, 0, .8), "i": (.35, 0, 1), "o": (.7, .95, 0), "u": (.45, 1, 0), "y": (.3, 0, .6)}
CLOSE = set("mbp")
DEV = {**{c: "a" for c in "आाअ"}, **{c: "i" for c in "इईिीएेैऐ"}, **{c: "o" for c in "ओौोऔउऊुू"}}
DEVCLOSE = set("मबपभ")


def visemes(al, fps, n):
    ch, st, en = al["chars"], al["start"], al["end"]; O = np.zeros(n); R = np.zeros(n); W = np.zeros(n); C = np.zeros(n)
    for c, a, b in zip(ch, st, en):
        i0, i1 = int(a * fps), max(int(b * fps), int(a * fps) + 1); lc = c.lower()
        if lc in VOW: o, r, w = VOW[lc]
        elif DEV.get(c): o, r, w = VOW[DEV[c]]
        elif lc in CLOSE or c in DEVCLOSE: o, r, w = 0, 0, 0; C[i0:i1] = 1
        elif lc in "fv": o, r, w = .12, 0, .3
        elif lc == "w": o, r, w = .3, .8, 0
        elif lc.isalpha() or "ऀ" <= c <= "ॿ": o, r, w = (.4, 0, .3) if "ऀ" <= c <= "ॿ" else (.25, 0, .5)
        else: o, r, w = 0, 0, 0
        O[i0:i1] = o; R[i0:i1] = r; W[i0:i1] = w
    k = np.array([.25, .5, .25])
    for arr in (O, R, W): arr[:] = np.convolve(np.pad(arr, 1, mode="edge"), k, "valid")
    return O, R, W, C


def word_times(al):
    out = []; cur = ""; t0 = None
    for c, a, b in zip(al["chars"], al["start"], al["end"]):
        if c.isspace() or c in ".,?!;:":
            if cur: out.append((cur, t0, a)); cur = ""
            continue
        if not cur: t0 = a
        cur += c
    if cur: out.append((cur, t0, al["end"][-1]))
    return out


def bg(w, h, seed=2):
    r = random.Random(seed); im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=(int(24 + 34 * t), int(28 + 12 * t), int(70 + 18 * t)))
    L = Image.new("RGB", (w, h), (0, 0, 0)); dl = ImageDraw.Draw(L)
    for _ in range(26):
        x, y, rad = r.randint(0, w), r.randint(0, int(h * .65)), r.randint(int(w * .04), int(w * .11))
        c = r.choice([(255, 190, 110), (255, 150, 90), (120, 170, 255), (255, 220, 160)]); k = r.uniform(.2, .55)
        dl.ellipse([x - rad, y - rad, x + rad, y + rad], fill=tuple(int(v * k) for v in c))
    L = L.filter(ImageFilter.GaussianBlur(w * .02))
    im = Image.fromarray(np.clip(np.asarray(im, np.float32) + np.asarray(L, np.float32), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im); d.rectangle([0, int(h * .78), w, h], fill=(36, 30, 74))     # floor
    return im


def main(a):
    fps = 25; w, h = (int(x) for x in a.size.split("x"))
    tmp = a.out + ".frames"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    wav = a.out + ".wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.audio, "-ac", "1", "-ar", "16000"] + (["-t", str(a.seconds)] if a.seconds else []) + [wav], check=True)
    import wave; d = wave.open(wav); total = d.getnframes() / d.getframerate(); d.close()
    env, rd = host_anim.envelope(wav, fps, total); n = len(env); rng = random.Random(4)
    al = json.load(open(a.align)) if a.align else None
    if al: VO, VR, VW, VC = visemes(al, fps, n); words = word_times(al)
    else: words = []
    # cues -> times
    cues = []
    for c in (json.load(open(a.cues)) if a.cues else [{"t": 0, "expr": "smirk"}]):
        t = c.get("t")
        if t is None:
            m = [x for x in words if c["word"].lower() in x[0].lower()]; t = m[0][1] if m else 0
        cues.append(dict(c, t=t))
    cues.sort(key=lambda c: c["t"])
    if cues[0]["t"] > .05: cues.insert(0, {"t": 0, "expr": "smirk"})
    blinks = []; t = 1.0
    while t < total: blinks.append(int(t * fps)); t += 1.8 + rng.random() * 3.0
    cur = dict(BASE); cur.update(EXPR["smirk"]); look = [0, 0]; look_t = [0, 0]; next_sac = 0; poses = []; beat = 0; prev_e = 0
    cue_frames = [int(c["t"] * fps) for c in cues]
    for i in range(n):
        tt = i / fps; ci = max([k for k, c in enumerate(cues) if c["t"] <= tt] or [0]); c = cues[ci]
        tgt = dict(BASE); tgt.update(EXPR["neutral"]); tgt.update(EXPR[c["expr"]])
        for k in KEYS: cur[k] += (tgt.get(k, BASE[k]) - cur[k]) * (.22 if k not in ("armR", "armL") else .14)
        p = dict(cur); e = float(env[i]); base_open = tgt.get("base_open", 0)
        # mouth
        if al:
            amp = .55 + .45 * min(e * 1.4, 1); op = VO[i] * amp * 1.15; p["round"] = VR[i]; p["wide"] = VW[i]
            if VC[i] > .5: op = 0
            p["open"] = min(max(op, base_open), 1)
        else: p["open"] = min(max(e * 1.1, base_open), 1); p["round"] = float(rd[i]) * .9
        p["smile"] = cur["smile"] * (1 - .5 * min(p["open"] * 1.4, 1))
        # blinks (+ one after each expression change)
        b = 0
        for s in blinks + [f + 6 for f in cue_frames]:
            k = i - s
            if 0 <= k < 5: b = [.5, 1, 1, .6, .2][k]
        p["blink"] = b
        # eyes: darts every 0.6-1.8 s, or locked to the cue's look target
        if tt >= next_sac:
            next_sac = tt + .6 + rng.random() * 1.2
            look_t = list(LOOK.get(c.get("look"), (rng.uniform(-.35, .35), rng.uniform(-.25, .25))))
        look[0] += (look_t[0] - look[0]) * .35; look[1] += (look_t[1] - look[1]) * .35
        p["lookX"] = cur["lookX"] + look[0]; p["lookY"] = cur["lookY"] + look[1]
        # brows micro-move + emphasis on stress
        stress = max(e - prev_e, 0); prev_e = e * .5 + prev_e * .5; beat = max(beat * .8, min(stress * 4.5, 1))
        p["browL"] = cur["browL"] + .12 * math.sin(tt * 2.1) + .5 * beat; p["browR"] = cur["browR"] + .12 * math.sin(tt * 1.7 + 1) + .45 * beat
        # head: idle sway, follow-through on stress, anticipation dip before a change
        dip = sum(math.exp(-((tt - (f / fps - .12)) / .09) ** 2) for f in cue_frames)
        p["rx"] = cur["rx"] + .025 * math.sin(tt * 1.7) + .07 * beat - .05 * dip; p["ry"] = cur["ry"] + .06 * math.sin(tt * 1.1) + .03 * math.sin(tt * 2.9)
        p["rz"] = cur["rz"] + .025 * math.sin(tt * 1.4 + 1)
        p["bob"] = .02 * math.sin(tt * 2.3) + .05 * beat; p["breath"] = .012 * math.sin(tt * 1.55)
        p["shift"] = math.sin(tt * .55) * .6; p["lean"] = .01 * math.sin(tt * .9); p["sway"] = .05 * math.sin(tt * .8)
        # small hand beats on stressed words (left hand) unless a gesture holds the arm
        if tgt.get("armL", 0) < .1: p["armL"] = cur["armL"] + .28 * max(beat - .55, 0) / .45
        p["zoom"] = 2.2 * tt / max(total, 1)                  # slow push-in
        poses.append({k: round(v, 4) for k, v in p.items()})
    pj = os.path.join(tmp, "poses.json"); json.dump(poses, open(pj, "w"))
    env_ = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip(), PAGE=a.page)
    subprocess.run(["node", os.path.join(HERE, "shot.js"), pj, os.path.join(tmp, "f%d.png"), str(w), str(h)], check=True, env=env_, stdout=subprocess.DEVNULL)
    B = bg(w, h).convert("RGBA")
    for i in range(n):
        f = Image.open(os.path.join(tmp, f"f{i:04d}.png")).convert("RGBA"); c = B.copy(); c.alpha_composite(f); c.convert("RGB").save(os.path.join(tmp, f"c{i:04d}.jpg"), quality=92)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "c%04d.jpg"), "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", a.out], check=True)
    shutil.rmtree(tmp); os.remove(wav)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("out"); ap.add_argument("--align"); ap.add_argument("--cues"); ap.add_argument("--seconds", type=float)
    ap.add_argument("--page", default="block.html"); ap.add_argument("--size", default="720x1280"); main(ap.parse_args())
