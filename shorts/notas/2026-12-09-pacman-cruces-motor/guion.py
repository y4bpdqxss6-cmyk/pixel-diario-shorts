"""Short Pixel Diario 2026-12-09 (mañana) — Pac-Man prohíbe a los fantasmas subir aquí.
Guion de la cola (shorts/cola/2026-12-09-1-pac-man-cruces-prohibidos.md). Nada de Pac-Man, los fantasmas originales,
el laberinto original, las frutas ni el logo: laberinto genérico de cuadras (generado en rejilla), cubito amarillo
inventado con ojos, monstruitos tipo gelatina magenta con cejas, señales de "prohibido subir", código genérico.
Paleta "laberinto eléctrico": violeta noche + azul eléctrico + amarillo + magenta (+ rojo para lo prohibido).
Música "misterio". Gancho: el laberinto se dibuja solo y caen 4 señales rojas con rebote.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en magenta.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pac-Man tiene cuatro lugares donde los fantasmas no pueden subir.", "Pac Man tiene cuatro lugares donde los fantasmas no pueden subir.", 1.0),
 ("B", "Es 1980, y cada fantasma elige en cada cruce hacia dónde girar.", "Es mil novecientos ochenta, y cada fantasma elige en cada cruce hacia dónde girar.", 1.08),
 ("C", "Izquierda, derecha, abajo… o arriba.", "Izquierda, derecha, abajo... o arriba.", 1.0),
 ("D", "Pero en cuatro cruces, arriba está prohibido.", "Pero en cuatro cruces, arriba está prohibido.", 1.04),
 ("E", "El fantasma ve el pasillo libre hacia arriba… y sigue de largo.", "El fantasma ve el pasillo libre hacia arriba... y sigue de largo.", 1.06),
 ("F", "Aunque te esté persiguiendo.", "Aunque te esté persiguiendo.", 1.04),
 ("G", "Y eso no es lo más raro: si subes por ahí, tiene que darle la vuelta.", "Y eso no es lo más raro: si subes por ahí, tiene que darle la vuelta.", 1.08),
 ("H", "Está en el código del juego, en los modos de persecución.", "Está en el código del juego, en los modos de persecución.", 1.08),
 ("I", "Solo cuando se asustan, la regla se apaga.", "Solo cuando se asustan, la regla se apaga.", 1.06),
 ("J", "Por eso Pac-Man tiene cuatro lugares donde los fantasmas no pueden subir.", "Por eso Pac Man tiene cuatro lugares donde los fantasmas no pueden subir.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "ese", "se", "le", "lo", "no", "te", "es",
         "hacia", "donde", "por", "si", "o", "pueden", "tiene", "cada"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".?…,:":
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and not _fin_frase(_ng[-1][-1][0]) and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):   # nada de terminar un grupo en "de", "y", "la"…
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    _ng = [g for g in _ng if g]
    if _s["texto"].startswith("Aunque"): _ng = [sum(_ng, [])]   # "Aunque te esté persiguiendo." va entera
    _s["grp"] = _ng

def subs_grandes(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1])
    g = None
    for gg in s["grp"]:
        if gg[0][1] - 0.05 <= t: g = gg
    if g is None: g = s["grp"][0]
    c = F.c; font(c, SUB_SIZE, "Black")
    esp = c.text_extents("A A").x_advance - c.text_extents("AA").x_advance
    ws = [(p, c.text_extents(p[0]).x_advance) for p in g]
    tot = sum(w for _, w in ws) + esp * (len(ws) - 1)
    sc = min(1.0, 960 / max(1, tot + 68))
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(sc * (0.92 + 0.08 * k), sc * (0.92 + 0.08 * k)); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.03, 0.01, 0.08, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.36, 0.86, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "PAC-MAN: AQUÍ NO SUBEN"
GANCHO["resalta"] = ["NO"]
GANCHO["col"] = hx("FF3B4E")

# ---------- paleta ----------
V1, V2, V3 = hx("08031C"), hx("1A0B46"), hx("2B1470")
AZUL, AZUL2 = hx("3D8BFF"), hx("1B3FB0")
AMA, AMA2 = hx("FFD93D"), hx("D9930B")
MAG, MAG2 = hx("FF4FD8"), hx("A3168A")
ROJO, ROJO2 = hx("FF3B4E"), hx("A3122A")
CIAN = hx("40E8FF")
VERDE = hx("5CFF9D")
TINTA = hx("120A26")
GRIS = hx("6E6A8A")
CHIP_Y = 420

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def flash(F, t, t0, col=(1, 0.95, 1), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def fondo(F, t, top=V1, bot=V2, rejilla=AZUL, vel=1.0, glow=MAG, gy=1180):
    """noche violeta, luz detrás del laberinto y piso de rejilla en perspectiva que avanza"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.55, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(W / 2, gy - 100, 40, 760, [(0, (*glow[:3], 0.30)), (1, (*glow[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_line_width(3)
    for i in range(12):
        y = 1330 + ((i + t * 0.9 * vel) % 12) ** 1.7 * 7
        c.set_source_rgba(*rejilla[:3], 0.18); c.move_to(-200, y); c.line_to(W + 200, y); c.stroke()
    for i in range(-9, 10):
        c.set_source_rgba(*rejilla[:3], 0.14); c.move_to(W / 2 + i * 50, 1330); c.line_to(W / 2 + i * 300, H + 80); c.stroke()
    rr = np.random.default_rng(80)
    for i in range(46):
        x, y0 = rr.uniform(0, W), rr.uniform(0, 1250)
        y = (y0 - t * 18 * vel * (1 + i % 3)) % 1250
        c.set_source_rgba(1, 1, 1, 0.18 + 0.2 * math.sin(t * 3 + i)); c.arc(x, y, 2 + i % 3, 0, 6.3); c.fill()

# ---------- laberinto genérico de cuadras ----------
CX = [110, 325, 540, 755, 970]
RY = [880, 1060, 1240]
ROJOS = [(1, 1), (3, 1), (1, 2), (3, 2)]
def P(i, j): return CX[i], RY[j]

def pared(F, x, y, w, h, col=AZUL, a=1.0, r=26, lw=10):
    c = F.c
    rrect(c, x, y, w, h, r); c.set_source_rgba(*TINTA[:3], 0.92 * a); c.fill()
    for cc, ww, aa in ((F.c, lw, 1.0), (F.g, lw * 2.2, 0.7)):
        cc.set_source_rgba(*col[:3], aa * a); cc.set_line_width(ww); rrect(cc, x, y, w, h, r); cc.stroke()

def senal(F, x, y, s=1.0, a=1.0, col=ROJO, tachada=True, rot=0.0):
    """señal redonda con flecha hacia arriba; tachada = prohibido subir"""
    if s <= 0.01 or a <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s)
    F.g.set_source_rgba(*col[:3], 0.55 * a); F.g.arc(0, 0, 70, 0, 6.3); F.g.fill(); F.g.restore()
    c.set_source_rgba(1, 1, 1, a); c.arc(0, 0, 50, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.06, 0.2, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(0, 26); c.line_to(0, -22); c.stroke()
    c.move_to(-18, -6); c.line_to(0, -26); c.line_to(18, -6); c.stroke()
    c.set_source_rgba(*col[:3], a); c.set_line_width(12); c.arc(0, 0, 50, 0, 6.3); c.stroke()
    if tachada:
        c.move_to(-34, -34); c.line_to(34, 34); c.stroke()
    c.restore()

def laberinto(F, t, dibujo=1.0, col=AZUL, puntos=True, comidos=0.0, rojo_k=None, rojo_a=1.0, rojo_marca=0.0, tachada=True):
    """dibujo 0..1: las cuadras aparecen una por una; rojo_k(i) -> escala de la señal i (o None)"""
    bloques = [(i, j) for j in range(2) for i in range(4)]
    # borde exterior
    pared(F, 60, 830, 960, 460, col=col, a=min(1, dibujo * 3), r=40, lw=10) if dibujo > 0 else None
    # el borde también tiene interior oscuro: lo volvemos a abrir pintando los pasillos encima
    c = F.c
    rrect(c, 66, 836, 948, 448, 36); c.set_source_rgba(*mezcla(V2, V1, 0.4)[:3], 1); c.fill()
    for n, (i, j) in enumerate(bloques):
        k = ease((dibujo * 9 - n) / 1.0)
        if k <= 0: continue
        x0, y0 = CX[i] + 46, RY[j] + 46
        w, h = CX[i + 1] - CX[i] - 92, RY[j + 1] - RY[j] - 92
        cx_, cy_ = x0 + w / 2, y0 + h / 2
        ww, hh = w * k, h * k
        pared(F, cx_ - ww / 2, cy_ - hh / 2, ww, hh, col=col, r=22)
    if puntos and dibujo >= 0.6:
        cc = F.c; n = 0
        for j in range(3):
            for i in range(4):
                for q in (0.25, 0.5, 0.75):
                    x = lerp(CX[i], CX[i + 1], q); n += 1
                    if (n * 37 % 100) / 100 < comidos: continue
                    cc.set_source_rgba(*AMA[:3], 1); cc.arc(x, RY[j], 7, 0, 6.3); cc.fill()
        for i in range(5):
            for j in range(2):
                y = (RY[j] + RY[j + 1]) / 2
                F.c.set_source_rgba(*AMA[:3], 1); F.c.arc(CX[i], y, 7, 0, 6.3); F.c.fill()
    if rojo_k is not None:
        for n, (i, j) in enumerate(ROJOS):
            x, y = P(i, j)
            if rojo_marca > 0:
                F.g.set_source_rgba(*ROJO[:3], 0.6 * rojo_marca * (0.6 + 0.4 * math.sin(t * 9 + n))); F.g.arc(x, y, 60, 0, 6.3); F.g.fill()
                F.c.set_source_rgba(*ROJO[:3], 0.45 * rojo_marca); F.c.arc(x, y, 40, 0, 6.3); F.c.fill()
            s = rojo_k(n)
            senal(F, x, y - 4, 0.62 * s, a=rojo_a, tachada=tachada)

def cubito(F, x, y, s=1.0, t=0.0, a=1.0, mira=0.0, cara="feliz"):
    """personaje inventado: cubo amarillo redondeado con ojos (nada de círculo con boca)"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s * (1 + 0.04 * math.sin(t * 14)))
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s); F.g.set_source_rgba(*AMA[:3], 0.55 * a); rrect(F.g, -46, -46, 92, 92, 26); F.g.fill(); F.g.restore()
    rrect(c, -38, -38, 76, 76, 20); c.set_source(lgrad(-38, -38, 38, 38, [(0, (1, 0.97, 0.7, a)), (0.5, (*AMA[:3], a)), (1, (*AMA2[:3], a))])); c.fill()
    for dx in (-14, 14):
        c.set_source_rgba(1, 1, 1, a); c.arc(dx, -6, 11, 0, 6.3); c.fill()
        c.set_source_rgba(0.1, 0.05, 0.2, a); c.arc(dx + 4 * mira, -6, 6, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.05, 0.2, a); c.set_line_width(5)
    if cara == "feliz": c.arc(0, 10, 10, 0.3, math.pi - 0.3); c.stroke()
    else: c.arc(0, 16, 7, 0, 6.3); c.fill()
    c.restore()

def gelatina(F, x, y, s=1.0, t=0.0, col=MAG, ceja=0.0, mira=(0, 0), a=1.0, susto=0.0):
    """monstruito inventado tipo gelatina: domo con base plana que se aplasta; ceja -1 enojo .. +1 sorpresa"""
    if a <= 0.01 or s <= 0.01: return
    if susto > 0: col = mezcla(col, hx("3D5BFF"), susto)
    tem = 6 * susto * math.sin(t * 60)
    sq = 1 + 0.06 * math.sin(t * 8)
    c = F.c; c.save(); c.translate(x + tem, y); c.scale(s / sq, s * sq)
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s); F.g.set_source_rgba(*col[:3], 0.5 * a); F.g.arc(0, -10, 70, 0, 6.3); F.g.fill(); F.g.restore()
    c.move_to(-58, 34); c.curve_to(-62, -60, 62, -60, 58, 34); c.curve_to(30, 44, -30, 44, -58, 34); c.close_path()
    c.set_source(lgrad(-50, -50, 50, 40, [(0, mezcla(col, (1, 1, 1, 1), 0.45)), (0.55, col), (1, mezcla(col, (0, 0, 0, 1), 0.45))]))
    c.fill()
    c.set_source_rgba(1, 1, 1, 0.45); c.arc(-26, -26, 9, 0, 6.3); c.fill()
    mx, my = mira
    for dx in (-20, 20):
        c.set_source_rgba(1, 1, 1, 1); c.arc(dx, -4, 13, 0, 6.3); c.fill()
        c.set_source_rgba(0.08, 0.04, 0.16, 1); c.arc(dx + 5 * mx, -4 + 5 * my, 6.5, 0, 6.3); c.fill()
    c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.08, 0.04, 0.16, 1)
    for sgn in (-1, 1):
        # enojo (ceja<0): la punta de adentro baja; sorpresa (ceja>0): las dos suben
        yo = -28 - 10 * max(0, ceja) - 6 * min(0, ceja) * -1 * 0
        yi = -28 - 10 * max(0, ceja) + 12 * max(0, -ceja)
        yo = -28 - 10 * max(0, ceja) - 6 * max(0, -ceja)
        c.move_to(sgn * 32, yo); c.line_to(sgn * 10, yi); c.stroke()
    if susto > 0.5:
        c.set_line_width(4); c.set_source_rgba(1, 1, 1, 1)
        c.move_to(-24, 18)
        for k in range(6): c.line_to(-24 + 8 * (k + 1), 18 + (5 if k % 2 == 0 else 0))
        c.stroke()
    c.restore()

def flecha(F, x, y, ang, s=1.0, col=CIAN, a=1.0, brillo=0.0):
    """flecha gruesa; ang 0 = derecha, -pi/2 = arriba"""
    if a <= 0.01 or s <= 0.01: return
    for cc, extra, aa in ((F.g, 14, 0.5 + 0.5 * brillo), (F.c, 0, 1.0)):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(s, s)
        cc.move_to(-60, -22); cc.line_to(10, -22); cc.line_to(10, -50); cc.line_to(70, 0); cc.line_to(10, 50); cc.line_to(10, 22); cc.line_to(-60, 22); cc.close_path()
        if cc is F.c:
            cc.set_source_rgba(0, 0, 0, a); cc.set_line_width(10); cc.set_line_join(cairo.LINE_JOIN_ROUND); cc.stroke_preserve()
            cc.set_source(lgrad(-60, -50, 70, 50, [(0, mezcla(col, (1, 1, 1, 1), 0.4)), (1, col)])); cc.fill()
        else:
            cc.set_source_rgba(*col[:3], aa * a); cc.set_line_width(extra); cc.stroke()
        cc.restore()

def cruce_grande(F, cx, cy, t, col=AZUL, s=1.0):
    """un cruce en primer plano: 4 cuadras alrededor"""
    g = 150 * s
    for sx in (-1, 1):
        for sy in (-1, 1):
            x = cx + (g if sx > 0 else -g - 420 * s); y = cy + (g if sy > 0 else -g - 420 * s)
            pared(F, x, y, 420 * s, 420 * s, col=col, r=40 * s, lw=12)
    for k in range(-3, 4):
        if k == 0: continue
        F.c.set_source_rgba(*AMA[:3], 1)
        F.c.arc(cx + k * 110 * s, cy, 9, 0, 6.3); F.c.fill(); F.c.arc(cx, cy + k * 110 * s, 9, 0, 6.3); F.c.fill()

def chip_top(F, t, t0, txt, col, size=78):
    chip(F, W / 2, CHIP_Y, txt, size, col=col, k=back((t - t0) / 0.3))

def etiqueta(F, x, y, txt, col, k, size=58):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*TINTA[:3], 1))
    c.restore()

def recorrido(pts, f):
    """posición sobre una polilínea, f 0..1"""
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    d = max(0, min(1, f)) * sum(L)
    for i, l in enumerate(L):
        if d <= l or i == len(L) - 1:
            p = d / l if l else 0
            return lerp(pts[i][0], pts[i + 1][0], p), lerp(pts[i][1], pts[i + 1][1], p)
        d -= l

# ---------- escenas ----------
RUTA_A = [P(0, 0), P(1, 0), P(1, 1), P(2, 1), P(2, 2), P(4, 2), P(4, 0), P(0, 0)]
RUTA_G = [P(0, 1), P(1, 1), P(2, 1), P(2, 0), P(4, 0), P(4, 1)]

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, vel=1.4)
    t0 = e["ini"]
    dib = 1.0 if final else min(1.0, 0.25 + lt / 1.1)
    z = lerp(1.06, 1.0, ease(lt / 1.2))
    F.save(); camf(F, zoom=z, cx=540, cy=830, rot=0.01 * math.sin(t * 2.5))
    caida = lambda n: back((lt - 0.35 - 0.22 * n) / 0.35) if not final else back((lt - 0.2 - 0.12 * n) / 0.3)
    laberinto(F, t, dibujo=dib, rojo_k=caida, rojo_marca=min(1, max(0, (lt - 0.5) / 0.4)))
    x, y = recorrido(RUTA_A, (lt * 0.11 + (0.35 if final else 0)) % 1)
    cubito(F, x, y, 0.8, t)
    gx, gy = recorrido(RUTA_A, (lt * 0.11 + 0.82 + (0.35 if final else 0)) % 1)
    gelatina(F, gx, gy - 4, 0.62, t, ceja=-0.6)
    F.restore()
    if final:
        if t < tw(9, "lugares"):
            chip(F, W / 2, CHIP_Y, "DESDE 1980", 86, col=AMA, k=back((t - ini(9)) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "AQUÍ NO SUBEN", 92, col=ROJO, k=back((t - tw(9, "lugares")) / 0.3))
        flash(F, t, ini(9), d=0.18)

def esc_B(F, t, lt, e):
    t80 = tw(1, "1980"); tcr = tw(1, "cruce")
    if t < tcr - 0.15:
        # toma 1: sello 1980 que cae sobre una máquina de pasillos lejana
        fondo(F, t, top=hx("0B0626"), bot=hx("3A0F5C"), glow=AMA, vel=0.6)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2), cx=540, cy=1000)
        laberinto(F, t, dibujo=1.0, col=mezcla(AZUL, V2, 0.5), puntos=False)
        F.restore()
        k = back((t - t80 + 0.05) / 0.35)
        if k > 0:
            c = F.c; c.save(); c.translate(W / 2, 1060); c.rotate(-0.12); c.scale(k * 1.0, k * 1.0)
            rrect(c, -330, -140, 660, 280, 30); c.set_source_rgba(*AMA[:3], 1); c.fill_preserve()
            c.set_source_rgba(0, 0, 0, 1); c.set_line_width(12); c.stroke()
            texto(c, "1980", 0, 6, 230, (*TINTA[:3], 1))
            c.restore()
            chispa(F, W / 2, 1060, (t - t80) / 0.6, col=AMA, n=14)
        if not (t80 - 0.05 <= t < t80 + 0.4):
            gelatina(F, 880, 1350 + 8 * math.sin(t * 5), 0.9, t, ceja=0.3, mira=(-1, -0.5))
        if t < t80 - 0.05:
            chip(F, W / 2, CHIP_Y, "¿CUÁNDO?", 90, col=CIAN, k=back((t - ini(1)) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "HACE 46 AÑOS", 84, col=AMA, k=back((t - t80) / 0.3))
    else:
        # toma 2: zoom a un cruce con 4 flechas que se encienden una por una
        fondo(F, t, top=V1, bot=V3, glow=CIAN, vel=1.0)
        lt2 = t - tcr + 0.15
        F.save(); camf(F, zoom=lerp(1.35, 1.0, ease(lt2 / 0.5)), cx=540, cy=1080)
        cruce_grande(F, 540, 1080, t)
        for n, ang in enumerate((math.pi, 0, math.pi / 2, -math.pi / 2)):
            on = (lt2 * 4 - n) % 4 < 1.0
            flecha(F, 540 + 230 * math.cos(ang), 1080 + 230 * math.sin(ang), ang, 1.05, col=CIAN, a=back((lt2 - 0.1 * n) / 0.3) if lt2 < 0.6 else 1, brillo=1.0 if on else 0.0)
        gelatina(F, 540, 1080, 1.1, t, ceja=0.2 + 0.4 * math.sin(t * 3), mira=(math.cos(t * 4), math.sin(t * 4)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "4 CAMINOS POSIBLES", 76, col=CIAN, k=back((t - tcr + 0.15) / 0.3))

def esc_C(F, t, lt, e):
    tiz, tde, tab, tar = tw(2, "Izquierda"), tw(2, "derecha"), tw(2, "abajo"), tw(2, "arriba")
    nombres = [(tiz, math.pi, "IZQ"), (tde, 0, "DER"), (tab, math.pi / 2, "ABAJO"), (tar, -math.pi / 2, "ARRIBA")]
    fondo(F, t, top=hx("05112E"), bot=hx("123A7A"), glow=AZUL, rejilla=CIAN, vel=1.2)
    if t < tar - 0.1:
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2), cx=540, cy=1080)
        cruce_grande(F, 540, 1080, t, col=CIAN)
        act = 0
        for n, (tt, ang, _) in enumerate(nombres[:3]):
            if t >= tt - 0.05: act = n
        for n, (tt, ang, _) in enumerate(nombres):
            on = n == act and t >= tt - 0.05
            s = 1.0 + (0.35 * back((t - tt + 0.05) / 0.25) if on else 0)
            flecha(F, 540 + 240 * math.cos(ang), 1080 + 240 * math.sin(ang), ang, s, col=AMA if on else mezcla(CIAN, V1, 0.35), brillo=1 if on else 0)
        mira = {0: (-1, 0), 1: (1, 0), 2: (0, 1)}[act]
        gelatina(F, 540, 1080, 1.1, t, ceja=0.0, mira=mira)
        F.restore()
        _, _, lbl = nombres[act]
        etiqueta(F, W / 2, CHIP_Y, ["←", "→", "↓"][act] + "  ¿POR AQUÍ?", MAG, back((t - nombres[act][0] + 0.05) / 0.25), size=70)
    else:
        # toma nueva: zoom fuerte a la flecha de arriba
        lt2 = t - tar + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.55, ease(lt2 / 0.45)), cx=540, cy=lerp(1080, 930, ease(lt2 / 0.45)))
        cruce_grande(F, 540, 1080, t, col=CIAN)
        flecha(F, 540, 1080 - 240, -math.pi / 2, 1.1 + 0.08 * math.sin(t * 10), col=AMA, brillo=1)
        gelatina(F, 540, 1080, 1.1, t, ceja=1.0, mira=(0, -1))
        F.restore()
        destellos(F, 540, 760, t, n=10, rad=260, k=min(1, lt2 / 0.3), col=AMA)

def esc_D(F, t, lt, e):
    tcu = tw(3, "cuatro"); tpr = tw(3, "prohibido")
    # el cambio más fuerte: fondo rojo y el laberinto completo de golpe
    fondo(F, t, top=hx("1A0208"), bot=hx("5A0A1E"), glow=ROJO, rejilla=ROJO, vel=1.8)
    F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 0.5)), cx=540, cy=1060, rot=(0.012 * math.sin(t * 40) if tpr <= t < tpr + 0.4 else 0))
    caida = lambda n: back((t - tcu - 0.16 * n) / 0.3)
    laberinto(F, t, dibujo=1.0, col=hx("FF8FA0"), rojo_k=caida, rojo_marca=min(1, max(0, (t - tcu) / 0.3)))
    F.restore()
    flash(F, t, ini(3), col=(1, 0.3, 0.35))
    if t < tpr:
        chip(F, W / 2, CHIP_Y, "SOLO 4", 104, col=ROJO, k=back((t - tcu) / 0.3)) if t >= tcu else chip(F, W / 2, CHIP_Y, "PERO…", 104, col=AMA, k=back((t - ini(3)) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "LO DEMÁS SÍ SE PUEDE", 70, col=VERDE, k=back((t - tpr) / 0.3))

def esc_E(F, t, lt, e):
    tpa = tw(4, "pasillo"); tla = tw(4, "largo"); tsi = tw(4, "sigue")
    fondo(F, t, top=V1, bot=hx("3B0E5E"), glow=MAG, vel=0.8)
    cx, cy = 540, 1120
    if t < tsi - 0.1:
        # toma 1: llega al cruce y mira hacia arriba; el pasillo de arriba brilla vacío
        llega = ease(lt / 0.8)
        z = lerp(1.0, 1.25, ease((t - tpa) / 0.5)) if t >= tpa else 1.0
        F.save(); camf(F, zoom=z, cx=cx, cy=lerp(cy, cy - 90, ease((t - tpa) / 0.5)) if t >= tpa else cy)
        cruce_grande(F, cx, cy, t, col=AZUL, s=0.85)
        if t >= tpa:
            a = min(1, (t - tpa) / 0.3)
            F.g.set_source_rgba(*VERDE[:3], 0.35 * a); F.g.rectangle(cx - 90, cy - 760, 180, 640); F.g.fill()
            texto(F.c, "LIBRE", cx, cy - 430, 64, (*VERDE[:3], a))
        senal(F, cx + 150, cy - 160, 0.75, tachada=True)
        gelatina(F, lerp(cx - 520, cx, llega), cy, 1.0, t, ceja=1.0 if t >= tpa else 0.0, mira=(0, -1) if t >= tpa else (1, 0))
        F.restore()
        if t >= tpa: etiqueta(F, W / 2, CHIP_Y, "↑ VACÍO", VERDE, back((t - tpa) / 0.3), size=76)
    else:
        # toma 2: pasa de largo hacia la derecha; flecha de arriba en gris
        lt2 = t - tsi + 0.1
        F.save(); camf(F, zoom=1.0, cx=lerp(cx, cx + 140, ease(lt2 / 1.2)), cy=cy)
        cruce_grande(F, cx, cy, t, col=AZUL, s=0.85)
        flecha(F, cx, cy - 250, -math.pi / 2, 1.0, col=GRIS, a=1)
        senal(F, cx + 150, cy - 160, 0.75, tachada=True)
        flecha(F, cx + 260, cy, 0, 0.9, col=MAG, brillo=1, a=min(1, lt2 / 0.2))
        gelatina(F, lerp(cx, cx + 520, ease(lt2 / 1.0)), cy, 1.0, t, ceja=0.0, mira=(1, 0))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "SE VA DE LADO →", MAG, back(lt2 / 0.3), size=72)

def esc_F(F, t, lt, e):
    tpe = tw(5, "persiguiendo")
    fondo(F, t, top=hx("0A0420"), bot=hx("2A0B52"), glow=AMA, vel=1.6)
    cx, cy = 540, 1150
    F.save(); camf(F, zoom=lerp(1.12, 0.95, ease(lt / 1.6)), cx=cx, cy=cy - 60)
    cruce_grande(F, cx, cy, t, col=AZUL, s=0.85)
    senal(F, cx + 150, cy - 160, 0.75, tachada=True)
    p = ease(lt / 1.4)
    cubito(F, cx + (1 - min(1, lt / 0.5)) * -260 if lt < 0.5 else cx, cy - (0 if lt < 0.5 else 520 * ease((lt - 0.5) / 1.0)), 0.95, t, mira=0)
    gelatina(F, lerp(cx - 420, cx, ease(lt / 0.7)) + (300 * ease((lt - 0.8) / 0.9) if lt > 0.8 else 0), cy, 1.0, t, ceja=-1.0, mira=(0, -1) if lt < 0.9 else (1, 0))
    F.restore()
    chip(F, W / 2, CHIP_Y, "TÚ SUBES. ÉL NO.", 84, col=AMA, k=back((t - tpe) / 0.3)) if t >= tpe - 0.2 else None

def esc_G(F, t, lt, e):
    tra = tw(6, "raro"); tsu = tw(6, "subes"); tvu = tw(6, "vuelta")
    if t < tsu - 0.1:
        # toma 1: "y eso no es lo más raro" — signos que caen sobre fondo magenta
        fondo(F, t, top=hx("2A0636"), bot=hx("7A1474"), glow=AMA, rejilla=MAG, vel=1.0)
        for n in range(3):
            k = back((t - ini(6) - 0.15 * n) / 0.35)
            if k > 0:
                c = F.c; c.save(); c.translate(260 + n * 280, 1080 + 30 * math.sin(t * 4 + n)); c.rotate(0.15 * math.sin(t * 3 + n)); c.scale(k, k)
                texto(c, "?" if n != 1 else "!", 0, 0, 300, (*(AMA if n != 1 else CIAN)[:3], 1))
                c.restore()
        gelatina(F, 540, 1330, 0.9, t, ceja=1.0, mira=(0, -1))
        chip(F, W / 2, CHIP_Y, "HAY MÁS", 100, col=CIAN, k=back((t - tra) / 0.3)) if t >= tra - 0.3 else None
    else:
        # toma 2: vista de arriba, el monstruito tiene que dar la vuelta larga por otra cuadra
        fondo(F, t, vel=1.0, glow=CIAN)
        lt2 = t - tsu + 0.1
        F.save(); camf(F, zoom=1.0, cx=540, cy=1060)
        laberinto(F, t, dibujo=1.0, puntos=False, rojo_k=lambda n: 1.0 if n == 0 else 0.0)
        # línea punteada de la vuelta larga
        pr = ease((t - tvu + 0.3) / 1.2) if t >= tvu - 0.3 else 0.0
        c = F.c; c.save(); c.set_dash([18, 16], -t * 60); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*MAG[:3], 1)
        pts = RUTA_G
        L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        d = pr * sum(L); c.move_to(*pts[0])
        for i, l in enumerate(L):
            if d <= 0: break
            q = min(1, d / l); c.line_to(lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q)); d -= l
        c.stroke(); c.restore()
        # tú subes por el cruce prohibido
        x1, y1 = P(1, 1)
        cubito(F, x1, lerp(y1, RY[0], ease(lt2 / 0.6)), 0.7, t)
        gx, gy = recorrido(pts, pr) if pr > 0 else (lerp(P(0, 1)[0] - 60, P(0, 1)[0], ease(lt2 / 0.4)), P(0, 1)[1])
        gelatina(F, gx, gy - 4, 0.6, t, ceja=-1.0, mira=(1, 0))
        F.restore()
        if t >= tvu - 0.3:
            # reloj de arena chiquito
            c = F.c; c.save(); c.translate(900, 1380); c.rotate(t * 2.0 if int(t * 1.5) % 2 else 0)
            c.set_source_rgba(*AMA[:3], 1); c.move_to(-36, -50); c.line_to(36, -50); c.line_to(-36, 50); c.line_to(36, 50); c.close_path(); c.fill()
            c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke(); c.restore()
        etiqueta(F, W / 2, CHIP_Y, "VENTAJA PARA TI", VERDE, back((t - tvu + 0.3) / 0.3), size=74) if t >= tvu - 0.3 else \
            etiqueta(F, W / 2, CHIP_Y, "TÚ: ↑", AMA, back(lt2 / 0.3), size=80)

def esc_H(F, t, lt, e):
    tco = tw(7, "código"); tmo = tw(7, "modos")
    fondo(F, t, top=hx("03140F"), bot=hx("0A3A2C"), glow=VERDE, rejilla=VERDE, vel=0.7)
    # pantalla de código genérica: barras de colores (sin texto real)
    z = lerp(1.0, 1.12, eio(lt / 2.5))
    F.save(); camf(F, zoom=z, cx=540, cy=1080)
    c = F.c
    rrect(c, 80, 820, 920, 520, 30); c.set_source_rgba(0.02, 0.05, 0.06, 0.96); c.fill_preserve()
    c.set_source_rgba(*VERDE[:3], 0.9); c.set_line_width(8); c.stroke()
    rr = np.random.default_rng(7)
    cols = [CIAN, MAG, AMA, VERDE, hx("FFFFFF")]
    nl = min(12, int(1 + lt * 9))
    marca = 6
    for i in range(nl):
        y = 870 + i * 38; x = 130 + (rr.integers(4) * 40)
        if i == marca and t >= tmo - 0.2:
            a = min(1, (t - tmo + 0.2) / 0.3)
            F.g.set_source_rgba(*ROJO[:3], 0.7 * a); F.g.rectangle(100, y - 16, 880, 34); F.g.fill()
            c.set_source_rgba(*ROJO[:3], 0.5 * a); c.rectangle(100, y - 16, 880, 34); c.fill()
        for j in range(rr.integers(2, 5)):
            w = rr.uniform(50, 200)
            c.set_source_rgba(*cols[rr.integers(len(cols))][:3], 0.9); rrect(c, x, y - 9, w, 18, 9); c.fill(); x += w + 20
    if int(t * 3) % 2 == 0:
        c.set_source_rgba(1, 1, 1, 1); c.rectangle(130, 870 + nl * 38 - 16, 18, 32); c.fill()
    F.restore()
    if t >= tmo - 0.2:
        senal(F, 880, 1110, 0.9, tachada=True)
        chip(F, W / 2, CHIP_Y, "DISPERSIÓN + PERSECUCIÓN", 62, col=VERDE, k=back((t - tmo + 0.2) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "ESCRITO A PROPÓSITO", 70, col=CIAN, k=back((t - tco) / 0.3)) if t >= tco - 0.2 else None

def esc_I(F, t, lt, e):
    tas = tw(8, "asustan"); tap = tw(8, "apaga")
    susto = ease((t - tas) / 0.4) if t >= tas else 0.0
    fondo(F, t, top=hx("020A2A"), bot=mezcla(hx("2A0B52"), hx("0E2C8A"), susto), glow=mezcla(MAG, hx("3D5BFF"), susto), vel=1.0)
    F.save(); camf(F, zoom=lerp(1.0, 1.08, eio(lt / 2)), cx=540, cy=1060)
    apag = 1 - ease((t - tap) / 0.6) if t >= tap else 1.0
    laberinto(F, t, dibujo=1.0, puntos=True, comidos=0.3, rojo_k=lambda n: 1.0, rojo_a=apag, rojo_marca=apag)
    for n, (x, y) in enumerate((P(0, 1), P(2, 0), P(4, 2))):
        gelatina(F, x, y - 4, 0.62, t + n, ceja=1.0 if susto > 0.3 else -0.4, susto=susto)
    F.restore()
    if t >= tap:
        chip(F, W / 2, CHIP_Y, "AHÍ SÍ PUEDEN SUBIR", 70, col=CIAN, k=back((t - tap) / 0.3))
    elif t >= tas - 0.2:
        chip(F, W / 2, CHIP_Y, "MODO SUSTO", 92, col=hx("6F8BFF"), k=back((t - tas + 0.2) / 0.3))

def gesto_pac(t):
    if t < ini(1) or ini(3) <= t < ini(4) or tw(4, "sigue") <= t < ini(5) or ini(6) <= t < tw(6, "subes"): return "wow"
    if ini(2) <= t < ini(3) or ini(7) <= t < tw(7, "modos"): return "duda"
    return "feliz"
usar_gestos(gesto_pac)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("whoosh", 0.1, 0.12)]
    ev += [("pop", 0.35 + 0.22 * n, 0.12, 500 + 120 * n) for n in range(4)]
    ev += [("ding", tw(0, "subir"), 0.14, 1318),
           ("boom", tw(1, "1980"), 0.18), ("whoosh", tw(1, "cruce") - 0.15, 0.16), ("pop", tw(1, "girar"), 0.1, 800),
           ("pop", tw(2, "Izquierda"), 0.12, 540), ("pop", tw(2, "derecha"), 0.12, 700), ("pop", tw(2, "abajo"), 0.12, 800),
           ("whoosh", tw(2, "arriba") - 0.1, 0.16), ("ding", tw(2, "arriba"), 0.16, 1568),
           ("buzz", ini(3), 0.12)] + [("boom", tw(3, "cuatro"), 0.14)] + [("pop", tw(3, "cuatro") + 0.16 * n, 0.14, 400 + 60 * n) for n in range(1, 4)] + [
           ("buzz", tw(3, "prohibido"), 0.14),
           ("whoosh", ini(4), 0.12), ("ding", tw(4, "pasillo"), 0.12, 1175), ("whoosh", tw(4, "sigue") - 0.1, 0.16),
           ("pew", ini(5) + 0.4, 0.14), ("ding", tw(5, "persiguiendo"), 0.12, 1318),
           ("pop", ini(6) + 0.15, 0.12, 900), ("pop", ini(6) + 0.3, 0.12, 1000), ("pop", ini(6) + 0.45, 0.12, 1100),
           ("whoosh", tw(6, "subes") - 0.1, 0.16), ("pop", tw(6, "vuelta"), 0.12, 540),
           ("whoosh", ini(7), 0.12), ("ding", tw(7, "modos"), 0.14, 988),
           ("buzz", tw(8, "asustan"), 0.14), ("pew", tw(8, "apaga"), 0.14),
           ("boom", ini(9), 0.14), ("ding", tw(9, "subir"), 0.18, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
