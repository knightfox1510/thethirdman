"""Scenes for the India vs Sri Lanka 1st ODI analysis: ind_worm (two innings' run lines over by over, wickets marked). Installed by looks.install (lab look)."""
import skia, gfx
from gfx import text, paint, prog, eo, eio, clamp
E = None; LK = None
BLUE = (40, 100, 200)


def sc_ind_worm(c, g, t, D, s):
    """s: a = [cum runs per over, 0..n] , b = same for the second innings; wa/wb = over numbers of wickets (float overs); labels [A, B]; ymax; ends [text, text]."""
    LK.header(c, g, t, D, s); l = LK.L(g); short = g.fmt == "short"
    x0, x1, y0, y1 = l["x0"] + 70, l["x1"] - 20, l["top"] + 20, l["bot"] - 70; ymax = s.get("ymax", 350); nmax = s.get("n", 50)
    a = eo(prog(t, 0, .4)); X = lambda o: x0 + (x1 - x0) * o / nmax; Y = lambda r: y1 - (y1 - y0) * r / ymax
    gp = paint((210, 208, 200), a); gp.setStrokeWidth(2)
    for r in range(0, ymax + 1, 100 if ymax > 200 else 50):
        c.drawLine(x0, Y(r), x1, Y(r), gp); text(c, str(r), x0 - 14, Y(r) + 8, 24, "monoSB", gfx.MUTED, a, "r")
    for o in range(0, nmax + 1, 10): text(c, str(o), X(o), y1 + 44, 24, "monoSB", gfx.MUTED, a, "c")
    text(c, "OVERS", x1, y1 + 80, 22, "monoSB", gfx.MUTED, a, "r", track=2)
    if s.get("target"):
        tp = paint(LK.RED, .7 * a, stroke=3); tp.setPathEffect(skia.DashPathEffect.Make([14, 12], 0)); c.drawLine(x0, Y(s["target"]), x1, Y(s["target"]), tp)
        text(c, s.get("target_label", "TARGET " + str(s["target"])), x0 + 12, Y(s["target"]) - 12, 24, "monoSB", LK.RED, a)
    cols = s.get("colors", [gfx.INK, LK.RED])
    for key, wk, col, lab in (("a", "wa", cols[0], s["labels"][0]), ("b", "wb", cols[1], s["labels"][1])):
        if not s.get(key): continue
        pts = s[key]; st = D * (.12 if key == "a" else .42); en = D * (.45 if key == "a" else .85); q = eio(prog(t, st, en)); n = len(pts) - 1
        upto = q * n; p = skia.Path(); p.moveTo(X(0), Y(0))
        for k in range(1, n + 1):
            if k <= upto: p.lineTo(X(k), Y(pts[k]))
            elif k - 1 < upto:
                f = upto - (k - 1); p.lineTo(X(k - 1 + f), Y(pts[k - 1] + (pts[k] - pts[k - 1]) * f))
        pp = paint(col, a, stroke=7); pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, pp)
        for wo in s.get(wk, []):
            if wo <= upto:
                k = int(wo); fr = wo - k; yv = pts[k] + ((pts[min(k + 1, n)] - pts[k]) * fr if k < n else 0)
                c.drawCircle(X(wo), Y(yv), 13, paint((255, 255, 255), a)); c.drawCircle(X(wo), Y(yv), 13, paint(col, a, stroke=5))
        if q > .98 and s.get("ends"):
            e = s["ends"][0 if key == "a" else 1]; text(c, e, X(n) - 10, Y(pts[n]) - 24 if key == "a" else Y(pts[n]) + 56, 54, "interB", col, eo(prog(t, en, en + .4)), "r", track=-1)
    for nx, ny, nt in s.get("notes", []):
        qn = eo(prog(t, D * .8, D * .8 + .5)); text(c, nt, X(nx), Y(ny), 30, "interB", gfx.INK, qn, "r", track=-1)
    ly = l["bot"] + 6 if not short else l["bot"] + 40
    for j, (cc, nm) in enumerate(((cols[0], s["labels"][0]), (cols[1], s["labels"][1]))):
        c.drawRect(skia.Rect.MakeXYWH(x0 + j * 400, ly - 24, 34, 12), paint(cc, a)); _flag(c, "IND" if j == 0 else "SL", x0 + 46 + j * 400, ly - 32, 42, a); text(c, nm, x0 + 100 + j * 400, ly - 8, 26, "inter", gfx.INK, a)
    text(c, "○ = WICKET", x1, ly - 8, 22, "monoSB", gfx.MUTED, a, "r")


def install(engine, looks):
    global E, LK
    E = engine; LK = looks
    E.SCENES.update({"ind_worm": sc_ind_worm}); _install_mt(engine)


# ---------------------------------------------------------------- match look: venue city on charts, team tints (B) and dark hero (A) with country landmarks
IND, SLN, GOLDC = (24, 92, 200), (20, 32, 84), (240, 180, 20)


def _poly(c, pts, col, a):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.drawPath(p, paint(col, a))


def _taj(c, cx, base, s, col, a):
    c.drawRect(skia.Rect.MakeLTRB(cx - 110 * s, base - 70 * s, cx + 110 * s, base), paint(col, a)); c.drawOval(skia.Rect.MakeLTRB(cx - 45 * s, base - 170 * s, cx + 45 * s, base - 60 * s), paint(col, a))
    _poly(c, [(cx - 6 * s, base - 170 * s), (cx + 6 * s, base - 170 * s), (cx, base - 205 * s)], col, a)
    for sg in (-1, 1):
        _poly(c, [(cx + sg * 70 * s, base - 70 * s), (cx + sg * 70 * s, base - 105 * s), (cx + sg * 54 * s, base - 120 * s), (cx + sg * 38 * s, base - 105 * s), (cx + sg * 38 * s, base - 70 * s)], col, a)
    for sx in (-150, 150):
        c.drawRect(skia.Rect.MakeLTRB(cx + sx * s - 9 * s, base - 150 * s, cx + sx * s + 9 * s, base), paint(col, a)); c.drawOval(skia.Rect.MakeLTRB(cx + sx * s - 12 * s, base - 166 * s, cx + sx * s + 12 * s, base - 142 * s), paint(col, a))


def _sigiriya(c, cx, base, s, col, a):
    _poly(c, [(cx - 210 * s, base), (cx - 150 * s, base - 80 * s), (cx - 120 * s, base - 165 * s), (cx - 70 * s, base - 185 * s), (cx + 80 * s, base - 185 * s), (cx + 120 * s, base - 160 * s), (cx + 150 * s, base - 80 * s), (cx + 210 * s, base)], col, a)
    c.drawRect(skia.Rect.MakeLTRB(cx - 50 * s, base - 205 * s, cx + 40 * s, base - 185 * s), paint(col, a))
    for k in range(-5, 6): c.drawOval(skia.Rect.MakeLTRB(cx + k * 40 * s - 22 * s, base - 26 * s, cx + k * 40 * s + 22 * s, base + 12 * s), paint(col, a))


def _vizag(c, W, H):
    c.drawRect(skia.Rect.MakeLTRB(0, 1490, W, H), paint((226, 234, 240), 1)); k = 2
    _poly(c, [(0, 800 * k), (80 * k, 745 * k), (170 * k, 690 * k), (250 * k, 668 * k), (330 * k, 684 * k), (420 * k, 730 * k), (540 * k, 790 * k), (540 * k, H), (0, H)], (222, 230, 222), 1)
    c.drawRect(skia.Rect.MakeLTRB(243 * k, 628 * k, 249 * k, 668 * k), paint((222, 230, 222), 1)); c.drawOval(skia.Rect.MakeLTRB(238 * k, 614 * k, 254 * k, 630 * k), paint((222, 230, 222), 1))
    _poly(c, [(232 * k, 668 * k), (262 * k, 668 * k), (256 * k, 640 * k), (238 * k, 640 * k)], (222, 230, 222), 1)
    lp = paint((222, 230, 222), 1, stroke=4); c.drawLine(90 * k, 770 * k, 243 * k, 640 * k, lp)
    text(c, "VIZAG", W / 2, 1745, 220, "interB", (250, 250, 247), 1, "c")
    text(c, "VISAKHAPATNAM · KAILASAGIRI", W / 2, 1850, 26, "monoSB", (150, 160, 170), 1, "c", track=2)


def _stripe(c, W, y, h=10):
    for k, col in enumerate(((255, 153, 51), (255, 255, 255), (19, 136, 8))): c.drawRect(skia.Rect.MakeLTRB(0, y + k * h, W, y + (k + 1) * h), paint(col, 1))


def _grad(c, W, H, top, bot):
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.Color(*top), skia.Color(*bot)])); c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), p)


def _flag(c, code, x, y, w, a=1.0):
    h = w * 2 / 3
    if code == "IND":
        for k, col in enumerate(((255, 153, 51), (255, 255, 255), (19, 136, 8))): c.drawRect(skia.Rect.MakeXYWH(x, y + k * h / 3, w, h / 3 + .5), paint(col, a))
        cx, cy, r = x + w / 2, y + h / 2, h / 6 * .9; c.drawCircle(cx, cy, r, paint((0, 0, 128), a, stroke=max(1.5, w / 40)))
        import math
        for k in range(12): an = k * math.pi / 12; c.drawLine(cx - r * math.cos(an), cy - r * math.sin(an), cx + r * math.cos(an), cy + r * math.sin(an), paint((0, 0, 128), a, stroke=max(1, w / 90)))
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint((255, 190, 0), a)); b = max(1.5, w / 24); c.drawRect(skia.Rect.MakeXYWH(x + b, y + b, w - 2 * b, h - 2 * b), paint((141, 21, 58), a))
        sx = x + b + w * .05; c.drawRect(skia.Rect.MakeXYWH(sx, y + b + h * .08, w * .07, h - 2 * b - h * .16), paint((0, 87, 63), a)); c.drawRect(skia.Rect.MakeXYWH(sx + w * .07, y + b + h * .08, w * .07, h - 2 * b - h * .16), paint((255, 102, 0), a))
        lx, ly, k = x + w * .56, y + h * .52, w / 100                      # simplified lion with sword
        _poly(c, [(lx - 20 * k, ly + 16 * k), (lx - 14 * k, ly - 4 * k), (lx - 6 * k, ly - 12 * k), (lx + 2 * k, ly - 12 * k), (lx + 6 * k, ly - 20 * k), (lx + 16 * k, ly - 18 * k), (lx + 14 * k, ly - 8 * k), (lx + 22 * k, ly - 4 * k), (lx + 20 * k, ly + 4 * k), (lx + 14 * k, ly + 16 * k), (lx + 8 * k, ly + 16 * k), (lx + 4 * k, ly + 6 * k), (lx - 8 * k, ly + 6 * k), (lx - 12 * k, ly + 16 * k)], (255, 190, 0), a)
        c.drawLine(lx - 18 * k, ly - 24 * k, lx - 8 * k, ly - 2 * k, paint((255, 190, 0), a, stroke=max(1, 2.2 * k)))


def _rail(c, W, s, dark):
    ink = (210, 220, 240) if dark else (90, 95, 105); st = s.get("step"); 
    _flag(c, "IND", 80, 56, 48); _flag(c, "SL", 138, 56, 48)
    text(c, "IND vs SL · 1ST ODI", 80 + 2 * 58 + 14, 86, 26, "monoSB", ink, 1)
    if st:
        i, n = st; wd = (W - 160) / n
        for k in range(n): c.drawRect(skia.Rect.MakeXYWH(80 + k * wd, 30, wd * .9, 8), paint(IND if (k <= i and not dark) else ((GOLDC) if k <= i else ((255, 255, 255) if dark else (210, 210, 205))), 1 if k <= i else (.3 if dark else 1)))


def sc_mt(c, g, t, D, s):
    """Match look wrapper. s = {"inner": scene dict, "bg": city|india|sl|hero_in|hero_sl, "step": [i, n]}."""
    W, H = g.W, g.H; bg = s["bg"]; inner = s["inner"]; dark = bg.startswith("hero")
    if bg == "india":
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint((226, 236, 252), 1)); _taj(c, 540, 1860, 2.5, IND, .18); c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 20), paint(IND, 1)); _stripe(c, W, 1830, 10); c.drawRect(skia.Rect.MakeLTRB(0, 1860, W, H), paint(IND, .09))
    elif bg == "sl":
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint((250, 244, 224), 1)); _sigiriya(c, 600, 1830, 2.7, SLN, .16); c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 20), paint(SLN, 1)); c.drawRect(skia.Rect.MakeLTRB(0, 1850, W, H), paint(GOLDC, .35))
    elif bg == "hero_in":
        _grad(c, W, H, (10, 40, 110, 255), (24, 92, 200, 255)); _taj(c, 540, 1860, 2.5, (255, 255, 255), .16); _stripe(c, W, 1820, 12); text(c, "INDIA", W / 2, 1720, 200, "interB", (255, 255, 255), .1, "c")
    elif bg == "hero_sl":
        _grad(c, W, H, (14, 22, 64, 255), (56, 20, 40, 255)); _sigiriya(c, 600, 1830, 2.7, (255, 255, 255), .14); text(c, "LANKA", W / 2, 1720, 200, "interB", GOLDC, .13, "c")
    elif bg == "city": _vizag(c, W, H)
    old = (gfx.INK, gfx.MUTED)
    if dark: gfx.INK = (255, 255, 255); gfx.MUTED = (205, 215, 240)
    try: E.SCENES[inner["type"]](c, g, t, D, inner)
    finally: gfx.INK, gfx.MUTED = old
    _rail(c, W, s, dark)


def _install_mt(engine):
    engine.SCENES["mt"] = sc_mt
