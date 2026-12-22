"""Animated 'money gap' scenes for the IPL-vs-PSL Short (scene type 'psl', s['k'] picks the kind). Everything moves: count-ups, bars racing, coins dropping, a lock opening, circles growing, flow arrows with travelling coins, flipping answer cards.
Backdrop + headline come from kohli_scenes (kbg look). s['q'] = three question-tracker states (open|now|done), s['qt'] = times the tracker pills pop in."""
import math, skia
import gfx
from gfx import text, rrect, paint, prog, eo, eback, clamp
import kohli_scenes as K
E = None
GOLD = (255, 200, 40); GRN = (70, 225, 140); RED = (255, 90, 90); WHITE = (255, 255, 255); MUTE = (205, 215, 240); NAVY = (6, 12, 34)
QS = ["WHO PAYS?", "WHY GO?", "WHAT NEXT?"]


def _shake(c, t, t0, amp=16, dur=.6):
    q = prog(t, t0, t0 + dur)
    if 0 < q < 1: k = (1 - q) ** 2 * amp; c.translate(math.sin(t * 95) * k, math.cos(t * 83) * k)


def _flash(c, g, t, t0, a=.5, dur=.35):
    q = prog(t, t0, t0 + dur)
    if 0 < q < 1: c.drawRect(skia.Rect.MakeWH(g.W, g.H), paint(WHITE, a * (1 - q)))


def _coin(c, x, y, r, a=1.0, phase=0.0):
    sq = abs(math.cos(phase)) * .85 + .15
    c.drawOval(skia.Rect.MakeLTRB(x - r * sq, y - r, x + r * sq, y + r), paint((190, 130, 10), a))
    c.drawOval(skia.Rect.MakeLTRB(x - r * sq * .82, y - r * .82, x + r * sq * .82, y + r * .82), paint(GOLD, a))
    c.drawOval(skia.Rect.MakeLTRB(x - r * sq * .5, y - r * .6, x + r * sq * .1, y - r * .2), paint((255, 240, 170), a * .7))


def _slab(c, x, y, rx, ry, th, a=1.0):
    """one stacked coin (top ellipse centre x,y; thickness th)"""
    c.drawRect(skia.Rect.MakeLTRB(x - rx, y, x + rx, y + th), paint((190, 130, 10), a))
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y + th - ry, x + rx, y + th + ry), paint((190, 130, 10), a))
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), paint(GOLD, a)); c.drawOval(skia.Rect.MakeLTRB(x - rx * .72, y - ry * .62, x + rx * .72, y + ry * .62), paint((255, 225, 110), a))


def _panel(c, x, y, w, h, a, col=NAVY, stroke=(120, 160, 255)): rrect(c, x, y, w, h, 30, col, .66 * a, stroke=2, scol=stroke, sa=.4 * a)


def _fit(txt, size, maxw, tf="bebas", track=0):
    w = gfx.twidth(txt, size, tf, track) * 1.15
    return size * maxw / w if w > maxw else size


def _tracker(c, t, s):
    st = s.get("q"); qt = s.get("qt", [0.3, 0.5, 0.7])
    if not st: return
    for i, lab in enumerate(s.get("qs", QS)):
        q = eback(prog(t, qt[i], qt[i] + .4)); x = 70 + i * 320; w = 300; sv = st[i]; pulse = .5 + .5 * math.sin(t * 7) if sv == "now" else 0
        col = {"open": (120, 140, 200), "now": GOLD, "done": GRN}[sv]
        c.save(); c.translate(x + w / 2, 218); c.scale(clamp(q, 0, 1.15), clamp(q, 0, 1.15)); c.translate(-w / 2, -26)
        rrect(c, 0, 0, w, 52, 26, col if sv != "open" else NAVY, (.95 if sv != "open" else .6) * clamp(q), stroke=3, scol=col, sa=clamp(q) * (.7 + .3 * pulse))
        tc = NAVY if sv != "open" else col
        text(c, ("%d " % (i + 1)) + lab, w / 2, 36, _fit(("%d " % (i + 1)) + lab, 28, w - 56, "bebas", 1), "bebas", tc, clamp(q), "c", track=1); c.restore()


def _head(c, g, t, s):
    W = g.W; x0 = 80
    text(c, s["kicker"], x0, 275 + 0, 26, "monoSB", (255, 120, 120), eo(prog(t, 0, .4)), track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 124, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k))
        text(c, ln["t"], x0 + (1 - qq) * -60, 410 + k * 135, z, "interB", GOLD if ln.get("c") == "gold" else WHITE, qq, track=-3)


def _stamp(c, t, t0, txt, cx, cy, size, col=GOLD, rot=-6):
    q = prog(t, t0, t0 + .35)
    if q <= 0: return
    k = 1 + (1 - eo(q)) * 1.6; c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k)
    w = gfx.twidth(txt, size, "bebas", 3) + 70
    if w > 880: f_ = 880 / w; size = size * f_; w = 880
    rrect(c, -w / 2, -size * .72, w, size * 1.05, 26, NAVY, .7 * clamp(q), stroke=8, scol=col, sa=clamp(q)); text(c, txt, 0, size * .2, size, "bebas", col, clamp(q), "c", track=3, glow=14); c.restore()


# ---- kinds -------------------------------------------------------------------------------------------------------------------------------------------
def _k_hook(c, g, t, D, s):
    for i in range(30):                                             # coin rain
        d0 = .3 + (i * .37) % 4.5; v = 520 + (i * 53) % 380; x = (i * 211) % 1040 + 20; y = -80 + (t - d0) * v
        if t > d0 and y < g.H + 60: _coin(c, x, y, 24 + (i % 3) * 5, .85, t * 7 + i)
    n = eo(prog(t, .2, 2.4)); v = 2.8 * n; label = "$%.1fM" % v
    c.save(); _shake(c, t, 2.4, 14, .5); text(c, label, 540, 1560, 250, "bebas", GOLD, 1, "c", glow=18 if n >= 1 else 6); c.restore()
    text(c, "A YEAR · ONE PLAYER", 540, 1640, 46, "bebas", WHITE, eo(prog(t, 2.3, 2.9)), "c", track=5)


def _k_meter(c, g, t, D, s):
    base = 1560; ppm = 236; capy = base - 1.6 * ppm
    xs = (230, 640); w = 210
    for i, (lab, sub) in enumerate((("A WHOLE PSL TEAM", "SALARY CAP · $1.6M"), ("MARSH", "ONE PLAYER · $2.8M"))):
        rrect(c, xs[i], base - 3.1 * ppm, w, 3.1 * ppm, 24, NAVY, .45, stroke=2, scol=(120, 160, 255), sa=.35)
        text(c, lab, xs[i] + w / 2, base + 50, 38, "bebas", WHITE, 1, "c", track=2); text(c, sub, xs[i] + w / 2, base + 90, 28, "bebas", MUTE, 1, "c", track=2)
    v1 = 1.6 * eo(prog(t, .3, 1.6)); h1 = v1 * ppm
    rrect(c, xs[0], base - h1, w, max(h1, 1), 24, (70, 160, 255), .95)
    t2 = prog(t, 2.0, 4.2); v2 = 2.8 * (t2 ** 1.8); h2 = v2 * ppm
    c.save(); _shake(c, t, 2.0 + 4.2 * ((1.6 / 2.8) ** (1 / 1.8)) * .0 + 3.0, 18, .6)
    rrect(c, xs[1], base - h2, w, max(h2, 1), 24, GOLD, .97)
    if v2 > 0: text(c, "$%.1fM" % v2, xs[1] + w / 2, base - h2 - 26, 84, "bebas", GOLD, 1, "c", glow=10)
    c.restore()
    if t > .3: text(c, "$%.1fM" % v1, xs[0] + w / 2, base - h1 - 26, 84, "bebas", (140, 200, 255), 1, "c")
    ay = eo(prog(t, 1.4, 1.9)); xe = 170 + 740 * ay; x = 170
    while x < xe: c.drawLine(x, capy, min(x + 22, xe), capy, paint((255, 120, 120), 1, stroke=6)); x += 36
    text(c, "THE CAP", 40, capy - 14, 34, "bebas", (255, 140, 140), ay, track=4)
    if v2 >= 1.6: _flash(c, g, t, 2.0 + 2.2 * ((1.6 / 2.8) ** (1 / 1.8)) + .0, .45)
    if t > 4.3: pu = .5 + .5 * math.sin((t - 4.3) * 6); text(c, "HOW?", 540, 760, 120 + 8 * pu, "bebas", RED, eo(prog(t, 4.3, 4.8)), "c", glow=16)


def _k_stacks(c, g, t, D, s):
    base = 1400; th = 30
    for i, (x, n, lab, col) in enumerate(((290, 1, "₹3.4 CR · LSG", WHITE), (790, 8, "₹25.8 CR · PSL", GOLD))):
        for j in range(n):
            t0 = (.4 if i == 0 else 1.0 + .26 * j); q = prog(t, t0, t0 + .5); 
            if q <= 0: continue
            part = (.6 if (i == 1 and j == 7) else 1.0); drop = (1 - eback(q)) * -420 if q < 1 else 0
            y = base - (j + 1) * th * 1.0 + drop; _slab(c, x, y, 120, 26, th * part * 1.0, clamp(q * 3))
        text(c, lab, x, base + 90, 52, "bebas", col, eo(prog(t, .5 if i == 0 else 2.6, 1.0 if i == 0 else 3.0)), "c", track=3)
    c.save(); _shake(c, t, 3.4, 20, .6); _stamp(c, t, 3.4, "7× MORE", 540, 820, 190); c.restore()
    for r, (lab, n, col, t0, y) in enumerate((("IPL · 11 WEEKS", 11, (110, 160, 255), 4.4, 1560), ("PSL · 5 WEEKS", 5, GRN, 5.6, 1660))):
        text(c, lab, 80, y - 12, 34, "bebas", WHITE, eo(prog(t, t0 - .2, t0 + .2)), track=3)
        for k in range(n):
            q = eback(prog(t, t0 + .12 * k, t0 + .12 * k + .3)); rrect(c, 420 + k * 56, y - 44, 46, 46, 10, col, clamp(q) * .95)


def _k_race(c, g, t, D, s):
    rows = (("MITCHELL MARSH", 2.8, GOLD, .3, 1.9, 780), ("SAIM AYUB", .45, GRN, 2.2, 2.9, 970), ("BABAR · SHAHEEN", .28, (110, 160, 255), 3.0, 3.7, 1160))
    for lab, v, col, t0, t1, y in rows:
        a = eo(prog(t, t0 - .1, t0 + .3)); q = eo(prog(t, t0, t1)); w = 920 * v / 2.8 * q
        text(c, lab, 80, y - 18, 40, "bebas", WHITE, a, track=3); rrect(c, 80, y, 920, 78, 22, NAVY, .45 * a)
        if w > 4: rrect(c, 80, y, w, 78, 22, col, .96 * a)
        val = ("$%.2fM" % (v * q)) if v >= 1 else ("$%dK" % round(v * q * 1000)); 
        text(c, val, 80 + max(w, 150) + (0 if v < 1 else -24), y + 60, 56, "bebas", NAVY if v >= 1 else col, a, "r" if v >= 1 else "l", glow=0)
    if t > 3.9:
        q = eback(prog(t, 3.9, 4.4)); c.save(); c.translate(780, 1010 + math.sin(t * 5) * 6); c.scale(clamp(q, 0, 1.1), clamp(q, 0, 1.1))
        rrect(c, -120, -50, 240, 100, 50, RED, .95); text(c, "6×", 0, 30, 80, "bebas", WHITE, 1, "c"); c.restore()
    if t > 5.0: pu = .5 + .5 * math.sin((t - 5) * 6); text(c, "SO WHERE'S THE MONEY?", 540, 1480, 64 + 4 * pu, "bebas", GOLD, eo(prog(t, 5, 5.5)), "c", glow=12, track=3)


def _k_lock(c, g, t, D, s):
    cx = 540; by = 1010; op = eo(prog(t, 2.2, 2.9)); body = (255, 200, 40) if op < 1 else GRN
    c.save(); _shake(c, t, 2.2, 16, .5)
    if op < .01 and 0.3 < t < 2.2: c.translate(math.sin(t * 40) * 3 * prog(t, .3, 2.2), 0)          # straining
    sh_y = -op * 90; pw = 28
    c.save(); c.translate(cx + 100, by); c.rotate(op * 38); c.translate(-(cx + 100), -by)
    c.drawArc(skia.Rect.MakeLTRB(cx - 100, by - 230 + sh_y, cx + 100, by + 20 + sh_y * .0), 180, 180, False, paint((200, 210, 235), 1, stroke=pw))
    c.drawLine(cx - 100, by - 100 + sh_y, cx - 100, by + 10, paint((200, 210, 235), 1, stroke=pw)); c.restore()
    rrect(c, cx - 190, by, 380, 300, 40, body, .97); c.drawCircle(cx, by + 110, 30, paint(NAVY, .9)); c.drawRect(skia.Rect.MakeLTRB(cx - 11, by + 110, cx + 11, by + 190), paint(NAVY, .9))
    c.restore()
    text(c, "PKR 45 CR CAP", 540, by + 365, 74, "bebas", WHITE if op < 1 else MUTE, eo(prog(t, .3, .8)), "c", track=3)
    if op > 0: _flash(c, g, t, 2.3, .4)
    if t > 3.0:
        _stamp(c, t, 3.0, "NO LIMIT", 540, 1565, 115, GRN, 4)
        text(c, "SECOND SIGNING WINDOW · OUTSIDE THE CAP", 540, 1690, 34, "bebas", MUTE, eo(prog(t, 3.3, 3.8)), "c", track=3)
    for i, nm in enumerate(("MARSH", "K. MENDIS", "NISSANKA")):                  # stars walk into the open lock and vanish inside it
        t0 = 3.4 + .6 * i; q = eo(prog(t, t0, t0 + 1.3))
        if 0 < q < 1:
            cx_ = 110 + q * 430; sc_ = 1 - .45 * prog(q, .7, 1); al = 1 - prog(q, .8, 1)
            c.save(); c.translate(cx_, 1160); c.scale(sc_, sc_); rrect(c, -130, -32, 260, 64, 32, NAVY, .85 * al, stroke=3, scol=GOLD, sa=al); text(c, nm, 0, 13, 38, "bebas", WHITE, al, "c", track=2); c.restore()


def _k_chips(c, g, t, D, s):
    items = s["pl"]
    for i, (nm, tm, fee, img) in enumerate(items[:6]):
        col, row = i % 2, i // 2; q = eback(prog(t, .2 + .28 * i, .65 + .28 * i)); fx = (-1 if col == 0 else 1) * (1 - clamp(q)) * 700
        x = 90 + col * 480 + fx; y = 690 + row * 190
        if q > 0:
            _panel(c, x, y, 450, 165, clamp(q))
            (K._circ(c, img, x + 85, y + 82, 54, clamp(q)) if img else K._circ(c, "INIT:" + nm[0], x + 85, y + 82, 54, clamp(q)))
            text(c, nm, x + 165, y + 70, E.fit(nm, 270, 54, "bebas", 2), "bebas", WHITE, clamp(q), track=2); text(c, tm, x + 165, y + 108, E.fit(tm, 270, 28, "bebas", 2), "bebas", MUTE, clamp(q), track=2); text(c, fee, x + 165, y + 148, 36, "bebas", GOLD, clamp(q), track=2)
    t0 = 2.9; a = eo(prog(t, t0, t0 + .5))
    text(c, "THEN THE SECOND WINDOW", 540, 1320, 56, "bebas", GRN, a, "c", track=4, glow=8)
    for i, (nm, tm, fee, img) in enumerate(s["pl2"]):
        q = eback(prog(t, t0 + .5 + .3 * i, t0 + .95 + .3 * i)); x = 175 + i * 243
        if q > 0:
            c.save(); c.translate(x, 1470); c.scale(clamp(q, 0, 1.1), clamp(q, 0, 1.1)); c.translate(-x, -1470)
            (K._circ(c, img, x, 1470, 68, clamp(q)) if img else K._circ(c, "INIT:" + nm.split()[0][0], x, 1470, 68, clamp(q)))
            text(c, nm, x, 1590, E.fit(nm, 230, 34, "bebas", 2), "bebas", WHITE, clamp(q), "c", track=2); text(c, fee, x, 1628, 28, "bebas", GOLD, clamp(q), "c", track=2); c.restore()


def _k_zoom(c, g, t, D, s):
    R = 330; cy = 960; q = eo(prog(t, .3, 2.2)); r = R * q
    for k in range(3):
        rr_ = r + 30 * (k + 1) + 12 * math.sin(t * 3 + k); c.drawCircle(540, cy, rr_, paint(GOLD, .12 * (1 - k * .3) * q, stroke=3))
    c.drawCircle(540, cy, r, paint((255, 255, 255), .96 * clamp(q * 2)))
    if q > .5:
        im = K._img("data/licensed/logos/color/RCB.png"); k = (2 * r * .7) / max(im.width(), im.height())
        c.drawImageRect(im, skia.Rect.MakeXYWH(540 - im.width() * k / 2, cy - im.height() * k / 2, im.width() * k, im.height() * k), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint(WHITE, clamp((q - .5) * 3)))
    text(c, "$%.2fBN" % (1.78 * q), 540, cy + R + 140, 130, "bebas", GOLD, clamp(q * 2), "c", glow=10); text(c, "RCB ALONE SOLD FOR", 540, cy + R + 196, 40, "bebas", WHITE, clamp(q * 2), "c", track=4)
    t1 = 3.0; q2 = eback(prog(t, t1, t1 + .5)); dx, dy = 130, 1700
    if q2 > 0:
        c.save(); c.translate(dx, dy); c.scale(clamp(q2, 0, 1.2), clamp(q2, 0, 1.2)); pr = 30 + 7 * math.sin(t * 6)
        c.drawCircle(0, 0, pr + 16, paint(GRN, .25, stroke=4)); c.drawCircle(0, 0, 30, paint(GRN, 1)); c.restore()
        text(c, "BOTH NEW PSL TEAMS", 200, dy - 12, 36, "bebas", WHITE, clamp(q2), "l", track=3); text(c, "$12.75M", 200, dy + 48, 70, "bebas", GRN, clamp(q2), "l", glow=6)
    c.save(); _shake(c, t, 4.3, 20, .6); _stamp(c, t, 4.3, "140× SMALLER", 700, 1570, 70, RED, -5); c.restore()


def _flip(c, t, t0, qtxt, atxt, cx, cy, w, h, qcol=GOLD, acol=GRN):
    q = prog(t, t0, t0 + .7); sx = abs(math.cos(q * math.pi)) if 0 < q < 1 else 1; face = q >= .5 or q >= 1
    c.save(); c.translate(cx, cy); c.scale(max(sx, .02), 1); rrect(c, -w / 2, -h / 2, w, h, 34, NAVY, .85, stroke=6, scol=(acol if face else qcol), sa=1)
    text(c, atxt if face else qtxt, 0, 22, E.fit(atxt if face else qtxt, w - 60, 96, "bebas", 2), "bebas", acol if face else qcol, 1, "c", track=3, glow=8); c.restore()


def _k_ans1(c, g, t, D, s):
    _flip(c, t, .3, "WHO PAYS?", "THE PAKISTAN BOARD", 540, 760, 900, 150)
    nodes = (("ICC FUNDS", 1.2), ("PAKISTAN BOARD", 1.6), ("THE FRANCHISE", 2.0), ("MARSH · $2.8M", 2.4)); ys = [960 + i * 170 for i in range(4)]
    for i, (nm, t0) in enumerate(nodes):
        q = eback(prog(t, t0, t0 + .4)); 
        if q > 0:
            c.save(); c.translate(540, ys[i]); c.scale(clamp(q, 0, 1.08), clamp(q, 0, 1.08)); rrect(c, -300, -50, 600, 100, 34, NAVY, .85, stroke=4, scol=GOLD if i == 3 else (120, 160, 255), sa=1)
            text(c, nm, 0, 22, 56, "bebas", GOLD if i == 3 else WHITE, clamp(q), "c", track=3); c.restore()
        if i < 3 and t > t0 + .5:
            a = eo(prog(t, t0 + .4, t0 + .8)); c.drawLine(540, ys[i] + 56, 540, ys[i + 1] - 56, paint((120, 160, 255), a, stroke=6))
            for k in range(3):
                f = ((t - t0) * .9 + k / 3) % 1; _coin(c, 540, ys[i] + 56 + (ys[i + 1] - ys[i] - 112) * f, 18, a, t * 9 + k)
    text(c, "NOT TV MONEY ALONE · THE ICC'S SHARE PAYS IT", 540, 1700, 34, "bebas", MUTE, eo(prog(t, 3.2, 3.8)), "c", track=3)


def _k_ans2(c, g, t, D, s):
    _flip(c, t, .3, "WHY DID HE GO?", "5 WEEKS · 7× THE PAY", 540, 760, 900, 150)
    q = eo(prog(t, 1.4, 3.2)); wk = 11 - 6 * q; pay = 3.4 + (25.8 - 3.4) * q
    text(c, "WEEKS OF CRICKET", 80, 960, 38, "bebas", WHITE, eo(prog(t, 1.2, 1.6)), track=3); rrect(c, 80, 985, 920, 80, 24, NAVY, .5); rrect(c, 80, 985, 920 * wk / 11, 80, 24, (110, 160, 255), .96)
    text(c, "%.0f" % wk, 1000 - 20, 1050, 64, "bebas", NAVY, 1, "r")
    text(c, "PAY A SEASON · ₹ CRORE", 80, 1170, 38, "bebas", WHITE, eo(prog(t, 1.2, 1.6)), track=3); rrect(c, 80, 1195, 920, 80, 24, NAVY, .5); rrect(c, 80, 1195, 920 * pay / 25.8, 80, 24, GOLD, .96)
    text(c, "%.1f" % pay, 1000 - 20, 1260, 64, "bebas", NAVY, 1, "r")
    if t > 3.4: c.save(); _shake(c, t, 3.4, 12, .5); _stamp(c, t, 3.4, "AGE 35 · FAMILY FIRST", 540, 1500, 64, GOLD, 3); c.restore()


def _k_ans3(c, g, t, D, s):
    _flip(c, t, .3, "WHAT NEXT?", "THE RELEASED, NOT THE STARS", 540, 760, 900, 150)
    for i, (nm, img) in enumerate(s["pl"]):
        col, row = i % 2, i // 2; x = 310 + col * 460; y = 1040 + row * 330; q = eback(prog(t, 1.0 + .35 * i, 1.4 + .35 * i))
        if q > 0:
            c.save(); c.translate(x, y); c.scale(clamp(q, 0, 1.08), clamp(q, 0, 1.08)); c.translate(-x, -y)
            K._circ(c, img, x, y, 100, clamp(q)); c.drawCircle(x, y, 100, paint((10, 14, 30), .45 * clamp(q))); text(c, nm, x, y + 150, 46, "bebas", WHITE, clamp(q), "c", track=3); c.restore()
            st = prog(t, 1.9 + .35 * i, 2.2 + .35 * i)
            if st > 0:
                k = 1 + (1 - eo(st)) * 1.5; c.save(); c.translate(x, y); c.translate(0, 70); c.rotate(-8); c.scale(k, k); rrect(c, -95, -22, 190, 44, 10, RED, .92 * clamp(st)); text(c, "RELEASED", 0, 12, 32, "bebas", WHITE, clamp(st), "c", track=3); c.restore()
    if t > 3.6: c.save(); _shake(c, t, 3.6, 12, .5); _stamp(c, t, 3.6, "MARSH IS THE EXCEPTION", 540, 1760, 58, GOLD, 2); c.restore()


# ---- ODI-chase kinds ---------------------------------------------------------------------------------------------------------------------------------
IND = (110, 160, 255); SL = (255, 170, 60)


def _k_score(c, g, t, D, s):
    for i, (lab, big, col, t0) in enumerate(s["nums"]):
        q = eback(prog(t, t0, t0 + .5)); y = 1500 + i * 190
        c.save(); c.translate(80 + (1 - clamp(q)) * -500, 0); text(c, lab, 0, y - 78, 36, "bebas", WHITE, clamp(q), track=4)
        text(c, big, 0, y + 40, 150, "bebas", col, clamp(q), glow=10 if i else 0); c.restore()
    if t > 4.2: _stamp(c, t, 4.2, s.get("stamp", "9 WICKETS"), s.get("sx", 765), s.get("sy", 1610), 48, GRN, -6)


def _k_duel(c, g, t, D, s):
    rows = s["rows"]; y0 = 800; rh = 270
    text(c, "INDIA", 80, y0 - 70, 34, "bebas", IND, eo(prog(t, .1, .5)), track=4); text(c, "SRI LANKA", 1000, y0 - 70, 34, "bebas", SL, eo(prog(t, .1, .5)), "r", track=4)
    for i, (lab, a, b, mx, fa, fb) in enumerate(rows):
        t0 = .5 + 1.3 * i; q = eo(prog(t, t0, t0 + 1.2)); y = y0 + i * rh
        text(c, lab, 540, y + 20, _fit(lab, 38, 900, "bebas", 3), "bebas", WHITE, eo(prog(t, t0 - .2, t0 + .2)), "c", track=4)
        wa = 440 * a / mx * q; wb = 440 * b / mx * q
        rrect(c, 80, y + 50, 440, 64, 20, NAVY, .45); rrect(c, 560, y + 50, 440, 64, 20, NAVY, .45)
        if wa > 3: rrect(c, 520 - wa, y + 50, wa, 64, 20, IND, .96)
        if wb > 3: rrect(c, 560, y + 50, wb, 64, 20, SL, .96)
        ft = lambda f, v: ("%d%%" if f == "p" else "%d") % round(v)
        text(c, ft(fa, a * q), 500, y + 200, 72, "bebas", IND, eo(prog(t, t0, t0 + .4)), "r", glow=6 if q > .98 else 0); text(c, ft(fb, b * q), 580, y + 200, 72, "bebas", SL, eo(prog(t, t0, t0 + .4)), "l")
    if s.get("stamp") and t > s["stamp"][0]: c.save(); _shake(c, t, s["stamp"][0], 14, .5); _stamp(c, t, s["stamp"][0], s["stamp"][1], 540, 1640, 84, GOLD, -3); c.restore()


def _k_stand(c, g, t, D, s):
    x0, w = 80, 920; mx = 300.0; y = 1000; q = eo(prog(t, .6, 4.0)); v = 273 * q
    rrect(c, x0, y, w, 110, 30, NAVY, .55); rrect(c, x0, y, max(w * v / mx, 4), 110, 30, GOLD, .97)
    text(c, "%d*" % round(v), 540, 900, 250, "bebas", GOLD, eo(prog(t, .4, .9)), "c", glow=16 if q > .98 else 6)
    marks = ((255, "255 · INDIA'S OLD BEST", GRN, 1190, 560), (273, "273* · NZ 2023", WHITE, 1250, 700), (282, "282* · SA 2017", WHITE, 1310, 840), (286, "286 · SL 2006", WHITE, 1370, 860))
    for val, lab, col, ty, tx in marks:
        mxp = x0 + w * val / mx; hit = v >= val - .01; a = .45 + .55 * hit
        c.drawLine(mxp, y - 18, mxp, y + 128, paint(col, a, stroke=4)); text(c, lab, tx, ty, 30, "bebas", col, a, "c", track=2)
    if q >= .99: c.save(); _shake(c, t, 4.0, 18, .6); _stamp(c, t, 4.0, "INDIA'S BEST EVER CHASE STAND", 540, 1560, 70, GRN, -3); c.restore()


def _k_gill(c, g, t, D, s):
    q = eo(prog(t, .3, 2.4)); text(c, "%d*" % round(172 * q), 540, 1000, 330, "bebas", GOLD, eo(prog(t, .2, .6)), "c", glow=18 if q > .98 else 6)
    text(c, "OFF 157 BALLS", 540, 1080, 52, "bebas", WHITE, eo(prog(t, 1.0, 1.5)), "c", track=5)
    for i, (big, lab, t0) in enumerate((("22", "FOURS", 1.8), ("3", "SIXES", 2.3), ("109.6", "STRIKE RATE", 2.8))):
        a = eback(prog(t, t0, t0 + .45)); x = 200 + i * 340; c.save(); c.translate(x, 1230); c.scale(clamp(a, 0, 1.08), clamp(a, 0, 1.08))
        rrect(c, -150, -60, 300, 170, 26, NAVY, .7, stroke=3, scol=GOLD, sa=.8); text(c, big, 0, 40, 100, "bebas", WHITE, 1, "c"); text(c, lab, 0, 90, 34, "bebas", MUTE, 1, "c", track=3); c.restore()
    if t > 4.0: c.save(); _shake(c, t, 4.0, 14, .5); _stamp(c, t, 4.0, "3RD 150+ THIS YEAR · A FIRST", 540, 1500, 62, GOLD, -3); c.restore()


def _k_kohli(c, g, t, D, s):
    q = eo(prog(t, .3, 2.2)); text(c, "%d*" % round(107 * q), 540, 980, 300, "bebas", GOLD, eo(prog(t, .2, .6)), "c", glow=16 if q > .98 else 6)
    text(c, "OFF 111 BALLS · 57TH ODI HUNDRED", 540, 1055, 42, "bebas", WHITE, eo(prog(t, 1.0, 1.5)), "c", track=4)
    for i, (lab, n, col, t0, y) in enumerate((("VS SRI LANKA", 12, GOLD, 1.8, 1180), ("VS WEST INDIES", 10, IND, 2.6, 1300))):
        text(c, lab, 80, y - 8, 34, "bebas", WHITE, eo(prog(t, t0 - .2, t0 + .2)), track=3)
        for k in range(n):
            a = eback(prog(t, t0 + .1 * k, t0 + .1 * k + .3)); c.drawCircle(450 + k * 36, y - 20, 13 * clamp(a, 0, 1.15), paint(col, clamp(a) * .98))
        text(c, str(n), 1000, y + 4, 70, "bebas", col, eo(prog(t, t0 + .5, t0 + 1.0)), "r")
    if t > 4.0: c.save(); _shake(c, t, 4.0, 14, .5); _stamp(c, t, 4.0, "MOST VS ANY TEAM IN ODIS", 540, 1530, 70, GOLD, -3); c.restore()


def _k_split(c, g, t, D, s):
    rows = s["rows"]; y0 = 850
    for i, (nm, b, o, tot) in enumerate(rows):
        t0 = .5 + 1.5 * i; q = eo(prog(t, t0, t0 + 1.3)); y = y0 + i * 300; sc_ = 900 / 175.0
        text(c, nm, 80, y - 14, 46, "bebas", WHITE, eo(prog(t, t0 - .2, t0 + .2)), track=4); rrect(c, 80, y, 920, 100, 26, NAVY, .45)
        wb = b * sc_ * q; wo = o * sc_ * q
        if wb > 3: rrect(c, 80, y, wb, 100, 26, GOLD, .97)
        if wo > 3: rrect(c, 80 + wb, y, wo, 100, 26, IND, .97)
        text(c, "%d IN BOUNDARIES" % round(b * q), 90, y + 150, 38, "bebas", GOLD, eo(prog(t, t0, t0 + .5)), track=3); text(c, "%d RUN BETWEEN WICKETS" % round(o * q), 1000, y + 205, 38, "bebas", IND, eo(prog(t, t0, t0 + .5)), "r", track=3)
    if t > 4.4: c.save(); _shake(c, t, 4.4, 12, .5); _stamp(c, t, 4.4, "BOTH. DIFFERENT JOBS.", 540, 1620, 80, GRN, -3); c.restore()


def _k_runs(c, g, t, D, s):
    rows = (("TENDULKAR VS SRI LANKA", 3113, GOLD, .4), ("TENDULKAR VS AUSTRALIA", 3077, MUTE, 1.0), ("KOHLI VS SRI LANKA", 2906, IND, 1.6), ("JAYASURIYA VS INDIA", 2899, MUTE, 2.2))
    for i, (nm, v, col, t0) in enumerate(rows):
        y = 820 + i * 180; q = eo(prog(t, t0, t0 + 1.6)); text(c, nm, 80, y - 10, 40, "bebas", WHITE, eo(prog(t, t0 - .1, t0 + .3)), track=3); rrect(c, 80, y, 920, 84, 24, NAVY, .45)
        w = 920 * (v / 3113.0) * q
        if w > 3: rrect(c, 80, y, w, 84, 24, col, .96)
        text(c, "{:,}".format(round(v * q)), 80 + max(w, 200) - 16, y + 62, 60, "bebas", NAVY, eo(prog(t, t0, t0 + .4)), "r")
    if t > 3.6:
        pu = .5 + .5 * math.sin((t - 3.6) * 6); a = eo(prog(t, 3.6, 4.1)); text(c, "207 SHORT OF TENDULKAR VS SL", 540, 1590, 48 + 2 * pu, "bebas", GOLD, a, "c", glow=12, track=3)
        text(c, "KOHLI IS THIRD ON THE ALL-TIME LIST", 540, 1650, 36, "bebas", MUTE, a, "c", track=3)


def _k_card(c, g, t, D, s):
    """Generic player card: big counter text, sub line, up to three tiles, stamp. s: big (int or str), sub, tiles [[big,lab,t0]], stamp [t, txt, colour]"""
    big = s["big"]; q = eo(prog(t, .3, 2.2))
    txt = ("%d%s" % (round(big * q), s.get("suf", ""))) if isinstance(big, (int, float)) else big
    text(c, txt, 540, 1000, s.get("bsz", 320), "bebas", GOLD, eo(prog(t, .2, .6)), "c", glow=16 if q > .98 else 6)
    text(c, s["sub"], 540, 1080, 46, "bebas", WHITE, eo(prog(t, 1.0, 1.5)), "c", track=4)
    for i, (b2, lab, t0) in enumerate(s.get("tl", [])):
        a = eback(prog(t, t0, t0 + .45)); x = 200 + i * 340; c.save(); c.translate(x, 1230); c.scale(clamp(a, 0, 1.08), clamp(a, 0, 1.08))
        rrect(c, -150, -60, 300, 170, 26, NAVY, .7, stroke=3, scol=GOLD, sa=.8); text(c, b2, 0, 40, 100, "bebas", WHITE, 1, "c"); text(c, lab, 0, 90, 34, "bebas", MUTE, 1, "c", track=3); c.restore()
    st = s.get("stamp")
    if st and t > st[0]: c.save(); _shake(c, t, st[0], 14, .5); _stamp(c, t, st[0], st[1], 540, 1500, 60, st[2] if len(st) > 2 else GOLD, -3); c.restore()


def _k_over(c, g, t, D, s):
    """The 32-run over: six ball chips (6 6 6 6 4 4) pop in, running total counts."""
    balls = s["bl"]; tot = 0; t0 = .5; gap = .55
    for i, b in enumerate(balls):
        a = eback(prog(t, t0 + i * gap, t0 + i * gap + .4)); x = 150 + (i % 3) * 390; y = 860 + (i // 3) * 250
        if a > 0:
            c.save(); c.translate(x, y); c.scale(clamp(a, 0, 1.12), clamp(a, 0, 1.12)); col = GOLD if b == 6 else IND
            c.drawCircle(0, 0, 105, paint(NAVY, .78)); c.drawCircle(0, 0, 105, paint(col, 1, stroke=7)); text(c, str(b), 0, 46, 150, "bebas", col, 1, "c", glow=10 if b == 6 else 0)
            text(c, "SIX" if b == 6 else "FOUR", 0, 160, 32, "bebas", WHITE, .9, "c", track=4); c.restore()
        if t >= t0 + i * gap + .25: tot += b
    text(c, "%d" % tot, 540, 1430, 220, "bebas", GOLD, 1, "c", glow=14 if tot == sum(balls) else 4)
    text(c, s.get("lab", "RUNS IN ONE OVER"), 540, 1500, 44, "bebas", WHITE, eo(prog(t, 1.0, 1.5)), "c", track=5)
    st = s.get("stamp")
    if st and t > st[0]: c.save(); _shake(c, t, st[0], 16, .5); _stamp(c, t, st[0], st[1], 540, 1640, 66, GRN, -3); c.restore()


def _k_bowl(c, g, t, D, s):
    """Bowling figures: big 4/27, wicket rows slide in. s: big, sub, rows [[over, name, t0]]"""
    q = eo(prog(t, .3, 1.6)); a, b = s["fig"]
    text(c, "%d/%d" % (round(a * q), round(b * q)), 540, 980, 330, "bebas", GOLD, eo(prog(t, .2, .6)), "c", glow=16 if q > .98 else 6)
    text(c, s["sub"], 540, 1060, 46, "bebas", WHITE, eo(prog(t, 1.0, 1.5)), "c", track=4)
    for i, (ov, nm, t0) in enumerate(s["rows"]):
        k = eback(prog(t, t0, t0 + .4)); y = 1170 + i * 92
        if k <= 0: continue
        c.save(); c.translate((1 - clamp(k)) * 400, 0); rrect(c, 130, y, 820, 72, 24, NAVY, .7, stroke=3, scol=GOLD, sa=.8)
        text(c, "%d" % (i + 1), 175, y + 50, 40, "bebas", GOLD, 1, "c"); text(c, nm, 230, y + 50, _fit(nm, 40, 460, "bebas", 2), "bebas", WHITE, 1, "l", track=2); text(c, ov, 920, y + 50, 38, "bebas", MUTE, 1, "r", track=2); c.restore()
    st = s.get("stamp")
    if st and t > st[0]: c.save(); _shake(c, t, st[0], 14, .5); _stamp(c, t, st[0], st[1], 540, 1640, 62, GOLD, -3); c.restore()


def _k_wins(c, g, t, D, s):
    """Horizontal race bars. s: rows [[label, value, colourname, t0]], mx, stamp"""
    rows = s["rows"]; mx = float(s["mx"])
    for i, (nm, v, hi, t0) in enumerate(rows):
        y = 840 + i * 200; q = eo(prog(t, t0, t0 + 1.6)); text(c, nm, 80, y - 10, _fit(nm, 40, 900, "bebas", 3), "bebas", WHITE, eo(prog(t, t0 - .1, t0 + .3)), track=3); rrect(c, 80, y, 920, 84, 24, NAVY, .45)
        w = 920 * (v / mx) * q
        if w > 3: rrect(c, 80, y, w, 84, 24, GOLD if hi else (150, 165, 200), .96)
        text(c, "%d" % round(v * q), 80 + max(w, 140) - 16, y + 62, 60, "bebas", NAVY, eo(prog(t, t0, t0 + .4)), "r")
    st = s.get("stamp")
    if st and t > st[0]:
        pu = .5 + .5 * math.sin((t - st[0]) * 6); a = eo(prog(t, st[0], st[0] + .5)); text(c, st[1], 540, 1590, _fit(st[1], 52 + 2 * pu, 900, "bebas", 3), "bebas", GOLD, a, "c", glow=12, track=3)
        if len(st) > 2: text(c, st[2], 540, 1650, 36, "bebas", MUTE, a, "c", track=3)


KINDS = {"hook": _k_hook, "meter": _k_meter, "stacks": _k_stacks, "race": _k_race, "lock": _k_lock, "chips": _k_chips, "zoom": _k_zoom, "ans1": _k_ans1, "ans2": _k_ans2, "ans3": _k_ans3, "score": _k_score, "duel": _k_duel, "stand": _k_stand, "gill": _k_gill, "kohli": _k_kohli, "split": _k_split, "runs": _k_runs, "card": _k_card, "over": _k_over, "bowl": _k_bowl, "wins": _k_wins}


def sc_psl(c, g, t, D, s):
    K._bg(c, g, t, D, s); _head(c, g, t, s); _tracker(c, t, s)
    KINDS[s["k"]](c, g, t, D, s)


def install(engine, looks):
    global E
    E = engine; E.SCENES.update({"psl": sc_psl})
