"""Audio-driven talking host from a still (our invented host 'Third'; images from data/host/in).
Face landmarks (MediaPipe) drive: jaw/mouth opening from the speech envelope (mouth interior and teeth drawn),
blinks, small head sway. CPU only. Usage: python3 host_anim.py <base.png>,<wide.png>,<round.png> <audio> <out.mp4> [seconds]"""
import sys, math, subprocess, os, urllib.request
import numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision

MODEL = "/tmp/ttmhost/fl.task"
URL = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
UP = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308]
LO = [308, 324, 318, 402, 317, 14, 87, 178, 88, 95, 78]
EYE_L = [33, 160, 158, 133, 153, 144]
EYE_R = [362, 385, 387, 263, 373, 380]


def landmarks(path):
    if not os.path.exists(MODEL):
        os.makedirs(os.path.dirname(MODEL), exist_ok=True); urllib.request.urlretrieve(URL, MODEL)
    fl = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=MODEL), num_faces=1))
    r = fl.detect(mp.Image.create_from_file(path))
    h, w = cv2.imread(path).shape[:2]
    return np.array([[p.x * w, p.y * h] for p in r.face_landmarks[0]], np.float32)


def smooth(x, n):
    k = np.hanning(n); k /= k.sum(); return np.convolve(x, k, "same")


def envelope(wav, fps, dur):
    """speech openness 0..1 and 'roundness' 0..1 per video frame from a mono 16 kHz wav"""
    import wave
    w = wave.open(wav); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; sr = w.getframerate()
    n = int(dur * fps); hop = sr // fps; op = np.zeros(n); rd = np.zeros(n)
    for i in range(n):
        s = a[i * hop:(i + 1) * hop + hop // 2]
        if len(s) < 32: continue
        e = math.sqrt(float(np.mean(s * s)) + 1e-12)
        sp = np.abs(np.fft.rfft(s * np.hanning(len(s)))); fr = np.fft.rfftfreq(len(s), 1 / sr)
        c = float((sp * fr).sum() / (sp.sum() + 1e-9))
        op[i] = e; rd[i] = 1 - min(max((c - 500) / 1800, 0), 1)
    op = np.clip(op / (np.percentile(op, 95) + 1e-6), 0, 1) ** .8
    return smooth(op, 3), smooth(rd, 5)


class Host:
    """closed-mouth base + open-mouth sources (wide 'ah' and round 'oh'), all landmark-aligned to the base.
    Per frame: lower-face landmarks are morphed toward the open shapes (Delaunay piecewise-affine) and the lower-face
    texture is cross-faded, so teeth and mouth interior come from real renders of the same character."""
    STABLE = [33, 133, 362, 263, 168, 6, 1, 10]

    def __init__(self, base, wide, rnd, scale=.7):
        from scipy.spatial import Delaunay
        self.sc = scale
        def load(p):
            im = cv2.imread(p); lm = landmarks(p)
            return cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA), lm * scale
        self.img, self.lm = load(base); self.h, self.w = self.img.shape[:2]
        L = self.lm; self.M = (L[13] + L[14]) / 2; self.Wm = float(np.linalg.norm(L[61] - L[291]))
        ynose = float(L[2][1]); t = np.clip((L[:, 1] - ynose) / (.5 * self.Wm), 0, 1); self.wt = t * t * (3 - 2 * t)
        self.srcs = []
        for p in (wide, rnd):
            im, lm = load(p)
            A, _ = cv2.estimateAffinePartial2D(lm[self.STABLE], L[self.STABLE])      # align source to base on the rigid points
            im2 = cv2.warpAffine(im, A, (self.w, self.h), borderMode=cv2.BORDER_REPLICATE)
            lm2 = lm @ A[:, :2].T + A[:, 2]
            self.srcs.append((im2, lm2.astype(np.float32)))
        border = np.array([[0, 0], [self.w / 2, 0], [self.w - 1, 0], [0, self.h / 2], [self.w - 1, self.h / 2], [0, self.h - 1], [self.w / 2, self.h - 1], [self.w - 1, self.h - 1]], np.float32)
        self.bd = border; self.P0 = np.vstack([L, border]); self.tri = Delaunay(self.P0).simplices
        hull = L[self.wt > .35]; m = np.zeros((self.h, self.w), np.uint8)
        cv2.fillConvexPoly(m, cv2.convexHull(np.round(hull).astype(np.int32)), 255)
        self.mask = cv2.GaussianBlur(m, (0, 0), self.Wm * .12).astype(np.float32)[..., None] / 255
        self.skin = [self._skin(EYE_L), self._skin(EYE_R)]

    def _skin(self, idx):
        p = self.lm[idx]; c = p.mean(0); top = p[:, 1].min(); hh = p[:, 1].max() - top
        x, y = int(c[0]), int(top - hh * .9)
        return self.img[max(y - 2, 0):y + 3, max(x - 8, 0):x + 9].reshape(-1, 3).mean(0)

    def _warp(self, img, src_pts, dst_pts):
        out = np.zeros_like(img)
        for t in self.tri:
            s = src_pts[t].astype(np.float32); d = dst_pts[t].astype(np.float32)
            r = cv2.boundingRect(d); 
            if r[2] < 1 or r[3] < 1: continue
            x, y, w, h = r; x = max(x, 0); y = max(y, 0); w = min(w + 1, self.w - x); h = min(h + 1, self.h - y)
            if w < 1 or h < 1: continue
            M = cv2.getAffineTransform(s, d - np.array([x, y], np.float32))
            tile = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            m = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(m, np.round(d - np.array([x, y])).astype(np.int32), 255, cv2.LINE_8)
            roi = out[y:y + h, x:x + w]; roi[m > 0] = tile[m > 0]
        return out

    def frame(self, a, rd, blink, sway):
        """a = mouth openness 0..1, rd = roundness 0..1 (0 = 'ah', 1 = 'oh')"""
        wa, wo = a * (1 - rd), a * rd
        T = self.lm.copy()
        for wgt, (im, lm) in zip((wa, wo), self.srcs):
            T += (self.wt[:, None] * wgt) * (lm - self.lm)
        P = np.vstack([T, self.bd])
        base_w = self._warp(self.img, self.P0, P).astype(np.float32)
        out = base_w
        if a > .03:
            acc = base_w * (1 - wa - wo)
            for wgt, (im, lm) in zip((wa, wo), self.srcs):
                if wgt < .02: continue
                acc += self._warp(im, np.vstack([lm, self.bd]), P).astype(np.float32) * wgt
            out = base_w * (1 - self.mask) + acc * self.mask
        out = out.astype(np.uint8)
        if blink > .02:
            o = out.astype(np.float32)
            for idx, sk in zip((EYE_L, EYE_R), self.skin):
                p = T[idx]; q = p.copy(); q[:, 1] -= 4
                top = q[:, 1].min(); bot = p[:, 1].max()
                m = np.zeros((self.h, self.w), np.uint8); cv2.fillPoly(m, [np.round(q).astype(np.int32)], 255)
                cut = int(top + (bot - top) * min(blink, 1)); m[cut:, :] = 0
                m = cv2.GaussianBlur(m, (0, 0), 1.0).astype(np.float32)[..., None] / 255
                o = o * (1 - m) + sk * m
                if blink > .5:
                    yl = top + (bot - top) * blink
                    cv2.line(o, (int(p[:, 0].min()), int(yl)), (int(p[:, 0].max()), int(yl)), (14, 10, 12), 2, cv2.LINE_AA)
            out = o.astype(np.uint8)
        if sway:
            ang, tx, ty = sway
            Mx = cv2.getRotationMatrix2D((self.w * .5, self.h * .95), ang, 1.0); Mx[:, 2] += (tx, ty)
            out = cv2.warpAffine(out, Mx, (self.w, self.h), borderMode=cv2.BORDER_REPLICATE)
        return out


def render(imgs, audio, out, dur=None, fps=25):
    wav = out + ".wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-t", str(dur or 9999), wav], check=True)
    import wave; d = wave.open(wav); total = d.getnframes() / d.getframerate()
    d = min(dur or total, total); op, rd = envelope(wav, fps, d)
    H = Host(*imgs); n = len(op)
    # crop: head and shoulders
    L = H.lm; cx = float(L[:, 0].mean()); top = float(L[:, 1].min())
    ch = int(H.h * .9); cw = int(ch * 4 / 3)
    x0 = int(min(max(cx - cw / 2, 0), H.w - cw)); y0 = int(max(top - ch * .16, 0)); y0 = min(y0, H.h - ch)
    blinks = set(); t = 1.2
    rng = np.random.RandomState(3)
    while t < d: blinks.add(int(t * fps)); t += 2.0 + rng.rand() * 2.5
    vw = cv2.VideoWriter(out + ".silent.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (960, 720))
    for i in range(n):
        b = 0.0
        for s in blinks:
            k = i - s
            if 0 <= k < 5: b = [.4, .95, 1.0, .6, .25][k]
        e = float(op[i]); sw = (math.sin(i / fps * 1.3) * .8 + (e - .3) * .8, math.sin(i / fps * .9) * 3, math.sin(i / fps * 1.7) * 2 - e * 4)
        fr = H.frame(min(e * 1.25, 1), float(rd[i]), b, sw)[y0:y0 + ch, x0:x0 + cw]
        vw.write(cv2.resize(fr, (960, 720), interpolation=cv2.INTER_AREA))
    vw.release()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out + ".silent.mp4", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out], check=True)
    os.remove(out + ".silent.mp4"); os.remove(wav)


if __name__ == "__main__":
    render(sys.argv[1].split(","), sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else None)
