"""Short Pixel Diario 2026-12-01 (mañana) — Pong se descompuso por ganar demasiado.
Guion de la cola (shorts/cola/2026-12-01-1-pong-demasiadas-monedas.md). Nada de logos de Atari ni el mueble original:
una maquinita genérica de madera con una pantalla de dos rayitas y un punto, un bar genérico con neón "BAR", siluetas
genéricas, un teléfono genérico, cables, y monedas genéricas sin cara ni marca.
Paleta "bar de los 70": madera café + ámbar + verde fósforo + naranja. Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Pong se descompuso al poco tiempo de estrenarse.", "Pong se descompuso al poco tiempo de estrenarse.", 0.98),
 ("B", "Es 1972. Atari pone su primera máquina en un bar de California.", "Es mil novecientos setenta y dos. Atári pone su primera máquina en un bar de California.", 1.1),
 ("C", "Dos rayitas, una pelota y una ranura para monedas.", "Dos rayitas, una pelota y una ranura para monedas.", 1.06),
 ("D", "La gente hacía fila para jugar. Pero un día, la máquina dejó de funcionar.", "La gente hacía fila para jugar. Pero un día, la máquina dejó de funcionar.", 1.08),
 ("E", "Llaman al ingeniero, Al Alcorn. Va al bar pensando que algo se quemó.", "Llaman al ingeniero, Al Álcorn. Va al bar pensando que algo se quemó.", 1.08),
 ("F", "Abre la máquina… y no había ningún cable roto.", "Abre la máquina... y no había ningún cable roto.", 1.02),
 ("G", "Estaba repleta de monedas. Ya no cabía ni una más.", "Estaba repleta de monedas. Ya no cabía ni una más.", 1.02),
 ("H", "Así que Pong no se descompuso por fallar… se descompuso por ganar demasiado.", "Así que Pong no se descompuso por fallar... se descompuso por ganar demasiado.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "PONG SE DESCOMPUSO"
GANCHO["resalta"] = ["DESCOMPUSO"]
GANCHO["col"] = hx("5CFF8A")

FOSFORO, AMBAR2, NARANJA, MOSTAZA, CREMA, MADERA = hx("5CFF8A"), hx("FFB13B"), hx("FF7A2A"), hx("E8B33A"), hx("FFF1D6"), hx("6B3A1E")
ORO = hx("FFD049")

# ---------- fondo: pared de madera del bar con focos ámbar y polvo flotando ----------
rng = np.random.default_rng(1201)
POLVO = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(0, 6.3)) for _ in range(90)]
FOCOS = [(170, 330), (540, 300), (910, 330)]
def fondo(F, t, oscuro=1.0, deriva=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("2A160C")), (0.6, hx("4A2714")), (1, hx("1E0F08"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # tablas verticales de madera
    for i in range(-2, 16):
        x = i * 90 + (deriva % 90)
        c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(x, -500, 5, H + 1000); c.fill()
        c.set_source_rgba(1, 0.75, 0.45, 0.05 + 0.03 * (i % 3)); c.rectangle(x + 8, -500, 76, H + 1000); c.fill()
        for j in range(5):  # vetas
            yy = (i * 173 + j * 420) % H
            c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(2)
            c.move_to(x + 20, yy); c.curve_to(x + 50, yy + 60, x + 30, yy + 140, x + 60, yy + 220); c.stroke()
    # zócalo
    c.set_source_rgba(0.12, 0.06, 0.03, 0.9); c.rectangle(-500, 1580, W + 1000, 900); c.fill()
    c.set_source_rgba(*MOSTAZA[:3], 0.5); c.rectangle(-500, 1574, W + 1000, 8); c.fill()
    for x, y in FOCOS:
        a = 0.7 + 0.15 * math.sin(t * 2.3 + x)
        F.g.set_source(rgrad(x, y, 0, 260, [(0, (1, 0.7, 0.3, 0.35 * a)), (1, (1, 0.6, 0.2, 0))])); F.g.arc(x, y, 260, 0, 6.3); F.g.fill()
    for x, y, s, ph in POLVO:
        px = (x + 20 * math.sin(t * 0.6 + ph)) % W; py = (y - t * 18 * s) % H
        c.set_source_rgba(1, 0.85, 0.55, 0.35); c.arc(px, py, s, 0, 6.3); c.fill()
    if oscuro < 1:
        c.set_source_rgba(0, 0, 0, 1 - oscuro); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- objetos genéricos ----------
def pantalla_juego(F, x, y, w, h, t, modo="juego", a=1.0):
    """pantalla negra con dos rayitas y un punto (genérico); modo: juego | apagada | chispa"""
    c = F.c
    c.set_source_rgba(0.02, 0.03, 0.03, a); rrect(c, x, y, w, h, 18); c.fill()
    if modo == "apagada":
        c.set_source_rgba(0.3, 0.35, 0.35, 0.25 * a); c.rectangle(x + w * 0.2, y + h / 2 - 2, w * 0.6, 4); c.fill(); return
    by = y + h / 2 + (h / 2 - 30) * math.sin(t * 4.1); bx = x + w / 2 + (w / 2 - 50) * math.sin(t * 2.7)
    p1 = by + 25 * math.sin(t * 3); p2 = by - 25 * math.sin(t * 3.3)
    for cc, al in ((c, a), (F.g, 0.6 * a)):
        cc.set_source_rgba(*FOSFORO[:3], al)
        cc.rectangle(x + 24, max(y + 14, min(y + h - 84, p1 - 35)), 14, 70); cc.fill()
        cc.rectangle(x + w - 38, max(y + 14, min(y + h - 84, p2 - 35)), 14, 70); cc.fill()
        cc.rectangle(bx - 8, by - 8, 16, 16); cc.fill()
    c.set_source_rgba(*FOSFORO[:3], 0.35 * a)
    for i in range(8): c.rectangle(x + w / 2 - 3, y + 14 + i * (h - 28) / 8, 6, (h - 28) / 16); c.fill()
    if modo == "chispa" and int(t * 12) % 3 == 0:
        c.set_source_rgba(1, 1, 1, 0.5 * a); rrect(c, x, y, w, h, 18); c.fill()

def maquinita(F, x, y, s, t, modo="juego", puerta=0.0, llena=0.0, k=1.0):
    """mueble de maquinita genérico de madera (x,y = centro de la base)"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.scale(1, 0.18); c.arc(0, 0, 260, 0, 6.3); c.restore(); c.fill()
    # cuerpo
    c.set_source(lgrad(-220, 0, 220, 0, [(0, hx("5A2E14")), (0.5, hx("8A4A22")), (1, hx("4A250F"))]))
    c.move_to(-210, 0); c.line_to(-210, -620); c.line_to(-180, -760); c.line_to(180, -760); c.line_to(210, -620); c.line_to(210, 0); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25)
    for i in range(-3, 4): c.rectangle(i * 55 - 2, -740, 3, 730); c.fill()
    # franja lateral naranja
    c.set_source_rgba(*NARANJA[:3], 1); c.rectangle(-210, -560, 420, 22); c.fill(); c.set_source_rgba(*MOSTAZA[:3], 1); c.rectangle(-210, -532, 420, 12); c.fill()
    # marco y pantalla
    c.set_source_rgba(0.1, 0.08, 0.07, 1); rrect(c, -170, -740, 340, 170, 14); c.fill()
    c.restore()
    # la pantalla va fuera del scale para que la animación se vea igual
    sx = s * k
    F.c.save(); F.c.translate(x, y); F.c.scale(sx, sx); F.g.save(); F.g.translate(x, y); F.g.scale(sx, sx)
    pantalla_juego(F, -150, -725, 300, 140, t, modo)
    F.c.restore(); F.g.restore()
    c.save(); c.translate(x, y); c.scale(sx, sx)
    # panel de controles con dos perillas
    c.set_source_rgba(0.15, 0.1, 0.08, 1); c.move_to(-200, -520); c.line_to(200, -520); c.line_to(210, -440); c.line_to(-210, -440); c.close_path(); c.fill()
    for px in (-110, 110):
        c.set_source_rgba(0.9, 0.9, 0.85, 1); c.arc(px, -480, 24, 0, 6.3); c.fill()
        c.set_source_rgba(0.2, 0.2, 0.2, 1); c.save(); c.translate(px, -480); c.rotate(math.sin(t * 3 + px)); c.rectangle(-3, -22, 6, 16); c.fill(); c.restore()
    # puerta de monedas (se abre hacia la izquierda)
    dx, dy, dw, dh = -150, -400, 300, 330
    c.set_source_rgba(0.05, 0.03, 0.02, 1); rrect(c, dx, dy, dw, dh, 10); c.fill()
    if puerta > 0.02:
        # interior: cables y caja de monedas
        cols = [(0.9, 0.2, 0.2), (0.2, 0.6, 1), (1, 0.85, 0.2), (0.3, 0.9, 0.4), (1, 0.5, 0.1)]
        c.set_line_width(7)
        for i, cc in enumerate(cols):
            c.set_source_rgba(*cc, 1); y0 = dy + 30 + i * 22
            c.move_to(dx + 20, y0); c.curve_to(dx + 100, y0 + 40, dx + 200, y0 - 30, dx + dw - 20, y0 + 10); c.stroke()
        c.set_source_rgba(0.45, 0.45, 0.48, 1); rrect(c, dx + 40, dy + 150, dw - 80, 160, 10); c.fill()
        if llena > 0:
            hh = 150 * min(1, llena)
            for j in range(int(hh / 14)):
                for i in range(9):
                    mx = dx + 58 + i * 23 + (j % 2) * 11; my = dy + 300 - j * 14
                    c.set_source_rgba(*ORO[:3], 1); c.save(); c.translate(mx, my); c.scale(1, 0.45); c.arc(0, 0, 13, 0, 6.3); c.restore(); c.fill()
        c.save(); c.translate(dx, dy); c.scale(max(0.02, 1 - puerta), 1)
        c.set_source(lgrad(0, 0, dw, 0, [(0, hx("7A4220")), (1, hx("5A2E14"))])); rrect(c, 0, 0, dw, dh, 10); c.fill(); c.restore()
    else:
        c.set_source(lgrad(dx, 0, dx + dw, 0, [(0, hx("7A4220")), (1, hx("5A2E14"))])); rrect(c, dx, dy, dw, dh, 10); c.fill()
        # ranura de moneda
        c.set_source_rgba(0.75, 0.75, 0.78, 1); rrect(c, -40, -340, 80, 110, 10); c.fill()
        c.set_source_rgba(0.05, 0.05, 0.05, 1); c.rectangle(-5, -320, 10, 50); c.fill()
        F.g.set_source_rgba(1, 0.4, 0.2, 0.5 + 0.3 * math.sin(t * 5)); F.g.save(); F.g.translate(x, y); F.g.scale(sx, sx)
        F.g.rectangle(-30, -225, 60, 16); F.g.fill(); F.g.restore()
        c.set_source_rgba(1, 0.4, 0.2, 1); c.rectangle(-30, -225, 60, 16); c.fill()
    c.restore()

def moneda(F, x, y, r, giro, a=1.0):
    """moneda genérica dorada sin cara ni marca (giro = ángulo de vuelta)"""
    sx = max(0.12, abs(math.cos(giro)))
    for cc, al in ((F.c, a), (F.g, 0.35 * a)):
        cc.save(); cc.translate(x, y); cc.scale(sx, 1)
        cc.set_source_rgba(*hx("C98A1A")[:3], al); cc.arc(0, 0, r, 0, 6.3); cc.fill()
        cc.set_source_rgba(*ORO[:3], al); cc.arc(0, 0, r * 0.82, 0, 6.3); cc.fill()
        cc.restore()
    F.c.save(); F.c.translate(x, y); F.c.scale(sx, 1); F.c.set_source_rgba(1, 1, 0.85, 0.7 * a); F.c.set_line_width(r * 0.1)
    F.c.arc(0, 0, r * 0.55, 3.6, 4.6); F.c.stroke(); F.c.restore()

def persona(F, x, y, s, t, col=(0.1, 0.06, 0.04), k=1.0, caja=False, paso=0.0):
    """silueta genérica de persona"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y - 6 * abs(math.sin(paso))); c.scale(s * k, s * k)
    c.set_source_rgba(*col[:3], 1)
    c.arc(0, -230, 42, 0, 6.3); c.fill()
    rrect(c, -55, -185, 110, 150, 40); c.fill()
    c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
    pl = 0.4 * math.sin(paso)
    c.move_to(-22, -45); c.line_to(-30 - 30 * pl, 40); c.stroke(); c.move_to(22, -45); c.line_to(30 + 30 * pl, 40); c.stroke()
    if caja:
        c.move_to(50, -160); c.line_to(80, -90); c.stroke()
        c.set_source_rgba(*NARANJA[:3], 1); rrect(c, 40, -90, 110, 70, 8); c.fill()
        c.set_source_rgba(0.2, 0.1, 0.05, 1); c.set_line_width(8); c.move_to(75, -90); c.line_to(75, -110); c.line_to(115, -110); c.line_to(115, -90); c.stroke()
    c.restore()

def bar(F, t, k=1.0, neon=1.0):
    """fachada genérica de bar con neón BAR"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(W / 2, 1520); c.scale(k, k)
    c.set_source_rgba(0.42, 0.2, 0.13, 1); c.rectangle(-430, -620, 860, 620); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18)
    for j in range(16):
        for i in range(10): c.rectangle(-430 + i * 90 + (j % 2) * 45, -620 + j * 40, 86, 3); c.fill()
    c.set_source_rgba(0.15, 0.08, 0.05, 1); rrect(c, -110, -330, 220, 330, 12); c.fill()
    for wx in (-330, 210):
        c.set_source_rgba(1, 0.75, 0.35, 0.85); rrect(c, wx, -330, 120, 160, 10); c.fill()
        F.g.set_source_rgba(1, 0.65, 0.3, 0.4); F.g.save(); F.g.translate(W / 2, 1520); F.g.scale(k, k); rrect(F.g, wx, -330, 120, 160, 10); F.g.fill(); F.g.restore()
    c.restore()
    on = neon * (0.4 if int(t * 7) % 9 == 0 else 1.0)
    for cc, al in ((F.c, 1.0), (F.g, 1.0)):
        cc.save(); cc.translate(W / 2, 1520); cc.scale(k, k)
        texto(cc, "BAR", 0, -460, 150, (*NARANJA[:3], al * on), "Black"); cc.restore()

def telefono(F, x, y, s, t, suena=True, k=1.0):
    if k <= 0.01: return
    c = F.c; sh = 8 * math.sin(t * 60) if suena else 0
    c.save(); c.translate(x + sh, y); c.scale(s * k, s * k)
    c.set_source_rgba(*NARANJA[:3], 1); rrect(c, -150, -60, 300, 160, 40); c.fill()
    c.set_source_rgba(0.95, 0.9, 0.8, 1); c.arc(0, 20, 60, 0, 6.3); c.fill()
    c.set_source_rgba(0.2, 0.1, 0.05, 1)
    for i in range(10): c.arc(42 * math.cos(i * 0.6 - 1.5), 20 + 42 * math.sin(i * 0.6 - 1.5), 9, 0, 6.3); c.fill()
    c.set_source_rgba(*hx("C2561A")[:3], 1); c.save(); c.translate(0, -90 - (14 * abs(math.sin(t * 30)) if suena else 0)); rrect(c, -190, -30, 380, 60, 30); c.fill(); c.restore()
    c.restore()
    if suena:
        for i in range(3):
            r = 220 + 60 * ((t * 2 + i / 3) % 1)
            for lado in (-1, 1):
                F.g.set_source_rgba(*AMBAR2[:3], 0.8 * (1 - ((t * 2 + i / 3) % 1))); F.g.set_line_width(8)
                F.g.arc(x, y, r * s, (-0.5 if lado > 0 else math.pi - 0.5), (0.5 if lado > 0 else math.pi + 0.5)); F.g.stroke()

def humo(F, x, y, t, a=1.0):
    for i in range(7):
        p = (t * 0.6 + i / 7) % 1
        F.c.set_source_rgba(0.6, 0.55, 0.5, 0.35 * a * (1 - p)); F.c.arc(x + 40 * math.sin(i * 2 + t), y - 300 * p, 40 + 60 * p, 0, 6.3); F.c.fill()

# ---------- escenas ----------
MXc, MYc = 600, 1640
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, 1.0, deriva=t * 25)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / dur)), cy=1300, cx=W / 2, dy=300, rot=0.02 * math.sin(t * 1.1))
    sac = 6 * math.sin(t * 40) if not final else 0
    maquinita(F, MXc + sac, MYc, 1.05, t, modo="juego" if final else "chispa")
    if not final:
        chispa(F, MXc - 150, MYc - 760, (t * 1.6) % 1, col=AMBAR2, n=10)
        chispa(F, MXc + 160, MYc - 720, (t * 1.6 + 0.5) % 1, col=FOSFORO, n=8)
    F.restore()
    if final:
        for i in range(16):
            p = (t * 0.7 + i / 16) % 1
            moneda(F, 360 + (i * 97) % 520, -60 + p * 900, 30, t * 6 + i, a=1 - p * 0.3)
        kv = back((t - tw(7, "Pong")) / 0.35)
        if kv > 0: chip(F, W / 2, 520, "PONG SE DESCOMPUSO", 70, col=FOSFORO, k=kv)
        kb = back((t - tw(7, "ganar")) / 0.35)
        if kb > 0: chip(F, W / 2, 660, "POR GANAR DEMASIADO", 58, col=ORO, k=kb)

def esc_B(F, t, lt, e):
    fondo(F, t, 0.55, deriva=-20 * lt)
    dur = e["fin"] - e["ini"]
    tb = tw(1, "bar"); tm = tw(1, "máquina")
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.5)), dx=lerp(30, -30, eio(lt / dur)))
    bar(F, t, k=back((t - tb + 0.6) / 0.4), neon=ease((t - tb) / 0.3))
    km = back((t - tm) / 0.4)
    if km > 0: maquinita(F, 830, 1560, 0.42, t, k=km)
    F.restore()
    k7 = back(lt / 0.35)
    chip(F, W / 2, 520, "1972", 130, col=AMBAR2, k=k7)
    kc = back((t - tw(1, "California")) / 0.35)
    if kc > 0: chipb(F, 1700, "CALIFORNIA", 50, col=FOSFORO, k=kc)

def esc_C(F, t, lt, e):
    fondo(F, t, 0.5)
    tr = tw(2, "rayitas"); tp = tw(2, "pelota"); ts = tw(2, "ranura")
    z = lerp(1.0, 1.0, 0)
    F.save()
    if t < ts:
        F.cam(zoom=lerp(1.6, 1.9, ease(lt / 2)), cx=MXc, cy=MYc - 650)
    else:
        F.cam(zoom=lerp(1.9, 2.1, ease((t - ts) / 1.5)), cx=MXc, cy=MYc - 260)
    maquinita(F, MXc, MYc, 1.05, t)
    F.restore()
    if ts <= t:
        moneda(F, W / 2, lerp(600, 980, ease((t - ts - 0.3) / 0.8)), 60, t * 8, a=1)
    kr = back((t - tr) / 0.3)
    if t < tp: chip(F, W / 2, 520, "DOS RAYITAS", 84, col=FOSFORO, k=kr)
    elif t < ts: chip(F, W / 2, 520, "UNA PELOTA", 84, col=FOSFORO, k=back((t - tp) / 0.3))
    else: chip(F, W / 2, 420, "UNA RANURA", 84, col=ORO, k=back((t - ts) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, 0.8)
    tf = tw(3, "fila"); td = tw(3, "dejó"); tpe = tw(3, "Pero")
    apag = t >= td
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / 3)) + (0.05 * math.sin(t * 50) if td < t < td + 0.3 else 0))
    n = int(min(7, 1 + 7 * ease((t - tf + 0.3) / 1.6)))
    for i in range(n):
        xx = 690 - i * 60; ss = 0.85 - i * 0.05
        persona(F, xx, 1540 - i * 22, ss, t, col=(0.62 - 0.05 * i, 0.36 - 0.03 * i, 0.2), k=back((t - tf - i * 0.18) / 0.3), paso=t * 3 + i if not apag else 0)
    maquinita(F, 880, 1580, 0.6, t, modo="apagada" if apag else "juego")
    F.restore()
    if apag:
        c = F.c; c.set_source_rgba(0, 0, 0, 0.35 * ease((t - td) / 0.2)); c.rectangle(-50, -50, W + 100, H + 100); c.fill()
    kf = back((t - tf) / 0.35)
    if t < tpe: chip(F, W / 2, 520, "HACÍAN FILA", 84, col=AMBAR2, k=kf)
    elif not apag: chip(F, W / 2, 520, "PERO UN DÍA…", 80, col=CREMA, k=back((t - tpe) / 0.3))
    else: chip(F, W / 2, 520, "NO FUNCIONA", 90, col=hx("FF4D4D"), k=back((t - td) / 0.25))

def esc_E(F, t, lt, e):
    fondo(F, t, 0.7)
    dur = e["fin"] - e["ini"]
    ta = tw(4, "Alcorn"); tv = tw(4, "Va"); tq = tw(4, "quemó")
    F.save(); F.cam(zoom=lerp(1.05, 1.0, ease(lt / 1.0)), dx=lerp(-25, 25, eio(lt / dur)))
    if t < tv:
        telefono(F, W / 2, 1100, 1.4, t, suena=True, k=back(lt / 0.35))
    else:
        lv = t - tv
        maquinita(F, 800, 1600, 0.55, t, modo="apagada")
        humo(F, 800, 1160, t, a=ease((t - tq) / 0.5))
        persona(F, lerp(380, 560, ease(lv / 2.2)), 1560, 0.95, t, col=(0.62, 0.38, 0.22), caja=True, paso=lv * 7)
    F.restore()
    kl = back(lt / 0.35)
    if t < ta: chip(F, W / 2, 520, "LLAMAN AL INGENIERO", 60, col=AMBAR2, k=kl)
    elif t < tq: chip(F, W / 2, 520, "AL ALCORN", 96, col=FOSFORO, k=back((t - ta) / 0.3))
    else: chip(F, W / 2, 520, "¿SE QUEMÓ?", 96, col=NARANJA, k=back((t - tq) / 0.3))

def esc_F(F, t, lt, e):
    fondo(F, t, 0.45)
    tab = tw(5, "Abre"); tc = tw(5, "cable")
    pu = ease((t - tab - 0.2) / 0.9)
    F.save(); F.cam(zoom=lerp(1.5, 1.85, ease(lt / 2.5)), cx=MXc, cy=MYc - 300)
    maquinita(F, MXc, MYc, 1.05, t, modo="apagada", puerta=pu, llena=0.0)
    F.restore()
    # linterna
    F.g.set_source(rgrad(W / 2, 1000, 0, 420, [(0, (1, 0.95, 0.75, 0.22 * pu)), (1, (1, 0.9, 0.6, 0))])); F.g.arc(W / 2, 1000, 420, 0, 6.3); F.g.fill()
    ka = back((t - tab) / 0.35)
    if t < tc: chip(F, W / 2, 470, "ABRE LA MÁQUINA", 70, col=AMBAR2, k=ka)
    else:
        kt = back((t - tc) / 0.3)
        chip(F, W / 2, 470, "TODO BIEN", 96, col=FOSFORO, k=kt)
        if kt > 0: chipb(F, 1720, "NINGÚN CABLE ROTO", 46, col=CREMA, k=kt)

def esc_G(F, t, lt, e):
    # el cambio visual más fuerte: la caja revienta y una cascada de monedas llena la pantalla
    c = F.c; c.set_source(lgrad(0, 0, 0, H, [(0, hx("2B1405")), (1, hx("5A2A08"))])); c.rectangle(-50, -50, W + 100, H + 100); c.fill()
    tr = tw(6, "repleta"); tn = tw(6, "cabía")
    p = ease((t - tr + 0.2) / 2.2)
    F.save(); F.cam(zoom=lerp(1.25, 1.0, ease(lt / 0.8)) + 0.03 * math.sin(t * 30) * (1 - p))
    maquinita(F, MXc, MYc, 1.05, t, modo="apagada", puerta=1.0, llena=1.0)
    F.restore()
    # pila que sube desde abajo
    pila = lerp(1900, 1100, p)
    rr = np.random.default_rng(7)
    for j in range(40):
        for i in range(9):
            mx = 60 + i * 120 + (j % 2) * 60 + rr.uniform(-20, 20); my = pila + j * 26
            if my < H + 40 and not (mx < 350 and my > 1260): moneda(F, mx, my, 44, 1.2 + rr.uniform(-0.3, 0.3))
    # monedas cayendo
    for i in range(40):
        ph = rr.uniform(0, 1); xx = rr.uniform(40, W - 40)
        q = (lt * 1.1 + ph) % 1
        yy = lerp(-80, pila, q)
        if xx < 350 and yy > 1260: continue
        moneda(F, xx, yy, 38, t * 7 + i, a=min(1, p * 3))
    cnt = int(lerp(0, 1000, p))
    kr = back((t - tr) / 0.3)
    if kr > 0: chip(F, W / 2, 470, "REPLETA DE MONEDAS", 66, col=ORO, k=kr)
    kn = back((t - tn) / 0.3)
    if kn > 0: chip(F, W / 2, 640, "NO CABÍA NI UNA", 70, col=CREMA, k=kn)

def gesto_pong(t):
    if tw(3, "dejó") <= t < ini(4) or tw(6, "repleta") <= t < ini(7) or tw(5, "cable") <= t < ini(6): return "wow"
    if tw(4, "pensando") <= t < ini(5) or tw(5, "Abre") <= t < tw(5, "cable"): return "duda"
    return "feliz"
usar_gestos(gesto_pong)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("buzz", 0.02, 0.16), ("pop", 0.25, 0.16, 700), ("ding", tw(0, "descompuso"), 0.2, 523),
            ("whoosh", tw(1, "Es"), 0.2), ("ding", tw(1, "bar"), 0.2, 1318), ("pop", tw(1, "máquina"), 0.18, 900),
            ("pop", tw(2, "rayitas"), 0.16, 1200), ("pop", tw(2, "pelota"), 0.16, 1400), ("ding", tw(2, "ranura"), 0.2, 1760),
            ("pop", tw(3, "fila"), 0.16, 1000), ("whoosh", tw(3, "Pero"), 0.16), ("buzz", tw(3, "dejó"), 0.2),
            ("ding", tw(4, "Llaman"), 0.18, 1568), ("ding", tw(4, "Llaman") + 0.35, 0.18, 1568), ("pop", tw(4, "Va"), 0.16, 800), ("whoosh", tw(4, "quemó"), 0.16),
            ("whoosh", tw(5, "Abre"), 0.2), ("pop", tw(5, "cable"), 0.18, 1100),
            ("boom", tw(6, "repleta"), 0.2), ("ding", tw(6, "repleta") + 0.2, 0.2, 2093), ("ding", tw(6, "cabía"), 0.2, 1760),
            ("pop", tw(7, "Pong"), 0.18, 1100), ("ding", tw(7, "ganar"), 0.22, 1568)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
