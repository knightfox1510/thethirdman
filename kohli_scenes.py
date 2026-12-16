"""Full-screen backdrop scene for the Kohli 'road to 100' Short: a photo (pre-cropped 1080x1920 jpg) or match-clip frames as the whole screen under blue scrims,
hook text on top, and ONE widget (big number + progress bar, stat tiles, fixture ladder, format chips, verdict stamp). Installed by looks.install."""
import os
import skia
import gfx
from gfx import text, rrect, paint, prog, eo, eback, clamp, twidth
E = None; LK = None
ROOT = os.path.dirname(os.path.abspath(__file__)); _I = {}
GOLD = (255, 200, 40); NAVY = (6, 12, 34); BLUE = (40, 120, 255); GRN = (110, 225, 170); RED = (255, 96, 96); MUTE = (205, 215, 240)


def _img(p):
    if p not in _I:
        if len(_I) > 4: _I.pop(next(iter(_I)))
        _I[p] = skia.Image.open(p if os.path.isabs(p) else os.path.join(ROOT, p))
    return _I[p]


def _bg(c, g, t, D, s):
    W, H = g.W, g.H
    if s.get("frames"):
        fps = s.get("fps", 30); k = int(max(0, t) * fps) % s["n"]; im = _img(os.path.join(s["frames"], "f%04d.jpg" % (k + 1)))
    else: im = _img(s["photo"])
    push = 1.0 + .05 * prog(t, 0, D) * (1 if s.get("push", 1) else 0)
    c.save(); c.translate(W / 2 + s.get("pan", 0) * prog(t, 0, D), H / 2); c.scale(push, push); c.translate(-W / 2, -H / 2)
    c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.restore()
    dim = s.get("dim", .35)                                              # 0 = photo as is (hero beats), higher = backdrop for data beats
    c.drawRect(skia.Rect.MakeWH(W, H), paint((8, 22, 70), dim * .55))
    for (y0, y1, a0, a1) in ((0, 760, 230, 0), (1180, H, 0, 240)):
        p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [skia.Color(*NAVY, a0), skia.Color(*NAVY, a1)])); c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), p)
    if dim > .5:
        v = skia.Paint(); v.setShader(skia.GradientShader.MakeRadial((W / 2, H / 2), 1200, [skia.Color(*NAVY, 0), skia.Color(*NAVY, int(120 * dim))])); c.drawRect(skia.Rect.MakeWH(W, H), v)


def _panel(c, x, y, w, h, a): rrect(c, x, y, w, h, 34, NAVY, .62 * a, stroke=2, scol=(120, 160, 255), sa=.35 * a)


def _w_big(c, s, w, t, D):
    a = eo(prog(t, .25, .8)); qb = eback(prog(t, .2, .9)); cx = 540
    text(c, w["t"], cx, 1060, E.fit(w["t"], 900, 520, "bebas", 0) * (.85 + .15 * qb), "bebas", GOLD, clamp(qb), "c", glow=22)
    text(c, w["sub"], cx, 1160, E.fit(w["sub"], 960, 62, "bebas", 4), "bebas", (255, 255, 255), a, "c", track=4)
    if w.get("bar"):
        b = w["bar"]; y = 1260; fill = eo(prog(t, .4, 1.6)); rrect(c, 90, y, 900, 74, 37, (24, 34, 86), a); rrect(c, 90, y, max(74, 900 * b["n"] / b["of"] * fill), 74, 37, GOLD, a)
        text(c, str(int(b["n"] * fill)), 90 + max(74, 900 * b["n"] / b["of"] * fill) - 30, y + 54, 56, "bebas", NAVY, a, "r")
        text(c, str(b["of"]), 970, y - 14, 46, "bebas", MUTE, a, "r"); text(c, b["label"], 540, y + 150, E.fit(b["label"], 960, 64, "bebas", 4), "bebas", GOLD, a, "c", track=4)
    if w.get("foot"): text(c, w["foot"], 540, 1560, E.fit(w["foot"], 960, 44, "bebas", 3), "bebas", MUTE, a, "c", track=3)


def _circ(c, path, cx, cy, r, a):
    """Player head in a round photo disc (square pre-cropped image), thin gold ring."""
    c.drawCircle(cx, cy, r + 5, paint(GOLD, a))
    if path.startswith("INIT:"): c.drawCircle(cx, cy, r, paint((20, 40, 100), a)); text(c, path[5:], cx, cy + r * .3, r * .9, "bebas", (255, 255, 255), a, "c", track=1); return
    c.save(); p = skia.Path(); p.addCircle(cx, cy, r); c.clipPath(p, skia.ClipOp.kIntersect, True)
    im = _img(path); c.drawImageRect(im, skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), a)); c.restore()


def _w_tiles(c, s, w, t, D):
    rows = w["rows"]; cols = 2; n = len(rows); tw, th = 450, 235; gx, gy = 30, 28; y0 = 800
    for i, r in enumerate(rows):
        q = eback(prog(t, .2 + .13 * i, .8 + .13 * i)); x = 90 + (i % cols) * (tw + gx); y = y0 + (i // cols) * (th + gy) + (1 - clamp(q)) * 40
        _panel(c, x, y, tw, th, clamp(q)); im = len(r) > 4 and r[4]; cx = x + tw / 2 + (62 if im else 0); fw = tw - (180 if im else 50)
        if im: _circ(c, r[4], x + 78, y + th / 2 - 10, 56, clamp(q))
        text(c, r[0], cx, y + 128, E.fit(r[0], fw, 120, "bebas", 1), "bebas", r[3] if len(r) > 3 else GOLD, clamp(q), "c", glow=8)
        text(c, r[1], cx, y + 180, E.fit(r[1], fw + 10, 40, "bebas", 3), "bebas", (255, 255, 255), clamp(q), "c", track=3)
        if len(r) > 2 and r[2]: text(c, r[2], cx, y + 217, E.fit(r[2], fw + 10, 28, "bebas", 2), "bebas", MUTE, clamp(q), "c", track=2)


def _w_ladder(c, s, w, t, D):
    rows = w["rows"]; y0 = 760; rh = 118
    for i, r in enumerate(rows):
        q = eo(prog(t, .15 + .35 * i, .6 + .35 * i)); y = y0 + i * (rh + 14); dx = (1 - q) * 80
        _panel(c, 80 + dx, y, 920, rh, q); tx = 120 + (110 if len(r) > 3 else 0)
        if len(r) > 3: _circ(c, r[3], 168 + dx, y + rh / 2, 44, q)
        text(c, r[0], tx + dx, y + 62, 58, "bebas", (255, 255, 255), q, track=2); text(c, r[1], tx + dx, y + 100, E.fit(r[1], 440 if len(r) > 3 else 560, 30, "bebas", 3), "bebas", MUTE, q, track=3)
        text(c, str(r[2]), 960 + dx, y + 88, 92, "bebas", GOLD, q, "r")
    q = eback(prog(t, .2 + .35 * len(rows), .8 + .35 * len(rows))); text(c, w["total"], 540, y0 + len(rows) * (rh + 14) + 90, E.fit(w["total"], 960, 88, "bebas", 0), "bebas", GOLD, clamp(q), "c", glow=10)


def _w_chips(c, s, w, t, D):
    for i, (n, ok, sub) in enumerate(w["items"]):
        q = eback(prog(t, .2 + .2 * i, .8 + .2 * i)); x = 90 + i * 310; col = GRN if ok else RED
        rrect(c, x, 840, 280, 200, 32, NAVY, .7 * clamp(q), stroke=5, scol=col, sa=clamp(q)); text(c, n, x + 140, 945, 86, "bebas", (255, 255, 255), clamp(q), "c", track=2); text(c, sub, x + 140, 1000, 36, "bebas", col, clamp(q), "c", track=3)
    q = eo(prog(t, 1.0, 1.6)); text(c, w["t"], 540, 1230, E.fit(w["t"], 940, 130, "bebas", 1), "bebas", GOLD, q, "c", glow=10); text(c, w["sub"], 540, 1320, E.fit(w["sub"], 960, 54, "bebas", 3), "bebas", (255, 255, 255), q, "c", track=3)


def _w_stamp(c, s, w, t, D):
    q = eback(prog(t, .3, 1.0)); col = w.get("col", GOLD); sc = .6 + .4 * clamp(q)
    c.save(); c.translate(540, 1120); c.rotate(-5); c.scale(sc, sc)
    rrect(c, -430, -150, 860, 300, 44, NAVY, .6 * clamp(q), stroke=10, scol=col, sa=clamp(q)); text(c, w["t"], 0, 60, E.fit(w["t"], 760, 230, "bebas", 2), "bebas", col, clamp(q), "c", glow=14); c.restore()
    for i, ln in enumerate(w.get("lines", [])): text(c, ln, 540, 1390 + i * 78, E.fit(ln, 960, 58, "bebas", 3), "bebas", (255, 255, 255), eo(prog(t, 1.0 + .3 * i, 1.6 + .3 * i)), "c", track=3)


def _w_years(c, s, w, t, D):
    data = w["data"]; n = len(data); x0, bw, gap, base, hmax = 76, 40, 8.5, 1400, 520; top = max(h for _, h in data); hi = set(w.get("hi", []))
    _panel(c, 50, 770, 980, 760, eo(prog(t, .1, .5)))
    for i, (yr, h) in enumerate(data):
        q = eo(prog(t, .2 + .07 * i, .8 + .07 * i)); x = x0 + i * (bw + gap); bh = max(4, hmax * h / top) * q; col = GOLD if yr in hi else (110, 160, 255)
        rrect(c, x, base - bh, bw, bh, 8, col, q); text(c, str(h) if q > .5 else "", x + bw / 2, base - bh - 12, 34, "bebas", GOLD if yr in hi else (255, 255, 255), q, "c")
        text(c, "'%02d" % (yr % 100), x + bw / 2, base + 40, 26, "bebas", MUTE, q, "c")
    q = eo(prog(t, 1.4, 2.0)); text(c, w["foot"], 540, 1490, E.fit(w["foot"], 900, 44, "bebas", 3), "bebas", GOLD, q, "c", track=3)


def _w_bids(c, s, w, t, D):
    """Auction duel: two franchise badges trade bids; the price counter climbs from the base to the final price (n bids, first and last bidder = w['first'])."""
    a = eo(prog(t, .1, .5)); p = eo(prog(t, .35, max(.8, D - 1.4))); n = int(1 + (w["n"] - 1) * p + .001); price = w["lo"] + (w["hi"] - w["lo"]) * p; price = round(price * 5) / 5
    if p >= .999: n, price = w["n"], w["hi"]
    cur = 0 if n % 2 == 1 else 1                                  # 0 = left (first bidder), 1 = right
    _panel(c, 60, 740, 960, 760, a)
    for i, nm in enumerate((w["a"], w["b"])):
        cx = 250 + i * 580; on = (i == cur) and p < .999; won = (i == 0) and p >= .999; r = 150 + (22 if (on or won) else 0)
        rrect(c, cx - 175, 800, 350, 350, 175, (255, 255, 255), .96 if (on or won) else .35 * a)
        im = _img(f"data/licensed/logos/color/{nm}.png"); k = (2 * r - 40) / max(im.width(), im.height()) * (1 if (on or won) else .85)
        c.drawImageRect(im, skia.Rect.MakeXYWH(cx - im.width() * k / 2, 975 - im.height() * k / 2, im.width() * k, im.height() * k), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), 1 if (on or won) else .5))
    text(c, "VS", 540, 1000, 60, "bebas", GOLD, a, "c")
    price_s = ("%.2f" % price).rstrip("0").rstrip(".") if p < .999 else ("%g" % w["hi"])
    text(c, "₹" + price_s + " CR", 540, 1330, E.fit("₹" + price_s + " CR", 900, 230, "bebas", 0), "bebas", GOLD, a, "c", glow=18 if p >= .999 else 6)
    text(c, ("BID %d OF %d" % (n, w["n"])) if p < .999 else w.get("done", "SOLD"), 540, 1430, 54, "bebas", (255, 255, 255) if p < .999 else GRN, a, "c", track=4)


def _w_wagon(c, s, w, t, D):
    """Wagon wheel on a dark disc: batter at the centre, bowler's end at the top, off side on the left (Cricinfo wagon grid, centre 181). pts = (x, y, kind) with kind s six / f four / n other scoring shot."""
    cx, cy, R = 540, 1090, 400; a = eo(prog(t, .05, .5)); pts = w["pts"]; n = len(pts); shown = eo(prog(t, .25, max(1.0, D * .7))) * n
    c.drawCircle(cx, cy, R + 8, paint((0, 0, 0), .25 * a, blur=22)); c.drawCircle(cx, cy, R, paint((10, 40, 70), .78 * a)); c.drawCircle(cx, cy, R, paint((120, 160, 255), .55 * a, stroke=3))
    c.drawCircle(cx, cy, R * .5, paint((120, 160, 255), .22 * a, stroke=2)); rrect(c, cx - 11, cy - 110, 22, 220, 4, (214, 196, 150), .55 * a)
    text(c, "OFF SIDE", cx - R + 14, cy + R + 52, 28, "monoSB", MUTE, a, "l", track=2); text(c, "LEG SIDE", cx + R - 14, cy + R + 52, 28, "monoSB", MUTE, a, "r", track=2)
    text(c, "BOWLER'S END", cx, cy - R - 20, 26, "monoSB", MUTE, a, "c", track=2)
    for i, (x, y, k) in enumerate(pts):
        q = clamp(shown - i)
        if q <= 0: continue
        x2 = cx + (x - 181) / 181 * R * (.3 + .7 * q); y2 = cy - (y - 181) / 181 * R * (.3 + .7 * q); col = RED if k == "s" else (GOLD if k == "f" else (150, 190, 255))
        pp = paint(col, (.95 if k != "n" else .55) * q); pp.setStrokeWidth(6 if k == "s" else (4.5 if k == "f" else 2.5)); c.drawLine(cx, cy, x2, y2, pp)
        if k != "n": c.drawCircle(x2, y2, 10 if k == "s" else 7, paint(col, q))
    q = eo(prog(t, D * .45, D * .45 + .6))
    for j, (lab, col) in enumerate(w["legend"]): xx = 150 + j * 270; c.drawCircle(xx, cy + R + 120, 11, paint(col, q)); text(c, lab, xx + 22, cy + R + 130, 30, "bebas", (255, 255, 255), q, track=2)
    if w.get("foot"): text(c, w["foot"], 540, cy + R + 215, E.fit(w["foot"], 960, 66, "bebas", 3), "bebas", GOLD, q, "c", track=3)


def _w_chase(c, s, w, t, D):
    """Cumulative run lines of two innings against overs (x 0-50, y 0-400) with wicket dots and a shaded stand band."""
    L, Rr, T, Bt = 130, 1000, 700, 1400; a = eo(prog(t, .05, .5)); xs = lambda o: L + (Rr - L) * o / 50; ys = lambda r: Bt - (Bt - T) * r / 400
    _panel(c, 50, 640, 980, 880, a)
    for g in (100, 200, 300, 400): c.drawLine(L, ys(g), Rr, ys(g), paint((120, 160, 255), .18 * a)); text(c, str(g), L - 14, ys(g) + 10, 26, "bebas", MUTE, a, "r")
    for o in (0, 10, 20, 30, 40, 50): text(c, str(o), xs(o), Bt + 40, 26, "bebas", MUTE, a, "c")
    text(c, "OVERS", Rr, Bt + 80, 24, "monoSB", MUTE, a, "r", track=2)
    if w.get("band"):
        b0, b1, lab = w["band"]; qb = eo(prog(t, D * .45, D * .45 + .5)); c.drawRect(skia.Rect.MakeLTRB(xs(b0), T, xs(b1), Bt), paint((255, 96, 96), .16 * qb)); text(c, lab, (xs(b0) + xs(b1)) / 2, T + 46, 34, "bebas", RED, qb, "c", track=2)
    p = eo(prog(t, .3, max(1.2, D * .78))) * 50
    for pts, col, wd in ((w["ind"], GOLD, 7), (w["sl"], (90, 210, 255), 7)):
        path = skia.Path(); first = True
        for (o, r) in pts:
            if o > p: break
            (path.moveTo if first else path.lineTo)(xs(o), ys(r)); first = False
        pp = paint(col, 1, stroke=wd); pp.setStrokeCap(skia.Paint.kRound_Cap); pp.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(path, pp)
    for (o, r) in w["wk"]:
        if o <= p: c.drawCircle(xs(o), ys(r), 10, paint((255, 96, 96), 1)); c.drawCircle(xs(o), ys(r), 10, paint((255, 255, 255), .9, stroke=2.5))
    q = eo(prog(t, D * .6, D * .6 + .5))
    text(c, w["ind_lab"], xs(50) - 6, ys(w["ind"][-1][1]) - 20, 40, "bebas", GOLD, q, "r", track=2); text(c, w["sl_lab"], xs(w["sl"][-1][0]) + 8, ys(w["sl"][-1][1]) - 20, 40, "bebas", (90, 210, 255), q, "c", track=2)
    if w.get("foot"): text(c, w["foot"], 540, 1600, E.fit(w["foot"], 980, 52, "bebas", 3), "bebas", (255, 255, 255), eo(prog(t, D * .5, D * .5 + .6)), "c", track=3)
    if w.get("foot2"): text(c, w["foot2"], 540, 1668, E.fit(w["foot2"], 980, 44, "bebas", 3), "bebas", GOLD, eo(prog(t, D * .55, D * .55 + .6)), "c", track=3)


def _w_lenbars(c, s, w, t, D):
    """Horizontal bars: runs per over by length. rows = (label, sub, value, colour)."""
    rows = w["rows"]; y0 = 770; rh = 190; top = max(r[2] for r in rows)
    for i, (lab, sub, v, col) in enumerate(rows):
        q = eo(prog(t, .2 + .25 * i, .8 + .25 * i)); y = y0 + i * rh; _panel(c, 60, y, 960, rh - 22, q)
        text(c, lab, 100, y + 56, E.fit(lab, 620, 52, "bebas", 2), "bebas", (255, 255, 255), q, track=2); text(c, sub, 100, y + 96, E.fit(sub, 620, 30, "bebas", 3), "bebas", MUTE, q, track=3)
        rrect(c, 100, y + 114, max(14, 620 * v / top * q), 26, 13, col, q); text(c, "%.1f" % v, 980, y + 120, 98, "bebas", col, q, "r", glow=6)
    if w.get("foot"): text(c, w["foot"], 540, y0 + len(rows) * rh + 70, E.fit(w["foot"], 960, 56, "bebas", 3), "bebas", GOLD, eo(prog(t, D * .55, D * .55 + .6)), "c", track=3)


WID = {"chase": _w_chase, "lenbars": _w_lenbars, "wagon": _w_wagon, "bids": _w_bids, "years": _w_years, "big": _w_big, "tiles": _w_tiles, "ladder": _w_ladder, "chips": _w_chips, "stamp": _w_stamp}


def sc_kbg(c, g, t, D, s):
    W = g.W; x0 = 80; q = eo(prog(t, .0, .4)); _bg(c, g, t, D, s)
    text(c, s["kicker"], x0, 275, 26, "monoSB", (255, 120, 120), q, track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 124, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k))
        text(c, ln["t"], x0 + (1 - qq) * -60, 410 + k * 135, z, "interB", GOLD if ln.get("c") == "gold" else (255, 255, 255), qq, track=-3)
    if s.get("widget"): WID[s["widget"]["k"]](c, s, s["widget"], t, D)
    if s.get("name"):
        qn = eo(prog(t, .3, .8)); text(c, s["name"].upper(), x0, 1640, E.fit(s["name"].upper(), 800, 70, "interB", -2), "interB", (255, 255, 255), qn, track=-2)
        if s.get("info"): text(c, s["info"], x0, 1684, 26, "monoSB", (215, 225, 245), qn)


def install(engine, looks):
    global E, LK
    E = engine; LK = looks; E.SCENES.update({"kbg": sc_kbg})
