"""Short Pixel Diario 2026-11-29 — Eggman casi fue el héroe de Sonic.
Guion de la cola (shorts/cola/2026-11-25-2-eggman-casi-fue-sonic.md en pixel-diario-shorts), adaptado al motor.
Nada de dibujar a Sonic, a Eggman ni logos: bigote suelto, bola azul con púas genérica, hojas de bocetos con
siluetas geométricas, cápsula-huevo genérica. Paleta "estudio de dibujo de noche": azul tinta + papel + ámbar + rojo.
Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Eggman, el villano de Sonic, casi fue el héroe del juego.", "Égman, el villano de Sónic, casi fue el héroe del juego.", 0.98),
 ("B", "Sega buscaba una mascota para pelear con Mario.", "Séga buscaba una mascota para pelear con Mario.", 1.05),
 ("C", "Naoto Ohshima dibujó varios candidatos: un armadillo, un perro…", "Naoto Oshima dibujó varios candidatos: un armadillo, un perro...", 1.05),
 ("C", "y un señor gruñón con bigote.", "y un señor gruñón con bigote.", 1.0),
 ("D", "Pero ganó un erizo azul. Y eso no es lo más raro.", "Pero ganó un erizo azul. Y eso no es lo más raro.", 1.05),
 ("E", "¿Por qué el erizo? Porque podía hacerse bolita y rodar contra los enemigos.", "¿Por qué el erizo? Porque podía hacerse bolita y rodar contra los enemigos.", 1.05),
 ("F", "Y el señor del bigote… no se fue.", "Y el señor del bigote... no se fue.", 1.0),
 ("G", "Lo convirtieron en el villano.", "Lo convirtieron en el villano.", 1.0),
 ("H", "El héroe que perdió ahora te persigue en cada juego.", "El héroe que perdió ahora te persigue en cada juego.", 1.02),
]
preparar(SEG)
GANCHO["texto"] = "EL VILLANO ERA HÉROE"
GANCHO["resalta"] = ["HÉROE"]
GANCHO["col"] = hx("FFB547")

TINTA, PAPEL, AMB, ROJO, AZUL, CAFE = hx("1B2A4A"), hx("F3E9D2"), hx("FFB547"), hx("FF5A4E"), hx("3D8BFF"), hx("6B3E22")

# ---------- fondo: mesa de dibujo de noche, lámpara cálida y hojas flotando ----------
rngh = np.random.default_rng(29)
HOJAS = [(rngh.uniform(-60, W + 60), rngh.uniform(0, H), rngh.uniform(50, 110), rngh.uniform(0, 6.3), rngh.uniform(8, 22)) for _ in range(26)]
POLVO = [(rngh.uniform(0, W), rngh.uniform(0, H), rngh.uniform(1.5, 4), rngh.uniform(0, 6)) for _ in range(120)]
def fondo(F, t, lampara=1.0):
    c = F.c
    c.set_source(rgrad(W * 0.62, 420, 60, 1500, [(0, hx("3A4E78")), (0.5, hx("1A2744")), (1, hx("0A1020"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # cuadrícula de papel milimétrico muy tenue
    c.set_source_rgba(0.6, 0.75, 1, 0.06); c.set_line_width(1.5)
    off = (t * 14) % 60
    for i in range(-1, W // 60 + 2):
        c.move_to(i * 60 + off, 0); c.line_to(i * 60 + off, H); c.stroke()
    for j in range(-1, H // 60 + 2):
        c.move_to(0, j * 60 + off * 0.5); c.line_to(W, j * 60 + off * 0.5); c.stroke()
    # hojas sueltas que caen despacio, girando
    for x, y, s, ph, v in HOJAS:
        yy = (y + t * v) % (H + 200) - 100; xx = x + 30 * math.sin(t * 0.6 + ph)
        c.save(); c.translate(xx, yy); c.rotate(ph + 0.3 * math.sin(t * 0.8 + ph))
        c.rectangle(-s / 2, -s * 0.65, s, s * 1.3); c.set_source_rgba(*PAPEL[:3], 0.07); c.fill()
        c.restore()
    for x, y, s, ph in POLVO:
        a = 0.2 + 0.2 * math.sin(t * 2 + ph); yy = (y - t * 12 * s) % H
        F.g.set_source_rgba(*AMB[:3], a * 0.7 * lampara); F.g.arc(x, yy, s, 0, 6.3); F.g.fill()
    # luz de lámpara
    F.g.set_source(rgrad(W * 0.62, 380, 10, 700, [(0, (1, 0.75, 0.4, 0.22 * lampara)), (1, (1, 0.75, 0.4, 0))]))
    F.g.rectangle(0, 0, W, H); F.g.fill()

# ---------- objetos genéricos ----------
def bigote(F, x, y, s, t, k=1.0, col=CAFE, rot=0.0):
    """bigote suelto (sin cara): dos curvas gruesas que se mueven como resorte"""
    if k <= 0.01: return
    rebote = 1 + 0.08 * math.sin(t * 7)
    for cc, a in ((F.c, 1), (F.g, 0.35)):
        cc.save(); cc.translate(x, y); cc.rotate(rot + 0.05 * math.sin(t * 5)); cc.scale(s * k, s * k * rebote)
        for lado in (-1, 1):
            cc.move_to(0, -10)
            cc.curve_to(lado * 60, -60, lado * 150, -40, lado * 190, 10)
            cc.curve_to(lado * 215, 40, lado * 240, 20, lado * 250, -10)
            cc.curve_to(lado * 245, 60, lado * 190, 80, lado * 140, 60)
            cc.curve_to(lado * 90, 45, lado * 40, 30, 0, 20)
            cc.close_path()
        if cc is F.c:
            cc.set_source(lgrad(0, -60, 0, 80, [(0, tuple(min(1, v * 1.5) for v in col[:3]) + (1,)), (1, tuple(v * 0.6 for v in col[:3]) + (1,))]))
            cc.fill_preserve(); cc.set_source_rgba(0.08, 0.04, 0.02, 1); cc.set_line_width(6); cc.stroke()
        else:
            cc.set_source_rgba(1, 0.6, 0.3, a); cc.fill()
        cc.restore()

def bola_puas(F, x, y, r, rot, k=1.0):
    """bola azul con púas, sin ojos ni zapatos"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    n = 9
    c.move_to(r, 0)
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n; a2 = a0 + 2 * math.pi / n
        c.line_to(math.cos(a1) * r * 1.38, math.sin(a1) * r * 1.38); c.line_to(math.cos(a2) * r, math.sin(a2) * r)
    c.close_path()
    c.set_source(rgrad(-r * 0.3, -r * 0.3, r * 0.1, r * 1.4, [(0, hx("7FB6FF")), (1, hx("1B4FC0"))])); c.fill_preserve()
    c.set_source_rgba(0.04, 0.08, 0.25, 1); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.25); c.arc(-r * 0.3, -r * 0.35, r * 0.28, 0, 6.3); c.fill()
    c.restore()
    F.g.set_source_rgba(0.3, 0.6, 1, 0.45 * k); F.g.arc(x, y, r * 1.3, 0, 6.3); F.g.fill()

def hoja(F, x, y, w, h, rot, k, dibujo, t, etiqueta=None):
    """hoja de bocetos con una silueta geométrica dibujada en tinta azul"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-w / 2 + 12, -h / 2 + 16, w, h); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("FBF4E3")), (1, hx("E7D9BB"))])); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
    c.set_source_rgba(0.55, 0.7, 0.95, 0.35); c.set_line_width(2)
    for i in range(1, 9): c.move_to(-w / 2, -h / 2 + i * h / 9); c.line_to(w / 2, -h / 2 + i * h / 9); c.stroke()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if dibujo == "armadillo":
        c.save(); c.scale(1, 0.62); c.arc(0, 10, w * 0.3, math.pi, 2 * math.pi); c.restore(); c.stroke()
        for i in range(-2, 3): c.move_to(i * w * 0.1, 6); c.line_to(i * w * 0.08, -w * 0.16); c.stroke()
        c.move_to(-w * 0.3, 6); c.line_to(w * 0.3, 6); c.stroke()
        c.move_to(w * 0.3, 6); c.line_to(w * 0.4, -10); c.stroke()
    elif dibujo == "perro":
        rrect(c, -w * 0.25, -h * 0.05, w * 0.42, h * 0.2, 20); c.stroke()
        c.arc(w * 0.24, -h * 0.1, w * 0.1, 0, 6.3); c.stroke()
        c.move_to(w * 0.2, -h * 0.17); c.line_to(w * 0.16, -h * 0.26); c.stroke()
        for dx in (-0.2, -0.08, 0.04, 0.12): c.move_to(w * dx, h * 0.15); c.line_to(w * dx, h * 0.26); c.stroke()
        c.move_to(-w * 0.25, -h * 0.02); c.line_to(-w * 0.36, -h * 0.12); c.stroke()
    c.restore()
    if dibujo == "bigote":
        bigote(F, x, y, 0.55 * k, t, rot=rot)
    if etiqueta:
        texto(F.c, etiqueta, x, y + h / 2 * k + 50, 40, (*PAPEL[:3], k), "Black")

def guante(F, x, y, s, lado, k=1.0):
    """guante de box genérico (círculo rojo con puño)"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k * lado, s * k)
    rrect(c, -150, -30, 70, 90, 16); c.set_source_rgba(*PAPEL[:3], 1); c.fill()
    c.arc(0, 0, 100, 0, 6.3); c.set_source(rgrad(-30, -30, 10, 120, [(0, hx("FF8A7A")), (1, hx("B3241C"))])); c.fill()
    c.arc(55, 35, 45, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3); c.arc(-25, -40, 30, 0, 6.3); c.fill()
    c.restore()
    F.g.set_source_rgba(1, 0.35, 0.3, 0.35 * k); F.g.arc(x, y, 110 * s, 0, 6.3); F.g.fill()

def capsula(F, x, y, s, t, k=1.0):
    """cápsula-huevo genérica flotando (máquina sin marca)"""
    if k <= 0.01: return
    fl = 14 * math.sin(t * 3)
    c = F.c; c.save(); c.translate(x, y + fl); c.scale(s * k, s * k)
    c.save(); c.scale(1, 1.25); c.arc(0, 0, 150, 0, 6.3); c.restore()
    c.set_source(lgrad(-150, -190, 150, 190, [(0, hx("D9DEE8")), (1, hx("6E7894"))])); c.fill()
    c.save(); c.scale(1, 0.55); c.arc(0, -120, 110, math.pi, 2 * math.pi); c.restore()
    c.set_source_rgba(0.5, 0.85, 1, 0.55); c.fill()
    c.set_source_rgba(*ROJO[:3], 1); rrect(c, -160, 30, 320, 34, 12); c.fill()
    for i in range(3):
        on = 0.5 + 0.5 * math.sin(t * 6 + i * 2)
        c.set_source_rgba(*AMB[:3], 0.4 + 0.6 * on); c.arc(-60 + i * 60, 110, 14, 0, 6.3); c.fill()
    c.restore()
    F.g.set_source_rgba(1, 0.5, 0.3, 0.6); F.g.arc(x, y + fl + 205 * s * k, 70 * s * k, 0, 6.3); F.g.fill()

def sello(F, x, y, s, txt, k, col=ROJO, rot=-0.18):
    if k <= 0.01: return
    kk = 1 + 1.6 * (1 - min(1, k))   # cae desde grande
    for cc, a in ((F.c, 1), (F.g, 0.6)):
        cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(kk, kk)
        font(cc, s); w = cc.text_extents(txt).x_advance + s * 0.6
        rrect(cc, -w / 2, -s * 0.75, w, s * 1.5, 18); cc.set_source_rgba(*col[:3], a * min(1, k)); cc.set_line_width(10); cc.stroke()
        texto(cc, txt, 0, 0, s, (*col[:3], a * min(1, k)))
        cc.restore()

def bolos(F, x0, y, t0, t, n=5):
    for i in range(n):
        x = x0 + i * 85
        caida = ease((t - t0 - i * 0.06) / 0.35)
        ang = caida * (1.3 + 0.2 * i) * (1 if i % 2 else -1)
        c = F.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(1.4, 1.4)
        c.save(); c.scale(1, 1.9); c.arc(0, -38, 24, 0, 6.3); c.restore()
        c.set_source_rgba(*PAPEL[:3], 1); c.fill()
        c.set_source_rgba(*ROJO[:3], 1); c.rectangle(-18, -110, 36, 10); c.fill()
        c.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.07, eio(lt / dur)), cx=W / 2 + lerp(-30, 30, eio(lt / dur)))
    corona(F, W / 2, 1150, 2.1, 1.0)
    bigote(F, W / 2, 975 + 20 * math.sin(t * 4), 1.15, t)
    destellos(F, W / 2, 1080, t, n=12, rad=380, k=0.8, col=AMB)
    F.restore()
    chip(F, W / 2, 1310, "HÉROE", 60, col=AMB, k=1 + 0.03 * math.sin(t * 3))
    if final:
        kv = back((t - tw(8, "persigue")) / 0.35)
        if kv > 0: chip(F, W / 2, 470, "EL HÉROE QUE PERDIÓ", 56, col=ROJO, k=kv)

def esc_B(F, t, lt, e):
    fondo(F, t)
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.2)), dx=lerp(40, 0, ease(lt / 1.2)))
    golpe = abs(math.sin(lt * 4.5))
    guante(F, W / 2 - 170 - 40 * golpe, 930, 1.0, 1, back(lt / 0.4))
    guante(F, W / 2 + 170 + 40 * golpe, 930, 1.0, -1, back((lt - 0.15) / 0.4))
    if golpe < 0.25: chispa(F, W / 2, 930, 1 - golpe * 4, col=AMB, n=14)
    F.restore()
    ks = back((t - tw(1, "Sega")) / 0.35)
    if ks > 0: chip(F, W / 2 - 230, 650, "SEGA", 70, col=AZUL, k=ks)
    km = back((t - tw(1, "Mario")) / 0.35)
    if km > 0: chip(F, W / 2 + 230, 650, "MARIO", 70, col=ROJO, k=km)
    kq = back((t - tw(1, "mascota")) / 0.35)
    if kq > 0: chipb(F, 1420, "SE BUSCA MASCOTA", 54, col=AMB, k=kq)

def esc_C(F, t, lt, e):
    fondo(F, t)
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / (e["fin"] - e["ini"]))), cy=lerp(H / 2, H / 2 + 30, eio(lt / 3)))
    kl = 1 - ease((t - tw(2, "armadillo")) / 0.3)
    if kl > 0:   # pila de hojas en blanco y un lápiz que garabatea mientras dice el nombre
        for i in range(4): hoja(F, W / 2 + (i - 1.5) * 26 * ease(lt / 0.6), 960 - i * 8, 380, 480, (i - 1.5) * 0.06 * ease(lt / 0.6), kl, None, t)
        px, py = W / 2 + 90 * math.sin(t * 9), 900 + 40 * math.sin(t * 13)
        for cc, a in ((F.c, 1), (F.g, 0.5)):
            cc.save(); cc.translate(px, py); cc.rotate(-0.7); cc.set_source_rgba(*AMB[:3], a * kl); cc.rectangle(0, -14, 260, 28); cc.fill()
            cc.set_source_rgba(*TINTA[:3], a * kl); cc.move_to(0, -14); cc.line_to(-40, 0); cc.line_to(0, 14); cc.close_path(); cc.fill(); cc.restore()
    ka = back((t - tw(2, "armadillo")) / 0.45)
    hoja(F, 330, 780 + (1 - min(1, max(0, ka))) * -500, 340, 420, -0.12, max(0, ka), "armadillo", t, "ARMADILLO")
    kp = back((t - tw(2, "perro")) / 0.45)
    hoja(F, 760, 830 + (1 - min(1, max(0, kp))) * -500, 340, 420, 0.1, max(0, kp), "perro", t, "PERRO")
    kb = back((t - tw(3, "bigote") + 0.25) / 0.45)
    if kb > 0:
        hoja(F, W / 2, 1000 + (1 - min(1, kb)) * -600, 520, 560, -0.04, kb, "bigote", t, "SEÑOR CON BIGOTE")
    F.restore()
    kn = ease((t - tw(2, "Naoto")) / 0.4)
    texto(F.c, "NAOTO OHSHIMA", W / 2, 440, 66, (*AMB[:3], kn), "Black")
    texto(F.g, "NAOTO OHSHIMA", W / 2, 440, 66, (*AMB[:3], 0.5 * kn), "Black")
    kc = ease((t - tw(2, "candidatos")) / 0.4)
    if kc > 0 and kb <= 0: texto(F.c, "candidatos a mascota", W / 2, 520, 44, (*PAPEL[:3], kc), "Bold")
    if kb > 0: chipb(F, 1440, "GRUÑÓN", 56, col=ROJO, k=kb)

def esc_D(F, t, lt, e):
    fondo(F, t)
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / (e["fin"] - e["ini"]))))
    tg = tw(4, "ganó")
    x = lerp(-150, W / 2, ease((t - tg + 0.3) / 0.9))
    bola_puas(F, x, 960, 150, (t - tg) * 7, 1.0)
    km = back((t - tw(4, "azul")) / 0.4)
    if km > 0:
        for cc, a in ((F.c, 1), (F.g, 0.6)):
            cc.save(); cc.translate(W / 2, 700); cc.scale(km, km)
            cc.set_source_rgba(*ROJO[:3], a); cc.move_to(-40, -150); cc.line_to(0, -60); cc.line_to(40, -150); cc.close_path(); cc.fill()
            cc.set_source(lgrad(0, -70, 0, 70, [(0, hx("FFE58A")), (1, hx("E89B2E"))])) if cc is F.c else cc.set_source_rgba(1, 0.8, 0.3, a)
            cc.arc(0, 0, 70, 0, 6.3); cc.fill()
            cc.restore()
        texto(F.c, "1", W / 2, 700, 80, (*TINTA[:3], min(1, km)), "Black")
    kx = ease((t - tw(4, "azul")) / 0.3)
    hoja(F, 250, 1210, 200, 240, -0.3, 0.8 * kx, "armadillo", t)
    hoja(F, 830, 1210, 200, 240, 0.3, 0.8 * kx, "perro", t)
    F.restore()
    if t >= tw(4, "azul"): chipb(F, 1440, "GANÓ EL ERIZO", 56, col=AZUL, k=back((t - tw(4, "azul")) / 0.35))
    kr = back((t - tw(4, "raro")) / 0.35)
    if kr > 0: chip(F, W / 2, 440, "Y ESO NO ES LO MÁS RARO", 50, col=AMB, k=kr)

def esc_E(F, t, lt, e):
    fondo(F, t, 0.6)
    tp = tw(5, "Porque")
    if t < tp:
        k = back(lt / 0.35)
        for cc, a in ((F.c, 1), (F.g, 0.7)):
            cc.save(); cc.translate(W / 2, 960); cc.rotate(0.08 * math.sin(t * 6)); cc.scale(k, k)
            texto(cc, "¿?", 0, 0, 420, (*AMB[:3], a), "Black"); cc.restore()
    else:
        F.save(); F.cam(zoom=lerp(1.05, 1.0, ease((t - tp) / 0.8)), dx=lerp(0, -40, eio((t - tp) / 3)))
        tr = tw(5, "rodar")
        x = lerp(150, 860, ease((t - tr + 0.2) / 1.0)) if t >= tr - 0.2 else 260
        kb = ease((t - tw(5, "bolita")) / 0.3)
        r = lerp(150, 105, kb)
        bola_puas(F, x, 1080, r, (t - tp) * (2 + 8 * kb), 1.0)
        bolos(F, 560, 1180, tr + 0.3, t)
        F.restore()
        kb2 = back((t - tw(5, "bolita")) / 0.35)
        if kb2 > 0: chip(F, W / 2, 470, "SE HACE BOLITA", 64, col=AZUL, k=kb2)
        ke = back((t - tw(5, "enemigos")) / 0.35)
        if ke > 0: chipb(F, 1440, "Y ATACA RODANDO", 54, col=AMB, k=ke)

def esc_F(F, t, lt, e):
    fondo(F, t, 0.4)
    F.save(); F.cam(zoom=lerp(1.15, 1.0, ease(lt / 1.4)))
    # el bigote se asoma desde abajo, despacio
    sube = ease((lt - 0.2) / 1.2)
    bigote(F, W / 2, lerp(1240, 980, sube), 1.0, t, col=hx("4A2A18"))
    F.restore()
    kn = back((t - tw(6, "no")) / 0.35)
    if kn > 0: chip(F, W / 2, 470, "NO SE FUE", 80, col=ROJO, k=kn)

def esc_G(F, t, lt, e):
    fondo(F, t, 0.5)
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / (e["fin"] - e["ini"]))), dx=lerp(30, -30, eio(lt / 2)))
    capsula(F, W / 2, 1020, 1.25, t, back(lt / 0.45))
    bigote(F, W / 2, 930, 0.62, t, col=hx("4A2A18"))
    F.restore()
    sello(F, W / 2 + 60, 1250, 62, "VILLANO", ease((t - tw(7, "villano")) / 0.25))

def gesto_eggman(t):
    if ini(5) <= t < tw(5, "Porque"): return "duda"
    if tw(4, "raro") - 0.3 <= t < ini(5) or ini(6) <= t < ini(8): return "wow"
    return "feliz"
usar_gestos(gesto_eggman)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("ding", tw(0, "héroe"), 0.2, 1568),
            ("boom", tw(1, "pelear") + 0.1, 0.16), ("pop", tw(1, "Sega"), 0.2, 900), ("pop", tw(1, "Mario"), 0.2, 1100),
            ("whoosh", tw(2, "armadillo"), 0.18), ("whoosh", tw(2, "perro"), 0.18), ("pop", tw(3, "bigote"), 0.25, 700),
            ("ding", tw(4, "azul"), 0.22, 1976), ("buzz", tw(4, "raro"), 0.12),
            ("pop", tw(5, "bolita"), 0.22, 1300), ("whoosh", tw(5, "rodar"), 0.2), ("boom", tw(5, "rodar") + 0.5, 0.18),
            ("buzz", tw(6, "no"), 0.14), ("boom", tw(7, "villano"), 0.25), ("ding", tw(8, "persigue"), 0.2, 2093)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
