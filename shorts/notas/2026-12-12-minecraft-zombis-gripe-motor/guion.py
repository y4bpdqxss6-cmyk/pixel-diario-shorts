"""Short Pixel Diario 2026-12-12 (noche) — Los zombis de Minecraft suenan así por la gripe.
Guion de la cola (shorts/cola/2026-12-12-2-minecraft-zombis-con-gripe.md), recortado a 25-30 s (prueba corta: día par)
y con la segunda sorpresa (la manguera de las arañas) en el s 3-8. Nada del zombi, la araña, el Creeper, las texturas,
el logo ni la tipografía de Minecraft: criatura() inventada (frijol lima, cara mareada), araña hecha de ondas de sonido
(sin cara), objetos de estudio genéricos. Nada de fotos ni dibujos de Daniel Rosenfeld.
Paleta "noche tóxica": negro verdoso + lima + magenta (rojo solo en el giro). Música "misterio".
Gancho: la criatura entra tambaleándose soltando ondas verdes mientras un termómetro se dispara.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en lima.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Los zombis de Minecraft suenan así por culpa de una gripe.", "Los zombis de Máincraft suenan así por culpa de una gripe.", 1.06),
 ("B", "Y las arañas… son una manguera de agua.", "Y las arañas... son una manguera de agua.", 1.1),
 ("C", "Las dos cosas las hizo Daniel Rosenfeld, el compositor del juego.", "Las dos cosas las hizo Daniel Rósenfeld, el compositor del juego.", 1.14),
 ("D", "La manguera la grabó y la subió de tono en un sintetizador.", "La manguera la grabó y la subió de tono en un sintetizador.", 1.14),
 ("E", "Pero los zombis son todavía más raros.", "Pero los zombis son todavía más raros.", 1.1),
 ("F", "Para ellos no usó ningún truco.", "Para ellos no usó ningún truco.", 1.1),
 ("G", "Tenía una gripe horrible, la garganta destrozada… e hizo gárgaras frente al micrófono.", "Tenía una gripe horrible, la garganta destrozada... e hizo gárgaras frente al micrófono.", 1.1),
 ("H", "Y así nacieron los zombis que conoces.", "Y así nacieron los zombis que conoces.", 1.12),
 ("I", "Así que sí: los zombis de Minecraft suenan así por culpa de una gripe.", "Así que sí: los zombis de Máincraft suenan así por culpa de una gripe.", 1.06),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "por", "si", "o", "tu", "tus", "para", "ese", "sin", "son", "más", "e", "suenan", "hizo", "usó", "culpa", "frente"}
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

# cortes a mano: cada grupo cierra en puntuación o en una idea completa
CORTES = [[6, 5], [3, 5], [3, 4, 4], [4, 5, 3], [3, 4], [6], [4, 3, 6], [3, 4], [3, 6, 5]]
for _s, _ct in zip(voz, CORTES):
    if _ct is None: continue
    _fl = sum(_s["grp"], [])
    if sum(_ct) != len(_fl):
        print("CORTES no cuadra:", _s["texto"], len(_fl), [[p[0] for p in g] for g in _s["grp"]]); continue
    _ng, _i = [], 0
    for _n in _ct: _ng.append(_fl[_i:_i + _n]); _i += _n
    _s["grp"] = _ng
if "--grupos" in sys.argv:
    for _s in voz: print([" ".join(p[0] for p in g) for g in _s["grp"]])

LIMA_SUB = (0.66, 1, 0.3, 1)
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.05, 0.02, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = LIMA_SUB if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MINECRAFT: ZOMBIS CON GRIPE"
GANCHO["resalta"] = ["GRIPE"]
GANCHO["col"] = hx("A8FF4D")

# ---------- paleta "noche tóxica" ----------
N1, N2 = hx("050C08"), hx("143424")
LIMA, LIMA2 = hx("A8FF4D"), hx("4E9A12")
MAG, MAG2 = hx("FF4FD8"), hx("8A137A")
AMA = hx("FFE14A")
CIAN = hx("3FE0FF")
ROJO, ROJO2 = hx("FF3B3B"), hx("8A0A12")
BLANCO = hx("F4FFF4")
TINTA = hx("06120A")
CHIP_Y = 420
X0 = 600
Y_SUELO = 1300
Y_MIC = 1480      # el micrófono se apoya más abajo para que su cabeza quede debajo de los subtítulos

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(0.85, 1, 0.8), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def fondo(F, t, top=N1, bot=N2, luz=LIMA, gx=X0, gy=1000, bloques=True, luna=True):
    """noche: degradado, luna cuadrada genérica, siluetas de bloques lisos en el horizonte"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.6, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 820, [(0, (*luz[:3], 0.28)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    if luna:
        c.set_source(rgrad(860, 250, 10, 200, [(0, (1, 1, 0.9, 0.35)), (1, (1, 1, 0.9, 0))])); c.rectangle(600, 0, 500, 500); c.fill()
        rrect(c, 820, 210, 80, 80, 8); c.set_source_rgba(0.95, 0.97, 0.85, 0.9); c.fill()
    if bloques:
        for i in range(12):
            bx = -40 + i * 100; bh = 100 + 60 * ((i * 37) % 5)
            c.rectangle(bx, 1150 - bh, 100, bh + 10); c.set_source_rgba(*mezcla(top, (0, 0, 0, 1), 0.3)[:3], 0.9); c.fill()
            c.set_source_rgba(*bot[:3], 0.6); c.set_line_width(3); c.rectangle(bx, 1150 - bh, 100, bh + 10); c.stroke()

def etiqueta(F, x, y, txt, col, k, size=72, fg=TINTA):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    if w > 940: s2 = 940 / w; c.scale(s2, s2)
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*fg[:3], 1))
    c.restore()

# ---------- objetos genéricos ----------
def ondas(F, x, y, t, n=4, r0=60, paso=55, col=LIMA, a=1.0, dirx=-1, abre=0.9, vel=1.6):
    """arcos de sonido que salen de (x, y) hacia dirx (-1 izquierda, 1 derecha, 0 arriba)"""
    c = F.c
    ang = math.pi if dirx < 0 else (0 if dirx > 0 else -math.pi / 2)
    for i in range(n):
        u = ((t * vel + i / n) % 1)
        r = r0 + u * paso * n
        al = a * (1 - u)
        for cc, w_, aa in ((F.g, 18, 0.5), (c, 9, 1.0)):
            cc.set_source_rgba(*col[:3], al * aa); cc.set_line_width(w_); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            cc.arc(x, y, r, ang - abre / 2, ang + abre / 2); cc.stroke()

def termometro(F, x, y, h, nivel, t, k=1.0, a=1.0):
    """termómetro genérico; (x, y) = bulbo; nivel 0..1"""
    if k <= 0.01: return
    c = F.c; h = h * min(1.1, k)
    w = h * 0.16
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 3))
    rrect(c, -w / 2, -h, w, h, w / 2); c.set_source_rgba(0.95, 0.97, 1, a); c.fill_preserve()
    c.set_source_rgba(0.05, 0.05, 0.1, a); c.set_line_width(6); c.stroke()
    c.arc(0, 0, w * 0.95, 0, 6.3); c.set_source(rgrad(-w * 0.3, -w * 0.3, 2, w, [(0, (1, 0.6, 0.6, a)), (1, (*ROJO2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0.05, 0.05, 0.1, a); c.stroke()
    lv = (h - w) * max(0, min(1, nivel))
    rrect(c, -w * 0.22, -lv - w * 0.4, w * 0.44, lv + w * 0.4, w * 0.2); c.set_source_rgba(*ROJO[:3], a); c.fill()
    for i in range(1, 8):
        yy = -w - i * (h - 1.5 * w) / 8
        c.set_source_rgba(0.1, 0.1, 0.2, a); c.set_line_width(3); c.move_to(w * 0.12, yy); c.line_to(w * 0.42, yy); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6 * a); rrect(c, -w * 0.38, -h + w * 0.4, w * 0.12, h * 0.6, 4); c.fill()
    c.restore()

def arana_sonido(F, x, y, s, t, k=1.0, a=1.0, col=MAG):
    """araña inventada hecha de ondas: un punto brillante con 8 patas en zigzag (sin cara)"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    for lado in (-1, 1):
        for i in range(4):
            base = -0.9 + i * 0.6
            c.move_to(x, y)
            pts = []
            for j in range(1, 9):
                u = j / 8
                ang = base + 0.15 * math.sin(t * 8 + i + j)
                px = x + lado * u * s * math.cos(ang); py = y + u * s * math.sin(ang) * 0.9 - s * 0.35 * math.sin(u * math.pi) + 18 * math.sin(j * 2.5 + t * 14) * u
                c.line_to(px, py)
            for cc, w_, aa in ((F.g, 16, 0.5), (c, 7, 1.0)):
                pass
            c.set_source_rgba(*col[:3], a); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.set_source(rgrad(x - s * 0.06, y - s * 0.06, 2, s * 0.2, [(0, (1, 0.9, 1, a)), (1, (*MAG2[:3], a))]))
    c.arc(x, y, s * 0.17, 0, 6.3); c.fill_preserve(); c.set_source_rgba(0.1, 0, 0.1, a); c.set_line_width(6); c.stroke()

def manguera(F, x, y, s, t, k=1.0, a=1.0, chorro=1.0, dirx=1):
    """rollo de manguera verde con boquilla y chorro de agua; (x, y) = centro del rollo"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    for i in range(4):
        r = s * (0.55 - i * 0.09)
        c.set_source_rgba(0.05, 0.2, 0.05, a); c.set_line_width(s * 0.1); c.arc(x, y, r, 0, 6.3); c.stroke()
        c.set_source_rgba(*LIMA[:3], a); c.set_line_width(s * 0.075); c.arc(x, y, r, 0, 6.3); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(s * 0.02); c.arc(x, y, r, 3.6, 4.6); c.stroke()
    # tramo hacia la boquilla
    ex = x + dirx * s * 1.05; ey = y - s * 0.35
    c.move_to(x + dirx * s * 0.55, y); c.curve_to(x + dirx * s * 0.8, y, x + dirx * s * 0.7, ey, ex, ey)
    c.set_source_rgba(0.05, 0.2, 0.05, a); c.set_line_width(s * 0.1); c.stroke_preserve()
    c.set_source_rgba(*LIMA[:3], a); c.set_line_width(s * 0.075); c.stroke()
    c.save(); c.translate(ex, ey); c.rotate(-0.25 * dirx)
    rrect(c, -s * 0.02 if dirx > 0 else -s * 0.24, -s * 0.07, s * 0.26, s * 0.14, s * 0.04)
    c.set_source(lgrad(0, -s * 0.07, 0, s * 0.07, [(0, (1, 0.85, 0.4, a)), (1, (0.7, 0.45, 0.05, a))])); c.fill_preserve()
    c.set_source_rgba(0.1, 0.05, 0, a); c.set_line_width(5); c.stroke()
    c.restore()
    if chorro > 0.01:
        nx = ex + dirx * s * 0.24
        for i in range(14):
            u = ((t * 1.8 + i / 14) % 1)
            px = nx + dirx * u * s * 1.1 * chorro; py = ey - s * 0.12 - s * 0.5 * math.sin(u * math.pi * 0.8) * chorro + s * 0.5 * u * u
            r = s * 0.035 * (1 + u)
            for cc, al in ((F.g, 0.5), (c, 0.9)):
                cc.set_source_rgba(0.6, 0.9, 1, al * a * (1 - u * 0.5)); cc.arc(px, py, r, 0, 6.3); cc.fill()

def microfono(F, x, y, s, t, k=1.0, a=1.0, rec=0.0):
    """micrófono de estudio genérico en su base; (x, y) = suelo"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    # base y pie
    c.save(); c.translate(x, y); c.scale(1, 0.25); c.arc(0, 0, s * 0.35, 0, 6.3); c.restore()
    c.set_source_rgba(0.15, 0.15, 0.2, a); c.fill()
    rrect(c, x - s * 0.03, y - s * 0.95, s * 0.06, s * 0.95, s * 0.03); c.set_source_rgba(0.45, 0.48, 0.55, a); c.fill()
    # cuerpo
    cy = y - s * 1.3
    rrect(c, x - s * 0.22, cy - s * 0.42, s * 0.44, s * 0.84, s * 0.22)
    c.set_source(lgrad(x - s * 0.22, cy, x + s * 0.22, cy, [(0, (0.92, 0.94, 1, a)), (0.5, (0.65, 0.68, 0.76, a)), (1, (0.35, 0.37, 0.45, a))])); c.fill_preserve()
    c.set_source_rgba(0.05, 0.05, 0.1, a); c.set_line_width(6); c.stroke()
    for i in range(7):
        yy = cy - s * 0.32 + i * s * 0.09
        c.set_source_rgba(0.15, 0.16, 0.22, 0.7 * a); c.set_line_width(3); c.move_to(x - s * 0.18, yy); c.line_to(x + s * 0.18, yy); c.stroke()
    # horquilla
    c.set_source_rgba(0.3, 0.32, 0.4, a); c.set_line_width(s * 0.04)
    c.move_to(x - s * 0.28, cy - s * 0.05); c.curve_to(x - s * 0.32, cy + s * 0.45, x + s * 0.32, cy + s * 0.45, x + s * 0.28, cy - s * 0.05); c.stroke()
    c.move_to(x, cy + s * 0.38); c.line_to(x, y - s * 0.95); c.stroke()
    # luz de grabando
    if rec > 0.01:
        on = 1.0 if int(t * 3) % 2 == 0 else 0.35
        for cc, rr_, al in ((F.g, s * 0.12, 0.6), (c, s * 0.06, 1.0)):
            cc.set_source_rgba(*ROJO[:3], al * a * rec * on); cc.arc(x + s * 0.38, cy - s * 0.5, rr_, 0, 6.3); cc.fill()

def teclado(F, x, y, s, t, k=1.0, a=1.0, perilla=0.0, nota=None):
    """sintetizador genérico: caja con perillas y teclas; (x, y) = centro de abajo"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    w, h = s, s * 0.42
    x0, y0 = x - w / 2, y - h
    rrect(c, x0, y0, w, h, 18); c.set_source(lgrad(x0, y0, x0, y, [(0, (0.3, 0.25, 0.4, a)), (1, (0.12, 0.1, 0.18, a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(6); c.stroke()
    # perillas
    for i in range(4):
        px = x0 + w * (0.15 + i * 0.12); py = y0 + h * 0.25
        c.arc(px, py, h * 0.1, 0, 6.3); c.set_source_rgba(*(MAG if i == 3 else (0.85, 0.85, 0.9, 1))[:3], a); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, a); c.set_line_width(3); c.stroke()
        ang = -2.3 + (perilla * 4.0 if i == 3 else 1.0 + 0.3 * i)
        c.move_to(px, py); c.line_to(px + h * 0.09 * math.cos(ang), py + h * 0.09 * math.sin(ang)); c.set_line_width(4); c.stroke()
    # pantallita
    rrect(c, x0 + w * 0.62, y0 + h * 0.1, w * 0.32, h * 0.3, 8); c.set_source_rgba(0.02, 0.08, 0.04, a); c.fill()
    c.set_source_rgba(*LIMA[:3], a); c.set_line_width(3)
    fq = 4 + 14 * perilla
    for j in range(41):
        u = j / 40; px = x0 + w * (0.63 + 0.3 * u); py = y0 + h * 0.25 + h * 0.1 * math.sin(u * fq * math.pi + t * 8)
        (c.move_to if j == 0 else c.line_to)(px, py)
    c.stroke()
    # teclas
    nt = 14; kw = w * 0.9 / nt
    for i in range(nt):
        kx = x0 + w * 0.05 + i * kw
        apretada = nota is not None and i == nota
        rrect(c, kx + 2, y0 + h * 0.5 + (6 if apretada else 0), kw - 4, h * 0.42, 6)
        c.set_source_rgba(*(LIMA if apretada else (0.97, 0.97, 1, 1))[:3], a); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, a); c.set_line_width(3); c.stroke()
    for i in range(nt - 1):
        if i % 7 in (2, 6): continue
        kx = x0 + w * 0.05 + (i + 1) * kw - kw * 0.3
        rrect(c, kx, y0 + h * 0.5, kw * 0.6, h * 0.25, 4); c.set_source_rgba(0.05, 0.05, 0.08, a); c.fill()

def pañuelos(F, x, y, s, t, k=1.0, a=1.0):
    """caja de pañuelos genérica con uno saliendo; (x, y) = suelo"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    rrect(c, x - s / 2, y - s * 0.45, s, s * 0.45, 14)
    c.set_source(lgrad(x - s / 2, y - s * 0.45, x + s / 2, y, [(0, (*mezcla(CIAN, (1, 1, 1, 1), 0.3)[:3], a)), (1, (0.1, 0.45, 0.6, a))])); c.fill_preserve()
    c.set_source_rgba(0, 0.05, 0.1, a); c.set_line_width(6); c.stroke()
    sw = 0.15 * math.sin(t * 3)
    c.move_to(x - s * 0.18, y - s * 0.45); c.curve_to(x - s * 0.3, y - s * 0.75, x + s * (0.1 + sw), y - s * 0.95, x + s * 0.05, y - s * 0.6)
    c.curve_to(x + s * 0.2, y - s * 0.75, x + s * 0.25, y - s * 0.55, x + s * 0.18, y - s * 0.45); c.close_path()
    c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(0.5, 0.6, 0.7, a); c.set_line_width(4); c.stroke()

def taza(F, x, y, s, t, k=1.0, a=1.0):
    """taza humeante genérica; (x, y) = suelo"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    c.move_to(x - s * 0.35, y - s * 0.7); c.line_to(x + s * 0.35, y - s * 0.7); c.line_to(x + s * 0.3, y); c.line_to(x - s * 0.3, y); c.close_path()
    c.set_source(lgrad(x - s * 0.35, 0, x + s * 0.35, 0, [(0, (1, 0.6, 0.85, a)), (1, (*MAG2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0.1, 0, 0.08, a); c.set_line_width(6); c.stroke()
    c.arc(x + s * 0.42, y - s * 0.38, s * 0.15, -1.6, 1.6); c.set_line_width(s * 0.07); c.set_source_rgba(*MAG[:3], a); c.stroke()
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1
        c.set_source_rgba(1, 1, 1, 0.55 * a * (1 - u)); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        bx = x - s * 0.15 + i * s * 0.15
        c.move_to(bx, y - s * 0.78 - u * s * 0.2)
        c.curve_to(bx + 25, y - s * 0.9 - u * s * 0.4, bx - 25, y - s * 1.0 - u * s * 0.5, bx, y - s * 1.1 - u * s * 0.6); c.stroke()

def burbujas_verdes(F, x, y, t, n=10, a=1.0, alto=260):
    c = F.c
    for i in range(n):
        u = ((t * 0.9 + i / n) % 1)
        bx = x + 60 * math.sin(i * 2.1 + t * 2) * u; by = y - u * alto
        r = 14 + 10 * ((i * 7) % 3)
        c.set_source_rgba(*LIMA[:3], a * (1 - u) * 0.9); c.set_line_width(5); c.arc(bx, by, r, 0, 6.3); c.stroke()
        c.set_source_rgba(1, 1, 1, a * (1 - u)); c.arc(bx - r * 0.3, by - r * 0.3, r * 0.25, 0, 6.3); c.fill()

def zombi(F, x, y, t, k=1.0, tam=430, cara="mareado", a=1.0, salto=0.0):
    """criatura inventada (frijol lima) que se tambalea"""
    c = F.c
    c.save(); c.translate(x, y); c.rotate(0.12 * math.sin(t * 2.6)); c.translate(-x, -y)
    criatura(F, x, y, tam=tam, col="lima", forma="frijol", cara=cara, t=t, k=k, a=a, salto=salto, semilla=5)
    c.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t)
    t0 = ini(8) if final else 0.0
    lt = t - t0
    F.save(); camf(F, zoom=lerp(1.0, 1.07, ease(lt / 2.6)), cx=X0, cy=1150)
    xz = lerp(1000, X0 - 30, ease(lt / 0.7)) + 25 * math.sin(t * 2.6)
    zombi(F, xz, Y_SUELO, t, tam=440)
    ondas(F, xz - 190, Y_SUELO - 260, t, n=4, col=LIMA, dirx=-1, a=min(1, lt / 0.3 + 0.4))
    termometro(F, 900, Y_SUELO - 40, 400, 0.15 + 0.85 * ease((lt - 0.2) / 1.2), t, k=back(lt / 0.35))
    F.restore()
    if final:
        chip(F, W / 2, CHIP_Y, "ZOMBIS CON GRIPE", 86, col=LIMA, k=back(lt / 0.3))
        flash(F, t, t0, d=0.18)

def esc_B(F, t, lt, e):
    tma = tw(1, "manguera")
    if t < tma - 0.15:
        fondo(F, t, top=hx("12041A"), bot=hx("3A0E44"), luz=MAG)
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.5)), cx=X0, cy=1100)
        arana_sonido(F, X0, 1080 + 20 * math.sin(t * 3), 330, t, k=back(lt / 0.35))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "¿Y LAS ARAÑAS?", MAG, back((lt - 0.1) / 0.3), size=92, fg=BLANCO)
    else:
        lt2 = t - tma + 0.15
        fondo(F, t, top=hx("041418"), bot=hx("0C4A50"), luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.0, 1.08, ease(lt2 / 1.5)), cx=X0, cy=1100)
        manguera(F, 460, 1130, 380, t, k=back(lt2 / 0.35), chorro=min(1, lt2 / 0.4))
        arana_sonido(F, 860, 980, 150, t, k=back((lt2 - 0.4) / 0.35), col=CIAN)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "UNA MANGUERA", CIAN, back(lt2 / 0.3), size=100)

def esc_C(F, t, lt, e):
    tco = tw(2, "compositor")
    fondo(F, t, top=hx("0A0A14"), bot=hx("26224A"), luz=AMA, luna=False)
    if t < tco - 0.15:
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2), cx=X0, cy=1100)
        microfono(F, X0, Y_MIC, 370, t, k=back(lt / 0.35))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "DANIEL ROSENFELD", AMA, back((lt - 0.1) / 0.3), size=80)
    else:
        lt2 = t - tco + 0.15
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(lt2 / 0.5)), cx=X0, cy=1100)
        microfono(F, 430, Y_MIC, 340, t)
        teclado(F, 760, Y_SUELO - 10, 460, t, k=back(lt2 / 0.35), nota=int(t * 6) % 14)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "C418, EL COMPOSITOR", AMA, back(lt2 / 0.3), size=78)

def esc_D(F, t, lt, e):
    tto = tw(3, "tono")
    fondo(F, t, top=hx("041418"), bot=hx("0C4A50"), luz=CIAN, luna=False)
    if t < tto - 0.2:
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2), cx=X0, cy=1100)
        manguera(F, 420, 1150, 300, t, k=back(lt / 0.35))
        microfono(F, 830, Y_MIC, 320, t, k=back((lt - 0.15) / 0.35), rec=1.0)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "GRABANDO", ROJO, back((lt - 0.1) / 0.3), size=96, fg=BLANCO)
    else:
        lt2 = t - tto + 0.2
        F.save(); camf(F, zoom=lerp(1.0, 1.12, ease(lt2 / 1.4)), cx=X0, cy=1150)
        teclado(F, X0 + 20, Y_SUELO, 640, t, k=back(lt2 / 0.35), perilla=ease(lt2 / 1.0))
        ondas(F, X0 + 20, 1000, t, n=4, col=MAG, dirx=0, vel=1.0 + 2.5 * ease(lt2 / 1.0), r0=40, paso=35, abre=1.6)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "MÁS AGUDA", MAG, back(lt2 / 0.3), size=104, fg=BLANCO)

def esc_E(F, t, lt, e):
    # el cambio más fuerte: fondo rojo, vuelve la criatura con cara de duda
    fondo(F, t, top=hx("2A0006"), bot=hx("8A0E1C"), luz=LIMA, luna=False)
    F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.5)), cx=X0, cy=1150, rot=0.03 * math.sin(t * 30) * max(0, 1 - lt / 0.4))
    zombi(F, X0, Y_SUELO + 40, t, k=back(lt / 0.35), tam=440, cara="confundido")
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "MÁS RAROS", LIMA, back((lt - 0.1) / 0.3), size=104)

def esc_F(F, t, lt, e):
    fondo(F, t, top=hx("120004"), bot=hx("4A0610"), luz=ROJO, luna=False, bloques=False)
    F.save(); camf(F, zoom=lerp(1.0, 1.1, ease(lt / 1.5)), cx=X0, cy=1100)
    microfono(F, X0, Y_MIC, 370, t, k=back(lt / 0.35), rec=1.0)
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "SIN TRUCOS", BLANCO, back((lt - 0.1) / 0.3), size=104)

def esc_G(F, t, lt, e):
    tga = tw(6, "garganta"); tgr = tw(6, "gárgaras")
    if t < tga - 0.15:
        fondo(F, t, top=hx("1A0408"), bot=hx("501018"), luz=ROJO, luna=False)
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 0.5)), cx=X0, cy=1150)
        termometro(F, X0, Y_MIC - 60, 440, ease(lt / 0.8), t, k=back(lt / 0.35))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "GRIPE HORRIBLE", ROJO, back((lt - 0.1) / 0.3), size=96, fg=BLANCO)
    elif t < tgr - 0.15:
        lt2 = t - tga + 0.15
        fondo(F, t, top=hx("0A1420"), bot=hx("1E3E5A"), luz=CIAN, luna=False)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt2 / 2), cx=X0, cy=1150)
        pañuelos(F, 450, Y_SUELO, 330, t, k=back(lt2 / 0.35))
        taza(F, 800, Y_SUELO, 230, t, k=back((lt2 - 0.2) / 0.35))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "SIN VOZ", CIAN, back(lt2 / 0.3), size=104)
    else:
        lt3 = t - tgr + 0.15
        fondo(F, t, top=hx("041A08"), bot=hx("12501E"), luz=LIMA, luna=False)
        F.save(); camf(F, zoom=lerp(1.0, 1.12, ease(lt3 / 1.6)), cx=X0, cy=1100)
        microfono(F, X0 + 40, Y_MIC, 370, t, k=back(lt3 / 0.35), rec=1.0)
        burbujas_verdes(F, X0 + 40, Y_MIC - 370 * 1.3, t, n=12, alto=200)
        ondas(F, X0 - 130, Y_MIC - 480, t, n=4, col=LIMA, dirx=-1)
        ondas(F, X0 + 210, Y_MIC - 480, t, n=4, col=LIMA, dirx=1)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "GÁRGARAS AL MICRÓFONO", LIMA, back(lt3 / 0.3), size=74)

def esc_H(F, t, lt, e):
    fondo(F, t)
    p = ease(lt / 1.2)
    F.save(); camf(F, zoom=lerp(1.0, 1.05, lt / 2), cx=X0, cy=1150)
    microfono(F, 400, Y_MIC, 320, t, rec=1.0)
    # las ondas viajan del micrófono a la criatura
    for i in range(5):
        u = ((t * 0.9 + i / 5) % 1)
        xx = lerp(450, 760, u); yy = Y_SUELO - 400 + 60 * math.sin(u * math.pi * 2)
        ondas(F, xx, yy, t, n=1, col=LIMA, dirx=1, r0=40 + 20 * u, a=1 - u * 0.5)
    zombi(F, 800, Y_SUELO, t, k=back(lt / 0.35), tam=380, cara="mareado")
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "ASÍ NACIERON", LIMA, back((lt - 0.1) / 0.3), size=100)

def gesto_z(t):
    if t < ini(1) or tw(1, "manguera") <= t < ini(2) or tw(6, "gárgaras") <= t < ini(7): return "wow"
    if ini(4) <= t < ini(6): return "duda"
    return "feliz"
usar_gestos(gesto_z)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H,
           "I": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

CORTES_T = [ini(1), tw(1, "manguera") - 0.15, ini(2), tw(2, "compositor") - 0.15, ini(3), tw(3, "tono") - 0.2, ini(4), ini(5),
            ini(6), tw(6, "garganta") - 0.15, tw(6, "gárgaras") - 0.15, ini(7)]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("whoosh", 0.02, 0.14), ("buzz", 0.4, 0.06)] + [("pop", 0.3 + 0.1 * n, 0.04, 700 + 60 * n) for n in range(8)]
    ev += [("whoosh", ini(1), 0.12), ("pew", tw(1, "arañas"), 0.1), ("whoosh", tw(1, "manguera") - 0.15, 0.14), ("ding", tw(1, "agua"), 0.12, 1175),
           ("whoosh", ini(2), 0.12), ("ding", tw(2, "compositor"), 0.12, 988),
           ("whoosh", ini(3), 0.12), ("pew", tw(3, "tono"), 0.12),
           ("boom", ini(4), 0.18), ("whoosh", ini(5), 0.12), ("buzz", ini(5) + 0.3, 0.06),
           ("whoosh", ini(6), 0.12), ("pop", tw(6, "garganta"), 0.1, 600), ("boom", tw(6, "gárgaras"), 0.14)]
    ev += [("pop", tw(6, "gárgaras") + 0.12 * n, 0.05, 500 + 40 * n) for n in range(8)]
    ev += [("whoosh", ini(7), 0.12), ("ding", ini(7) + 0.5, 0.12, 1318),
           ("whoosh", ini(8), 0.14), ("ding", voz[8]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
