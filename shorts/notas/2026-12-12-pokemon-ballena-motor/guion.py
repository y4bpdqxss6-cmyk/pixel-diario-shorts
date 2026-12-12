"""Short Pixel Diario 2026-12-12 (mañana) — Pokémon tiene una ballena que pesa 398 kilos.
Guion de la cola (shorts/cola/2026-12-12-1-pokemon-ballena-pesa-como-cinco-personas.md). Nada de Wailord, Pokébolas,
la Pokédex, el logo ni la tipografía: ballena original (criatura() del motor, forma "gota", turquesa, sin manchas ni
panza crema) con una cola dibujada aparte, ballena realista genérica, báscula, autobús sin marca, siluetas sin rasgos.
Paleta "mar profundo": azul petróleo + coral + amarillo (rojo solo en el giro). Música "retro".
Gancho: la ballena cae sobre una báscula y el marcador sube de golpe a 398.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en coral.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon tiene una ballena de 14 metros que pesa como cinco personas.", "Pokémon tiene una ballena de catorce metros que pesa como cinco personas.", 1.08),
 ("B", "Se llama Wailord, y su ficha oficial lo dice clarito.", "Se llama Wéilord, y su ficha oficial lo dice clarito.", 1.12),
 ("C", "14.5 metros de largo.", "Catorce metros y medio de largo.", 1.1),
 ("D", "Más que un autobús de ciudad.", "Más que un autobús de ciudad.", 1.1),
 ("E", "Y pesa 398 kilos.", "Y pesa trescientos noventa y ocho kilos.", 1.08),
 ("F", "Pero eso es lo que pesan cinco adultos juntos.", "Pero eso es lo que pesan cinco adultos juntos.", 1.1),
 ("G", "Una ballena real de ese tamaño pesa decenas de toneladas.", "Una ballena real de ese tamaño pesa decenas de toneladas.", 1.1),
 ("H", "O sea: para pesar tan poco, por dentro tendría que estar casi hueca… como un globo.", "O sea: para pesar tan poco, por dentro tendría que estar casi hueca... como un globo.", 1.1),
 ("I", "Y el juego la presenta como su Pokémon más grande.", "Y el juego la presenta como su Pokémon más grande.", 1.12),
 ("J", "Así que sí: Pokémon tiene una ballena de 14 metros que pesa como cinco personas.", "Así que sí: Pokémon tiene una ballena de catorce metros que pesa como cinco personas.", 1.08),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "por", "si", "o", "tu", "tus", "para", "ese", "sin", "tiene", "pesa", "como", "más", "casi", "estar", "pesan", "eso"}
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
CORTES = [[2, 5, 5], [3, 4, 3], [4], [6], [4], [3, 6], [6, 4], [2, 4, 5, 2, 3], [5, 5], [3, 2, 5, 5]]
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

CORAL_SUB = (1, 0.42, 0.5, 1)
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.01, 0.04, 0.08, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = CORAL_SUB if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "POKÉMON: BALLENA DE 398 KG"
GANCHO["resalta"] = ["398"]
GANCHO["col"] = hx("FFE14A")

# ---------- paleta "mar profundo" ----------
M1, M2, M3 = hx("021624"), hx("06405E"), hx("0C6A8C")
CORAL, CORAL2 = hx("FF5A7A"), hx("B3203E")
AMA, AMA2 = hx("FFE14A"), hx("C79A00")
CIAN = hx("3FE0FF")
ROJO, ROJO2 = hx("FF3B3B"), hx("8A0A12")
BLANCO = hx("F4FAFF")
TINTA = hx("061018")
TURQ = CRIATURA_COLORES["turquesa"]
CHIP_Y = 420
X0 = 600            # centro de los protagonistas (corrido a la derecha para dejar libre a la mascota)

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(0.9, 1, 1), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def fondo(F, t, top=M1, bot=M2, luz=CIAN, gx=X0, gy=1060, burbujas=True):
    """mar profundo: degradado, rayos de luz que bajan y burbujas que suben"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.62, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 800, [(0, (*luz[:3], 0.3)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    # rayos de luz desde arriba
    for i in range(5):
        x = 120 + i * 220 + 40 * math.sin(t * 0.6 + i)
        c.move_to(x - 30, -50); c.line_to(x + 30, -50); c.line_to(x + 160, 1500); c.line_to(x + 20, 1500); c.close_path()
        c.set_source(lgrad(0, 0, 0, 1500, [(0, (1, 1, 1, 0.07)), (1, (1, 1, 1, 0))])); c.fill()
    if burbujas:
        rr = np.random.default_rng(21)
        for i in range(34):
            x0 = float(rr.uniform(330, W - 40)); sp = float(rr.uniform(60, 150)); r = float(rr.uniform(4, 13))
            y = 1650 - ((t * sp + float(rr.uniform(0, 1500))) % 1500)
            x = x0 + 12 * math.sin(t * 2 + i)
            c.set_source_rgba(0.8, 0.95, 1, 0.35); c.set_line_width(2.5); c.arc(x, y, r, 0, 6.3); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.5); c.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 6.3); c.fill()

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
def ballena(F, x, y, tam, t, k=1.0, a=1.0, cara="feliz", salto=0.0, aura=0.0, chorro=1.0, hueca=0.0, hilo=0.0, mira=None):
    """ballena original: criatura "gota" turquesa + cola de dos lóbulos detrás + chorrito arriba.
    hueca 0..1: el cuerpo se vuelve transparente y se ve aire (burbujas) por dentro; hilo 0..1: hilo de globo."""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; s = tam / 2 * min(1.1, k)
    alto = salto * tam * 0.45
    cy = y - s - alto
    base = TURQ[:3]; osc = tuple(v * 0.55 for v in base); lin = tuple(v * 0.3 for v in base)
    ac = a * (1 - 0.7 * hueca)
    # cola: tallo que sale abajo a la derecha y aleta de dos lóbulos que se mece
    sw = 0.25 * math.sin(t * 3.2)
    c.save(); c.translate(x + s * 0.7, cy + s * 0.55); c.rotate(-0.5 + sw)
    c.move_to(-s * 0.2, -s * 0.28); c.curve_to(s * 0.3, -s * 0.3, s * 0.55, -s * 0.2, s * 0.7, -s * 0.05)
    c.curve_to(s * 0.95, -s * 0.45, s * 1.15, -s * 0.55, s * 1.25, -s * 0.5)
    c.curve_to(s * 1.1, -s * 0.2, s * 1.0, 0, s * 1.02, s * 0.06)
    c.curve_to(s * 1.2, s * 0.25, s * 1.3, s * 0.45, s * 1.25, s * 0.6)
    c.curve_to(s * 1.0, s * 0.5, s * 0.8, s * 0.3, s * 0.65, s * 0.15)
    c.curve_to(s * 0.4, s * 0.25, s * 0.1, s * 0.25, -s * 0.2, s * 0.2); c.close_path()
    c.set_source(lgrad(0, -s * 0.5, s * 1.2, s * 0.6, [(0, (*base, ac)), (1, (*osc, ac))])); c.fill_preserve()
    c.set_source_rgba(*lin, a); c.set_line_width(max(3, s * 0.05)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()
    # cuerpo
    criatura(F, x, y, tam=tam, col="turquesa", forma="gota", cara=cara, t=t, k=k, a=ac, aura=aura, salto=salto, semilla=3, mira=mira)
    # aire por dentro (hueca)
    if hueca > 0.01:
        rr = np.random.default_rng(4)
        for i in range(16):
            ang = float(rr.uniform(0, 6.3)); rad = float(rr.uniform(0, 0.7)) * s
            bx = x + rad * math.cos(ang) + 8 * math.sin(t * 3 + i); by = cy + 0.15 * s + rad * math.sin(ang) * 0.9 - ((t * 60 + i * 30) % 60)
            r = float(rr.uniform(10, 26)) * min(1, hueca * 1.5)
            c.set_source_rgba(1, 1, 1, 0.75 * hueca); c.set_line_width(4); c.arc(bx, by, r, 0, 6.3); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.9 * hueca); c.arc(bx - r * 0.35, by - r * 0.35, r * 0.25, 0, 6.3); c.fill()
        # contorno blanco punteado: "solo la piel"
        c.save(); c.set_dash([18, 14], (t * 60) % 32); c.set_source_rgba(1, 1, 1, 0.9 * hueca); c.set_line_width(6)
        c.translate(x, cy + 0.05 * s); c.scale(s * 1.02, s * 1.02)
        c.move_to(0, -1.35); c.curve_to(0.35, -0.95, 1.0, -0.35, 1.0, 0.22)
        c.curve_to(1.0, 0.72, 0.56, 1.0, 0, 1.0); c.curve_to(-0.56, 1.0, -1.0, 0.72, -1.0, 0.22)
        c.curve_to(-1.0, -0.35, -0.35, -0.95, 0, -1.35); c.close_path()
        c.restore(); c.stroke(); c.set_dash([])
    # hilo de globo
    if hilo > 0.01:
        c.set_source_rgba(1, 1, 1, a * hilo); c.set_line_width(5)
        c.move_to(x, cy + s * 1.05)
        for i in range(1, 13):
            u = i / 12; c.line_to(x + 30 * math.sin(u * 7 + t * 3) * u, cy + s * 1.05 + 420 * u * hilo)
        c.stroke()
        c.set_source_rgba(*base, a); c.move_to(x - 16, cy + s * 1.1); c.line_to(x + 16, cy + s * 1.1); c.line_to(x, cy + s * 0.98); c.close_path(); c.fill()
    # chorrito de agua arriba
    if chorro > 0.01:
        top = cy - s * 1.35
        for i in range(7):
            u = ((t * 1.4 + i / 7) % 1)
            dx = (i - 3) * 18 * u; dy = -170 * math.sin(u * math.pi * 0.9) * chorro
            r = 16 * (1 - 0.6 * u)
            for cc, al in ((F.g, 0.5), (c, 0.9)):
                cc.set_source_rgba(0.75, 0.95, 1, al * a * chorro); cc.arc(x + dx, top + dy, r, 0, 6.3); cc.fill()

def bascula(F, x, y, s, valor, t, a=1.0, txt=None, alerta=False, aplasta=0.0, k=1.0):
    """báscula de plataforma genérica: tapa de arriba en perspectiva + frente con pantalla digital.
    (x, y) = centro de la cara de arriba; aplasta 0..1 la hunde."""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    hw = 330 * s; dep = 46 * s; fh = 130 * s * (1 - 0.55 * aplasta)
    # sombra
    c.set_source(rgrad(x, y + fh + 20, 10, hw * 1.2, [(0, (0, 0, 0, 0.45 * a)), (1, (0, 0, 0, 0))]))
    c.save(); c.translate(x, y + fh + 20); c.scale(1, 0.16); c.arc(0, 0, hw * 1.2, 0, 6.3); c.restore(); c.fill()
    # cara de arriba
    c.move_to(x - hw + 40 * s, y - dep); c.line_to(x + hw - 40 * s, y - dep); c.line_to(x + hw, y); c.line_to(x - hw, y); c.close_path()
    c.set_source(lgrad(x - hw, y - dep, x + hw, y, [(0, (0.92, 0.95, 1, a)), (1, (0.62, 0.7, 0.8, a))])); c.fill_preserve()
    c.set_source_rgba(0.05, 0.1, 0.18, a); c.set_line_width(6 * s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # rayas antideslizantes
    for i in range(1, 8):
        u = i / 8
        c.set_source_rgba(0.3, 0.38, 0.5, 0.5 * a); c.set_line_width(3 * s)
        c.move_to(lerp(x - hw + 40 * s, x - hw, 0.15) + u * (2 * hw - 80 * s), y - dep * 0.85); c.line_to(x - hw + u * 2 * hw, y - dep * 0.1); c.stroke()
    # frente
    rrect(c, x - hw, y, 2 * hw, fh, 18 * s)
    c.set_source(lgrad(x, y, x, y + fh, [(0, (*CORAL[:3], a)), (1, (*CORAL2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0.08, 0.02, 0.05, a); c.set_line_width(6 * s); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35 * a); rrect(c, x - hw + 20 * s, y + 10 * s, 2 * hw - 40 * s, 12 * s, 6 * s); c.fill()
    # pantalla digital
    pw, ph = 300 * s, 92 * s * (1 - 0.4 * aplasta)
    rrect(c, x - pw / 2, y + fh / 2 - ph / 2, pw, ph, 12 * s)
    c.set_source_rgba(0.02, 0.05, 0.04, a); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(4 * s); c.stroke()
    lab = txt if txt is not None else f"{int(round(valor))} KG"
    colt = ROJO if alerta else hx("7CFFB0")
    if alerta and int(t * 8) % 2: colt = AMA
    for cc, al in ((F.g, 0.7), (c, 1.0)):
        font(cc, 70 * s * (1 - 0.3 * aplasta), "Black"); ext = cc.text_extents(lab)
        cc.move_to(x - ext.x_advance / 2, y + fh / 2 + 25 * s * (1 - 0.3 * aplasta)); cc.text_path(lab)
        cc.set_source_rgba(*colt[:3], al * a); cc.fill()
    # grietas si aplasta
    if aplasta > 0.3:
        c.set_source_rgba(0.05, 0, 0, a); c.set_line_width(5 * s)
        for sx_ in (-1, 1):
            c.move_to(x + sx_ * 60 * s, y - dep * 0.5); c.line_to(x + sx_ * 110 * s, y - dep * 0.2); c.line_to(x + sx_ * 90 * s, y + 20 * s)
            c.line_to(x + sx_ * 150 * s, y + fh * 0.7); c.stroke()

def cinta(F, x0, y, largo, p, t, a=1.0, marcas=14.5):
    """cinta de medir amarilla que se estira de x0 a x0 + largo * p, con rayitas y números cada metro"""
    c = F.c; L = largo * max(0, min(1, p))
    if L <= 2: return
    # carrete
    c.set_source(rgrad(x0 - 10, y - 10, 5, 70, [(0, (*mezcla(CORAL, (1, 1, 1, 1), 0.3)[:3], a)), (1, (*CORAL2[:3], a))]))
    c.arc(x0, y, 62, 0, 6.3); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.7 * a); c.arc(x0, y, 18, 0, 6.3); c.fill()
    # cinta
    rrect(c, x0, y - 26, L, 52, 6)
    c.set_source(lgrad(0, y - 26, 0, y + 26, [(0, (*AMA[:3], a)), (1, (*AMA2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(4); c.stroke()
    paso = largo / marcas
    n = int(L / paso * 2)
    for i in range(1, n + 1):
        xx = x0 + i * paso / 2
        if xx > x0 + L - 4: break
        larga = i % 2 == 0
        c.set_source_rgba(0, 0, 0, a); c.set_line_width(3)
        c.move_to(xx, y - 26); c.line_to(xx, y - 26 + (30 if larga else 16)); c.stroke()
    # gancho del final
    c.set_source_rgba(0.75, 0.78, 0.85, a); c.rectangle(x0 + L - 6, y - 40, 14, 80); c.fill()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(3); c.rectangle(x0 + L - 6, y - 40, 14, 80); c.stroke()

def autobus(F, x, y, largo, t, k=1.0, a=1.0):
    """autobús urbano genérico de perfil, sin marca; (x, y) = centro abajo (suelo)"""
    if k <= 0.01: return
    c = F.c; L = largo * min(1.08, k); h = L * 0.27
    x0 = x - L / 2; yt = y - h - 34
    # cuerpo
    rrect(c, x0, yt, L, h, 26)
    c.set_source(lgrad(x0, yt, x0 + L * 0.3, y, [(0, (*mezcla(AMA, (1, 1, 1, 1), 0.2)[:3], a)), (1, (*AMA2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0.15, 0.1, 0, a); c.set_line_width(6); c.stroke()
    # ventanas
    nv = 6; ww = (L - 120) / nv
    for i in range(nv):
        rrect(c, x0 + 40 + i * ww + 8, yt + 24, ww - 16, h * 0.4, 10)
        c.set_source(lgrad(0, yt + 24, 0, yt + 24 + h * 0.4, [(0, (0.6, 0.85, 1, a)), (1, (0.15, 0.35, 0.55, a))])); c.fill()
    # puerta
    rrect(c, x0 + L - 90, yt + 24, 56, h - 40, 8); c.set_source_rgba(0.12, 0.3, 0.45, a); c.fill()
    # franja
    c.set_source_rgba(*CORAL[:3], a); c.rectangle(x0 + 10, yt + h * 0.62, L - 120, 18); c.fill()
    # ruedas
    for xx in (x0 + L * 0.2, x0 + L * 0.8):
        c.set_source_rgba(0.06, 0.06, 0.08, a); c.arc(xx, y - 40, 44, 0, 6.3); c.fill()
        c.set_source_rgba(0.7, 0.72, 0.78, a); c.arc(xx, y - 40, 18, 0, 6.3); c.fill()

def persona(F, x, y, h, col, k=1.0, a=1.0):
    """silueta de persona genérica (cápsula + cabeza), sin rasgos; (x, y) = pies"""
    if k <= 0.01: return
    c = F.c; h = h * min(1.1, k)
    bw = h * 0.36
    rrect(c, x - bw / 2, y - h * 0.72, bw, h * 0.72, bw / 2)
    c.set_source(lgrad(x - bw / 2, y - h * 0.72, x + bw / 2, y, [(0, (*mezcla(col, (1, 1, 1, 1), 0.35)[:3], a)), (1, (*mezcla(col, (0, 0, 0, 1), 0.35)[:3], a))]))
    c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()
    c.set_source(rgrad(x - h * 0.05, y - h * 0.88, 3, h * 0.16, [(0, (*mezcla(col, (1, 1, 1, 1), 0.5)[:3], a)), (1, (*col[:3], a))]))
    c.arc(x, y - h * 0.86, h * 0.13, 0, 6.3); c.fill_preserve(); c.set_source_rgba(0, 0, 0, a); c.stroke()

def ballena_real(F, x, y, L, t, a=1.0):
    """ballena genérica realista de perfil (gris azulado); (x, y) = centro del cuerpo; L = largo en px"""
    c = F.c
    c.save(); c.translate(x, y); s = L / 2
    sw = 0.06 * math.sin(t * 2)
    c.move_to(-s, 0.02 * s)
    c.curve_to(-s, -0.22 * s, -0.7 * s, -0.3 * s, -0.2 * s, -0.28 * s)
    c.curve_to(0.3 * s, -0.25 * s, 0.6 * s, -0.12 * s, 0.82 * s, -0.04 * s)
    c.curve_to(0.9 * s, -0.25 * s + sw * s, 1.0 * s, -0.35 * s + sw * s, 1.08 * s, -0.33 * s + sw * s)
    c.curve_to(1.0 * s, -0.15 * s, 0.98 * s, 0, 1.0 * s, 0.02 * s)
    c.curve_to(1.02 * s, 0.1 * s, 1.08 * s, 0.25 * s - sw * s, 1.1 * s, 0.33 * s - sw * s)
    c.curve_to(0.98 * s, 0.3 * s, 0.9 * s, 0.15 * s, 0.82 * s, 0.07 * s)
    c.curve_to(0.5 * s, 0.18 * s, 0.0, 0.26 * s, -0.5 * s, 0.22 * s)
    c.curve_to(-0.85 * s, 0.2 * s, -s, 0.15 * s, -s, 0.02 * s); c.close_path()
    c.set_source(lgrad(0, -0.3 * s, 0, 0.26 * s, [(0, (0.62, 0.7, 0.8, a)), (0.55, (0.38, 0.45, 0.56, a)), (1, (0.22, 0.27, 0.36, a))]))
    c.fill_preserve(); c.set_source_rgba(0.05, 0.08, 0.12, a); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # pliegues de la garganta
    for i in range(5):
        yy = 0.08 * s + i * 0.028 * s
        c.set_source_rgba(0.8, 0.85, 0.92, 0.55 * a); c.set_line_width(4)
        c.move_to(-0.9 * s, yy); c.curve_to(-0.6 * s, yy + 0.04 * s, -0.3 * s, yy + 0.04 * s, -0.05 * s, yy); c.stroke()
    # aleta pectoral
    c.move_to(-0.45 * s, 0.12 * s); c.curve_to(-0.3 * s, 0.4 * s, -0.15 * s, 0.5 * s, -0.05 * s, 0.48 * s)
    c.curve_to(-0.15 * s, 0.35 * s, -0.25 * s, 0.2 * s, -0.3 * s, 0.1 * s); c.close_path()
    c.set_source_rgba(0.3, 0.36, 0.46, a); c.fill_preserve(); c.set_source_rgba(0.05, 0.08, 0.12, a); c.set_line_width(5); c.stroke()
    # ojo y brillo
    c.set_source_rgba(0.02, 0.02, 0.04, a); c.arc(-0.72 * s, 0.0, 0.025 * s, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3 * a); c.save(); c.translate(-0.3 * s, -0.2 * s); c.scale(0.4 * s, 0.035 * s); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.restore()

def ficha(F, x, y, s, t, k=1.0, filas=2, nombre="WAILORD", sello=0.0, corona_k=0.0):
    """tarjeta de datos genérica (no es la Pokédex): encabezado cian, nombre y dos renglones"""
    if k <= 0.01: return
    c = F.c; s = s * min(1.1, k)
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 1.5)); c.scale(s, s)
    rrect(c, -330, -250, 660, 500, 34)
    c.set_source(lgrad(-330, -250, 330, 250, [(0, (1, 1, 1, 1)), (1, (0.78, 0.86, 0.94, 1))])); c.fill_preserve()
    c.set_source_rgba(0.02, 0.08, 0.14, 1); c.set_line_width(9); c.stroke()
    rrect(c, -330, -250, 660, 120, 34); c.set_source_rgba(*CIAN[:3], 1); c.fill()
    c.rectangle(-330, -170, 660, 40); c.fill()
    texto(c, nombre, 0, -190, 78, (*TINTA[:3], 1))
    filas_txt = [("LARGO", "14.5 m"), ("PESO", "398 kg")]
    for i, (a_, b_) in enumerate(filas_txt[:filas]):
        yy = -50 + i * 150
        rrect(c, -290, yy - 55, 580, 110, 18); c.set_source_rgba(0.06, 0.14, 0.22, 0.1); c.fill()
        texto(c, a_, -150, yy, 58, (0.25, 0.35, 0.45, 1))
        texto(c, b_, 140, yy, 76, (*TINTA[:3], 1))
    c.restore()
    if sello > 0.01:
        kk = min(1.2, back(sello)); c.save(); c.translate(x + 150 * s, y + 160 * s); c.rotate(-0.25); c.scale(kk, kk)
        rrect(c, -170, -50, 340, 100, 14); c.set_source_rgba(*CORAL[:3], 0.92); c.set_line_width(10); c.stroke()
        texto(c, "OFICIAL", 0, 0, 66, (*CORAL[:3], 0.95)); c.restore()
    if corona_k > 0.01:
        corona(F, x, y - 250 * s - 70, 1.4, corona_k)

# ---------- escenas ----------
Y_SUELO = 1240      # cara de arriba de la báscula (fuera de y 300-820 y de la zona de la mascota)

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, luz=CIAN)
    t0 = ini(9) if final else 0.0
    lt = t - t0
    F.save(); camf(F, zoom=lerp(1.0, 1.06, ease(lt / 2.6)), cx=X0, cy=1100)
    # la ballena cae desde arriba desde el fotograma 0 y rebota sobre la báscula
    # entra de lado (nunca sube a la franja del gancho, y 300-820) y cae sobre la báscula
    caida = min(1, lt / 0.55)
    yb = Y_SUELO - 42 - 30 * math.sin(caida * math.pi)
    xb = lerp(960, X0 - 40, ease(caida))
    reb = 0.0 if caida < 1 else abs(math.sin((lt - 0.55) * 7)) * 0.18 * max(0, 1 - (lt - 0.55) / 1.4)
    golpe = max(0, 1 - abs(lt - 0.55) / 0.25)
    val = 0 if lt < 0.5 else 398 * ease((lt - 0.5) / 0.9)
    bascula(F, X0, Y_SUELO, 1.0, val, t, aplasta=0.15 * golpe)
    ballena(F, xb, yb + 8 * golpe, 420, t, cara="sorpresa" if lt < 0.9 else "feliz", salto=reb, chorro=0)
    # salpicadura al caer
    if 0.5 < lt < 1.4:
        p = (lt - 0.5) / 0.9
        for i in range(10):
            ang = math.pi + i * math.pi / 9
            xx = X0 + math.cos(ang) * 420 * p; yy = Y_SUELO - 20 + math.sin(ang) * 260 * p + 500 * p * p
            F.c.set_source_rgba(0.75, 0.95, 1, 0.9 * (1 - p)); F.c.arc(xx, yy, 18 * (1 - p * 0.5), 0, 6.3); F.c.fill()
    F.restore()
    if final:
        chip(F, W / 2, CHIP_Y, "14.5 M · 398 KG", 86, col=AMA, k=back(lt / 0.3))
        flash(F, t, t0, d=0.18)

def esc_B(F, t, lt, e):
    tfi = tw(1, "ficha")
    fondo(F, t, top=hx("031A2A"), bot=hx("0A5070"), luz=AMA)
    F.save(); camf(F, zoom=lerp(1.0, 1.05, lt / 2.5), cx=X0, cy=1100)
    if t < tfi - 0.1:
        # toma 1: la ballena saluda y su nombre aparece arriba en un cartel
        ballena(F, X0, 1330, 400, t, k=back(lt / 0.4), cara="contento", salto=0.15 * abs(math.sin(t * 4)))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "WAILORD", AMA, back((lt - 0.1) / 0.3), size=96)
    else:
        lt2 = t - tfi + 0.1
        ficha(F, X0, 1110, 0.95, t, k=back(lt2 / 0.35), filas=2, sello=max(0, (t - tw(1, "clarito")) / 0.25))
        F.restore()
        chip(F, W / 2, CHIP_Y, "FICHA OFICIAL", 90, col=CIAN, k=back(lt2 / 0.3))

def esc_C(F, t, lt, e):
    fondo(F, t, top=hx("02121F"), bot=hx("0B3B58"), luz=AMA)
    p = ease(lt / 1.1)
    F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 0.6)), cx=W / 2, cy=1150)
    ballena(F, 330 + 560 * p * 0.5, 1150, 300, t, k=back(lt / 0.4), cara="concentrado")
    cinta(F, 380, 1260, 600, p, t)
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "14.5 METROS", AMA, back((lt - 0.1) / 0.3), size=100)

def esc_D(F, t, lt, e):
    fondo(F, t, top=hx("06121C"), bot=hx("1E3A4E"), luz=CORAL)
    F.save(); camf(F, zoom=lerp(1.0, 1.04, lt / 2), cx=W / 2, cy=1150)
    cinta(F, 380, 1350, 600, 1.0, t)
    # el autobús entra desde la derecha y queda más corto que la cinta (12 de 14.5 m)
    xb = lerp(1500, 380 + 600 * 12 / 14.5 / 2, ease(lt / 0.6))
    autobus(F, xb, 1290, 600 * 12 / 14.5, t)
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "MÁS LARGA QUE UN AUTOBÚS", BLANCO, back((lt - 0.1) / 0.3), size=64)

def esc_E(F, t, lt, e):
    fondo(F, t, top=hx("120A2A"), bot=hx("3A1A60"), luz=hx("7CFFB0"))
    t9 = tw(4, "398")
    val = 0 if t < t9 - 0.2 else 398 * ease((t - t9 + 0.2) / 0.7)
    F.save(); camf(F, zoom=lerp(1.0, 1.12, ease(lt / 1.8)), cx=X0 + 40, cy=1150)
    bascula(F, X0 + 40, 1050, 1.15, val, t, k=back(lt / 0.4))
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "398 KG", hx("7CFFB0"), back((t - t9 + 0.1) / 0.3), size=110)

def esc_F(F, t, lt, e):
    fondo(F, t, top=hx("06141E"), bot=hx("0E4850"), luz=CIAN)
    cols = [CORAL, AMA, CIAN, hx("9B6BFF"), hx("7CFFB0")]
    t0 = tw(5, "eso"); t1 = voz[5]["fin"] - 0.4
    n = 0 if t < t0 else min(5, 1 + int((t - t0) / max(0.2, (t1 - t0) / 5)))
    F.save(); camf(F, zoom=lerp(1.0, 1.05, lt / 2.5), cx=X0, cy=1150)
    bascula(F, X0, Y_SUELO, 1.0, 80 * n, t, txt=f"{80 * n} KG" if n < 5 else "≈ 400 KG")
    for i in range(n):
        ti = t0 + i * (t1 - t0) / 5
        xp = X0 - 240 + i * 120
        persona(F, xp, Y_SUELO - 22 - 120 * max(0, 1 - (t - ti) / 0.25), 330, cols[i], k=back((t - ti) / 0.3))
    F.restore()
    etiqueta(F, W / 2, CHIP_Y, "5 ADULTOS ≈ 400 KG" if n >= 5 else f"{n} ADULTO{'S' if n != 1 else ''}", BLANCO, back((lt - 0.1) / 0.3), size=80)

def esc_G(F, t, lt, e):
    tpe = tw(6, "pesa")
    fondo(F, t, top=hx("2A0006"), bot=hx("8A0E1C"), luz=AMA, burbujas=False)
    if t < tpe - 0.1:
        # toma 1 (el cambio más fuerte): fondo rojo; entra la ballena real, enorme
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)), cx=W / 2, cy=1080)
        ballena_real(F, lerp(1600, 560, ease(lt / 0.7)), 1060, 1000, t)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "BALLENA REAL", BLANCO, back((lt - 0.1) / 0.3), size=92)
    else:
        # toma 2: cae sobre la báscula y la aplasta
        lt2 = t - tpe + 0.1
        caida = min(1, lt2 / 0.35)
        ap = min(1, max(0, (lt2 - 0.3) / 0.2))
        F.save(); camf(F, zoom=1.0, cx=W / 2, cy=1150, rot=0.02 * math.sin(t * 40) * max(0, 1 - (lt2 - 0.35) / 0.6) * (lt2 > 0.35))
        bascula(F, X0, Y_SUELO + 40 * ap, 1.0, 0, t, txt="ERROR" if ap > 0.5 else "398 KG", alerta=ap > 0.5, aplasta=ap)
        ballena_real(F, 560, lerp(600, Y_SUELO - 130 + 40 * ap, caida * caida), 1000, t)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "DECENAS DE TONELADAS", AMA, back((lt2 - 0.25) / 0.3), size=74)

def esc_H(F, t, lt, e):
    tde = tw(7, "dentro"); tgl = tw(7, "globo")
    if t < tde - 0.1:
        # toma 1: vuelve la ballena del juego con su peso, cara de duda
        fondo(F, t, top=hx("021624"), bot=hx("06405E"), luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(lt / 0.5)), cx=X0, cy=1150)
        ballena(F, X0, 1330, 420, t, k=back(lt / 0.4), cara="confundido")
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "TAN POCO PESO", CORAL, back((lt - 0.1) / 0.3), size=88, fg=BLANCO)
    elif t < tgl - 0.15:
        # toma 2: se vuelve transparente y por dentro hay aire
        fondo(F, t, top=hx("04101C"), bot=hx("103A5A"), luz=BLANCO)
        lt2 = t - tde + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.12, ease(lt2 / 1.5)), cx=X0, cy=1100)
        ballena(F, X0, 1330, 420, t, cara="sorpresa", hueca=ease(lt2 / 0.6), chorro=0)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "CASI HUECA", BLANCO, back(lt2 / 0.3), size=104)
    else:
        # toma 3: se infla como globo y se eleva con su hilo
        fondo(F, t, top=hx("0A2A4A"), bot=hx("3A8ACA"), luz=AMA)
        lt3 = t - tgl + 0.15
        sube = ease(lt3 / 1.2)
        F.save(); camf(F, zoom=1.0, cx=W / 2, cy=1100)
        ballena(F, X0 + 20 * math.sin(t * 2), 1330 - 220 * sube, 420 * (1 + 0.12 * min(1, lt3 / 0.4)), t, cara="contento", hueca=0.6, hilo=min(1, lt3 / 0.4), chorro=0)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "COMO UN GLOBO", AMA, back(lt3 / 0.3), size=92)

def esc_I(F, t, lt, e):
    tgr = tw(8, "Pokémon")
    fondo(F, t, top=hx("0A0A24"), bot=hx("2A2470"), luz=AMA)
    F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2.5), cx=X0, cy=1100)
    if t < tgr - 0.25:
        ficha(F, X0 + 20, 1230, 0.9, t, k=back(lt / 0.35), filas=2)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SEGÚN EL JUEGO", 88, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        lt2 = t - tgr + 0.25
        ficha(F, X0 + 20, 1230, 0.9, t, filas=2, corona_k=back(lt2 / 0.35))
        destellos(F, X0 + 20, 1100, t, n=12, rad=380, k=min(1, lt2), col=AMA)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "LA MÁS GRANDE", AMA, back(lt2 / 0.3), size=96)

def gesto_bal(t):
    if t < ini(1) or ini(6) <= t < ini(7) or tw(7, "dentro") <= t < ini(8): return "wow"
    if ini(5) <= t < ini(6) or ini(7) <= t < tw(7, "dentro"): return "duda"
    return "feliz"
usar_gestos(gesto_bal)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

# golpe de luz corto en cada toma nueva (se suma a la toma nueva, no la reemplaza)
CORTES_T = [ini(1), tw(1, "ficha") - 0.1, ini(2), ini(3), ini(4), ini(5), ini(6), tw(6, "pesa") - 0.1, ini(7),
            tw(7, "dentro") - 0.1, tw(7, "globo") - 0.15, ini(8), tw(8, "Pokémon") - 0.25]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("whoosh", 0.02, 0.14), ("boom", 0.55, 0.18)] + [("pop", 0.6 + 0.08 * n, 0.04, 900 + 40 * n) for n in range(10)] + [("ding", 1.45, 0.12, 1318)]
    ev += [("whoosh", ini(1), 0.12), ("ding", tw(1, "ficha"), 0.12, 1175), ("boom", tw(1, "clarito"), 0.12),
           ("whoosh", ini(2), 0.14), ("ding", voz[2]["fin"] - 0.4, 0.1, 988),
           ("whoosh", ini(3), 0.16), ("boom", ini(3) + 0.6, 0.1)]
    ev += [("pop", tw(4, "398") - 0.2 + 0.07 * n, 0.04, 800 + 50 * n) for n in range(10)] + [("ding", tw(4, "398") + 0.6, 0.14, 1318)]
    t0 = tw(5, "eso"); t1 = voz[5]["fin"] - 0.4
    ev += [("pop", t0 + i * (t1 - t0) / 5, 0.1, 600 + 120 * i) for i in range(5)]
    ev += [("boom", ini(6), 0.16), ("whoosh", ini(6) + 0.1, 0.14), ("boom", tw(6, "pesa") + 0.25, 0.2), ("buzz", tw(6, "pesa") + 0.45, 0.14),
           ("whoosh", ini(7), 0.12), ("pew", tw(7, "dentro"), 0.12), ("whoosh", tw(7, "globo") - 0.15, 0.14), ("ding", tw(7, "globo") + 0.2, 0.12, 1568),
           ("whoosh", ini(8), 0.12), ("ding", tw(8, "Pokémon"), 0.16, 1318),
           ("whoosh", ini(9), 0.14), ("boom", ini(9) + 0.55, 0.16), ("ding", voz[9]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
