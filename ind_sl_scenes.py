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
    for key, wk, col, lab in (("a", "wa", gfx.INK, s["labels"][0]), ("b", "wb", LK.RED, s["labels"][1])):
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
    for j, (cc, nm) in enumerate(((gfx.INK, s["labels"][0]), (LK.RED, s["labels"][1]))):
        c.drawRect(skia.Rect.MakeXYWH(x0 + j * 400, ly - 22, 34, 12), paint(cc, a)); text(c, nm, x0 + 46 + j * 400, ly - 8, 26, "inter", gfx.INK, a)
    text(c, "○ = WICKET", x1, ly - 8, 22, "monoSB", gfx.MUTED, a, "r")


def install(engine, looks):
    global E, LK
    E = engine; LK = looks
    E.SCENES.update({"ind_worm": sc_ind_worm})
