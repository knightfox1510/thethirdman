"""Scenes for the IPL 2027 'What every IPL team needs' Data Story (lab look, official colour round team badges (scores.iplt20.com/ipl/teamlogos, data/licensed/logos/color)):
needs_hook, needs_purse, needs_map, needs_team, needs_pool, needs_bids. Installed by looks.install."""
import os, math
import skia
import gfx
from gfx import text, rrect, paint, prog, eo, eback, clamp, twidth
E = None; LK = None
ROOT = os.path.dirname(os.path.abspath(__file__)); _IMG = {}
AMB = (226, 150, 24); GRN = (40, 150, 90)


def _logo(code):
    if code not in _IMG:
        _IMG[code] = skia.Image.open(f"{ROOT}/data/licensed/logos/color/{code}.png")
    return _IMG[code]


def logo(c, code, cx, cy, size, a=1.0):
    im = _logo(code); w, h = im.width(), im.height(); k = size / max(w, h)
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w * k / 2, cy - h * k / 2, w * k, h * k), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint((255, 255, 255), a))


def _L(g):
    l = dict(LK.L(g))
    if g.fmt == "short": l["bot"] = 1640
    return l


def cc(v): return LK.RED if v < .7 else (AMB if v < .9 else GRN)
def stag(t, D, k, n, lo=.06, span=.6): st = D * lo + k * D * span / max(1, n); return eo(prog(t, st, st + .5))


def sc_needs_hook(c, g, t, D, s):
    LK.header(c, g, t, D, s); sh = g.fmt == "short"; a = eo(prog(t, .0, .5)); cx = g.W / 2
    y = 760 if sh else 360
    big = E.fit("298 CRORE", 760 if sh else 900, 230 if sh else 250, "interB", -3)
    tw = twidth("298 CRORE", big, "interB", -3) + big * .75
    text(c, "₹", cx - tw / 2, y, big * .9, "interB", LK.RED, a); text(c, "298 CRORE", cx - tw / 2 + big * .75, y, big, "interB", gfx.INK, a, track=-3)
    text(c, s.get("line", "66 SLOTS · 10 TEAMS · ONE AUCTION"), cx, y + (80 if sh else 90), 38 if sh else 40, "monoSB", gfx.MUTED, eo(prog(t, .2, .7)), "c", track=2)
    codes = s["codes"]; per = 5 if sh else 10; sz = 150 if sh else 140; gap = (g.W - 160) / per
    for i, code in enumerate(codes):
        q = eback(prog(t, .3 + .05 * i, .75 + .05 * i)); r, k = divmod(i, per)
        logo(c, code, 80 + gap * (k + .5), (y + 230 if sh else y + 250) + r * (200), sz * (.7 + .3 * q), clamp(q))
    text(c, s.get("tagline", "What every IPL team still needs"), cx, y + (640 if sh else 450), 52 if sh else 46, "interB", gfx.INK, eo(prog(t, .6, 1.0)), "c")


def sc_needs_purse(c, g, t, D, s):
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; items = s["items"]; n = len(items); mx = max(i["cr"] for i in items)
    top = l["top"] + (10 if sh else 0); rh = (l["bot"] - top) / n; lg = rh * .8
    x0 = l["x0"]; bx = x0 + lg + 24; bw = (l["x1"] - bx) - (260 if sh else 420)
    for k, it in enumerate(items):
        q = stag(t, D, k, n); y = top + k * rh + rh / 2; red = it.get("low")
        logo(c, it["code"], x0 + lg / 2, y, lg, q)
        h = rh * .52; w = bw * it["cr"] / mx * q
        rrect(c, bx, y - h / 2, max(4, w), h, 6, LK.RED if red else gfx.INK, q)
        text(c, f'₹{it["cr"] * q:.2f}'.rstrip("0").rstrip("."), bx + w + 14, y + h * .34, h * 1.05, "interB", LK.RED if red else gfx.INK, q)
        text(c, f'{it["slots"]} slots · {it["ovs"]} ovs' if not sh else f'{it["slots"]} slots', l["x1"], y + 9, 24 if sh else 26, "monoSB", gfx.MUTED, q, "r")


COLS = [("BAT", "POWERPLAY"), ("BAT", "MIDDLE"), ("BAT", "DEATH"), ("PACE", "POWERPLAY"), ("SPIN", "MIDDLE"), ("PACE", "DEATH")]


def sc_needs_map(c, g, t, D, s):
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; rows = s["rows"]; n = len(rows)
    lw = 110 if sh else 190; kw = 70 if sh else 110; gw = (l["x1"] - l["x0"] - lw - kw) / 6; top = l["top"] + 8
    a = eo(prog(t, .1, .5))
    for j, (a1, a2) in enumerate(COLS):
        x = l["x0"] + lw + gw * (j + .5)
        text(c, a1, x, top + 12, 22 if sh else 24, "monoSB", gfx.INK, a, "c", track=1); text(c, a2[:5] if sh else a2, x, top + 38, 17 if sh else 19, "mono", gfx.MUTED, a, "c")
    text(c, "KEEPERS", l["x1"] - kw / 2, top + 24, 18 if sh else 19, "monoSB", gfx.INK, a, "c")
    top += 52; rh = min((l["bot"] - top) / n, 120 if sh else 80)
    for k, r in enumerate(rows):
        q = stag(t, D, k, n, .1, .6); y = top + k * rh
        logo(c, r["code"], l["x0"] + 36, y + rh / 2, min(rh * .84, 64), q)
        if not sh: text(c, r["code"], l["x0"] + 82, y + rh / 2 + 14, 40, "interB", gfx.INK, q)
        for j, v in enumerate(r["v"]):
            x = l["x0"] + lw + gw * j + 4
            rrect(c, x, y + 3, gw - 8, rh - 6, 10, cc(v), q)
            text(c, f"{v:.2f}", x + (gw - 8) / 2, y + rh / 2 + (11 if sh else 14), 32 if sh else 38, "interB", (255, 255, 255), q, "c")
        text(c, str(r["k"]), l["x1"] - kw / 2, y + rh / 2 + 14, 38, "interB", LK.RED if r["k"] < 2 else gfx.INK, q, "c")


def sc_needs_team(c, g, t, D, s):
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; a = eo(prog(t, .05, .45)); q = eback(prog(t, .0, .6))
    if sh:
        logo(c, s["code"], l["x0"] + 120, l["top"] + 110, 230 * (.7 + .3 * q), clamp(q)); x = l["x0"] + 270; y = l["top"] + 110
        text(c, "₹", x, y, 110, "interB", LK.RED, a); text(c, f'{s["cr"]:g} CR', x + 70, y, 118, "interB", gfx.INK, a, track=-3)
        text(c, f'{s["slots"]} slots · {s["ovs"]} overseas', x, y + 52, 32, "monoSB", gfx.MUTED, a)
        hz = E.fit(s["head"].upper(), l["x1"] - l["x0"], 76, "interB", -2)
        text(c, s["head"].upper(), l["x0"], l["top"] + 290, hz, "interB", LK.RED, eo(prog(t, .2, .6)), track=-2); by = l["top"] + 380; cols = 2; step = 230; bh = 52
    else:
        logo(c, s["code"], 340, l["top"] + 160, 300 * (.7 + .3 * q), clamp(q)); x = 560; y = l["top"] + 120
        text(c, "₹", x, y, 150, "interB", LK.RED, a); text(c, f'{s["cr"]:g} CR', x + 100, y, 160, "interB", gfx.INK, a, track=-3)
        text(c, f'{s["slots"]} slots · {s["ovs"]} overseas', x, y + 60, 34, "monoSB", gfx.MUTED, a)
        hz = E.fit(s["head"].upper(), l["x1"] - 560, 70, "interB", -2)
        text(c, s["head"].upper(), 560, y + 150, hz, "interB", LK.RED, eo(prog(t, .2, .6)), track=-2); by = y + 215; cols = 3; step = 110; bh = 34
    bars = s["bars"]; n = len(bars); bw = (l["x1"] - l["x0"] - 40 * (cols - 1)) / cols
    for k, (nm, v) in enumerate(bars):
        qq = stag(t, D, k, n, .25, .5); cx = l["x0"] + (k % cols) * (bw + 40); cy = by + (k // cols) * step
        rrect(c, cx, cy, bw, bh, 8, (224, 222, 214), qq); rrect(c, cx, cy, max(10, bw * min(v, 1.3) / 1.3 * qq), bh, 8, cc(v), qq)
        text(c, nm, cx, cy + bh + 34, 28 if sh else 26, "interSB", gfx.INK, qq); text(c, f"{v:.2f}", cx + bw, cy + bh + 34, 36 if sh else 30, "interB", cc(v), qq, "r")
    fy = by + (math.ceil(n / cols)) * step + (10 if sh else 0)
    text(c, s["fits"], l["x0"], min(fy, l["bot"] + 10) if not sh else fy, 30 if sh else 30, "interSB", gfx.INK, eo(prog(t, D * .55, D * .55 + .6)))
    text(c, "OUR MODEL · IPL 2025-26 · NOT A FRANCHISE PLAN", l["x0"], (min(fy, l["bot"] + 10) if not sh else fy) + 44, 20, "mono", gfx.MUTED, eo(prog(t, D * .6, D * .6 + .6)))


def sc_needs_pool(c, g, t, D, s):
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; bx = s["boxes"]; cols = 1 if sh else 2
    gap = 30; bw = (l["x1"] - l["x0"] - gap * (cols - 1)) / cols; rows = math.ceil(len(bx) / cols); bh = (l["bot"] - l["top"] - gap * (rows - 1)) / rows
    for k, b in enumerate(bx):
        q = stag(t, D, k, len(bx), .08, .6); x = l["x0"] + (k % cols) * (bw + gap); y = l["top"] + (k // cols) * (bh + gap); k_ = {"g": GRN, "a": AMB, "r": LK.RED}[b["c"]]
        rrect(c, x, y, bw, bh, 20, (255, 255, 255), q, stroke=5, scol=k_, sa=q)
        text(c, b["h"], x + 36, y + bh * .42, min(80, bh * .4), "interB", k_, q, track=-1)
        for j, ln in enumerate(E.wrap(b["d"], bw - 72, 32 if sh else 34, "interSB")[:2]): text(c, ln, x + 36, y + bh * .68 + j * 42, 32 if sh else 34, "interSB", gfx.INK, q)


def sc_needs_bids(c, g, t, D, s):
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; items = s["items"]; n = len(items); rh = (l["bot"] - l["top"]) / n
    for k, it in enumerate(items):
        q = stag(t, D, k, n, .08, .65); y = l["top"] + k * rh; nx = l["x0"] + (70 if sh else 80)
        text(c, str(k + 1), l["x0"], y + rh * (.5 if sh else .72), rh * (.5 if sh else .8), "interB", LK.RED, q)
        if sh:
            z = E.fit(it["name"].upper(), l["x1"] - nx, 54, "interB", -1)
            text(c, it["name"].upper(), nx, y + rh * .32, z, "interB", gfx.INK, q, track=-1); text(c, it["why"], nx, y + rh * .32 + 36, 28, "inter", gfx.MUTED, q)
            for j, code in enumerate(it["buyers"]): logo(c, code, nx + 38 + j * 84, y + rh * .78, 66, q)
        else:
            z = E.fit(it["name"].upper(), (l["x1"] - nx) - 520, 56, "interB", -1)
            text(c, it["name"].upper(), nx, y + rh * .5, z, "interB", gfx.INK, q, track=-1); text(c, it["why"], nx, y + rh * .5 + 38, 26, "inter", gfx.MUTED, q)
            sz = rh * .66
            for j, code in enumerate(it["buyers"]): logo(c, code, l["x1"] - sz * .55 - (len(it["buyers"]) - 1 - j) * (sz * 1.1), y + rh * .45, sz, q)


def sc_needs_player(c, g, t, D, s):
    """One auction target: name, base price, economy by phase vs the league (bars), the teams that need him with their purse ceiling."""
    LK.header(c, g, t, D, s); l = _L(g); sh = g.fmt == "short"; a = eo(prog(t, .0, .4)); x0, x1 = l["x0"], l["x1"]; top = l["top"]
    z = E.fit(s["name"].upper(), x1 - x0, 104 if sh else 90, "interB", -3)
    text(c, s["name"].upper(), x0, top + 90, z, "interB", gfx.INK, a, track=-3)
    text(c, s["info"], x0, top + 150, 34, "monoSB", gfx.MUTED, eo(prog(t, .05, .45)))
    pw = 330; rrect(c, x1 - pw, top + 175, pw, 76, 38, LK.RED, eo(prog(t, .1, .5))); text(c, f"BASE ₹{s['base']} CR", x1 - pw / 2, top + 226, 38, "interB", (255, 255, 255), eo(prog(t, .1, .5)), "c")
    by = top + 330; bw = x1 - x0 - 230; rows = s["rows"]
    for k, r in enumerate(rows):
        q = stag(t, D, k, len(rows), .12, .45); y = by + k * 255; mx = max(r["lg"], r["v"]) * 1.12; good = r["v"] < r["lg"]
        text(c, r["label"], x0, y, 34, "monoSB", gfx.INK, q); text(c, f"{r['balls']} balls", x1, y, 28, "mono", gfx.MUTED, q, "r")
        for j, (nm, val, col) in enumerate((("LEAGUE", r["lg"], (170, 170, 160)), (s["name"].split()[-1].upper(), r["v"], GRN if good else LK.RED))):
            yy = y + 36 + j * 92; rrect(c, x0, yy, bw, 60, 10, (224, 222, 214), q); rrect(c, x0, yy, max(14, bw * val / mx * q), 60, 10, col, q)
            text(c, nm, x0 + 18, yy + 42, 28, "monoSB", (255, 255, 255), q); text(c, f"{val:.2f}", x0 + bw + 24, yy + 46, 50, "interB", col if j else gfx.MUTED, q)
    ty = by + len(rows) * 255 + 20; q = eo(prog(t, D * .5, D * .5 + .6)); text(c, s["verdict"].upper(), x0, ty, 44, "interB", gfx.INK, q, track=-1)
    text(c, s["need"], x0, ty + 62, 28, "monoSB", gfx.MUTED, q)
    for j, (code, cr_) in enumerate(s["buyers"]):
        sz = 96; cx = x0 + sz / 2 + j * 190; cy = ty + 175
        logo(c, code, cx, cy, sz, q); text(c, f"₹{cr_:g} CR", cx, cy + 82, 26, "monoSB", gfx.INK, q, "c")
    text(c, "ECONOMY = RUNS PER OVER · OUR MODEL, IPL 2025-26 · NOT A PRICE PREDICTION", x0, l["bot"] + 10, 19, "mono", gfx.MUTED, eo(prog(t, D * .6, D * .6 + .6)))


def sc_photoplay(c, g, t, D, s):
    """Reel beat: one player cut-out in a disc, a two-line hook, ONE stat sticker, and the teams that want him (logos only). No charts."""
    import day1_scenes as DS
    W = g.W; q = eo(prog(t, .0, .4)); qb = eback(prog(t, .08, .75)); x0 = 80; cx, cy, R = W / 2, 1090, 380
    text(c, s["kicker"], x0, 275, 26, "monoSB", LK.RED, q, track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 124, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k)); dx = (1 - qq) * -60
        text(c, ln["t"], x0 + dx, 410 + k * 135, z, "interB", LK.RED if ln.get("c") == "gold" else gfx.INK, qq, track=-3)
    DS._disc(c, cx, cy, R * (.8 + .2 * qb), clamp(qb)); push = 1 + .05 * prog(t, 0, D)
    DS.draw_cut(c, s["img"], cx + s.get("dx", 0), cy + R * .9, R * 1.8 * s.get("scale", 1) * push * (.9 + .1 * qb), clamp(qb))
    qs = eback(prog(t, D * .28, D * .28 + .55)); sx, sy, sr = 850, 760, 150 * (.4 + .6 * qs)
    c.save(); c.translate(sx, sy); c.rotate(-8); c.drawCircle(0, 8, sr, paint((0, 0, 0), .25 * clamp(qs), blur=18)); c.drawCircle(0, 0, sr, paint((255, 214, 0), clamp(qs))); c.drawCircle(0, 0, sr, paint(gfx.INK, clamp(qs), stroke=5))
    text(c, s["big"], 0, 22, E.fit(s["big"], 250, 110, "interB", -2), "interB", gfx.INK, clamp(qs), "c", track=-2); text(c, s["big_sub"], 0, 78, E.fit(s["big_sub"], 236, 22, "monoSB", 1), "monoSB", gfx.INK, clamp(qs), "c"); c.restore()
    qn = eo(prog(t, .3, .8)); text(c, s["name"].upper(), x0, 1555, E.fit(s["name"].upper(), 520, 76, "interB", -2), "interB", gfx.INK, qn, track=-2)
    text(c, s["info"], x0, 1600, 26, "monoSB", gfx.MUTED, qn)
    nb = len(s["buyers"]); ls_ = 78 if nb <= 4 else 62; lg_ = 92 if nb <= 4 else 70
    for j, code in enumerate(s["buyers"]): logo(c, code, 1000 - j * lg_, 1560, ls_, eo(prog(t, D * .5 + .1 * j, D * .5 + .6 + .1 * j)))
    if s["buyers"]: text(c, s.get("buyers_label", "WHO NEEDS HIM"), 1040, 1618, 18, "monoSB", gfx.MUTED, eo(prog(t, D * .5, D * .5 + .6)), "r", track=1)


_FC = {}


def _fc_frame(path):
    if path not in _FC:
        if len(_FC) > 3: _FC.pop(next(iter(_FC)))
        _FC[path] = skia.Image.open(path)
    return _FC[path]


def sc_fullclip(c, g, t, D, s):
    """Reel beat: full-screen match clip (pre-cropped 1080x1920 frames s["frames"]/f%04d.jpg at s["fps"], looped; clip audio NOT used), dark scrims, kicker, two-line hook, ONE sticker, name and one line."""
    W, H = g.W, g.H; x0 = 80; fps = s.get("fps", 30); q = eo(prog(t, .0, .4)); qb = eback(prog(t, .08, .75))
    k_ = int(max(0, t) * fps) % s["n"]; im = _fc_frame(os.path.join(s["frames"], "f%04d.jpg" % (k_ + 1))); push = 1.0 + .03 * prog(t, 0, D)
    c.save(); c.translate(W / 2, H / 2); c.scale(push, push); c.translate(-W / 2, -H / 2)
    c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.restore()
    for (y0, y1, a0, a1) in ((0, 700, 215, 0), (1300, H, 0, 225)):
        p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [skia.Color(8, 16, 40, a0), skia.Color(8, 16, 40, a1)])); c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), p)
    text(c, s["kicker"], x0, 275, 26, "monoSB", (255, 110, 110), q, track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 124, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k)); dx = (1 - qq) * -60
        text(c, ln["t"], x0 + dx, 410 + k * 135, z, "interB", (255, 214, 0) if ln.get("c") == "gold" else (255, 255, 255), qq, track=-3)
    qs = eback(prog(t, D * .28, D * .28 + .55)); sx, sy, sr = 850, 760, 150 * (.4 + .6 * qs)
    c.save(); c.translate(sx, sy); c.rotate(-8); c.drawCircle(0, 8, sr, paint((0, 0, 0), .25 * clamp(qs), blur=18)); c.drawCircle(0, 0, sr, paint((255, 214, 0), clamp(qs))); c.drawCircle(0, 0, sr, paint(gfx.INK, clamp(qs), stroke=5))
    text(c, s["big"], 0, 22, E.fit(s["big"], 250, 110, "interB", -2), "interB", gfx.INK, clamp(qs), "c", track=-2); text(c, s["big_sub"], 0, 78, E.fit(s["big_sub"], 236, 22, "monoSB", 1), "monoSB", gfx.INK, clamp(qs), "c"); c.restore()
    qn = eo(prog(t, .3, .8)); text(c, s["name"].upper(), x0, 1555, E.fit(s["name"].upper(), 700, 76, "interB", -2), "interB", (255, 255, 255), qn, track=-2)
    text(c, s["info"], x0, 1600, 26, "monoSB", (215, 225, 245), qn)


def sc_broll(c, g, t, D, s):
    """Reel beat: a cropped match clip (pre-extracted frames s["frames"]/f%04d.jpg at s["fps"], looped; the clip's own audio is NOT used, our narration runs over it) in a framed card,
    a two-line hook, ONE stat sticker on the card corner, the player's name and one line of context. The card size follows the clip (s["w"] x s["h"])."""
    import day1_scenes as DS
    W = g.W; q = eo(prog(t, .0, .4)); qb = eback(prog(t, .08, .75)); x0 = 80; fps = s.get("fps", 30)
    text(c, s["kicker"], x0, 275, 26, "monoSB", LK.RED, q, track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 124, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k)); dx = (1 - qq) * -60
        text(c, ln["t"], x0 + dx, 410 + k * 135, z, "interB", LK.RED if ln.get("c") == "gold" else gfx.INK, qq, track=-3)
    pw, ph = s["w"], s["h"]; px = (W - pw) // 2; py = 800 if ph < 700 else 670; k_ = int(max(0, t - s.get("_lead", 0)) * fps) % s["n"]; push = .985 + .015 * qb
    DS.draw_photo(c, os.path.join(s["frames"], "f%04d.jpg" % (k_ + 1)), px, py + (1 - qb) * 40, pw, ph, clamp(qb), 22, rot=0, shadow=True)
    DS._tag(c, px + 24, py + 24 + (1 - qb) * 40, s["tag"], clamp(qb))
    qs = eback(prog(t, D * .28, D * .28 + .55)); sx, sy, sr = px + pw - 50, py + 60, 150 * (.4 + .6 * qs)
    c.save(); c.translate(sx, sy); c.rotate(-8); c.drawCircle(0, 8, sr, paint((0, 0, 0), .25 * clamp(qs), blur=18)); c.drawCircle(0, 0, sr, paint((255, 214, 0), clamp(qs))); c.drawCircle(0, 0, sr, paint(gfx.INK, clamp(qs), stroke=5))
    text(c, s["big"], 0, 22, E.fit(s["big"], 250, 110, "interB", -2), "interB", gfx.INK, clamp(qs), "c", track=-2); text(c, s["big_sub"], 0, 78, E.fit(s["big_sub"], 236, 22, "monoSB", 1), "monoSB", gfx.INK, clamp(qs), "c"); c.restore()
    qn = eo(prog(t, .3, .8)); text(c, s["name"].upper(), x0, 1555, E.fit(s["name"].upper(), 520, 76, "interB", -2), "interB", gfx.INK, qn, track=-2)
    text(c, s["info"], x0, 1600, 26, "monoSB", gfx.MUTED, qn)
    nb = len(s.get("buyers", [])); ls_ = 78 if nb <= 4 else 62
    for j, code in enumerate(s.get("buyers", [])): logo(c, code, 1000 - j * 92, 1560, ls_, eo(prog(t, D * .5 + .1 * j, D * .5 + .6 + .1 * j)))
    if nb: text(c, s.get("buyers_label", "WHO NEEDS HIM"), 1040, 1618, 18, "monoSB", gfx.MUTED, eo(prog(t, D * .5, D * .5 + .6)), "r", track=1)


def sc_photoquad(c, g, t, D, s):
    """Reel opener: four cut-outs popping into a 2x2 grid under a big hook."""
    import day1_scenes as DS
    W = g.W; x0 = 80; q = eo(prog(t, .0, .4)); text(c, s["kicker"], x0, 275, 26, "monoSB", LK.RED, q, track=2)
    for k, ln in enumerate(s["lines"]):
        z = E.fit(ln["t"], W - 2 * x0, 140, "interB", -3); qq = eo(prog(t, .05 + .12 * k, .5 + .12 * k))
        text(c, ln["t"], x0 + (1 - qq) * -60, 420 + k * 150, z, "interB", LK.RED if ln.get("c") == "gold" else gfx.INK, qq, track=-3)
    items = s["items"]; n = len(items); cols = 2 if n <= 4 else 3; R = 200 if n <= 4 else 138; stepx = (W - 160) / cols; stepy = 440 if n <= 4 else 330; y0 = 860 if n <= 4 else 770
    for i, it in enumerate(items):
        qb = eback(prog(t, .3 + .16 * i, .9 + .16 * i)); cx = 80 + stepx * (i % cols + .5); cy = y0 + (i // cols) * stepy
        DS._disc(c, cx, cy, R * (.75 + .25 * qb), clamp(qb), ink=bool((i % cols + i // cols) % 2)); DS.draw_cut(c, it["img"], cx + it.get("dx", 0) * R / 200, cy + R * .9, R * 1.8 * it.get("scale", 1) * (.9 + .1 * qb), clamp(qb))
        text(c, it["name"], cx, cy + R + (40 if n <= 4 else 36), 30 if n <= 4 else 26, "interB", gfx.INK, clamp(qb), "c")
    text(c, s["foot"], x0, 1665, 30, "monoSB", gfx.MUTED, eo(prog(t, D * .5, D * .5 + .6)), track=1)


def install(engine, looks):
    global E, LK
    E = engine; LK = looks
    E.SCENES.update({"needs_hook": sc_needs_hook, "needs_purse": sc_needs_purse, "needs_map": sc_needs_map, "needs_team": sc_needs_team, "needs_pool": sc_needs_pool, "needs_bids": sc_needs_bids, "needs_player": sc_needs_player, "photoplay": sc_photoplay, "fullclip": sc_fullclip, "photoquad": sc_photoquad, "broll": sc_broll})
