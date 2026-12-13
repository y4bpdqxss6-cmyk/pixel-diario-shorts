"""Short Pixel Diario 2026-12-13 (noche) — Zelda Breath of the Wild nació sobre el mapa de una ciudad real (Kioto).
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-13-2-zelda-breath-of-the-wild-mapa-de-kioto.md).
Nada de Link, Trifuerza, Sheikah Slate, forma del mapa de Hyrule ni logos: mapa de fantasía genérico (pasto, lago,
montañas), hoja transparente con calles en cuadrícula, templos genéricos del motor, edificio de oficinas sin logo,
torre y establo genéricos, regla amarilla, reloj de arena del motor. Nada de fotos ni dibujos de personas reales.
Técnica: estilo normal del canal (juego moderno, 2017): volumen, brillo y degradados.
Paleta "esmeralda": verde azulado oscuro + cian + amarillo (rojo solo en el giro). Música "epico".
Gancho: el mapa ya está en pantalla y la hoja de calles entra deslizándose y se asienta con resorte desde el cuadro 0.
Subtítulos propios: 3-6 palabras, 76 px, en y 720 sobre caja oscura, palabra actual en cian.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

Z = "Zélda Bréz of de Uáild"
SEG = [
 ("A", "Zelda Breath of the Wild nació encima del mapa de una ciudad real.", f"{Z} nació encima del mapa de una ciudad real.", 0.98),
 ("B", "Y no es una ciudad inventada: es Kioto, en Japón.", "Y no es una ciudad inventada: es Kióto, en Japón.", 1.0),
 ("C", "La ciudad donde tiene su casa Nintendo.", "La ciudad donde tiene su casa Nintendo.", 1.0),
 ("D", "El director tomó el mapa de Kioto y lo puso encima del mundo del juego.", "El director tomó el mapa de Kióto y lo puso encima del mundo del juego.", 1.02),
 ("E", "Pero no lo hizo para copiar calles.", "Pero no lo hizo para copiar calles.", 0.98),
 ("F", "Lo usó como regla:", "Lo usó como regla:", 0.98),
 ("G", "lo que tardas de un templo a otro en Kioto… eso tenía que tardar un viaje en el juego.", "lo que tardas de un templo a otro en Kióto... eso tenía que tardar un viaje en el juego.", 1.0),
 ("H", "Así el equipo hablaba de distancias con lugares que todos conocían.", "Así el equipo hablaba de distancias con lugares que todos conocían.", 1.02),
 ("I", "Por eso Zelda Breath of the Wild nació encima del mapa de una ciudad real.", f"Por eso {Z} nació encima del mapa de una ciudad real.", 0.98),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 720, 76, 800
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "para", "son", "más", "como", "donde", "tiene", "eso", "of", "the", "así"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 4 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.01, 0.04, 0.05, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.35, 0.95, 1, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "ZELDA SOBRE UNA CIUDAD REAL"
GANCHO["resalta"] = ["CIUDAD"]
GANCHO["col"] = hx("3FE8FF")

# ---------- paleta ----------
N1, N2 = hx("021417"), hx("0A3A3C")
CIAN, CIAN_D = hx("3FE8FF"), hx("1590B0")
AMA, AMA_D = hx("FFD23F"), hx("C98A0A")
ROJO = hx("FF3B4E")
VERDE, VERDE_L, VERDE_D = hx("4DDB6A"), hx("A6FF8A"), hx("1E7A44")
BLANCO = hx("F4F7FF")
TINTA = hx("06171A")
GRIS, GRIS_L, GRIS_D = hx("9AA6C0"), hx("DDE3F2"), hx("4E5A78")
CHIP_Y = 400
PISO = 1290

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(0.9, 1, 1), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.75 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

_rr = np.random.default_rng(21)
MOTAS = [(_rr.uniform(0, W), _rr.uniform(0, H), _rr.uniform(3, 7), _rr.uniform(0, 6.3)) for _ in range(40)]
def fondo(F, t, top=N1, bot=N2, luz=CIAN, gx=540, gy=1050, libre_gancho=False):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, (*top[:3], 1)), (1, (*bot[:3], 1))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 760, [(0, (*luz[:3], 0.28)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    for x, y, r, f in MOTAS:   # motas de luz que suben despacio
        yy = (y - t * 30) % H
        if libre_gancho and 300 < yy < 820: continue
        c.arc(x + 10 * math.sin(t + f), yy, r, 0, 2 * math.pi); c.set_source_rgba(*CIAN[:3], 0.18 + 0.2 * math.sin(t * 2 + f) ** 2); c.fill()

# ---------- objetos ----------
_rt = np.random.default_rng(4)
ARBOLES = [(_rt.uniform(-0.45, 0.42), _rt.uniform(-0.38, 0.4)) for _ in range(26)]
def mapa(F, t, cx, cy, w=860, h=440, k=1.0, a=1.0):
    """mapa de fantasía genérico: pasto, lago, montañas nevadas, bosquecitos y un camino"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(cx, cy); c.scale(k, k)
    rrect(c, -w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 46); c.set_source_rgba(*hx("0B2A22")[:3], a); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 38)
    c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (*hx("7BE07A")[:3], a)), (1, (*hx("2E9A55")[:3], a))])); c.fill()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 38); c.clip()
    # lago
    c.save(); c.translate(-0.24 * w, 0.12 * h); c.scale(0.17 * w, 0.17 * h); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source(rgrad(-0.27 * w, 0.06 * h, 5, 0.2 * w, [(0, (*hx("9FF4FF")[:3], a)), (1, (*hx("1E8FD0")[:3], a))])); c.fill()
    for n in range(3):   # ondas del lago
        u = (t * 0.6 + n / 3) % 1
        c.save(); c.translate(-0.24 * w, 0.12 * h); c.scale(0.05 * w + 0.1 * w * u, 0.04 * h + 0.1 * h * u); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, 0.35 * (1 - u) * a); c.set_line_width(3); c.stroke()
    # montañas
    for mx, mh, mw in ((0.2, 0.55, 0.16), (0.34, 0.72, 0.19), (0.46, 0.5, 0.14)):
        bx, by = mx * w, -0.05 * h
        c.move_to(bx - mw * w, by + 0.1 * h); c.line_to(bx, by - mh * h * 0.6); c.line_to(bx + mw * w, by + 0.1 * h); c.close_path()
        c.set_source(lgrad(bx - mw * w, by - mh * h * 0.6, bx + mw * w, by, [(0, (*GRIS_L[:3], a)), (1, (*GRIS_D[:3], a))])); c.fill()
        c.move_to(bx - mw * w * 0.32, by - mh * h * 0.6 + mh * h * 0.21); c.line_to(bx, by - mh * h * 0.6)
        c.line_to(bx + mw * w * 0.32, by - mh * h * 0.6 + mh * h * 0.21); c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()
    # camino
    c.move_to(-0.5 * w, 0.38 * h); c.curve_to(-0.1 * w, 0.4 * h, 0.0, 0.05 * h, 0.5 * w, 0.28 * h)
    c.set_source_rgba(*hx("F2E1B0")[:3], 0.9 * a); c.set_line_width(14); c.set_dash([26, 16]); c.stroke(); c.set_dash([])
    # bosquecitos
    for n, (ax_, ay_) in enumerate(ARBOLES):
        if (ax_ + 0.24) ** 2 / 0.04 + (ay_ - 0.12) ** 2 / 0.05 < 1 or (ax_ > 0.05 and ay_ < 0.05): continue
        x, y = ax_ * w, ay_ * h; r = 14 + 4 * math.sin(n)
        c.arc(x, y + 4 * math.sin(t * 1.5 + n) * 0.3, r, 0, 2 * math.pi); c.set_source_rgba(*hx("17603A")[:3], a); c.fill()
        c.arc(x - r * 0.3, y - r * 0.3, r * 0.4, 0, 2 * math.pi); c.set_source_rgba(*VERDE_L[:3], 0.6 * a); c.fill()
    c.restore()
    c.restore()

def hoja(F, t, cx, cy, w=760, h=380, rot=0.0, k=1.0, a=1.0, glow=0.6, tachada=0.0):
    """hoja transparente con calles en cuadrícula (genérica, no es la forma real de Kioto)"""
    if k <= 0.01 or a <= 0.01: return
    for cc, al in ((F.c, 1.0), (F.g, glow)):
        if al <= 0: continue
        cc.save(); cc.translate(cx, cy); cc.rotate(rot); cc.scale(k, k)
        if cc is F.c:
            rrect(cc, -w / 2, -h / 2, w, h, 18); cc.set_source_rgba(0.6, 0.95, 1, 0.26 * a); cc.fill()
        cc.set_source_rgba(*CIAN[:3], 0.95 * a * al)
        cc.set_line_width(7); rrect(cc, -w / 2, -h / 2, w, h, 18); cc.stroke()
        cc.set_line_width(5)
        for i in range(1, 9):
            x = -w / 2 + w * i / 9; cc.move_to(x, -h / 2 + 10); cc.line_to(x, h / 2 - 10)
        for j in range(1, 6):
            y = -h / 2 + h * j / 6; cc.move_to(-w / 2 + 10, y); cc.line_to(w / 2 - 10, y)
        cc.set_source_rgba(1, 1, 1, 0.85 * a * al); cc.stroke()
        # dos avenidas más anchas
        cc.set_line_width(11); cc.move_to(-w / 2 + w * 4 / 9, -h / 2 + 8); cc.line_to(-w / 2 + w * 4 / 9, h / 2 - 8)
        cc.move_to(-w / 2 + 8, -h / 2 + h * 3 / 6); cc.line_to(w / 2 - 8, -h / 2 + h * 3 / 6)
        cc.set_source_rgba(*AMA[:3], 0.9 * a * al); cc.stroke()
        cc.restore()

def edificio(F, x, y, tam=420, t=0.0, k=1.0):
    """edificio de oficinas genérico, sin logo ni letras"""
    if k <= 0.01: return
    c = F.c; w, h = tam * 0.62, tam
    c.save(); c.translate(x, y); c.scale(k, k)
    c.save(); c.translate(0, 0); c.scale(w * 0.7, 18); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    rrect(c, -w / 2 - 8, -h - 8, w + 16, h + 8, 14); c.set_source_rgba(*TINTA[:3], 1); c.fill()
    rrect(c, -w / 2, -h, w, h, 10)
    c.set_source(lgrad(-w / 2, -h, w / 2, 0, [(0, (*hx("F4F7FF")[:3], 1)), (1, (*hx("8FA6D6")[:3], 1))])); c.fill()
    for i in range(4):
        for j in range(7):
            on = ((i * 7 + j * 3 + int(t * 2)) % 5) != 0
            wx = -w / 2 + 22 + i * (w - 44) / 4; wy = -h + 30 + j * (h - 120) / 7
            rrect(c, wx, wy, (w - 44) / 4 - 14, (h - 120) / 7 - 14, 4)
            c.set_source_rgba(*(AMA if on else hx("2A3A5A"))[:3], 1); c.fill()
    rrect(c, -w * 0.16, -80, w * 0.32, 80, 6); c.set_source_rgba(*hx("2A3A5A")[:3], 1); c.fill()
    c.restore()

def regla(F, x, y, largo=900, rot=0.0, k=1.0, marca=0.0):
    """regla de medir amarilla, sin números"""
    if k <= 0.01: return
    for cc, al in ((F.c, 1), (F.g, 0.4)):
        cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(k, k)
        rrect(cc, -largo / 2, -70, largo, 140, 18)
        if cc is F.c:
            cc.set_source(lgrad(0, -70, 0, 70, [(0, (*hx("FFE98A")[:3], 1)), (1, (*AMA_D[:3], 1))])); cc.fill_preserve()
            cc.set_source_rgba(*TINTA[:3], 1); cc.set_line_width(8); cc.stroke()
            for i in range(1, 30):
                xx = -largo / 2 + largo * i / 30; lg = 54 if i % 5 == 0 else 28
                cc.move_to(xx, -70); cc.line_to(xx, -70 + lg); cc.set_line_width(6 if i % 5 == 0 else 4); cc.stroke()
            if marca > 0:
                cc.set_source_rgba(*ROJO[:3], 1); cc.rectangle(-largo / 2, 20, largo * marca, 22); cc.fill()
        else:
            cc.set_source_rgba(*AMA[:3], al); cc.fill()
        cc.restore()

def torre(F, x, y, tam=420, t=0.0, k=1.0):
    """torre de piedra genérica con techo cónico"""
    if k <= 0.01: return
    c = F.c; w = tam * 0.34
    c.save(); c.translate(x, y); c.scale(k, k)
    c.save(); c.scale(w, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(-w / 2, 0); c.line_to(-w * 0.38, -tam * 0.78); c.line_to(w * 0.38, -tam * 0.78); c.line_to(w / 2, 0); c.close_path()
    c.set_source(lgrad(-w / 2, -tam, w / 2, 0, [(0, (*GRIS_L[:3], 1)), (1, (*GRIS_D[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(6); c.stroke()
    for j in range(5):
        c.move_to(-w * 0.45, -tam * 0.15 * (j + 1)); c.line_to(w * 0.45, -tam * 0.15 * (j + 1)); c.set_source_rgba(*GRIS_D[:3], 0.7); c.set_line_width(3); c.stroke()
    c.move_to(-w * 0.62, -tam * 0.76); c.line_to(0, -tam * 1.12); c.line_to(w * 0.62, -tam * 0.76); c.close_path()
    c.set_source(lgrad(-w, -tam * 1.1, w, -tam * 0.7, [(0, (*CIAN[:3], 1)), (1, (*CIAN_D[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(6); c.stroke()
    on = 0.6 + 0.4 * math.sin(t * 4)
    rrect(c, -w * 0.12, -tam * 0.62, w * 0.24, tam * 0.14, 10); c.set_source_rgba(*AMA[:3], on); c.fill()
    c.restore()

def establo(F, x, y, tam=420, t=0.0, k=1.0):
    """establo genérico de madera"""
    if k <= 0.01: return
    c = F.c; w, h = tam * 0.9, tam * 0.5
    c.save(); c.translate(x, y); c.scale(k, k)
    c.save(); c.scale(w * 0.6, 16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.rectangle(-w / 2, -h, w, h)
    c.set_source(lgrad(-w / 2, -h, w / 2, 0, [(0, (*hx("FF9A5C")[:3], 1)), (1, (*hx("A0401E")[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(6); c.stroke()
    c.move_to(-w * 0.6, -h); c.line_to(0, -h - tam * 0.38); c.line_to(w * 0.6, -h); c.close_path()
    c.set_source(lgrad(0, -h - tam * 0.4, 0, -h, [(0, (*hx("FFF3D6")[:3], 1)), (1, (*hx("C9B48A")[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(*TINTA[:3], 1); c.stroke()
    c.rectangle(-w * 0.18, -h * 0.75, w * 0.36, h * 0.75); c.set_source_rgba(*hx("5A2410")[:3], 1); c.fill()
    c.move_to(-w * 0.18, -h * 0.75); c.line_to(w * 0.18, 0); c.move_to(w * 0.18, -h * 0.75); c.line_to(-w * 0.18, 0)
    c.set_source_rgba(*hx("FFF3D6")[:3], 1); c.set_line_width(8); c.stroke()
    c.restore()

def camino_puntos(F, x0, x1, y, p, t):
    c = F.c
    n = 14
    for i in range(n):
        u = i / (n - 1)
        if u > p: break
        x = lerp(x0, x1, u); yy = y - 90 * math.sin(math.pi * u)
        c.arc(x, yy, 9, 0, 2 * math.pi); c.set_source_rgba(*AMA[:3], 1); c.fill()

def burbuja(F, x, y, w, h, k, t, n):
    """globo de diálogo con dos pines y una distancia punteada"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -w / 2 - 6, -h / 2 - 6, w + 12, h + 12, 36); c.set_source_rgba(*TINTA[:3], 1); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, (*hx("CFEFF6")[:3], 1))])); c.fill()
    c.move_to(-w * 0.15, h / 2 - 2); c.line_to(-w * 0.28, h / 2 + 50); c.line_to(-w * 0.02, h / 2 - 2); c.close_path(); c.fill()
    c.move_to(-w * 0.28, -6); c.line_to(w * 0.28, -6); c.set_dash([14, 10]); c.set_source_rgba(*CIAN_D[:3], 1); c.set_line_width(7); c.stroke(); c.set_dash([])
    c.restore()
    for sx in (-1, 1):
        pin(F, x + sx * w * 0.3 * k, y + 20 * k, tam=80 * k, col=("rojo", "cielo", "lima")[n], t=t)

def x_roja(F, x, y, r, k):
    if k <= 0.01: return
    for cc, w, al in ((F.c, 52, 1), (F.g, 70, 0.7)):
        cc.save(); cc.translate(x, y); cc.scale(k, k)
        cc.set_source_rgba(*ROJO[:3], al); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND)
        cc.move_to(-r, -r); cc.line_to(r, r); cc.move_to(r, -r); cc.line_to(-r, r); cc.stroke(); cc.restore()

MX, MY = 540, 1080

def ventana(F):
    """recorta lo que se dibuja con zoom a la franja y 830-1290 (deja libres los subtítulos y la zona de la mascota)"""
    F.c.save(); rrect(F.c, 70, 830, 940, 460, 40); F.c.clip()
    F.g.save(); rrect(F.g, 70, 830, 940, 460, 40); F.g.clip()
def fin_ventana(F):
    F.c.restore(); F.g.restore()
    c = F.c; rrect(c, 70, 830, 940, 460, 40); c.set_source_rgba(*CIAN[:3], 0.9); c.set_line_width(8); c.stroke()     # centro del mapa (abajo de la zona del gancho: y 860-1300)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, libre_gancho=not final)
    tz = tw(0, "ciudad") if not final else 1e9
    z = lerp(1.0, 1.05, ease(lt / 3)) if t < tz else lerp(1.05, 1.32, ease((t - tz) / 0.4))
    zoom_on = t >= tz
    if zoom_on: ventana(F)
    F.save(); camf(F, zoom=z, cx=MX, cy=MY)
    mapa(F, t, MX, MY)
    if final:
        hoja(F, t, MX, MY, rot=0.0)
    else:
        # la hoja entra deslizándose desde la derecha (ya visible en el cuadro 0) y se asienta con resorte
        p = ease(lt / 0.7)
        hoja(F, t, MX + lerp(380, 0, p), MY + lerp(-30, 0, p), rot=lerp(0.18, 0, p) + 0.04 * resorte(lt, 0.7, 4, 4))
    F.restore()
    if zoom_on: fin_ventana(F)
    if not final and t >= tz:
        flash(F, t, tz, d=0.15)

def esc_B(F, t, lt, e):
    tk = tw(1, "kioto")
    fondo(F, t, top=hx("021018"), bot=hx("0A2F4A"))
    if t < tk - 0.1:
        # toma 1: zoom fuerte a la hoja de calles
        p = ease(lt / 0.8)
        ventana(F); F.save(); camf(F, zoom=lerp(1.3, 2.0, p), cx=MX + 60, cy=MY - 20, rot=lerp(0.05, 0, p))
        mapa(F, t, MX, MY); hoja(F, t, MX, MY)
        F.restore(); fin_ventana(F)
        chip(F, W / 2, CHIP_Y, "NO ES INVENTADA", 90, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: cae un pin rojo en la avenida
        u = t - tk + 0.1
        ventana(F); F.save(); camf(F, zoom=lerp(2.0, 1.85, ease(u / 1.5)), cx=MX + 60, cy=MY - 20)
        mapa(F, t, MX, MY); hoja(F, t, MX, MY)
        F.restore(); fin_ventana(F)
        pin(F, 540, 1200, tam=220, col="rojo", t=t, cae=u)
        chip(F, W / 2, CHIP_Y, "KIOTO, JAPÓN", 104, col=AMA, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    tn = tw(2, "nintendo")
    fondo(F, t, top=hx("060A22"), bot=hx("1A2A5A"), luz=AMA)
    F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 3), cx=540, cy=1100)
    # sale el edificio con rebote donde cayó el pin
    edificio(F, 540, PISO, tam=420, t=t, k=back((lt - 0.05) / 0.4))
    pin(F, 540, PISO - 450 + 8 * math.sin(t * 3), tam=150, col="rojo", t=t)
    F.restore()
    if t < tn - 0.05:
        chip(F, W / 2, CHIP_Y, "LA CIUDAD DE…", 96, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "AQUÍ VIVE NINTENDO", 84, col=AMA, k=back((t - tn) / 0.3))
        if t - tn < 0.6: destellos(F, 540, 1000, t, n=12, rad=280, k=1.0, col=AMA)

def esc_D(F, t, lt, e):
    te = tw(3, "encima")
    fondo(F, t, top=hx("041A14"), bot=hx("0E4A36"), luz=VERDE)
    if t < te - 0.1:
        # toma 1: el director (genérico) sostiene la hoja de calles
        F.save(); camf(F, zoom=lerp(1.05, 1.0, ease(lt / 1.0)), cx=540, cy=1100)
        persona(F, "director", 380, PISO, tam=520, cara="concentrado", gesto="sostiene", t=t, lt=lt, k=back(lt / 0.35))
        hoja(F, t, 720, 1050, w=380, h=200, rot=-0.08 + 0.03 * math.sin(t * 2), k=back((lt - 0.15) / 0.35))
        F.restore()
        chip(F, W / 2, CHIP_Y, "EL DIRECTOR", 100, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: las dos capas se deslizan y encajan: calles sobre montañas
        u = t - te + 0.1; p = ease(u / 0.7)
        zm = 1.0 if t < tw(3, "mundo") - 0.05 else 1.45
        ventana(F); F.save(); camf(F, zoom=lerp(1.12, 1.0, p) * zm, cx=MX + (0 if zm == 1 else 180), cy=MY)
        mapa(F, t, MX - lerp(500, 0, p), MY)
        hoja(F, t, MX + lerp(520, 0, p), MY + 6 * resorte(u, 0.7, 5, 4))
        F.restore(); fin_ventana(F)
        chip(F, W / 2, CHIP_Y, "ENCIMA DEL JUEGO", 92, col=AMA, k=back(u / 0.3))

def esc_E(F, t, lt, e):
    # el cambio más fuerte: fondo rojo, las calles se tachan
    tc = tw(4, "copiar")
    corte = t >= tc - 0.1
    if not corte: fondo(F, t, top=hx("2A0008"), bot=hx("7A0A1E"), luz=AMA)
    else: fondo(F, t, top=hx("120004"), bot=hx("4A0010"), luz=ROJO)
    F.save(); camf(F, zoom=lerp(1.25, 1.1, ease(lt / 1.0)) * (1.3 if corte else 1.0), cx=MX - 90, cy=MY - 20)
    hoja(F, t, MX - 90, MY - 20, w=600, h=320, a=1.0)
    F.restore()
    x_roja(F, MX - 90, MY - 20, 190, back((t - tc) / 0.3))
    chip(F, W / 2, CHIP_Y, "NO COPIÓ CALLES", 96, col=ROJO, k=back((lt - 0.05) / 0.3))
    glitch(F, 870, 1330, tam=200, gesto="duda", t=t, lt=lt, texto="¿En serio?", k=back((lt - 0.2) / 0.35))

def esc_F(F, t, lt, e):
    corte = t >= tw(5, "regla") - 0.05
    if not corte: fondo(F, t, top=hx("1A1400"), bot=hx("4A3A08"), luz=AMA)
    else: fondo(F, t, top=hx("2A1000"), bot=hx("7A3A00"), luz=hx("FF9A3D"))
    F.save()
    if corte: camf(F, zoom=1.35, cx=540, cy=1100)
    p = lt / 0.6
    x = lerp(1500, 540, ease(p))
    dy, ax, ay = cae(lt, 0.45, alto=120, dur=0.35)
    regla(F, x, 1100 - dy, largo=880, rot=lerp(-0.3, -0.06, ease(p)), k=1.0, marca=ease((lt - 0.7) / 0.7))
    F.restore()
    chip(F, W / 2, CHIP_Y, "UNA REGLA", 120, col=AMA, k=back((lt - 0.05) / 0.3))

def esc_G(F, t, lt, e):
    te = tw(6, "eso")
    av = ease((lt - 0.2) / 2.2) if t < te - 0.1 else ease((t - te + 0.1 - 0.2) / 2.2)
    if t < te - 0.1:
        # toma 1: dos templos genéricos en Kioto y un reloj de arena entre ellos
        ck = t >= tw(6, "kioto") - 0.05
        if not ck: fondo(F, t, top=hx("1A0620"), bot=hx("4A1240"), luz=hx("FF6FCB"))
        else: fondo(F, t, top=hx("2A0A3A"), bot=hx("6A1A6A"), luz=AMA)
        F.save(); camf(F, zoom=lerp(1.08, 1.0, ease(lt / 1.0)) * (1.3 if ck else 1.0), cx=540, cy=1150)
        templo(F, 250, PISO, tam=360, col="rojo", t=t, k=back(lt / 0.35))
        templo(F, 830, PISO, tam=360, col="rojo", t=t, k=back((lt - 0.12) / 0.35), pisos=3)
        camino_puntos(F, 330, 750, 1010, av, t)
        reloj_arena(F, 540, PISO + 10, tam=260, t=t, avance=av, k=back((lt - 0.25) / 0.35))
        F.restore()
        chip(F, W / 2, CHIP_Y, "EN KIOTO", 110, col=hx("FF6FCB"), k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: los templos se vuelven una torre y un establo del mapa; el mismo reloj
        u = t - te + 0.1
        fondo(F, t, top=hx("021A12"), bot=hx("0E5236"), luz=VERDE)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, u / 3), cx=540, cy=1120)
        torre(F, 240, PISO, tam=400, t=t, k=back(u / 0.35))
        establo(F, 830, PISO, tam=340, t=t, k=back((u - 0.12) / 0.35))
        camino_puntos(F, 330, 720, 1010, av, t)
        reloj_arena(F, 540, PISO + 10, tam=260, t=t, avance=av)
        F.restore()
        chip(F, W / 2, CHIP_Y, "MISMO TIEMPO", 110, col=VERDE_L, k=back(u / 0.3))
        if u < 0.5: chispa(F, 240, 1000, u / 0.5, col=AMA, n=12); chispa(F, 830, 1050, u / 0.5, col=AMA, n=12)

def esc_H(F, t, lt, e):
    tl = tw(7, "lugares")
    fondo(F, t, top=hx("02121E"), bot=hx("0A3450"), luz=CIAN)
    if t < tl - 0.1:
        # toma 1: entran tres globos de diálogo con distancias
        F.save(); camf(F, zoom=lerp(1.0, 1.05, lt / 2), cx=540, cy=1050)
        for n, (x, y) in enumerate(((300, 920), (760, 1000), (430, 1180))):
            burbuja(F, x, y, 380, 170, back((lt - 0.25 * n) / 0.35), t, n)
        F.restore()
        chip(F, W / 2, CHIP_Y, "DISTANCIAS", 110, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: zoom a un globo: dentro, templo ↔ torre
        u = t - tl + 0.1
        F.save(); camf(F, zoom=lerp(1.25, 1.1, ease(u / 0.6)), cx=540, cy=1080)
        c = F.c
        rrect(c, 140, 900, 800, 300, 40); c.set_source_rgba(1, 1, 1, 1); c.fill()
        templo(F, 300, 1160, tam=200, col="rojo", t=t, k=back(u / 0.3))
        torre(F, 780, 1160, tam=220, t=t, k=back((u - 0.12) / 0.3))
        c.move_to(390, 1080); c.line_to(690, 1080); c.set_dash([18, 12]); c.set_source_rgba(*CIAN_D[:3], 1); c.set_line_width(9); c.stroke(); c.set_dash([])
        F.restore()
        chip(F, W / 2, CHIP_Y, "LUGARES CONOCIDOS", 84, col=AMA, k=back(u / 0.3))

def esc_I(F, t, lt, e):
    tz = tw(8, "zelda")
    if t < tz - 0.1:
        # toma 1: reloj de arena que se da vuelta frente al mapa
        fondo(F, t)
        ventana(F); F.save(); camf(F, zoom=lerp(1.4, 1.15, ease(lt / 0.8)), cx=MX, cy=MY)
        mapa(F, t, MX, MY); hoja(F, t, MX, MY)
        F.restore(); fin_ventana(F)
        reloj_arena(F, 540, 1240, tam=280, t=t, avance=1 - ease(lt / 0.6), k=back(lt / 0.3))
    else:
        esc_A(F, t, t - tz + 0.1, e, final=True)

def gesto_zelda(t):
    if t < ini(1) or ini(4) <= t < ini(5) or tw(6, "eso") <= t < ini(7): return "wow"
    if ini(1) <= t < tw(1, "kioto") or ini(5) <= t < ini(6): return "duda"
    return "feliz"
usar_gestos(gesto_zelda)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I}

def sfx():
    ev = [("boom", 0.02, 0.14), ("whoosh", 0.05, 0.14), ("pop", 0.75, 0.1, 700), ("whoosh", tw(0, "ciudad") - 0.05, 0.12)]
    ev += [("whoosh", ini(1), 0.12), ("pop", tw(1, "kioto") + 0.35, 0.14, 500), ("ding", tw(1, "kioto") + 0.4, 0.12, 1175),
           ("pop", ini(2) + 0.2, 0.12, 600), ("ding", tw(2, "nintendo"), 0.14, 1318),
           ("pop", ini(3) + 0.1, 0.1, 800), ("whoosh", tw(3, "encima") - 0.1, 0.14), ("boom", tw(3, "encima") + 0.6, 0.12),
           ("boom", ini(4), 0.16), ("buzz", tw(4, "copiar"), 0.16),
           ("whoosh", ini(5), 0.16), ("boom", ini(5) + 0.5, 0.12), ("ding", ini(5) + 0.8, 0.12, 988),
           ("pop", ini(6) + 0.1, 0.12, 600), ("pop", ini(6) + 0.25, 0.12, 700), ("whoosh", tw(6, "eso") - 0.1, 0.14),
           ("pop", tw(6, "eso") + 0.05, 0.12, 800), ("pop", tw(6, "eso") + 0.2, 0.12, 900),
           ("pop", ini(7) + 0.1, 0.1, 700), ("pop", ini(7) + 0.35, 0.1, 800), ("pop", ini(7) + 0.6, 0.1, 900),
           ("whoosh", tw(7, "lugares") - 0.1, 0.12), ("whoosh", ini(8), 0.12), ("ding", voz[8]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
