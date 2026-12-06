"""Short Pixel Diario 2026-12-06 (mañana) — Pokémon tiene otro número 1 escondido.
Guion de la cola (shorts/cola/2026-12-06-1-pokemon-otro-numero-uno.md). Nada de Pokémon dibujados, Poké Ball,
Pokédex con su diseño ni logos: tarjetas con números, siluetas de huevo, un rayo genérico, libreta de espiral lisa
y un cartucho genérico sin etiqueta.
Paleta "laboratorio de noche": azul tinta + dorado + cian. Música "misterio".
Subtítulos propios (reglas de calidad 1 y 6): 3-6 palabras, 76 px, en el tercio central, sobre caja oscura.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon tiene otro número 1, y no es Bulbasaur.", "Pokemon tiene otro número uno, y no es Bulbasáur.", 1.0),
 ("B", "En tu Pokédex, Bulbasaur abre la lista. Pero esa lista es para ti.", "En tu Pokedéx, Bulbasáur abre la lista. Pero esa lista es para ti.", 1.08),
 ("C", "Adentro del cartucho de Rojo y Verde hay otra lista.", "Adentro del cartucho de Rojo y Verde hay otra lista.", 1.06),
 ("D", "Y ahí el orden parece un desastre… porque sigue el orden en que los fueron programando.", "Y ahí el orden parece un desastre... porque sigue el orden en que los fueron programando.", 1.1),
 ("E", "Pero el más famoso no está ni cerca del principio.", "Pero el más famoso no está ni cerca del principio.", 0.98),
 ("F", "¿Y el número 1 de verdad? Rhydon, el 112 de tu lista. Uno de los primeros que se dibujaron.", "¿Y el número uno de verdad? Ráidon, el ciento doce de tu lista. Uno de los primeros que se dibujaron.", 1.04),
 ("G", "Para ti es el 112. Para el juego, siempre fue el primero.", "Para ti es el ciento doce. Para el juego, siempre fue el primero.", 1.06),
 ("H", "Por eso Pokémon tiene otro número 1, y no es Bulbasaur.", "Por eso Pokemon tiene otro número uno, y no es Bulbasáur.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, en el tercio central, sobre caja oscura ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 760, 76, 900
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.03, 0.08, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.36, 0.93, 1, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "POKÉMON TIENE OTRO NÚMERO 1"
GANCHO["resalta"] = ["1"]
GANCHO["col"] = hx("FFC94A")

# ---------- paleta ----------
TIN1, TIN2, TIN3 = hx("050A1C"), hx("0C1A3E"), hx("16306A")
ORO, ORO2 = hx("FFC94A"), hx("C98A12")
CIAN, CIAN2 = hx("5CEBFF"), hx("1A9AC2")
MAG = hx("FF4FA3")
ROJO, ROJO2 = hx("FF4D5E"), hx("A8182C")
PAPEL = hx("F6F1E4")
TINTA = hx("2A2F4A")
CHIP_Y = 410

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

# ---------- fondos ----------
def fondo_lab(F, t, top=TIN1, mid=TIN2, bot=TIN3, piso=1320, lin=CIAN, luz=ORO):
    """pared con degradado, cuadrícula en perspectiva en el piso y luz detrás del protagonista"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, piso, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, piso + 900); c.fill()
    F.g.set_source(rgrad(W / 2, piso - 260, 20, 720, [(0, (*luz[:3], 0.16)), (1, (*luz[:3], 0))])); F.g.arc(W / 2, piso - 260, 720, 0, 6.3); F.g.fill()
    # números tenues que suben por la pared (textura de "base de datos")
    rr = np.random.default_rng(5)
    for i in range(34):
        x = rr.uniform(-40, W + 40); y = (rr.uniform(0, piso) - t * 30 * rr.uniform(0.5, 1.5)) % (piso + 100) - 50
        texto(c, f"{int(rr.uniform(1, 152)):03d}", x, y, 30, (*lin[:3], 0.07))
    c.set_source(lgrad(0, piso, 0, H, [(0, mid), (1, bot)])); c.rectangle(-900, piso, W + 1800, H - piso + 900); c.fill()
    c.set_source_rgba(*lin[:3], 0.3); c.set_line_width(2)
    for i in range(-12, 13):
        c.move_to(W / 2 + i * 30, piso); c.line_to(W / 2 + i * 260, H + 200); c.stroke()
    for j in range(9):
        yy = piso + (H - piso) * ((j + (t * 0.5) % 1) / 9) ** 1.8
        c.move_to(-900, yy); c.line_to(W + 900, yy); c.stroke()

def fondo_rayos(F, t, col1, col2, rayos=ORO, cy=1100):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    F.g.save(); F.g.translate(W / 2, cy); F.g.rotate(t * 0.4)
    for i in range(14):
        a = i * 2 * math.pi / 14; F.g.move_to(0, 0); F.g.arc(0, 0, 1500, a, a + 0.13); F.g.close_path()
        F.g.set_source_rgba(*rayos[:3], 0.08); F.g.fill()
    F.g.restore()
    rr = np.random.default_rng(8)
    for i in range(50):
        x = (rr.uniform(0, W) + t * 10 * (1 + i % 3)) % W; y = (rr.uniform(0, H) - t * 24) % H
        F.c.set_source_rgba(1, 1, 1, 0.07 + 0.05 * math.sin(t * 2 + i)); F.c.arc(x, y, 2 + i % 3, 0, 6.3); F.c.fill()

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

# ---------- objetos ----------
def numero_uno(F, x, y, s, t, parte=0.0, a=1.0, rot=0.0):
    """'#1' gigante dorado con brillo; parte>0 lo separa en dos mitades"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 330 * s, 360 * s, 0.5)
    sep = 140 * parte * s
    for lado in (-1, 1):
        c.save(); c.translate(x + lado * sep, y + 30 * parte * s); c.rotate(rot + lado * 0.18 * parte); c.scale(s, s)
        c.push_group()
        c.rectangle(-600 if lado < 0 else 0, -600, 600, 1200); c.clip()
        font(c, 520); c.move_to(-c.text_extents("#1").x_advance / 2, 180); c.text_path("#1")
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(36); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source(lgrad(0, -200, 0, 200, [(0, hx("FFF0B0")), (0.45, ORO), (1, ORO2)])); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s); font(F.g, 520)
    F.g.move_to(-F.g.text_extents("#1").x_advance / 2, 180); F.g.text_path("#1"); F.g.set_source_rgba(*ORO[:3], 0.45 * a * (1 - parte)); F.g.fill(); F.g.restore()
    if parte > 0.05:   # grieta de luz
        F.g.set_source_rgba(1, 1, 1, 0.9 * min(1, parte * 3) * (1 - parte * 0.5)); F.g.set_line_width(10 * s)
        F.g.move_to(x, y - 320 * s)
        for k in range(1, 7): F.g.line_to(x + (18 if k % 2 else -18) * s, y - 320 * s + k * 100 * s)
        F.g.stroke()

def huevo(c, x, y, r, col):
    c.save(); c.translate(x, y); c.scale(r, r * 1.25)
    c.move_to(0, -1); c.curve_to(0.75, -1, 0.95, 0.15, 0.85, 0.45); c.curve_to(0.7, 0.95, -0.7, 0.95, -0.85, 0.45)
    c.curve_to(-0.95, 0.15, -0.75, -1, 0, -1); c.close_path(); c.restore()
    c.set_source_rgba(*col); c.fill()

def rayo(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(10, -60); c.line_to(-30, 8); c.line_to(-2, 8); c.line_to(-14, 60); c.line_to(32, -12); c.line_to(4, -12); c.line_to(22, -60); c.close_path()
    c.set_source_rgba(*col); c.fill(); c.restore()

def tarjeta(F, x, y, s, num, col=CIAN, icono="huevo", rot=0.0, a=1.0, brillo=0.0):
    """tarjeta numerada genérica: número arriba, silueta de huevo (o rayo) abajo"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    if brillo > 0:
        F.g.set_source(rgrad(x, y, 30 * s, 300 * s, [(0, (*col[:3], 0.55 * brillo)), (1, (*col[:3], 0))])); F.g.arc(x, y, 300 * s, 0, 6.3); F.g.fill()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -112, -142, 236, 300, 26); c.fill()
    c.set_source(lgrad(0, -150, 0, 150, [(0, hx("FFFFFF")), (1, hx("DCE3F2"))])); rrect(c, -120, -150, 240, 300, 26); c.fill()
    c.set_source(lgrad(0, -150, 0, -60, [(0, col), (1, tuple(v * 0.75 for v in col[:3]) + (1,))])); rrect(c, -120, -150, 240, 92, 26); c.fill()
    c.rectangle(-120, -90, 240, 32); c.fill()
    texto(c, num, 0, -102, 64, (1, 1, 1, 1))
    if icono == "huevo":
        huevo(c, 0, 60, 54, (*TINTA[:3], 0.85))
        c.set_source_rgba(1, 1, 1, 0.35); c.arc(-18, 30, 12, 0, 6.3); c.fill()
    elif icono == "rayo":
        rayo(c, 0, 55, 1.15, (1, 0.85, 0.15, 1))
    elif icono == "?":
        texto(c, "?", 0, 60, 120, (*TINTA[:3], 0.85))
    c.set_source_rgba(1, 1, 1, 0.6); rrect(c, -100, -142, 200, 10, 5); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def libreta(F, x, y, s, t, abre=0.0, a=1.0):
    """libreta de espiral roja lisa (sin marca); abre de 0 a 1 levanta la tapa"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 300 * s, 420 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(*PAPEL[:3], 1); rrect(c, -330, -260, 660, 520, 16); c.fill()
    c.set_source_rgba(0.5, 0.65, 0.9, 0.4); c.set_line_width(2)
    for i in range(1, 12): c.move_to(-300, -260 + i * 43); c.line_to(300, -260 + i * 43); c.stroke()
    h = 520 * (1 - abre)
    if h > 6:
        c.set_source(lgrad(0, -260, 0, 260, [(0, hx("FF7080")), (0.5, ROJO), (1, ROJO2)])); rrect(c, -330, -260, 660, h, 16); c.fill()
        c.set_source_rgba(1, 1, 1, 0.3); rrect(c, -300, -246, 600, min(14, h), 7); c.fill()
        c.set_source_rgba(1, 1, 1, 0.85); rrect(c, -150, -260 + h * 0.4, 300, min(70, h * 0.3), 12); c.fill()
    for i in range(11):
        c.set_source_rgba(0.82, 0.84, 0.9, 1); c.set_line_width(10); c.arc(-300 + i * 60, -262, 18, math.pi, 0); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def cartucho(F, x, y, s, t, transp=0.0, a=1.0, ilumina1=0.0, n_on=1.0):
    """cartucho genérico sin etiqueta; transp de 0 a 1 lo vuelve de vidrio y deja ver una cuadrícula de casillas"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 400 * s, 420 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    body = 1 - 0.8 * transp
    c.set_source(lgrad(0, -380, 0, 380, [(0, (0.75, 0.74, 0.82, body)), (1, (0.42, 0.4, 0.5, body))]))
    c.move_to(-300, -380); c.line_to(220, -380); c.line_to(300, -300); c.line_to(300, 380); c.line_to(-300, 380); c.close_path(); c.fill()
    c.set_source_rgba(*CIAN[:3], 0.9 * transp); c.set_line_width(8)
    c.move_to(-300, -380); c.line_to(220, -380); c.line_to(300, -300); c.line_to(300, 380); c.line_to(-300, 380); c.close_path(); c.stroke()
    c.set_source_rgba(0.3, 0.29, 0.38, body); rrect(c, -230, -320, 460, 380, 20); c.fill()
    for i in range(9): c.set_source_rgba(0.85, 0.7, 0.3, 0.9); c.rectangle(-250 + i * 56, 300, 34, 70); c.fill()
    # casillas
    if transp > 0.02:
        n = int(48 * n_on)
        for k in range(48):
            i, j = k % 6, k // 6
            xx = -225 + i * 76; yy = -300 + j * 70
            on = k < n
            al = transp * (0.25 + (0.6 + 0.15 * math.sin(t * 5 + k)) * on)
            colc = ORO if (k == 0 and ilumina1 > 0) else CIAN
            c.set_source_rgba(*colc[:3], al); rrect(c, xx, yy, 62, 56, 10); c.fill()
            if on: F.g.set_source_rgba(*colc[:3], 0.25 * al); F.g.save(); F.g.translate(x, y); F.g.scale(s, s); rrect(F.g, xx, yy, 62, 56, 10); F.g.fill(); F.g.restore()
        if ilumina1 > 0:
            texto(c, "1", -225 + 31, -300 + 28, 44, (0.1, 0.06, 0.0, ilumina1))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def lapiz(F, x, y, s, rot=0.6):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*ORO[:3], 1); c.rectangle(-200, -18, 340, 36); c.fill()
    c.set_source_rgba(0.95, 0.8, 0.6, 1); c.move_to(140, -18); c.line_to(200, 0); c.line_to(140, 18); c.fill()
    c.set_source_rgba(*TINTA[:3], 1); c.move_to(182, -6); c.line_to(200, 0); c.line_to(182, 6); c.fill()
    c.set_source_rgba(1, 0.5, 0.6, 1); c.rectangle(-240, -18, 40, 36); c.fill()
    c.restore()

def flecha(F, x0, y0, x1, y1, p, col=ORO, w=10):
    if p <= 0: return
    c = F.c; xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
    c.set_source_rgba(*col[:3], 1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(xe, ye); c.stroke()
    an = math.atan2(ye - y0, xe - x0)
    c.move_to(xe, ye); c.line_to(xe - 34 * math.cos(an - 0.5), ye - 34 * math.sin(an - 0.5))
    c.move_to(xe, ye); c.line_to(xe - 34 * math.cos(an + 0.5), ye - 34 * math.sin(an + 0.5)); c.stroke()

def cinta_tarjetas(F, t, y, vel=160, s=0.55, a=0.55, ico="huevo"):
    """fila de tarjetas que corre detrás (borde a borde)"""
    for i in range(-1, 9):
        x = (i * 150 + t * vel) % 1500 - 200
        tarjeta(F, x, y, s, "#" + f"{(i % 9) + 1:03d}" if False else "#???", col=CIAN2, icono=ico, a=a)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: el "#1" gigante abajo, girando desde el fotograma 0
    fondo_rayos(F, t, hx("06061A"), hx("1A1446"), rayos=ORO, cy=1180)
    zA = lerp(1.15, 1.0, ease(lt / 0.8)) + 0.01 * math.sin(t * 2)
    if final and t >= tw(7, "Pokémon"): zA = 1.3 if t < tw(7, "Bulbasaur") else 1.0
    F.save(); camf(F, zoom=zA, cx=540, cy=1180)
    cinta_tarjetas(F, t, 1745, vel=220, s=0.5, a=0.6)
    t0 = 1.5 if not final else tw(7, "Bulbasaur")
    parte = ease((t - t0) / 0.35) if t >= t0 else 0.0
    numero_uno(F, 540, 1150, 0.95, t, parte=parte, rot=0.05 * math.sin(t * 2.4))
    if parte > 0:
        destellos(F, 540, 1150, t, n=12, rad=330, k=back((t - t0) / 0.4), col=ORO)
    F.restore()
    if final:
        chip(F, W / 2, CHIP_Y, "OTRO NÚMERO 1", 90, col=ORO, k=back((t - ini(7)) / 0.3))

def esc_B(F, t, lt, e):
    tpo = tw(1, "Pokédex"); tbu = tw(1, "Bulbasaur"); tpe = tw(1, "Pero"); tti = tw(1, "ti")
    if t < tpe - 0.1:
        # toma 1: libreta roja que se abre y deja ver la fila #001 #002 #003
        fondo_lab(F, t)
        ab = ease((t - tpo) / 0.5)
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 0.7)), cx=540, cy=1080)
        libreta(F, 540, 1130, 1.0, t, abre=ab, a=back(lt / 0.35))
        for i, n in enumerate(("#001", "#002", "#003")):
            k = back((t - tbu - 0.15 * i) / 0.35) if t >= tbu - 0.05 else 0
            tarjeta(F, 330 + i * 210, 1140, 0.72 * k, n, col=ROJO if i == 0 else CIAN, brillo=(1.0 if i == 0 else 0) * k)
        F.restore()
        chip(F, W / 2, CHIP_Y, "TU LISTA", 100, col=CIAN, k=back((t - tpo) / 0.3))
    else:
        # toma 2: zoom fuerte a la tarjeta #001 con un dedo-flecha que te señala
        fondo_rayos(F, t, hx("1A0610"), hx("46101E"), rayos=ROJO)
        F.save(); camf(F, zoom=lerp(1.5, 1.0, ease((t - tpe) / 0.4)), cx=540, cy=1080)
        tarjeta(F, 540, 1150, 1.3, "#001", col=ROJO, rot=0.04 * math.sin(t * 2), brillo=0.6)
        F.restore()
        chip(F, W / 2, CHIP_Y, "HECHA PARA TI", 92, col=ROJO, k=back((t - tpe) / 0.3))
        flecha(F, 900, 1380, 720, 1220, ease((t - tti + 0.2) / 0.3), col=ORO)

def esc_C(F, t, lt, e):
    tca = tw(2, "cartucho"); tro = tw(2, "Rojo"); tot = tw(2, "otra")
    fondo_lab(F, t, top=hx("02121A"), mid=hx("06303E"), bot=hx("0A4456"), lin=CIAN, luz=CIAN)
    tr = ease((t - tro) / 0.6)
    z = lerp(0.85, 1.0, ease(lt / 0.5)) if t < tot else lerp(1.0, 1.45, ease((t - tot) / 0.15))
    F.save(); camf(F, zoom=z, cx=540, cy=1080, rot=0.02 * math.sin(t))
    cartucho(F, 540, 1150, 0.78, t, transp=tr, a=back(lt / 0.35), n_on=min(1, max(0, (t - tro) / 1.0)))
    F.restore()
    chip(F, W / 2, CHIP_Y, "ADENTRO DEL CARTUCHO", 70, col=CIAN, k=back((t - ini(2)) / 0.3))
    if t >= tot - 0.05: chipb(F, 1620, "LA DEL JUEGO", 60, col=ORO, k=back((t - tot) / 0.3))

def esc_D(F, t, lt, e):
    tde = tw(3, "desastre"); tpq = tw(3, "porque"); tpr = tw(3, "programando")
    if t < tpq - 0.1:
        # toma 1: tarjetas con "?" que se barajan solas por toda la pantalla
        fondo_rayos(F, t, hx("140620"), hx("38104E"), rayos=MAG)
        rr = np.random.default_rng(3)
        for i in range(12):
            ox, oy = rr.uniform(180, 900), rr.uniform(950, 1450)
            ph = rr.uniform(0, 6.3)
            x = ox + 120 * math.sin(t * 3.2 + ph); y = oy + 70 * math.cos(t * 2.6 + ph)
            tarjeta(F, x, y, 0.55, "#???", col=MAG if i % 3 == 0 else CIAN, icono="?", rot=0.4 * math.sin(t * 2 + ph))
        chip(F, W / 2, CHIP_Y, "UN DESASTRE", 100, col=MAG, k=back((t - tde) / 0.3))
    else:
        # toma 2: se acomodan en fila con flechas 1.º → 2.º → 3.º (orden en que se programaron)
        fondo_lab(F, t, top=hx("0C0820"), mid=hx("221A50"), bot=hx("2E2470"), lin=MAG, luz=MAG)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease((t - tpq) / 0.5)), cx=540, cy=1080)
        for i in range(3):
            k = back((t - tpq - 0.2 * i) / 0.35)
            x = 400 + i * 230
            tarjeta(F, x, 1060, 0.78 * k, "#???", col=CIAN, icono="huevo")
            texto(F.c, ("1.º", "2.º", "3.º")[i], x, 1250, 64, (*ORO[:3], k))
            if i < 2: flecha(F, x + 60, 1250, x + 170, 1250, ease((t - tpq - 0.2 * i - 0.3) / 0.25), col=ORO, w=8)
        F.restore()
        chip(F, W / 2, CHIP_Y, "ORDEN DE PROGRAMACIÓN", 64, col=ORO, k=back((t - tpq) / 0.3))
        if t >= tpr - 0.05: lapiz(F, 860, 1470, 0.6, rot=-0.6 + 0.05 * math.sin(t * 6))

def esc_E(F, t, lt, e):
    tfa = tw(4, "famoso"); tce = tw(4, "cerca"); tpr = tw(4, "principio")
    fondo_lab(F, t, top=hx("120E02"), mid=hx("3A2C06"), bot=hx("4A3A0A"), lin=ORO, luz=ORO)
    # la tarjeta del rayo arranca al frente y se va al fondo de la fila
    p = eio((t - tce + 0.2) / 1.0)
    zE = lerp(1.0, 0.9, eio(lt / 2.5)) if t < tce else lerp(1.45, 1.3, eio((t - tce) / 1.5))
    F.save(); camf(F, zoom=zE, cx=540 if t < tce else 760, cy=1080 if t < tce else 1010)
    for i in range(7):   # fila que se pierde a lo lejos
        d = i / 6
        tarjeta(F, lerp(400, 900, d), lerp(1250, 980, d), lerp(0.55, 0.22, d), "#???", col=CIAN2, a=0.8 - 0.4 * d)
    s = lerp(1.2, 0.2, p); x = lerp(540, 910, p); y = lerp(1100, 950, p)
    tarjeta(F, x, y, s * back((t - tfa + 0.1) / 0.35), "#???", col=ORO, icono="rayo", brillo=1 - p, rot=0.1 * math.sin(t * 3))
    F.restore()
    chip(F, W / 2, CHIP_Y, "¿EL MÁS FAMOSO?", 86, col=ORO, k=back((t - ini(4)) / 0.3))
    if t >= tce - 0.05: chipb(F, 1620, "NI CERCA", 66, col=ROJO, k=back((t - tce) / 0.3))

def esc_F(F, t, lt, e):
    trh = tw(5, "Rhydon"); t112 = tw(5, "112"); tun = tw(5, "Uno"); tdi = tw(5, "dibujaron")
    if t < trh - 0.1:
        # toma 1: la casilla #1 del cartucho se ilumina con un "?"
        fondo_lab(F, t, top=hx("02121A"), mid=hx("06303E"), bot=hx("0A4456"), lin=CIAN, luz=ORO)
        F.save(); camf(F, zoom=lerp(1.0, 1.9, eio(lt / 1.3)), cx=389, cy=1077)
        cartucho(F, 540, 1150, 0.78, t, transp=1.0, ilumina1=1.0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "¿EL 1 DE VERDAD?", 86, col=ORO, k=back((t - ini(5)) / 0.3))
    elif t < tun - 0.1:
        # toma 2 (el cambio más fuerte): la tarjeta "112" vuela y se encaja en el puesto 1
        fondo_rayos(F, t, hx("1A1002"), hx("4A3006"), rayos=ORO, cy=1050)
        p = ease((t - trh + 0.1) / 0.6)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - trh) / 0.4)), cx=540, cy=1080, rot=0.03 * (1 - p))
        # casilla destino #1
        c = F.c
        rrect(c, 540 - 200, 1080 - 240, 400, 480, 40); c.set_source_rgba(*ORO[:3], 0.25 + 0.15 * math.sin(t * 8)); c.fill()
        texto(c, "PUESTO 1", 540, 1380, 60, (*ORO[:3], 1))
        tarjeta(F, lerp(900, 540, p), lerp(1500, 1070, p), lerp(0.5, 1.35, p), "#112", col=ORO, icono="huevo", rot=(1 - p) * 0.8, brillo=p)
        if p > 0.95: destellos(F, 540, 1070, t, n=14, rad=360, k=back((t - trh - 0.5) / 0.4), col=ORO)
        F.restore()
        chip(F, W / 2, CHIP_Y, "RHYDON", 110, col=ORO, k=back((t - trh) / 0.3))
        if t >= t112 - 0.05: chipb(F, 1620, "EL 112 DE TU LISTA", 56, col=CIAN, k=back((t - t112) / 0.3))
    else:
        # toma 3: un lápiz traza una silueta de huevo en papel (de los primeros que se dibujaron)
        fondo_lab(F, t, top=hx("0E0A18"), mid=hx("2A2240"), bot=hx("3A3058"), lin=ORO, luz=CIAN)
        c = F.c
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease((t - tun) / 0.5)), cx=540, cy=1080)
        sombra(F, 540, 1430, 420)
        c.save(); c.translate(540, 1080); c.rotate(-0.04)
        c.set_source_rgba(*PAPEL[:3], 1); rrect(c, -330, -330, 660, 660, 14); c.fill()
        c.restore()
        p = eio((t - tun) / 1.0)
        c.save(); c.translate(540, 1080); c.scale(170, 210)
        c.new_path()
        n = int(60 * p)
        pts = []
        for i in range(n + 1):
            a = -math.pi / 2 + 2 * math.pi * i / 60
            pts.append((0.8 * math.cos(a), math.sin(a) * (0.85 if math.sin(a) > 0 else 1.15)))
        c.restore()
        c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i, (px, py) in enumerate(pts):
            (c.move_to if i == 0 else c.line_to)(540 + px * 170, 1080 + py * 220)
        c.stroke()
        if pts:
            ex, ey = pts[-1]; lapiz(F, 540 + ex * 170 + 90, 1080 + ey * 220 - 60, 0.6, rot=-2.3)
        F.restore()
        chip(F, W / 2, CHIP_Y, "DE LOS PRIMEROS DIBUJOS", 62, col=CIAN, k=back((t - tun) / 0.3))

def esc_G(F, t, lt, e):
    tju = tw(6, "juego"); tpr = tw(6, "primero")
    fondo_lab(F, t, top=hx("06061A"), mid=hx("141448"), bot=hx("1E1E66"), lin=CIAN, luz=ORO if t < tju else MAG)
    c = F.c
    if lt < 0.45: zG, cxG = 1.5, 280
    elif t < tju: zG, cxG = 1.0, 540
    else: zG, cxG = 1.0, 540
    F.save(); camf(F, zoom=zG, cx=cxG, cy=1090)
    # pantalla partida: izquierda la libreta (#112), derecha el cartucho (#1)
    c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(W / 2 - 3, 880, 6, 760); c.fill()
    kL = back(lt / 0.35)
    libreta(F, 280, 1100, 0.62, t, abre=1.0, a=kL)
    tarjeta(F, 280, 1090, 0.8 * kL, "#112", col=ROJO, brillo=0.3)
    kR = back((t - tju + 0.1) / 0.35) if t >= tju - 0.15 else 0
    if kR > 0:
        cartucho(F, 800, 1110, 0.45, t, transp=1.0, ilumina1=1.0, a=min(1, kR))
        texto(c, "#1", 800, 1110, int(150 * kR), (*ORO[:3], 1))
    if t >= tpr - 0.05: destellos(F, 800, 1110, t, n=10, rad=240, k=back((t - tpr) / 0.4), col=ORO)
    F.restore()
    texto(c, "PARA TI", 280, 900, 56, (*ROJO[:3], kL))
    if kR > 0: texto(c, "PARA EL JUEGO", 800, 900, 50, (*ORO[:3], min(1, kR)))
    if tju <= t < tju + 0.2:   # destello de golpe (corte visible)
        c.set_source_rgba(1, 0.95, 0.8, 0.85 * (1 - (t - tju) / 0.2)); c.rectangle(0, 0, W, H); c.fill()
    chip(F, W / 2, CHIP_Y, "112  =  1", 110, col=ORO, k=back((t - ini(6)) / 0.3))

def gesto_poke(t):
    if t < ini(1) or tw(5, "Rhydon") <= t < tw(5, "Uno") or ini(3) <= t < tw(3, "porque"): return "wow"
    if ini(4) <= t < ini(5) + 1.0 or ini(2) <= t < tw(2, "otra"): return "duda"
    return "feliz"
usar_gestos(gesto_poke)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("ding", 0.1, 0.12, 1318), ("boom", 1.5, 0.22), ("ding", 1.55, 0.14, 1975)]
    ev += [("pop", tw(1, "Pokédex"), 0.12, 700), ("pop", tw(1, "Bulbasaur"), 0.1, 800), ("pop", tw(1, "Bulbasaur") + 0.15, 0.1, 880), ("pop", tw(1, "Bulbasaur") + 0.3, 0.1, 960),
           ("whoosh", tw(1, "Pero") - 0.1, 0.16), ("ding", tw(1, "ti"), 0.14, 1046),
           ("whoosh", tw(2, "cartucho"), 0.14), ("ding", tw(2, "Rojo"), 0.14, 1568), ("boom", tw(2, "otra"), 0.18),
           ("buzz", tw(3, "desastre"), 0.1), ("whoosh", tw(3, "porque") - 0.1, 0.16), ("pop", tw(3, "porque") + 0.1, 0.1, 600), ("pop", tw(3, "porque") + 0.3, 0.1, 700), ("pop", tw(3, "porque") + 0.5, 0.1, 800),
           ("pop", tw(4, "famoso"), 0.12, 900), ("whoosh", tw(4, "cerca") - 0.2, 0.2), ("buzz", tw(4, "cerca") + 0.4, 0.1),
           ("ding", ini(5), 0.14, 1318), ("whoosh", tw(5, "Rhydon") - 0.1, 0.2), ("boom", tw(5, "Rhydon") + 0.5, 0.3), ("ding", tw(5, "Rhydon") + 0.5, 0.2, 1975), ("pop", tw(5, "112"), 0.12, 900),
           ("whoosh", tw(5, "Uno") - 0.1, 0.14),
           ("whoosh", ini(6), 0.14), ("pop", ini(6) + 0.1, 0.12, 700), ("ding", tw(6, "juego"), 0.16, 1568), ("ding", tw(6, "primero"), 0.18, 1975),
           ("whoosh", ini(7), 0.16), ("boom", tw(7, "Bulbasaur"), 0.2), ("ding", tw(7, "Bulbasaur") + 0.05, 0.16, 1975)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
