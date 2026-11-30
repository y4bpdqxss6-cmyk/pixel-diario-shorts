"""Short Pixel Diario 2026-11-30 (mañana) — Mew se coló en Pokémon con solo 300 bytes.
Guion de la cola (shorts/cola/2026-11-30-1-mew-300-bytes.md). Nada de dibujar a Mew, Pokémon, Game Boy ni logos:
un cartucho gris genérico sin marca, una cajita de luz rosa, un celular genérico, una cuadrícula de memoria,
llaves y engranes genéricos, una esfera rosa de luz y un plano de producción.
Paleta "placa de circuito": verde azulado oscuro + cian + rosa chicle. Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Mew se metió en Pokémon Rojo ocupando solo 300 bytes.", "Miú se metió en Pókemon Rojo ocupando solo trescientos báits.", 0.98),
 ("B", "Para que te des una idea: una foto de tu celular pesa miles de veces más.", "Para que te des una idea: una foto de tu celular pesa miles de veces más.", 1.12),
 ("C", "El juego ya estaba terminado. En el cartucho no cabía nada más.", "El juego ya estaba terminado. En el cartucho no cabía nada más.", 1.08),
 ("D", "Pero antes de lanzarlo quitaron las herramientas de prueba… y quedó un hueco.", "Pero antes de lanzarlo quitaron las herramientas de prueba... y quedó un hueco.", 1.06),
 ("E", "Un hueco diminuto. Y eso no es lo más raro.", "Un hueco diminuto. Y eso no es lo más raro.", 1.05),
 ("F", "Un programador, Shigeki Morimoto, metió ahí a Mew casi como una broma, al final de todo.", "Un programador, Shiguéki Morimoto, metió ahí a Miú casi como una broma, al final de todo.", 1.06),
 ("G", "Nadie lo había planeado.", "Nadie lo había planeado.", 1.0),
 ("H", "Así que el Pokémon más buscado… vive en el espacio que sobró: 300 bytes.", "Así que el Pókemon más buscado... vive en el espacio que sobró: trescientos báits.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "SOLO 300 BYTES"
GANCHO["resalta"] = ["300"]
GANCHO["col"] = hx("FF5FC8")

ROSA, CIANC, VERDEP, AMAR, BLANCO, GRIS, ROJO = hx("FF5FC8"), hx("3FF0E0"), hx("0B2A2C"), hx("FFD84A"), hx("F2FFFD"), hx("9AA7AE"), hx("FF4D5E")

# ---------- fondo: placa de circuito con pistas y pulsos de luz ----------
rng = np.random.default_rng(3011)
PISTAS = []
for _ in range(26):
    x, y = rng.uniform(0, W), rng.uniform(0, H); pts = [(x, y)]
    for _ in range(4):
        if rng.random() < 0.5: x += rng.choice([-1, 1]) * rng.uniform(80, 260)
        else: y += rng.choice([-1, 1]) * rng.uniform(80, 260)
        pts.append((x, y))
    PISTAS.append((pts, rng.uniform(0, 6.3)))
MOTAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.2, 3.5), rng.uniform(0, 6.3)) for _ in range(90)]
def fondo(F, t, oscuro=1.0, deriva=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("061416")), (0.5, hx("0B2A2C")), (1, hx("071A1C"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    c.save(); c.translate(0, deriva)
    c.set_source_rgba(0.15, 0.4, 0.4, 0.10); c.set_line_width(1.5)
    for i in range(0, W + 1, 60): c.move_to(i, -400); c.line_to(i, H + 400)
    for j in range(-400, H + 400, 60): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    for pts, ph in PISTAS:
        c.set_source_rgba(0.2, 0.55, 0.52, 0.35); c.set_line_width(5)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
        for p in (pts[0], pts[-1]):
            c.set_source_rgba(0.3, 0.7, 0.65, 0.5); c.arc(p[0], p[1], 9, 0, 6.3); c.fill()
        # pulso de luz que recorre la pista
        u = ((t * 0.35 + ph) % 1) * (len(pts) - 1); k = int(u); f = u - k
        px = lerp(pts[k][0], pts[k + 1][0], f); py = lerp(pts[k][1], pts[k + 1][1], f)
        F.g.set_source_rgba(*CIANC[:3], 0.7); F.g.arc(px, py + deriva, 7, 0, 6.3); F.g.fill()
    c.restore()
    for x, y, s, ph in MOTAS:
        a = 0.25 + 0.25 * math.sin(t * 2.5 + ph)
        F.g.set_source_rgba(*ROSA[:3], a * 0.6); F.g.arc(x + 14 * math.sin(t * 0.7 + ph), (y - t * 18 * s) % H, s, 0, 6.3); F.g.fill()
    if oscuro < 1:
        c.set_source_rgba(0, 0, 0, 1 - oscuro); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- objetos genéricos ----------
def cajita(F, x, y, s, t, a=1.0):
    """cajita de luz rosa diminuta que parpadea"""
    if a <= 0.01: return
    p = 0.75 + 0.25 * math.sin(t * 7)
    F.g.set_source(rgrad(x, y, 0, 70 * s, [(0, (*ROSA[:3], 0.9 * a * p)), (1, (*ROSA[:3], 0))])); F.g.arc(x, y, 70 * s, 0, 6.3); F.g.fill()
    F.c.set_source_rgba(1, 0.85, 0.95, a); rrect(F.c, x - 13 * s, y - 13 * s, 26 * s, 26 * s, 5 * s); F.c.fill()
    F.c.set_source_rgba(*ROSA[:3], a); F.c.set_line_width(4 * s); rrect(F.c, x - 13 * s, y - 13 * s, 26 * s, 26 * s, 5 * s); F.c.stroke()

def cartucho(F, x, y, s, t, giro=0.0, k=1.0, interior=False, caja=True):
    """cartucho gris genérico sin marca; giro = ángulo de giro 3D (se simula con la escala horizontal)"""
    if k <= 0.01: return
    c = F.c; sx = math.cos(giro); frente = sx >= 0
    c.save(); c.translate(x, y); c.scale(s * k * max(0.06, abs(sx)), s * k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -190 + 18, -230 + 24, 380, 470, 30); c.fill()
    c.set_source(lgrad(-190, -230, 190, 240, [(0, hx("C9D0D4")), (0.6, hx("8E979D")), (1, hx("5E676D"))]))
    c.move_to(-190, -200); c.line_to(150, -230); c.line_to(190, -190); c.line_to(190, 240); c.line_to(-190, 240); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18)
    for j in range(4): c.rectangle(-150, -205 + j * 18, 300, 7); c.fill()
    if frente:
        c.set_source_rgba(0.1, 0.12, 0.14, 1); rrect(c, -140, -110, 280, 250, 18); c.fill()   # etiqueta vacía
        c.set_source(lgrad(0, -110, 0, 140, [(0, hx("1D3F45")), (1, hx("0D2226"))])); rrect(c, -128, -98, 256, 226, 12); c.fill()
        for i in range(6):
            c.set_source_rgba(0.25, 0.75, 0.7, 0.35); c.rectangle(-110, -70 + i * 34, 220, 14); c.fill()
    for i in range(9):
        c.set_source_rgba(0.85, 0.7, 0.3, 1); c.rectangle(-160 + i * 36, 205, 22, 35); c.fill()   # contactos
    c.restore()
    if frente and caja: cajita(F, x + 70 * s * k * sx, y + 60 * s * k, s * k, t)

def celular(F, x, y, s, k=1.0, t=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -150 + 14, -280 + 18, 300, 560, 44); c.fill()
    c.set_source_rgba(0.12, 0.13, 0.16, 1); rrect(c, -150, -280, 300, 560, 44); c.fill()
    # foto genérica: cielo, sol y montañas
    c.save(); rrect(c, -132, -250, 264, 500, 30); c.clip()
    c.set_source(lgrad(0, -250, 0, 250, [(0, hx("62B8FF")), (0.6, hx("FFC3E6")), (1, hx("FF9B6B"))])); c.paint()
    c.set_source_rgba(1, 0.95, 0.6, 1); c.arc(60, -90, 50, 0, 6.3); c.fill()
    c.set_source_rgba(0.25, 0.35, 0.5, 1); c.move_to(-140, 250); c.line_to(-60, 20); c.line_to(20, 140); c.line_to(90, 40); c.line_to(150, 250); c.close_path(); c.fill()
    c.restore()
    c.restore()

def barra_tam(F, x0, y, largo, alto, col, etiqueta, k=1.0, etq_dentro=True):
    if k <= 0.01 or largo <= 0: return
    c = F.c
    c.set_source_rgba(*col[:3], 0.95); rrect(c, x0, y - alto / 2, max(alto, largo), alto, alto / 2); c.fill()
    F.g.set_source_rgba(*col[:3], 0.5); rrect(F.g, x0, y - alto / 2, max(alto, largo), alto, alto / 2); F.g.fill()
    if etiqueta: texto(c, etiqueta, x0 + 20 if etq_dentro else x0 + max(alto, largo) + 20, y, 44, (0.03, 0.08, 0.1, 1) if etq_dentro else (*BLANCO[:3], 1), "Black", ancla="l")

GC, GR, CEL = 12, 13, 52   # cuadrícula de memoria
GX0, GY0 = W / 2 - GC * CEL / 2, 940 - GR * CEL / 2
HUECO = (8, 3)   # celda del hueco (columna, fila)
COLS_MEM = [hx("3FF0E0"), hx("7C6BFF"), hx("FFD84A"), hx("3BE38A"), hx("FF8A5B")]
def memoria(F, t, llena=1.0, hueco=0.0, herr=0.0, brillo_hueco=0.0, k=1.0):
    """cuadrícula del cartucho por dentro; herr = celdas de 'herramientas' (blancas) que se van"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(W / 2, 940); c.scale(k, k); c.translate(-W / 2, -940)
    c.set_source_rgba(0.02, 0.06, 0.07, 0.92); rrect(c, GX0 - 30, GY0 - 30, GC * CEL + 60, GR * CEL + 60, 26); c.fill()
    c.set_source_rgba(*CIANC[:3], 0.6); c.set_line_width(4); rrect(c, GX0 - 30, GY0 - 30, GC * CEL + 60, GR * CEL + 60, 26); c.stroke()
    n = GC * GR
    for idx in range(n):
        i, j = idx % GC, idx // GC
        if idx / n > llena: continue
        x, y = GX0 + i * CEL, GY0 + j * CEL
        es_herr = (i in (7, 8, 9) and j in (2, 3, 4))
        if (i, j) == HUECO and hueco > 0:
            if brillo_hueco > 0:
                F.g.set_source_rgba(*ROSA[:3], 0.6 * brillo_hueco); F.g.rectangle(x - 6, y - 6, CEL + 12, CEL + 12); F.g.fill()
            c.set_source_rgba(0, 0, 0, 1); c.rectangle(x + 4, y + 4, CEL - 8, CEL - 8); c.fill()
            c.set_source_rgba(*ROSA[:3], 0.4 + 0.6 * brillo_hueco); c.set_line_width(3); c.rectangle(x + 4, y + 4, CEL - 8, CEL - 8); c.stroke()
            continue
        if es_herr and herr < 1:
            a = 1 - herr
            c.set_source_rgba(0.95, 0.95, 0.95, a); c.rectangle(x + 4, y + 4, CEL - 8, CEL - 8); c.fill()
            continue
        if es_herr: col = COLS_MEM[(i * 7 + j * 3) % 5]
        else: col = COLS_MEM[(i * 7 + j * 3) % 5]
        pul = 0.8 + 0.2 * math.sin(t * 3 + i * 0.7 + j)
        c.set_source_rgba(*(v * pul for v in col[:3]), 1); c.rectangle(x + 4, y + 4, CEL - 8, CEL - 8); c.fill()
    c.restore()

def llave(F, x, y, s, rot, a=1.0):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(0.85, 0.88, 0.9, a); rrect(c, -14, -10, 140, 28, 12); c.fill()
    c.arc(-20, 4, 38, 0, 6.3); c.fill(); c.set_source_rgba(0.04, 0.12, 0.13, a); c.rectangle(-60, -6, 40, 20); c.fill()
    c.restore()

def engrane(F, x, y, r, rot, col=AMAR, a=1.0):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(*col[:3], a)
    for i in range(8):
        c.save(); c.rotate(i * 6.283 / 8); c.rectangle(-r * 0.18, -r * 1.25, r * 0.36, r * 0.5); c.fill(); c.restore()
    c.arc(0, 0, r, 0, 6.3); c.fill(); c.set_source_rgba(0.04, 0.12, 0.13, a); c.arc(0, 0, r * 0.4, 0, 6.3); c.fill()
    c.restore()

def esfera(F, x, y, r, t, k=1.0):
    """esfera rosa de luz genérica"""
    if k <= 0.01: return
    F.g.set_source(rgrad(x, y, 0, r * 2.6 * k, [(0, (*ROSA[:3], 0.8)), (1, (*ROSA[:3], 0))])); F.g.arc(x, y, r * 2.6 * k, 0, 6.3); F.g.fill()
    F.c.set_source(rgrad(x - r * 0.3, y - r * 0.3, 0, r * k, [(0, (1, 0.95, 1, 1)), (0.6, (*ROSA[:3], 1)), (1, (0.7, 0.2, 0.55, 1))])); F.c.arc(x, y, r * k, 0, 6.3); F.c.fill()
    for i in range(6):
        a = t * 2 + i * 1.047
        F.g.set_source_rgba(1, 0.8, 0.95, 0.8); F.g.arc(x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a), 5, 0, 6.3); F.g.fill()

def reloj(F, x, y, r, ang, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0.04, 0.1, 0.12, 0.95); c.arc(0, 0, r, 0, 6.3); c.fill()
    c.set_source_rgba(*CIANC[:3], 1); c.set_line_width(8); c.arc(0, 0, r, 0, 6.3); c.stroke()
    for i in range(12):
        a = i * 6.283 / 12; c.move_to(r * 0.8 * math.cos(a), r * 0.8 * math.sin(a)); c.line_to(r * 0.92 * math.cos(a), r * 0.92 * math.sin(a))
    c.set_line_width(5); c.stroke()
    c.set_source_rgba(*ROSA[:3], 1); c.set_line_width(9); c.move_to(0, 0); c.line_to(r * 0.7 * math.sin(ang), -r * 0.7 * math.cos(ang)); c.stroke()
    c.set_source_rgba(*BLANCO[:3], 1); c.set_line_width(7); c.move_to(0, 0); c.line_to(0, -r * 0.5); c.stroke()
    c.restore()

def plano(F, x, y, w, h, k=1.0, tacha=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-0.04)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 14, -h / 2 + 18, w, h, 16); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("1D4FA0")), (1, hx("123A7A"))])); rrect(c, -w / 2, -h / 2, w, h, 16); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2)
    for i in range(-int(w / 2), int(w / 2), 40): c.move_to(i, -h / 2); c.line_to(i, h / 2)
    for j in range(-int(h / 2), int(h / 2), 40): c.move_to(-w / 2, j); c.line_to(w / 2, j)
    c.stroke()
    texto(c, "PLAN DEL JUEGO", 0, -h / 2 + 60, 46, (1, 1, 1, 0.9), "Black")
    for i in range(6):
        c.set_source_rgba(1, 1, 1, 0.75); c.rectangle(-w / 2 + 60, -h / 2 + 130 + i * 60, w - 120 - (i % 3) * 80, 14); c.fill()
        c.set_source_rgba(*CIANC[:3], 0.9); c.arc(-w / 2 + 40, -h / 2 + 137 + i * 60, 8, 0, 6.3); c.fill()
    if tacha > 0:
        c.set_source_rgba(*ROSA[:3], 1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-w / 2 + 30, h / 2 - 40); c.line_to(lerp(-w / 2 + 30, w / 2 - 30, tacha), lerp(h / 2 - 40, -h / 2 + 40, tacha)); c.stroke()
    c.restore()

CX, CY = W / 2, 1110   # cartucho principal

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, 1.0, deriva=20 * math.sin(t * 0.5))
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.12, eio(lt / dur)), rot=0.03 * math.sin(t * 0.8))
    cartucho(F, CX, CY, 1.15, t, giro=0.55 * math.sin(t * 1.6))
    destellos(F, CX + 80, CY + 70, t, n=8, rad=120, col=ROSA)
    F.restore()
    if final:
        kv = back((t - tw(7, "sobró")) / 0.35)
        if kv > 0: chip(F, W / 2, 500, "SOLO 300 BYTES", 80, col=ROSA, k=kv)
        kb = back((t - tw(7, "buscado")) / 0.35)
        if kb > 0: chipb(F, 1440, "EL ESPACIO QUE SOBRÓ", 54, col=CIANC, k=kb)

def esc_B(F, t, lt, e):
    fondo(F, t, 0.8)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.1, 1.0, ease(lt / 1.0)), dx=lerp(-20, 20, eio(lt / dur)))
    kc = back((t - tw(1, "celular")) / 0.4)
    celular(F, 760, 800, 0.85, kc, t)
    F.restore()
    # comparación de tamaños
    y1, y2 = 1110, 1230
    k1 = back(lt / 0.35)
    if k1 > 0:
        cajita(F, 120, y1, 1.0, t)
        texto(F.c, "300 BYTES", 170, y1, 48, (*ROSA[:3], min(1, k1)), "Black", ancla="l")
    tm = tw(1, "miles")
    crece = ease((t - tw(1, "foto")) / max(0.5, (tm - tw(1, "foto") + 0.8)))
    if crece > 0:
        largo = lerp(30, 1500, crece)
        barra_tam(F, 90, y2, largo, 70, CIANC, "FOTO: MILES DE VECES MÁS" if crece > 0.55 else "", k=1.0)
    kt = back((t - tw(1, "idea")) / 0.35)
    if kt > 0: chip(F, W / 2, 470, "HAZ LA CUENTA", 70, col=CIANC, k=kt)

def esc_C(F, t, lt, e):
    fondo(F, t, 0.75)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / dur)))
    ll = ease(lt / max(0.8, tw(2, "cabía") - ini(2)))
    memoria(F, t, llena=ll, k=back(lt / 0.4))
    F.restore()
    kt = back((t - tw(2, "terminado")) / 0.35)
    if kt > 0 and t < tw(2, "cartucho"): chip(F, W / 2, 470, "JUEGO TERMINADO", 66, col=CIANC, k=kt)
    kl = back((t - tw(2, "cabía")) / 0.35)
    if t >= tw(2, "cartucho"):
        chip(F, W / 2, 470, "CARTUCHO LLENO", 72, col=AMAR, k=back((t - tw(2, "cartucho")) / 0.35))
    if kl > 0:
        c = F.c; c.save(); c.translate(W / 2, 940); c.rotate(-0.18); c.scale(kl, kl)
        c.set_source_rgba(*ROJO[:3], 0.9); c.set_line_width(14); rrect(c, -260, -85, 520, 170, 26); c.stroke()
        texto(c, "LLENO", 0, 0, 120, (*ROJO[:3], 1), "Black"); c.restore()

def esc_D(F, t, lt, e):
    fondo(F, t, 0.75)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.05, eio(lt / dur)), cx=lerp(W / 2, GX0 + 8.5 * CEL, eio(lt / dur) * 0.15), cy=H / 2 - 30 * eio(lt / dur))
    tq = tw(3, "quitaron"); th = tw(3, "hueco")
    herr = ease((t - tq) / 0.8)
    memoria(F, t, llena=1.0, hueco=1.0 if t >= th - 0.6 else 0.0, herr=herr, brillo_hueco=ease((t - th) / 0.4))
    # llaves y engranes salen volando
    if t > tq:
        p = (t - tq)
        for i in range(5):
            ang = -1.2 + i * 0.6; d = 900 * ease(p / 1.4)
            x = GX0 + 8.5 * CEL + d * math.cos(ang) * 0.8; y = GY0 + 3.5 * CEL + d * math.sin(ang) - 300 * p + 300 * p * p * 0.6
            if i % 2: llave(F, x, y, 0.8, p * 5 + i, a=max(0, 1 - p / 1.6))
            else: engrane(F, x, y, 30, p * 6 + i, a=max(0, 1 - p / 1.6))
    F.restore()
    kp = back(lt / 0.35)
    if t < tq: chip(F, W / 2, 470, "HERRAMIENTAS DE PRUEBA", 56, col=BLANCO, k=kp)
    else: chip(F, W / 2, 470, "FUERA", 90, col=AMAR, k=back((t - tq) / 0.3))
    kh = back((t - th) / 0.35)
    if kh > 0: chipb(F, 1440, "QUEDÓ UN HUECO", 58, col=ROSA, k=kh)

def esc_E(F, t, lt, e):
    fondo(F, t, 0.7)
    dur = e["fin"] - e["ini"]
    hx_, hy_ = GX0 + 8.5 * CEL, GY0 + 3.5 * CEL
    F.save(); F.cam(zoom=lerp(1.4, 2.6, eio(lt / dur)), cx=hx_, cy=hy_)
    memoria(F, t, llena=1.0, hueco=1.0, herr=1.0, brillo_hueco=0.7 + 0.3 * math.sin(t * 6))
    F.restore()
    F.c.set_source(lgrad(0, 1180, 0, 1700, [(0, (0.02, 0.06, 0.07, 0)), (0.35, (0.02, 0.06, 0.07, 0.92)), (1, (0.02, 0.06, 0.07, 0.95))]))
    F.c.rectangle(0, 1180, W, H - 1180); F.c.fill()
    kd = back((t - tw(4, "diminuto")) / 0.35)
    if kd > 0: chip(F, W / 2, 470, "300 BYTES", 96, col=ROSA, k=kd)
    kr = back((t - tw(4, "raro")) / 0.35)
    if kr > 0: chipb(F, 1440, "Y ESO NO ES LO MÁS RARO", 46, col=CIANC, k=kr)

def esc_F(F, t, lt, e):
    fondo(F, t, 0.75, deriva=-30 * lt)
    dur = e["fin"] - e["ini"]
    hx_, hy_ = GX0 + 8.5 * CEL, GY0 + 3.5 * CEL
    tm = tw(5, "Mew"); tf = tw(5, "final")
    F.save(); F.cam(zoom=lerp(1.0, 1.15, eio(lt / dur)) + 0.04 * math.sin(t * 9) * (1 if t > tm else 0))
    memoria(F, t, llena=1.0, hueco=1.0, herr=1.0, brillo_hueco=1.0 if t >= tm + 0.9 else 0.5)
    # la esfera rosa vuela hasta el hueco
    p = ease((t - tm) / 0.9)
    if t > tm - 0.6:
        x = lerp(W / 2, hx_, p); y = lerp(560, hy_, p) - 140 * math.sin(p * math.pi)
        esfera(F, x, y, lerp(46, 22, p), t, k=back((t - tm + 0.6) / 0.4))
    if t >= tm + 0.9:
        chispa(F, hx_, hy_, (t - tm - 0.9) / 0.6, col=ROSA, n=14)
    reloj(F, 630, 1450, 60, lerp(0, 6.0, ease((t - tf + 0.6) / 0.8)), k=back((t - tf + 0.3) / 0.35))
    F.restore()
    kn = back((t - tw(5, "Morimoto")) / 0.35)
    if kn > 0 and t < tm + 0.4: chip(F, W / 2, 470, "SHIGEKI MORIMOTO", 66, col=CIANC, k=kn)
    kb = back((t - tw(5, "broma")) / 0.35)
    if t >= tm + 0.4 and kb <= 0: chip(F, W / 2, 470, "AQUÍ ENTRA MEW", 66, col=ROSA, k=back((t - tm - 0.4) / 0.3))
    if kb > 0: chip(F, W / 2, 470, "CASI UNA BROMA", 74, col=AMAR, k=kb)
    kf = back((t - tf) / 0.35)
    if kf > 0: chipb(F, 1300, "AL FINAL DE TODO", 54, col=ROSA, k=kf)

def esc_G(F, t, lt, e):
    fondo(F, t, 0.6)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 0.8)), rot=lerp(0.03, 0, ease(lt / 0.8)))
    tp = tw(6, "planeado")
    plano(F, W / 2, 980, 760, 560, back(lt / 0.35), tacha=ease((t - tp + 0.1) / 0.45))
    F.restore()
    kp = back((t - tp) / 0.3)
    if kp > 0: chip(F, W / 2, 470, "SIN PLAN", 96, col=ROSA, k=kp)

def gesto_mew(t):
    if tw(1, "miles") - 0.1 <= t < ini(2) or tw(3, "hueco") <= t < ini(4) + 0.8 or tw(5, "Mew") <= t < tw(5, "broma") + 0.6: return "wow"
    return "feliz"
usar_gestos(gesto_mew)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("pop", 0.02, 0.2, 1200), ("ding", tw(0, "300"), 0.22, 1568),
            ("pop", tw(1, "idea"), 0.18, 900), ("pop", tw(1, "celular"), 0.2, 1100), ("whoosh", tw(1, "foto"), 0.18), ("ding", tw(1, "miles"), 0.18, 1318),
            ("pop", tw(2, "terminado"), 0.18, 1000), ("buzz", tw(2, "cabía"), 0.16),
            ("whoosh", tw(3, "quitaron"), 0.22), ("pop", tw(3, "quitaron") + 0.25, 0.14, 800), ("ding", tw(3, "hueco"), 0.2, 1760),
            ("pop", tw(4, "diminuto"), 0.2, 1400), ("ding", tw(4, "raro"), 0.18, 1568),
            ("pop", tw(5, "Morimoto"), 0.2, 1000), ("whoosh", tw(5, "Mew") - 0.2, 0.2), ("boom", tw(5, "Mew") + 0.9, 0.16), ("ding", tw(5, "broma"), 0.18, 1318),
            ("pop", tw(5, "final"), 0.18, 900),
            ("whoosh", tw(6, "planeado") - 0.1, 0.18), ("buzz", tw(6, "planeado") + 0.2, 0.12),
            ("pop", tw(7, "buscado"), 0.18, 1100), ("ding", tw(7, "sobró"), 0.22, 1568)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
