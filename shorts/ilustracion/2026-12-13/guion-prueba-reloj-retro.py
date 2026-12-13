"""Short Pixel Diario 2026-12-10 (mañana) — Super Mario Bros. no cuenta segundos.
Guion de la cola (shorts/cola/2026-12-10-1-super-mario-bros-no-cuenta-segundos.md). Nada de Mario, bloques "?",
tipografía, música ni logo del juego: contador de 7 segmentos genérico, plataformas inventadas, reloj de arena,
cronómetro y balanza genéricos.
Paleta "reloj LED": negro azul verdoso + rojo LED + amarillo (+ cian). Música "retro".
Gancho: el contador 400 entra de golpe dígito por dígito y empieza a bajar rápido, con una esfera de reloj gigante girando detrás.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en cian.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Super Mario Bros. tiene un reloj que no cuenta segundos.", "Súper Mario Bros. tiene un reloj que no cuenta segundos.", 1.0),
 ("B", "Arriba, en la esquina, dice 400.", "Arriba, en la esquina, dice cuatrocientos.", 1.06),
 ("C", "Y tú corres como si fueran 400 segundos. Casi siete minutos.", "Y tú corres como si fueran cuatrocientos segundos. Casi siete minutos.", 1.08),
 ("D", "Pero pon un cronómetro de verdad al lado.", "Pero pon un cronómetro de verdad al lado.", 1.06),
 ("E", "El del juego baja más rápido… mucho más rápido.", "El del juego baja más rápido... mucho más rápido.", 1.04),
 ("F", "Cada número del reloj dura menos de medio segundo: cuatro décimas.", "Cada número del reloj dura menos de medio segundo: cuatro décimas.", 1.04),
 ("G", "Y eso no es lo más raro: los 400 son dos minutos y cuarenta segundos.", "Y eso no es lo más raro: los cuatrocientos son dos minutos y cuarenta segundos.", 1.06),
 ("H", "Son unidades del juego, no segundos de tu reloj.", "Son unidades del juego, no segundos de tu reloj.", 1.06),
 ("I", "Mira la esquina: Super Mario Bros. tiene un reloj que no cuenta segundos.", "Mira la esquina: Súper Mario Bros. tiene un reloj que no cuenta segundos.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "por", "si", "o", "tu", "tiene", "dice", "son", "dura", "pon", "fueran", "baja", "más", "cuenta", "como", "mucho"}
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
CORTES = [[3, 3, 4], [1, 3, 2], [3, 5, 3], [4, 4], [3, 3, 3], [4, 5, 2], [2, 5, 5, 3], [4, 5], [3, 3, 3, 4]]
for _s, _ct in zip(voz, CORTES):
    _fl = sum(_s["grp"], [])
    if sum(_ct) != len(_fl):
        print("CORTES no cuadra:", _s["texto"], len(_fl), [[p[0] for p in g] for g in _s["grp"]]); continue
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.04, 0.06, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.25, 0.88, 1, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MARIO: NO SON SEGUNDOS"
GANCHO["resalta"] = ["NO"]
GANCHO["col"] = hx("FF3B3B")

# ---------- paleta ----------
N1, N2, N3 = hx("04090C"), hx("0A2228"), hx("123A40")
ROJO, ROJO2 = hx("FF3B3B"), hx("A3121C")
AMA, AMA2 = hx("FFD23F"), hx("C98A0A")
CIAN = hx("3FE0FF")
VERDE = hx("3DFF8A")
BLANCO = hx("F4F7FF")
TINTA = hx("0C0A16")
CHIP_Y = 420

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def fondo(F, t, top=N1, bot=N2, luz=ROJO, gx=640, gy=1080, esfera=True, vel=1.0):
    """cuarto oscuro con una esfera de reloj gigante y tenue detrás, cuya aguja barre sin parar"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.62, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 760, [(0, (*luz[:3], 0.30)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    if esfera:
        R = 560
        c.save(); c.translate(gx, gy)
        c.set_source_rgba(*luz[:3], 0.16); c.set_line_width(6); c.arc(0, 0, R, 0, 6.3); c.stroke()
        for k in range(60):
            a = k * math.pi / 30
            l = 46 if k % 5 == 0 else 20
            c.set_source_rgba(1, 1, 1, 0.16 if k % 5 == 0 else 0.08); c.set_line_width(8 if k % 5 == 0 else 4)
            c.move_to((R - 14) * math.sin(a), -(R - 14) * math.cos(a)); c.line_to((R - 14 - l) * math.sin(a), -(R - 14 - l) * math.cos(a)); c.stroke()
        a = t * 1.6 * vel
        c.set_source_rgba(*luz[:3], 0.22); c.move_to(0, 0); c.arc(0, 0, R - 20, a - math.pi / 2 - 0.5, a - math.pi / 2); c.close_path(); c.fill()
        c.set_source_rgba(*luz[:3], 0.45); c.set_line_width(8); c.move_to(0, 0); c.line_to((R - 30) * math.sin(a), -(R - 30) * math.cos(a)); c.stroke()
        c.restore()

# ---------- display de 7 segmentos (genérico) ----------
_SEGS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg", "-": "g", " ": ""}
def _seg_path(c, s, x, y, w, h, e):
    hh = h / 2
    P = {"a": (x + e, y, w - 2 * e, False), "d": (x + e, y + h, w - 2 * e, False), "g": (x + e, y + hh, w - 2 * e, False),
         "f": (x, y + e, hh - 2 * e, True), "b": (x + w, y + e, hh - 2 * e, True),
         "e": (x, y + hh + e, hh - 2 * e, True), "c": (x + w, y + hh + e, hh - 2 * e, True)}
    px, py, L, vert = P[s]; t2 = e * 0.95
    if vert:
        c.move_to(px, py); c.line_to(px + t2, py + t2); c.line_to(px + t2, py + L - t2); c.line_to(px, py + L); c.line_to(px - t2, py + L - t2); c.line_to(px - t2, py + t2); c.close_path()
    else:
        c.move_to(px, py); c.line_to(px + t2, py - t2); c.line_to(px + L - t2, py - t2); c.line_to(px + L, py); c.line_to(px + L - t2, py + t2); c.line_to(px + t2, py + t2); c.close_path()

def ancho7(txt, h):
    w = 0
    for ch in txt: w += h * 0.22 if ch in ":." else h * 0.68
    return w

def display7(F, x, y, txt, h, col=ROJO, a=1.0, glow=1.0, fantasma=True):
    """dibuja txt centrado en (x, y) con altura h; segmentos apagados tenues detrás"""
    c, g = F.c, F.g
    w_dig, e = h * 0.44, h * 0.062
    xx = x - ancho7(txt, h) / 2; y0 = y - h / 2
    for ch in txt:
        if ch in ":.":
            pts = [(xx + h * 0.08, y0 + h * 0.3), (xx + h * 0.08, y0 + h * 0.72)] if ch == ":" else [(xx + h * 0.08, y0 + h * 0.98)]
            for (px, py) in pts:
                c.set_source_rgba(*col[:3], a); c.arc(px, py, e * 0.8, 0, 6.3); c.fill()
                if glow: g.set_source_rgba(*col[:3], 0.8 * a * glow); g.arc(px, py, e * 1.2, 0, 6.3); g.fill()
            xx += h * 0.22; continue
        on = _SEGS.get(ch, "")
        for s in "abcdefg":
            _seg_path(c, s, xx + h * 0.08, y0, w_dig, h, e)
            if s in on:
                c.set_source_rgba(*col[:3], a); c.fill()
                if glow:
                    _seg_path(g, s, xx + h * 0.08, y0, w_dig, h, e); g.set_source_rgba(*col[:3], 0.85 * a * glow); g.fill()
            elif fantasma:
                c.set_source_rgba(*col[:3], 0.08 * a); c.fill()
            else: c.new_path()
        xx += h * 0.68

def marco_display(F, x, y, w, h, col=ROJO, a=1.0, etiqueta=None):
    c = F.c
    rrect(c, x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 30); c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (0.32, 0.36, 0.44, a)), (1, (0.12, 0.14, 0.2, a))])); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 22); c.set_source_rgba(0.02, 0.03, 0.04, a); c.fill_preserve()
    c.set_source_rgba(*col[:3], 0.55 * a); c.set_line_width(4); c.stroke()
    if etiqueta:
        texto(c, etiqueta, x, y - h / 2 - 50, 46, (*col[:3], a))

def cuenta(t, t0, v0=400, paso=0.12, vmin=0):
    return max(vmin, v0 - int(max(0.0, t - t0) / paso))

# ---------- objetos genéricos ----------
def reloj_arena(F, x, y, s, rot, q, a=1.0):
    """reloj de arena genérico; q = cuánta arena ya cayó (0..1)"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s, s); F.g.set_source_rgba(*AMA[:3], 0.35 * a); F.g.arc(0, 0, 230, 0, 6.3); F.g.fill(); F.g.restore()
    def vidrio(cc):
        cc.move_to(-140, -220); cc.curve_to(-140, -60, -18, -40, -18, 0); cc.curve_to(-18, 40, -140, 60, -140, 220)
        cc.line_to(140, 220); cc.curve_to(140, 60, 18, 40, 18, 0); cc.curve_to(18, -40, 140, -60, 140, -220); cc.close_path()
    vidrio(c); c.set_source_rgba(0.75, 0.92, 1, 0.18 * a); c.fill()
    # arena arriba (baja) y abajo (sube)
    c.save(); vidrio(c); c.clip()
    top = lerp(-200, -10, q)
    c.set_source(lgrad(0, -220, 0, 220, [(0, (*AMA[:3], a)), (1, (*AMA2[:3], a))]))
    c.rectangle(-150, top, 300, -top - 6); c.fill()
    hb = lerp(10, 200, q)
    c.move_to(-150, 220); c.line_to(-150, 220 - hb * 0.6); c.curve_to(-60, 220 - hb, 60, 220 - hb, 150, 220 - hb * 0.6); c.line_to(150, 220); c.close_path(); c.fill()
    if q < 0.98: c.rectangle(-4, -6, 8, 226 - hb * 0.9); c.fill()
    c.restore()
    vidrio(c); c.set_source_rgba(0.85, 0.95, 1, a); c.set_line_width(7); c.stroke()
    for sy in (-1, 1):
        rrect(c, -190, sy * 240 - 22, 380, 44, 14); c.set_source(lgrad(0, sy * 240 - 22, 0, sy * 240 + 22, [(0, (*ROJO[:3], a)), (1, (*ROJO2[:3], a))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()
    c.restore()

def cronometro(F, x, y, r, ang, a=1.0, col=CIAN):
    """cronómetro de bolsillo genérico: esfera blanca, botón arriba y aguja"""
    c = F.c; c.save(); c.translate(x, y)
    F.g.set_source_rgba(*col[:3], 0.4 * a); F.g.arc(x, y, r * 1.12, 0, 6.3); F.g.fill()
    rrect(c, -r * 0.16, -r * 1.32, r * 0.32, r * 0.24, 8); c.set_source_rgba(0.8, 0.85, 0.95, a); c.fill()
    c.set_source_rgba(0.8, 0.85, 0.95, a); c.set_line_width(r * 0.07); c.arc(0, -r * 1.12, r * 0.12, 0, 6.3); c.stroke()
    c.arc(0, 0, r, 0, 6.3); c.set_source(lgrad(-r, -r, r, r, [(0, (0.9, 0.95, 1, a)), (1, (0.45, 0.55, 0.7, a))])); c.fill()
    c.arc(0, 0, r * 0.86, 0, 6.3); c.set_source_rgba(*BLANCO[:3], a); c.fill()
    for k in range(60):
        aa = k * math.pi / 30; l = r * (0.12 if k % 5 == 0 else 0.05)
        c.set_source_rgba(*TINTA[:3], a); c.set_line_width(5 if k % 5 == 0 else 2)
        c.move_to(r * 0.8 * math.sin(aa), -r * 0.8 * math.cos(aa)); c.line_to((r * 0.8 - l) * math.sin(aa), -(r * 0.8 - l) * math.cos(aa)); c.stroke()
    c.set_source_rgba(*ROJO[:3], a); c.set_line_width(r * 0.04); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-r * 0.15 * math.sin(ang), r * 0.15 * math.cos(ang)); c.line_to(r * 0.72 * math.sin(ang), -r * 0.72 * math.cos(ang)); c.stroke()
    c.set_source_rgba(*TINTA[:3], a); c.arc(0, 0, r * 0.06, 0, 6.3); c.fill()
    c.restore()

def pantalla_juego(F, x, y, w, h, t, valor, a=1.0):
    """pantalla de un juego de plataformas inventado: cielo, colinas, suelo de bloques, ladrillos flotantes, moneda y contador arriba a la derecha"""
    c = F.c
    rrect(c, x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 26); c.set_source_rgba(0.12, 0.14, 0.2, a); c.fill()
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 14); c.clip()
    c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (*hx("3E7BFF")[:3], a)), (1, (*hx("7FC4FF")[:3], a))])); c.paint()
    for n, (hx0, hr) in enumerate(((x - w * 0.3, 140), (x + w * 0.22, 100))):
        c.set_source_rgba(*hx("2FBF71")[:3], a); c.arc(hx0, y + h / 2 - 70, hr, math.pi, 2 * math.pi); c.fill()
    bs = 46
    off = (t * 90) % bs
    for i in range(-1, int(w / bs) + 2):
        for j in range(2):
            bx, by = x - w / 2 + i * bs - off, y + h / 2 - bs * (j + 1) - 0
            c.rectangle(bx, by, bs - 3, bs - 3); c.set_source_rgba(*hx("C8642B")[:3], a); c.fill()
            c.rectangle(bx, by, bs - 3, 6); c.set_source_rgba(*hx("F0A060")[:3], a); c.fill()
    for i in range(4):
        bx = x - w * 0.18 + i * bs - off * 0.0
        c.rectangle(bx, y - 10, bs - 3, bs - 3); c.set_source_rgba(*hx("D9773A")[:3], a); c.fill()
        c.set_source_rgba(0, 0, 0, 0.35 * a); c.set_line_width(3); c.rectangle(bx, y - 10, bs - 3, bs - 3); c.stroke()
    mx, my = x + w * 0.22, y - 40 + 12 * math.sin(t * 5)
    c.save(); c.translate(mx, my); c.scale(abs(math.cos(t * 4)) * 0.9 + 0.1, 1)
    c.set_source_rgba(*AMA[:3], a); c.arc(0, 0, 22, 0, 6.3); c.fill(); c.restore()
    c.restore()
    # contador arriba a la derecha
    texto(c, "TIEMPO", x + w / 2 - 110, y - h / 2 + 38, 30, (1, 1, 1, a))
    display7(F, x + w / 2 - 110, y - h / 2 + 88, f"{valor:03d}", 52, col=BLANCO, a=a, glow=0.5, fantasma=False)

def etiqueta(F, x, y, txt, col, k, size=58):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*TINTA[:3], 1))
    c.restore()

def lineas_velocidad(F, x, y, t, k, col=ROJO):
    if k <= 0: return
    rr = np.random.default_rng(7)
    for i in range(18):
        ang = rr.uniform(0, 6.3); r0 = 260 + ((t * 900 + i * 60) % 260)
        F.c.set_source_rgba(*col[:3], 0.55 * k); F.c.set_line_width(6)
        F.c.move_to(x + r0 * math.cos(ang), y + r0 * math.sin(ang)); F.c.line_to(x + (r0 + 90) * math.cos(ang), y + (r0 + 90) * math.sin(ang)); F.c.stroke()

def platillo(F, x, y, w, col, a=1.0):
    c = F.c
    c.move_to(x - w / 2, y); c.curve_to(x - w / 2 + 30, y + 70, x + w / 2 - 30, y + 70, x + w / 2, y); c.close_path()
    c.set_source(lgrad(0, y, 0, y + 60, [(0, (*col[:3], a)), (1, (*mezcla(col, (0, 0, 0, 1), 0.4)[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

# ---------- escenas ----------
CX, CY = 640, 1080   # centro del contador del gancho (fuera de y 300-820 y de la zona de la mascota)

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, luz=ROJO, vel=2.0)
    z = lerp(1.0, 1.07, ease(lt / 2.0))
    tes = tw(8, "esquina") if final else None
    F.save(); camf(F, zoom=z, cx=CX, cy=CY)
    marco_display(F, CX, CY, 600, 300, col=ROJO)
    if final:
        v = cuenta(t, ini(8), 400, 0.1)
    else:
        v = cuenta(lt, 0.55, 400, 0.11)
    txt = f"{v:03d}"
    # al inicio cada dígito entra de golpe con un rebote (pero los 3 se ven desde el cuadro 0)
    c = F.c
    sc = 1.0 + (0.18 * (1 - ease(lt / 0.3)) if not final else 0)
    c.save(); c.translate(CX, CY); c.scale(sc, sc); c.translate(-CX, -CY)
    F.g.save(); F.g.translate(CX, CY); F.g.scale(sc, sc); F.g.translate(-CX, -CY)
    display7(F, CX, CY, txt, 220, col=ROJO)
    c.restore(); F.g.restore()
    # puntitos que parpadean al ritmo del conteo
    for n in range(3):
        on = (int((t * 8)) + n) % 3 == 0
        c.set_source_rgba(*(AMA if on else N3)[:3], 1); c.arc(CX - 40 + 40 * n, CY + 190, 10, 0, 6.3); c.fill()
    F.restore()
    if final:
        if t < tes + 0.2:
            chip(F, W / 2, CHIP_Y, "ARRIBA A LA DERECHA", 74, col=AMA, k=back((t - ini(8)) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "400 = 2:40", 92, col=ROJO, k=back((t - tes - 0.2) / 0.3))
        flash(F, t, ini(8), d=0.18)

def esc_B(F, t, lt, e):
    tes = tw(1, "esquina"); t400 = tw(1, "400")
    fondo(F, t, top=hx("050B1E"), bot=hx("10285A"), luz=CIAN, esfera=False)
    if t < t400 - 0.1:
        # toma 1: entra la pantalla de un juego de plataformas inventado
        k = back(lt / 0.4)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 1.5), cx=640, cy=1080)
        c = F.c; c.save(); c.translate(640, 1080); c.scale(min(1.08, k), min(1.08, k)); c.translate(-640, -1080)
        pantalla_juego(F, 640, 1080, 620, 440, t, 400)
        c.restore()
        F.restore()
        if t >= tes - 0.1:
            # flecha hacia la esquina
            p = ease((t - tes + 0.1) / 0.4)
            c = F.c; c.set_source_rgba(*AMA[:3], 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            x0, y0, x1, y1 = 600, 1180, 790, 960
            c.move_to(x0, y0); c.line_to(lerp(x0, x1, p), lerp(y0, y1, p)); c.stroke()
            if p > 0.9:
                c.move_to(x1, y1); c.line_to(x1 - 50, y1 + 10); c.move_to(x1, y1); c.line_to(x1 - 8, y1 + 52); c.stroke()
        chip(F, W / 2, CHIP_Y, "UN JUEGO DE 1985", 80, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: zoom fuerte a la esquina: el 400 gigante
        lt2 = t - t400 + 0.1
        zz = lerp(1.0, 2.0, ease(lt2 / 0.45))
        F.save(); camf(F, zoom=zz, cx=lerp(640, 820, ease(lt2 / 0.45)), cy=lerp(1080, 940, ease(lt2 / 0.45)))
        pantalla_juego(F, 640, 1080, 620, 440, t, 400)
        F.restore()
        chip(F, W / 2, CHIP_Y, "TU TIEMPO", 96, col=AMA, k=back(lt2 / 0.3))

def esc_C(F, t, lt, e):
    tca = tw(2, "Casi"); tse = tw(2, "segundos")
    if t < tca - 0.1:
        # toma 1: reloj de arena que se voltea y una pista que corre
        fondo(F, t, top=hx("120A02"), bot=hx("4A2A06"), luz=AMA, vel=1.0)
        fl = back(lt / 0.5)
        reloj_arena(F, 640, 1060, 0.95, lerp(math.pi, 0, min(1, fl)), q=min(1, max(0, (lt - 0.4) / 3.0)))
        if t >= tse - 0.1:
            chip(F, W / 2, CHIP_Y, "400 × 1 S", 96, col=AMA, k=back((t - tse + 0.1) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "A TODA PRISA", 86, col=CIAN, k=back((lt - 0.15) / 0.3))
    else:
        # toma 2: la cuenta: 6:40 en un display amarillo
        fondo(F, t, top=hx("06120A"), bot=hx("123A20"), luz=VERDE, vel=1.0)
        lt2 = t - tca + 0.1
        k = back(lt2 / 0.35)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt2 / 0.5)), cx=640, cy=1080)
        c = F.c; c.save(); c.translate(640, 1080); c.scale(min(1.1, k), min(1.1, k)); c.translate(-640, -1080)
        marco_display(F, 640, 1080, 620, 290, col=AMA, etiqueta="MINUTOS : SEGUNDOS")
        display7(F, 640, 1090, "6:40", 200, col=AMA)
        c.restore()
        F.restore()
        chip(F, W / 2, CHIP_Y, "6 MIN 40 S… ¿O NO?", 78, col=VERDE, k=back(lt2 / 0.3))

def doble(F, t, t0, lado_k, crono_k, vel=4.0, zoom_juego=0.0):
    """pantalla partida: a la izquierda el contador del juego, a la derecha el cronómetro"""
    c = F.c
    vj = max(0, 400 - int(max(0, t - t0) * vel / 0.4))   # el del juego: 1 número cada 0.4 s (acelerado ×vel)
    vr = max(0, 400 - int(max(0, t - t0) * vel))         # el real: 1 por segundo (acelerado ×vel)
    # línea divisoria
    c.set_source_rgba(1, 1, 1, 0.35 * lado_k); c.set_line_width(6); c.move_to(640, 860); c.line_to(640, 1290); c.stroke()
    F.save(); camf(F, zoom=lerp(1.0, 1.5, zoom_juego), cx=lerp(640, 480, zoom_juego), cy=1080)
    marco_display(F, 480, 1080, 290, 170, col=ROJO, etiqueta="JUEGO")
    display7(F, 480, 1080, f"{vj:03d}", 110, col=ROJO)
    F.restore()
    if crono_k > 0:
        cs = min(1.1, crono_k)
        c.save(); c.translate(800, 1060); c.scale(cs, cs); c.translate(-800, -1060)
        F.g.save(); F.g.translate(800, 1060); F.g.scale(cs, cs); F.g.translate(-800, -1060)
        cronometro(F, 800, 1050, 120, (t - t0) * vel * math.pi / 30)
        texto(c, "REAL", 800, 1225, 46, (*CIAN[:3], 1))
        display7(F, 800, 1290, f"{vr:03d}", 60, col=CIAN, glow=0.6)
        c.restore(); F.g.restore()

def esc_D(F, t, lt, e):
    tcr = tw(3, "cronómetro")
    fondo(F, t, top=hx("040A12"), bot=hx("0C2438"), luz=CIAN, vel=0.8)
    if t < tcr - 0.1:
        # toma 1: el contador del juego se corre a la izquierda y se abre la pantalla partida
        p = ease(lt / 0.5)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, p), cx=lerp(640, 640, p), cy=1080)
        marco_display(F, lerp(640, 480, p), 1080, lerp(600, 290, p), lerp(300, 170, p), col=ROJO, etiqueta="JUEGO" if p > 0.8 else None)
        display7(F, lerp(640, 480, p), 1080, "400", lerp(220, 110, p), col=ROJO)
        F.restore()
        c = F.c; c.set_source_rgba(1, 1, 1, 0.35 * p); c.set_line_width(6); c.move_to(640, 1290 - 430 * p); c.line_to(640, 1290); c.stroke()
        kq = back((lt - 0.3) / 0.35)
        if kq > 0.05:
            c.save(); c.translate(800, 1080); c.scale(min(1.1, kq), min(1.1, kq)); texto(c, "?", 0, 0, 240, (*CIAN[:3], 1)); c.restore()
        chip(F, W / 2, CHIP_Y, "PRUEBA LADO A LADO", 74, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: entra el cronómetro con rebote
        lt2 = t - tcr + 0.1
        doble(F, t, 10_000, 1.0, back(lt2 / 0.4))
        if 0 < lt2 < 0.6: chispa(F, 800, 1050, lt2 / 0.6, col=CIAN, n=14)
        chip(F, W / 2, CHIP_Y, "1 VUELTA = 60 S", 84, col=CIAN, k=back(lt2 / 0.3))

def esc_E(F, t, lt, e):
    tmu = tw(4, "mucho")
    fondo(F, t, top=hx("12040A"), bot=hx("3A0A18"), luz=ROJO, vel=3.0)
    t0 = ini(4)
    if t < tmu - 0.1:
        doble(F, t, t0, 1.0, 1.0)
        chip(F, W / 2, CHIP_Y, "CARRERA DE RELOJES", 74, col=ROJO, k=back((lt - 0.05) / 0.3))
    else:
        lt2 = t - tmu + 0.1
        zj = ease(lt2 / 0.4)
        F.save(); camf(F, zoom=1.0, cx=640, cy=1080, rot=0.012 * math.sin(t * 40) * (1 - zj * 0.5))
        doble(F, t, t0, 1.0, 1.0, zoom_juego=zj)
        F.restore()
        lineas_velocidad(F, 480, 1080, t, zj)
        chip(F, W / 2, CHIP_Y, "2.5 VECES MÁS RÁPIDO", 72, col=AMA, k=back(lt2 / 0.3))
    texto(F.c, "VISTA ACELERADA", 640, 1380, 34, (1, 1, 1, 0.75))

def esc_F(F, t, lt, e):
    tcu = tw(5, "cuatro")
    # el cambio más fuerte: fondo amarillo y un solo número gigante
    fondo(F, t, top=hx("FFB800"), bot=hx("FFE066"), luz=(1, 1, 1, 1), esfera=False)
    motor.FONDO_LLENO["on"] = False
    c = F.c
    ciclo = 0.4
    fase = ((t - ini(5)) % ciclo) / ciclo
    num = 399 - int((t - ini(5)) / ciclo)
    if t < tcu - 0.1:
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.5)), cx=640, cy=1050)
        rrect(c, 330, 880, 620, 340, 30); c.set_source_rgba(*TINTA[:3], 1); c.fill()
        display7(F, 640, 1050, f"{num:03d}", 230, col=ROJO)
        # barra que se llena en 0.4 s y vuelve a empezar
        rrect(c, 360, 1250, 560, 50, 25); c.set_source_rgba(*TINTA[:3], 1); c.fill()
        rrect(c, 366, 1256, 548 * fase, 38, 19); c.set_source_rgba(*ROJO[:3], 1); c.fill()
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "24 CUADROS", ROJO, back((lt - 0.1) / 0.3), size=80)
    else:
        lt2 = t - tcu + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.08, lt2 / 2), cx=640, cy=1080)
        k = back(lt2 / 0.35)
        c.save(); c.translate(640, 1060); c.rotate(-0.08); c.scale(k, k)
        rrect(c, -300, -170, 600, 340, 40); c.set_source_rgba(*ROJO[:3], 1); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(12); c.stroke()
        texto(c, "0.4 S", 0, 10, 200, (1, 1, 1, 1))
        c.restore()
        rrect(c, 360, 1290, 560, 50, 25); c.set_source_rgba(*TINTA[:3], 1); c.fill()
        rrect(c, 366, 1296, 548 * fase, 38, 19); c.set_source_rgba(*ROJO[:3], 1); c.fill()
        F.restore()
        if 0 < lt2 < 0.6: chispa(F, 640, 1060, lt2 / 0.6, col=ROJO, n=16)
        etiqueta(F, W / 2, CHIP_Y, "POR CADA NÚMERO", TINTA if False else BLANCO, back(lt2 / 0.3), size=80)

def esc_G(F, t, lt, e):
    tra = tw(6, "raro"); t400 = tw(6, "400"); tmi = tw(6, "minutos")
    motor.FONDO_LLENO["on"] = True
    if t < t400 - 0.1:
        # toma 1: signos que rebotan
        fondo(F, t, top=hx("0A0420"), bot=hx("2A0A50"), luz=CIAN, vel=1.0)
        for n in range(3):
            k = back((t - ini(6) - 0.15 * n) / 0.35)
            if k > 0:
                c = F.c; c.save(); c.translate(420 + n * 200, 1080 + 30 * math.sin(t * 4 + n)); c.rotate(0.15 * math.sin(t * 3 + n)); c.scale(k, k)
                texto(c, "!" if n == 1 else "?", 0, 0, 300, (*(AMA if n == 1 else CIAN)[:3], 1))
                c.restore()
        if t >= tra - 0.3: chip(F, W / 2, CHIP_Y, "Y AÚN FALTA", 96, col=CIAN, k=back((t - tra) / 0.3))
    else:
        # toma 2: el 400 se desarma y se vuelve 2:40
        fondo(F, t, top=hx("04090C"), bot=hx("0A2A30"), luz=VERDE, vel=1.2)
        lt2 = t - t400 + 0.1
        m = ease((t - tmi + 0.2) / 0.5) if t >= tmi - 0.2 else 0.0
        F.save(); camf(F, zoom=lerp(1.0, 1.1, ease(lt2 / 2.5)), cx=640, cy=1080)
        marco_display(F, 640, 1080, 600, 300, col=VERDE if m > 0.5 else ROJO)
        c = F.c
        if m < 0.5:
            sc = 1 - m * 2
            c.save(); c.translate(640, 1080); c.scale(1, max(0.02, sc)); c.translate(-640, -1080)
            F.g.save(); F.g.translate(640, 1080); F.g.scale(1, max(0.02, sc)); F.g.translate(-640, -1080)
            display7(F, 640, 1080, "400", 220, col=ROJO); c.restore(); F.g.restore()
        else:
            sc = (m - 0.5) * 2
            c.save(); c.translate(640, 1080); c.scale(1, max(0.02, sc)); c.translate(-640, -1080)
            F.g.save(); F.g.translate(640, 1080); F.g.scale(1, max(0.02, sc)); F.g.translate(-640, -1080)
            display7(F, 640, 1080, "2:40", 220, col=VERDE); c.restore(); F.g.restore()
        F.restore()
        if m >= 1: chispa(F, 640, 1080, (t - tmi - 0.3) / 0.6, col=VERDE, n=16)
        if m > 0.5:
            chip(F, W / 2, CHIP_Y, "160 S REALES", 92, col=VERDE, k=back((t - tmi - 0.05) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "400 × 0.4 S", 92, col=ROJO, k=back(lt2 / 0.3))

def esc_H(F, t, lt, e):
    tre = tw(7, "reloj")
    fondo(F, t, top=hx("060A14"), bot=hx("18204A"), luz=AMA, vel=0.7)
    c = F.c
    # balanza genérica: el platillo del "1 del juego" pesa menos que el de "1 segundo"
    k = back(lt / 0.4)
    ang = lerp(0.0, 0.16, ease((lt - 0.4) / 0.6))   # se inclina hacia el segundo real (derecha baja)
    x, y = 640, 940
    F.save(); camf(F, zoom=lerp(1.0, 1.08, lt / 2.5), cx=640, cy=1080)
    c.save(); c.translate(x, y); c.scale(min(1.1, k), min(1.1, k)); c.translate(-x, -y)
    c.set_source(lgrad(x - 20, 0, x + 20, 0, [(0, (*AMA2[:3], 1)), (0.5, (*AMA[:3], 1)), (1, (*AMA2[:3], 1))]))
    c.rectangle(x - 14, y, 28, 360); c.fill(); rrect(c, x - 130, y + 350, 260, 40, 16); c.fill()
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -280, -12, 560, 24, 12); c.set_source(lgrad(0, -12, 0, 12, [(0, (*AMA[:3], 1)), (1, (*AMA2[:3], 1))])); c.fill()
    c.restore()
    for lado, (txt, col) in ((-1, ("JUEGO", ROJO)), (1, ("REAL", CIAN))):
        px = x + math.cos(ang) * 270 * lado; py = y + math.sin(ang) * 270 * lado
        c.set_source_rgba(1, 0.9, 0.5, 0.8); c.set_line_width(4)
        c.move_to(px, py); c.line_to(px - 90, py + 160); c.move_to(px, py); c.line_to(px + 90, py + 160); c.stroke()
        platillo(F, px, py + 160, 220, col)
        # pesitas: "1" del juego chiquita; "1 s" real más grande
        s = 0.7 if lado < 0 else 1.0
        rrect(c, px - 55 * s, py + 160 - 90 * s, 110 * s, 90 * s, 14); c.set_source_rgba(*col[:3], 1); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke()
        texto(c, "1" if lado < 0 else "1 S", px, py + 160 - 45 * s, 54 * s, (*TINTA[:3], 1))
        texto(c, txt, px, py + 250, 44, (*col[:3], 1))
    c.set_source_rgba(*AMA[:3], 1); c.arc(x, y, 24, 0, 6.3); c.fill()
    c.restore()
    F.restore()
    if t >= tre - 0.15:
        chip(F, W / 2, CHIP_Y, "MEDIDA PROPIA", 90, col=AMA, k=back((t - tre + 0.15) / 0.3))
    else:
        chip(F, W / 2, CHIP_Y, "1 DEL JUEGO = 0.4 S", 74, col=ROJO, k=back((lt - 0.1) / 0.3))

def gesto_reloj(t):
    if t < ini(1) or ini(4) <= t < ini(5) or tw(5, "cuatro") <= t < ini(6) or tw(6, "minutos") <= t < ini(7): return "wow"
    if ini(2) <= t < ini(4) or ini(6) <= t < tw(6, "minutos"): return "duda"
    return "feliz"
usar_gestos(gesto_reloj)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H,
           "I": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def _fondo_lleno_ok(fn, on=True):
    def f(F, t, lt, e):
        motor.FONDO_LLENO["on"] = on
        fn(F, t, lt, e)
    return f
ESCENAS = {k: _fondo_lleno_ok(v, k != "F") for k, v in ESCENAS.items()}

# golpe de luz corto en cada toma nueva
CORTES_T = [ini(1), tw(1, "400") - 0.1, ini(2), tw(2, "Casi") - 0.1, ini(3), tw(3, "cronómetro") - 0.1, ini(4), tw(4, "mucho") - 0.1,
            ini(5), tw(5, "cuatro") - 0.1, ini(6), tw(6, "400") - 0.1, tw(6, "minutos") - 0.2, ini(7), tw(7, "reloj") - 0.15]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, col=(1, 0.93, 0.85), d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("boom", 0.02, 0.16), ("pop", 0.05, 0.12, 700), ("pop", 0.15, 0.12, 800), ("pop", 0.25, 0.12, 900)]
    ev += [("pop", 0.6 + 0.33 * n, 0.05, 1500) for n in range(int((voz[0]["fin"] - 0.6) / 0.33))]
    ev += [("whoosh", ini(1), 0.14), ("ding", tw(1, "esquina"), 0.12, 1175), ("whoosh", tw(1, "400") - 0.1, 0.16), ("boom", tw(1, "400"), 0.12),
           ("whoosh", ini(2), 0.14), ("pop", tw(2, "segundos"), 0.12, 700), ("whoosh", tw(2, "Casi") - 0.1, 0.14), ("ding", tw(2, "minutos"), 0.14, 1318),
           ("buzz", ini(3), 0.1), ("whoosh", ini(3) + 0.05, 0.12), ("pop", tw(3, "cronómetro"), 0.16, 600), ("ding", tw(3, "lado"), 0.12, 988),
           ("whoosh", ini(4), 0.12)] + [("pop", ini(4) + 0.1 * n, 0.04, 1600) for n in range(int((voz[4]["fin"] - ini(4)) / 0.1))] + [
           ("boom", tw(4, "mucho"), 0.14),
           ("boom", ini(5), 0.16), ("whoosh", ini(5) + 0.03, 0.14), ("ding", tw(5, "cuatro"), 0.18, 1568),
           ("pop", ini(6) + 0.15, 0.12, 900), ("pop", ini(6) + 0.3, 0.12, 1000), ("pop", ini(6) + 0.45, 0.12, 1100),
           ("whoosh", tw(6, "400") - 0.1, 0.16), ("ding", tw(6, "minutos"), 0.16, 1318),
           ("whoosh", ini(7), 0.12), ("pop", ini(7) + 0.5, 0.12, 500), ("ding", tw(7, "reloj"), 0.14, 1175),
           ("boom", ini(8), 0.14), ("ding", tw(8, "esquina"), 0.14, 1568), ("ding", voz[8]["fin"] - 0.4, 0.18, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
