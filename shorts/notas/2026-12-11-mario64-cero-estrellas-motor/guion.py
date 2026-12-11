"""Short Pixel Diario 2026-12-11 (mañana) — Super Mario 64 pide 70 estrellas y se pasa con 0.
Guion de la cola (shorts/cola/2026-12-11-1-mario-64-cero-estrellas.md). Nada de Mario, la estrella con ojos, el castillo,
la puerta original, la tipografía ni el logo: estrella genérica de 5 puntas sin cara, cartel, escalera y frasco genéricos,
criaturas inventadas con criatura() del motor.
Paleta "castillo de noche": azul marino + oro + cian (rojo solo en el giro). Música "epico".
Gancho: un contador gigante "70" con una estrella que rebota y que se derrumba a "0" de golpe en "cero".
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en oro.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Super Mario 64 pide 70 estrellas, pero se termina con cero.", "Súper Mario sesenta y cuatro pide setenta estrellas, pero se termina con cero.", 1.12),
 ("B", "El propio juego te avisa: para la escalera final, 70.", "El propio juego te avisa: para la escalera final, setenta.", 1.14),
 ("C", "Si llegas con menos, la escalera nunca se acaba.", "Si llegas con menos, la escalera nunca se acaba.", 1.14),
 ("D", "Subes y subes… y no avanzas.", "Subes y subes... y no avanzas.", 1.1),
 ("E", "Así que todos juntamos estrellas durante semanas.", "Así que todos juntamos estrellas durante semanas.", 1.16),
 ("F", "Pero los speedrunners no agarran ni una, y llegan al final en menos de siete minutos.", "Pero los spídraners no agarran ni una, y llegan al final en menos de siete minutos.", 1.16),
 ("G", "El truco: saltar de espaldas. En el cartucho original, ese salto largo hacia atrás no tiene tope de velocidad.", "El truco: saltar de espaldas. En el cartucho original, ese salto largo hacia atrás no tiene tope de velocidad.", 1.17),
 ("H", "El personaje sale disparado, atraviesa el final de la escalera y llega arriba sin una sola estrella.", "El personaje sale disparado, atraviesa el final de la escalera y llega arriba sin una sola estrella.", 1.16),
 ("I", "Así que sí: Super Mario 64 pide 70 estrellas, pero se termina con cero.", "Así que sí: Súper Mario sesenta y cuatro pide setenta estrellas, pero se termina con cero.", 1.1),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "por", "si", "o", "tu", "tus", "pide", "para", "ese", "sin", "tiene", "llegas", "agarran", "llegan", "atraviesa", "sale"}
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
    for i in range(len(_ng) - 1):
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    _ng = [g for g in _ng if g]
    _s["grp"] = _ng

# cortes a mano: cada grupo cierra en puntuación o en una idea completa ("menos de siete minutos" va junto)
CORTES = [[6, 5], [5, 5], [4, 5], [3, 3], [5, 2], [3, 4, 4, 5], [2, 3, 4, 5, 5], [4, 6, 3, 4], [3, 6, 5]]
for _s, _ct in zip(voz, CORTES):
    _fl = sum(_s["grp"], [])
    if sum(_ct) != len(_fl):
        print("CORTES no cuadra:", _s["texto"], len(_fl), [[p[0] for p in g] for g in _s["grp"]]); continue
    _ng, _i = [], 0
    for _n in _ct: _ng.append(_fl[_i:_i + _n]); _i += _n
    _s["grp"] = _ng
if "--grupos" in sys.argv:
    for _s in voz: print([" ".join(p[0] for p in g) for g in _s["grp"]])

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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.03, 0.09, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.84, 0.25, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MARIO 64: 0 ESTRELLAS"
GANCHO["resalta"] = ["0"]
GANCHO["col"] = hx("FFD23F")

# ---------- paleta ----------
N1, N2, N3 = hx("050A1E"), hx("0F1E52"), hx("1B3480")
ORO, ORO2 = hx("FFD23F"), hx("C78A00")
CIAN, CIAN2 = hx("3FE0FF"), hx("1488B0")
ROJO, ROJO2 = hx("FF3B4E"), hx("A0121F")
BLANCO = hx("F4F7FF")
TINTA = hx("0A0E1E")
PIEDRA, PIEDRA2 = hx("8C9AC8"), hx("3A4676")
CHIP_Y = 420

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.97, 0.88), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def fondo(F, t, top=N1, bot=N2, luz=ORO, gx=640, gy=1050, estrellas=True):
    """noche de castillo: degradado, halo detrás del protagonista y estrellitas del cielo que titilan"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.6, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 780, [(0, (*luz[:3], 0.34)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    if estrellas:
        rr = np.random.default_rng(11)
        for i in range(46):
            x, y = float(rr.uniform(0, W)), float(rr.uniform(220, 1250))
            a = 0.25 + 0.25 * math.sin(t * 2.2 + i)
            c.set_source_rgba(1, 1, 1, a); c.arc(x, y, float(rr.uniform(1.5, 3.5)), 0, 6.3); c.fill()

def etiqueta(F, x, y, txt, col, k, size=58, fg=TINTA):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*fg[:3], 1))
    c.restore()

# ---------- objetos genéricos ----------
def estrella(F, x, y, r, rot=0.0, col=ORO, a=1.0, glow=True):
    """estrella genérica de 5 puntas, sin cara"""
    if r <= 1 or a <= 0.01: return
    c = F.c
    def path(cc):
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.45
            ang = -math.pi / 2 + rot + i * math.pi / 5
            (cc.move_to if i == 0 else cc.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
        cc.close_path()
    if glow:
        path(F.g); F.g.set_source_rgba(*col[:3], 0.6 * a); F.g.fill()
    path(c); c.set_source(lgrad(x - r, y - r, x + r, y + r, [(0, (*mezcla(col, (1, 1, 1, 1), 0.55)[:3], a)), (1, (*mezcla(col, (0, 0, 0, 1), 0.3)[:3], a))]))
    c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(max(3, r * 0.06)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def numero(F, x, y, txt, size, col=BLANCO, a=1.0, sx=1.0, sy=1.0, rot=0.0):
    """número gigante con borde negro y brillo"""
    c = F.c
    for cc, glow in ((F.g, True), (c, False)):
        cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(sx, sy)
        font(cc, size); ext = cc.text_extents(txt)
        cc.move_to(-ext.x_advance / 2, size * 0.36); cc.text_path(txt)
        if glow:
            cc.set_source_rgba(*col[:3], 0.55 * a); cc.fill()
        else:
            cc.set_source_rgba(0, 0, 0, a); cc.set_line_width(size * 0.08); cc.set_line_join(cairo.LINE_JOIN_ROUND); cc.stroke_preserve()
            cc.set_source(lgrad(0, -size * 0.4, 0, size * 0.4, [(0, (*mezcla(col, (1, 1, 1, 1), 0.4)[:3], a)), (1, (*col[:3], a))])); cc.fill()
        cc.restore()

def escalera(F, cx, y0, y1, scroll, a=1.0, n=9, col=PIEDRA, col2=PIEDRA2, ancho=760):
    """escalera genérica en perspectiva que sube hacia el fondo; scroll (0..1) desplaza los escalones (subida sin fin)"""
    c = F.c
    def yy(u): return lerp(y0, y1, 1 - (1 - u) ** 1.6)
    def ww(u): return lerp(ancho, ancho * 0.18, u)
    for i in range(n, -1, -1):
        u0 = (i - scroll) / n; u1 = (i + 1 - scroll) / n
        if u1 <= 0: continue
        u0 = max(0, u0); u1 = min(1, u1)
        ya, yb = yy(u0), yy(u1); wa, wb = ww(u0), ww(u1)
        hh = (ya - yb) * 0.45
        # huella (parte de arriba) y contrahuella (frente)
        c.move_to(cx - wa / 2, ya - hh); c.line_to(cx + wa / 2, ya - hh); c.line_to(cx + wb / 2, yb); c.line_to(cx - wb / 2, yb); c.close_path()
        c.set_source_rgba(*mezcla(col, (1, 1, 1, 1), 0.15)[:3], a * (1 - 0.6 * u0)); c.fill()
        c.rectangle(cx - wa / 2, ya - hh, wa, hh)
        c.set_source_rgba(*col2[:3], a * (1 - 0.6 * u0)); c.fill()
        c.set_source_rgba(0, 0, 0, 0.6 * a * (1 - u0)); c.set_line_width(3); c.move_to(cx - wa / 2, ya - hh); c.line_to(cx + wa / 2, ya - hh); c.stroke()
    # alfombra central
    c.move_to(cx - ancho * 0.16, y0); c.line_to(cx + ancho * 0.16, y0); c.line_to(cx + ancho * 0.03, y1); c.line_to(cx - ancho * 0.03, y1); c.close_path()
    c.set_source_rgba(*ROJO2[:3], 0.55 * a); c.fill()
    # niebla arriba que esconde el final
    c.set_source(lgrad(0, y1 - 40, 0, y1 + 260, [(0, (*N2[:3], a)), (1, (*N2[:3], 0))])); c.rectangle(cx - ancho, y1 - 120, ancho * 2, 400); c.fill()

def cartel(F, x, y, s, t, a=1.0):
    """cartel genérico de piedra con una estrella y el 70"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -300, -230, 600, 460, 40); c.set_source(lgrad(-300, -230, 300, 230, [(0, (*PIEDRA[:3], a)), (1, (*PIEDRA2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(10); c.stroke()
    rrect(c, -260, -190, 520, 380, 28); c.set_source_rgba(*N1[:3], 0.85 * a); c.fill()
    c.restore()
    estrella(F, x - 140 * s, y, 105 * s, rot=0.15 * math.sin(t * 2), a=a)
    numero(F, x + 110 * s, y, "70", 210 * s, col=ORO, a=a)

def frasco(F, x, y, s, nivel, t, a=1.0, vacio_txt=None):
    """frasco de vidrio genérico que se llena de estrellitas (nivel 0..1)"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -230, 340, 440, 60); c.set_source_rgba(0.6, 0.85, 1, 0.16 * a); c.fill_preserve()
    c.set_source_rgba(0.85, 0.95, 1, 0.9 * a); c.set_line_width(10); c.stroke()
    rrect(c, -130, -280, 260, 60, 16); c.set_source_rgba(*ORO2[:3], a); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(6); c.stroke()
    c.restore()
    rr = np.random.default_rng(5)
    nmax = 26; cnt = int(nmax * max(0, min(1, nivel)))
    for i in range(cnt):
        col_i, fil = i % 5, i // 5
        px = x + s * (-120 + col_i * 60 + float(rr.uniform(-10, 10)))
        py = y + s * (170 - fil * 62)
        estrella(F, px, py, 34 * s, rot=float(rr.uniform(0, 1)), a=a, glow=False)
    # brillo del vidrio
    c.set_source_rgba(1, 1, 1, 0.35 * a); rrect(c, x - 140 * s, y - 200 * s, 24 * s, 300 * s, 12 * s); c.fill()
    if vacio_txt: numero(F, x, y + 10 * s, vacio_txt, 220 * s, col=ROJO, a=a)

def calendario(F, x, y, s, hoja, a=1.0):
    """calendario genérico de pared que pasa hojas (hoja = número de semana)"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -230, -260, 460, 520, 30); c.set_source(lgrad(0, -260, 0, 260, [(0, (1, 1, 1, a)), (1, (0.8, 0.84, 0.95, a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(8); c.stroke()
    rrect(c, -230, -260, 460, 130, 30); c.set_source_rgba(*ROJO[:3], a); c.fill()
    texto(c, "SEMANA", 0, -195, 60, (1, 1, 1, a))
    texto(c, str(hoja), 0, 60, 230, (*TINTA[:3], a))
    for k in (-120, 0, 120):
        c.set_source_rgba(0.3, 0.3, 0.35, a); c.arc(k, -260, 18, 0, 6.3); c.fill()
    c.restore()

def cronometro(F, x, y, r, frac, t, txt, col=ORO, a=1.0):
    """cronómetro genérico: esfera, aguja que gira y texto"""
    c = F.c
    c.set_source_rgba(0.2, 0.22, 0.3, a); rrect(c, x - 40, y - r - 70, 80, 60, 12); c.fill()
    c.set_source(rgrad(x - r * 0.3, y - r * 0.3, 10, r * 1.2, [(0, (1, 1, 1, a)), (1, (0.75, 0.8, 0.92, a))])); c.arc(x, y, r, 0, 6.3); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(12); c.stroke()
    c.set_source_rgba(*col[:3], 0.55 * a); c.move_to(x, y); c.arc(x, y, r * 0.86, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); c.close_path(); c.fill()
    ang = -math.pi / 2 + t * 7
    c.set_source_rgba(*ROJO2[:3], a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.line_to(x + r * 0.78 * math.cos(ang), y + r * 0.78 * math.sin(ang)); c.stroke()
    texto(c, txt, x, y + r + 90, 92, (1, 1, 1, a))

def velocimetro(F, x, y, r, v, a=1.0):
    """velocímetro genérico; v 0..1 es el máximo (zona roja); más de 1 = se pasa del tope"""
    c = F.c
    c.set_source_rgba(0.05, 0.06, 0.12, 0.95 * a); c.arc(x, y, r, math.pi, 2 * math.pi); c.close_path(); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(10); c.stroke()
    for i in range(11):
        ang = math.pi + i * math.pi / 10
        c.set_source_rgba(*(ROJO if i >= 8 else BLANCO)[:3], a); c.set_line_width(10)
        c.move_to(x + r * 0.82 * math.cos(ang), y + r * 0.82 * math.sin(ang)); c.line_to(x + r * 0.95 * math.cos(ang), y + r * 0.95 * math.sin(ang)); c.stroke()
    c.set_source_rgba(*ROJO[:3], 0.5 * a); c.set_line_width(26); c.arc(x, y, r * 0.7, math.pi * 1.8, 2 * math.pi); c.stroke()
    ang = math.pi + min(v, 1.35) * math.pi
    c.set_source_rgba(*ORO[:3], a); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.line_to(x + r * 0.85 * math.cos(ang), y + r * 0.85 * math.sin(ang)); c.stroke()
    c.set_source_rgba(1, 1, 1, a); c.arc(x, y, 26, 0, 6.3); c.fill()

def lineas_vel(F, t, k, col=CIAN, n=22, y0=850, y1=1300):
    if k <= 0: return
    rr = np.random.default_rng(9)
    for i in range(n):
        y = float(rr.uniform(y0, y1)); ln = float(rr.uniform(160, 420)); sp = float(rr.uniform(1400, 2400))
        x = (float(rr.uniform(0, W + 600)) - t * sp) % (W + 600) - 300
        for cc, w, al in ((F.c, 6, 0.8), (F.g, 16, 0.6)):
            cc.set_source_rgba(*col[:3], al * k); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            cc.move_to(x, y); cc.line_to(x + ln, y); cc.stroke()

# ---------- escenas ----------
CX, CY = 640, 1060   # centro del contador del gancho (fuera de y 300-820 y de la zona de la mascota)

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, luz=ORO)
    if final:
        t0 = ini(8); tc = tw(8, "cero")
    else:
        t0 = 0.0; tc = tw(0, "cero")
    F.save(); camf(F, zoom=lerp(1.0, 1.06, ease((t - t0) / 2.4)), cx=CX, cy=CY)
    # estrella que cae y rebota desde el cuadro 0
    fall = t - t0
    yb = CY - 40 - abs(math.cos(fall * 4.2)) * 90 * max(0.3, 1 - fall / 2.5)
    # contador: "70" que tiembla y se derrumba a "0" en "cero"
    q = (t - tc + 0.12) / 0.32
    if q < 0:
        shake = 6 * math.sin(t * 40) * min(1, max(0, (t - (tc - 0.9)) / 0.9))
        numero(F, CX + shake, CY + 120, "70", 420, col=ORO)
        estrella(F, CX - 330, yb, 85, rot=fall * 1.5)
    else:
        # el 7 se desploma y queda el 0 gigante en rojo
        k = min(1, q)
        numero(F, CX - 120 - 60 * k, CY + 120 + 600 * k * k, "7", 420, col=ORO, a=max(0, 1 - k), rot=-0.9 * k)
        numero(F, CX, CY + 120, "0", 420 * min(1.15, back(q)), col=ROJO)
        estrella(F, CX - 330 - 150 * k, yb + 500 * k * k, 85, rot=fall * 1.5 + k * 3, a=max(0, 1 - k))
        if not final: chispa(F, CX, CY + 120, min(1, max(0.01, (t - tc) / 0.6)), col=ROJO, n=16)
    F.restore()
    if final:
        chip(F, W / 2, CHIP_Y, "70 ★ → 0 ★" if t < tc - 0.1 else "SIN UNA ESTRELLA", 84, col=ORO if t < tc - 0.1 else ROJO, k=back((t - t0) / 0.3))
        flash(F, t, t0, d=0.18)

def esc_B(F, t, lt, e):
    tes = tw(1, "escalera")
    fondo(F, t, top=hx("06081A"), bot=hx("1A2460"), luz=CIAN)
    if t < tes - 0.1:
        # toma 1: cartel de piedra con la estrella y el 70
        k = back(lt / 0.4)
        F.save(); camf(F, zoom=lerp(1.0, 1.05, lt / 1.5), cx=640, cy=1080)
        cartel(F, 640, 1080, 0.95 * min(1.08, k), t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "EL JUEGO TE AVISA", 82, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: zoom fuerte al 70 y la escalera asoma detrás
        lt2 = t - tes + 0.1
        escalera(F, 640, 1300, 760, (t * 0.4) % 1, a=min(1, lt2 / 0.3))
        zz = lerp(1.0, 1.2, ease(lt2 / 0.5))
        F.save(); camf(F, zoom=zz, cx=640, cy=1120)
        numero(F, 640, 1130, "70", 300, col=ORO)
        estrella(F, 640, 950, 70, rot=t)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "LA ESCALERA FINAL", ORO, back(lt2 / 0.3), size=74)

def esc_C(F, t, lt, e):
    tnu = tw(2, "nunca")
    fondo(F, t, top=hx("040818"), bot=hx("101C4C"), luz=PIEDRA)
    if t < tnu - 0.1:
        # toma 1: la escalera en perspectiva, la cámara sube
        F.save(); camf(F, zoom=lerp(1.0, 1.1, ease(lt / 1.6)), cx=640, cy=lerp(1150, 1050, ease(lt / 1.6)))
        escalera(F, 640, 1420, 640, (lt * 0.9) % 1)
        F.restore()
        chip(F, W / 2, CHIP_Y, "MENOS DE 70", 96, col=ORO, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: el símbolo de infinito se dibuja encima de la escalera
        lt2 = t - tnu + 0.1
        escalera(F, 640, 1420, 640, (t * 1.6) % 1, a=0.7)
        p = ease(lt2 / 0.7)
        c = F.c
        for cc, w, al in ((F.g, 60, 0.7), (c, 34, 1)):
            cc.save(); cc.translate(640, 1010); cc.scale(1, 0.55)
            cc.set_source_rgba(*CIAN[:3], al); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            npt = max(2, int(120 * p))
            for i in range(npt):
                u = i / 119 * 2 * math.pi
                x = 260 * math.cos(u) / (1 + math.sin(u) ** 2); y = 260 * math.sin(u) * math.cos(u) / (1 + math.sin(u) ** 2) * 1.6
                (cc.move_to if i == 0 else cc.line_to)(x, y)
            cc.stroke(); cc.restore()
        chip(F, W / 2, CHIP_Y, "ESCALERA INFINITA", 84, col=CIAN, k=back(lt2 / 0.3))

def esc_D(F, t, lt, e):
    tno = tw(3, "no")
    fondo(F, t, top=hx("060616"), bot=hx("1E1650"), luz=CIAN)
    # la escalera corre bajo la criatura, que trota y no avanza
    escalera(F, 640, 1460, 700, (t * 1.8) % 1)
    paso = abs(math.sin(t * 9))
    cara = "concentrado" if t < tno - 0.1 else "mareado"
    criatura(F, 640, 1400 - 25 * paso, tam=320, col="coral", forma="frijol", cara=cara, t=t, k=back(lt / 0.4), salto=0.3 * paso, semilla=4)
    # contador de escalones que vuelve a 1
    n = 1 + int((t - ini(3)) * 6) % 9 if t < tno - 0.1 else 1
    col = BLANCO if t < tno - 0.1 else ROJO
    etiqueta(F, W / 2, CHIP_Y, f"ESCALÓN {n}", col, back((lt - 0.1) / 0.3), size=84, fg=TINTA if t < tno - 0.1 else BLANCO)
    if t >= tno - 0.1: chispa(F, W / 2, CHIP_Y, min(1, max(0.01, (t - tno + 0.1) / 0.5)), col=ROJO, n=12)

def esc_E(F, t, lt, e):
    tes = tw(4, "estrellas")
    if t < tes - 0.1:
        # toma 1: calendario que pasa semanas
        fondo(F, t, top=hx("0A0A1C"), bot=hx("26204A"), luz=ROJO)
        hoja = 1 + int(lt * 5)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt), cx=640, cy=1080, rot=0.03 * math.sin(t * 3))
        calendario(F, 640, 1060, 0.95 * min(1.08, back(lt / 0.35)), hoja)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SEMANAS DE JUEGO", 84, col=ORO, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: el frasco se llena de estrellas
        fondo(F, t, top=hx("061226"), bot=hx("103C66"), luz=ORO)
        lt2 = t - tes + 0.1
        frasco(F, 640, 1160, 1.0 * min(1.06, back(lt2 / 0.35)), ease(lt2 / 1.6), t)
        destellos(F, 640, 1080, t, n=10, rad=330, k=min(1, lt2), col=ORO)
        chip(F, W / 2, CHIP_Y, "ESTRELLA POR ESTRELLA", 74, col=ORO, k=back(lt2 / 0.3))

def esc_F(F, t, lt, e):
    tll = tw(5, "llegan")
    fondo(F, t, top=hx("2A0006"), bot=hx("9A0E1C"), luz=ORO, estrellas=False)
    if t < tll - 0.1:
        # toma 1 (el cambio más fuerte): fondo rojo y frasco vacío con 0
        k = back(lt / 0.35)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.4)), cx=640, cy=1080, rot=0.012 * math.sin(t * 30) * max(0, 1 - lt))
        frasco(F, 640, 1230, 1.0 * min(1.06, k), 0, t, vacio_txt="0")
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "SPEEDRUN", BLANCO, back((lt - 0.1) / 0.3), size=92)
    else:
        # toma 2: cronómetro: menos de 7 minutos
        lt2 = t - tll + 0.1
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt2 / 0.4)), cx=640, cy=1060)
        cronometro(F, 640, 1060, 200 * min(1.06, back(lt2 / 0.35)), min(0.95, lt2 / 1.6), t, "MENOS DE 7 MIN")
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "CERO ESTRELLAS", ORO, back(lt2 / 0.3), size=84)

def esc_G(F, t, lt, e):
    ten = tw(6, "En"); tto = tw(6, "tope")
    if t < ten - 0.1:
        # toma 1: la criatura salta de espaldas, con flechas hacia atrás
        fondo(F, t, top=hx("04101E"), bot=hx("0C3A5A"), luz=CIAN)
        ph = (lt * 1.6) % 1
        x = 760 - 160 * ph
        criatura(F, x, 1390 - 110 * math.sin(ph * math.pi), tam=300, col="menta", forma="bola", cara="concentrado", t=t,
                 k=back(lt / 0.4), salto=0.4 * math.sin(ph * math.pi), semilla=1)
        c = F.c
        for i in range(3):
            xx = 470 - i * 70; a = 0.4 + 0.6 * ((ph + i * 0.3) % 1)
            c.set_source_rgba(*ORO[:3], a); c.move_to(xx, 1150); c.line_to(xx + 60, 1100); c.line_to(xx + 60, 1200); c.close_path(); c.fill()
        chip(F, W / 2, CHIP_Y, "SALTO DE ESPALDAS", 82, col=CIAN, k=back((lt - 0.1) / 0.3))
    elif t < tto - 0.1:
        # toma 2: cartucho genérico gris (versión original)
        fondo(F, t, top=hx("0A0A14"), bot=hx("262A44"), luz=ORO)
        lt2 = t - ten + 0.1
        k = back(lt2 / 0.4); c = F.c
        c.save(); c.translate(640, 1080); c.rotate(0.06 * math.sin(t * 2)); s = 1.1 * min(1.08, k); c.scale(s, s)
        c.move_to(-240, -200); c.line_to(240, -200); c.line_to(240, 160); c.line_to(200, 200); c.line_to(-200, 200); c.line_to(-240, 160); c.close_path()
        c.set_source(lgrad(-240, -200, 240, 200, [(0, (0.72, 0.74, 0.8, 1)), (1, (0.36, 0.38, 0.46, 1))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(9); c.stroke()
        rrect(c, -170, -150, 340, 220, 18); c.set_source_rgba(*N2[:3], 1); c.fill()
        c.restore()
        estrella(F, 640, 1040, 70 * min(1, max(0, k)), rot=t)
        chip(F, W / 2, CHIP_Y, "CARTUCHO ORIGINAL", 82, col=ORO, k=back(lt2 / 0.3))
    else:
        # toma 3: velocímetro que se pasa del tope
        fondo(F, t, top=hx("1E0410"), bot=hx("5A0A2A"), luz=ROJO, estrellas=False)
        lt3 = t - tto + 0.1
        v = 0.3 + 1.1 * ease(lt3 / 0.9) + 0.03 * math.sin(t * 40)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt3 / 0.4)), cx=640, cy=1150, rot=0.01 * math.sin(t * 35))
        velocimetro(F, 640, 1220, 330, v)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "SIN TOPE", ROJO, back(lt3 / 0.3), size=100, fg=BLANCO)

def esc_H(F, t, lt, e):
    tar = tw(7, "arriba")
    if t < tar - 0.1:
        # toma 1: sale disparado y atraviesa la escalera
        fondo(F, t, top=hx("040A1C"), bot=hx("10285A"), luz=CIAN)
        escalera(F, 640, 1460, 700, (t * 4.0) % 1, a=0.85)
        lineas_vel(F, t, min(1, lt / 0.3))
        p = (lt * 0.9) % 1
        criatura(F, lerp(980, 520, ease(min(1, lt / 0.6))), 1370 - 60 * p, tam=280, col="menta", forma="bola", cara="sorpresa", t=t,
                 k=back(lt / 0.35), salto=0.5, semilla=1)
        chip(F, W / 2, CHIP_Y, "ATRAVIESA EL FINAL", 80, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: arriba, con el contador de estrellas en 0
        fondo(F, t, top=hx("0A0820"), bot=hx("2C1A60"), luz=ORO)
        lt2 = t - tar + 0.1
        c = F.c
        rrect(c, 300, 1290, 680, 50, 16); c.set_source_rgba(*PIEDRA[:3], 1); c.fill()
        criatura(F, 700, 1290, tam=360, col="menta", forma="bola", cara="feliz", t=t, k=back(lt2 / 0.35), aura=0.6, semilla=1)
        estrella(F, 520, 930, 70, rot=t * 0.8)
        numero(F, 700, 940, "× 0", 150, col=BLANCO)
        chip(F, W / 2, CHIP_Y, "LLEGÓ ARRIBA", 92, col=ORO, k=back(lt2 / 0.3))

def gesto_m64(t):
    if t < ini(1) or tw(5, "llegan") <= t < ini(6) or tw(7, "arriba") <= t < ini(8): return "wow"
    if ini(3) <= t < ini(4) or ini(5) <= t < tw(5, "llegan"): return "duda"
    return "feliz"
usar_gestos(gesto_m64)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H,
           "I": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def _fondo_lleno_ok(fn, on=True):
    def f(F, t, lt, e):
        motor.FONDO_LLENO["on"] = on
        fn(F, t, lt, e)
    return f
ESCENAS = {k: _fondo_lleno_ok(v, True) for k, v in ESCENAS.items()}

# golpe de luz corto en cada toma nueva (se suma a la toma nueva, no la reemplaza)
CORTES_T = [ini(1), tw(1, "escalera") - 0.1, ini(2), tw(2, "nunca") - 0.1, ini(3), tw(3, "no") - 0.1, ini(4), tw(4, "estrellas") - 0.1,
            ini(5), tw(5, "llegan") - 0.1, ini(6), tw(6, "En") - 0.1, tw(6, "tope") - 0.1, ini(7), tw(7, "arriba") - 0.1]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, col=(1, 0.97, 0.88), d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("boom", 0.02, 0.16)] + [("pop", 0.25 + 0.37 * n, 0.06, 1100) for n in range(int((tw(0, "cero") - 0.3) / 0.37))] + [("boom", tw(0, "cero"), 0.16)]
    ev += [("whoosh", ini(1), 0.14), ("ding", tw(1, "avisa"), 0.12, 1175), ("whoosh", tw(1, "escalera") - 0.1, 0.14), ("boom", voz[1]["pal"][-1][1], 0.12),
           ("whoosh", ini(2), 0.12), ("ding", tw(2, "nunca"), 0.12, 880)]
    ev += [("pop", ini(3) + 0.17 * n, 0.04, 700 + 40 * (n % 9)) for n in range(int((tw(3, "no") - ini(3)) / 0.17))] + [("buzz", tw(3, "no"), 0.14)]
    ev += [("whoosh", ini(4), 0.12)] + [("pop", tw(4, "estrellas") + 0.12 * n, 0.05, 1200 + 30 * n) for n in range(10)]
    ev += [("boom", ini(5), 0.16), ("ding", tw(5, "llegan"), 0.12, 988), ("pop", tw(5, "siete"), 0.12, 600),
           ("whoosh", ini(6), 0.12), ("pew", tw(6, "saltar"), 0.12), ("whoosh", tw(6, "En") - 0.1, 0.12), ("boom", tw(6, "tope"), 0.16),
           ("whoosh", ini(7), 0.16), ("whoosh", ini(7) + 0.5, 0.14), ("ding", tw(7, "arriba"), 0.16, 1318),
           ("boom", ini(8), 0.14), ("boom", tw(8, "cero"), 0.14), ("ding", voz[8]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
