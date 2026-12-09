"""Short Pixel Diario 2026-12-08 (noche) — Pokémon Go sumó 144 mil millones de pasos.
Guion de la cola (shorts/cola/2026-12-08-2-pokemon-go-144-mil-millones-de-pasos.md). Nada de criaturas, Poké Balls,
logos ni capturas del juego: celular genérico con un mapa inventado, tenis, pulseras deportivas genéricas, gráficas,
mapa de calles inventado, huellas y calendario.
Paleta "calle de noche": verde azulado muy oscuro + verde lima + naranja (+ magenta de apoyo). Música "aventura".
Gancho: contador de pasos gigante que gira hasta la cifra, con tenis que caminan.
Subtítulos propios: 3-6 palabras, 76 px, en y 780 sobre caja oscura, palabra actual en lima.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon Go hizo caminar a Estados Unidos 144 mil millones de pasos.", "Pokémon Gou hizo caminar a Estados Unidos ciento cuarenta y cuatro mil millones de pasos.", 1.1),
 ("B", "Es 2016, y el juego te pide salir a la calle.", "Es dos mil dieciséis, y el juego te pide salir a la calle.", 1.15),
 ("C", "Unos científicos de Microsoft quisieron saber si la gente caminaba más.", "Unos científicos de Máicrosoft quisieron saber si la gente caminaba más.", 1.15),
 ("D", "Revisaron las pulseras deportivas de más de 30 mil personas.", "Revisaron las pulseras deportivas de más de treinta mil personas.", 1.14),
 ("E", "Pero aquí viene lo raro:", "Pero aquí viene lo raro:", 1.06),
 ("F", "los que más jugaban caminaban casi 1,500 pasos extra al día.", "los que más jugaban caminaban casi mil quinientos pasos extra al día.", 1.13),
 ("G", "Más de un 25 % de golpe… sin pisar un gimnasio.", "Más de un veinticinco por ciento de golpe... sin pisar un gimnasio.", 1.1),
 ("H", "Súmalo entre todos los jugadores del país, y en un mes da esa cifra.", "Súmalo entre todos los jugadores del país, y en un mes da esa cifra.", 1.14),
 ("I", "Nadie salió a hacer ejercicio.", "Nadie salió a hacer ejercicio.", 1.06),
 ("J", "Pero Pokémon Go hizo caminar a Estados Unidos 144 mil millones de pasos.", "Pero Pokémon Gou hizo caminar a Estados Unidos ciento cuarenta y cuatro mil millones de pasos.", 1.1),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 780, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "si", "para", "más", "casi", "mil", "entre", "da", "esa", "hizo", "pide", "sin", "hacer", "pisar"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"[^\w%]", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _fin_frase(_p[0]) and not re.fullmatch(r"\d+,\d+", _p[0]):
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and not _fin_frase(_ng[-1][-1][0]) and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):   # nada de terminar un grupo en "de", "y", "la"…
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    for i in range(1, len(_ng)):    # "Pokémon Go" y "144 mil millones" nunca se parten
        while _ng[i] and re.sub(r"\W", "", _ng[i][0][0]) in ("Go", "millones", "mil") and len(_ng[i - 1]) < 6:
            _ng[i - 1].append(_ng[i].pop(0))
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.01, 0.06, 0.05, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.72, 1, 0.25, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "POKÉMON GO: 144 MIL MILLONES"
GANCHO["resalta"] = ["144"]
GANCHO["col"] = hx("B8FF3F")

# ---------- paleta ----------
N1, N2, N3 = hx("03100F"), hx("0A2F2C"), hx("114A44")
LIMA, LIMA2 = hx("B8FF3F"), hx("5FA80F")
NAR, NAR2 = hx("FF8A2A"), hx("B8480A")
MAG, MAG2 = hx("FF4FA8"), hx("A3175E")
CIA = hx("3FE6D9")
CREMA = hx("FFF2D6")
TINTA = hx("0E1A1A")
ROJO = hx("FF3B4E")
CHIP_Y = 395

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def flash(F, t, t0, col=(0.95, 1, 0.85), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.85 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))

# ---------- fondos ----------
def fondo_calles(F, t, top=N1, bot=N2, scroll=0.0, rot=-0.18, luces=True, col_calle=None):
    """mapa de calles inventado visto desde arriba, inclinado, que se desliza (manzanas, avenidas y luces)"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (1, bot)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    cc = col_calle or mezcla(bot, CIA, 0.25)
    c.save(); c.translate(W / 2, H / 2); c.rotate(rot)
    paso = 260; off = scroll % paso
    rr = np.random.default_rng(5)
    for gx in range(-8, 9):
        for gy in range(-8, 9):
            x = gx * paso - off; y = gy * paso
            v = rr.uniform(0, 1)
            col = mezcla(bot, (0, 0, 0, 1), 0.25) if v < 0.75 else mezcla(bot, LIMA2, 0.35)   # algunos parques
            c.set_source_rgba(*col[:3], 1); rrect(c, x + 22, y + 22, paso - 44, paso - 44, 18); c.fill()
    c.set_source_rgba(*cc[:3], 0.35); c.set_line_width(6)
    for gx in range(-8, 9):
        x = gx * paso - off
        c.move_to(x, -2400); c.line_to(x, 2400); c.stroke()
    for gy in range(-8, 9):
        c.move_to(-2400, gy * paso); c.line_to(2400, gy * paso); c.stroke()
    if luces:
        for i in range(26):
            gx, gy = int(rr.integers(-4, 5)), int(rr.integers(-5, 6))
            u = (t * 0.25 + i * 0.13) % 1
            x = gx * paso - off + (u * paso if i % 2 else 0); y = gy * paso + (0 if i % 2 else u * paso)
            F.g.save(); F.g.translate(W / 2, H / 2); F.g.rotate(rot)
            F.g.set_source_rgba(*(LIMA if i % 3 else NAR)[:3], 0.55); F.g.arc(x, y, 7, 0, 6.3); F.g.fill(); F.g.restore()
    c.restore()

def fondo_rayos(F, t, col1, col2, rayos=LIMA, cy=1150):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    F.g.save(); F.g.translate(W / 2, cy); F.g.rotate(-t * 0.35)
    for i in range(16):
        a = i * 2 * math.pi / 16; F.g.move_to(0, 0); F.g.arc(0, 0, 1500, a, a + 0.12); F.g.close_path()
        F.g.set_source_rgba(*rayos[:3], 0.08); F.g.fill()
    F.g.restore()
    rr = np.random.default_rng(8)
    for i in range(60):
        x = (rr.uniform(0, W) - t * 12 * (1 + i % 3)) % W; y = (rr.uniform(0, H) - t * 30) % H
        F.c.set_source_rgba(*rayos[:3], 0.1 + 0.06 * math.sin(t * 2 + i)); F.c.arc(x, y, 2 + i % 3, 0, 6.3); F.c.fill()

def fondo_lab(F, t, top=hx("041214"), bot=hx("0C3A3E")):
    """laboratorio: cuadrícula en perspectiva hacia el horizonte"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (1, bot)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    hz = 900
    c.set_line_width(3)
    for i in range(-14, 15):
        c.set_source_rgba(*CIA[:3], 0.18); c.move_to(W / 2 + i * 30, hz); c.line_to(W / 2 + i * 260, H + 200); c.stroke()
    off = (t * 0.6) % 1
    for j in range(12):
        u = ((j + off) / 12) ** 2
        y = hz + u * (H + 200 - hz)
        c.set_source_rgba(*CIA[:3], 0.08 + 0.2 * u); c.move_to(-900, y); c.line_to(W + 900, y); c.stroke()

# ---------- objetos (todos genéricos e inventados) ----------
def contador(F, x, y, s, t, t0, valor="144,000,000,000", dur=1.4, col=LIMA):
    """odómetro de pasos: rueditas de dígitos que giran y se frenan una por una en la cifra final"""
    c = F.c
    n = len(valor); dw = 54; w = n * dw + 50; h = 160
    c.save(); c.translate(x, y); c.scale(s, s)
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s)
    F.g.set_source_rgba(*col[:3], 0.25 + 0.08 * math.sin(t * 4)); rrect(F.g, -w / 2 - 20, -h / 2 - 20, w + 40, h + 40, 40); F.g.fill(); F.g.restore()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("2A3A3A")), (1, hx("0A1414"))])); rrect(c, -w / 2, -h / 2, w, h, 30); c.fill_preserve()
    c.set_source_rgba(*col[:3], 1); c.set_line_width(8); c.stroke()
    x0 = -w / 2 + 30
    for i, ch in enumerate(valor):
        cx = x0 + i * dw + dw / 2
        if ch == ",":
            texto(c, ",", cx, 30, 80, (*col[:3], 1)); continue
        fin = int(ch)
        stop = t0 + dur * (0.35 + 0.65 * (n - 1 - i) / max(1, n - 1)) * 0.9   # las de la derecha se frenan primero... al revés: las de la izquierda al final
        stop = t0 + dur * (0.3 + 0.7 * i / max(1, n - 1))
        c.save(); rrect(c, cx - dw / 2 + 4, -h / 2 + 18, dw - 8, h - 36, 10); c.clip()
        c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("F4F8E8")), (0.5, (1, 1, 1, 1)), (1, hx("B9C4A8"))])); c.paint()
        if t < stop:
            v = (t - t0) * 22 + i * 3.7
            d0 = int(v) % 10; fr = v - int(v)
            for dd, off in ((d0, -fr), ((d0 + 1) % 10, 1 - fr)):
                texto(c, str(dd), cx, off * 120 + 8, 96, (*TINTA[:3], 1))
        else:
            k = cl((t - stop) / 0.2); bo = 14 * math.sin(k * math.pi) * (1 - k)
            texto(c, str(fin), cx, 8 + bo, 96, (*TINTA[:3], 1))
        c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, (0, 0, 0, 0.45)), (0.3, (0, 0, 0, 0)), (0.7, (0, 0, 0, 0)), (1, (0, 0, 0, 0.45))])); c.paint()
        c.restore()
    texto(c, "PASOS", 0, h / 2 + 46, 50, (*col[:3], 1))
    c.restore()

def tenis(F, x, y, s=1.0, col=NAR, col2=NAR2, suela=LIMA, rot=0.0, a=1.0):
    """tenis genérico (sin marca) visto de lado; x,y = punto de apoyo"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.move_to(-110, -10); c.curve_to(-115, -70, -90, -110, -40, -112); c.line_to(-5, -112)
    c.curve_to(10, -80, 50, -60, 100, -50); c.curve_to(135, -42, 140, -20, 130, -10); c.close_path()
    c.set_source(lgrad(-60, -110, 60, 0, [(0, mezcla(col, (1, 1, 1, 1), 0.3)), (1, col2)])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.set_source_rgba(*suela[:3], 1); rrect(c, -118, -16, 258, 30, 14); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3): c.move_to(-28 + i * 22, -96 + i * 12); c.line_to(-6 + i * 22, -86 + i * 12); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.85); c.move_to(-90, -40); c.curve_to(-40, -30, 20, -50, 80, -30); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, -95, -98, 50, 10, 5); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def par_tenis(F, x, y, s, t, vel=6.0):
    """dos tenis que caminan solos (uno arriba, otro abajo, alternando)"""
    for d, fase in ((-1, 0.0), (1, math.pi)):
        ph = math.sin(t * vel + fase)
        lift = max(0, ph) * 70 * s
        sombra(F, x + d * 90 * s + ph * 50 * s, y + 8, 120 * s * (1 - 0.3 * max(0, ph)))
        tenis(F, x + d * 90 * s + ph * 50 * s, y - lift, s, rot=-0.15 * max(0, ph),
              col=NAR if d < 0 else MAG, col2=NAR2 if d < 0 else MAG2)

def huella(c, x, y, s, a=1.0, rot=0.0, col=LIMA):
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*col[:3], a)
    c.save(); c.scale(16, 26); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.save(); c.translate(0, 34); c.scale(13, 14); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.restore()

def celular(F, x, y, s, t, k_puntos=1.0, ruta=0.0):
    """celular genérico con un mapa inventado y puntitos de colores (nada del juego)"""
    c = F.c
    sombra(F, x, y + 420 * s, 260 * s)
    c.save(); c.translate(x, y); c.rotate(0.04 * math.sin(t * 1.6)); c.scale(s, s)
    c.set_source(lgrad(-200, -400, 200, 400, [(0, hx("3A4A4A")), (1, hx("111A1A"))])); rrect(c, -200, -400, 400, 800, 56); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.save(); rrect(c, -176, -370, 352, 740, 36); c.clip()
    c.set_source(lgrad(0, -370, 0, 370, [(0, hx("1D5A4A")), (1, hx("0E3A33"))])); c.paint()
    c.set_source_rgba(*mezcla(N3, LIMA2, 0.4)[:3], 1)
    for gx in range(-2, 3):
        for gy in range(-4, 5):
            rrect(c, gx * 130 - 50 - (t * 20) % 130, gy * 130 - 50, 100, 100, 14); c.fill()
    c.set_source_rgba(*CREMA[:3], 0.55); c.set_line_width(14)
    for gx in range(-3, 4): c.move_to(gx * 130 + 15 - (t * 20) % 130, -400); c.line_to(gx * 130 + 15 - (t * 20) % 130, 400); c.stroke()
    for gy in range(-4, 5): c.move_to(-200, gy * 130 + 15); c.line_to(200, gy * 130 + 15); c.stroke()
    if ruta > 0:
        c.set_source_rgba(*NAR[:3], 1); c.set_line_width(12); c.set_dash([24, 16]); c.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = [(0, 280), (0, 145), (-115, 145), (-115, 15), (15, 15), (15, -245)]
        L = ruta * (len(pts) - 1)
        c.move_to(*pts[0])
        for i in range(1, len(pts)):
            if L >= i: c.line_to(*pts[i])
            elif L > i - 1:
                f = L - (i - 1); c.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); break
        c.stroke(); c.set_dash([])
    for i, (px, py, col) in enumerate(((-110, -230, MAG), (95, -120, LIMA), (-60, 60, NAR), (120, 210, CIA), (20, -300, LIMA))):
        k = back(k_puntos * 4 - i * 0.5)
        if k <= 0: continue
        r = 22 * min(1.2, k) * (1 + 0.15 * math.sin(t * 6 + i))
        c.set_source_rgba(*col[:3], 0.3); c.arc(px, py, r * 2, 0, 6.3); c.fill()
        c.set_source_rgba(*col[:3], 1); c.arc(px, py, r, 0, 6.3); c.fill()
        c.set_source_rgba(1, 1, 1, 0.8); c.arc(px - r * 0.3, py - r * 0.3, r * 0.3, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 1); c.arc(0, 280, 26, 0, 6.3); c.fill()       # "tú"
    c.set_source_rgba(*CIA[:3], 1); c.arc(0, 280, 16, 0, 6.3); c.fill()
    c.restore()
    c.set_source_rgba(0, 0, 0, 1); rrect(c, -60, -388, 120, 24, 12); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); rrect(c, -170, -360, 30, 300, 15); c.fill()
    c.restore()

def grafica(F, x, y, s, t, k):
    """pizarra con una gráfica de líneas que se dibuja sola"""
    c = F.c
    sombra(F, x, y + 300 * s, 360 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source(lgrad(0, -260, 0, 260, [(0, hx("F4F8EE")), (1, hx("C9D6C2"))])); rrect(c, -360, -260, 720, 520, 26); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*TINTA[:3], 0.25); c.set_line_width(3)
    for i in range(1, 5): c.move_to(-300, -200 + i * 90); c.line_to(300, -200 + i * 90); c.stroke()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(7)
    c.move_to(-300, -210); c.line_to(-300, 200); c.line_to(310, 200); c.stroke()
    pts = [(-290, 150), (-200, 140), (-120, 155), (-40, 130), (40, 60), (120, 10), (200, -60), (290, -140)]
    n = k * (len(pts) - 1)
    c.set_source_rgba(*NAR[:3], 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for i in range(1, len(pts)):
        if n >= i: c.line_to(*pts[i])
        elif n > i - 1:
            f = n - (i - 1); c.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); break
    c.stroke()
    c.restore()

def lupa(F, x, y, s, t, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(-0.6 + 0.08 * math.sin(t * 2)); c.scale(s, s)
    c.set_source(lgrad(0, 120, 0, 380, [(0, hx("FFB25A")), (1, NAR2)])); rrect(c, -30, 130, 60, 260, 24); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    c.set_source_rgba(*CIA[:3], 0.22); c.arc(0, 0, 130, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.45); c.save(); c.translate(-45, -45); c.scale(40, 20); c.rotate(-0.6); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(*hx("D8E2E2")[:3], 1); c.set_line_width(28); c.arc(0, 0, 140, 0, 6.3); c.stroke()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.arc(0, 0, 154, 0, 6.3); c.stroke(); c.arc(0, 0, 126, 0, 6.3); c.stroke()
    c.restore()

def pulsera(F, x, y, s, t, col=LIMA, col2=LIMA2, num=None, rot=0.0, a=1.0):
    """pulsera deportiva genérica: correa redondeada con pantallita"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(*col2[:3], 1); c.set_line_width(46); c.save(); c.scale(1, 0.62); c.arc(0, 0, 110, 0, 6.3); c.restore(); c.stroke()
    c.set_source_rgba(*col[:3], 1); c.set_line_width(30); c.save(); c.scale(1, 0.62); c.arc(0, -4, 110, math.pi * 1.05, math.pi * 1.95); c.restore(); c.stroke()
    c.set_source(lgrad(0, -60, 0, 60, [(0, hx("2A3434")), (1, hx("060A0A"))])); rrect(c, -86, -66, 172, 98, 22); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    if num is not None: texto(c, num, 0, -18, 46, (*col[:3], 1))
    else:
        for i in range(4):
            hh = 14 + 30 * abs(math.sin(t * 3 + i))
            c.set_source_rgba(*col[:3], 1); rrect(c, -54 + i * 30, 12 - hh, 18, hh, 5); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); rrect(c, -74, -58, 70, 10, 5); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def barra(F, x, base, w, h, col, col2, etiqueta=None, valor=None, a=1.0):
    c = F.c
    if h > 2:
        c.set_source(lgrad(x - w / 2, 0, x + w / 2, 0, [(0, mezcla(col, (1, 1, 1, 1), 0.3)), (1, col2)])); rrect(c, x - w / 2, base - h, w, h, 18); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.35); rrect(c, x - w / 2 + 12, base - h + 12, 20, max(4, h - 24), 8); c.fill()
    if etiqueta: texto(c, etiqueta, x, base + 60, 54, (1, 1, 1, a))
    if valor and h > 40: texto(c, valor, x, base - h - 60, 70, (*col[:3], a))

def pesa(F, x, y, s, t):
    c = F.c
    sombra(F, x, y + 120 * s, 260 * s)
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 2)); c.scale(s, s)
    c.set_source(lgrad(0, -20, 0, 20, [(0, hx("D8E0E0")), (1, hx("7A8888"))])); rrect(c, -230, -18, 460, 36, 14); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    for d in (-1, 1):
        for j, (ww, hh) in enumerate(((60, 230), (44, 170))):
            xx = d * (150 + j * 58)
            c.set_source(lgrad(0, -hh / 2, 0, hh / 2, [(0, hx("4A5A5A")), (1, hx("141E1E"))])); rrect(c, xx - ww / 2, -hh / 2, ww, hh, 12); c.fill_preserve()
            c.set_source_rgba(0, 0, 0, 1); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.25); rrect(c, xx - ww / 2 + 8, -hh / 2 + 10, 10, hh - 20, 5); c.fill()
    c.restore()

def tache(F, x, y, L, k, col=ROJO):
    if k <= 0: return
    k = ease(k); c = F.c; c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(44); c.set_source_rgba(*col[:3], 1)
    c.move_to(x - L, y - L); c.line_to(x - L + 2 * L * min(1, k * 2), y - L + 2 * L * min(1, k * 2)); c.stroke()
    if k > 0.5:
        kk = (k - 0.5) * 2; c.move_to(x + L, y - L); c.line_to(x + L - 2 * L * kk, y - L + 2 * L * kk); c.stroke()
    c.restore()

def flecha_sube(F, x, y, s, k, col=LIMA, txt=None):
    if k <= 0: return
    c = F.c; kk = min(1.1, k)
    c.save(); c.translate(x, y); c.scale(s * kk, s * kk)
    F.g.set_source_rgba(*col[:3], 0.3); F.g.arc(x, y - 150 * s, 260 * s, 0, 6.3); F.g.fill()
    c.move_to(-70, 120); c.line_to(-70, -80); c.line_to(-150, -80); c.line_to(0, -260); c.line_to(150, -80); c.line_to(70, -80); c.line_to(70, 120); c.close_path()
    c.set_source(lgrad(0, -260, 0, 120, [(0, mezcla(col, (1, 1, 1, 1), 0.35)), (1, LIMA2)])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    if txt: texto(c, txt, 0, 220, 130, (*col[:3], 1))
    c.restore()

def calendario(F, x, y, s, t, k_hojas, txt="1 MES"):
    """calendario genérico al que se le van volando hojas"""
    c = F.c
    sombra(F, x, y + 300 * s, 300 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*CREMA[:3], 1); rrect(c, -260, -240, 520, 520, 30); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source(lgrad(0, -240, 0, -110, [(0, mezcla(NAR, (1, 1, 1, 1), 0.2)), (1, NAR2)])); rrect(c, -260, -240, 520, 130, 30); c.fill()
    texto(c, txt, 0, -175, 74, (1, 1, 1, 1))
    for i in range(30):
        gx, gy = i % 6, i // 6
        px, py = -205 + gx * 82, -60 + gy * 64
        tachado = i < int(k_hojas * 30)
        c.set_source_rgba(*TINTA[:3], 0.25); rrect(c, px - 32, py - 26, 64, 52, 8); c.fill()
        if tachado:
            huella(c, px, py - 6, 0.6, rot=0.3 * ((i % 2) * 2 - 1), col=LIMA2)
    for d in (-1, 1):
        c.set_source_rgba(*hx("7A8888")[:3], 1); rrect(c, d * 150 - 14, -270, 28, 70, 12); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.stroke()
    c.restore()

def bata(F, x, y, s, t):
    """bata de laboratorio colgada, genérica (sin persona)"""
    c = F.c
    c.save(); c.translate(x, y); c.rotate(0.04 * math.sin(t * 1.5)); c.scale(s, s)
    c.set_source_rgba(*hx("8A9A9A")[:3], 1); c.set_line_width(10); c.arc(0, -250, 30, math.pi, 2 * math.pi); c.stroke()
    c.move_to(-40, -230); c.line_to(-170, -170); c.line_to(-200, 160); c.line_to(-120, 170); c.line_to(-110, 230); c.line_to(110, 230)
    c.line_to(120, 170); c.line_to(200, 160); c.line_to(170, -170); c.line_to(40, -230); c.close_path()
    c.set_source(lgrad(-150, -230, 150, 230, [(0, (1, 1, 1, 1)), (1, hx("B8C8C8"))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    c.move_to(-40, -230); c.line_to(0, -120); c.line_to(40, -230); c.stroke()
    c.move_to(0, -120); c.line_to(0, 230); c.stroke()
    c.set_source_rgba(*CIA[:3], 1); rrect(c, 40, -60, 70, 60, 8); c.fill()
    c.set_source_rgba(*NAR[:3], 1); rrect(c, 60, -90, 12, 50, 5); c.fill()
    c.restore()

def numero_grande(F, x, y, txt, size, col, k, rot=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(min(1.15, k), min(1.15, k))
    F.g.save(); F.g.translate(x, y); F.g.scale(min(1.15, k), min(1.15, k)); texto(F.g, txt, 0, 0, size, (*col[:3], 0.6)); F.g.restore()
    font(c, size); c.move_to(-c.text_extents(txt).x_advance / 2, size * 0.36); c.text_path(txt)
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(size * 0.14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col[:3], 1); c.fill()
    c.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: mapa de calles que corre, contador que gira y tenis que caminan
    t0 = ini(9) if final else 0.0
    tes = tw(0, "Estados") - 0.1
    toma2 = (not final) and t >= tes
    if toma2:   # 2.ª toma del gancho: cambio de color y la cámara salta más cerca
        fondo_calles(F, t, top=hx("140802"), bot=hx("4A2408"), scroll=t * 220, rot=0.22, col_calle=NAR)
    else:
        fondo_calles(F, t, scroll=t * 120)
    z = lerp(1.18, 1.0, ease((t - t0) / 0.8)) + 0.012 * math.sin(t * 2.4)
    if toma2: z = lerp(1.4, 1.2, ease((t - tes) / 0.5))
    if final:
        tci = tw(9, "144") - 0.1
        if t >= tci: z += 0.18 * ease((t - tci) / 0.3)
    F.save(); camf(F, zoom=z, cx=560, cy=1180)
    kc = back((t - t0 + 0.2) / 0.5)
    contador(F, 540, lerp(1500, 1040, cl(kc)), 0.86 * cl(kc, 0.05, 1.1), t, t0 + 0.05, dur=1.6 if not final else 1.0)
    par_tenis(F, 640, 1400, 1.0, t, vel=7.5)
    for i in range(6):
        u = ((t * 0.9 + i / 6) % 1)
        huella(F.c, 360 + i * 120, 1560 - 10 * (i % 2), 0.9, a=0.6 * (1 - u), rot=0.15 * ((i % 2) * 2 - 1))
    F.restore()
    if toma2: flash(F, t, tes, col=(1, 0.9, 0.7), d=0.2)
    if final:
        flash(F, t, tw(9, "144") - 0.1, d=0.2)
        chip(F, W / 2, CHIP_Y, "EN SOLO UN MES", 96, col=LIMA, k=back((t - tw(9, "Pokémon") + 0.1) / 0.3))

def esc_B(F, t, lt, e):
    tju = tw(1, "juego")
    if t < tju - 0.1:
        # toma 1: sello 2016 que cae con rebote sobre rayos naranjas
        fondo_rayos(F, t, hx("1E0A02"), hx("6A2A08"), rayos=NAR, cy=1150)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)), cx=540, cy=1150)
        k = back((t - ini(1) - 0.05) / 0.4)
        numero_grande(F, 560, 1130, "2016", 290, NAR, k, rot=-0.08)
        if k > 0.7: destellos(F, 560, 1130, t, n=12, rad=440, k=min(1, k), col=NAR)
        F.restore()
        chip(F, W / 2, CHIP_Y, "JULIO, HACE 10 AÑOS", 84, col=NAR, k=back((t - ini(1)) / 0.3))
    else:
        # toma 2: celular genérico con mapa, ruta naranja y puntitos de colores
        fondo_calles(F, t, top=hx("040E10"), bot=hx("0E3A36"), scroll=t * 30, rot=0.12)
        flash(F, t, tju - 0.1)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tju) / 0.4)), cx=560, cy=1180)
        celular(F, 560, 1180, 0.82, t, k_puntos=cl((t - tw(1, "pide")) / 1.0), ruta=cl((t - tw(1, "salir")) / 1.2))
        F.restore()
        chip(F, W / 2, CHIP_Y, "EL MAPA ES TU CALLE", 84, col=LIMA, k=back((t - tju) / 0.3))

def esc_C(F, t, lt, e):
    tqu = tw(2, "quisieron")
    fondo_lab(F, t)
    if t < tqu - 0.1:
        # toma 1: bata de laboratorio que baja colgada + lupa que entra
        F.save(); camf(F, zoom=lerp(1.3, 1.08, ease(lt / 0.6)), cx=560, cy=1150)
        kb = back((t - ini(2)) / 0.45)
        bata(F, 560, lerp(700, 1130, cl(kb)), 1.15, t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "UN EQUIPO DE MICROSOFT", 78, col=CIA, k=back((t - ini(2)) / 0.3))
    else:
        # toma 2: gráfica que se dibuja sola y la lupa que la recorre
        flash(F, t, tqu - 0.1, col=(0.85, 1, 1))
        F.save(); camf(F, zoom=lerp(1.25, 1.02, ease((t - tqu) / 0.5)), cx=560, cy=1150)
        grafica(F, 560, 1130, 1.05, t, cl((t - tqu) / 2.2))
        kl = ease((t - tqu - 0.3) / 1.6)
        lupa(F, lerp(300, 780, kl), 1120 - 90 * math.sin(kl * math.pi), 0.95, t, a=cl((t - tqu) / 0.3))
        F.restore()
        chip(F, W / 2, CHIP_Y, "¿CAMINAN MÁS?", 96, col=NAR, k=back((t - tqu) / 0.3))

def esc_D(F, t, lt, e):
    tma = tw(3, "más")
    fondo_rayos(F, t, hx("021412"), hx("0C4A40"), rayos=LIMA, cy=1150)
    if t < tma - 0.1:
        # toma 1: una pulsera gigante con barras de pasos
        F.save(); camf(F, zoom=lerp(1.3, 1.05, ease(lt / 0.5)) + 0.02 * math.sin(t * 3), cx=560, cy=1150)
        k = back((t - ini(3)) / 0.45)
        pulsera(F, 560, 1130, 2.4 * cl(k, 0.02, 1.1), t, rot=-0.1 + 0.05 * math.sin(t * 2))
        F.restore()
        chip(F, W / 2, CHIP_Y, "CUENTAN CADA PASO", 88, col=LIMA, k=back((t - ini(3)) / 0.3))
    else:
        # toma 2: una lluvia de pulseras que cae en filas de borde a borde
        flash(F, t, tma - 0.1)
        F.save(); camf(F, zoom=lerp(1.2, 0.98, ease((t - tma) / 0.6)), cx=540, cy=1150)
        cols = ((LIMA, LIMA2), (NAR, NAR2), (MAG, MAG2), (CIA, hx("1A8A80")))
        for fila in range(4):
            for j in range(5):
                i = fila * 5 + j
                k = back((t - tma - 0.04 * i) / 0.35)
                if k <= 0: continue
                yy = 930 + fila * 150
                pulsera(F, 150 + j * 195 + (fila % 2) * 60, lerp(yy - 500, yy, cl(k)), 0.62, t + i, col=cols[i % 4][0], col2=cols[i % 4][1], rot=0.2 * math.sin(i))
        F.restore()
        chip(F, W / 2, CHIP_Y, "3 MESES DE DATOS", 92, col=NAR, k=back((t - tma) / 0.3))

def esc_E(F, t, lt, e):
    # "Pero aquí viene lo raro:": la cámara gira y aparecen signos de alerta sobre el mapa
    fondo_calles(F, t, top=hx("1A0410"), bot=hx("4A0A2A"), scroll=t * 40, rot=0.3, col_calle=MAG)
    F.save(); camf(F, zoom=lerp(1.35, 1.0, ease(lt / 0.4)), cx=560, cy=1150, rot=0.03 * math.sin(t * 4))
    for i, (x, y, col) in enumerate(((300, 1180, ROJO), (560, 1100, LIMA), (820, 1200, NAR))):
        k = back((t - ini(4) - 0.12 * i) / 0.35)
        numero_grande(F, x, lerp(800, y, cl(k)) + 10 * math.sin(t * 8 + i), "!", 420, col, k)
    F.restore()
    flash(F, t, ini(4), d=0.15)
    chip(F, W / 2, CHIP_Y, "OJO A ESTO", 108, col=ROJO, k=back((t - ini(4)) / 0.3))

def esc_F(F, t, lt, e):
    tca = tw(5, "caminaban"); tex = tw(5, "extra")
    if t < tca - 0.1:
        # toma 1: celular que vibra con muchos puntitos (los que más jugaban)
        fondo_calles(F, t, top=hx("040E10"), bot=hx("103E3A"), scroll=t * 60, rot=-0.1)
        F.save(); camf(F, zoom=lerp(1.3, 1.1, ease(lt / 0.5)), cx=560, cy=1180, rot=0.012 * math.sin(t * 30))
        celular(F, 560, 1180, 0.78, t * 2, k_puntos=1.0, ruta=1.0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "LOS MÁS JUGADORES", 88, col=MAG, k=back((t - ini(5)) / 0.3))
    else:
        # toma 2 (el cambio más fuerte): barras ANTES vs JUGANDO; la segunda salta de golpe
        fondo_rayos(F, t, hx("061A04"), hx("2A5A0A"), rayos=LIMA, cy=1200)
        flash(F, t, tca - 0.1, d=0.22)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tca) / 0.4)), cx=560, cy=1200)
        k1 = ease((t - tca) / 0.4); k2 = back((t - tex + 0.4) / 0.5)
        barra(F, 420, 1440, 220, 280 * k1, CIA, hx("1A8A80"), "ANTES", None)
        barra(F, 740, 1440, 220, max(0, 280 * k1 + 150 * cl(k2, 0, 1.15)), LIMA, LIMA2, "JUGANDO", "≈ +1,500" if k2 > 0.3 else None)
        F.restore()
        chip(F, W / 2, CHIP_Y, "CADA DÍA, 30 DÍAS", 88, col=LIMA, k=back((t - tca) / 0.3))

def esc_G(F, t, lt, e):
    tsi = tw(6, "sin"); tgi = tw(6, "gimnasio")
    if t < tsi - 0.1:
        # toma 1: flecha gigante que sube con +25 %
        fondo_rayos(F, t, hx("021412"), hx("0E5A3A"), rayos=LIMA, cy=1150)
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.4)) + 0.02 * math.sin(t * 3), cx=560, cy=1150)
        flecha_sube(F, 560, lerp(1300, 1080, ease((t - ini(6)) / 0.5)), 1.1, back((t - ini(6)) / 0.4), txt="+25 %")
        F.restore()
        chip(F, W / 2, CHIP_Y, "DE UN DÍA PARA OTRO", 84, col=LIMA, k=back((t - ini(6)) / 0.3))
    else:
        # toma 2: pesa de gimnasio con una tache roja
        fondo_rayos(F, t, hx("1E0612"), hx("5A1230"), rayos=MAG, cy=1150)
        flash(F, t, tsi - 0.1)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tsi) / 0.4)), cx=560, cy=1150, rot=0.015 * math.sin(t * 3))
        pesa(F, 560, 1120, 1.4 * cl(back((t - tsi) / 0.4), 0.02, 1.1), t)
        tache(F, 560, 1120, 260, (t - tgi) / 0.45 if t >= tgi else 0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SOLO JUGANDO", 104, col=MAG, k=back((t - tsi) / 0.3))

def esc_H(F, t, lt, e):
    tun = tw(7, "un"); tci = tw(7, "cifra")
    tme = None
    for w, a, b in voz[7]["pal"]:
        if w.startswith("mes"): tme = a
    if t < tme - 0.4:
        # toma 1: el mapa de calles se llena de huellas (todos los jugadores del país)
        fondo_calles(F, t, top=hx("03100F"), bot=hx("0A2F2C"), scroll=t * 20, rot=-0.25)
        F.save(); camf(F, zoom=lerp(1.3, 0.9, ease(lt / 2.6)), cx=560, cy=1150)
        rr = np.random.default_rng(3)
        n = int(cl((t - ini(7)) / 2.0) * 220)
        for i in range(220):
            x, y = rr.uniform(400, 1000), rr.uniform(900, 1560); ro = rr.uniform(-0.6, 0.6)
            if i < n: huella(F.c, x, y, 1.3, a=0.9, rot=ro, col=(LIMA, NAR, MAG)[i % 3])
        F.restore()
        chip(F, W / 2, CHIP_Y, "≈ 25 MILLONES JUGANDO", 80, col=LIMA, k=back((t - ini(7)) / 0.3))
    else:
        # toma 2: calendario de 1 mes cuyos días se llenan de huellas
        t2 = tme - 0.4
        fondo_rayos(F, t, hx("1A0A02"), hx("5A2A08"), rayos=NAR, cy=1150)
        flash(F, t, t2)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - t2) / 0.4)) + 0.02 * math.sin(t * 2), cx=560, cy=1150)
        calendario(F, 560, 1200, 0.95 * cl(back((t - t2) / 0.4), 0.02, 1.1), t, cl((t - t2) / 1.2))
        F.restore()
        chip(F, W / 2, CHIP_Y, "LO CALCULARON", 96, col=NAR, k=back((t - t2) / 0.3))

def esc_I(F, t, lt, e):
    # "Nadie salió a hacer ejercicio.": tenis que pasean tranquilos con un celular encima, sin ropa de gimnasio
    fondo_calles(F, t, top=hx("06061A"), bot=hx("1E1650"), scroll=t * 140, rot=0.0, col_calle=MAG)
    F.save(); camf(F, zoom=lerp(1.3, 1.05, ease(lt / 0.5)), cx=560, cy=1200)
    par_tenis(F, 640, 1440, 1.25, t, vel=5.0)
    celular(F, 620, 1060, 0.5, t, k_puntos=1.0, ruta=1.0)
    F.restore()
    flash(F, t, ini(8), col=(0.9, 0.85, 1), d=0.18)
    chip(F, W / 2, CHIP_Y, "SOLO QUERÍAN JUGAR", 88, col=MAG, k=back((t - ini(8)) / 0.3))

def gesto_go(t):
    if t < ini(1) or ini(4) <= t < ini(5) or tw(5, "extra") <= t < ini(7): return "wow"
    if tw(2, "quisieron") <= t < ini(3): return "duda"
    return "feliz"
usar_gestos(gesto_go)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("pop", 0.3, 0.1, 520)]
    ev += [("pop", 0.25 + 0.11 * i, 0.04, 900 + 60 * i) for i in range(14)]
    ev += [("ding", 1.75, 0.12, 1568),
           ("whoosh", ini(1), 0.14), ("boom", tw(1, "2016"), 0.16), ("whoosh", tw(1, "juego") - 0.1, 0.16),
           ("pop", tw(1, "pide"), 0.08, 700), ("pop", tw(1, "pide") + 0.15, 0.08, 800), ("pop", tw(1, "calle"), 0.08, 900),
           ("whoosh", ini(2), 0.14), ("whoosh", tw(2, "quisieron") - 0.1, 0.16), ("ding", tw(2, "caminaba"), 0.1, 1318),
           ("whoosh", ini(3), 0.14), ("pop", ini(3) + 0.2, 0.1, 500), ("whoosh", tw(3, "más") - 0.1, 0.16)]
    ev += [("pop", tw(3, "más") + 0.04 * i, 0.04, 600 + 30 * i) for i in range(0, 20, 2)]
    ev += [("buzz", ini(4) + 0.05, 0.1), ("pop", ini(4) + 0.2, 0.1, 400), ("pop", ini(4) + 0.35, 0.1, 450),
           ("whoosh", ini(5), 0.14), ("boom", tw(5, "caminaban") - 0.1, 0.2), ("ding", tw(5, "extra"), 0.16, 1568),
           ("pew", ini(6) + 0.05, 0.14), ("ding", ini(6) + 0.4, 0.12, 1975), ("whoosh", tw(6, "sin") - 0.1, 0.14), ("buzz", tw(6, "gimnasio"), 0.12),
           ("whoosh", ini(7), 0.14), ("ding", tw(7, "cifra"), 0.12, 1318),
           ("whoosh", ini(8), 0.14), ("pop", ini(8) + 0.3, 0.08, 600),
           ("whoosh", ini(9), 0.16), ("boom", tw(9, "144"), 0.16), ("ding", tw(9, "pasos"), 0.12, 1568)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
