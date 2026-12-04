"""Short Pixel Diario 2026-12-04 (mañana) — Super Mario Bros. 3 nunca le pasó de verdad a Mario.
Guion de la cola (shorts/cola/2026-12-04-1-mario-3-nunca-paso.md). Nada del personaje, hongos, tuberías, bloques "?",
mapas ni logo: un muñequito inventado (gorra turquesa, playera amarilla, overol morado, sin bigote ni letra),
bloques de madera genéricos con tornillos, telón rojo, escenario, reflectores y público de siluetas.
Paleta "teatro": cielo de atardecer azul profundo + terciopelo vino + dorado. Música "retro".
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Super Mario Bros. 3 nunca le pasó de verdad a Mario.", "Súper Mário Bros tres nunca le pasó de verdad a Mário.", 1.0),
 ("B", "Al inicio, antes de jugar, se levanta un telón rojo.", "Al inicio, antes de jugar, se levanta un telón rojo.", 1.08),
 ("C", "Pero eso no es lo más raro. Las plataformas parecen atornilladas… y dejan sombra en el fondo.", "Pero eso no es lo más raro. Las plataformas parecen atornilladas... y dejan sombra en el fondo.", 1.1),
 ("D", "Como si alguien las hubiera colgado ahí.", "Como si alguien las hubiera colgado ahí.", 1.05),
 ("E", "Al terminar cada nivel, Mario camina hacia una zona negra… y desaparece.", "Al terminar cada nivel, Mário camina hacia una zona negra... y desaparece.", 1.08),
 ("F", "En 2015, Miyamoto lo confirmó: todo el juego es una obra de teatro.", "En dos mil quince, Miyamóto lo confirmó: todo el juego es una obra de teatro.", 1.06),
 ("G", "La zona negra es detrás del escenario. Mario solo sale de escena.", "La zona negra es detrás del escenario. Mário solo sale de escena.", 1.08),
 ("H", "Por eso Super Mario Bros. 3 nunca le pasó de verdad a Mario.", "Por eso Súper Mário Bros tres nunca le pasó de verdad a Mário.", 1.02),
]
preparar(SEG)
# subtítulos: parte los grupos que no caben a lo ancho (las palabras largas se salían del cuadro)
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10)); font(_cx, 64, "Bold")
for _s in voz:
    _ng = []
    for _g in _s["grp"]:
        _cur = []
        for _p in _g:
            if _cur and _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > 900: _ng.append(_cur); _cur = []
            _cur.append(_p)
        if _cur: _ng.append(_cur)
    _s["grp"] = _ng
GANCHO["texto"] = "NUNCA PASÓ DE VERDAD"
GANCHO["resalta"] = ["NUNCA"]
GANCHO["col"] = hx("FFD24A")

CIELO1, CIELO2, CIELO3 = hx("0B1A3E"), hx("1F4E8C"), hx("4A86C2")
VINO, VINO2, VINO3 = hx("7A0F22"), hx("B3172F"), hx("4A0714")
ORO, ORO2, MADERA, MADERA2 = hx("FFC94A"), hx("C98A1E"), hx("B8743A"), hx("7A4720")
TURQ, AMA, MORADO, PIEL = hx("2FD6C6"), hx("FFE14A"), hx("7B4FD8"), hx("F2C49B")

PISO = 1440
BL = 110
# plataformas flotantes: (x izquierda, y arriba, nº de bloques)
PLAT = [(240, 1060, 3), (650, 880, 2)]

# ---------- el "mundo" del juego ----------
def cielo(F, t):
    c = F.c
    c.set_source(lgrad(0, 0, 0, PISO, [(0, CIELO1), (0.6, CIELO2), (1, CIELO3)])); c.rectangle(-60, -60, W + 120, PISO + 60); c.fill()
    rr = np.random.default_rng(1988)
    for i in range(46):
        x, y = rr.uniform(0, W), rr.uniform(0, PISO - 300)
        a = 0.35 + 0.35 * math.sin(t * 2 + i)
        F.g.set_source_rgba(1, 1, 0.85, a * 0.6); F.g.arc(x, y, 2 + i % 3, 0, 6.3); F.g.fill()
    # colinas lejanas lisas (siluetas)
    for k, (col, base, amp, fr) in enumerate(((hx("17386A"), PISO - 120, 90, 0.004), (hx("12305C"), PISO - 40, 60, 0.007))):
        c.move_to(-60, PISO + 10)
        for x in range(-60, W + 80, 20):
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * fr + k * 2 + t * 0.05)))
        c.line_to(W + 60, PISO + 10); c.close_path(); c.set_source_rgba(*col); c.fill()

def piso(F, x0=-60, x1=W + 60):
    c = F.c
    c.set_source(lgrad(0, PISO, 0, H, [(0, MADERA), (1, MADERA2)])); c.rectangle(x0, PISO, x1 - x0, H - PISO + 60); c.fill()
    c.set_line_width(4)
    for i in range(7):
        y = PISO + 20 + i * i * 14
        c.set_source_rgba(0, 0, 0, 0.25); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    c.set_source_rgba(1, 0.85, 0.6, 0.35); c.rectangle(x0, PISO, x1 - x0, 6); c.fill()

def bloque(F, x, y, tornillos=0.0, sombra=0.0, t=0.0):
    c = F.c
    if sombra > 0:
        c.set_source_rgba(0.02, 0.03, 0.1, 0.55 * sombra); rrect(c, x + 26 * sombra, y + 30 * sombra, BL, BL, 10); c.fill()
    c.set_source(lgrad(x, y, x, y + BL, [(0, hx("E39A4E")), (1, hx("A0602A"))])); rrect(c, x + 3, y + 3, BL - 6, BL - 6, 10); c.fill()
    c.set_source_rgba(0.35, 0.18, 0.05, 1); c.set_line_width(5); rrect(c, x + 3, y + 3, BL - 6, BL - 6, 10); c.stroke()
    c.set_source_rgba(0.35, 0.18, 0.05, 0.6); c.set_line_width(3)
    for k in (0.36, 0.66):
        c.move_to(x + 12, y + BL * k); c.line_to(x + BL - 12, y + BL * k); c.stroke()
    if tornillos > 0:
        for (dx, dy) in ((18, 18), (BL - 18, 18), (18, BL - 18), (BL - 18, BL - 18)):
            r = 9 * tornillos
            for cc, rr_, a in ((F.g, r * 1.8, 0.6 * tornillos), (F.c, r, 1)):
                cc.set_source_rgba(0.88, 0.9, 0.96, a); cc.arc(x + dx, y + dy, rr_, 0, 6.3); cc.fill()
            c.set_source_rgba(0.3, 0.3, 0.38, 1); c.set_line_width(3)
            c.move_to(x + dx - r * 0.7, y + dy); c.line_to(x + dx + r * 0.7, y + dy); c.stroke()

def plataformas(F, t, tornillos=0.0, sombra=0.0, cuerdas=0.0, balanceo=0.0):
    c = F.c
    for j, (x0, y0, n) in enumerate(PLAT):
        ang = balanceo * 0.05 * math.sin(t * 3 + j)
        cxp = x0 + n * BL / 2
        c.save(); F.g.save()
        for cc in F.both(): cc.translate(cxp, -60); cc.rotate(ang); cc.translate(-cxp, 60)
        if cuerdas > 0:
            for xx in (x0 + 14, x0 + n * BL - 14):
                ytop = lerp(y0, -60, ease(cuerdas))
                c.set_source_rgba(0.85, 0.8, 0.7, 0.9); c.set_line_width(4); c.move_to(xx, y0 + 6); c.line_to(xx, ytop); c.stroke()
                F.g.set_source_rgba(1, 0.9, 0.7, 0.25); F.g.set_line_width(8); F.g.move_to(xx, y0 + 6); F.g.line_to(xx, ytop); F.g.stroke()
        for i in range(n):
            bloque(F, x0 + i * BL, y0, tornillos, sombra, t)
        c.restore(); F.g.restore()

def munequito(F, x, y, s=1.0, paso=0.0, a=1.0, mira=1):
    """personaje inventado: gorra turquesa, playera amarilla, overol morado. (x, y) = pies"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * mira, s)
    c.push_group()
    sw = math.sin(paso * 10)
    # piernas
    c.set_source_rgba(*MORADO[:3], 1)
    for k in (-1, 1):
        c.save(); c.translate(k * 14, -46); c.rotate(0.45 * sw * k); rrect(c, -9, 0, 18, 44, 8); c.fill(); c.restore()
    for k in (-1, 1):
        c.set_source_rgba(0.2, 0.12, 0.08, 1); rrect(c, k * 14 + 22 * 0.45 * sw * k - 14, -8, 30, 12, 6); c.fill()
    # cuerpo (playera + overol)
    c.set_source_rgba(*AMA[:3], 1); rrect(c, -30, -104, 60, 50, 16); c.fill()
    c.set_source_rgba(*MORADO[:3], 1); rrect(c, -26, -80, 52, 40, 10); c.fill()
    # brazos
    c.set_source_rgba(*AMA[:3], 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        c.move_to(k * 28, -96); c.line_to(k * 40, -66 - 10 * sw * k); c.stroke()
    # cabeza
    c.set_source_rgba(*PIEL[:3], 1); c.arc(0, -134, 30, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.08, 0.15, 1); c.arc(10, -138, 4.5, 0, 6.3); c.fill()
    c.set_line_width(3); c.arc(6, -124, 9, 0.3, 2.6); c.stroke()
    # gorra
    c.set_source_rgba(*TURQ[:3], 1); c.arc(0, -142, 31, math.pi, 2 * math.pi); c.fill()
    rrect(c, 0, -148, 46, 10, 5); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def salto_pos(t):
    """el muñequito brinca de una plataforma a otra en bucle"""
    (x1, y1, n1), (x2, y2, n2) = PLAT
    a = (x1 + BL * 1.5, y1); b = (x2 + BL, y2)
    per = 1.6; f = (t % per) / per
    if f < 0.25: return a[0], a[1], 0.0, 1
    if f < 0.5:
        p = (f - 0.25) / 0.25
        return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 220 * math.sin(p * math.pi), p, 1
    if f < 0.75: return b[0], b[1], 0.0, -1
    p = (f - 0.75) / 0.25
    return lerp(b[0], a[0], p), lerp(b[1], a[1], p) - 220 * math.sin(p * math.pi), p, -1

def zona_negra(F, k, x0=W):
    """franja negra que entra desde la derecha (k 0..1)"""
    if k <= 0: return
    w = 300 * k; c = F.c
    c.set_source(lgrad(x0 - w - 60, 0, x0 - w, 0, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 1))])); c.rectangle(x0 - w - 60, -60, 60, H + 120); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(x0 - w, -60, w + 60, H + 120); c.fill()

def mundo(F, t, tornillos=0.0, sombra=0.0, cuerdas=0.0, balanceo=0.0, negro=0.0, con_salto=True):
    cielo(F, t); piso(F)
    plataformas(F, t, tornillos, sombra, cuerdas, balanceo)
    if con_salto:
        x, y, p, m = salto_pos(t)
        munequito(F, x, y, 1.0, paso=p, mira=m)
    zona_negra(F, negro)

def telon(F, t, abierto, x0=-60, x1=W + 60, y_top=-60, y_bot=H + 60):
    """telón de terciopelo que sube: abierto 0 = cerrado, 1 = arriba del cuadro"""
    if abierto >= 1: return
    c = F.c
    yb = lerp(y_bot, y_top, ease(abierto))
    c.save(); c.rectangle(x0, y_top, x1 - x0, yb - y_top); c.clip()
    pl = 90
    for i in range(int((x1 - x0) / pl) + 2):
        x = x0 + i * pl
        c.set_source(lgrad(x, 0, x + pl, 0, [(0, VINO3), (0.35, VINO2), (0.6, VINO), (1, VINO3)])); c.rectangle(x, y_top, pl + 1, yb - y_top); c.fill()
    c.restore()
    # borde inferior con fleco dorado y ondas
    c.set_source_rgba(*ORO[:3], 1)
    c.move_to(x0, yb - 20)
    for i in range(int((x1 - x0) / 45) + 2):
        xx = x0 + i * 45; c.curve_to(xx + 10, yb + 6, xx + 35, yb + 6, xx + 45, yb - 20)
    c.line_to(x1, yb - 34); c.line_to(x0, yb - 34); c.close_path(); c.fill()
    F.g.set_source_rgba(*ORO[:3], 0.5); F.g.rectangle(x0, yb - 34, x1 - x0, 20); F.g.fill()

# ---------- el teatro alrededor del mundo (coordenadas del mundo: el escenario es 0..W x 0..H) ----------
def cortinas_laterales(F, t, onda=1.0):
    c = F.c
    for lado in (-1, 1):
        xin = 0 if lado < 0 else W
        for i in range(9):
            x = xin + lado * (i * 70 + 30 * math.sin(t * 1.5 + i) * onda * 0.2)
            col = (VINO2 if i % 2 else VINO)
            c.set_source(lgrad(x, 0, x + lado * 70, 0, [(0, col), (1, VINO3)])); c.rectangle(min(x, x + lado * 75), -700, 75, H + 900); c.fill()
        # borde con brillo
        F.g.set_source_rgba(*VINO2[:3], 0.5); F.g.rectangle(xin - (40 if lado > 0 else 0), -700, 40, H + 900); F.g.fill()
    # cenefa de arriba
    c.set_source(lgrad(0, -700, 0, 120, [(0, VINO3), (1, VINO2)])); c.rectangle(-900, -700, W + 1800, 820); c.fill()
    c.set_source_rgba(*ORO[:3], 1)
    c.move_to(-900, 120)
    for i in range(int((W + 1800) / 120) + 1):
        xx = -900 + i * 120; c.curve_to(xx + 30, 200, xx + 90, 200, xx + 120, 120)
    c.line_to(W + 900, 100); c.line_to(-900, 100); c.close_path(); c.fill()
    F.g.set_source_rgba(*ORO[:3], 0.6); F.g.rectangle(-900, 96, W + 1800, 24); F.g.fill()

def escenario_y_publico(F, t, k=1.0):
    c = F.c
    # borde del escenario
    c.set_source(lgrad(0, H, 0, H + 160, [(0, hx("5A3417")), (1, hx("2A170A"))])); c.rectangle(-900, H, W + 1800, 160); c.fill()
    c.set_source_rgba(*ORO[:3], 1); c.rectangle(-900, H, W + 1800, 12); c.fill()
    F.g.set_source_rgba(*ORO[:3], 0.6); F.g.rectangle(-900, H, W + 1800, 12); F.g.fill()
    # sala oscura + público (siluetas redondas)
    c.set_source_rgba(0.03, 0.02, 0.05, 1); c.rectangle(-900, H + 160, W + 1800, 1400); c.fill()
    rr = np.random.default_rng(15)
    for fila in range(4):
        y = H + 300 + fila * 190
        for i in range(16):
            x = -560 + i * 145 + (70 if fila % 2 else 0) + rr.uniform(-12, 12)
            bob = 6 * math.sin(t * 3 + i * 1.3 + fila) * k
            c.set_source_rgba(0.13 + 0.03 * fila, 0.08, 0.14, 1)
            c.arc(x, y - 70 + bob, 44, 0, 6.3); c.fill()
            rrect(c, x - 70, y - 30 + bob, 140, 140, 50); c.fill()

def reflectores(F, t, k=1.0, apagar=0.0):
    a = k * (1 - apagar)
    if a <= 0.01: return
    g = F.g
    for j, (sx, tx) in enumerate(((-500, 380 + 120 * math.sin(t * 0.8)), (W + 500, 700 + 120 * math.sin(t * 0.7 + 1)))):
        sy = -600
        g.move_to(sx, sy); g.line_to(tx - 260, H); g.line_to(tx + 260, H); g.close_path()
        g.set_source(lgrad(sx, sy, tx, H, [(0, (1, 0.95, 0.75, 0.0)), (1, (1, 0.92, 0.65, 0.22 * a))])); g.fill()
        F.c.set_source_rgba(1, 0.95, 0.8, 0.10 * a); F.c.move_to(sx, sy); F.c.line_to(tx - 260, H); F.c.line_to(tx + 260, H); F.c.close_path(); F.c.fill()
        # luz en el piso
        g.save(); g.translate(tx, H - 40); g.scale(1, 0.25); g.arc(0, 0, 280, 0, 6.3); g.restore()
        g.set_source_rgba(1, 0.92, 0.7, 0.35 * a); g.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 0.9)) + 0.015 * math.sin(t * 2), cx=540, cy=1150, dy=1150 - H / 2)
    mundo(F, t)
    if final:
        tp = tw(7, "Por")
        telon(F, t, 1 - 0.62 * ease((t - tw(7, "pasó")) / 1.6))
    F.restore()
    if final:
        if t < tw(7, "Super"):
            chip(F, W / 2, 520, "SOLO ERA UNA OBRA", 76, col=ORO, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 520, "NUNCA PASÓ DE VERDAD", 72, col=hx("FFD24A"), k=back((t - tw(7, "Super")) / 0.3))

def esc_B(F, t, lt, e):
    tin = tw(1, "inicio"); tle = tw(1, "levanta"); tro = tw(1, "rojo")
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / (e["fin"] - e["ini"]))), cx=540, cy=1000)
    mundo(F, t)
    ab = ease((t - tle) / max(0.9, e["fin"] - tle - 0.3)) * 0.92 if t >= tle else 0.0
    telon(F, t, ab)
    F.restore()
    if t < tle:
        chip(F, W / 2, 520, "INICIO", 110, col=ORO, k=back((t - tin + 0.1) / 0.3))
    else:
        chip(F, W / 2, 520, "SE LEVANTA EL TELÓN", 74, col=ORO, k=back((t - tle) / 0.3))
        destellos(F, W / 2, 520, t, n=10, rad=330, k=back((t - tle) / 0.4), col=ORO)

def esc_C(F, t, lt, e):
    tra = tw(2, "raro"); tat = tw(2, "atornilladas"); tso = tw(2, "sombra")
    tor = back((t - tat) / 0.35) if t >= tat else 0.0
    so = ease((t - tso) / 0.5) if t >= tso else 0.0
    z = lerp(1.0, 1.9, eio((t - tra) / 1.0)) if t >= tra else 1.0
    F.save(); F.cam(zoom=z, cx=lerp(540, 240 + 1.5 * BL, eio((t - tra) / 1.0)) if t >= tra else 540, cy=lerp(1100, 1115, 1), dy=1100 - H / 2 + 120)
    mundo(F, t, tornillos=tor, sombra=so, con_salto=False)
    x0, y0, n = PLAT[0]
    munequito(F, x0 + BL * 2.6, y0, 1.0, paso=0, mira=-1)
    if t >= tat:
        for i in range(n):
            for (dx, dy) in ((18, 18), (BL - 18, 18)):
                chispa(F, x0 + i * BL + dx, y0 + dy, (t - tat - 0.05 * i) / 0.5, col=hx("DDE6FF"), n=8)
    F.restore()
    if t < tat:
        chip(F, W / 2, 520, "Y HAY MÁS", 100, col=TURQ, k=back((t - ini(2)) / 0.3))
    elif t < tso:
        chip(F, W / 2, 520, "¿TORNILLOS?", 100, col=hx("DDE6FF"), k=back((t - tat) / 0.3))
    else:
        chip(F, W / 2, 520, "¿Y ESA SOMBRA?", 92, col=AMA, k=back((t - tso) / 0.3))

def esc_D(F, t, lt, e):
    tco = tw(3, "colgado")
    cu = ease((t - ini(3) - 0.2) / 1.0)
    F.save(); F.cam(zoom=lerp(1.35, 1.0, eio(lt / 1.4)), cx=540, cy=lerp(1000, 900, eio(lt / 1.4)), dy=0)
    mundo(F, t, tornillos=1.0, sombra=1.0, cuerdas=cu, balanceo=ease((t - tco) / 0.5) if t >= tco else 0.0, con_salto=False)
    x0, y0, n = PLAT[1]
    munequito(F, x0 + BL, y0, 1.0, paso=0, mira=1)
    F.restore()
    chip(F, W / 2, 520, "¿COLGADAS?", 104, col=ORO, k=back((t - tco + 0.2) / 0.3))

def esc_E(F, t, lt, e):
    tni = tw(4, "nivel"); tca = tw(4, "camina"); tzo = tw(4, "zona"); tde = tw(4, "desaparece")
    neg = ease((t - tzo) / 0.6) if t >= tzo else 0.0
    F.save(); F.cam(zoom=1.0 + 0.04 * eio(lt / 3), cx=540, cy=1000)
    cielo(F, t); piso(F)
    # el muñequito camina en el piso hacia la derecha
    p = (t - tca) / max(1.0, tde + 0.4 - tca) if t >= tca else 0.0
    x = lerp(470, W - 150, ease(min(1, p)))
    a = 1.0 - ease((t - tde) / 0.4) if t >= tde else 1.0
    zona_negra(F, neg)
    munequito(F, x, PISO + 4, 1.25, paso=t if t >= tca else 0, a=a, mira=1)
    # vuelve a pintar la zona negra encima cuando entra en ella
    if t >= tde - 0.1:
        c = F.c; w = 300 * neg
        c.set_source_rgba(0, 0, 0, ease((t - tde + 0.1) / 0.5)); c.rectangle(W - w, -60, w + 60, H + 120); c.fill()
    F.restore()
    if t < tzo:
        chip(F, W / 2, 520, "FIN DEL NIVEL", 96, col=TURQ, k=back((t - tni) / 0.3))
    else:
        chip(F, W / 2, 520, "¿A DÓNDE VA?", 100, col=AMA, k=back((t - tzo) / 0.3))

def teatro_completo(F, t, s, cy, negro=0.0, apagar=0.0, mu=None, publico=1.0):
    F.save(); F.cam(zoom=s, cx=540, cy=cy)
    mundo(F, t, tornillos=1.0, sombra=1.0, cuerdas=1.0, negro=negro, con_salto=mu is None)
    if mu is not None:
        munequito(F, *mu)
    reflectores(F, t, k=publico, apagar=apagar)
    cortinas_laterales(F, t)
    escenario_y_publico(F, t, k=publico)
    if apagar > 0:
        F.c.set_source_rgba(0, 0, 0, 0.55 * apagar); F.c.rectangle(-900, -700, W + 1800, H + 1500); F.c.fill()
    F.restore()

def esc_F(F, t, lt, e):
    t15 = tw(5, "2015"); tmi = tw(5, "Miyamoto"); tob = tw(5, "obra"); tte = tw(5, "teatro")
    p = eio((t - tob + 0.5) / 1.3) if t >= tob - 0.5 else 0.0
    s = lerp(1.0, 0.55, p); cy = lerp(1000, 1250, p)
    teatro_completo(F, t, s, cy, publico=p)
    if t < tob - 0.5:
        chip(F, W / 2, 520, "2015", 130, col=ORO, k=back((t - t15 + 0.1) / 0.3))
        if t >= tmi:
            chip(F, W / 2, 700, "LO CONFIRMA SU CREADOR", 56, col=TURQ, k=back((t - tmi) / 0.3))
    else:
        chip(F, W / 2, 520, "UNA OBRA DE TEATRO", 80, col=ORO, k=back((t - tte + 0.2) / 0.3))
        destellos(F, W / 2, 520, t, n=12, rad=380, k=back((t - tte) / 0.4), col=ORO)

def esc_G(F, t, lt, e):
    tdet = tw(6, "detrás"); tsa = tw(6, "sale"); tes = tw(6, "escena")
    s, cy = 0.55, 1250
    neg = 1.0
    p = (t - tsa + 0.6) / 1.4 if t >= tsa - 0.6 else 0.0
    x = lerp(450, W + 40, ease(min(1, p)))
    a = 1.0 - ease((t - tes) / 0.4) if t >= tes else 1.0
    ap = ease((t - tes - 0.2) / 0.6) if t >= tes else 0.0
    teatro_completo(F, t, s, cy, negro=neg, apagar=ap * 0.7, mu=(x, PISO + 4, 1.25, t if p > 0 else 0, a, 1))
    if t >= tdet:
        # flecha a la zona negra, detrás de la cortina
        sxp = lambda X, Y: ((X - 540) * s + W / 2, (Y - cy) * s + H / 2)
        bx, by = sxp(W - 150, PISO - 300)
        k = back((t - tdet) / 0.3)
        c = F.c; c.save(); c.translate(bx, by - 60 - 12 * math.sin(t * 6)); c.scale(k, k)
        c.set_source_rgba(*AMA[:3], 1); c.move_to(-26, -60); c.line_to(26, -60); c.line_to(26, 0); c.line_to(50, 0); c.line_to(0, 50); c.line_to(-50, 0); c.line_to(-26, 0); c.close_path(); c.fill()
        c.restore()
    if t < tsa:
        chip(F, W / 2, 520, "DETRÁS DEL ESCENARIO", 70, col=AMA, k=back((t - tdet + 0.1) / 0.3))
    else:
        chip(F, W / 2, 520, "SOLO SALE DE ESCENA", 72, col=TURQ, k=back((t - tsa) / 0.3))

def gesto_m3(t):
    if t < ini(1) or tw(2, "atornilladas") <= t < ini(3) or tw(5, "obra") <= t < ini(6): return "wow"
    if ini(3) <= t < ini(5): return "duda"
    return "feliz"
usar_gestos(gesto_m3)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.16), ("pew", 0.3, 0.1), ("ding", tw(0, "nunca"), 0.2, 784),
            ("pop", tw(1, "inicio"), 0.14, 900), ("whoosh", tw(1, "levanta"), 0.2), ("ding", tw(1, "rojo"), 0.18, 1046),
            ("whoosh", tw(2, "raro"), 0.16), ("pop", tw(2, "atornilladas"), 0.16, 1300), ("pop", tw(2, "atornilladas") + 0.12, 0.14, 1500), ("buzz", tw(2, "sombra"), 0.12),
            ("whoosh", tw(3, "Como"), 0.12), ("pop", tw(3, "colgado"), 0.16, 700),
            ("ding", tw(4, "nivel"), 0.16, 1318), ("buzz", tw(4, "zona"), 0.14), ("whoosh", tw(4, "desaparece"), 0.18),
            ("boom", tw(5, "2015"), 0.2), ("ding", tw(5, "confirmó"), 0.18, 988), ("whoosh", tw(5, "obra") - 0.4, 0.2), ("boom", tw(5, "teatro"), 0.22),
            ("pop", tw(6, "detrás"), 0.14, 800), ("whoosh", tw(6, "sale"), 0.16), ("buzz", tw(6, "escena") + 0.2, 0.12),
            ("whoosh", tw(7, "Por"), 0.16), ("ding", tw(7, "verdad"), 0.22, 784)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
