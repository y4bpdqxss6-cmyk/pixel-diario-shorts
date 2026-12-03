"""Short Pixel Diario 2026-12-02 (noche) — Atari tuvo un secreto que ni Atari conocía.
Guion de la cola (shorts/cola/2026-12-02-2-atari-secreto-protesta.md). Nada del logo de Atari, de la consola original,
de la caja ni de los gráficos reales de Adventure: cartucho genérico sin marca, castillo de cuadritos inventado,
laberinto genérico, muñequitos redondos inventados y un huevo de pascua de colores.
Paleta "sala arcade de madera": vino oscuro + ámbar + cian. Música "retro". Fuentes en fuentes.md.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Atari vendió un juego con un secreto que ni Atari conocía.", "Atári vendió un juego con un secreto que ni Atári conocía.", 1.04),
 ("B", "Es 1980. El juego se llama Adventure, y vende más de un millón de copias.", "Es mil novecientos ochenta. El juego se llama Ádventur, y vende más de un millón de copias.", 1.12),
 ("C", "Su creador, Warren Robinett, no se lleva ni un centavo de esas ventas.", "Su creador, Guórren Róbinet, no se lleva ni un centavo de esas ventas.", 1.1),
 ("D", "Y su nombre no sale en ningún lado. Atari no daba crédito.", "Y su nombre no sale en ningún lado. Atári no daba crédito.", 1.1),
 ("E", "Así que hizo algo por su cuenta. Pero no le dijo a nadie.", "Así que hizo algo por su cuenta. Pero no le dijo a nadie.", 1.08),
 ("F", "Escondió un puntito en un castillo. Si lo llevabas al lugar correcto… se abría un cuarto secreto con su nombre.", "Escondió un puntito en un castillo. Si lo llevabas al lugar correcto... se abría un cuarto secreto con su nombre.", 1.1),
 ("G", "Un chavo de quince años lo encontró y le escribió a Atari. En la empresa, nadie entendía de qué hablaba.", "Un chavo de quince años lo encontró y le escribió a Atári. En la empresa, nadie entendía de qué hablaba.", 1.12),
 ("H", "En vez de borrarlo, lo llamaron huevo de pascua… y todo empezó con un secreto que ni Atari conocía.", "En vez de borrarlo, lo llamaron huevo de pascua... y todo empezó con un secreto que ni Atári conocía.", 1.04),
]
preparar(SEG)
GANCHO["texto"] = "NI ATARI LO SABÍA"
GANCHO["resalta"] = ["SABÍA"]
GANCHO["col"] = hx("FFB000")

FONDO1, FONDO2 = hx("1A0710"), hx("4A1622")
AMBAR, CIAN, ROSA, MADERA, PIEL = hx("FFB000"), hx("3FE0FF"), hx("FF5FA2"), hx("7A4A2A"), hx("F2C9A0")
GRIS = hx("2B2B33")

def fondo(F, t, osc=0.0, vel=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, FONDO1), (0.6, FONDO2), (1, FONDO1)])); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # rejilla de cuadritos retro que se desliza en diagonal
    off = (t * 30 * vel) % 120
    for gx in range(-2, 11):
        for gy in range(-2, 18):
            x, y = gx * 120 + off, gy * 120 + off * 0.5
            if (gx + gy) % 2: continue
            c.set_source_rgba(1, 1, 1, 0.025); c.rectangle(x, y, 60, 60); c.fill()
    rr = np.random.default_rng(1980)
    for i in range(40):   # pixeles brillantes que suben
        x0, y0, sz = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(6, 14)
        py = (y0 - t * 22 * (1 + i % 3)) % H
        col = (AMBAR, CIAN, ROSA)[i % 3]
        for cc, a in ((F.c, 0.35), (F.g, 0.3)):
            cc.set_source_rgba(*col[:3], a); cc.rectangle(x0, py, sz, sz); cc.fill()
    if osc > 0:
        c.set_source_rgba(0, 0, 0, osc); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

def cartucho(F, x, y, s, rot=0.0, brillo=0.0, candado=0.0, t=0.0, k=1.0):
    """cartucho genérico sin marca"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -150, -170, 320, 380, 26); c.fill()
    c.set_source(lgrad(0, -190, 0, 190, [(0, hx("3A3A44")), (1, hx("1C1C22"))])); rrect(c, -165, -190, 330, 380, 26); c.fill()
    for gy in range(-170, -100, 18):   # ranuras de agarre
        c.set_source_rgba(0, 0, 0, 0.45); c.rectangle(-140, gy, 280, 8); c.fill()
    c.set_source_rgba(*MADERA[:3], 1); rrect(c, -130, -70, 260, 200, 12); c.fill()   # etiqueta en blanco
    for i, col in enumerate((AMBAR, ROSA, CIAN)):
        c.set_source_rgba(*col[:3], 1); c.rectangle(-130, -40 + 34 * i, 260, 20); c.fill()
    c.set_source_rgba(0.1, 0.08, 0.1, 1); c.rectangle(-110, 150, 220, 26); c.fill()   # ranura de contactos
    c.restore()
    if brillo > 0:   # luz que sale de la ranura
        for cc, a in ((F.c, 0.55), (F.g, 0.9)):
            cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(s * k, s * k)
            cc.move_to(-110, 176); cc.line_to(110, 176); cc.line_to(220, 420); cc.line_to(-220, 420); cc.close_path()
            cc.set_source(lgrad(0, 176, 0, 420, [(0, (*AMBAR[:3], a * brillo)), (1, (*AMBAR[:3], 0))])); cc.fill(); cc.restore()
    if candado > 0:
        c.save(); c.translate(x + 150 * s * k, y - 170 * s * k); c.rotate(0.15 * math.sin(t * 18)); c.scale(s * k * candado, s * k * candado)
        c.set_source_rgba(*CIAN[:3], 1); c.set_line_width(14); c.arc(0, -30, 32, math.pi, 0); c.stroke()
        rrect(c, -48, -30, 96, 80, 14); c.fill()
        c.set_source_rgba(0.05, 0.05, 0.1, 1); c.arc(0, 4, 10, 0, 6.3); c.fill(); c.rectangle(-4, 4, 8, 24); c.fill()
        c.restore()

def muneco(F, x, y, s, col=hx("6FA8FF"), cara="feliz", rot=0.0, k=1.0):
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.3); c.save(); c.translate(0, 112); c.scale(60, 12); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(*col[:3], 1); rrect(c, -46, 10, 92, 100, 30); c.fill()
    c.set_source_rgba(*PIEL[:3], 1); c.arc(0, -30, 44, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.08, 0.12, 1)
    for ex in (-16, 16): c.arc(ex, -34, 6, 0, 6.3); c.fill()
    c.set_line_width(5)
    if cara == "triste": c.arc(0, -4, 12, math.pi + 0.4, -0.4); c.stroke()
    elif cara == "o": c.arc(0, -14, 8, 0, 6.3); c.stroke()
    else: c.arc(0, -22, 13, 0.3, math.pi - 0.3); c.stroke()
    c.restore()

def bolsillos(F, x, y, s, k):
    """bolsillos volteados vacíos a los lados del muñeco"""
    if k <= 0: return
    c = F.c
    for lado in (-1, 1):
        c.save(); c.translate(x + lado * 52 * s, y + 70 * s); c.scale(s * k, s * k)
        c.set_source_rgba(0.95, 0.93, 0.88, 1); c.move_to(0, 0); c.line_to(lado * 34, 6); c.line_to(lado * 22, 46); c.close_path(); c.fill()
        c.restore()

def moneda(F, x, y, r, t, i=0):
    sq = abs(math.cos(t * 4 + i))
    for cc, a in ((F.c, 1), (F.g, 0.6)):
        cc.save(); cc.translate(x, y); cc.scale(max(0.15, sq), 1)
        cc.set_source_rgba(*AMBAR[:3], a); cc.arc(0, 0, r, 0, 6.3); cc.fill()
        cc.restore()
    F.c.save(); F.c.translate(x, y); F.c.scale(max(0.15, sq), 1)
    F.c.set_source_rgba(*hx("C47A00")[:3], 1); F.c.set_line_width(4); F.c.arc(0, 0, r * 0.7, 0, 6.3); F.c.stroke(); F.c.restore()

def castillo(F, x, y, s, k=1.0, col=hx("B8B0C8"), puerta=None):
    """castillo de cuadritos inventado"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    B = 40
    forma = ["X.X.X...X.X.X",
             "XXXXX...XXXXX",
             "XXXXXXXXXXXXX",
             "XXXXXXXXXXXXX",
             "XXXXX...XXXXX",
             "XXXXX...XXXXX"]
    for j, fila in enumerate(forma):
        for i, ch in enumerate(fila):
            if ch == "X":
                c.set_source_rgba(*col[:3], 1); c.rectangle((i - 6.5) * B, (j - 3) * B, B - 3, B - 3); c.fill()
    c.restore()

def huevo(F, x, y, s, t, k=1.0, rot=0.0):
    if k * s <= 0.01: return
    for cc, a in ((F.c, 1.0), (F.g, 0.45)):
        cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(s * k, s * k)
        cc.save(); cc.scale(1, 1.3); cc.arc(0, 0, 100, 0, 6.3); cc.restore()
        cc.set_source(lgrad(0, -130, 0, 130, [(0, (*hx("FFF3D6")[:3], a)), (1, (*hx("FFD9A0")[:3], a))])); cc.fill()
        if cc is F.c:
            cc.save(); cc.scale(1, 1.3); cc.arc(0, 0, 100, 0, 6.3); cc.restore(); cc.clip()
            for i, col in enumerate((ROSA, CIAN, AMBAR)):
                yy = -60 + 55 * i
                cc.set_source_rgba(*col[:3], 1); cc.set_line_width(18); cc.move_to(-110, yy)
                for xx in range(-110, 120, 30): cc.line_to(xx + 15, yy + (12 if (xx // 30) % 2 else -12))
                cc.stroke()
        cc.restore()

# ---------- escenas ----------
CX, CY = 600, 1060
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, vel=1.5)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.08, 1.0, ease(lt / 1.2)), cx=CX, cy=CY, dx=CX - W / 2, dy=CY - H / 2, rot=0.03 * math.sin(t * 1.5))
    if not final:
        cartucho(F, CX, CY + 10 * math.sin(t * 3), 0.95, rot=0.12 * math.sin(t * 2.2), brillo=0.6 + 0.4 * math.sin(t * 5), candado=back(lt / 0.4), t=t)
        destellos(F, CX, CY + 220, t, n=10, rad=200, col=AMBAR)
    F.restore()
    if final:
        th = tw(7, "huevo"); ta = tw(7, "todo")
        if t < ta + 0.3:
            kh = back((t - th) / 0.4)
            sal = 1 - ease((t - th) / 0.4)
            cartucho(F, CX, CY + 60, 0.8, rot=0.1 * math.sin(t * 2.2), brillo=1.0, t=t, k=max(0.0, sal) if t >= th else 1.0)
            huevo(F, CX, lerp(1200, 1000, ease((t - th) / 0.5)), 1.4, t, k=kh, rot=0.15 * math.sin(t * 4))
            destellos(F, CX, 1000, t, n=12, rad=260, k=kh, col=ROSA)
            if kh > 0: chip(F, W / 2, 470, "HUEVO DE PASCUA", 76, col=ROSA, k=kh)
            else: chip(F, W / 2, 470, "NO LO BORRARON", 72, col=CIAN, k=back(lt / 0.3))
        else:
            kc = back((t - ta - 0.1) / 0.4)
            cartucho(F, CX, CY + 10 * math.sin(t * 3), 0.95, rot=0.12 * math.sin(t * 2.2), brillo=0.6 + 0.4 * math.sin(t * 5), candado=kc, t=t, k=kc)
            destellos(F, CX, CY + 220, t, n=10, rad=200, col=AMBAR, k=kc)
            kv = back((t - tw(7, "secreto")) / 0.35)
            if kv > 0: chip(F, W / 2, 520, "NI ATARI LO SABÍA", 74, col=AMBAR, k=kv)

def esc_B(F, t, lt, e):
    fondo(F, t, osc=0.1)
    t80 = tw(1, "1980"); tad = tw(1, "Adventure"); tm = tw(1, "millón")
    chip(F, W / 2, 470, "1980", 130, col=AMBAR, k=back((t - t80) / 0.3))
    # pila de cartuchos genéricos que crece
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / (e["fin"] - e["ini"]))), cy=1150, dy=1150 - H / 2)
    n = int(1 + 9 * ease((t - tad) / 1.6)) if t >= tad else 1
    for i in range(n):
        fila, col = divmod(i, 4)
        x = 390 + col * 140 + (70 if fila % 2 else 0); y = 1330 - fila * 150
        if x < 330: continue
        cartucho(F, x, y, 0.38, rot=0.08 * math.sin(i * 1.7 + t), k=back((t - tad - 0.15 * i) / 0.3) if t >= tad else (1 if i == 0 else 0))
    F.restore()
    if t >= tm - 0.6:
        p = ease((t - tm + 0.6) / 0.9); num = int(1000000 * p)
        chip(F, W / 2, 700, f"{num:,}", 110, col=CIAN, k=back((t - tm + 0.6) / 0.3))

def esc_C(F, t, lt, e):
    fondo(F, t, vel=-1.0)
    tw_ = tw(2, "Warren"); tc = tw(2, "centavo")
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.5)), cy=1100, dy=1100 - H / 2, dx=lerp(-20, 20, lt / 4))
    # río de monedas que pasa de largo
    for i in range(26):
        x = (1300 - (t * 420 + i * 95) % 1500)
        y = 860 + 50 * math.sin(i * 1.3) + 18 * math.sin(t * 6 + i)
        moneda(F, x, y, 34, t, i)
    muneco(F, 640, 1130, 1.1, col=hx("6FA8FF"), cara="triste" if t >= tc else "o", k=back(lt / 0.35))
    bolsillos(F, 640, 1130, 1.1, ease((t - tc) / 0.3))
    F.restore()
    chip(F, W / 2, 470, "WARREN ROBINETT", 76, col=CIAN, k=back((t - tw_) / 0.3))
    kc = back((t - tc) / 0.3)
    if kc > 0: chipb(F, 1740, "0 CENTAVOS", 64, col=AMBAR, k=kc)

def esc_D(F, t, lt, e):
    fondo(F, t, osc=0.25)
    tn = tw(3, "nombre"); tcr = tw(3, "crédito")
    c = F.c
    # créditos de película que suben vacíos
    F.save(); F.cam(zoom=lerp(1.0, 1.06, lt / 3), cy=1000, dy=1000 - H / 2)
    sub = lt * 120
    for i in range(14):
        y = 1100 - sub + i * 110
        if 620 < y < 1450:
            w = 260 + 120 * ((i * 37) % 3)
            c.set_source_rgba(1, 1, 1, 0.18); rrect(c, W / 2 - w / 2 + 60, y, w, 34, 10); c.fill()
    # el nombre tachado
    kn = back((t - tn) / 0.35)
    if kn > 0:
        c.save(); c.translate(W / 2 + 60, 1000); c.scale(kn, kn)
        texto(c, "W. ROBINETT", 0, 0, 82, (1, 1, 1, 0.9))
        lx = 290 * ease((t - tn - 0.4) / 0.35)
        c.set_source_rgba(*ROSA[:3], 1); c.set_line_width(14); c.move_to(-290, 0); c.line_to(-290 + 2 * lx, 0); c.stroke()
        c.restore()
    F.restore()
    chip(F, W / 2, 470, "SIN CRÉDITO" if t >= tcr - 0.2 else "SU NOMBRE", 92, col=ROSA if t >= tcr - 0.2 else CREAM,
         k=back((t - tn) / 0.3) if t < tcr - 0.2 else back((t - tcr + 0.2) / 0.3))

def esc_E(F, t, lt, e):
    fondo(F, t, osc=0.15, vel=0.6)
    tcu = tw(4, "cuenta"); tp = tw(4, "Pero")
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(0.85, 1.25, eio(lt / dur)), cy=1050, dy=1050 - H / 2)
    castillo(F, W / 2 + 40, 1050, 1.3, k=back(lt / 0.4))
    F.restore()
    if t < tp: chip(F, W / 2, 470, "POR SU CUENTA", 84, col=AMBAR, k=back((t - tcu) / 0.3))
    else:
        chip(F, W / 2, 470, "SHHH", 120, col=CIAN, k=back((t - tp) / 0.3))
        kn = back((t - tw(4, "nadie")) / 0.3)
        if kn > 0: chipb(F, 1740, "SECRETO", 64, col=ROSA, k=kn)

# laberinto genérico para la escena F
LAB = ["XXXXXXXXXXX",
       "X....X....X",
       "X.XX.X.XX.X",
       "X.X.......X",
       "X.X.XXX.X.X",
       "X...X...X.X",
       "XXX.X.XXX.X",
       "X.....X...X",
       "XXXXXXXXXXX"]
RUTA = [(1, 1), (1, 4), (3, 4), (3, 3), (5, 3), (5, 7), (7, 7), (7, 9), (5, 9), (3, 9), (1, 9)]
def celda(i, j, B, ox, oy): return ox + i * B + B / 2, oy + j * B + B / 2

def esc_F(F, t, lt, e):
    # el cambio más fuerte: el puntito cruza el laberinto, una pared se abre con luz y aparece el letrero
    tes = tw(5, "Escondió"); tll = tw(5, "llevabas"); tab = tw(5, "abría"); tno = tw(5, "nombre")
    fondo(F, t, osc=0.3 if t < tab else 0.0, vel=0.5)
    c = F.c
    B = 60; ox, oy = 310, 720
    abre = ease((t - tab) / 0.5)
    F.save(); F.cam(zoom=lerp(1.0, 1.08, ease((t - tab) / 1.2)), cy=1060, dy=1060 - H / 2)
    for j, fila in enumerate(LAB):
        for i, ch in enumerate(fila):
            if ch != "X": continue
            x, y = ox + i * B, oy + j * B
            if (i, j) == (10, 1) and abre > 0:
                y -= B * abre
            c.set_source_rgba(*hx("8E86A8")[:3], 1); c.rectangle(x + 2, y + 2, B - 4, B - 4); c.fill()
    # cuarto secreto detrás de la pared
    if abre > 0:
        for cc, a in ((F.c, 0.7), (F.g, 1)):
            cc.set_source_rgba(*AMBAR[:3], a * abre); cc.rectangle(ox + 10 * B + 6, oy + B + 6, B - 12, B - 12); cc.fill()
        for cc, a in ((F.c, 0.25), (F.g, 0.5)):
            cc.move_to(ox + 11 * B, oy + B); cc.line_to(ox + 11 * B + 300, oy - 200); cc.line_to(ox + 11 * B + 300, oy + 2 * B + 200); cc.line_to(ox + 11 * B, oy + 2 * B)
            cc.close_path(); cc.set_source_rgba(*AMBAR[:3], a * abre); cc.fill()
    # el puntito
    if t >= tes:
        p = max(0.0, min(1.0, (t - tll) / max(0.5, tab - tll))) if t >= tll else 0.0
        seg = p * (len(RUTA) - 1); k = min(int(seg), len(RUTA) - 2); f = seg - k
        (j0, i0), (j1, i1) = RUTA[k], RUTA[k + 1]
        x0, y0 = celda(i0, j0, B, ox, oy); x1, y1 = celda(i1, j1, B, ox, oy)
        px, py = lerp(x0, x1, f), lerp(y0, y1, f)
        r = 14 * back((t - tes) / 0.3) + 3 * math.sin(t * 10)
        for cc, a, rr in ((F.c, 1, r), (F.g, 0.9, r * 2.4)):
            cc.set_source_rgba(*CIAN[:3], a); cc.arc(px, py, rr, 0, 6.3); cc.fill()
    F.restore()
    if abre >= 1: chispa(F, ox + 10.5 * B, oy + 1.5 * B, (t - tab - 0.5) / 0.6, col=AMBAR)
    if t < tll: chip(F, W / 2, 470, "UN PUNTITO", 96, col=CIAN, k=back((t - tes) / 0.3))
    elif t < tab: chip(F, W / 2, 470, "AL LUGAR CORRECTO", 66, col=CIAN, k=back((t - tll) / 0.3))
    else:
        chip(F, W / 2, 470, "CUARTO SECRETO", 80, col=AMBAR, k=back((t - tab) / 0.3))
    kn = back((t - tno) / 0.35)
    if kn > 0:
        c.save(); c.translate(650, 1440); c.scale(kn, kn)
        c.set_source_rgba(0.05, 0.03, 0.08, 0.9); rrect(c, -300, -80, 600, 160, 20); c.fill()
        c.set_source_rgba(*AMBAR[:3], 1); c.set_line_width(5); rrect(c, -300, -80, 600, 160, 20); c.stroke()
        texto(c, "CREADO POR", 0, -34, 44, (*CREAM[:3], 1), peso="Bold")
        texto(c, "WARREN ROBINETT", 0, 30, 58, (*AMBAR[:3], 1))
        c.restore()
        F.g.save(); F.g.translate(650, 1470); F.g.scale(kn, kn); texto(F.g, "WARREN ROBINETT", 0, 0, 58, (*AMBAR[:3], 0.6)); F.g.restore()

def esc_G(F, t, lt, e):
    fondo(F, t, vel=1.2)
    tq = tw(6, "quince"); te = tw(6, "escribió"); tem = tw(6, "empresa"); tn = tw(6, "nadie")
    c = F.c
    if t < tem:
        muneco(F, 400, 1120, 1.0, col=hx("5CD6C0"), cara="feliz", k=back((t - ini(6)) / 0.35))
        # carta que vuela
        p = ease((t - te) / 0.9)
        if t >= te - 0.1:
            x = lerp(470, 980, p); y = lerp(1060, 700, p) - 120 * math.sin(math.pi * p)
            c.save(); c.translate(x, y); c.rotate(lerp(-0.2, 0.4, p) + 0.1 * math.sin(t * 9))
            c.set_source_rgba(0.98, 0.96, 0.9, 1); rrect(c, -110, -70, 220, 140, 10); c.fill()
            c.set_source_rgba(*ROSA[:3], 1); c.set_line_width(6); c.move_to(-110, -70); c.line_to(0, 10); c.line_to(110, -70); c.stroke()
            c.restore()
        chip(F, W / 2, 470, "15 AÑOS", 110, col=CIAN, k=back((t - tq) / 0.3))
    else:
        for i, x in enumerate((420, 640, 860)):
            yy = 1140 + 8 * math.sin(t * 5 + i)
            muneco(F, x, yy, 0.85, col=(hx("8A8F9C"), hx("6B6F7A"), hx("9AA0AE"))[i], cara="o", k=back((t - tem - 0.12 * i) / 0.3))
            kq = back((t - tn - 0.15 * i) / 0.3)
            if kq > 0:
                texto(F.c, "?", x, yy - 170, 120 * kq, (*AMBAR[:3], 1)); texto(F.g, "?", x, yy - 170, 120 * kq, (*AMBAR[:3], 0.7))
        chip(F, W / 2, 470, "EN ATARI…", 96, col=CREAM, k=back((t - tem) / 0.3))
        kn = back((t - tn) / 0.3)
        if kn > 0: chipb(F, 1740, "NADIE ENTENDÍA", 60, col=AMBAR, k=kn)

def gesto_atari(t):
    if tw(5, "abría") <= t < ini(6) or ini(0) <= t < ini(1): return "wow"
    if tw(6, "nadie") <= t < ini(7): return "duda"
    return "feliz"
usar_gestos(gesto_atari)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.16), ("pop", 0.35, 0.14, 900), ("ding", tw(0, "conocía"), 0.2, 659),
            ("ding", tw(1, "1980"), 0.2, 1046), ("pop", tw(1, "Adventure"), 0.14, 700), ("ding", tw(1, "millón"), 0.2, 1318),
            ("whoosh", tw(2, "Warren"), 0.18), ("pop", tw(2, "centavo"), 0.16, 400),
            ("pop", tw(3, "nombre"), 0.14, 800), ("buzz", tw(3, "crédito"), 0.16),
            ("whoosh", tw(4, "Así"), 0.16), ("pop", tw(4, "Pero"), 0.14, 500),
            ("pop", tw(5, "Escondió"), 0.16, 1200), ("pew", tw(5, "llevabas"), 0.12), ("boom", tw(5, "abría"), 0.2), ("ding", tw(5, "nombre"), 0.22, 1568),
            ("pop", tw(6, "quince"), 0.14, 900), ("whoosh", tw(6, "escribió"), 0.18), ("buzz", tw(6, "nadie"), 0.14),
            ("pop", tw(7, "huevo"), 0.18, 1046), ("whoosh", tw(7, "todo"), 0.18), ("ding", tw(7, "conocía"), 0.22, 659)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
