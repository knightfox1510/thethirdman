"""Per-franchise backdrops for the auction-preview look: landmark silhouettes + a colour theme per team (sky, glow, tower tints).
LSG Rumi Darwaza + Bara Imambara | KKR Howrah Bridge + Victoria Memorial | SRH Charminar | DC India Gate + Qutub Minar | CSK Ripon Building + Marina lighthouse
PBKS Golden Temple | GT Sidi Saiyyed jali + Atal Bridge | RR Hawa Mahal + Amer fort | RCB Vidhana Soudha. MI keeps the Gateway + Sea Link (auction_scenes.scenery)."""
import math, random
import skia


def P(col, a, stroke=None, blur=None):
    p = skia.Paint(AntiAlias=True); p.setColor(skia.ColorSetARGB(int(255 * max(0, min(1, a))), *col))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def R(c, x, y, w, h, p): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)


def _arch(p, x, base, w, h):
    p.moveTo(x - w / 2, base); p.lineTo(x - w / 2, base - h + w / 2); p.arcTo(skia.Rect.MakeXYWH(x - w / 2, base - h, w, w), 180, 180, False); p.lineTo(x + w / 2, base); p.close()


def _dome(c, x, y, r, p, spire=True):
    pa = skia.Path(); pa.moveTo(x - r, y); pa.cubicTo(x - r, y - r * 1.5, x + r, y - r * 1.5, x + r, y); pa.close(); c.drawPath(pa, p)
    if spire: R(c, x - 2, y - r * 1.55 - r * .5, 4, r * .55, p); c.drawCircle(x, y - r * 1.55 - r * .5, 4, p)


def _lit(c, x, y, w, h, rng, col, a, n=0.28, step=(18, 24)):
    for wy in range(int(y), int(y + h - 8), step[1]):
        for wx in range(int(x), int(x + w - 8), step[0]):
            if rng.random() < n: R(c, wx, wy, 6, 10, P(col, a))


def lucknow(c, W, base, t, col, a, rng, glow):
    p = P(col, a); path = skia.Path(); path.setFillType(skia.PathFillType.kEvenOdd); x = 330; w, h = 330, 330
    path.addRect(skia.Rect.MakeXYWH(x - w / 2, base - h, w, h)); _arch(path, x, base, 120, 210)
    for dx in (-118, 118): _arch(path, x + dx, base, 44, 120); _arch(path, x + dx, base - 150, 40, 70)
    for k in (-1, 0, 1): _arch(path, x + k * 80, base - 250, 34, 54)
    c.drawPath(path, p)
    for dx in (-w / 2 + 14, w / 2 - 14):   # octagonal turrets with chhatri domes
        R(c, x + dx - 22, base - h - 90, 44, 90, p); _dome(c, x + dx, base - h - 90, 28, p)
    R(c, x - w / 2 - 10, base - h - 14, w + 20, 16, p); R(c, x - 12, base - h - 70, 24, 70, p); _dome(c, x, base - h - 70, 34, p)
    ex = 760   # Bara Imambara: long hall, nine arches, five domes, two flank towers
    hp = skia.Path(); hp.setFillType(skia.PathFillType.kEvenOdd); hp.addRect(skia.Rect.MakeXYWH(ex - 330, base - 200, 660, 200))
    for k in range(9): _arch(hp, ex - 280 + k * 70, base, 38, 110)
    c.drawPath(hp, p)
    for k, dx in enumerate((-260, -130, 0, 130, 260)): R(c, ex + dx - 36, base - 250, 72, 52, p); _dome(c, ex + dx, base - 250, 36 if k == 2 else 28, p)
    for dx in (-346, 346): R(c, ex + dx - 18, base - 330, 36, 330, p); _dome(c, ex + dx, base - 330, 24, p)
    _lit(c, x - w / 2 + 12, base - h + 20, 40, h - 30, rng, glow, .0)
    for dx in (-52, 0, 52): _glow_dot(c, x + dx, base - 120, glow, .55 + .25 * math.sin(t * 2 + dx))


def _glow_dot(c, x, y, col, a): c.drawCircle(x, y, 22, P(col, a * .22, blur=14)); c.drawCircle(x, y, 5, P(col, a))


def kolkata(c, W, base, t, col, a, rng, glow):
    p = P(col, a); lp = P(col, a, stroke=7)
    # Howrah Bridge: two cantilever towers, suspended deck, lattice
    tx = [560, 960]; top = base - 470
    for x in tx:
        tp = skia.Path(); tp.moveTo(x - 60, base); tp.lineTo(x - 22, top); tp.lineTo(x + 22, top); tp.lineTo(x + 60, base); tp.close(); c.drawPath(tp, P(col, a * .9))
        R(c, x - 36, top - 24, 72, 24, p)
    ch = skia.Path(); ch.moveTo(300, base - 110); ch.quadTo(tx[0] - 20, top + 20, tx[0], top); ch.quadTo((tx[0] + tx[1]) / 2, top + 150, tx[1], top); ch.quadTo(tx[1] + 120, top + 40, W + 60, base - 110); c.drawPath(ch, lp)
    for x in range(330, int(W) + 40, 34):
        yt = top + 40 + 90 * abs(math.sin((x - 300) / 330)) * .6 + 40; c.drawLine(x, base - 100, x, min(base - 100, yt) + 6, P(col, a * .7, stroke=3))
    R(c, 300, base - 106, W, 12, p); R(c, 300, base - 96, W, 4, P(glow, a * .35))
    for x in range(310, int(W), 30): _glow(c, x, base - 112, glow, .5 + .3 * math.sin(t * 2.4 + x))
    # Victoria Memorial
    vx = 190; R(c, vx - 150, base - 150, 300, 150, p); R(c, vx - 40, base - 250, 80, 100, p); _dome(c, vx, base - 250, 56, p)
    for dx in (-120, 120): _dome(c, vx + dx, base - 150, 24, p, False)
    for dx in (-90, -60, 60, 90): _dome(c, vx + dx, base - 150, 15, p, False)


def _glow(c, x, y, col, a): c.drawCircle(x, y, 9, P(col, a * .25, blur=6)); c.drawCircle(x, y, 2.6, P(col, a))


def hyderabad(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 540; w = 380; h = 250; pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd)
    pa.addRect(skia.Rect.MakeXYWH(x - w / 2, base - h, w, h)); _arch(pa, x, base, 130, 190)
    for dx in (-140, 140): _arch(pa, x + dx, base, 56, 120)
    for k in range(5): _arch(pa, x - 120 + k * 60, base - 195, 28, 44)
    c.drawPath(pa, p); R(c, x - w / 2 - 6, base - h - 12, w + 12, 14, p)
    for dx in (-w / 2 + 10, w / 2 - 10):   # four minarets with two balconies each
        R(c, x + dx - 17, base - h - 190, 34, 190, p)
        for by in (base - h - 40, base - h - 100): R(c, x + dx - 26, by, 52, 9, p)
        _dome(c, x + dx, base - h - 190, 26, p)
    for dx in (-w / 2 + 100, w / 2 - 100): R(c, x + dx - 14, base - h - 40, 28, 40, p); _dome(c, x + dx, base - h - 40, 18, p)
    for dx in (-60, 0, 60): _glow_dot(c, x + dx, base - 70, glow, .5 + .3 * math.sin(t * 2.1 + dx))
    for k in range(12): R(c, 40 + k * 90 + (k % 3) * 8, base - 60 - (k % 4) * 20, 60, 60 + (k % 4) * 20, P(col, a * .8))


def delhi(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 300; pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd)
    pa.addRect(skia.Rect.MakeXYWH(x - 190, base - 70, 380, 70)); pa.addRect(skia.Rect.MakeXYWH(x - 150, base - 190, 300, 120)); pa.addRect(skia.Rect.MakeXYWH(x - 110, base - 290, 220, 100)); _arch(pa, x, base - 70, 130, 230)
    c.drawPath(pa, p); R(c, x - 118, base - 306, 236, 16, p)
    for dx in (-70, 70): R(c, x + dx - 22, base - 330, 44, 24, p)
    c.drawCircle(x, base - 240, 5, P(glow, a * .0))
    qx = 790   # Qutub Minar
    for k in range(5):
        bw = 84 - k * 11; R(c, qx - bw / 2, base - (k + 1) * 108, bw, 108, p); R(c, qx - bw / 2 - 7, base - (k + 1) * 108, bw + 14, 10, p)
    R(c, qx - 34, base - 560, 68, 14, p); _dome(c, qx, base - 560, 22, p, False)
    fx = 960
    for k in range(7): R(c, fx - 30 + k * 18, base - 140 - (k % 2) * 16, 14, 160, P(col, a * .85))
    R(c, 520, base - 60, 560, 60, P(col, a * .9))
    for dx in range(560, 1060, 50): R(c, dx, base - 74, 22, 16, P(col, a * .9))
    for dx in (-30, 0, 30): _glow_dot(c, x + dx, base - 250, glow, .35)


def chennai(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 300   # Ripon Building: long white block, central clock tower
    R(c, x - 230, base - 140, 460, 140, p); R(c, x - 50, base - 330, 100, 190, p); R(c, x - 36, base - 400, 72, 70, p); _dome(c, x, base - 400, 36, p)
    c.drawCircle(x, base - 300, 20, P((255, 255, 255), a * .0)); c.drawCircle(x, base - 300, 15, P(glow, a * .5))
    for dx in (-190, 190): R(c, x + dx - 24, base - 200, 48, 60, p); _dome(c, x + dx, base - 200, 24, p, False)
    pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd)
    for k in range(11): _arch(pa, x - 200 + k * 40, base, 24, 70)
    c.drawPath(pa, p)
    lx = 800   # lighthouse with stripes
    tp = skia.Path(); tp.moveTo(lx - 40, base); tp.lineTo(lx - 22, base - 520); tp.lineTo(lx + 22, base - 520); tp.lineTo(lx + 40, base); tp.close(); c.drawPath(tp, p)
    for k in range(3): R(c, lx - 40 + k * 4, base - 120 - k * 150, 80 - k * 8, 22, P(glow, a * .25))
    R(c, lx - 40, base - 548, 80, 28, p); R(c, lx - 22, base - 604, 44, 56, p); _dome(c, lx, base - 604, 24, p)
    c.drawCircle(lx, base - 575, 12, P(glow, .95)); c.drawCircle(lx, base - 575, 60 + 18 * math.sin(t * 3), P(glow, .12, blur=26))
    for px in (560, 990):   # palms
        R(c, px - 4, base - 190, 8, 190, p)
        for k in range(7):
            ang = -170 + k * 28; r = 80; pp = skia.Path(); pp.moveTo(px, base - 190); pp.quadTo(px + r * .6 * math.cos(math.radians(ang)), base - 190 + r * .6 * math.sin(math.radians(ang)) - 30, px + r * math.cos(math.radians(ang)), base - 190 + r * math.sin(math.radians(ang)) + 22); c.drawPath(pp, P(col, a, stroke=7))


def punjab(c, W, base, t, col, a, rng, glow):
    p = P(col, a); gold = (250, 205, 110); x = 540; yy = base - 140
    R(c, 0, base - 28, W, 40, P((6, 18, 52), .0))   # water level handled below
    R(c, x - 150, yy - 60, 300, 60, p); R(c, x - 110, yy - 120, 220, 60, p)
    for dx in (-150, 150): R(c, x + dx - 20, yy - 130, 40, 70, p); _dome(c, x + dx, yy - 130, 22, p)
    for dx in (-80, 80): _dome(c, x + dx, yy - 120, 22, p, False)
    pa = skia.Path(); pa.moveTo(x - 90, yy - 120); pa.cubicTo(x - 100, yy - 330, x + 100, yy - 330, x + 90, yy - 120); pa.close(); c.drawPath(pa, P(gold, .9 * a + .05)); c.drawPath(pa, P(gold, .3, blur=24))
    R(c, x - 3, yy - 340, 6, 46, P(gold, .9)); c.drawCircle(x, yy - 346, 6, P(gold, .95))
    for dx in (-180, -120, 120, 180): R(c, x + dx - 3, yy - 170, 6, 110, p)
    R(c, x - 40, yy, 80, base - yy, P(col, a * .9))   # causeway
    for k in range(18): R(c, x - 330 + k * 40, yy - 70 + (k % 3) * 8, 26, 70, P(col, a * .8))
    for k in range(5):   # reflection shimmer
        wy = yy + 14 + k * 16; pw = skia.Path(); pw.moveTo(x - 260, wy)
        for xx in range(int(x - 260), int(x + 260), 20): pw.lineTo(xx, wy + 3 * math.sin(xx / 22 + t * 2 + k))
        c.drawPath(pw, P(gold, .18 - k * .02, stroke=3))


def gujarat(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 300; pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd)
    pa.addRect(skia.Rect.MakeXYWH(x - 190, base - 330, 380, 330)); _arch(pa, x, base - 40, 300, 280); c.drawPath(pa, p)
    c.drawCircle(x, base - 200, 118, P(col, a)); c.drawCircle(x, base - 200, 112, P(glow, .12))
    for k in range(10):   # jali: tree-of-life lattice
        ang = k * 36; c.drawLine(x, base - 90, x + 108 * math.cos(math.radians(ang)), base - 200 + 108 * math.sin(math.radians(ang)) * .9, P(col, a, stroke=5))
    c.drawCircle(x, base - 200, 40, P(col, a, stroke=5)); c.drawCircle(x, base - 200, 80, P(col, a, stroke=4))
    bx = 740   # Atal Bridge: arched footbridge, lit
    for k in range(5):
        ar = skia.Path(); ar.moveTo(bx - 180 + k * 120, base - 70); ar.quadTo(bx - 120 + k * 120, base - 190, bx - 60 + k * 120, base - 70); c.drawPath(ar, P(col, a, stroke=10))
    R(c, bx - 190, base - 80, 640, 14, p)
    for k in range(34): _glow(c, bx - 180 + k * 19, base - 86, glow, .55 + .35 * math.sin(t * 2.6 + k))
    for k in range(9): R(c, 60 + k * 120, base - 50 - (k % 3) * 18, 70, 50 + (k % 3) * 18, P(col, a * .8))


def jaipur(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 400   # Hawa Mahal
    fl = [(210, 70), (190, 72), (170, 70), (140, 72), (100, 74)]; y = base
    for k, (w, h) in enumerate(fl):
        y -= h; R(c, x - w / 2 - 14, y, w + 28, h - 6, p); R(c, x - w / 2 - 20, y + h - 8, w + 40, 8, p)
        for j in range(int(w // 34)):
            wx = x - w / 2 + 8 + j * 34; _dome(c, wx + 12, y + 10, 12, p, False); c.drawRect(skia.Rect.MakeXYWH(wx + 4, y + 18, 16, 28), P(glow, .22 + .12 * math.sin(t * 2 + j + k)))
    _dome(c, x, y, 40, p, False); _dome(c, x - 60, y + 30, 22, p, False); _dome(c, x + 60, y + 30, 22, p, False)
    pa = skia.Path(); pa.moveTo(560, base); pa.lineTo(760, base - 220); pa.lineTo(1100, base - 330); pa.lineTo(W + 20, base - 250); pa.lineTo(W + 20, base); pa.close(); c.drawPath(pa, P(col, a * .88))
    for k in range(20): R(c, 780 + k * 22, base - 330 - (k % 2) * 14 + k * 3 - 0, 12, 34, P(col, a * .88))
    for k in range(8): R(c, 600 + k * 70, base - 30, 40, 30, p)


def bengaluru(c, W, base, t, col, a, rng, glow):
    p = P(col, a); x = 540; w = 760; R(c, x - w / 2, base - 170, w, 170, p)
    pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd); pa.addRect(skia.Rect.MakeXYWH(x - 120, base - 250, 240, 250))
    for k in range(9): _arch(pa, x - 330 + k * 82, base - 30, 30, 90)
    c.drawPath(pa, p)
    for k in range(7): R(c, x - 105 + k * 35, base - 245, 14, 215, P(glow, .0)); R(c, x - 112 + k * 37, base - 250, 10, 220, p)
    R(c, x - 150, base - 280, 300, 36, p); R(c, x - 60, base - 380, 120, 110, p); R(c, x - 70, base - 392, 140, 16, p); _dome(c, x, base - 392, 52, p)
    for dx in (-w / 2 + 40, w / 2 - 40): R(c, x + dx - 36, base - 250, 72, 90, p); _dome(c, x + dx, base - 250, 28, p, False)
    for k in range(9): R(c, x - 200 + k * 50, base - 8 - (k % 3) * 0, 40, 8, p)
    for dx in range(-300, 301, 60): _glow_dot(c, x + dx, base - 60, glow, .22 + .2 * math.sin(t * 2 + dx))


LM = {"LSG": lucknow, "KKR": kolkata, "SRH": hyderabad, "DC": delhi, "CSK": chennai, "PBKS": punjab, "GT": gujarat, "RR": jaipur, "RCB": bengaluru}
# colour themes: night = (top, mid, horizon), dusk = same for the hook; tow/fr tint the distant and near buildings; glow = lamp and accent colour; acc = pill dot
TH = {
    "LSG": {"night": ((2, 14, 34), (6, 52, 92), (20, 140, 170)), "dusk": ((14, 40, 80), (40, 100, 140), (255, 160, 70)), "tow": (14, 60, 96), "fr": (6, 28, 52), "glow": (255, 170, 70), "acc": (255, 150, 50)},
    "KKR": {"night": ((14, 4, 34), (46, 18, 92), (110, 52, 160)), "dusk": ((30, 16, 70), (100, 50, 140), (255, 170, 90)), "tow": (44, 24, 96), "fr": (22, 10, 56), "glow": (255, 208, 110), "acc": (255, 205, 90)},
    "SRH": {"night": ((10, 6, 6), (52, 22, 8), (190, 80, 20)), "dusk": ((40, 18, 10), (130, 60, 20), (255, 150, 40)), "tow": (60, 28, 12), "fr": (26, 12, 6), "glow": (255, 160, 50), "acc": (255, 120, 20)},
    "DC": {"night": ((4, 8, 40), (20, 36, 120), (170, 40, 60)), "dusk": ((24, 26, 90), (110, 60, 130), (255, 120, 90)), "tow": (30, 40, 110), "fr": (12, 18, 66), "glow": (255, 190, 120), "acc": (230, 60, 70)},
    "CSK": {"night": ((8, 12, 34), (30, 56, 120), (230, 170, 30)), "dusk": ((30, 40, 90), (120, 100, 90), (255, 190, 50)), "tow": (40, 60, 110), "fr": (14, 24, 66), "glow": (255, 214, 60), "acc": (252, 205, 40)},
    "PBKS": {"night": ((26, 4, 10), (90, 14, 30), (200, 50, 50)), "dusk": ((60, 14, 40), (150, 40, 70), (255, 150, 80)), "tow": (80, 22, 40), "fr": (42, 10, 22), "glow": (250, 205, 110), "acc": (230, 50, 60)},
    "GT": {"night": ((2, 8, 28), (8, 30, 80), (40, 120, 160)), "dusk": ((16, 30, 80), (50, 80, 130), (255, 190, 100)), "tow": (14, 40, 90), "fr": (6, 20, 56), "glow": (255, 210, 130), "acc": (200, 160, 70)},
    "RR": {"night": ((24, 6, 40), (110, 30, 100), (230, 90, 150)), "dusk": ((60, 24, 90), (170, 70, 130), (255, 160, 130)), "tow": (110, 36, 100), "fr": (66, 20, 66), "glow": (255, 190, 170), "acc": (240, 110, 170)},
    "RCB": {"night": ((14, 4, 8), (60, 10, 20), (170, 30, 40)), "dusk": ((44, 12, 24), (130, 36, 50), (255, 150, 90)), "tow": (70, 16, 28), "fr": (32, 8, 14), "glow": (250, 200, 110), "acc": (225, 40, 50)},
}
