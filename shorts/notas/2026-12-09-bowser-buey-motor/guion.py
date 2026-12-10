"""Short Pixel Diario 2026-12-09 (noche) — Bowser iba a ser un buey.
Guion de la cola (shorts/cola/2026-12-09-2-bowser-iba-a-ser-un-buey.md). Nada de Bowser, Mario, los Koopa, el rey buey
de la película ni logos: buey de caricatura propio dibujado a lápiz en una hoja, caparazón genérico, tortuguitas
genéricas, carrete, cartel con silueta de cuernos, caja sin marca.
Paleta "estudio de dibujo": azul tinta + verde azulado + naranja + lima (+ cian). Música "epico".
Gancho: cae una hoja de cuaderno con rebote y un lápiz dibuja solo la cabeza de buey.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en naranja.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Bowser, el villano de Mario, iba a ser un buey.", "Báuser, el villano de Mario, iba a ser un buey.", 1.0),
 ("B", "Es 1985, y Miyamoto dibuja al jefe final de Super Mario Bros.", "Es mil novecientos ochenta y cinco, y Miyamoto dibuja al jefe final de Súper Mario Bros.", 1.1),
 ("C", "Él quería al malo de una película de dibujos que le encantaba.", "Él quería al malo de una película de dibujos que le encantaba.", 1.08),
 ("D", "Alakazam el Grande, de 1960, donde el malo es un rey buey.", "Alakazam el Grande, de mil novecientos sesenta, donde el malo es un rey buey.", 1.06),
 ("E", "Así que lo dibujó con cabeza de buey… y cuerpo de tortuga.", "Así que lo dibujó con cabeza de buey... y cuerpo de tortuga.", 1.04),
 ("F", "Pero su compañero Takashi Tezuka dijo: eso es una tortuga.", "Pero su compañero Takashi Tezuka dijo: eso es una tortuga.", 1.06),
 ("G", "Y eso no es lo más raro: lo terminaron con las líneas de las tortugas del juego.", "Y eso no es lo más raro: lo terminaron con las líneas de las tortugas del juego.", 1.1),
 ("H", "El dibujante Yoichi Kotabe dice que en la caja todavía parece un buey.", "El dibujante Yóichi Kotabe dice que en la caja todavía parece un buey.", 1.08),
 ("I", "Mírale los cuernos: Bowser, el villano de Mario, iba a ser un buey.", "Mírale los cuernos: Báuser, el villano de Mario, iba a ser un buey.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "ese", "se", "le", "lo", "no", "te", "es",
         "su", "donde", "por", "si", "o", "iba", "ser", "dice", "parece", "dibuja", "quería", "terminaron", "dibujó", "mírale", "vio"}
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
    _s["grp"] = _ng

# cortes a mano: cada grupo cierra en puntuación o en una idea completa (nunca en "de", "que", "rey"…)
CORTES = [[5, 5], [2, 3, 3, 4], [4, 5, 3], [3, 2, 3, 4], [4, 4, 4], [3, 3, 4], [4, 3, 5, 5], [4, 5, 4], [3, 5, 5]]
for _s, _ct in zip(voz, CORTES):
    _fl = sum(_s["grp"], [])
    assert sum(_ct) == len(_fl), (_s["texto"], len(_fl))
    _ng, _i = [], 0
    for _n in _ct: _ng.append(_fl[_i:_i + _n]); _i += _n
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.04, 0.08, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.56, 0.14, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "BOWSER IBA A SER BUEY"
GANCHO["resalta"] = ["BUEY"]
GANCHO["col"] = hx("FF8A1F")

# ---------- paleta ----------
N1, N2, N3 = hx("06101F"), hx("0F2E3E"), hx("164A5A")
NAR, NAR2 = hx("FF8A1F"), hx("C2500A")
LIMA, LIMA2 = hx("A6FF3A"), hx("4FA61A")
CIAN = hx("3FE0FF")
ROSA = hx("FF5C8A")
AMA = hx("FFD93D")
PAPEL = hx("F3F1FF")
RAYA = hx("8FB2FF")
TINTA = hx("14112A")
CHIP_Y = 420

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def fondo(F, t, top=N1, bot=N2, luz=NAR, vel=1.0, gx=640, gy=1060):
    """estudio de noche: degradado azul tinta, foco de lámpara con haces inclinados y polvito de lápiz que flota"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.6, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 780, [(0, (*luz[:3], 0.32)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.save(); c.translate(gx, -200); c.rotate(0.06 * math.sin(t * 0.7))
    for i in range(5):
        a = -0.5 + i * 0.25 + 0.03 * math.sin(t * 1.3 + i)
        c.move_to(0, 0); c.line_to(2400 * math.sin(a - 0.05), 2400 * math.cos(a - 0.05)); c.line_to(2400 * math.sin(a + 0.05), 2400 * math.cos(a + 0.05)); c.close_path()
        c.set_source_rgba(*luz[:3], 0.05); c.fill()
    c.restore()
    rr = np.random.default_rng(31)
    for i in range(50):
        x0, y0 = rr.uniform(0, W), rr.uniform(0, H)
        x = (x0 + t * 14 * vel * (1 + i % 3)) % W
        y = (y0 - t * 9 * vel) % H
        c.set_source_rgba(1, 1, 1, 0.14 + 0.16 * math.sin(t * 3 + i)); c.arc(x, y, 1.5 + i % 3, 0, 6.3); c.fill()

# ---------- trazos a lápiz que se dibujan solos ----------
def _largo(c):
    L, prev = 0.0, None
    for tipo, pts in c.copy_path_flat():
        if tipo == cairo.PATH_MOVE_TO: prev = pts
        elif tipo == cairo.PATH_LINE_TO and prev:
            L += math.dist(prev, pts); prev = pts
    return L

def trazo_q(c, construir, q, lw=9, col=TINTA, a=1.0):
    if q <= 0: return
    c.new_path(); construir(c)
    L = _largo(c) + 1
    if q < 1: c.set_dash([L * q, L + 50])
    c.set_source_rgba(*col[:3], a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke(); c.set_dash([])

def _cabeza(c): c.move_to(-110, -60); c.curve_to(-135, 60, -70, 150, 0, 150); c.curve_to(70, 150, 135, 60, 110, -60); c.curve_to(80, -125, -80, -125, -110, -60); c.close_path()
def _cuerno_i(c): c.move_to(-90, -88); c.curve_to(-170, -100, -205, -165, -160, -225); c.curve_to(-150, -175, -120, -135, -62, -108)
def _cuerno_d(c): c.move_to(90, -88); c.curve_to(170, -100, 205, -165, 160, -225); c.curve_to(150, -175, 120, -135, 62, -108)
def _orejas(c):
    c.move_to(-112, -40); c.curve_to(-170, -55, -185, -10, -128, 4)
    c.move_to(112, -40); c.curve_to(170, -55, 185, -10, 128, 4)
def _hocico(c): c.save(); c.translate(0, 88); c.scale(1, 0.55); c.arc(0, 0, 78, 0, 6.3); c.restore()
def _ojos(c):
    c.move_to(-40, -10); c.arc(-46, -10, 6, 0, 6.3)
    c.move_to(52, -10); c.arc(46, -10, 6, 0, 6.3)
    c.move_to(-70, -42); c.line_to(-22, -32); c.move_to(70, -42); c.line_to(22, -32)
def _narices(c):
    c.move_to(-22, 88); c.arc(-28, 88, 6, 0, 6.3); c.move_to(34, 88); c.arc(28, 88, 6, 0, 6.3)
TRAZOS_BUEY = [_cabeza, _cuerno_i, _cuerno_d, _orejas, _hocico, _ojos, _narices]

def cabeza_buey(F, x, y, s, q=1.0, color=1.0, rot=0.0, t=0.0, a=1.0):
    """buey de caricatura propio (cabeza redonda, cuernos curvos, hocico); q 0..1 = cuánto lleva dibujado"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if color > 0:
        _cabeza(c); c.set_source_rgba(*hx("FFE3C2")[:3], color * a); c.fill()
        _cuerno_i(c); c.close_path(); c.set_source_rgba(*NAR[:3], color * a); c.fill()
        _cuerno_d(c); c.close_path(); c.set_source_rgba(*NAR[:3], color * a); c.fill()
        _hocico(c); c.set_source_rgba(*ROSA[:3], 0.85 * color * a); c.fill()
    n = len(TRAZOS_BUEY)
    for i, fn in enumerate(TRAZOS_BUEY):
        trazo_q(c, fn, q * n - i, lw=9 if i else 11, a=a)
    c.restore()

def caparazon(F, x, y, s, q=1.0, color=1.0, t=0.0, a=1.0):
    """caparazón genérico: domo con placas hexagonales y patitas"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    def domo(cc): cc.move_to(-170, 40); cc.curve_to(-170, -150, 170, -150, 170, 40); cc.close_path()
    def placas(cc):
        for px, py in ((-90, -20), (0, -55), (90, -20), (-45, 25), (45, 25)):
            for k in range(7):
                ang = k * math.pi / 3
                (cc.move_to if k == 0 else cc.line_to)(px + 34 * math.cos(ang), py + 30 * math.sin(ang))
    def patas(cc):
        for px in (-120, 120):
            cc.move_to(px - 22, 40); cc.line_to(px - 22, 80); cc.line_to(px + 22, 80); cc.line_to(px + 22, 40)
    if color > 0:
        domo(c); c.set_source(lgrad(-170, -150, 170, 40, [(0, (*mezcla(LIMA, (1, 1, 1, 1), 0.35)[:3], color * a)), (1, (*LIMA2[:3], color * a))])); c.fill()
    for i, fn in enumerate((domo, placas, patas)):
        trazo_q(c, fn, q * 3 - i, lw=9, a=a)
    c.restore()

def hoja(F, x, y, w, h, rot=0.0, sx=1.0, a=1.0):
    """hoja de cuaderno: papel claro, renglones azules y margen rojo"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, 1)
    F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(sx, 1); F.g.set_source_rgba(*NAR[:3], 0.35 * a); rrect(F.g, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 22); F.g.fill(); F.g.restore()
    rrect(c, -w / 2, -h / 2, w, h, 16); c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (1, 1, 1, a)), (1, (*mezcla(PAPEL, RAYA, 0.25)[:3], a))])); c.fill()
    c.set_line_width(3)
    yy = -h / 2 + 60
    while yy < h / 2 - 10:
        c.set_source_rgba(*RAYA[:3], 0.55 * a); c.move_to(-w / 2 + 10, yy); c.line_to(w / 2 - 10, yy); c.stroke(); yy += 44
    c.set_source_rgba(*ROSA[:3], 0.8 * a); c.move_to(-w / 2 + 70, -h / 2 + 6); c.line_to(-w / 2 + 70, h / 2 - 6); c.stroke()
    for k in range(int(h // 90)):
        c.set_source_rgba(*N1[:3], a); c.arc(-w / 2 + 34, -h / 2 + 50 + k * 90, 10, 0, 6.3); c.fill()
    c.restore()

def lapiz(F, x, y, rot=-0.7, s=1.0, a=1.0):
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, 0); c.line_to(34, -14); c.line_to(34, 14); c.close_path(); c.set_source_rgba(*mezcla(NAR, (1, 1, 1, 1), 0.5)[:3], a); c.fill()
    c.move_to(0, 0); c.line_to(12, -5); c.line_to(12, 5); c.close_path(); c.set_source_rgba(*TINTA[:3], a); c.fill()
    rrect(c, 34, -14, 220, 28, 4); c.set_source(lgrad(0, -14, 0, 14, [(0, (*AMA[:3], a)), (1, (*NAR2[:3], a))])); c.fill()
    rrect(c, 254, -14, 40, 28, 8); c.set_source_rgba(*ROSA[:3], a); c.fill()
    c.restore()

def punta_lapiz(q, x, y, s):
    """dónde va la punta del lápiz mientras dibuja (recorre la cabeza)"""
    ang = q * 6.3 * 1.4
    return x + s * 120 * math.cos(ang), y + s * (-20 + 110 * math.sin(ang))

def carrete(F, x, y, r, t, a=1.0, giro=1.0):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 2.2 * giro)
    F.g.set_source_rgba(*CIAN[:3], 0.4 * a); F.g.arc(x, y, r * 1.15, 0, 6.3); F.g.fill()
    c.arc(0, 0, r, 0, 6.3); c.set_source(lgrad(-r, -r, r, r, [(0, (0.85, 0.9, 1, a)), (1, (0.35, 0.42, 0.6, a))])); c.fill()
    for k in range(5):
        ang = k * 2 * math.pi / 5
        c.set_source_rgba(*N1[:3], a); c.arc(r * 0.55 * math.cos(ang), r * 0.55 * math.sin(ang), r * 0.22, 0, 6.3); c.fill()
    c.set_source_rgba(*N1[:3], a); c.arc(0, 0, r * 0.12, 0, 6.3); c.fill()
    c.restore()

def silueta_cuernos(F, x, y, s, col=N1, a=1.0, corona_k=0.0, t=0.0):
    """silueta genérica de un villano grandote con cuernos (sin rasgos de nadie)"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-150, 220); c.curve_to(-170, 40, -120, -40, -70, -60); c.curve_to(-80, -140, 80, -140, 70, -60)
    c.curve_to(120, -40, 170, 40, 150, 220); c.close_path()
    _cuerno_i(c); c.close_path(); _cuerno_d(c); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill()
    c.set_source_rgba(*NAR[:3], a); c.arc(-30, -95, 9, 0, 6.3); c.fill(); c.arc(30, -95, 9, 0, 6.3); c.fill()
    if corona_k > 0:
        c.save(); c.translate(0, -150 - 260 * (1 - min(1, corona_k))); c.scale(min(1.15, corona_k), min(1.15, corona_k))
        c.move_to(-60, 20); c.line_to(-60, -30); c.line_to(-30, 0); c.line_to(0, -42); c.line_to(30, 0); c.line_to(60, -30); c.line_to(60, 20); c.close_path()
        c.set_source(lgrad(0, -42, 0, 20, [(0, (1, 0.95, 0.5, 1)), (1, (*AMA[:3], 1))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke()
        c.restore()
    c.restore()

def tortuguita(F, x, y, s, t, a=1.0, col=LIMA):
    """tortuguita genérica: caparazón redondo, cabecita con ojos, patitas que caminan"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    for n, px in enumerate((-40, 40)):
        c.set_source_rgba(*AMA[:3], a); rrect(c, px - 12, 22 + 6 * math.sin(t * 10 + n * 3), 24, 30, 8); c.fill()
    c.set_source_rgba(*AMA[:3], a); c.arc(70, -6 + 3 * math.sin(t * 6), 26, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, a); c.arc(78, -12, 8, 0, 6.3); c.fill()
    c.set_source_rgba(*TINTA[:3], a); c.arc(80, -12, 4, 0, 6.3); c.fill()
    c.move_to(-62, 30); c.curve_to(-62, -60, 62, -60, 62, 30); c.close_path()
    c.set_source(lgrad(-60, -60, 60, 30, [(0, mezcla(col, (1, 1, 1, 1), 0.35)), (1, mezcla(col, (0, 0, 0, 1), 0.3))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()
    c.set_source_rgba(*TINTA[:3], 0.5 * a); c.set_line_width(4)
    c.move_to(-30, 20); c.line_to(-20, -26); c.move_to(30, 20); c.line_to(20, -26); c.stroke()
    c.restore()

def globo(F, x, y, w, h, k, cola=(60, 120)):
    if k <= 0: return
    c = F.c; c.save(); c.translate(x, y); c.scale(min(1.12, k), min(1.12, k))
    rrect(c, -w / 2, -h / 2, w, h, 50); c.move_to(-30, h / 2 - 2); c.line_to(cola[0], h / 2 + cola[1]); c.line_to(30, h / 2 - 2)
    c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.restore()

def etiqueta(F, x, y, txt, col, k, size=58):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*TINTA[:3], 1))
    c.restore()

def sello(F, x, y, txt, k, col=NAR, rot=-0.12, size=210):
    if k <= 0: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    font(c, size); w = c.text_extents(txt).x_advance + 120
    rrect(c, -w / 2, -size * 0.66, w, size * 1.32, 30); c.set_source_rgba(*col[:3], 1); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(12); c.stroke()
    texto(c, txt, 0, 6, size, (*TINTA[:3], 1))
    c.restore()

def castillo(F, x, y, s, col=N3, a=1.0):
    """castillo genérico en silueta con ventanas encendidas"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col[:3], a)
    c.rectangle(-200, -160, 400, 160); c.fill()
    for px in (-200, -40, 120):
        c.rectangle(px, -300, 80, 300); c.fill()
        for k in range(3): c.rectangle(px + k * 30, -330, 20, 30); c.fill()
    c.set_source_rgba(*AMA[:3], a)
    for px, py in ((-170, -240), (-10, -240), (150, -240), (-60, -90), (40, -90)):
        c.rectangle(px, py, 22, 34); c.fill()
    c.restore()

# ---------- escenas ----------
HX, HY = 610, 1075   # centro de la hoja del gancho (fuera de y 300-820 y de la zona de la mascota)

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, vel=1.3)
    caida = 1.0 if final else back(lt / 0.4)
    y = lerp(HY + 320, HY, min(1.08, caida)) if not final else HY
    rot = lerp(-0.18, -0.03, min(1, caida)) + 0.01 * math.sin(t * 2)
    z = lerp(1.0, 1.06, ease(lt / 2.0))
    tcu = tw(8, "cuernos") if final else None
    if final:
        zc = ease((t - tcu) / 0.5) if t >= tcu else 0
        z = lerp(1.0, 1.45, zc)
    F.save(); camf(F, zoom=z, cx=HX, cy=lerp(HY, HY - 110, ease((t - tcu) / 0.5)) if final and t >= tcu else HY, rot=0)
    hoja(F, HX, y, 560, 450, rot=rot)
    q = 1.0 if final else min(1, 0.22 + lt / 1.3)
    cabeza_buey(F, HX, y + 30, 0.8, q=q, color=ease((lt - 1.2) / 0.4) if not final else 1.0, rot=rot)
    if not final and q < 1:
        px, py = punta_lapiz(q, HX, y + 30, 0.8)
        lapiz(F, px, py, rot=-0.7)
    if final and t >= tcu:
        for sx in (-1, 1):
            F.g.set_source_rgba(*NAR[:3], 0.7 * (0.6 + 0.4 * math.sin(t * 9))); F.g.arc(HX + sx * 150, y + 30 - 170, 60, 0, 6.3); F.g.fill()
    F.restore()
    if final:
        if t < tcu:
            chip(F, W / 2, CHIP_Y, "PRIMER BOCETO", 86, col=NAR, k=back((t - ini(8)) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "EL PLAN ORIGINAL", 82, col=LIMA, k=back((t - tcu) / 0.3))
        flash(F, t, ini(8), d=0.18)

def esc_B(F, t, lt, e):
    t85 = tw(1, "1985"); tmi = tw(1, "Miyamoto")
    if t < tmi - 0.1:
        # toma 1: sello 1985 sobre un castillo genérico de noche
        fondo(F, t, top=hx("07122A"), bot=hx("1B2F6A"), luz=AMA, vel=0.6)
        F.save(); camf(F, zoom=lerp(1.0, 1.08, lt / 2), cx=600, cy=1150)
        castillo(F, 620, 1360, 1.15, col=hx("223E7A"))
        F.restore()
        sello(F, W / 2 + 40, 1020, "1985", back((t - t85 + 0.05) / 0.35))
        if t >= t85 - 0.05: chispa(F, W / 2 + 40, 1020, (t - t85) / 0.6, col=NAR, n=14)
        if t < t85 - 0.05:
            chip(F, W / 2, CHIP_Y, "¿CUÁNDO?", 90, col=CIAN, k=back((t - ini(1)) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "HACE 41 AÑOS", 84, col=NAR, k=back((t - t85) / 0.3))
    else:
        # toma 2: mesa de dibujo, hoja en blanco y el lápiz que empieza a moverse
        fondo(F, t, top=N1, bot=N3, luz=NAR, vel=1.0)
        lt2 = t - tmi + 0.1
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt2 / 0.5)), cx=620, cy=1100)
        c = F.c
        c.move_to(330, 1440); c.line_to(940, 1440); c.line_to(880, 860); c.line_to(390, 860); c.close_path()
        c.set_source(lgrad(0, 860, 0, 1440, [(0, (*N3[:3], 1)), (1, (*N2[:3], 1))])); c.fill_preserve()
        c.set_source_rgba(*CIAN[:3], 0.7); c.set_line_width(6); c.stroke()
        hoja(F, 635, 1130, 430, 470, rot=0.04)
        castillo(F, 635, 1330, 0.55, col=hx("2A5070"))
        q = min(1, lt2 / 1.2)
        def garabato(cc):
            for k in range(14): (cc.move_to if k == 0 else cc.line_to)(520 + k * 17, 990 + 30 * math.sin(k * 1.3))
        trazo_q(c, garabato, q, lw=8)
        lapiz(F, 520 + 17 * 13 * q, 990 + 30 * math.sin(13 * q * 1.3) , rot=-0.8)
        F.restore()
        chip(F, W / 2, CHIP_Y, "EL ÚLTIMO RIVAL", 80, col=LIMA, k=back(lt2 / 0.3))

def esc_C(F, t, lt, e):
    tpe = tw(2, "película"); ten = tw(2, "encantaba")
    if t < tpe - 0.1:
        # toma 1: carrete gigante que entra girando
        fondo(F, t, top=hx("060B22"), bot=hx("1E1650"), luz=CIAN, vel=1.0)
        k = back(lt / 0.4)
        carrete(F, 620, 1080, 260 * min(1.1, k), t, giro=2.0)
        chip(F, W / 2, CHIP_Y, "SU MALO FAVORITO", 80, col=CIAN, k=back((t - tw(2, "malo")) / 0.3)) if t >= tw(2, "malo") - 0.2 else None
    else:
        # toma 2: el carrete proyecta luz sobre una pantalla con una silueta que parpadea
        fondo(F, t, top=hx("060B22"), bot=hx("2A1240"), luz=NAR, vel=1.0)
        lt2 = t - tpe + 0.1
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt2 / 0.5)), cx=620, cy=1080)
        c = F.c
        c.move_to(460, 1180); c.line_to(900, 880); c.line_to(900, 1300); c.close_path()
        c.set_source(lgrad(460, 0, 900, 0, [(0, (1, 0.95, 0.75, 0.55)), (1, (1, 0.95, 0.75, 0.12))])); c.fill()
        rrect(c, 640, 860, 300, 460, 18); c.set_source_rgba(0.95, 0.93, 1, 0.92); c.fill()
        silueta_cuernos(F, 790, 1120, 0.55, col=TINTA, a=0.75 + 0.25 * math.sin(t * 20))
        carrete(F, 470, 1180, 120, t, giro=3.0)
        F.restore()
        if t >= ten - 0.1:
            for n in range(3):
                kk = back((t - ten - 0.1 * n) / 0.3)
                if kk > 0:
                    c = F.c; c.save(); c.translate(420 + n * 110, 940 - 20 * n + 10 * math.sin(t * 5 + n)); c.scale(kk * 0.8, kk * 0.8)
                    c.move_to(0, 30); c.curve_to(-60, -10, -30, -60, 0, -25); c.curve_to(30, -60, 60, -10, 0, 30)
                    c.set_source_rgba(*ROSA[:3], 1); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke(); c.restore()
        chip(F, W / 2, CHIP_Y, "ANIMACIÓN JAPONESA", 74, col=NAR, k=back(lt2 / 0.3))

def esc_D(F, t, lt, e):
    t60 = tw(3, "1960"); tre = tw(3, "rey")
    if t < tre - 0.1:
        # toma 1: cartel de cine genérico con la silueta y el año
        fondo(F, t, top=hx("12061C"), bot=hx("3A1236"), luz=ROSA, vel=0.8)
        k = back(lt / 0.35)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2.5), cx=620, cy=1120)
        c = F.c; c.save(); c.translate(620, 1130); c.scale(min(1.1, k), min(1.1, k)); c.rotate(0.03 * math.sin(t * 2))
        rrect(c, -260, -300, 520, 600, 20); c.set_source(lgrad(0, -300, 0, 300, [(0, (*hx("FFB347")[:3], 1)), (1, (*ROSA[:3], 1))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10); c.stroke()
        for kk in range(10):
            c.set_source_rgba(1, 1, 1, 0.9 if (kk + int(t * 6)) % 2 else 0.4); c.arc(-230 + kk * 51, -275, 9, 0, 6.3); c.fill()
        c.restore()
        silueta_cuernos(F, 620, 1100, 0.85 * min(1.1, k), col=TINTA)
        if t >= t60 - 0.1:
            sello(F, 620, 1360, "1960", back((t - t60 + 0.1) / 0.3), col=AMA, rot=0.06, size=120)
        F.restore()
        if t >= t60 - 0.1:
            chip(F, W / 2, CHIP_Y, "HACE 66 AÑOS", 84, col=AMA, k=back((t - t60 + 0.1) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "EN EL CINE", 90, col=ROSA, k=back((t - ini(3)) / 0.3))
    else:
        # toma 2: zoom a la silueta y cae la corona
        fondo(F, t, top=hx("1A0A06"), bot=hx("5A2A08"), luz=AMA, vel=1.2)
        lt2 = t - tre + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.25, ease(lt2 / 0.5)), cx=620, cy=1080)
        silueta_cuernos(F, 620, 1160, 1.15, col=TINTA, corona_k=back((lt2 - 0.1) / 0.4))
        F.restore()
        destellos(F, 620, 900, t, n=10, rad=240, k=min(1, lt2 / 0.3), col=AMA)
        chip(F, W / 2, CHIP_Y, "CUERNOS Y CORONA", 80, col=AMA, k=back(lt2 / 0.3))

def esc_E(F, t, lt, e):
    tcu = tw(4, "cuerpo"); tto = tw(4, "tortuga")
    fondo(F, t, top=N1, bot=hx("123F3A"), luz=LIMA, vel=0.9)
    pan = ease((t - tcu) / 0.6) if t >= tcu else 0.0
    F.save(); camf(F, zoom=lerp(1.12, 1.0, pan), cx=620, cy=lerp(1020, 1150, pan))
    hoja(F, 620, 1150, 560, 640, rot=0.02)
    cabeza_buey(F, 620, 1010, 0.62, q=1.0, color=1.0)
    qc = min(1, (t - tcu) / 0.9) if t >= tcu else 0
    caparazon(F, 620, 1330, 0.95, q=qc, color=ease((t - tto) / 0.4) if t >= tto else 0)
    if 0 < qc < 1:
        lapiz(F, 620 - 170 + 340 * qc, 1300 - 60 * math.sin(qc * 3.1), rot=-0.7)
    F.restore()
    if t >= tto:
        chip(F, W / 2, CHIP_Y, "MITAD Y MITAD", 88, col=LIMA, k=back((t - tto) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "ARRIBA: CUERNOS", 80, col=NAR, k=back((lt - 0.1) / 0.3))

def esc_F(F, t, lt, e):
    tdi = tw(5, "dijo"); tto = tw(5, "tortuga")
    # el cambio más fuerte: fondo verde y la hoja gira de golpe hacia la cámara
    fondo(F, t, top=hx("04210E"), bot=hx("0E5A2A"), luz=LIMA, vel=1.8)
    giro = math.cos(min(1, lt / 0.45) * math.pi * 2)
    F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.5)), cx=640, cy=1230, rot=(0.015 * math.sin(t * 40) if tto <= t < tto + 0.35 else 0))
    hoja(F, 640, 1240, 520, 470, rot=-0.04, sx=max(0.05, abs(giro)))
    if abs(giro) > 0.3:
        c = F.c; c.save(); c.translate(640, 1240); c.scale(abs(giro), 1); c.translate(-640, -1240)
        cabeza_buey(F, 640, 1160, 0.46, q=1.0, color=1.0)
        caparazon(F, 640, 1365, 0.72, q=1.0, color=1.0)
        c.restore()
    F.restore()
    flash(F, t, ini(5), col=(0.7, 1, 0.5))
    # globo de diálogo con un caparazón dibujado adentro (sin dibujar a la persona)
    if t >= tdi - 0.1:
        k = back((t - tdi + 0.1) / 0.35)
        globo(F, 520, 905, 400, 165, k, cola=(130, 70))
        if k > 0.3:
            caparazon(F, 520, 930, 0.5 * min(1.1, k), q=1.0, color=1.0)
    chip(F, W / 2, CHIP_Y, "UN SOLO COMENTARIO", 74, col=LIMA, k=back((t - tw(5, "Tezuka")) / 0.3)) if t >= tw(5, "Tezuka") - 0.2 else \
        chip(F, W / 2, CHIP_Y, "PERO…", 104, col=AMA, k=back((t - ini(5)) / 0.3))

def esc_G(F, t, lt, e):
    tra = tw(6, "raro"); tte = tw(6, "terminaron"); tli = tw(6, "líneas")
    if t < tte - 0.1:
        # toma 1: signos que rebotan sobre fondo naranja
        fondo(F, t, top=hx("2A1004"), bot=hx("7A3A0A"), luz=AMA, vel=1.0)
        for n in range(3):
            k = back((t - ini(6) - 0.15 * n) / 0.35)
            if k > 0:
                c = F.c; c.save(); c.translate(420 + n * 200, 1080 + 30 * math.sin(t * 4 + n)); c.rotate(0.15 * math.sin(t * 3 + n)); c.scale(k, k)
                texto(c, "!" if n == 1 else "?", 0, 0, 300, (*(CIAN if n == 1 else AMA)[:3], 1))
                c.restore()
        caparazon(F, 640, 1380, 0.6, q=1.0, color=1.0)
        chip(F, W / 2, CHIP_Y, "Y AÚN FALTA", 96, col=AMA, k=back((t - tra) / 0.3)) if t >= tra - 0.3 else None
    else:
        # toma 2: fila de tortuguitas y líneas que pasan de ellas al dibujo
        fondo(F, t, top=N1, bot=hx("123F3A"), luz=CIAN, vel=1.0)
        lt2 = t - tte + 0.1
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(lt2 / 0.5)), cx=630, cy=1120)
        xs = [400, 560, 720, 880]
        for n, x in enumerate(xs):
            k = back((lt2 - 0.12 * n) / 0.35)
            if k > 0: tortuguita(F, x - 20, 960 + 8 * math.sin(t * 6 + n), 0.75 * min(1.1, k), t + n)
        hoja(F, 640, 1300, 480, 300, rot=0.02)
        caparazon(F, 640, 1310, 0.8, q=1.0, color=1.0)
        if t >= tli - 0.2:
            pr = ease((t - tli + 0.2) / 0.7)
            c = F.c; c.save(); c.set_dash([16, 14], -t * 60); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_source_rgba(*CIAN[:3], 1)
            for x in xs:
                x0, y0, x1, y1 = x - 20, 1010, 640 + (x - 640) * 0.3, 1240
                c.move_to(x0, y0); c.line_to(lerp(x0, x1, pr), lerp(y0, y1, pr))
            c.stroke(); c.restore()
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "MISMA FAMILIA", CIAN, back(lt2 / 0.3), size=78)

def esc_H(F, t, lt, e):
    tca = tw(7, "caja"); tbu = tw(7, "buey")
    fondo(F, t, top=hx("0A0A26"), bot=hx("2A2470"), luz=NAR, vel=0.8)
    k = back(lt / 0.4)
    F.save(); camf(F, zoom=lerp(1.0, 1.1, eio(lt / 2.6)), cx=630, cy=1120)
    c = F.c; c.save(); c.translate(630, 1130); c.rotate(-0.06); c.scale(min(1.1, k), min(1.1, k))
    # caja genérica en perspectiva, sin logo
    c.move_to(250, -300); c.line_to(300, -260); c.line_to(300, 320); c.line_to(250, 300); c.close_path(); c.set_source_rgba(*NAR2[:3], 1); c.fill()
    rrect(c, -250, -300, 500, 600, 16); c.set_source(lgrad(-250, -300, 250, 300, [(0, (*hx("FFB347")[:3], 1)), (1, (*NAR[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10); c.stroke()
    for n in range(6):
        c.set_source_rgba(1, 1, 1, 0.8); c.arc(-200 + 80 * n, -250 + 15 * math.sin(n * 2), 8, 0, 6.3); c.fill()
    c.restore()
    silueta_cuernos(F, 630, 1150, 0.78 * min(1.1, k), col=TINTA)
    # lupa que viaja hacia los cuernos
    if t >= tca - 0.2:
        p = ease((t - tca + 0.2) / 0.8)
        lx, ly = lerp(860, 630 + 125, p), lerp(1380, 1150 - 150, p)
        F.g.set_source_rgba(*CIAN[:3], 0.5); F.g.arc(lx, ly, 120, 0, 6.3); F.g.fill()
        c = F.c; c.set_source_rgba(1, 1, 1, 0.18); c.arc(lx, ly, 95, 0, 6.3); c.fill()
        c.set_source_rgba(*CIAN[:3], 1); c.set_line_width(16); c.arc(lx, ly, 95, 0, 6.3); c.stroke()
        c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(lx + 70, ly + 70); c.line_to(lx + 150, ly + 150); c.stroke()
    F.restore()
    if t >= tbu - 0.15:
        chip(F, W / 2, CHIP_Y, "MIRA LA CARA", 90, col=NAR, k=back((t - tbu + 0.15) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "LA CAJA DE 1985", 82, col=CIAN, k=back((t - ini(7) - 0.1) / 0.3))

def gesto_bowser(t):
    if t < ini(1) or ini(5) <= t < ini(6) or ini(6) <= t < tw(6, "terminaron") or tw(3, "rey") <= t < ini(4): return "wow"
    if ini(2) <= t < tw(3, "rey") or ini(7) <= t < tw(7, "buey"): return "duda"
    return "feliz"
usar_gestos(gesto_bowser)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H,
           "I": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

# golpe de luz corto en cada toma nueva (el medidor y el ojo notan el corte)
CORTES_T = [ini(1), tw(1, "Miyamoto") - 0.1, ini(2), tw(2, "película") - 0.1, ini(3), tw(3, "1960") - 0.1, tw(3, "rey") - 0.1,
            ini(4), tw(4, "cuerpo"), ini(6), tw(6, "terminaron") - 0.1, tw(6, "líneas") - 0.2, ini(7), tw(7, "caja") - 0.2, tw(7, "buey") - 0.15]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, col=(1, 0.93, 0.85), d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("boom", 0.02, 0.16), ("whoosh", 0.05, 0.12), ("pop", 0.38, 0.12, 620), ("ding", tw(0, "buey"), 0.16, 1318),
          ("boom", tw(1, "1985"), 0.18), ("whoosh", tw(1, "Miyamoto") - 0.1, 0.16), ("pop", tw(1, "final"), 0.1, 800),
          ("whoosh", ini(2), 0.12), ("pop", tw(2, "malo"), 0.12, 700), ("whoosh", tw(2, "película") - 0.1, 0.16), ("ding", tw(2, "encantaba"), 0.12, 1175),
          ("pop", ini(3) + 0.05, 0.12, 540), ("boom", tw(3, "1960"), 0.14), ("whoosh", tw(3, "rey") - 0.1, 0.14), ("ding", tw(3, "buey"), 0.16, 1568),
          ("whoosh", ini(4), 0.12), ("pop", tw(4, "cuerpo"), 0.12, 600), ("ding", tw(4, "tortuga"), 0.14, 1318),
          ("buzz", ini(5), 0.12), ("whoosh", ini(5) + 0.05, 0.16), ("pop", tw(5, "dijo"), 0.14, 900), ("boom", tw(5, "tortuga"), 0.14),
          ("pop", ini(6) + 0.15, 0.12, 900), ("pop", ini(6) + 0.3, 0.12, 1000), ("pop", ini(6) + 0.45, 0.12, 1100),
          ("whoosh", tw(6, "terminaron") - 0.1, 0.16)] + [("pop", tw(6, "terminaron") + 0.12 * n, 0.1, 500 + 100 * n) for n in range(4)] + [
          ("ding", tw(6, "líneas"), 0.12, 988),
          ("whoosh", ini(7), 0.12), ("pew", tw(7, "caja"), 0.12), ("ding", tw(7, "buey"), 0.14, 1175),
          ("boom", ini(8), 0.14), ("ding", tw(8, "cuernos"), 0.14, 1568), ("ding", tw(8, "buey"), 0.18, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
