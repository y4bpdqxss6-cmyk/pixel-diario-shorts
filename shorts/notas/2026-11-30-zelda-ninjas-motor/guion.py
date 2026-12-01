"""Short Pixel Diario 2026-11-30 (noche) — Zelda aprendió a pelear viendo ninjas.
Guion de la cola (shorts/cola/2026-11-30-2-zelda-ninjas.md). Nada de dibujar a Link, la Espada Maestra, Navi ni logos:
siluetas genéricas de ninja recortadas en papel, una cadena dorada, un enemigo-cubo, una espada genérica, cuadrícula 3D,
un pergamino con un pin en "KIOTO", una claqueta genérica, un escenario con telón rojo y una mira genérica.
Paleta "teatro de Kioto de noche": índigo profundo + rojo laca + dorado + papel. Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Zelda Ocarina of Time aprendió a pelear viendo ninjas.", "Zelda Ocarina of Táim aprendió a pelear viendo ninjas.", 0.98),
 ("B", "En los 90, pelear con espada en 3D era un caos.", "En los noventa, pelear con espada en tres dé era un caos.", 1.08),
 ("C", "Apuntabas, girabas la cámara… y el enemigo ya no estaba.", "Apuntabas, girabas la cámara... y el enemigo ya no estaba.", 1.06),
 ("D", "Así que el equipo se fue de paseo a un parque de cine en Kioto.", "Así que el equipo se fue de paseo a un parque de cine en Kioto.", 1.1),
 ("E", "Pero no vieron una película. Vieron un show de ninjas.", "Pero no vieron una película. Vieron un chou de ninjas.", 1.04),
 ("F", "Un ninja lanzó una cadena y quedó amarrado a su rival.", "Un ninja lanzó una cadena y quedó amarrado a su rival.", 1.02),
 ("G", "Esa cadena, pero invisible, es el fijado con Z: te amarra a un solo enemigo.", "Esa cadena, pero invisible, es el fijado con zeta: te amarra a un solo enemigo.", 1.04),
 ("H", "Así que cada vez que fijas a un enemigo… peleas como ninja.", "Así que cada vez que fijas a un enemigo... peleas como ninja.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "APRENDIÓ DE NINJAS"
GANCHO["resalta"] = ["NINJAS"]
GANCHO["col"] = hx("FF6A4D")

ROJO, DORADO, PAPEL, INDIGO, CIANF, BLANCO = hx("E8323C"), hx("FFC24A"), hx("F6E9CF"), hx("141238"), hx("6FD3FF"), hx("FFF8EE")

# ---------- fondo: noche índigo con faroles de papel y pétalos ----------
rng = np.random.default_rng(1130)
FAROLES = [(rng.uniform(60, W - 60), rng.uniform(140, 1750), rng.uniform(0.5, 1.1), rng.uniform(0, 6.3)) for _ in range(14)]
PETALOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(5, 11), rng.uniform(0, 6.3)) for _ in range(70)]
def fondo(F, t, oscuro=1.0, deriva=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("0B0A26")), (0.55, hx("1B1650")), (1, hx("2A0F2E"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # olas tipo grabado al fondo
    c.set_source_rgba(0.4, 0.45, 0.9, 0.10); c.set_line_width(3)
    for j in range(-2, 26):
        y = j * 80 + (deriva % 80)
        c.move_to(-40, y)
        for i in range(0, W + 80, 80): c.curve_to(i + 20, y - 26, i + 60, y - 26, i + 80, y)
        c.stroke()
    for x, y, s, ph in FAROLES:
        yy = y + 12 * math.sin(t * 1.2 + ph) + deriva * 0.3
        a = 0.55 + 0.25 * math.sin(t * 3 + ph)
        F.g.set_source(rgrad(x, yy, 0, 90 * s, [(0, (1, 0.55, 0.3, 0.55 * a)), (1, (1, 0.4, 0.2, 0))])); F.g.arc(x, yy, 90 * s, 0, 6.3); F.g.fill()
        c.set_source_rgba(0.95, 0.35, 0.25, 0.75 * a); c.save(); c.translate(x, yy); c.scale(1, 1.25); c.arc(0, 0, 26 * s, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(0.15, 0.05, 0.05, 0.7); c.rectangle(x - 14 * s, yy - 36 * s, 28 * s, 6 * s); c.fill(); c.rectangle(x - 14 * s, yy + 30 * s, 28 * s, 6 * s); c.fill()
    for x, y, s, ph in PETALOS:
        px = (x + 40 * math.sin(t * 0.8 + ph) + t * 30) % W; py = (y + t * 55 * (s / 8)) % H
        c.save(); c.translate(px, py); c.rotate(t * 2 + ph); c.scale(1, 0.55)
        c.set_source_rgba(1, 0.72, 0.8, 0.55); c.arc(0, 0, s, 0, 6.3); c.fill(); c.restore()
    if oscuro < 1:
        c.set_source_rgba(0, 0, 0, 1 - oscuro); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- objetos genéricos ----------
def ninja(F, x, y, s, t, col=(0.05, 0.05, 0.09), banda=ROJO, salto=0.0, espejo=1, k=1.0):
    """silueta genérica de ninja recortada en papel (sin rasgos de ningún personaje)"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y - salto); c.scale(s * k * espejo, s * k)
    # sombra de papel
    for dx, dy, cc, a in ((10, 12, (0, 0, 0), 0.35), (0, 0, col, 1.0)):
        c.save(); c.translate(dx, dy); c.set_source_rgba(*cc[:3], a)
        c.arc(0, -150, 46, 0, 6.3); c.fill()                                  # cabeza
        c.move_to(-50, -105); c.line_to(50, -105); c.line_to(42, 30); c.line_to(-42, 30); c.close_path(); c.fill()  # torso
        c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        pl = 0.35 * math.sin(t * 6)
        c.move_to(-20, 25); c.line_to(-55 - 20 * pl, 120); c.stroke(); c.move_to(20, 25); c.line_to(60 + 20 * pl, 115); c.stroke()  # piernas
        c.move_to(-45, -85); c.line_to(-100, -40 + 20 * pl); c.stroke(); c.move_to(45, -85); c.line_to(105, -120 - 15 * pl); c.stroke()  # brazos
        c.restore()
    # ojos (franja) y banda con colas al viento
    c.set_source_rgba(*PAPEL[:3], 1); rrect(c, -30, -162, 60, 16, 8); c.fill()
    c.set_source_rgba(0.05, 0.05, 0.09, 1); c.arc(-12, -154, 5, 0, 6.3); c.arc(12, -154, 5, 0, 6.3); c.fill()
    c.set_source_rgba(*banda[:3], 1); c.rectangle(-47, -185, 94, 14); c.fill()
    ond = math.sin(t * 9)
    c.move_to(-44, -180); c.curve_to(-80, -190 + 10 * ond, -100, -170 - 10 * ond, -130, -178 + 12 * ond); c.set_line_width(10); c.stroke()
    c.restore()

def cadena(F, x1, y1, x2, y2, t, p=1.0, a=1.0, vib=1.0, col=DORADO):
    """cadena de eslabones de x1,y1 hacia x2,y2 (p = cuánto ha salido)"""
    if p <= 0.01 or a <= 0.01: return
    n = 22; L = math.hypot(x2 - x1, y2 - y1); ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang), math.cos(ang)
    for i in range(int(n * p) + 1):
        u = i / n
        if u > p: break
        comba = math.sin(u * math.pi) * (40 + 18 * math.sin(t * 8) * vib)
        x = lerp(x1, x2, u) + nx * comba; y = lerp(y1, y2, u) + ny * comba
        for cc, w, aa in ((F.c, 7, a), (F.g, 12, 0.55 * a)):
            cc.save(); cc.translate(x, y); cc.rotate(ang + (0 if i % 2 else 1.57)); cc.scale(1, 0.55)
            cc.set_source_rgba(*col[:3], aa); cc.set_line_width(w); cc.arc(0, 0, L / n * 0.55, 0, 6.3); cc.stroke(); cc.restore()
    # pesa en la punta
    u = min(p, 1.0); comba = math.sin(u * math.pi) * 40
    F.c.set_source_rgba(*col[:3], a); F.c.arc(lerp(x1, x2, u) + nx * comba, lerp(y1, y2, u) + ny * comba, 16, 0, 6.3); F.c.fill()

def cubo(F, x, y, s, t, k=1.0, a=1.0, col=hx("9B6BFF")):
    """enemigo-cubo genérico con ojitos"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 10 * math.sin(t * 4)); c.scale(s * k, s * k)
    c.set_source_rgba(*col[:3], a); rrect(c, -70, -70, 140, 140, 18); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25 * a); c.move_to(-70, -70); c.line_to(-40, -100); c.line_to(100, -100); c.line_to(70, -70); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3 * a); c.move_to(70, -70); c.line_to(100, -100); c.line_to(100, 40); c.line_to(70, 70); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, a); c.arc(-25, -10, 16, 0, 6.3); c.arc(25, -10, 16, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.05, 0.2, a); c.arc(-20, -8, 7, 0, 6.3); c.arc(30, -8, 7, 0, 6.3); c.fill()
    c.restore()

def espada(F, x, y, s, rot, a=1.0):
    """espada genérica recta (hoja gris, guarda dorada simple)"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(0.85, 0.9, 0.95, a); c.move_to(-12, 0); c.line_to(12, 0); c.line_to(10, -300); c.line_to(0, -330); c.line_to(-10, -300); c.close_path(); c.fill()
    F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s, s); F.g.set_source_rgba(0.7, 0.9, 1, 0.4 * a); F.g.rectangle(-8, -320, 16, 320); F.g.fill(); F.g.restore()
    c.set_source_rgba(*DORADO[:3], a); rrect(c, -55, -6, 110, 18, 8); c.fill()
    c.set_source_rgba(0.35, 0.2, 0.15, a); c.rectangle(-9, 12, 18, 80); c.fill()
    c.restore()

def piso3d(F, t, giro=0.0, k=1.0):
    """cuadrícula de piso en perspectiva, que puede girar"""
    if k <= 0.01: return
    c = F.c; hy = 760
    for i in range(-14, 15):
        xb = W / 2 + (i + (giro * 3) % 1) * 160; c.move_to(W / 2 + (xb - W / 2) * 0.12, hy); c.line_to(xb, H + 200)
    for j in range(1, 16):
        z = ((j + t * 0.6) % 16) / 16; y = hy + (H + 200 - hy) * z * z
        c.move_to(-200, y); c.line_to(W + 200, y)
    c.set_source_rgba(*CIANF[:3], 0.35 * k); c.set_line_width(3); c.stroke()

def claqueta(F, x, y, s, abre, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(0.08, 0.08, 0.1, 1); rrect(c, -150, -40, 300, 200, 14); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8)
    for i in range(3): c.rectangle(-120, 10 + i * 45, 240, 10); c.fill()
    c.save(); c.translate(-150, -40); c.rotate(-0.5 * abre)
    c.set_source_rgba(0.08, 0.08, 0.1, 1); c.rectangle(0, -50, 300, 50); c.fill()
    c.set_source_rgba(1, 1, 1, 1)
    for i in range(5): c.move_to(20 + i * 60, -50); c.line_to(50 + i * 60, -50); c.line_to(30 + i * 60, 0); c.line_to(0 + i * 60, 0); c.close_path(); c.fill()
    c.restore(); c.restore()

def pergamino(F, x, y, w, h, t, k=1.0, pin=0.0):
    """pergamino de papel con islas genéricas y un pin en KIOTO"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 14, -h / 2 + 18, w, h, 12); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, PAPEL), (1, hx("E6D2AE"))])); rrect(c, -w / 2, -h / 2, w, h, 12); c.fill()
    for yy in (-h / 2, h / 2):
        c.set_source_rgba(0.45, 0.2, 0.12, 1); rrect(c, -w / 2 - 30, yy - 18, w + 60, 36, 18); c.fill()
    # islas genéricas (manchas suaves, sin contorno real)
    c.set_source_rgba(0.55, 0.7, 0.55, 0.9)
    for (ix, iy, r) in ((-150, 120, 70), (-60, 40, 90), (60, -40, 100), (170, -130, 70), (230, -210, 45)):
        c.arc(ix, iy, r, 0, 6.3); c.fill()
    if pin > 0:
        px, py = 20, -20; b = 10 * math.sin(t * 6)
        F.g.set_source_rgba(*ROJO[:3], 0.6 * pin); F.g.arc(px, py, 50 * pin, 0, 6.3); F.g.fill()
        c.set_source_rgba(*ROJO[:3], 1); c.save(); c.translate(px, py - 60 * back(pin) + b * 0.2); c.scale(back(pin), back(pin))
        c.arc(0, -40, 34, 0, 6.3); c.fill(); c.move_to(-26, -24); c.line_to(0, 20); c.line_to(26, -24); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 1); c.arc(0, -40, 13, 0, 6.3); c.fill(); c.restore()
        texto(c, "KIOTO", px + 150, py - 40, 58, (0.35, 0.1, 0.08, min(1, pin)), "Black")
    c.restore()

def toril(F, x, y, s, k=1.0):
    """portal rojo genérico de dos postes"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(*ROJO[:3], 1)
    c.rectangle(-150, -200, 30, 300); c.fill(); c.rectangle(120, -200, 30, 300); c.fill()
    c.move_to(-210, -250); c.curve_to(-80, -230, 80, -230, 210, -250); c.line_to(200, -215); c.line_to(-200, -215); c.close_path(); c.fill()
    c.rectangle(-170, -170, 340, 24); c.fill()
    c.restore()

def escenario(F, t, abre, foco=0.0):
    """escenario con telón rojo que se abre (abre 0..1)"""
    c = F.c
    c.set_source(lgrad(0, 1300, 0, 1500, [(0, hx("5A3420")), (1, hx("2E1A10"))])); c.rectangle(0, 1300, W, 260); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3)
    for i in range(0, W, 90): c.rectangle(i, 1300, 4, 260); c.fill()
    if foco > 0:
        F.g.set_source(rgrad(W / 2, 1300, 0, 460, [(0, (1, 0.92, 0.7, 0.18 * foco)), (1, (1, 0.9, 0.6, 0))])); F.g.arc(W / 2, 1180, 520, 0, 6.3); F.g.fill()
    off = 560 * ease(abre)
    for lado in (-1, 1):
        x0 = W / 2 + lado * off
        c.save()
        c.set_source(lgrad(0, 0, 0, 1320, [(0, hx("9E1020")), (1, hx("5E0812"))]))
        if lado < 0: c.rectangle(-60, 240, x0 + 60, 1080)
        else: c.rectangle(x0, 240, W - x0 + 60, 1080)
        c.fill()
        c.set_source_rgba(0, 0, 0, 0.22)
        for i in range(10):
            xx = (x0 - 60 - i * 70) if lado < 0 else (x0 + 30 + i * 70)
            c.rectangle(xx, 240, 18, 1080); c.fill()
        c.restore()
    c.set_source(lgrad(0, 200, 0, 330, [(0, hx("C2192C")), (1, hx("7A0D18"))])); c.rectangle(0, 200, W, 120); c.fill()
    c.set_source_rgba(*DORADO[:3], 1)
    for i in range(0, W, 60): c.arc(i + 30, 320, 12, 0, 6.3); c.fill()

# ---------- escenas ----------
NX1, NX2, NY = 390, 760, 1230
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, 1.0, deriva=t * 40)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / dur)), rot=0.025 * math.sin(t * 0.9))
    s1 = 90 * abs(math.sin(t * 2.4)); s2 = 90 * abs(math.sin(t * 2.4 + 1.6))
    cadena(F, NX1 + 100, NY - 120 - s1, NX2 - 100, NY - 120 - s2, t, p=1.0)
    ninja(F, NX1, NY, 1.25, t, salto=s1, banda=ROJO)
    ninja(F, NX2, NY, 1.25, t + 0.7, salto=s2, banda=DORADO, col=(0.17, 0.14, 0.34), espejo=-1)
    destellos(F, W / 2, NY - 160, t, n=8, rad=140, col=DORADO)
    F.restore()
    if final:
        kv = back((t - tw(7, "ninja")) / 0.35)
        if kv > 0: chip(F, W / 2, 500, "APRENDIÓ DE NINJAS", 76, col=hx("FF6A4D"), k=kv)
        kb = back((t - tw(7, "fijas")) / 0.35)
        if kb > 0: chipb(F, 1440, "PELEAS COMO NINJA", 54, col=DORADO, k=kb)

def esc_B(F, t, lt, e):
    fondo(F, t, 0.75)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.0)), dx=lerp(-20, 20, eio(lt / dur)))
    piso3d(F, t, k=back(lt / 0.4))
    # el cubo se escapa en zigzag; la espada corta el aire y falla
    cx = W / 2 + 260 * math.sin(lt * 2.2); cy = 1050 + 40 * math.cos(lt * 3)
    cubo(F, cx, cy, 1.0, t, k=back((t - tw(1, "espada")) / 0.35))
    tc = tw(1, "caos")
    ciclo = (lt * 1.4) % 1
    espada(F, W / 2 - 40, 1420, 1.0, lerp(-1.1, 1.0, ease(ciclo)))
    if ciclo < 0.35: trazo(F, W / 2 - 300, 1050, W / 2 + 260, 1150, ciclo / 0.35, col=BLANCO)
    F.restore()
    k3 = back((t - tw(1, "3D")) / 0.35)
    if k3 > 0 and t < tc: chip(F, W / 2, 470, "ESPADA EN 3D", 72, col=CIANF, k=k3)
    kc = back((t - tc) / 0.3)
    if kc > 0: chip(F, W / 2, 470, "UN CAOS", 100, col=ROJO, k=kc)
    k9 = back(lt / 0.35)
    if k9 > 0: chipb(F, 1640, "AÑOS 90", 48, col=DORADO, k=k9)

def esc_C(F, t, lt, e):
    fondo(F, t, 0.7)
    dur = e["fin"] - e["ini"]
    tg = tw(2, "girabas"); tn = tw(2, "estaba")
    giro = 2.4 * ease((t - tg) / 1.4)
    F.save(); F.cam(zoom=1.05, rot=giro * 0.35)
    piso3d(F, t, giro=giro)
    a = 1 - ease((t - tn + 0.3) / 0.4)
    cubo(F, W / 2 + 120, 1020, 1.0, t, a=a)
    if a < 0.9: chispa(F, W / 2 + 120, 1020, (t - tn + 0.1) / 0.6, col=hx("9B6BFF"), n=12)
    F.restore()
    for i in range(5):
        ki = back((t - tg - 0.25 * i) / 0.35)
        if ki > 0:
            ang = t * 1.5 + i * 1.26
            texto(F.c, "?", W / 2 + 120 + 300 * math.cos(ang), 1020 + 230 * math.sin(ang), 90 * min(1, ki), (*DORADO[:3], 1), "Black")
    ka = back(lt / 0.35)
    if t < tg: chip(F, W / 2, 470, "APUNTAS", 84, col=CIANF, k=ka)
    elif t < tn: chip(F, W / 2, 470, "GIRAS LA CÁMARA", 66, col=CIANF, k=back((t - tg) / 0.3))
    else: chip(F, W / 2, 470, "¿Y EL ENEMIGO?", 76, col=ROJO, k=back((t - tn) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, 0.85, deriva=-30 * lt)
    dur = e["fin"] - e["ini"]
    tk = tw(3, "Kioto"); tc = tw(3, "cine")
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / dur)), cx=W / 2 + 20 * eio(lt / dur))
    pergamino(F, W / 2, 960, 760, 580, t, k=back(lt / 0.4), pin=ease((t - tk + 0.1) / 0.4))
    toril(F, 830, 1440, 0.55, k=back((t - tw(3, "paseo")) / 0.35))
    claqueta(F, 820, 690, 0.75, abre=0.5 + 0.5 * math.sin(t * 7) if t > tc else 0.0, k=back((t - tc) / 0.35))
    F.restore()
    kp = back((t - tw(3, "equipo")) / 0.35)
    if kp > 0 and t < tc: chip(F, W / 2, 470, "DE PASEO", 84, col=DORADO, k=kp)
    if t >= tc: chip(F, W / 2, 470, "PARQUE DE CINE", 72, col=DORADO, k=back((t - tc) / 0.3))

def esc_E(F, t, lt, e):
    fondo(F, t, 0.6)
    tp = tw(4, "película"); ts = tw(4, "show")
    abre = ease((t - ts + 0.4) / 0.9)
    F.save(); F.cam(zoom=lerp(1.06, 1.0, ease(lt / 1.2)))
    if abre > 0.05:
        ninja(F, 380, 1180, 1.0, t, salto=60 * abs(math.sin(t * 3)), banda=ROJO)
        ninja(F, 700, 1180, 1.0, t + 0.5, salto=60 * abs(math.sin(t * 3 + 1.5)), banda=DORADO, col=(0.17, 0.14, 0.34), espejo=-1)
    escenario(F, t, abre, foco=abre)
    F.restore()
    kp = back((t - tp) / 0.35)
    if kp > 0 and t < ts:
        claqueta(F, W / 2, 900, 1.0, 0.0, k=kp)
        c = F.c; c.save(); c.translate(W / 2, 900); c.rotate(0.6); c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(26)
        c.move_to(-220 * kp, 0); c.line_to(220 * kp, 0); c.stroke(); c.restore()
        chip(F, W / 2, 470, "NO ERA UNA PELÍCULA", 60, col=PAPEL, k=kp)
    if t >= ts: chip(F, W / 2, 470, "SHOW DE NINJAS", 74, col=hx("FF6A4D"), k=back((t - ts) / 0.3))

def esc_F(F, t, lt, e):
    # el cambio visual más fuerte: escenario a oscuras, un foco, la cadena sale disparada y los amarra
    c = F.c; c.set_source_rgba(0.03, 0.02, 0.06, 1); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    tl = tw(5, "lanzó"); ta = tw(5, "amarrado")
    gira = ease((t - ta) / 0.6) * (t - ta) * 1.6 if t > ta else 0.0
    F.save(); F.cam(zoom=lerp(1.25, 1.0, ease(lt / 0.8)) + 0.04 * math.sin(t * 10) * (1 if ta < t < ta + 0.4 else 0))
    F.g.set_source(rgrad(W / 2, 1300, 0, 520, [(0, (1, 0.93, 0.75, 0.16)), (1, (1, 0.9, 0.6, 0))])); F.g.arc(W / 2, 1300, 520, 0, 6.3); F.g.fill()
    c.set_source_rgba(1, 0.95, 0.85, 0.10); c.move_to(W / 2 - 80, 200); c.line_to(W / 2 + 80, 200); c.line_to(W / 2 + 480, 1450); c.line_to(W / 2 - 480, 1450); c.close_path(); c.fill()
    r = 230; cx, cy = W / 2, 1130
    a1 = math.pi + gira; a2 = gira
    x1, y1 = cx + r * math.cos(a1), cy + 60 * math.sin(a1); x2, y2 = cx + r * math.cos(a2), cy + 60 * math.sin(a2)
    p = ease((t - tl) / 0.7)
    cadena(F, x1 + 60, y1 - 210, x2 - 60, y2 - 210, t, p=p, vib=0.3 if t > ta else 1.0)
    ninja(F, x1, y1, 1.1, t, banda=ROJO)
    ninja(F, x2, y2, 1.1, t + 0.4, banda=DORADO, col=(0.17, 0.14, 0.34), espejo=-1)
    if ta < t < ta + 0.7: chispa(F, x2 - 60, y2 - 210, (t - ta) / 0.7, col=DORADO, n=14)
    F.restore()
    kc = back((t - tw(5, "cadena")) / 0.35)
    if kc > 0 and t < ta: chip(F, W / 2, 470, "UNA CADENA", 84, col=DORADO, k=kc)
    if t >= ta: chip(F, W / 2, 470, "AMARRADOS", 96, col=DORADO, k=back((t - ta) / 0.3))
    kr = back((t - tw(5, "rival")) / 0.35)
    if kr > 0: chipb(F, 1460, "UNO CONTRA UNO", 52, col=hx("FF6A4D"), k=kr)

def esc_G(F, t, lt, e):
    fondo(F, t, 0.75)
    dur = e["fin"] - e["ini"]
    ti = tw(6, "invisible"); tz = tw(6, "Z"); tu = tw(6, "solo")
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / dur)))
    piso3d(F, t, k=1.0)
    ex, ey = 760, 960
    cubo(F, ex, ey, 1.0, t)
    cubo(F, 300, 880, 0.6, t + 1, col=hx("5A4BA8"), a=1 - 0.6 * ease((t - tu) / 0.4))
    cubo(F, 520, 760, 0.5, t + 2, col=hx("5A4BA8"), a=1 - 0.6 * ease((t - tu) / 0.4))
    vis = 1 - 0.85 * ease((t - ti) / 0.8)
    cadena(F, 470, 1240, ex - 40, ey + 40, t, p=1.0, a=vis, vib=0.4, col=DORADO if vis > 0.5 else CIANF)
    espada(F, 430, 1440, 0.75, 0.35 + 0.08 * math.sin(t * 3))
    km = back((t - tz) / 0.35)
    if km > 0: mira(F, ex, ey - 10, 120 * km, col=hx("FF6A4D"), giro=t * 1.5)
    F.restore()
    kc = back(lt / 0.35)
    if t < ti: chip(F, W / 2, 470, "ESA CADENA", 80, col=DORADO, k=kc)
    elif t < tz: chip(F, W / 2, 470, "PERO INVISIBLE", 76, col=CIANF, k=back((t - ti) / 0.3))
    else: chip(F, W / 2, 470, "FIJADO CON Z", 86, col=hx("FF6A4D"), k=back((t - tz) / 0.3))
    if km > 0: chipb(F, 1660, "UN SOLO ENEMIGO", 48, col=DORADO, k=back((t - tu) / 0.35))

def gesto_zelda(t):
    if tw(2, "estaba") - 0.1 <= t < ini(3) or tw(4, "show") <= t < ini(5) or tw(5, "amarrado") <= t < ini(6) + 0.3: return "wow"
    if tw(2, "girabas") <= t < tw(2, "estaba"): return "duda"
    return "feliz"
usar_gestos(gesto_zelda)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("whoosh", 0.02, 0.2), ("ding", tw(0, "ninjas"), 0.22, 1568),
            ("pop", tw(1, "espada"), 0.18, 900), ("whoosh", tw(1, "3D"), 0.18), ("buzz", tw(1, "caos"), 0.14),
            ("pop", tw(2, "Apuntabas"), 0.16, 1000), ("whoosh", tw(2, "girabas"), 0.22), ("pop", tw(2, "estaba"), 0.2, 600),
            ("pop", tw(3, "paseo"), 0.18, 1100), ("pop", tw(3, "cine"), 0.18, 900), ("ding", tw(3, "Kioto"), 0.2, 1318),
            ("buzz", tw(4, "película"), 0.12), ("whoosh", tw(4, "show") - 0.3, 0.2), ("ding", tw(4, "ninjas"), 0.2, 1568),
            ("whoosh", tw(5, "lanzó"), 0.24), ("boom", tw(5, "amarrado"), 0.18), ("ding", tw(5, "rival"), 0.18, 1318),
            ("whoosh", tw(6, "invisible"), 0.18), ("ding", tw(6, "Z"), 0.22, 1760), ("pop", tw(6, "solo"), 0.18, 1200),
            ("pop", tw(7, "fijas"), 0.18, 1100), ("ding", tw(7, "ninja"), 0.22, 1568)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
