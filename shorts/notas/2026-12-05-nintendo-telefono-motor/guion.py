"""Short Pixel Diario 2026-12-05 (noche) — Nintendo te pasaba el nivel por teléfono.
Guion de la cola (shorts/cola/2026-12-05-2-nintendo-ayuda-por-telefono.md). Nada de logos de Nintendo ni de la revista,
ni personajes, ni mapas de juegos reales: teléfono de disco genérico, tele vieja sin marca, cartuchos sin etiqueta,
carpeta verde lisa, mapas inventados a lápiz, monitor genérico con texto verde, silueta sin rostro con audífonos.
Paleta "oficina de los 80 de noche": ciruela oscuro + rojo teléfono + verde carpeta. Música "retro".
Subtítulos propios (regla de calidad 1 y 6 de la guía): 3-6 palabras, 74 px, en el tercio central, sobre caja oscura.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Nintendo te ayudaba a pasar niveles por teléfono, con gente real.", "Nintendo te ayudaba a pasar niveles por teléfono, con gente real.", 1.0),
 ("B", "Antes de internet, si te atorabas en Zelda, no había videos ni guías.", "Antes de internet, si te atorabas en Zelda, no había videos ni guías.", 1.08),
 ("C", "Marcabas un número… y te contestaba un consejero de Nintendo.", "Marcabas un número... y te contestaba un consejero de Nintendo.", 1.06),
 ("D", "Pero no se sabía todos los juegos de memoria. Eran decenas, y no paraban de salir.", "Pero no se sabía todos los juegos de memoria. Eran decenas, y no paraban de salir.", 1.1),
 ("E", "Y eso no es lo más raro. Tenía una carpeta verde enorme junto al teléfono.", "Y eso no es lo más raro. Tenía una carpeta verde enorme junto al teléfono.", 1.06),
 ("F", "¿Qué había adentro? Mapas dibujados a mano, nivel por nivel, para guiarte mientras hablaban.", "¿Qué había adentro? Mapas dibujados a mano, nivel por nivel, para guiarte mientras hablaban.", 1.06),
 ("G", "Años después, esa carpeta se cambió por una computadora.", "Años después, esa carpeta se cambió por una computadora.", 1.08),
 ("H", "Por eso, antes de YouTube, Nintendo te ayudaba a pasar niveles por teléfono.", "Por eso, antes de Yutúb, Nintendo te ayudaba a pasar niveles por teléfono.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, en el tercio central, sobre caja oscura ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 690, 74, 900
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".,?…" and len(_cur) >= 2: _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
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
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(0.92 + 0.08 * k, 0.92 + 0.08 * k); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.03, 0.02, 0.06, 0.82); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.88, 0.29, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "NINTENDO TE AYUDABA POR TELÉFONO"
GANCHO["resalta"] = ["TELÉFONO"]
GANCHO["col"] = hx("FF3B5C")

# ---------- paleta ----------
CIR1, CIR2, CIR3 = hx("12081A"), hx("2A1036"), hx("43195A")
ROJO, ROJO2 = hx("FF3B5C"), hx("B3122F")
VERDE, VERDE2 = hx("3BE37A"), hx("17944A")
AMA = hx("FFE14A")
PAPEL = hx("F4EEDC")
LAPIZ = hx("3A3550")
CART_COLS = [hx("FF3B5C"), hx("3BE37A"), hx("FFE14A"), hx("4FB4FF"), hx("B57BFF"), hx("FF8A2A")]

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    """zoom alrededor de (cx, cy) sin mover ese punto de su lugar en pantalla"""
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

# ---------- fondos ----------
def fondo_oficina(F, t, top=CIR1, mid=CIR2, bot=CIR3, piso=1330, colp=hx("1B0F2B"), lin=ROJO):
    """pared con degradado + piso en perspectiva con cuadrícula (profundidad, llena la mitad de abajo)"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, piso, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, piso + 900); c.fill()
    # luz detrás del protagonista
    F.g.set_source(rgrad(W / 2, piso - 300, 20, 700, [(0, (*lin[:3], 0.14)), (1, (*lin[:3], 0))])); F.g.arc(W / 2, piso - 300, 700, 0, 6.3); F.g.fill()
    # rayas de pared (papel tapiz de oficina)
    for i in range(-2, 16):
        c.set_source_rgba(1, 1, 1, 0.025); c.rectangle(i * 80 + (t * 6) % 80, -200, 30, piso + 200); c.fill()
    c.set_source(lgrad(0, piso, 0, H, [(0, colp), (1, bot)])); c.rectangle(-900, piso, W + 1800, H - piso + 900); c.fill()
    c.set_source_rgba(*lin[:3], 0.28); c.set_line_width(2)
    for i in range(-12, 13):
        c.move_to(W / 2 + i * 30, piso); c.line_to(W / 2 + i * 260, H + 200); c.stroke()
    for j in range(9):
        yy = piso + (H - piso) * ((j + (t * 0.6) % 1) / 9) ** 1.8
        c.move_to(-900, yy); c.line_to(W + 900, yy); c.stroke()

def fondo_liso(F, t, col1, col2, rayos=None):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    if rayos:
        F.g.save(); F.g.translate(W / 2, 1050); F.g.rotate(t * 0.5)
        for i in range(12):
            a = i * 2 * math.pi / 12; F.g.move_to(0, 0); F.g.arc(0, 0, 1400, a, a + 0.16); F.g.close_path()
            F.g.set_source_rgba(*rayos[:3], 0.09); F.g.fill()
        F.g.restore()
    rr = np.random.default_rng(4)
    for i in range(60):   # motas de polvo con luz
        x = (rr.uniform(0, W) + t * 12 * (1 + i % 3)) % W; y = (rr.uniform(0, H) - t * 20) % H
        F.c.set_source_rgba(1, 1, 1, 0.08 + 0.06 * math.sin(t * 2 + i)); F.c.arc(x, y, 2 + i % 3, 0, 6.3); F.c.fill()

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

# ---------- objetos ----------
def telefono(F, x, y, s, t, suena=1.0, a=1.0):
    """teléfono de disco genérico (rojo), tiembla al sonar"""
    if a <= 0.01: return
    sh = suena * 7 * math.sin(t * 55)
    c = F.c
    sombra(F, x, y + 190 * s, 330 * s)
    c.save(); c.translate(x + sh * s, y); c.rotate(suena * 0.02 * math.sin(t * 47)); c.scale(s, s)
    c.push_group()
    # cuerpo
    c.set_source(lgrad(0, -60, 0, 190, [(0, hx("FF6A85")), (0.45, ROJO), (1, ROJO2)]))
    c.move_to(-230, 190); c.curve_to(-230, 40, -170, -60, 0, -60); c.curve_to(170, -60, 230, 40, 230, 190); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(6); c.move_to(-170, 0); c.curve_to(-120, -45, -60, -55, 0, -56); c.stroke()
    # disco
    c.set_source_rgba(0.95, 0.93, 0.9, 1); c.arc(0, 80, 105, 0, 6.3); c.fill()
    rot = -0.6 * suena * max(0, math.sin(t * 3))
    for i in range(10):
        an = rot - 2.2 + i * 0.47
        c.set_source_rgba(0.15, 0.1, 0.18, 1); c.arc(72 * math.cos(an), 80 + 72 * math.sin(an), 17, 0, 6.3); c.fill()
    c.set_source_rgba(*ROJO2[:3], 1); c.arc(0, 80, 34, 0, 6.3); c.fill()
    # auricular (se levanta un poco al sonar)
    lev = 14 * suena * abs(math.sin(t * 28))
    c.save(); c.translate(0, -lev)
    c.set_source(lgrad(0, -150, 0, -60, [(0, hx("FF7A92")), (1, ROJO2)]))
    rrect(c, -250, -140, 500, 62, 31); c.fill()
    for xx in (-215, 215):
        c.arc(xx, -95, 62, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3); rrect(c, -200, -134, 400, 12, 6); c.fill()
    c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    # cable rizado que se mueve
    c.save(); c.set_source_rgba(*ROJO2[:3], a); c.set_line_width(9 * s)
    x0, y0 = x + 230 * s, y + 150 * s
    for i in range(40):
        u = i / 40; xx = x0 + 230 * s * u; yy = y0 + 60 * s * math.sin(u * 3) + 18 * s * math.sin(u * 60 + t * 6)
        (c.move_to if i == 0 else c.line_to)(xx, yy)
    c.stroke(); c.restore()

def ondas_ring(F, x, y, t, k=1.0, col=AMA):
    if k <= 0.01: return
    for i in range(3):
        p = ((t * 1.6 + i / 3) % 1)
        r = 260 + 260 * p
        for lado in (-1, 1):
            F.g.set_source_rgba(*col[:3], 0.8 * (1 - p) * k); F.g.set_line_width(14)
            F.g.arc(x, y, r, (-0.5 if lado > 0 else math.pi - 0.5) + 0.0, (0.5 if lado > 0 else math.pi + 0.5)); F.g.stroke()

def tele(F, x, y, s, t, a=1.0, atorado=True):
    """tele vieja genérica con un laberinto inventado y un muñequito de cuadritos atorado"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 300 * s, 420 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -280, 0, 280, [(0, hx("5A4A6E")), (1, hx("2C2238"))])); rrect(c, -380, -280, 760, 560, 50); c.fill()
    c.set_source_rgba(0.06, 0.05, 0.1, 1); rrect(c, -330, -235, 520, 470, 70); c.fill()
    # pantalla
    c.set_source(rgrad(-70, 0, 20, 300, [(0, hx("1D4A7A")), (1, hx("0A1830"))])); rrect(c, -315, -220, 490, 440, 64); c.fill()
    c.save(); rrect(c, -315, -220, 490, 440, 64); c.clip()
    cs = 44
    muro = ["11111111111", "10001000001", "10101011101", "10100010001", "10111110101", "10000000101", "11111111111"]
    for j, fila in enumerate(muro):
        for i, ch in enumerate(fila):
            if ch == "1":
                c.set_source_rgba(*VERDE[:3], 0.85); c.rectangle(-300 + i * cs, -170 + j * cs, cs - 4, cs - 4); c.fill()
    if atorado:   # muñequito de cuadritos que choca contra la pared
        bx = -300 + 3 * cs + 6 * math.sin(t * 9) ** 2 * 3; by = -170 + 5 * cs
        c.set_source_rgba(*AMA[:3], 1); c.rectangle(bx + 4, by + 4, cs - 12, cs - 12); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.rectangle(bx + 12, by + 12, 6, 6); c.fill(); c.rectangle(bx + 24, by + 12, 6, 6); c.fill()
    for i in range(0, 440, 6):   # líneas de barrido
        c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(-315, -220 + i, 490, 2); c.fill()
    c.restore()
    # perillas
    for j, yy in enumerate((-130, 0)):
        c.set_source_rgba(0.75, 0.72, 0.8, 1); c.arc(270, yy, 38, 0, 6.3); c.fill()
        c.save(); c.translate(270, yy); c.rotate(t * 0.5 + j); c.set_source_rgba(0.2, 0.18, 0.25, 1); c.rectangle(-4, -34, 8, 30); c.fill(); c.restore()
    for k in range(5): c.set_source_rgba(0.15, 0.12, 0.2, 1); c.rectangle(225, 90 + k * 22, 90, 9); c.fill()
    # patas y antena
    c.set_source_rgba(0.2, 0.16, 0.26, 1); c.rectangle(-300, 280, 30, 50); c.fill(); c.rectangle(270, 280, 30, 50); c.fill()
    c.set_line_width(8); c.move_to(0, -280); c.line_to(-140, -440 + 10 * math.sin(t * 2)); c.stroke(); c.move_to(0, -280); c.line_to(130, -450); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def libro(F, x, y, s, rot=0.0, col=hx("4FB4FF"), a=1.0):
    """guía genérica: libro sin título"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(*PAPEL[:3], 1); rrect(c, -150, -200, 310, 400, 18); c.fill()
    c.set_source(lgrad(-160, 0, 160, 0, [(0, col), (1, tuple(v * 0.7 for v in col[:3]) + (1,))])); rrect(c, -160, -200, 300, 400, 18); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(-160, -200, 30, 400); c.fill()
    c.set_source_rgba(1, 1, 1, 0.85)
    for j in range(3): rrect(c, -90, -120 + j * 50, 180 - j * 40, 20, 10); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def tachar(F, x, y, w, h, p, grosor=22):
    if p <= 0: return
    c = F.c; c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(grosor); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - w / 2, y - h / 2); c.line_to(x - w / 2 + w * min(1, p * 2), y - h / 2 + h * min(1, p * 2)); c.stroke()
    if p > 0.5:
        q = (p - 0.5) * 2; c.move_to(x + w / 2, y - h / 2); c.line_to(x + w / 2 - w * q, y - h / 2 + h * q); c.stroke()

def disco_grande(F, x, y, r, t, giro=0.0):
    """disco de teléfono en primer plano, de borde a borde"""
    c = F.c
    c.set_source(rgrad(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.1, [(0, hx("FF7A92")), (0.7, ROJO), (1, ROJO2)])); c.arc(x, y, r * 1.15, 0, 6.3); c.fill()
    c.set_source_rgba(0.96, 0.94, 0.9, 1); c.arc(x, y, r, 0, 6.3); c.fill()
    for i in range(10):
        an = giro - 2.3 + i * 0.47
        hx_, hy_ = x + r * 0.7 * math.cos(an), y + r * 0.7 * math.sin(an)
        c.set_source_rgba(0.14, 0.09, 0.18, 1); c.arc(hx_, hy_, r * 0.16, 0, 6.3); c.fill()
        num = str((i + 1) % 10)
        texto(c, num, x + r * 0.7 * math.cos(-2.3 + i * 0.47), y + r * 0.7 * math.sin(-2.3 + i * 0.47), int(r * 0.13), (1, 1, 1, 0.0))
    c.set_source_rgba(*ROJO2[:3], 1); c.arc(x, y, r * 0.3, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(x, y, r * 0.22, 0, 6.3); c.fill()
    for j in range(3): c.set_source_rgba(*LAPIZ[:3], 1); c.rectangle(x - r * 0.14, y - r * 0.08 + j * r * 0.07, r * 0.28, r * 0.03); c.fill()
    # tope metálico
    c.set_source_rgba(0.8, 0.8, 0.85, 1); c.save(); c.translate(x, y); c.rotate(0.75); c.rectangle(r * 0.78, -r * 0.05, r * 0.3, r * 0.1); c.fill(); c.restore()

def escritorio(F, t, y=1240, col=hx("2C6E78")):
    """cubierta de escritorio de borde a borde (llena la parte de abajo)"""
    c = F.c
    c.set_source(lgrad(0, y, 0, H, [(0, col), (1, hx("0E2A33"))])); c.rectangle(-900, y, W + 1800, H - y + 900); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(-900, y, W + 1800, 8); c.fill()
    for i in range(14):
        c.set_source_rgba(0, 0, 0, 0.08); c.rectangle(-900, y + 40 + i * 50, W + 1800, 3); c.fill()

def audifonos(F, x, y, s, t, a=1.0):
    """silueta sin rostro con audífonos de diadema y micrófono"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 6 * math.sin(t * 2)); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -200, 0, 320, [(0, hx("6A4C8C")), (1, hx("3A2656"))]))
    c.arc(0, -60, 150, 0, 6.3); c.fill()
    c.move_to(-260, 340); c.curve_to(-250, 130, -150, 90, 0, 90); c.curve_to(150, 90, 250, 130, 260, 340); c.close_path(); c.fill()
    c.set_source_rgba(0.08, 0.06, 0.1, 1); c.set_line_width(26); c.arc(0, -60, 175, math.pi * 1.05, math.pi * 1.95); c.stroke()
    for xx in (-170, 170):
        c.set_source(lgrad(xx - 40, -110, xx + 40, 10, [(0, hx("2A2A3A")), (1, hx("101018"))])); rrect(c, xx - 42, -120, 84, 130, 34); c.fill()
        c.set_source_rgba(*VERDE[:3], 1); rrect(c, xx - 30, -100, 60, 90, 26); c.fill()
    c.set_source_rgba(0.08, 0.06, 0.1, 1); c.set_line_width(12); c.move_to(-170, -10); c.curve_to(-150, 70, -80, 90, -30, 70); c.stroke()
    c.set_source_rgba(*ROJO[:3], 1); c.arc(-26, 68, 22, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def cartucho(F, x, y, s, col, rot=0.0, a=1.0):
    """cartucho genérico sin etiqueta"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -140, 0, 140, [(0, hx("A8A4B4")), (1, hx("6C6878"))]))
    c.move_to(-120, -140); c.line_to(120, -140); c.line_to(120, 140); c.line_to(-120, 140); c.close_path(); c.fill()
    c.set_source(lgrad(0, -110, 0, 70, [(0, col), (1, tuple(v * 0.75 for v in col[:3]) + (1,))])); rrect(c, -95, -110, 190, 170, 12); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, -80, -100, 160, 18, 9); c.fill()
    c.set_source_rgba(0.35, 0.33, 0.42, 1)
    for i in range(6): c.rectangle(-90 + i * 34, 90, 20, 40); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def interrogacion(F, x, y, s, t, k=1.0, col=AMA):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 12 * math.sin(t * 3 + x)); c.scale(s * k, s * k)
    texto(c, "?", 2, 6, 200, (0, 0, 0, 0.6)); texto(c, "?", 0, 0, 200, col)
    c.restore()

def carpeta(F, x, y, s, t, abre=0.0, a=1.0, brillo=0.0):
    """carpeta de argollas verde, lisa (sin marca)"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 260 * s, 380 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    if brillo > 0:
        F.g.set_source(rgrad(x, y, 50 * s, 520 * s, [(0, (*VERDE[:3], 0.45 * brillo)), (1, (*VERDE[:3], 0))])); F.g.arc(x, y, 520 * s, 0, 6.3); F.g.fill()
    # hojas asomando
    c.set_source_rgba(*PAPEL[:3], 1)
    for i in range(4): rrect(c, -250 + i * 4, -238 + i * 3, 520, 476, 10); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12)
    for i in range(10): c.rectangle(-240, -200 + i * 44, 500, 2); c.fill()
    # tapa (se abre girando hacia la izquierda)
    w = 540 * (1 - abre)
    if w > 4:
        c.set_source(lgrad(-270, -260, 270, 260, [(0, hx("5CF098")), (0.5, VERDE), (1, VERDE2)])); rrect(c, -270 + (540 - w) * 0, -260, w, 520, 22); c.fill()
        c.set_source_rgba(1, 1, 1, 0.3); rrect(c, -250, -246, max(4, w - 40), 14, 7); c.fill()
        c.set_source_rgba(0, 0, 0, 0.2); c.rectangle(-270, -260, 44, 520); c.fill()
        c.set_source_rgba(1, 1, 1, 0.55); rrect(c, -270 + w * 0.3, -60, w * 0.5, 120, 14); c.fill()
    # argollas
    for yy in (-150, 0, 150):
        c.set_source_rgba(0.85, 0.85, 0.9, 1); c.set_line_width(12); c.arc(-250, yy, 26, -1.6, 1.6); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def mapa(F, x, y, s, t, traza=0.0, variante=0, a=1.0):
    """hoja de papel con un mapa inventado a lápiz: cuartos, flechas, una X y la ruta punteada"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 330 * s, 400 * s, 0.35)
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 0.8) + (0.04 if variante else -0.03)); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(*PAPEL[:3], 1); rrect(c, -330, -330, 660, 660, 12); c.fill()
    c.set_source_rgba(0.55, 0.7, 0.9, 0.35); c.set_line_width(2)
    for i in range(1, 16): c.move_to(-330, -330 + i * 41); c.line_to(330, -330 + i * 41); c.stroke()
    c.set_source_rgba(0.9, 0.3, 0.35, 0.5); c.move_to(-270, -330); c.line_to(-270, 330); c.stroke()
    rr = np.random.default_rng(7 + variante * 13)
    cuartos = [(-230, -270, 160, 130), (-30, -270, 220, 110), (-230, -90, 120, 170), (-60, -110, 200, 160), (170, -110, 120, 260), (-230, 120, 260, 150), (60, 100, 90, 160)]
    if variante: cuartos = [(-240, -260, 220, 100), (20, -280, 200, 170), (-240, -110, 140, 240), (-60, -60, 150, 120), (130, -70, 170, 150), (-50, 120, 330, 150), (-240, 170, 150, 110)]
    c.set_source_rgba(*LAPIZ[:3], 0.9); c.set_line_width(5)
    for (cx_, cy_, w_, h_) in cuartos:
        j = rr.uniform(-4, 4, 4)
        c.move_to(cx_ + j[0], cy_); c.line_to(cx_ + w_, cy_ + j[1]); c.line_to(cx_ + w_ + j[2], cy_ + h_); c.line_to(cx_, cy_ + h_ + j[3]); c.close_path(); c.stroke()
    # ruta punteada que se traza sola
    ruta = [(-150, 260), (-150, 180), (-170, 0), (-150, -200), (40, -220), (100, -30), (230, 40), (230, 160)]
    if variante: ruta = [(-170, 240), (-170, 50), (0, 0), (60, -200), (200, -200), (220, 0), (100, 200), (180, 200)]
    tot = len(ruta) - 1; L = traza * tot
    c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(9); c.set_dash([18, 14])
    c.move_to(*ruta[0])
    for i in range(1, len(ruta)):
        if L <= 0: break
        f = min(1, L); x0_, y0_ = ruta[i - 1]; x1_, y1_ = ruta[i]
        c.line_to(lerp(x0_, x1_, f), lerp(y0_, y1_, f)); L -= 1
    c.stroke(); c.set_dash([])
    # flechas y la X de la meta
    c.set_source_rgba(*LAPIZ[:3], 0.9); c.set_line_width(5)
    for (ax, ay, an) in ((-60, -150, 0.0), (120, 40, 1.4)):
        c.save(); c.translate(ax, ay); c.rotate(an); c.move_to(-30, 0); c.line_to(30, 0); c.line_to(16, -12); c.move_to(30, 0); c.line_to(16, 12); c.stroke(); c.restore()
    if traza > 0.95:
        ex, ey = ruta[-1]; kx = back((traza - 0.95) / 0.05)
        c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ex - 34 * kx, ey - 34 * kx); c.line_to(ex + 34 * kx, ey + 34 * kx); c.move_to(ex + 34 * kx, ey - 34 * kx); c.line_to(ex - 34 * kx, ey + 34 * kx); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def lapiz(F, x, y, s, rot=0.6):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*AMA[:3], 1); c.rectangle(-200, -18, 340, 36); c.fill()
    c.set_source_rgba(0.95, 0.8, 0.6, 1); c.move_to(140, -18); c.line_to(200, 0); c.line_to(140, 18); c.fill()
    c.set_source_rgba(*LAPIZ[:3], 1); c.move_to(182, -6); c.line_to(200, 0); c.line_to(182, 6); c.fill()
    c.set_source_rgba(1, 0.5, 0.6, 1); c.rectangle(-240, -18, 40, 36); c.fill()
    c.restore()

def monitor(F, x, y, s, t, a=1.0, lineas=1.0):
    """monitor genérico de los 90 con texto verde que corre"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 330 * s, 400 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -300, 0, 300, [(0, hx("D8D2C2")), (1, hx("9C9584"))])); rrect(c, -360, -300, 720, 560, 40); c.fill()
    c.set_source_rgba(0.04, 0.06, 0.04, 1); rrect(c, -310, -255, 620, 440, 30); c.fill()
    c.save(); rrect(c, -310, -255, 620, 440, 30); c.clip()
    n = int(11 * lineas)
    rr = np.random.default_rng(2)
    off = (t * 60) % 36
    for j in range(n):
        w = rr.uniform(120, 520)
        c.set_source_rgba(*VERDE[:3], 0.9); c.rectangle(-280, -230 + j * 36 - off + 36, w, 14); c.fill()
    if math.sin(t * 8) > 0: c.set_source_rgba(*VERDE[:3], 1); c.rectangle(-280, 150, 26, 20); c.fill()
    F.g.set_source_rgba(*VERDE[:3], 0.12); F.g.save(); F.g.translate(x, y); F.g.scale(s, s); rrect(F.g, -310, -255, 620, 440, 30); F.g.fill(); F.g.restore()
    c.restore()
    c.set_source_rgba(0.55, 0.52, 0.45, 1); c.rectangle(-120, 260, 240, 50); c.fill(); rrect(c, -220, 300, 440, 40, 12); c.fill()
    c.set_source_rgba(*VERDE[:3], 1); c.arc(300, 220, 10, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: teléfono grande abajo, ya sonando desde el fotograma 0
    z = lerp(1.2, 1.0, ease(lt / 0.9)) + 0.01 * math.sin(t * 2.2)
    cy = 1260
    if not final and t >= 1.7:   # golpe de cámara al disco antes del s 2 (algo grande cambia pronto)
        z = lerp(1.0, 1.55, ease((t - 1.7) / 0.08)) + 0.01 * math.sin(t * 2.2); cy = lerp(1260, 1330, ease((t - 1.7) / 0.08))
    fondo_oficina(F, t, lin=AMA if (not final and t >= 1.7) else ROJO)
    F.save(); camf(F, zoom=z, cx=620, cy=cy)
    ondas_ring(F, 620, 1200, t, 1.0)
    telefono(F, 620, 1200, 1.2, t, suena=1.0)
    F.restore()
    if not final:
        chipb(F, 1600, "RIIIING", 64, col=AMA, k=back((t - 0.4) / 0.3))
    else:
        if t < tw(7, "Nintendo"):
            chip(F, W / 2, 450, "ANTES DE YOUTUBE…", 78, col=AMA, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 450, "AYUDA POR TELÉFONO", 84, col=ROJO, k=back((t - tw(7, "Nintendo")) / 0.3))
            destellos(F, W / 2, 450, t, n=10, rad=330, k=back((t - tw(7, "Nintendo")) / 0.4), col=AMA)
        chipb(F, 1600, "RIIIING", 64, col=AMA, k=back((t - ini(7)) / 0.3))

def esc_B(F, t, lt, e):
    tin = tw(1, "internet"); tze = tw(1, "Zelda"); tvi = tw(1, "videos"); tgu = tw(1, "guías")
    c = F.c
    if t < tvi - 0.1:
        # toma 1: sala azul, tele con el muñequito atorado
        fondo_oficina(F, t, top=hx("0A1630"), mid=hx("15285A"), bot=hx("1E3A7A"), colp=hx("10204A"), lin=hx("4FB4FF"))
        zb = lerp(1.0, 1.12, eio(lt / 2.6)) if t < tze else lerp(1.12, 1.7, ease((t - tze) / 0.08))
        F.save(); camf(F, zoom=zb, cx=520 if t >= tze else 600, cy=1040)
        tele(F, 600, 1020, 0.95, t, a=back(lt / 0.4))
        F.restore()
        chip(F, W / 2, 450, "SIN INTERNET", 92, col=hx("4FB4FF"), k=back((t - tin) / 0.3))
        if t >= tze - 0.05:
            chipb(F, 1290, "ATORADO", 60, col=AMA, k=back((t - tze) / 0.3))
            interrogacion(F, 880, 1220, 0.8, t, k=back((t - tze) / 0.3))
    else:
        # toma 2: fondo magenta, libro-guía y tele tachados
        fondo_liso(F, t, hx("2A0A26"), hx("5A1450"), rayos=ROJO)
        p1 = (t - tvi + 0.1) / 0.5
        tele(F, 330 + 0 * t, 1030, 0.55, t, a=1.0, atorado=False)
        tachar(F, 330, 1030, 380, 330, ease((t - tvi) / 0.45))
        libro(F, 780, 1040, 0.85, rot=0.1 * math.sin(t * 1.5), a=back((t - tgu + 0.3) / 0.35) if t >= tgu - 0.3 else 0.0)
        if t >= tgu - 0.3: tachar(F, 780, 1040, 300, 380, ease((t - tgu) / 0.45))
        chip(F, W / 2, 450, "SIN VIDEOS NI GUÍAS", 74, col=ROJO, k=back(p1))

def esc_C(F, t, lt, e):
    tnu = tw(2, "número"); tco = tw(2, "contestaba"); tcn = tw(2, "consejero"); tni = tw(2, "Nintendo")
    c = F.c
    if t < tco - 0.1:
        # toma 1: disco gigante girando de borde a borde
        fondo_liso(F, t, hx("1A0610"), hx("3A0A1E"))
        g = -1.6 * eio((t - tnu + 0.2) / 1.1) + 0.06 * math.sin(t * 6)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.8)), cx=600, cy=1040)
        disco_grande(F, 600, 1040, 330, t, giro=g)
        F.restore()
        chip(F, W / 2, 450, "MARCABAS…", 96, col=AMA, k=back((t - ini(2)) / 0.3))
    else:
        # toma 2: escritorio con el consejero de audífonos (silueta sin rostro)
        fondo_oficina(F, t, top=hx("0C1A1E"), mid=hx("12343C"), bot=hx("0E2A33"), colp=hx("0E2A33"), lin=VERDE)
        escritorio(F, t, y=1250)
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease((t - tco) / 0.6)), cx=600, cy=1100)
        audifonos(F, 620, 1010, 0.95, t, a=back((t - tco + 0.1) / 0.4))
        telefono(F, 860, 1270, 0.5, t, suena=0.0)
        F.restore()
        chip(F, W / 2, 450, "¡HOLA! ¿EN QUÉ NIVEL VAS?", 64, col=VERDE, k=back((t - tco) / 0.3))
        if t >= tcn: chipb(F, 1640, "UN CONSEJERO", 56, col=AMA, k=back((t - tcn) / 0.3))

def esc_D(F, t, lt, e):
    tme = tw(3, "memoria"); tde = tw(3, "decenas"); tpa = tw(3, "paraban")
    c = F.c
    if t < tpa - 0.1:
        # toma 1: cartuchos que caen y se apilan; en "decenas" la cámara se aleja
        fondo_oficina(F, t, top=hx("101030"), mid=hx("20205A"), bot=hx("2A2A70"), colp=hx("181848"), lin=AMA)
        z = lerp(1.15, 1.0, ease(lt / 0.6)) if t < tde else lerp(1.0, 0.78, ease((t - tde) / 0.6))
        F.save(); camf(F, zoom=z, cx=560, cy=1100)
        n = int((t - ini(3)) / 0.18) + 1
        for i in range(min(n, 18)):
            col_ = i % 6; fila = i // 6
            t0 = ini(3) + i * 0.18; p = ease((t - t0) / 0.35)
            x = 230 + col_ * 125; yf = 1230 - fila * 150
            cartucho(F, x, lerp(250, yf, p), 0.5, CART_COLS[i % 6], rot=(1 - p) * 0.6 * (1 if i % 2 else -1))
        F.restore()
        if t < tde - 0.1:
            chip(F, W / 2, 450, "¿TODOS DE MEMORIA?", 76, col=AMA, k=back((t - ini(3)) / 0.3))
        else:
            chip(F, W / 2, 450, "DECENAS", 112, col=ROJO, k=back((t - tde) / 0.3))
    else:
        # toma 2: lluvia de cartuchos sobre fondo amarillo oscuro, signos de interrogación
        fondo_liso(F, t, hx("2A1E02"), hx("5A3E06"), rayos=AMA)
        rr = np.random.default_rng(9)
        for i in range(26):
            x = rr.uniform(80, 1000); sp = rr.uniform(500, 900); y0 = rr.uniform(-600, 300)
            y = y0 + (t - tpa + 0.1) * sp
            if y > 1900: continue
            cartucho(F, x, y, rr.uniform(0.3, 0.5), CART_COLS[i % 6], rot=rr.uniform(-1, 1) + t * rr.uniform(-1, 1))
        chip(F, W / 2, 450, "Y NO PARABAN DE SALIR", 72, col=AMA, k=back((t - tpa + 0.1) / 0.3))
        audifonos(F, 760, 1260, 0.5, t)
        interrogacion(F, 620, 1060, 0.7, t, k=back((t - tpa) / 0.3))
        interrogacion(F, 900, 1010, 0.6, t + 1, k=back((t - tpa - 0.2) / 0.3), col=ROJO)

def esc_E(F, t, lt, e):
    tra = tw(4, "raro"); tca = tw(4, "carpeta"); ten = tw(4, "enorme"); tte = tw(4, "teléfono")
    c = F.c
    if t < tca - 0.15:
        # toma 1: destello y franjas rápidas (suspenso)
        fondo_liso(F, t, hx("10061C"), hx("2A0E44"), rayos=VERDE)
        for i in range(24):
            y = 900 + (i * 61) % 900; x = (i * 113 + t * 1900) % (W + 500) - 250
            F.g.set_source_rgba(*VERDE[:3], 0.5); F.g.rectangle(x, y, 200, 6); F.g.fill()
        chip(F, W / 2, 450, "Y AÚN HAY MÁS", 96, col=VERDE, k=back((t - ini(4)) / 0.3))
        interrogacion(F, W / 2, 1150, 1.6, t, k=back((t - tra) / 0.35), col=VERDE)
    else:
        # toma 2: la carpeta verde gigante cae al escritorio, junto al teléfono
        fondo_oficina(F, t, top=hx("0A1A12"), mid=hx("12382A"), bot=hx("0E2A20"), colp=hx("0E2A20"), lin=VERDE)
        escritorio(F, t, y=1300, col=hx("1F5A46"))
        p = (t - tca + 0.15)
        caida = ease(p / 0.35)
        rebote = 30 * math.sin(min(p, 0.9) * 14) * math.exp(-p * 6) if p > 0.35 else 0
        sh = 0.012 * math.sin(t * 70) * max(0, 1 - (p - 0.35) * 3) if p > 0.35 else 0
        F.save(); camf(F, zoom=lerp(1.0, 1.06, eio(p / 3)), cx=560, cy=1080, rot=sh)
        telefono(F, 870, 1290, 0.42, t, suena=0.0)
        carpeta(F, 520, lerp(-300, 1040, caida) - abs(rebote), 1.0 * (1 + 0.15 * (t < ten) * 0), t, brillo=ease((t - ten) / 0.4))
        if p > 0.35:   # polvo
            q = min(1, (p - 0.35) / 0.8); rr = np.random.default_rng(3)
            for i in range(26):
                ang = rr.uniform(math.pi, 2 * math.pi); d = q * rr.uniform(120, 420)
                c.set_source_rgba(0.9, 0.95, 0.9, 0.5 * (1 - q)); c.arc(520 + math.cos(ang) * d * 1.4, 1300 + math.sin(ang) * d * 0.25, 20 + 40 * q, 0, 6.3); c.fill()
        F.restore()
        chip(F, W / 2, 450, "LA CARPETA VERDE", 84, col=VERDE, k=back((t - tca) / 0.3))
        if t >= tte - 0.1: chipb(F, 1660, "JUNTO AL TELÉFONO", 52, col=ROJO, k=back((t - tte) / 0.3))

def esc_F(F, t, lt, e):
    tqu = tw(5, "adentro"); tma = tw(5, "Mapas"); tdi = tw(5, "dibujados"); tni = tw(5, "nivel"); tgu = tw(5, "guiarte"); tha = tw(5, "hablaban")
    c = F.c
    if t < tma - 0.1:
        # toma 1: carpeta cerrada que tiembla y brilla
        fondo_liso(F, t, hx("06140C"), hx("0E3A22"), rayos=VERDE)
        sh = 6 * math.sin(t * 30)
        F.save(); camf(F, zoom=lerp(1.0, 1.15, eio(lt / 1.6)), cx=540, cy=1060)
        carpeta(F, 540 + sh, 1060, 1.05, t, brillo=0.6 + 0.4 * math.sin(t * 6))
        F.restore()
        chip(F, W / 2, 450, "¿QUÉ HABÍA ADENTRO?", 76, col=AMA, k=back((t - ini(5)) / 0.3))
    elif t < tni - 0.1:
        # toma 2: la carpeta se abre y sale el mapa a lápiz que se traza solo
        fondo_oficina(F, t, top=hx("1A1206"), mid=hx("3A2A10"), bot=hx("2A1E0C"), colp=hx("2A1E0C"), lin=AMA)
        p = ease((t - tma + 0.1) / 0.4)
        F.save(); camf(F, zoom=lerp(0.9, 1.05, eio((t - tma) / 2)), cx=540, cy=1060)
        mapa(F, 540, lerp(1500, 1050, p), 1.05, t, traza=eio((t - tdi) / 1.6))
        lapiz(F, 860, 1300, 0.7, rot=-0.7 + 0.05 * math.sin(t * 5))
        F.restore()
        chip(F, W / 2, 450, "MAPAS HECHOS A MANO", 74, col=AMA, k=back((t - tma) / 0.3))
    elif t < tgu - 0.1:
        # toma 3: otra hoja, otro nivel (paleta cambia a azul papel)
        fondo_oficina(F, t, top=hx("0A1430"), mid=hx("1A2A60"), bot=hx("102050"), colp=hx("102050"), lin=hx("4FB4FF"))
        p = back((t - tni + 0.1) / 0.4)
        mapa(F, 380, 1080, 0.62, t, traza=1.0, a=0.7)
        F.save(); camf(F, zoom=1.0, cx=540, cy=1060)
        mapa(F, lerp(1300, 640, min(1, p)), 1060, 0.85, t, traza=eio((t - tni) / 1.0), variante=1)
        F.restore()
        chip(F, W / 2, 450, "NIVEL POR NIVEL", 90, col=hx("4FB4FF"), k=back((t - tni) / 0.3))
    else:
        # toma 4: el cable del teléfono une el mapa con la tele del inicio
        fondo_oficina(F, t, top=hx("1A0820"), mid=hx("3A1050"), bot=hx("2A0E3E"), colp=hx("2A0E3E"), lin=ROJO)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease((t - tgu) / 0.6)), cx=560, cy=1080)
        mapa(F, 330, 1060, 0.5, t, traza=1.0, variante=1)
        tele(F, 820, 1020, 0.5, t, atorado=False)
        # cable rizado que se dibuja de la hoja a la tele
        p = ease((t - tgu + 0.1) / 0.6)
        c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(10)
        for i in range(int(60 * p) + 1):
            u = i / 60; xx = lerp(500, 640, u); yy = 1060 - 160 * math.sin(u * math.pi) + 16 * math.sin(u * 50 + t * 6)
            (c.move_to if i == 0 else c.line_to)(xx, yy)
        c.stroke()
        telefono(F, 570, 1300, 0.38, t, suena=0.5)
        F.restore()
        chip(F, W / 2, 450, "TE GUIABA EN VIVO", 84, col=ROJO, k=back((t - tgu) / 0.3))

def esc_G(F, t, lt, e):
    tdes = tw(6, "después"); tca = tw(6, "carpeta"); tco = tw(6, "computadora")
    c = F.c
    if t < tco - 0.15:
        # toma 1: calendario de hojas que vuelan (pasan los años) + carpeta
        fondo_liso(F, t, hx("061410"), hx("0E3226"))
        rr = np.random.default_rng(12)
        for i in range(16):
            x = rr.uniform(100, 980); y = (rr.uniform(0, 1900) - (t - ini(6)) * 900 * rr.uniform(0.6, 1.2)) % 2100 - 100
            c.save(); c.translate(x, y); c.rotate(t * rr.uniform(-2, 2))
            c.set_source_rgba(*PAPEL[:3], 0.85); c.rectangle(-60, -45, 120, 90); c.fill()
            c.set_source_rgba(*ROJO[:3], 0.9); c.rectangle(-60, -45, 120, 22); c.fill(); c.restore()
        carpeta(F, 540, 1080, 0.85 * (1 - 0.3 * eio((t - tca) / 0.8)), t, brillo=0.3)
        chip(F, W / 2, 450, "AÑOS DESPUÉS…", 92, col=VERDE, k=back((t - ini(6)) / 0.3))
    else:
        # toma 2: pantalla verde de computadora
        fondo_oficina(F, t, top=hx("020A04"), mid=hx("06200E"), bot=hx("0A2A12"), colp=hx("06200E"), lin=VERDE)
        p = back((t - tco + 0.15) / 0.45)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease((t - tco) / 0.7)), cx=560, cy=1060)
        monitor(F, 560, 1040, 0.95 * min(1.05, p), t, lineas=min(1, (t - tco) / 1.2))
        F.restore()
        chip(F, W / 2, 450, "ADIÓS, CARPETA", 92, col=VERDE, k=back((t - tco) / 0.3))

def gesto_tel(t):
    if t < ini(1) or tw(4, "carpeta") <= t < ini(5) or tw(5, "Mapas") <= t < tw(5, "nivel"): return "wow"
    if ini(3) <= t < ini(4) or ini(5) <= t < tw(5, "Mapas") or ini(1) <= t < tw(1, "videos"): return "duda"
    return "feliz"
usar_gestos(gesto_tel)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ring = [("ding", 0.05 + i * 0.16, 0.1, 1760 if i % 2 else 1568) for i in range(12)]
    ev = [("boom", 0.02, 0.16)] + ring
    ev += [("pop", tw(1, "internet"), 0.12, 700), ("buzz", tw(1, "Zelda"), 0.1), ("whoosh", tw(1, "videos") - 0.1, 0.16), ("buzz", tw(1, "videos") + 0.2, 0.12), ("buzz", tw(1, "guías") + 0.1, 0.12),
           ("whoosh", ini(2), 0.12), ("pop", tw(2, "número"), 0.1, 600), ("pop", tw(2, "número") + 0.25, 0.1, 650), ("ding", tw(2, "contestaba"), 0.18, 1318), ("pop", tw(2, "consejero"), 0.12, 900),
           ("pop", ini(3) + 0.2, 0.08, 500), ("pop", ini(3) + 0.6, 0.08, 560), ("pop", ini(3) + 1.0, 0.08, 620), ("boom", tw(3, "decenas"), 0.2), ("whoosh", tw(3, "paraban") - 0.1, 0.18),
           ("whoosh", tw(4, "raro"), 0.16), ("boom", tw(4, "carpeta") + 0.2, 0.3), ("ding", tw(4, "enorme"), 0.16, 1046),
           ("pop", tw(5, "adentro"), 0.12, 800), ("whoosh", tw(5, "Mapas") - 0.1, 0.18), ("ding", tw(5, "Mapas"), 0.18, 1568), ("whoosh", tw(5, "nivel") - 0.1, 0.16), ("ding", tw(5, "guiarte"), 0.16, 1318),
           ("whoosh", ini(6), 0.16), ("boom", tw(6, "computadora"), 0.22), ("ding", tw(6, "computadora") + 0.1, 0.18, 1975),
           ("whoosh", ini(7), 0.16), ("ding", tw(7, "Nintendo"), 0.18, 1568)]
    ev += [("ding", tw(7, "Nintendo") + 0.2 + i * 0.16, 0.08, 1760 if i % 2 else 1568) for i in range(6)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
