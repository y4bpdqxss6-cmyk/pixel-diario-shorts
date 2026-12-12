"""Short Pixel Diario 2026-12-11 (noche) — Zelda: Ocarina of Time iba a ser en primera persona.
Guion de la cola (pixel-diario-shorts: shorts/cola/2026-12-11-2-zelda-ocarina-primera-persona.md).
Nada de Link, su gorro, la espada maestra, el escudo hyliano, la Trifuerza, la ocarina, la tipografía ni el logo:
espada y escudo genéricos, maniquí de polígonos sin rasgos, criaturas inventadas con criatura(), consola genérica del motor.
Paleta "bosque de noche": verde muy oscuro + lima + magenta (cian solo en la malla 3D). Música "aventura".
Gancho: visor en primera persona con el campo que avanza y un ojo gigante que se abre en el s ~0.7 y parpadea.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en lima.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Zelda: Ocarina of Time iba a jugarse sin ver a Link.", "Zelda: Ocarina of Táim iba a jugarse sin ver a Link.", 1.08),
 ("B", "Nintendo armaba su primer Zelda en 3D, para el Nintendo 64.", "Nintendo armaba su primer Zelda en tres dé, para el Nintendo sesenta y cuatro.", 1.14),
 ("C", "Y Miyamoto propuso algo raro: que Link no apareciera.", "Y Miyamoto propuso algo raro: que Link no apareciera.", 1.1),
 ("D", "Ibas a ver todo por sus ojos, como en un juego de disparos.", "Ibas a ver todo por sus ojos, como en un juego de disparos.", 1.14),
 ("E", "Y al aparecer un enemigo, la cámara saltaba a una pelea vista de lado.", "Y al aparecer un enemigo, la cámara saltaba a una pelea vista de lado.", 1.15),
 ("F", "Pero había un problema: Yoshiaki Koizumi estaba modelando a Link… y no soportaba que no se viera.", "Pero había un problema: Yoshiaki Koizumi estaba modelando a Link... y no soportaba que no se viera.", 1.12),
 ("G", "Hicieron pruebas en primera persona, no convencieron, y el héroe volvió a salir en pantalla.", "Hicieron pruebas en primera persona, no convencieron, y el héroe volvió a salir en pantalla.", 1.15),
 ("H", "Si no fuera por él, Zelda: Ocarina of Time se jugaría sin ver a Link.", "Si no fuera por él, Zelda: Ocarina of Táim se jugaría sin ver a Link.", 1.08),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "tus", "para", "sin", "como", "había", "estaba", "volvió", "iba", "ver"}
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
    if _cur: _ng.append(_cur)
    for i in range(len(_ng) - 1):
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    _s["grp"] = [g for g in _ng if g]

# cortes a mano: cada grupo cierra en puntuación o en una idea completa
CORTES = [[4, 7], [5, 6], [5, 4], [4, 3, 6], [5, 3, 6], [4, 2, 4, 3, 4], [5, 2, 4, 4], [5, 4, 6]]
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.01, 0.05, 0.03, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.66, 1, 0.24, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "ZELDA: SIN LINK"
GANCHO["resalta"] = ["SIN"]
GANCHO["col"] = hx("A8FF3E")

# ---------- paleta ----------
N1, N2 = hx("021009"), hx("08331F")
LIMA, LIMA2 = hx("A8FF3E"), hx("4FA80F")
MAG, MAG2 = hx("FF3DC8"), hx("A3127C")
CIAN = hx("3FE6FF")
BLANCO = hx("F4FFF6")
TINTA = hx("06120A")
ACERO, ACERO2 = hx("DDE6F0"), hx("6A7890")
GRIS, GRIS2 = hx("C9D3E0"), hx("5E6A80")
CHIP_Y = 430

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.97, 0.88), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def fondo(F, t, top=N1, bot=N2, luz=LIMA, gx=640, gy=1050, a_luz=0.30):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.6, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 780, [(0, (*luz[:3], a_luz)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    rr = np.random.default_rng(21)
    for i in range(30):   # luciérnagas
        x = float(rr.uniform(0, W)) + 30 * math.sin(t * 0.8 + i); y = float(rr.uniform(240, 1250)) + 20 * math.cos(t * 0.6 + i)
        a = 0.25 + 0.3 * math.sin(t * 2.4 + i * 1.7)
        c.set_source_rgba(*LIMA[:3], max(0, a)); c.arc(x, y, float(rr.uniform(2, 4.5)), 0, 6.3); c.fill()

def etiqueta(F, x, y, txt, col, k, size=72, fg=TINTA):
    if k <= 0.01: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*fg[:3], 1))
    c.restore()

def ent(lt, d=0.3):
    """entrada de etiqueta después del fundido de escena (0.3 s): nunca dos etiquetas a la vez"""
    return back((lt - d) / 0.3)

# ---------- objetos genéricos ----------
def campo(F, t, vel=1.0, hz=900, col=LIMA, a=1.0, cielo=True):
    """campo verde en 3D que avanza hacia la cámara (vista en primera persona)"""
    c = F.c
    if cielo:
        c.set_source(lgrad(0, 200, 0, hz, [(0, (*N1[:3], 1)), (1, (*hx("0E4A30")[:3], 1))])); c.rectangle(-900, -900, W + 1800, hz + 900); c.fill()
        # colinas lejanas
        c.move_to(-200, hz)
        for i in range(0, 15):
            x = -200 + i * 120; c.line_to(x, hz - 70 - 50 * math.sin(i * 1.3))
        c.line_to(W + 200, hz); c.close_path(); c.set_source_rgba(*hx("0A2E1E")[:3], a); c.fill()
    c.set_source(lgrad(0, hz, 0, H, [(0, (*hx("0B3B22")[:3], a)), (1, (*hx("1E7A3A")[:3], a))])); c.rectangle(-900, hz, W + 1800, H); c.fill()
    for cc, w, al in ((F.g, 8, 0.35), (c, 3, 0.8)):
        cc.set_source_rgba(*col[:3], al * a); cc.set_line_width(w)
        for i in range(-12, 13):   # líneas hacia el horizonte
            cc.move_to(W / 2 + i * 26, hz); cc.line_to(W / 2 + i * 300, H + 200); cc.stroke()
        off = (t * vel) % 1
        for j in range(12):        # líneas horizontales que se acercan
            u = (j + off) / 12; y = hz + (H + 200 - hz) * u ** 2.2
            cc.move_to(-900, y); cc.line_to(W + 900, y); cc.stroke()
    # matas de pasto que pasan
    rr = np.random.default_rng(3)
    for i in range(14):
        u = ((float(rr.uniform(0, 1)) + t * vel * 0.08) % 1)
        y = hz + (H - hz) * u ** 2.2; x = W / 2 + float(rr.uniform(-1, 1)) * 60 * (1 + 14 * u ** 2)
        s = 6 + 40 * u ** 2
        c.set_source_rgba(*LIMA2[:3], a)
        for d in (-1, 0, 1):
            c.move_to(x + d * s * 0.5, y); c.line_to(x + d * s * 0.9, y - s * 1.6); c.line_to(x + d * s * 0.5 + s * 0.2, y); c.close_path(); c.fill()

def espada(F, x, y, s, rot=-0.35, a=1.0):
    """espada genérica de hoja recta, vista desde el jugador (abajo a la derecha)"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-34, 0); c.line_to(-34, -520); c.line_to(0, -600); c.line_to(34, -520); c.line_to(34, 0); c.close_path()
    c.set_source(lgrad(-34, -600, 34, 0, [(0, (*ACERO[:3], a)), (1, (*ACERO2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0.1, 0.12, 0.18, a); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6 * a); c.rectangle(-18, -500, 10, 470); c.fill()
    rrect(c, -110, -10, 220, 40, 14); c.set_source_rgba(*hx("8A5A2A")[:3], a); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(6); c.stroke()
    rrect(c, -26, 30, 52, 170, 14); c.set_source_rgba(*hx("5A3416")[:3], a); c.fill_preserve(); c.stroke()
    c.restore()

def escudo_red(F, x, y, r, a=1.0):
    """escudo redondo genérico de madera con aro de metal"""
    c = F.c
    c.set_source(rgrad(x - r * 0.3, y - r * 0.3, 10, r * 1.1, [(0, (*hx("D88A3A")[:3], a)), (1, (*hx("6E3A12")[:3], a))])); c.arc(x, y, r, 0, 6.3); c.fill_preserve()
    c.set_source_rgba(*ACERO2[:3], a); c.set_line_width(r * 0.16); c.stroke()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.arc(x, y, r * 1.08, 0, 6.3); c.stroke()
    c.set_source_rgba(*ACERO[:3], a); c.arc(x, y, r * 0.22, 0, 6.3); c.fill()

def ojo(F, x, y, r, abre, t, mira=0.0, col_iris=LIMA):
    """ojo gigante genérico que se abre (abre 0..1) y mira a los lados"""
    c = F.c
    h = r * 0.62 * max(0.02, abre)
    def contorno(cc):
        cc.move_to(x - r, y); cc.curve_to(x - r * 0.5, y - h * 1.6, x + r * 0.5, y - h * 1.6, x + r, y)
        cc.curve_to(x + r * 0.5, y + h * 1.6, x - r * 0.5, y + h * 1.6, x - r, y); cc.close_path()
    contorno(F.g); F.g.set_source_rgba(*col_iris[:3], 0.35); F.g.fill()
    contorno(c); c.set_source_rgba(0.96, 0.98, 1, 1); c.fill_preserve()
    c.save(); c.clip()
    ix = x + mira * r * 0.35
    c.set_source(rgrad(ix - r * 0.1, y - r * 0.1, 4, r * 0.42, [(0, (*mezcla(col_iris, (1, 1, 1, 1), 0.3)[:3], 1)), (1, (*mezcla(col_iris, (0, 0, 0, 1), 0.45)[:3], 1))]))
    c.arc(ix, y, r * 0.4, 0, 6.3); c.fill()
    c.set_source_rgba(0.02, 0.03, 0.05, 1); c.arc(ix, y, r * 0.18, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(ix - r * 0.12, y - r * 0.12, r * 0.07, 0, 6.3); c.fill()
    c.restore()
    contorno(c); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(max(6, r * 0.07)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def mira_fps(F, x, y, r, a=1.0, col=LIMA):
    c = F.c
    for cc, w, al in ((F.g, 18, 0.5), (c, 8, 1)):
        cc.set_source_rgba(*col[:3], al * a); cc.set_line_width(w); cc.arc(x, y, r, 0, 6.3); cc.stroke()
        for ang in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
            cc.move_to(x + r * 0.5 * math.cos(ang), y + r * 0.5 * math.sin(ang)); cc.line_to(x + r * 1.4 * math.cos(ang), y + r * 1.4 * math.sin(ang)); cc.stroke()
    c.set_source_rgba(*col[:3], a); c.arc(x, y, 10, 0, 6.3); c.fill()

def maniqui(F, x, y, s, t, a=1.0, alambre=False, col=GRIS, col2=GRIS2, giro=0.0, espalda=False):
    """maniquí genérico de polígonos, sin rasgos ni ropa (y = suelo). giro escala en x para simular rotación"""
    c = F.c
    sx = math.cos(giro) if alambre else 1.0
    resp = 1 + 0.015 * math.sin(t * 2.2)
    piezas = [  # polígonos (coordenadas con el suelo en 0, alto ~ 1000)
        [(-60, -1000), (60, -1000), (90, -900), (60, -800), (-60, -800), (-90, -900)],      # cabeza hexagonal
        [(-30, -800), (30, -800), (30, -760), (-30, -760)],                                 # cuello
        [(-170, -760), (170, -760), (120, -420), (-120, -420)],                             # torso
        [(-170, -760), (-230, -740), (-260, -400), (-200, -390)],                           # brazo izq
        [(170, -760), (230, -740), (260, -400), (200, -390)],                               # brazo der
        [(-120, -420), (-10, -420), (-30, 0), (-120, 0)],                                   # pierna izq
        [(10, -420), (120, -420), (120, 0), (30, 0)],                                       # pierna der
    ]
    c.save(); c.translate(x, y); c.scale(s * sx, s * resp)
    for n, p in enumerate(piezas):
        c.move_to(*p[0])
        for q in p[1:]: c.line_to(*q)
        c.close_path()
        if alambre:
            c.set_source_rgba(*CIAN[:3], 0.12 * a); c.fill_preserve()
            c.set_source_rgba(*CIAN[:3], a); c.set_line_width(5 / s); c.stroke()
            # diagonales de la malla
            c.set_source_rgba(*CIAN[:3], 0.6 * a); c.set_line_width(3 / s)
            for i in range(len(p)):
                for j in range(i + 2, len(p)):
                    if (i, j) != (0, len(p) - 1): c.move_to(*p[i]); c.line_to(*p[j])
            c.stroke()
        else:
            xs = [q[0] for q in p]; ys = [q[1] for q in p]
            c.set_source(lgrad(min(xs), min(ys), max(xs), max(ys), [(0, (*mezcla(col, (1, 1, 1, 1), 0.25)[:3], a)), (1, (*col2[:3], a))]))
            c.fill_preserve(); c.set_source_rgba(0.08, 0.1, 0.16, a); c.set_line_width(7 / s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()

def cubo_malla(F, x, y, r, t, a=1.0, col=CIAN):
    """cubo de polígonos en 3D que gira"""
    ang = t * 1.2; inc = 0.5
    pts = []
    for vx in (-1, 1):
        for vy in (-1, 1):
            for vz in (-1, 1):
                X = vx * math.cos(ang) - vz * math.sin(ang); Z = vx * math.sin(ang) + vz * math.cos(ang)
                Y = vy * math.cos(inc) - Z * math.sin(inc); Z2 = vy * math.sin(inc) + Z * math.cos(inc)
                f = 1 / (1 + 0.18 * Z2)
                pts.append((x + X * r * f, y + Y * r * f))
    aristas = [(i, j) for i in range(8) for j in range(i + 1, 8) if bin(i ^ j).count("1") == 1]
    for cc, w, al in ((F.g, 22, 0.5), (F.c, 9, 1)):
        cc.set_source_rgba(*col[:3], al * a); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND)
        for i, j in aristas: cc.move_to(*pts[i]); cc.line_to(*pts[j])
        cc.stroke()
    for p in pts:
        F.c.set_source_rgba(1, 1, 1, a); F.c.arc(p[0], p[1], 12, 0, 6.3); F.c.fill()

def monitor(F, x, y, w, h, a=1.0):
    """monitor genérico de computadora para la pantalla de modelado"""
    c = F.c
    rrect(c, x - w / 2 - 30, y - h / 2 - 30, w + 60, h + 60, 30); c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (*hx("3A4256")[:3], a)), (1, (*hx("161A26")[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(8); c.stroke()
    rrect(c, x - w / 2, y - h / 2, w, h, 12); c.set_source_rgba(0.02, 0.05, 0.08, a); c.fill()
    c.set_source_rgba(*CIAN[:3], 0.12 * a); c.set_line_width(2)
    for i in range(1, 8):
        c.move_to(x - w / 2, y - h / 2 + i * h / 8); c.line_to(x + w / 2, y - h / 2 + i * h / 8); c.stroke()
        c.move_to(x - w / 2 + i * w / 8, y - h / 2); c.line_to(x - w / 2 + i * w / 8, y + h / 2); c.stroke()
    c.set_source_rgba(*hx("2A3044")[:3], a); c.rectangle(x - 50, y + h / 2 + 30, 100, 60); c.fill()
    rrect(c, x - 170, y + h / 2 + 86, 340, 30, 12); c.fill()

def cursor(F, x, y, a=1.0):
    c = F.c; c.move_to(x, y); c.line_to(x, y + 70); c.line_to(x + 18, y + 54); c.line_to(x + 32, y + 84); c.line_to(x + 44, y + 78)
    c.line_to(x + 30, y + 50); c.line_to(x + 52, y + 48); c.close_path()
    c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()

def pantallita(F, x, y, w, h, t, a=1.0, tachada=0.0):
    """mini pantalla de prueba con un visor en primera persona"""
    c = F.c
    rrect(c, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 18); c.set_source_rgba(*hx("2A3044")[:3], a); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(6); c.stroke()
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 8); c.clip()
    c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (*N1[:3], a)), (0.45, (*hx("0E4A30")[:3], a)), (0.46, (*hx("0B3B22")[:3], a)), (1, (*hx("1E7A3A")[:3], a))]))
    c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    c.set_source_rgba(*LIMA[:3], 0.7 * a); c.set_line_width(2)
    hz = y - h / 2 + h * 0.45
    for i in range(-5, 6): c.move_to(x + i * 8, hz); c.line_to(x + i * 60, y + h / 2); c.stroke()
    off = (t * 1.2) % 1
    for j in range(5):
        yy = hz + (h * 0.55) * ((j + off) / 5) ** 2; c.move_to(x - w, yy); c.line_to(x + w, yy); c.stroke()
    c.set_source_rgba(*ACERO[:3], a); c.move_to(x + w * 0.3, y + h / 2); c.line_to(x + w * 0.42, y - h * 0.05); c.line_to(x + w * 0.46, y + h / 2); c.close_path(); c.fill()
    c.restore()
    if tachada > 0:
        for cc, wl, al in ((F.g, 40, 0.6), (c, 22, 1)):
            cc.set_source_rgba(*MAG[:3], al * a); cc.set_line_width(wl); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            p = min(1, tachada * 2); q = max(0, tachada * 2 - 1)
            cc.move_to(x - w * 0.42, y - h * 0.42); cc.line_to(x - w * 0.42 + w * 0.84 * p, y - h * 0.42 + h * 0.84 * p); cc.stroke()
            if q > 0: cc.move_to(x + w * 0.42, y - h * 0.42); cc.line_to(x + w * 0.42 - w * 0.84 * q, y - h * 0.42 + h * 0.84 * q); cc.stroke()

def triangulo_alerta(F, x, y, r, t, a=1.0):
    c = F.c; pul = 1 + 0.05 * math.sin(t * 10)
    c.save(); c.translate(x, y); c.scale(pul, pul)
    for cc, glow in ((F.g, True), (c, False)):
        if glow:
            cc.save(); cc.translate(x, y); cc.scale(pul, pul)
        cc.move_to(0, -r); cc.line_to(r * 0.95, r * 0.7); cc.line_to(-r * 0.95, r * 0.7); cc.close_path()
        if glow:
            cc.set_source_rgba(*MAG[:3], 0.6 * a); cc.fill(); cc.restore()
        else:
            cc.set_source(lgrad(0, -r, 0, r, [(0, (*mezcla(MAG, (1, 1, 1, 1), 0.3)[:3], a)), (1, (*MAG2[:3], a))])); cc.fill_preserve()
            cc.set_source_rgba(0, 0, 0, a); cc.set_line_width(14); cc.set_line_join(cairo.LINE_JOIN_ROUND); cc.stroke()
    c.restore()
    texto(c, "!", x, y + r * 0.12, r * 1.05, (1, 1, 1, a))

# ---------- escenas ----------
def visor(F, t, t0, final=False):
    """vista en primera persona: campo que avanza, espada y escudo, ojo gigante encima"""
    lt = t - t0
    bob = 10 * math.sin(t * 7)
    F.save(); camf(F, zoom=lerp(1.0, 1.05, ease(lt / 2.5)), cx=640, cy=1100)
    campo(F, t, vel=1.3)
    # el ojo se abre en el s ~0.6 (algo grande cambia antes del s 2) y parpadea en el s ~1.9
    ab = 0.18 + 0.82 * ease((lt - 0.35) / 0.35)
    if 1.8 < lt < 2.05: ab = abs(lt - 1.925) / 0.125
    ojo(F, 640, 1030, 230 * (0.9 + 0.1 * back(lt / 0.4)), ab, t, mira=math.sin(lt * 2.4))
    espada(F, 930, 1760 + bob, 0.95, rot=-0.32 + 0.04 * math.sin(t * 3.5))
    escudo_red(F, 470, 1600 + bob, 120)
    F.restore()

def esc_A(F, t, lt, e):
    visor(F, t, 0.0)

def esc_B(F, t, lt, e):
    t3 = tw(1, "3D")
    if t < t3 - 0.1:
        fondo(F, t, top=hx("040A14"), bot=hx("10243A"), luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 1.6), cx=640, cy=1150)
        consola(F, 640, 1330, tam=700, col="gris", t=t, mandos=4, k=back(lt / 0.4))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "NINTENDO 64", CIAN, ent(lt), size=84)
    else:
        lt2 = t - t3 + 0.1
        fondo(F, t, top=hx("02120A"), bot=hx("0C3A24"), luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt2 / 0.4)), cx=640, cy=1120)
        cubo_malla(F, 640, 1120, 230 * min(1.08, back(lt2 / 0.35)), t, col=LIMA)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "PRIMER ZELDA EN 3D", LIMA, back(lt2 / 0.3), size=76)

def esc_C(F, t, lt, e):
    tq = tw(2, "que")
    if t < tq - 0.1:
        fondo(F, t, top=hx("06080E"), bot=hx("1A2236"), luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 1.5), cx=640, cy=1200)
        maniqui(F, 640, 1560, 0.62 * min(1.06, back(lt / 0.4)), t)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "IDEA DE MIYAMOTO", LIMA, ent(lt), size=76)
    else:
        lt2 = t - tq + 0.1
        fondo(F, t, top=hx("12020E"), bot=hx("3A0A2C"), luz=MAG)
        borra = ease((lt2 - 0.3) / 0.5)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(lt2 / 0.4)), cx=640, cy=1200)
        maniqui(F, 640, 1560, 0.62, t, a=1 - borra)
        F.restore()
        if lt2 > 0.3: chispa(F, 640, 1250, min(1, max(0.01, (lt2 - 0.3) / 0.7)), col=MAG, n=20)
        if borra > 0.5:   # queda el contorno punteado vacío
            c = F.c; c.set_source_rgba(1, 1, 1, 0.5 * (borra - 0.5) * 2); c.set_line_width(6); c.set_dash([18, 14])
            rrect(c, 470, 940, 340, 630, 40); c.stroke(); c.set_dash([])
        etiqueta(F, W / 2, CHIP_Y, "SIN HÉROE", MAG, back(lt2 / 0.3), size=96, fg=BLANCO)

def esc_D(F, t, lt, e):
    tdi = tw(3, "disparos")
    lt0 = t - ini(3)
    F.save()
    z = lerp(1.0, 1.04, lt0 / 3) if t < tdi - 0.1 else lerp(1.25, 1.12, ease((t - tdi) / 0.4))
    camf(F, zoom=z, cx=640, cy=1050)
    campo(F, t, vel=1.6)
    bob = 12 * math.sin(t * 7)
    espada(F, 930, 1760 + bob, 0.95, rot=-0.3)
    F.restore()
    if t < tdi - 0.1:
        mira_fps(F, 640, 1060, 90 * min(1, back(lt / 0.4)))
        etiqueta(F, W / 2, CHIP_Y, "PRIMERA PERSONA", LIMA, ent(lt), size=80)
    else:
        lt2 = t - tdi + 0.1
        mira_fps(F, 640, 1060, 140 * min(1.1, back(lt2 / 0.3)), col=MAG)
        for i in range(3):   # marcadores de impacto
            ang = t * 2 + i * 2.1
            mira_fps(F, 640 + 260 * math.cos(ang), 1080 + 120 * math.sin(ang), 40, a=0.7, col=MAG)
        etiqueta(F, W / 2, CHIP_Y, "COMO UN SHOOTER", MAG, back(lt2 / 0.3), size=80, fg=BLANCO)

def esc_E(F, t, lt, e):
    tpe = tw(4, "pelea")
    if t < tpe - 0.1:
        F.save(); camf(F, zoom=lerp(1.0, 1.08, ease(lt / 2)), cx=640, cy=1100, rot=0.01 * math.sin(t * 20) * max(0, 1 - lt))
        campo(F, t, vel=0.5)
        criatura(F, 640, 1380, tam=440, col="violeta", forma="gota", cara="concentrado", t=t, k=back((lt - 0.2) / 0.4), cuernos=True, semilla=3)
        espada(F, 930, 1760 + 10 * math.sin(t * 7), 0.95, rot=-0.3)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "¡UN ENEMIGO!", MAG, ent(lt), size=86, fg=BLANCO)
    else:
        lt2 = t - tpe + 0.1
        fondo(F, t, top=hx("0A0614"), bot=hx("2A1446"), luz=MAG)
        c = F.c
        # vista de lado: piso plano y dos rivales de perfil
        c.set_source_rgba(*LIMA2[:3], 1); c.rectangle(-100, 1420, W + 200, 40); c.fill()
        c.set_source_rgba(*hx("0B3B22")[:3], 1); c.rectangle(-100, 1460, W + 200, 600); c.fill()
        dx = 30 * math.sin(t * 5)
        maniqui(F, 420 + dx, 1420, 0.42 * min(1.05, back(lt2 / 0.35)), t, col=LIMA, col2=LIMA2)
        criatura(F, 840 - dx, 1420, tam=340, col="violeta", forma="gota", cara="concentrado", t=t, k=back(lt2 / 0.35), cuernos=True, semilla=3)
        texto(c, "VS", 640, 1080, 140 * min(1.1, back((lt2 - 0.15) / 0.3)), (*MAG[:3], 1))
        etiqueta(F, W / 2, CHIP_Y, "PELEA DE LADO", LIMA, back(lt2 / 0.3), size=84)

def esc_F(F, t, lt, e):
    tko = tw(5, "Yoshiaki"); tso = tw(5, "soportaba")
    if t < tko - 0.1:
        # el cambio más fuerte: fondo magenta y alerta gigante
        fondo(F, t, top=hx("2A0020"), bot=hx("8A0E5E"), luz=MAG, a_luz=0.45)
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.35)), cx=640, cy=1120, rot=0.015 * math.sin(t * 30) * max(0, 1 - lt))
        triangulo_alerta(F, 640, 1120, 260 * min(1.08, back(lt / 0.35)), t)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "PERO…", BLANCO, ent(lt), size=100)
    elif t < tso - 0.1:
        lt2 = t - tko + 0.1
        fondo(F, t, top=hx("020A10"), bot=hx("0A2A36"), luz=CIAN)
        monitor(F, 640, 1130, 640, 470, a=min(1, lt2 / 0.2))
        maniqui(F, 640, 1340, 0.36 * min(1.05, back(lt2 / 0.35)), t, alambre=True, giro=t * 1.6)
        cx_ = 760 + 90 * math.sin(t * 2.5); cy_ = 1050 + 50 * math.cos(t * 3)
        cursor(F, cx_, cy_)
        etiqueta(F, W / 2, CHIP_Y, "KOIZUMI LO MODELABA", CIAN, back(lt2 / 0.3), size=70)
    else:
        lt3 = t - tso + 0.1
        fondo(F, t, top=hx("021009"), bot=hx("0C4028"), luz=LIMA, a_luz=0.42)
        relleno = ease((lt3 - 0.2) / 0.6)
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt3 / 0.4)), cx=640, cy=1150)
        maniqui(F, 640, 1560, 0.6, t, alambre=True, giro=0.3 * math.sin(t))
        maniqui(F, 640, 1560, 0.6, t, a=relleno, col=LIMA, col2=LIMA2)
        F.restore()
        destellos(F, 640, 1200, t, n=10, rad=360, k=relleno, col=LIMA)
        etiqueta(F, W / 2, CHIP_Y, "QUERÍA VERLO", LIMA, back(lt3 / 0.3), size=90)

def esc_G(F, t, lt, e):
    tno = tw(6, "no"); tyh = tw(6, "héroe") - 0.25
    fondo(F, t, top=hx("040812"), bot=hx("141E34"), luz=CIAN)
    if t < tyh - 0.1:
        tach = 0.0 if t < tno - 0.1 else ease((t - tno + 0.1) / 0.6)
        xs = (330, 640, 950)
        for i, x in enumerate(xs):
            k = back((lt - 0.15 * i) / 0.35)
            if k <= 0.01: continue
            c = F.c; c.save(); c.translate(x, 1120); c.scale(min(1.06, k), min(1.06, k)); c.translate(-x, -1120)
            pantallita(F, x, 1120, 250, 190, t + i, tachada=max(0, min(1, tach * 1.4 - i * 0.2)))
            c.restore()
        if t < tno - 0.1: etiqueta(F, W / 2, CHIP_Y, "PRUEBAS", CIAN, ent(lt), size=92)
        else: etiqueta(F, W / 2, CHIP_Y, "NO CONVENCIERON", MAG, back((t - tno + 0.1) / 0.3), size=80, fg=BLANCO)
    else:
        lt2 = t - tyh + 0.1
        # la cámara se aleja: el héroe (maniquí genérico) se ve de espaldas en el campo
        z = lerp(1.6, 1.0, ease(lt2 / 0.9))
        F.save(); camf(F, zoom=z, cx=640, cy=1250)
        campo(F, t, vel=0.8)
        maniqui(F, 640, 1600, 0.55, t, col=LIMA, col2=LIMA2, espalda=True)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "VUELVE A VERSE", LIMA, back(lt2 / 0.3), size=84)

def esc_H(F, t, lt, e):
    tz = tw(7, "Zelda")
    if t < tz - 0.1:
        # toma 1: regresa la pantalla de modelado (el que lo salvó)
        fondo(F, t, top=hx("020A10"), bot=hx("0A2A36"), luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.0, 1.08, ease(lt / 1.2)), cx=640, cy=1130)
        monitor(F, 640, 1130, 640, 470)
        maniqui(F, 640, 1340, 0.36, t, alambre=True, giro=t * 1.6)
        maniqui(F, 640, 1340, 0.36, t, a=0.85, col=LIMA, col2=LIMA2)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "GRACIAS A ÉL", CIAN, ent(lt), size=86)
    else:
        lt2 = t - tz + 0.1
        visor(F, t, tz - 0.5)
        chip(F, W / 2, CHIP_Y, "ZELDA: SIN LINK", 92, col=LIMA, fondo=hx("06120A", 0.9), k=back(lt2 / 0.3))

def gesto_z(t):
    if tw(5, "Pero") <= t < tw(5, "Yoshiaki") or tw(6, "héroe") - 0.35 <= t < ini(7) or tw(2, "que") <= t < ini(3): return "wow"
    if ini(4) <= t < tw(4, "pelea") or tw(6, "no") <= t < tw(6, "héroe") - 0.35: return "duda"
    return "feliz"
usar_gestos(gesto_z)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H}

CORTES_T = [ini(i) for i in range(1, 8)] + [tw(7, "Zelda") - 0.1, tw(1, "3D") - 0.1, tw(2, "que") - 0.1, tw(3, "disparos") - 0.1, tw(4, "pelea") - 0.1,
            tw(5, "Yoshiaki") - 0.1, tw(5, "soportaba") - 0.1, tw(6, "no") - 0.1, tw(6, "héroe") - 0.35]
def _con_golpe(fn):
    def f(F, t, lt, e):
        motor.FONDO_LLENO["on"] = True
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("whoosh", 0.02, 0.14), ("ding", 0.55, 0.12, 988), ("pop", 1.85, 0.06, 900)]
    ev += [("whoosh", ini(1), 0.12), ("pop", tw(1, "Nintendo"), 0.08, 700), ("boom", tw(1, "3D") - 0.1, 0.12),
           ("whoosh", ini(2), 0.12), ("ding", tw(2, "Miyamoto"), 0.1, 880), ("buzz", tw(2, "que") - 0.1, 0.1), ("pop", tw(2, "apareciera"), 0.12, 500),
           ("whoosh", ini(3), 0.12), ("pew", tw(3, "disparos"), 0.14), ("pew", tw(3, "disparos") + 0.25, 0.1),
           ("whoosh", ini(4), 0.12), ("buzz", tw(4, "enemigo"), 0.1), ("boom", tw(4, "pelea") - 0.1, 0.14),
           ("boom", ini(5), 0.18), ("whoosh", tw(5, "Yoshiaki") - 0.1, 0.12), ("ding", tw(5, "soportaba") - 0.1, 0.14, 1175),
           ("whoosh", ini(6), 0.12), ("buzz", tw(6, "no"), 0.12), ("whoosh", tw(6, "héroe") - 0.35, 0.16), ("ding", tw(6, "pantalla"), 0.14, 1318),
           ("whoosh", ini(7), 0.12), ("boom", tw(7, "Zelda") - 0.1, 0.12), ("ding", voz[7]["fin"] - 0.4, 0.14, 988)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
