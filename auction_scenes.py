"""Auction-preview look ("Cricket auction explainer"): deep-blue city backdrop with line-art skyline, Bebas display type in white and gold, animated counters, stamp cards.
Scenes: ap_purse, ap_slots, ap_phase, ap_who, ap_myth, ap_cards, ap_split, ap_sets, ap_wild, ap_verdict. Vertical 1080x1920 only (Shorts/Reels). Installed by looks.install."""
import os, math
import skia
import gfx
import auction_landmarks as AL
from gfx import text, rrect, paint, prog, eo, eback, clamp, twidth
E = None; LK = None
V2 = {"on": False}   # city look: set per scene when the scene dict carries look: v2
CITY = {"SRH": ("HYDERABAD", "CHARMINAR", 1.45), "KKR": ("KOLKATA", "HOWRAH BRIDGE", 1.3), "DC": ("DELHI", "INDIA GATE", 1.45), "CSK": ("CHENNAI", "RIPON BUILDING", 1.45), "PBKS": ("PUNJAB", "GOLDEN TEMPLE", 1.45), "GT": ("AHMEDABAD", "SIDI SAIYYED JAALI", 1.3), "RR": ("JAIPUR", "HAWA MAHAL", 1.45), "RCB": ("BENGALURU", "VIDHANA SOUDHA", 1.45), "LSG": ("LUCKNOW", "RUMI DARWAZA", 1.3), "MI": ("MUMBAI", "GATEWAY OF INDIA", 1.0)}
ROOT = os.path.dirname(os.path.abspath(__file__)); _IM = {}
N0 = (3, 12, 44); N1 = (9, 44, 132); CARD = (8, 30, 92); CARD2 = (14, 44, 120); GOLD = (240, 190, 70); WHT = (255, 255, 255); MUT = (150, 176, 226)
RED = (255, 92, 104); GRN = (74, 214, 150); LINE = (70, 110, 190)


def _img(p):
    if p not in _IM: _IM[p] = skia.Image.open(p if os.path.isabs(p) else os.path.join(ROOT, p))
    return _IM[p]


def cut(c, path, cx, bottom, hh, a=1.0, rot=0, maxw=None):
    im = _img(path); k = hh / im.height(); ww = im.width() * k
    if maxw and ww > maxw: k = maxw / im.width(); ww = maxw; hh = im.height() * k
    c.save(); c.translate(cx, bottom); c.rotate(rot)
    c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, im.width(), im.height()), skia.Rect.MakeXYWH(-ww / 2, -hh, ww, hh), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), a)); c.restore()


def grad(c, x, y, w, h, c0, c1, a=1.0, r=0):
    sh = skia.GradientShader.MakeLinear([(x, y), (x, y + h)], [skia.ColorSetARGB(int(255 * a), *c0), skia.ColorSetARGB(int(255 * a), *c1)])
    p = skia.Paint(AntiAlias=True); p.setShader(sh)
    if r: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)
    else: c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)


def dashed(c, x, y, w, h, r, col, a=1.0, sw=3, on=12, off=9):
    p = paint(col, a, stroke=sw); p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)


def skyline(c, W, H, t, a=.14):
    """Line-art Gateway of India (left) and sea-link cables (right) above two slow waves."""
    base = H - 130; p = paint(LINE, a, stroke=3); f = paint(LINE, a * .35)
    gx = 150; gw = 330; gh = 250
    c.drawRect(skia.Rect.MakeXYWH(gx, base - gh, gw, gh), f); c.drawRect(skia.Rect.MakeXYWH(gx, base - gh, gw, gh), p)
    arch = skia.Path(); arch.moveTo(gx + gw / 2 - 55, base); arch.lineTo(gx + gw / 2 - 55, base - 120); arch.arcTo(skia.Rect.MakeXYWH(gx + gw / 2 - 55, base - 175, 110, 110), 180, 180, False); arch.lineTo(gx + gw / 2 + 55, base); c.drawPath(arch, paint(N0, a * 3.2)); c.drawPath(arch, p)
    for dx in (0, gw - 56):
        c.drawRect(skia.Rect.MakeXYWH(gx + dx, base - gh - 62, 56, 62), p); c.drawCircle(gx + dx + 28, base - gh - 62, 28, p)
    c.drawRect(skia.Rect.MakeXYWH(gx + gw / 2 - 90, base - gh - 28, 180, 28), p)
    tx = 790; top = base - 520
    for k, dx in enumerate((0, 150)):
        c.drawLine(tx + dx, base, tx + dx, top, p); c.drawLine(tx + dx - 14, base, tx + dx + 14, top, p)
    for i in range(1, 9):
        y = top + 40 + i * 52; c.drawLine(tx, top + 8, tx - 150 + i * 6 - 70, y + 60, paint(LINE, a * .7, stroke=2)); c.drawLine(tx + 150, top + 8, tx + 150 + 150 - i * 6 + 20, y + 60, paint(LINE, a * .7, stroke=2))
        c.drawLine(tx, top + 8, tx + 75 - (9 - i) * 8, base - 60 - (8 - i) * 6, paint(LINE, a * .5, stroke=2)) if i % 2 == 0 else None
    c.drawLine(tx - 260, base - 60, tx + 400, base - 60, p)
    for k, (amp, ph, aa) in enumerate(((10, 0, .25), (14, 1.8, .18))):
        pa = skia.Path(); pa.moveTo(0, H)
        for x in range(0, int(W) + 40, 40): pa.lineTo(x, base + 40 + k * 34 + amp * math.sin(x / 120 + t * 1.3 + ph))
        pa.lineTo(W, H); pa.close(); c.drawPath(pa, paint(LINE, aa * a * 2.2))


import random


def _glow(c, x, y, r, col, a):
    c.drawCircle(x, y, r * 3.2, paint(col, a * .18, blur=r * 2)); c.drawCircle(x, y, r, paint(col, a))


def _gateway(c, x, base, sc, col, a):
    """Gateway of India, silhouette with its arch cut out: central arch, two side bays, four turrets with domes."""
    w, h = 360 * sc, 200 * sc; p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    p.addRect(skia.Rect.MakeXYWH(x - w / 2, base - h, w, h))
    aw = 96 * sc; ah = 150 * sc; p.moveTo(x - aw / 2, base); p.lineTo(x - aw / 2, base - ah + aw / 2); p.arcTo(skia.Rect.MakeXYWH(x - aw / 2, base - ah, aw, aw), 180, 180, False); p.lineTo(x + aw / 2, base); p.close()
    for dx in (-118, 118):
        sw = 54 * sc; sh_ = 86 * sc; p.moveTo(x + dx * sc - sw / 2, base); p.lineTo(x + dx * sc - sw / 2, base - sh_ + sw / 2); p.arcTo(skia.Rect.MakeXYWH(x + dx * sc - sw / 2, base - sh_, sw, sw), 180, 180, False); p.lineTo(x + dx * sc + sw / 2, base); p.close()
    c.drawPath(p, paint(col, a))
    for dx in (-w / 2 + 18 * sc, -w / 6, w / 6, w / 2 - 18 * sc):
        tw = 30 * sc; th = 64 * sc; c.drawRect(skia.Rect.MakeXYWH(x + dx - tw / 2, base - h - th, tw, th), paint(col, a)); c.drawCircle(x + dx, base - h - th, tw * .62, paint(col, a)); c.drawRect(skia.Rect.MakeXYWH(x + dx - 2, base - h - th - tw * .62 - 18 * sc, 4, 18 * sc), paint(col, a))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .5 - 8 * sc, base - h - 10 * sc, w + 16 * sc, 12 * sc), paint(col, a))


def _towers(c, W, base, rng, col, a, n=34, lo=70, hi=360, lit=(255, 214, 140), la=.55, x0=0, x1=None):
    x = x0; x1 = x1 or W
    while x < x1:
        bw = rng.randint(34, 78); bh = rng.randint(lo, hi); c.drawRect(skia.Rect.MakeXYWH(x, base - bh, bw, bh), paint(col, a))
        if rng.random() < .35: c.drawRect(skia.Rect.MakeXYWH(x + bw * .3, base - bh - rng.randint(14, 40), bw * .4, 40), paint(col, a))
        for wy in range(int(base - bh + 14), int(base - 10), 22):
            for wx in range(int(x + 8), int(x + bw - 10), 16):
                if rng.random() < .22: c.drawRect(skia.Rect.MakeXYWH(wx, wy, 6, 9), paint(lit, la))
        x += bw + rng.randint(2, 10)


def _sealink(c, x0, base, t, a, scale=1.0):
    """Bandra-Worli Sea Link: two pylons, a gently arched deck, fanned cables, lit and reflected."""
    tw = [x0, x0 + 330 * scale]; top = base - 560 * scale; deck = lambda x: base - 64 * scale - 18 * math.sin((x - x0 + 280) / 900)
    for tx in tw:
        for d in (-18, 18): c.drawLine(tx + d * scale, base, tx + d * .35 * scale, top, paint((8, 26, 80), a, stroke=9 * scale))
        c.drawLine(tx - 14 * scale, top + 150 * scale, tx + 14 * scale, top + 150 * scale, paint((8, 26, 80), a, stroke=7))
    xs = list(range(int(x0 - 330 * scale), int(x0 + 700 * scale), 22))
    pa = skia.Path(); pa.moveTo(xs[0], deck(xs[0]));
    for x in xs[1:]: pa.lineTo(x, deck(x))
    c.drawPath(pa, paint((8, 26, 80), a, stroke=8))
    for tx in tw:
        for x in xs:
            if abs(x - tx) < 330 * scale and abs(x - tx) > 16:
                ty = top + 14 * scale + abs(x - tx) * .03; c.drawLine(tx, ty + (abs(x - tx) % 66) * .6, x, deck(x), paint((150, 190, 255), a * .55, stroke=1.6))
    for i, x in enumerate(xs):
        tw_ = .6 + .4 * math.sin(t * 2.2 + i); _glow(c, x, deck(x) - 4, 3.2, (255, 226, 160), a * (.55 + .4 * tw_))
        c.drawLine(x, deck(x) + 10, x + 3 * math.sin(t * 2 + i), deck(x) + 70 + (i % 4) * 14, paint((255, 226, 160), a * .22, stroke=2))


def scenery(c, W, H, t, kind, a=1.0, team=None):
    rng = random.Random(11); base = H - 70; th = AL.TH.get(team) if team and team != "MI" else None
    if kind in ("dusk", "night"):
        top, mid, hor = ((22, 28, 92), (92, 70, 150), (255, 150, 96)) if kind == "dusk" else ((3, 10, 38), (10, 34, 110), (36, 96, 190))
        if th: top, mid, hor = th[kind]
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.ColorSetRGB(*top), skia.ColorSetRGB(*mid), skia.ColorSetRGB(*hor), skia.ColorSetRGB(*top)], [0, .52, .8, 1.0]); p = skia.Paint(AntiAlias=True); p.setShader(sh); c.drawRect(skia.Rect.MakeWH(W, H), p)
        if kind == "dusk": c.drawCircle(W * .5, base - 250, 200, paint((255, 190, 120), .35, blur=60)); c.drawCircle(W * .5, base - 250, 96, paint((255, 215, 160), .85))
        else:
            for _ in range(70): c.drawCircle(rng.random() * W, rng.random() * H * .5, rng.choice((1, 1.5, 2)), paint((220, 235, 255), .25 + .4 * (.5 + .5 * math.sin(t * 2 + rng.random() * 9))))
        fr = (9, 24, 76) if kind == "dusk" else (5, 18, 62); tw0 = (60, 60, 130) if kind == "dusk" else (18, 44, 110); lit = (255, 214, 140)
        if th: fr = th["fr"]; tw0 = th["tow"]; lit = th["glow"]
        _towers(c, W, base - 20, rng, tw0, .75, lo=90, hi=300, la=.35, lit=lit)
        _towers(c, W, base, random.Random(5), fr, .98, lo=50, hi=190, la=.6, lit=lit)
        if th:
            if V2["on"]:
                k_ = CITY.get(team, ("", "", 1.45))[2]; c.save(); c.translate(540, base); c.scale(k_, k_); c.translate(-540, -base); AL.LM[team](c, W, base, t, fr, 1.0, random.Random(3), th["glow"]); c.restore()
            else: AL.LM[team](c, W, base, t, fr, 1.0, random.Random(3), th["glow"])
        else: _gateway(c, 250, base, .95, (6, 18, 58), 1.0); _sealink(c, 720, base, t, 1.0, .7)
        for k in range(5):
            bx = (t * 40 + k * 260) % (W + 200) - 100; by = 360 + 80 * math.sin(k * 2.1) - 20 * k
            pa = skia.Path(); pa.moveTo(bx - 16, by - 8); pa.quadTo(bx - 7, by - 16, bx, by); pa.quadTo(bx + 7, by - 16, bx + 16, by - 8); c.drawPath(pa, paint((20, 20, 60), .7, stroke=3))
    elif kind == "marine":
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.ColorSetRGB(2, 8, 34), skia.ColorSetRGB(8, 34, 112), skia.ColorSetRGB(30, 82, 170), skia.ColorSetRGB(4, 14, 52)], [0, .55, .78, 1]); p = skia.Paint(AntiAlias=True); p.setShader(sh); c.drawRect(skia.Rect.MakeWH(W, H), p)
        for _ in range(80): c.drawCircle(rng.random() * W, rng.random() * H * .45, rng.choice((1, 1.5, 2)), paint((220, 235, 255), .2 + .35 * (.5 + .5 * math.sin(t * 2 + rng.random() * 9))))
        by0 = base - 40; x = 0
        while x < W:   # art-deco blocks with stepped tops behind the curve
            bw = rng.randint(70, 120); bh = rng.randint(100, 230); col = (6, 20, 70)
            c.drawRect(skia.Rect.MakeXYWH(x, by0 - bh, bw, bh), paint(col, .98)); c.drawRect(skia.Rect.MakeXYWH(x + 10, by0 - bh - 22, bw - 20, 22), paint(col, .98)); c.drawRect(skia.Rect.MakeXYWH(x + 26, by0 - bh - 40, bw - 52, 18), paint(col, .98))
            for wy in range(int(by0 - bh + 16), int(by0 - 16), 26):
                for wx in range(int(x + 12), int(x + bw - 12), 18):
                    if rng.random() < .3: c.drawRect(skia.Rect.MakeXYWH(wx, wy, 7, 11), paint((255, 214, 140), .55))
            x += bw + rng.randint(4, 14)
        curve = skia.Path(); curve.moveTo(-40, by0 + 20); curve.cubicTo(W * .3, by0 + 70, W * .62, by0 - 20, W + 40, by0 - 110)
        c.drawPath(curve, paint((255, 220, 150), .22, stroke=3)); pm = skia.PathMeasure(curve, False); L = pm.getLength()
        for i in range(int(L / 17)):
            pt, tg = pm.getPosTan(i * 17)
            if pt is not None:
                tw_ = .65 + .35 * math.sin(t * 2.6 + i * .7); _glow(c, pt.x(), pt.y(), 4.2, (255, 222, 160), .9 * tw_)
                c.drawLine(pt.x(), pt.y() + 10, pt.x() + 4 * math.sin(t * 1.8 + i), pt.y() + 70 + (i % 5) * 16, paint((255, 222, 160), .16 * tw_, stroke=3))
        for k in (0, 1):
            pa = skia.Path(); pa.moveTo(0, H)
            for xx in range(0, int(W) + 40, 40): pa.lineTo(xx, base + 60 + k * 36 + 8 * math.sin(xx / 100 + t * 1.2 + k))
            pa.lineTo(W, H); pa.close(); c.drawPath(pa, paint((60, 120, 220), .18))
    elif kind == "stadium":
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.ColorSetRGB(2, 8, 34), skia.ColorSetRGB(8, 30, 100), skia.ColorSetRGB(20, 70, 160), skia.ColorSetRGB(4, 14, 52)], [0, .5, .8, 1]); p = skia.Paint(AntiAlias=True); p.setShader(sh); c.drawRect(skia.Rect.MakeWH(W, H), p)
        cy = base - 20
        for fx in (140, 400, 680, 940):   # floodlight towers with beams
            c.drawLine(fx, cy, fx, cy - 300, paint((8, 22, 70), 1, stroke=7))
            for k in range(3):
                for j in range(5): _glow(c, fx - 30 + j * 15, cy - 310 - k * 17, 5, (255, 244, 210), .95)
            beam = skia.Path(); beam.moveTo(fx - 40, cy - 280); beam.lineTo(fx + 40, cy - 280); beam.lineTo(W / 2 + (fx - W / 2) * .25 + 220, cy + 120); beam.lineTo(W / 2 + (fx - W / 2) * .25 - 220, cy + 120); beam.close(); c.drawPath(beam, paint((220, 235, 255), .045 + .01 * math.sin(t * 2 + fx)))
        for k, (ry, col) in enumerate(((cy - 40, (10, 30, 100)), (cy + 10, (14, 44, 126)), (cy + 60, (20, 60, 150)))):   # tiered stands
            pa = skia.Path(); pa.moveTo(-60, cy + 160); pa.quadTo(W / 2, ry - 160 - k * 10, W + 60, cy + 160); pa.lineTo(W + 60, H); pa.lineTo(-60, H); pa.close(); c.drawPath(pa, paint(col, .96))
            for _ in range(240):
                x = rng.random() * W; yy = ry + 30 + (1 - ((x - W / 2) / (W / 2)) ** 2) * -100 + rng.random() * 40; c.drawCircle(x, yy + 100 - k * 30, 2.2, paint(rng.choice([(255, 214, 140), (255, 255, 255), (130, 190, 255)]), .5 * (.6 + .4 * math.sin(t * 3 + x))))
        pit = skia.Path(); pit.addOval(skia.Rect.MakeXYWH(W * .1, cy + 120, W * .8, 150)); c.drawPath(pit, paint((40, 120, 80), .55)); c.drawRect(skia.Rect.MakeXYWH(W / 2 - 14, cy + 140, 28, 100), paint((210, 190, 140), .75))
        c.drawRect(skia.Rect.MakeXYWH(0, cy + 190, W, 10), paint((255, 255, 255), .0))
    else:
        grad(c, 0, 0, W, H, N1, N0)


def bg(c, g, t, sky=True, a=.14, kind=None, team=None):
    W, H = g.W, g.H
    if kind in ("dusk", "night", "marine", "stadium"):
        scenery(c, W, H, t, kind, team=team); c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint((3, 12, 44), .0))
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.ColorSetARGB(int(255 * (a_ := (.55 if sky else .8))), 3, 12, 44), skia.ColorSetARGB(0, 3, 12, 44), skia.ColorSetARGB(0, 3, 12, 44), skia.ColorSetARGB(int(255 * .35), 3, 12, 44)], [0, .32, .7, 1]); pp = skia.Paint(AntiAlias=True); pp.setShader(sh); c.drawRect(skia.Rect.MakeWH(W, H), pp)   # darken under the type
        if V2["on"] and team in CITY: _city_layer(c, W, H, team)
        return
    grad(c, 0, 0, W, H, N1, N0)
    for k in range(3):
        x = 240 + 300 * k + 40 * math.sin(t * .35 + k * 2); p = paint((120, 170, 255), .035)
        pa = skia.Path(); pa.moveTo(x, 0); pa.lineTo(x + 120, 0); pa.lineTo(x + 380, H); pa.lineTo(x + 180, H); pa.close(); c.drawPath(pa, p)
    if sky: skyline(c, W, H, t, a)


def _outline(c, txt, cx, y, size, col, a, sw=3):
    f = skia.Font(gfx.TF["bebas"], size); w = f.measureText(txt); p = paint(col, a, stroke=sw); c.drawString(txt, cx - w / 2, y, f, p)


def _city_layer(c, W, H, team):
    city, lm, _ = CITY[team]; z = 300
    while z > 80 and skia.Font(gfx.TF["bebas"], z).measureText(city) > W - 80: z -= 8
    _outline(c, city, W / 2, 1500, z, (255, 255, 255), .16, 3)
    th = AL.TH.get(team, {}); acc = th.get("acc") or GOLD
    text(c, f"{city}  ·  {lm}", W / 2, H - 22, 24, "monoSB", (255, 255, 255), .85, "c", track=4)


def _paddle(c, x, y, w, h, col, a, stroke=None, sc=None):
    """Auction paddle: rounded blade with a short stick below."""
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + w / 2 - 7, y + h - 6, 14, 30), 4, 4), paint((217, 201, 168), a))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 16, 16)
    if stroke: p = paint(sc or col, a, stroke=stroke); p.setPathEffect(skia.DashPathEffect.Make([12, 9], 0)); c.drawRRect(rr, p)
    else: c.drawRRect(rr, paint(col, a))


def hdr(c, g, t, s):
    q = eo(prog(t, 0, .35)); W = g.W
    if V2["on"]:
        acc = AL.TH.get(s.get('team'), {}).get('acc') or GOLD; ink = (26, 12, 6)
        wd = twidth(s.get("pill", "MI AUCTION PREVIEW").replace(" AUCTION", ""), 24, "monoSB", 2) + 44
        rrect(c, 40, 170, wd, 52, 14, acc, q); text(c, s.get("pill", "MI AUCTION PREVIEW").replace(" AUCTION", ""), 62, 206, 24, "monoSB", ink, q, track=2)
        text(c, "THE THIRD MAN", W - 60, 206, 24, "monoSB", WHT, .85 * q, "r", track=3)
        st = s.get("step")
        if st:
            i, n = st; h_ = (1500 - 260 - 8 * (n - 1)) / n
            for k in range(n): rrect(c, 16, 260 + k * (h_ + 8), 6, h_, 3, acc if k == i else (255, 255, 255), q * (1 if k == i else .22))
        return
    rrect(c, 60, 170, 470, 52, 26, (10, 40, 120), q, stroke=2, scol=(90, 140, 230), sa=q); c.drawCircle(92, 196, 11, paint((AL.TH.get(s.get('team'), {}).get('acc') or GOLD), q))
    text(c, s.get("pill", "MI AUCTION PREVIEW"), 118, 206, 24, "monoSB", WHT, q, track=2)
    text(c, "THE THIRD MAN", W - 60, 206, 24, "monoSB", MUT, q, "r", track=2)


def title(c, lines, x, y, size, t, t0=.05, step=.1, align="l", W=960):
    for k, ln in enumerate(lines):
        tx = ln["t"] if isinstance(ln, dict) else ln; col = GOLD if isinstance(ln, dict) and ln.get("c") == "gold" else WHT
        z = E.fit(tx, W, size, "bebas", 0); qq = eo(prog(t, t0 + step * k, t0 + .4 + step * k))
        text(c, tx, x + (0 if align == "c" else (1 - qq) * -50), y + k * size * .98, z, "bebas", col, qq, align, track=0)


def cnt(v0, v1, t, t0, t1): return v0 + (v1 - v0) * eo(prog(t, t0, t1))


def pill(c, x, y, txt, col, a=1.0, size=24, fg=(255, 255, 255), align="l"):
    wd = twidth(txt, size, "monoSB", 1) + 34
    if align == "r": x -= wd
    elif align == "c": x -= wd / 2
    rrect(c, x, y, wd, size + 22, (size + 22) / 2, col, a); text(c, txt, x + 17, y + size + 5, size, "monoSB", fg, a, track=1); return wd


# ---------------------------------------------------------------------------------------------------------------- scenes
def sc_ap_purse(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.17); hdr(c, g, t, s)
    text(c, s.get("kicker", "THE PURSE"), 60, 330, 62, "bebas", GOLD, eo(prog(t, 0, .4)), track=3)
    v = cnt(s["from"], s["to"], t, D * .22, D * .5); dropped = prog(t, D * .22, D * .5)
    sc = 1 + .06 * math.sin(math.pi * clamp(dropped)) * (dropped < 1)
    fin = f"{s['to']:.2f}"; z = 250
    while z > 120 and twidth(fin, z, "bebas", 0) + twidth("₹", z * .62, "bebas", 0) + twidth(" CR", z * .5, "bebas", 0) + 24 > W - 110: z -= 6
    c.save(); c.translate(W / 2, 700); c.scale(sc, sc)
    big = f"{v:.2f}"; w1 = twidth(fin, z, "bebas", 0); w0 = twidth("₹", z * .62, "bebas", 0); w2 = twidth(" CR", z * .5, "bebas", 0); x0 = -(w0 + w1 + w2 + 12) / 2
    text(c, "₹", x0, 0, z * .62, "bebas", GOLD, eo(prog(t, 0, .4)), glow=22); text(c, big, x0 + w0 + 6, 0, z, "bebas", WHT, eo(prog(t, 0, .4)), glow=26); text(c, " CR", x0 + w0 + w1 + 6, 0, z * .5, "bebas", GOLD, eo(prog(t, 0, .4))); c.restore()
    qd = eback(prog(t, D * .3, D * .5))
    if s['from'] > s['to']: pill(c, W / 2, 780, f"▼ {s['from'] - s['to']:.2f} CR  BCCI RULE", RED, clamp(qd), 30, align="c")
    _sb = s.get("sub", "TO SPEND"); text(c, _sb, W / 2, 905, E.fit(_sb, W - 140, 56, "bebas", 6), "bebas", MUT, eo(prog(t, .3, .7)), "c", track=6)
    for i, ch in enumerate(s.get("chips", [])):
        q = eback(prog(t, D * .5 + .15 * i, D * .5 + .6 + .15 * i)); cx = 60 + 470 * i + (i * 0); w_ = 470
        rrect(c, cx, 1010, w_, 150, 24, CARD2, clamp(q), stroke=2, scol=LINE, sa=clamp(q)); text(c, ch[0], cx + w_ / 2, 1100, 110, "bebas", WHT, clamp(q), "c"); text(c, ch[1], cx + w_ / 2, 1146, 24, "monoSB", MUT, clamp(q), "c", track=2)
    title(c, s.get("lines", []), 60, 1340, 128, t, t0=D * .55)


def _plane(c, cx, cy, sz, col, a):
    """Airliner silhouette (top view), nose up-right: fuselage, swept wings, tailplane."""
    pts = [(0, -1), (.11, -.82), (.12, -.3), (.98, .22), (.98, .42), (.12, .16), (.1, .6), (.38, .84), (.38, .98), (0, .88)]
    full = pts + [(-x, y) for x, y in reversed(pts[1:-1])]
    p = skia.Path(); p.moveTo(*full[0])
    for x, y in full[1:]: p.lineTo(x, y)
    p.close(); pa = paint(col, a); pa.setStrokeJoin(skia.Paint.kRound_Join); pa.setStrokeWidth(.07); pa.setStyle(skia.Paint.kStrokeAndFill_Style)
    c.save(); c.translate(cx, cy); c.rotate(45); c.scale(sz, sz); c.drawPath(p, pa); c.restore()


def sc_ap_slots(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.08); hdr(c, g, t, s); ret = s["retained"]; n = len(ret); opn = s["open"]; ovs = s["overseas_open"]
    qn = min(n, max(0, int(cnt(0, n, t, .3, D * .55)))); q = eo(prog(t, 0, .35))
    text(c, str(opn), 60, 400, 190, "bebas", GOLD, q, glow=18); text(c, "PLACES TO FILL", 60 + twidth(str(opn), 190, "bebas") + 26, 400, 70, "bebas", WHT, q, track=2)
    text(c, f"{qn} KEPT · {ovs} OPEN FOR OVERSEAS", 62, 458, 26, "monoSB", MUT, q, track=2)
    cols = 5; cw = 180; gap = 12; x0 = (W - (cols * cw + (cols - 1) * gap)) / 2; y0 = 500; ch = 222
    for i in range(n + opn):
        r, k = divmod(i, cols); x = x0 + k * (cw + gap); y = y0 + r * (ch + gap)
        if i < n:
            q = eback(prog(t, .3 + (D * .5 / n) * i, .65 + (D * .5 / n) * i)); p = ret[i]; ov = p.get("o")
            c.save(); c.translate(x + cw / 2, y + ch / 2); sc = .7 + .3 * q; c.scale(sc, sc); c.translate(-cw / 2, -ch / 2)
            rrect(c, 0, 0, cw, ch, 16, CARD2, clamp(q), stroke=2, scol=GOLD if ov else LINE, sa=clamp(q)); dashed(c, 8, 8, cw - 16, ch - 16, 10, (255, 255, 255), .22 * clamp(q), 2, 6, 5)
            c.drawCircle(cw / 2, 80, 58, paint((20, 60, 150), clamp(q)))
            if p.get("img"):
                im = _img(p["img"]); R_ = 58; k = (R_ * 2.1) / im.width(); hh = im.height() * k; c.save(); c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(cw / 2 - R_, 80 - R_, 2 * R_, 2 * R_)), doAntiAlias=True)
                c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, im.width(), im.height()), skia.Rect.MakeXYWH(cw / 2 - R_ * 1.05, 80 - R_ - 2, R_ * 2.1, hh), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), clamp(q))); c.restore()
                c.drawCircle(cw / 2, 80, 58, paint(GOLD if ov else (110, 160, 240), .9 * clamp(q), stroke=3))
            else: text(c, p["i"], cw / 2, 86, 52, "bebas", WHT, clamp(q), "c")
            text(c, p["n"], cw / 2, 170, E.fit(p["n"], cw - 22, 30, "interB", 0), "interB", WHT, clamp(q), "c"); text(c, p["r"], cw / 2, 201, 17, "monoSB", GOLD if ov else MUT, clamp(q), "c", track=1)
            if ov: _plane(c, cw - 22, 20, 11, GOLD, clamp(q))
            c.restore()
        else:
            j = i - n; q = eo(prog(t, D * .58 + .07 * j, D * .58 + .5 + .07 * j)); pulse = .5 + .5 * math.sin(t * 4 + j)
            dashed(c, x, y, cw, ch, 16, GOLD if j < ovs else (255, 255, 255), .35 * q + .25 * pulse * q, 3)
            if j < ovs: _plane(c, x + cw / 2, y + ch / 2, 34, GOLD, q * (.7 + .3 * pulse))
            else: text(c, "+", x + cw / 2, y + ch / 2 + 30, 90, "bebas", (255, 255, 255), .35 * q, "c")
    text(c, "PLANE = OVERSEAS PLAYER", 60, y0 + 5 * (ch + gap) + 22, 22, "monoSB", MUT, eo(prog(t, D * .6, D * .6 + .5)), track=2)


def _rankpill(c, x, y, rank, a, n=10):
    ords = {1: "1ST", 2: "2ND", 3: "3RD"}; txt = f"{ords.get(rank, str(rank) + 'TH')} OF {n}"; bad = rank >= 7 if False else s_bad(rank)
    return pill(c, x, y, txt, RED if bad else (60, 90, 160), a, 22)


def s_bad(rank): return rank >= 7


def sc_ap_phase(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.07); hdr(c, g, t, s); title(c, s["lines"], 60, 360, 150, t)
    ph = [("POWERPLAY", "powerplay"), ("MIDDLE", "middle"), ("DEATH", "death")]; y0 = 560; rh = 360
    for i, (lab, k) in enumerate(ph):
        q = eo(prog(t, .3 + .5 * i, .9 + .5 * i)); y = y0 + i * rh
        rrect(c, 60, y, W - 120, rh - 26, 26, CARD, q, stroke=2, scol=LINE, sa=q); text(c, lab, 96, y + 62, 54, "bebas", GOLD, q, track=3); text(c, "OVERS " + s["ov"][i], 96, y + 96, 20, "monoSB", MUT, q, track=2)
        for j, (nm, key, hi) in enumerate((("BOWLING · RUNS PER OVER", "bowl", True), ("BATTING · RUNS PER OVER", "bat", False))):
            d = s[key][k]; yy = y + 128 + j * 100; bx = 96; bw = 500
            text(c, nm, bx, yy - 8, 19, "monoSB", MUT, q, track=1); mxv = 12.5
            rrect(c, bx, yy, bw, 30, 15, (10, 36, 100), q); fillv = d["mi"] * eo(prog(t, .5 + .5 * i, 1.3 + .5 * i)); bad = d["rank"] >= 7
            rrect(c, bx, yy, max(10, bw * fillv / mxv), 30, 15, RED if bad else (110, 170, 255), q)
            lgv = d.get("lg")
            if lgv: c.drawRect(skia.Rect.MakeXYWH(bx + bw * lgv / mxv - 2, yy - 6, 4, 42), paint(WHT, q))
            text(c, f"{d['mi'] * eo(prog(t, .5 + .5 * i, 1.3 + .5 * i)):.2f}", bx + bw + 20, yy + 30, 50, "bebas", WHT, q)
            pill(c, W - 96, yy - 2, f"{['1ST','2ND','3RD'][d['rank']-1] if d['rank']<4 else str(d['rank'])+'TH'} OF 10", RED if bad else (60, 90, 160), q, 21, align="r")
    text(c, "WHITE TICK = LEAGUE AVERAGE · IPL 2026", 60, 1690, 20, "monoSB", MUT, eo(prog(t, D * .7, D * .7 + .5)), track=1)


def sc_ap_who(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 138, t)
    bw = W - 120; cols = [(110, 170, 255), (80, 130, 230), (60, 100, 200), (110, 150, 220), (90, 120, 190), (70, 100, 170), (60, 80, 140)]
    for bi, ph in enumerate(s["bars"]):
        y = 600 + bi * 300; q = eo(prog(t, .25 + .5 * bi, .8 + .5 * bi)); text(c, ph["label"], 60, y, 48, "bebas", GOLD, q, track=3); text(c, f"{ph['balls']} {s.get('word', 'BALLS')}", W - 60, y, 24, "monoSB", MUT, q, "r", track=1)
        x = 60; grow = eo(prog(t, .35 + .5 * bi, 1.3 + .5 * bi))
        for k, r in enumerate(ph["rows"]):
            wv = bw * r["b"] / ph["balls"] * grow
            if r["gone"]:
                rrect(c, x, y + 20, wv - 3, 120, 8, (150, 40, 54), q); c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y + 20, wv - 3, 120))
                for hx in range(-120, int(wv) + 120, 22): c.drawLine(x + hx, y + 140, x + hx + 120, y + 20, paint((255, 130, 140), .32 * q, stroke=4))
                c.restore()
            else: rrect(c, x, y + 20, wv - 3, 120, 8, (50, 120, 225) if k == 0 else (38, 72, 150), q)
            if wv > 70:
                text(c, r["s"], x + wv / 2, y + 74, E.fit(r["s"], wv - 12, 30, "bebas", 0), "bebas", WHT, q, "c"); text(c, f"{r['e']:.1f}", x + wv / 2, y + 118, 28, "monoSB", (255, 225, 150) if not r["gone"] else (255, 220, 220), q, "c")
            x += wv
        text(c, s.get("unit", "ECONOMY UNDER EACH NAME"), 60, y + 172, 18, "monoSB", MUT, q, track=1)
    q = eo(prog(t, D * .5, D * .5 + .5)); v = cnt(0, s["pct"], t, D * .5, D * .8); pw_ = twidth(f"{s['pct']:.0f}%", 200, "bebas")
    rrect(c, 60, 1220, W - 120, 340, 28, CARD2, q, stroke=2, scol=RED, sa=q)
    text(c, f"{v:.0f}%", 96, 1440, 200, "bebas", RED, q, glow=18); x2 = 96 + pw_ + 28
    _wo = s.get("of_line", "OF MI'S OVERS LAST YEAR"); text(c, _wo, x2, 1348, E.fit(_wo, W - 80 - x2, 38, "bebas", 0), "bebas", WHT, q); _by = s.get("by_line", "WERE BOWLED BY MEN"); text(c, _by, x2, 1392, E.fit(_by, W - 80 - x2, 38, "bebas", 0), "bebas", WHT, q); text(c, s.get("gone_word", "WHO ARE GONE"), x2, 1436, 38, "bebas", GOLD, q)
    text(c, s["gone_names"], 96, 1486, 22, "monoSB", MUT, q, track=1)
    text(c, s["arsh"], 96, 1530, 22, "monoSB", WHT, eo(prog(t, D * .75, D * .75 + .5)), track=1)


def sc_ap_myth(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 140, t)
    for i, m in enumerate(s["myths"]):
        y = 540 + i * 560; q = eo(prog(t, .3 + D * .38 * i, .9 + D * .38 * i)); st = eback(prog(t, D * .2 + D * .38 * i, D * .2 + .45 + D * .38 * i))
        rrect(c, 60, y, W - 120, 520, 30, CARD, q, stroke=2, scol=LINE, sa=q); text(c, "THE MYTH", 100, y + 62, 24, "monoSB", RED, q, track=3); text(c, m["claim"], 100, y + 130, E.fit(m["claim"], 480, 64, "bebas", 0), "bebas", WHT, q)
        c.save(); c.translate(W - 190, y + 66); c.rotate(-10); sz = .5 + .5 * clamp(st); sk = (255, 190, 70) if m.get("scol") == "amber" else GRN; stw = max(240, twidth(m.get("stamp", "BUSTED"), 46, "bebas", 2) + 36); rrect(c, -stw / 2 * sz, -36 * sz, stw * sz, 72 * sz, 10, N0, clamp(st) * .6, stroke=5, scol=sk, sa=clamp(st)); text(c, m.get("stamp", "BUSTED"), 0, 15 * sz, 46 * sz, "bebas", sk, clamp(st), "c", track=2); c.restore()
        if m["kind"] == "one":
            v = cnt(0, m["v"], t, .6 + D * .38 * i, 1.5 + D * .38 * i); text(c, f"{v:.1f}", 100, y + 330, 210, "bebas", GOLD, q, glow=16); text(c, m["label"], 100 + twidth(f"{m['v']:.1f}", 210, "bebas") + 30, y + 270, 40, "bebas", WHT, q); pill(c, 100 + twidth(f"{m['v']:.1f}", 210, "bebas") + 30, y + 300, m["rank"], (60, 90, 160), q, 24)
            text(c, m["foot"], 100, y + 470, 23, "monoSB", MUT, q, track=1)
        else:
            mx = max(r["v"] for r in m["rows"]) * 1.05
            for j, r in enumerate(m["rows"]):
                yy = y + 190 + j * 90; fv = r["v"] * eo(prog(t, .8 + D * .38 * i + .15 * j, 1.6 + D * .38 * i + .15 * j))
                text(c, r["n"], 100, yy + 42, 40, "bebas", WHT if (j or m.get("stamp") != "BUSTED") else RED, q); rrect(c, 330, yy, 480, 54, 14, (10, 36, 100), q); rrect(c, 330, yy, max(8, 480 * fv / mx), 54, 14, RED if (j == 0 and m.get("stamp") == "BUSTED") else (110, 170, 255), q); text(c, f"{fv:.1f}", 830, yy + 44, 56, "bebas", WHT, q)
                if r.get("lg"): c.drawRect(skia.Rect.MakeXYWH(330 + 480 * r["lg"] / mx - 2, yy - 6, 4, 66), paint(WHT, q))
            text(c, m["foot"], 100, y + 480, E.fit(m["foot"], 880, 21, "monoSB", 1), "monoSB", MUT, q, track=1)


def stampcard(c, x, y, w, h, a, hot=False):
    rrect(c, x, y, w, h, 26, CARD2, a, stroke=3, scol=GOLD if hot else LINE, sa=a); dashed(c, x + 10, y + 10, w - 20, h - 20, 18, (255, 255, 255), .2 * a, 2, 7, 6)


def sc_ap_core(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 130, t)
    rows = s["rows"]; n = len(rows); ch = 360 if n == 3 else 440; gap = 24; y0 = 520
    for i, d in enumerate(rows):
        q = eback(prog(t, .35 + D * .22 * i, .95 + D * .22 * i)); qa = clamp(q); y = y0 + i * (ch + gap) + (1 - qa) * 60
        stampcard(c, 60, y, W - 120, ch, qa, hot=d.get("hot", False))
        text(c, d["tag"], 100, y + 66, 24, "monoSB", GOLD, qa, track=2)
        text(c, d["head"], 100, y + 170, E.fit(d["head"], W - 200, 84, "bebas", 0), "bebas", WHT, qa)
        for k, l in enumerate(d["sub"]): text(c, l, 100, y + 232 + k * 44, E.fit(l, W - 200, 28, "monoSB", 1), "monoSB", MUT, qa, track=1)


def sc_ap_cards(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 130, t); cards = s["cards"]; n = len(cards); ch = 370 if n == 3 else 470; gap = 24; y0 = 520
    for i, d in enumerate(cards):
        q = eback(prog(t, .35 + D * .22 * i, .95 + D * .22 * i)); qa = clamp(q); y = y0 + i * (ch + gap) + (1 - qa) * 60
        stampcard(c, 60, y, W - 120, ch, qa, hot=i == 0)
        c.drawCircle(120, y + 60, 38, paint(GOLD, qa)); text(c, str(i + 1), 120, y + 82, 58, "bebas", N0, qa, "c")
        px = 130; pw = 330
        c.drawCircle(px + pw / 2 + 28, y + ch * .52, 150, paint((20, 58, 150), qa))
        if d.get("img"): cut(c, d["img"], px + pw / 2 + 28, y + ch - 20, ch * (.96 if d.get("full") else .86) * d.get("sc", 1), qa, maxw=320)
        else: text(c, d["ini"], px + pw / 2 + 28, y + ch * .52 + 56, 150, "bebas", (120, 170, 255), qa, "c")
        tx = 500; text(c, d["name"], tx, y + 92, E.fit(d["name"], 480, 84, "bebas", 0), "bebas", WHT, qa); text(c, d["tag"], tx, y + 128, 21, "monoSB", GOLD, qa, track=1)
        pr_ = prog(t, .7 + D * .22 * i, 1.9 + D * .22 * i); v = d["v"] * eo(pr_) if isinstance(d["v"], (int, float)) else None
        if v is not None and pr_ < 1: rrect(c, tx, y + (262 if n == 3 else 312), 380 * pr_, 5, 2.5, GOLD, qa * .85)
        if v is not None: text(c, f"{v:.{d.get('dec', 2)}f}", tx, y + (250 if n == 3 else 300), 120 if n == 3 else 140, "bebas", GOLD, qa, glow=12)
        else: text(c, d["v"], tx, y + (250 if n == 3 else 300), 120 if n == 3 else 140, "bebas", GOLD, qa)
        text(c, d["vl"], tx, y + (282 if n == 3 else 340), E.fit(d["vl"], 500, 22, "monoSB", 1), "monoSB", MUT, qa, track=1)
        pill(c, tx, y + (298 if n == 3 else 372), d["price"], (60, 90, 160), qa, 20 if n == 3 else 22)
        if d.get("note"): text(c, d["note"], tx, y + (360 if n == 3 else 452), E.fit(d["note"], 500, 20, "monoSB", 1), "monoSB", WHT, qa, track=1)
    if s.get("foot"): text(c, s["foot"], 60, 1712, 19, "monoSB", MUT, eo(prog(t, D * .7, D * .7 + .5)), track=1)


def sc_ap_split(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 138, t); P = s["purse"]; bw = W - 120
    for i, sc in enumerate(s["scenarios"]):
        y = 560 + i * 360; q = eo(prog(t, .35 + D * .25 * i, .9 + D * .25 * i)); text(c, sc["name"], 60, y, 50, "bebas", GOLD, q, track=2); text(c, sc["sub"], 60 + twidth(sc["name"], 50, "bebas", 2) + 24, y - 4, 20, "monoSB", MUT, q, track=1)
        rrect(c, 60, y + 24, bw, 112, 18, (8, 30, 92), q, stroke=2, scol=LINE, sa=q); x = 60; gr = eo(prog(t, .6 + D * .25 * i, 1.6 + D * .25 * i))
        for k, sg in enumerate(sc["seg"]):
            wv = bw * sg["cr"] / P * gr; col = sg.get("col", (110, 170, 255))
            rrect(c, x + 3, y + 30, max(2, wv - 6), 100, 12, col, q);
            if wv > 100: text(c, sg["l"], x + wv / 2, y + 74, E.fit(sg["l"], wv - 14, 34, "bebas", 0), "bebas", N0 if col != (110, 170, 255) else N0, q, "c"); text(c, f"{sg['cr']:g}", x + wv / 2, y + 112, 28, "monoSB", N0, q, "c")
            x += wv
        left = P - sum(sg["cr"] for sg in sc["seg"]); text(c, f"₹{left:.2f} CR LEFT FOR {sc['slots']} PLACES", 60, y + 176, 28, "monoSB", WHT, q, track=1)
        if sc.get("flag"): pill(c, W - 60, y + 152, sc["flag"], RED, q, 20, align="r")
    text(c, s["foot"], 60, 1700, 19, "monoSB", MUT, eo(prog(t, D * .7, D * .7 + .5)), track=1)


def sc_ap_sets(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.07); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 140, t); sets = s["sets"]; N = 39
    tx0 = 70; tw = W - 140; ty = 640
    for k in range(1, N + 1): c.drawRect(skia.Rect.MakeXYWH(tx0 + tw * (k - 1) / (N - 1) - 1.5, ty, 3, 34), paint(LINE, .8))
    cur = clamp(t / max(D * .86, .1)); head = 1 + (N - 1) * cur; hx = tx0 + tw * (head - 1) / (N - 1)
    c.drawRect(skia.Rect.MakeXYWH(tx0, ty + 14, hx - tx0, 6), paint(GOLD, .9)); c.drawCircle(hx, ty + 17, 15, paint(WHT)); c.drawCircle(hx, ty + 17, 30, paint(GOLD, .3))
    text(c, f"SET {int(head)}", hx, ty - 24, 34, "bebas", WHT, 1, "c" if 120 < hx < W - 120 else ("l" if hx <= 120 else "r"), track=2)
    for i, st in enumerate(sets):
        x = tx0 + tw * (st["n"] - 1) / (N - 1); hit = head >= st["n"] - .02; qa = eback(prog(t, (st["n"] - 1) / (N - 1) * D * .86 - .1, (st["n"] - 1) / (N - 1) * D * .86 + .4)) if hit else 0
        c.drawCircle(x, ty + 17, 12, paint(GOLD if hit else LINE, 1))
        y = 760 + i * 150; yy = y
        rrect(c, 60, yy, W - 120, 128, 22, CARD2 if hit else CARD, clamp(.35 + qa * .65), stroke=2, scol=GOLD if hit else LINE, sa=clamp(.5 + qa))
        text(c, f"SET {st['n']}", 92, yy + 66, 64, "bebas", GOLD, clamp(.4 + qa)); text(c, st["label"], 92, yy + 104, E.fit(st["label"], 270, 20, "monoSB", 1), "monoSB", MUT, clamp(.4 + qa), track=1)
        text(c, st["who"], 380, yy + 82, E.fit(st["who"], 610, 58, "bebas", 0), "bebas", WHT, clamp(.35 + qa))
    text(c, s["foot"], 60, 1700, 19, "monoSB", MUT, eo(prog(t, D * .7, D * .7 + .5)), track=1)


def sc_ap_wild(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); qa = eo(prog(t, 0, .4))
    text(c, "THE WILD CARD", 60, 330, 66, "bebas", GOLD, qa, track=4)
    rv = prog(t, D * .12, D * .12 + .6); cx, cy, R = W / 2, 790, 340
    c.drawCircle(cx, cy, R + 14, paint(GOLD, .9 * qa)); c.drawCircle(cx, cy, R, paint((16, 54, 140), qa))
    if rv < 1:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 400, W, 800))
        cut(c, s["img"], cx, cy + R * .95, R * 1.9 * s.get("sc", 1), qa * .0)
        c.restore(); text(c, "?", cx, cy + 120, 420, "bebas", (90, 140, 230), qa * (1 - rv), "c")
    qb = eback(rv); cut(c, s["img"], cx, cy + R * .95, R * 1.9 * s.get("sc", 1) * (.88 + .12 * clamp(qb)), clamp(rv))
    text(c, s["name"], W / 2, 1230, 120, "bebas", WHT, eo(prog(t, D * .2, D * .2 + .4)), "c", track=2)
    chips = s["chips"]; wtot = sum(twidth(x, 24, "monoSB", 1) + 54 for x in chips) + 14 * (len(chips) - 1); x = (W - wtot) / 2
    for i, ch in enumerate(chips): x += pill(c, x, 1290, ch, (60, 90, 160), eo(prog(t, D * .28 + .1 * i, D * .28 + .5 + .1 * i)), 24) + 14
    qq = eo(prog(t, D * .5, D * .5 + .5)); text(c, "WHO NEEDS HIM MORE?", W / 2, 1450, E.fit("WHO NEEDS HIM MORE?", 940, 92, "bebas", 2), "bebas", GOLD, qq, "c", track=2)
    for i, p in enumerate(s["purses"]):
        q = eback(prog(t, D * .58 + .12 * i, D * .58 + .6 + .12 * i)); w_ = 225; x = 60 + i * (w_ + 20); hot = p.get("me")
        rrect(c, x, 1500, w_, 150, 20, CARD2, clamp(q), stroke=3 if hot else 2, scol=GOLD if hot else LINE, sa=clamp(q)); text(c, p["t"], x + w_ / 2, 1550, 38, "bebas", GOLD if hot else MUT, clamp(q), "c", track=2)
        pv = p['cr'] * eo(prog(t, D * .6 + .12 * i, D * .6 + 1.2 + .12 * i)); ptx = f"₹{pv:.2f}" if pv < p['cr'] - .004 else f"₹{p['cr']:g}"
        text(c, ptx, x + w_ / 2, 1618, E.fit(f"₹{p['cr']:g}", w_ - 24, 62, "bebas", 0), "bebas", WHT, clamp(q), "c")
    text(c, s["foot"], 60, 1700, 19, "monoSB", MUT, eo(prog(t, D * .75, D * .75 + .5)), track=1)


def sc_ap_verdict(c, g, t, D, s):
    W = g.W; bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.2); hdr(c, g, t, s); title(c, s["lines"], 60, 420, 170, t)
    for i, it in enumerate(s["items"]):
        y = 700 + i * 220; q = eo(prog(t, .5 + D * .17 * i, 1.0 + D * .17 * i)); tk = eback(prog(t, .9 + D * .17 * i, 1.4 + D * .17 * i))
        rrect(c, 60, y, W - 120, 190, 26, CARD2, q, stroke=2, scol=LINE, sa=q)
        c.drawCircle(150, y + 95, 48, paint(GRN if it.get("ok", True) else (60, 90, 160), clamp(tk)))
        pth = skia.Path()
        if it.get("ok", True): pth.moveTo(126, y + 96); pth.lineTo(144, y + 118); pth.lineTo(176, y + 72); c.drawPath(pth, paint(N0, clamp(tk), stroke=11))
        else: text(c, "?", 150, y + 128, 90, "bebas", WHT, clamp(tk), "c")
        text(c, it["t"], 240, y + 90, E.fit(it["t"], 740, 82, "bebas", 0), "bebas", WHT, q); text(c, it["s"], 240, y + 140, 26, "monoSB", GOLD if it.get("ok", True) else MUT, q, track=1)
    text(c, s["ask"], W / 2, 1620, E.fit(s["ask"], 900, 72, "bebas", 0), "bebas", GOLD, eo(prog(t, D * .75, D * .75 + .5)), "c", track=2)


# ------------------------------------------------------------------------------------------------ city look (look: "v2")
def _acc(s): return AL.TH.get(s.get("team"), {}).get("acc") or GOLD


def v2_purse(c, g, t, D, s):
    W = g.W; acc = _acc(s); bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.17); hdr(c, g, t, s)
    text(c, s.get("kicker", "THE PURSE"), 60, 330, 62, "bebas", acc, eo(prog(t, 0, .4)), track=3)
    v = cnt(s["from"], s["to"], t, D * .22, D * .5); chars = f"{v:.2f}"; q = eo(prog(t, 0, .4))
    cw, chh, dw, gp = 150, 250, 56, 12; tot = 72 + sum(dw if ch == "." else cw for ch in chars) + gp * len(chars); x = (W - tot) / 2; y = 400
    text(c, "₹", x, y + 200, 120, "bebas", acc, q); x += 72
    for ch in chars:
        if ch == ".": text(c, ".", x + dw / 2, y + 220, 200, "bebas", acc, q, "c"); x += dw + gp; continue
        rrect(c, x, y, cw, chh, 14, (16, 10, 6), .92 * q, stroke=2, scol=(255, 255, 255), sa=.18 * q)
        text(c, ch, x + cw / 2, y + 205, 230, "bebas", acc, q, "c", glow=14); c.drawRect(skia.Rect.MakeXYWH(x, y + chh / 2 - 2, cw, 4), paint((0, 0, 0), .8 * q)); x += cw + gp
    text(c, s.get("sub", "CRORE LEFT"), W / 2, 720, E.fit(s.get("sub", "CRORE LEFT"), W - 140, 44, "bebas", 6), "bebas", (255, 255, 255), eo(prog(t, .3, .7)) * .8, "c", track=6)
    ch0 = s.get("chips") or []; opn, ovs = (int(ch0[0][0]), int(ch0[1][0])) if len(ch0) > 1 else s.get("paddles", (7, 3)); pw, ph, pg = 100, 130, 18; x0 = (W - (opn * pw + (opn - 1) * pg)) / 2
    for i in range(opn):
        qq = eback(prog(t, D * .5 + .12 * i, D * .5 + .55 + .12 * i)); xx = x0 + i * (pw + pg); ov = i < ovs
        _paddle(c, xx, 800, pw, ph, (255, 255, 255) if ov else acc, clamp(qq))
        if ov: _plane(c, xx + pw / 2, 800 + ph / 2, 30, (40, 30, 30), clamp(qq))
    ch = s.get("chips", [])
    if ch: text(c, "  ·  ".join(f"{a_} {b_}" for a_, b_ in ch), W / 2, 1010, 26, "monoSB", (255, 255, 255), eo(prog(t, D * .6, D * .6 + .5)) * .85, "c", track=3)
    title(c, s.get("lines", []), 60, 1180, 120, t, t0=D * .55)


def v2_slots(c, g, t, D, s):
    W = g.W; acc = _acc(s); bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.08); hdr(c, g, t, s); ret = s["retained"]; n = len(ret); opn = s["open"]; ovs = s["overseas_open"]
    qn = min(n, max(0, int(cnt(0, n, t, .3, D * .55)))); q = eo(prog(t, 0, .35))
    text(c, str(opn), 60, 400, 190, "bebas", acc, q, glow=18); text(c, "PLACES TO FILL", 60 + twidth(str(opn), 190, "bebas") + 26, 400, 70, "bebas", WHT, q, track=2)
    text(c, f"{qn} KEPT · {ovs} OPEN FOR OVERSEAS", 62, 458, 26, "monoSB", MUT, q, track=2)
    cols = 5; cw = 180; gap = 12; x0 = (W - (cols * cw + (cols - 1) * gap)) / 2; y0 = 500; ch = 196; rg = 40
    for i in range(n + opn):
        r, k = divmod(i, cols); x = x0 + k * (cw + gap); y = y0 + r * (ch + rg)
        if i < n:
            q = eback(prog(t, .3 + (D * .5 / n) * i, .65 + (D * .5 / n) * i)); p = ret[i]; ov = p.get("o"); qa = clamp(q)
            c.save(); c.translate(x + cw / 2, y + ch / 2); sc = .7 + .3 * q; c.scale(sc, sc); c.translate(-cw / 2, -ch / 2)
            _paddle(c, 0, 0, cw, ch, (255, 255, 255) if ov else (255, 255, 255), qa * .13)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, 0, cw, ch), 16, 16), paint(acc if ov else (255, 255, 255), qa * .75, stroke=2))
            c.drawCircle(cw / 2, 70, 52, paint((10, 6, 6), qa * .5))
            if p.get("img"):
                im = _img(p["img"]); R_ = 52; k_ = (R_ * 2.1) / im.width(); hh = im.height() * k_; c.save(); c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(cw / 2 - R_, 70 - R_, 2 * R_, 2 * R_)), doAntiAlias=True)
                c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, im.width(), im.height()), skia.Rect.MakeXYWH(cw / 2 - R_ * 1.05, 70 - R_ - 2, R_ * 2.1, hh), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), qa)); c.restore()
            else: text(c, p["i"], cw / 2, 88, 48, "bebas", WHT, qa, "c")
            text(c, p["n"], cw / 2, 150, E.fit(p["n"], cw - 22, 28, "interB", 0), "interB", WHT, qa, "c"); text(c, p["r"], cw / 2, 178, 16, "monoSB", acc if ov else MUT, qa, "c", track=1)
            if ov: _plane(c, cw - 22, 20, 11, acc, qa)
            c.restore()
        else:
            j = i - n; q = eo(prog(t, D * .58 + .07 * j, D * .58 + .5 + .07 * j)); pulse = .5 + .5 * math.sin(t * 4 + j); ovl = j < ovs
            _paddle(c, x, y, cw, ch, acc if ovl else (255, 255, 255), (.55 + .3 * pulse) * q, stroke=3)
            if ovl: _plane(c, x + cw / 2, y + ch / 2, 34, acc, q * (.7 + .3 * pulse))
            else: text(c, "+", x + cw / 2, y + ch / 2 + 30, 90, "bebas", (255, 255, 255), .4 * q, "c")
    text(c, "PLANE = OVERSEAS PLAYER", 60, y0 + 5 * (ch + rg) + 10, 22, "monoSB", MUT, eo(prog(t, D * .6, D * .6 + .5)), track=2)


def _arch_path(x, y, w, h):
    p = skia.Path(); r = w / 2; p.moveTo(x, y + h); p.lineTo(x, y + r); p.arcTo(skia.Rect.MakeXYWH(x, y, w, w), 180, 180, False); p.lineTo(x + w, y + h); p.close(); return p


def v2_cards(c, g, t, D, s):
    W = g.W; acc = _acc(s); bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.06); hdr(c, g, t, s); title(c, s["lines"], 60, 350, 130, t); cards = s["cards"]; n = len(cards); ch = 370 if n == 3 else 470; gap = 24; y0 = 520
    for i, d in enumerate(cards):
        q = eback(prog(t, .35 + D * .22 * i, .95 + D * .22 * i)); qa = clamp(q); y = y0 + i * (ch + gap) + (1 - qa) * 60
        rrect(c, 60, y, W - 120, ch, 26, (10, 6, 6), .62 * qa, stroke=3 if i == 0 else 2, scol=acc if i == 0 else (255, 255, 255), sa=qa * (1 if i == 0 else .3))
        aw = 250; ah = ch - 60; ax = 96; ay = y + 30; pa = _arch_path(ax, ay, aw, ah)
        c.drawPath(pa, paint((255, 255, 255), .12 * qa)); c.save(); c.clipPath(pa, doAntiAlias=True)
        if d.get("img"): cut(c, d["img"], ax + aw / 2, ay + ah, ah * .9 * d.get("sc", 1), qa, maxw=aw * .98)
        else: text(c, d["ini"], ax + aw / 2, ay + ah * .6, 140, "bebas", (255, 255, 255), qa * .8, "c")
        c.restore(); c.drawPath(pa, paint(acc, qa, stroke=5))
        c.drawCircle(ax + 8, ay + 26, 34, paint(acc, qa)); text(c, str(i + 1), ax + 8, ay + 46, 52, "bebas", (26, 12, 6), qa, "c")
        tx = 400; text(c, d["name"], tx, y + 92, E.fit(d["name"], 560, 84, "bebas", 0), "bebas", WHT, qa); text(c, d["tag"], tx, y + 128, 21, "monoSB", acc, qa, track=1)
        pr_ = prog(t, .7 + D * .22 * i, 1.9 + D * .22 * i); v = d["v"] * eo(pr_) if isinstance(d["v"], (int, float)) else None
        if v is not None and pr_ < 1: rrect(c, tx, y + (262 if n == 3 else 312), 380 * pr_, 5, 2.5, acc, qa * .85)
        if v is not None: text(c, f"{v:.{d.get('dec', 2)}f}", tx, y + (250 if n == 3 else 300), 120 if n == 3 else 140, "bebas", acc, qa, glow=12)
        else: text(c, d["v"], tx, y + (250 if n == 3 else 300), 120 if n == 3 else 140, "bebas", acc, qa)
        text(c, d["vl"], tx, y + (282 if n == 3 else 340), E.fit(d["vl"], 580, 22, "monoSB", 1), "monoSB", MUT, qa, track=1)
        pill(c, tx, y + (298 if n == 3 else 372), d["price"], (255, 255, 255), qa, 20 if n == 3 else 22, fg=(26, 12, 6))
        if d.get("note"): text(c, d["note"], tx, y + (360 if n == 3 else 452), E.fit(d["note"], 580, 20, "monoSB", 1), "monoSB", WHT, qa, track=1)
    if s.get("foot"): text(c, s["foot"], 60, 1712, 19, "monoSB", MUT, eo(prog(t, D * .7, D * .7 + .5)), track=1)


def v2_verdict(c, g, t, D, s):
    W = g.W; acc = _acc(s); bg(c, g, t, kind=s.get('backdrop'), team=s.get('team'), a=.2); hdr(c, g, t, s); title(c, s["lines"], 60, 420, 170, t)
    for i, it in enumerate(s["items"]):
        y = 640 + i * 220; q = eo(prog(t, .5 + D * .17 * i, 1.0 + D * .17 * i)); tk = eback(prog(t, .9 + D * .17 * i, 1.4 + D * .17 * i))
        rrect(c, 60, y, W - 120, 190, 22, (255, 250, 240), .96 * q)
        p = paint((60, 40, 20), .35 * q, stroke=3); p.setPathEffect(skia.DashPathEffect.Make([10, 9], 0)); c.drawLine(250, y + 14, 250, y + 176, p)
        text(c, f"0{i + 1}", 155, y + 122, 100, "bebas", acc if _acc(s) != GOLD else (194, 65, 12), q, "c")
        if tk > 0: c.drawCircle(W - 120, y + 95, 38 * clamp(tk), paint(GRN, clamp(tk)))
        if tk > 0 and it.get("ok", True):
            pth = skia.Path(); pth.moveTo(W - 140, y + 96); pth.lineTo(W - 126, y + 114); pth.lineTo(W - 100, y + 76); c.drawPath(pth, paint((255, 255, 255), clamp(tk), stroke=9))
        text(c, it["t"], 285, y + 92, E.fit(it["t"], 570, 80, "bebas", 0), "bebas", (26, 12, 6), q); text(c, it["s"], 285, y + 140, 24, "monoSB", (110, 80, 50), q, track=1)
    text(c, s["ask"], W / 2, 1480, E.fit(s["ask"], 900, 72, "bebas", 0), "bebas", acc, eo(prog(t, D * .75, D * .75 + .5)), "c", track=2)


def install(engine, looks):
    global E, LK
    E = engine; LK = looks
    E.SCENES.update({"ap_purse": sc_ap_purse, "ap_slots": sc_ap_slots, "ap_phase": sc_ap_phase, "ap_who": sc_ap_who, "ap_myth": sc_ap_myth, "ap_cards": sc_ap_cards, "ap_core": sc_ap_core, "ap_split": sc_ap_split, "ap_sets": sc_ap_sets, "ap_wild": sc_ap_wild, "ap_verdict": sc_ap_verdict})
    _V2FN = {"ap_purse": v2_purse, "ap_slots": v2_slots, "ap_cards": v2_cards, "ap_verdict": v2_verdict}
    def _wrap(name, fn):
        def w(c, g, t, D, s):
            if s.get("look") != "v2": return fn(c, g, t, D, s)
            V2["on"] = True
            try: return _V2FN.get(name, fn)(c, g, t, D, s)
            finally: V2["on"] = False
        return w
    for _k in list(E.SCENES):
        if _k.startswith("ap_"): E.SCENES[_k] = _wrap(_k, E.SCENES[_k])
    E.NO_CAPTION |= set(E.SCENES) & {k for k in E.SCENES if k.startswith("ap_")}
