"""Short Pixel Diario 2026-12-04 (noche) — Minecraft tiene una biblioteca que algunos gobiernos no quieren que leas.
Guion de la cola (shorts/cola/2026-12-04-2-minecraft-biblioteca-prohibida.md). Nada de Creeper, Steve, texturas,
bloques reconocibles ni logo: cubos lisos de piedra genérica, un edificio con cúpula, libros, candado, un globo
terráqueo sin países, un celular genérico y personitas redondas inventadas. Sin banderas: los países solo en texto.
Paleta "biblioteca de noche": verde esmeralda + piedra gris azulada + rojo candado. Música "misterio".
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Minecraft tiene una biblioteca que algunos gobiernos no quieren que leas.", "Máinkraft tiene una biblioteca que algunos gobiernos no quieren que leas.", 1.02),
 ("B", "Tiene más de 12 millones y medio de bloques. La hicieron 24 constructores de 16 países.", "Tiene más de doce millones y medio de bloques. La hicieron veinticuatro constructores de dieciséis países.", 1.1),
 ("C", "Adentro no hay pociones ni tesoros. Hay libros.", "Adentro no hay pociones ni tesoros. Hay libros.", 1.06),
 ("D", "Pero son artículos de periodistas, prohibidos en Rusia, Egipto o Arabia Saudita.", "Pero son artículos de periodistas, prohibidos en Rusia, Egipto o Arabia Saudita.", 1.08),
 ("E", "Y eso no es lo más raro… cualquiera puede entrar a leerlos.", "Y eso no es lo más raro... cualquiera puede entrar a leerlos.", 1.06),
 ("F", "¿Por qué en Minecraft? Porque en esos países bloquean páginas y periódicos, pero el juego sigue abierto.", "¿Por qué en Máinkraft? Porque en esos países bloquean páginas y periódicos, pero el juego sigue abierto.", 1.08),
 ("G", "La abrió Reporteros sin Fronteras en 2020.", "La abrió Reporteros sin Fronteras en dos mil veinte.", 1.05),
 ("H", "Por eso Minecraft tiene una biblioteca que algunos gobiernos no quieren que leas.", "Por eso Máinkraft tiene una biblioteca que algunos gobiernos no quieren que leas.", 1.02),
]
preparar(SEG)
# subtítulos: parte los grupos que no caben a lo ancho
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
GANCHO["texto"] = "LA BIBLIOTECA PROHIBIDA"
GANCHO["resalta"] = ["PROHIBIDA"]
GANCHO["col"] = hx("FF5A5F")

NOCHE1, NOCHE2, NOCHE3 = hx("041A17"), hx("0B3B33"), hx("15584B")
ESM, ESM2 = hx("2EE6A8"), hx("18A97A")
PIEDRA, PIEDRA2, PIEDRA3 = hx("9AA9B8"), hx("6D7C8C"), hx("47525F")
ROJO, ORO, CREMA = hx("FF4D57"), hx("FFC94A"), hx("FFF3D6")
TINTA = hx("1B1A24")
CB = 54           # lado de un cubo del edificio
BASE = 1290       # piso del edificio

# ---------- fondo ----------
def fondo(F, t, piso=BASE):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, NOCHE1), (0.55, NOCHE2), (1, NOCHE3)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    rr = np.random.default_rng(2020)
    for i in range(60):
        x, y = rr.uniform(-200, W + 200), rr.uniform(-200, piso - 200)
        a = 0.3 + 0.3 * math.sin(t * 1.7 + i)
        F.g.set_source_rgba(0.7, 1, 0.9, a * 0.5); F.g.arc(x, y, 1.5 + i % 3, 0, 6.3); F.g.fill()
    # luna con halo
    F.g.set_source(rgrad(860, 360, 10, 160, [(0, (0.8, 1, 0.9, 0.5)), (1, (0.8, 1, 0.9, 0))])); F.g.arc(860, 360, 160, 0, 6.3); F.g.fill()
    c.set_source_rgba(0.85, 1, 0.93, 1); c.arc(860, 360, 46, 0, 6.3); c.fill()
    # suelo de cuadros
    c.set_source(lgrad(0, piso, 0, H, [(0, hx("123F36")), (1, hx("061E1A"))])); c.rectangle(-900, piso, W + 1800, H - piso + 900); c.fill()
    c.set_source_rgba(0.2, 0.9, 0.65, 0.12); c.set_line_width(2)
    for i in range(-14, 30):
        c.move_to(540 + i * 80, piso); c.line_to(540 + (i - 0) * 260 - 0, H + 600); c.stroke()
    for j in range(8):
        y = piso + 12 + j * j * 16; c.move_to(-900, y); c.line_to(W + 900, y); c.stroke()

def cubo(F, x, y, s, col, a=1.0):
    """cubo liso con cara de arriba y lado (x, y = esquina sup. izq. de la cara frontal)"""
    if a <= 0.01: return
    c = F.c; d = s * 0.28
    c.save(); c.push_group()
    c.set_source_rgba(*[min(1, v * 1.18) for v in col[:3]], 1)
    c.move_to(x, y); c.line_to(x + d, y - d); c.line_to(x + s + d, y - d); c.line_to(x + s, y); c.close_path(); c.fill()
    c.set_source_rgba(*[v * 0.62 for v in col[:3]], 1)
    c.move_to(x + s, y); c.line_to(x + s + d, y - d); c.line_to(x + s + d, y + s - d); c.line_to(x + s, y + s); c.close_path(); c.fill()
    c.set_source_rgba(*col[:3], 1); c.rectangle(x, y, s, s); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(2); c.rectangle(x + 1, y + 1, s - 2, s - 2); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def _celdas():
    """mapa del edificio: escalinata, columnas, frontón, tambor y cúpula; ordenado de abajo hacia arriba"""
    cel = []
    cols = 15; x0 = 540 - cols * CB / 2
    # escalones
    for f in range(2):
        for i in range(-1 + f, cols + 1 - f):
            cel.append((x0 + i * CB, BASE - (f + 1) * CB, PIEDRA2))
    # columnas y huecos (puerta al centro)
    for f in range(2, 7):
        for i in range(cols):
            if i in (0, 2, 4, 10, 12, 14): cel.append((x0 + i * CB, BASE - (f + 1) * CB, PIEDRA))
            elif 6 <= i <= 8: pass                             # puerta
            elif f >= 6: cel.append((x0 + i * CB, BASE - (f + 1) * CB, PIEDRA))
    # dintel
    for i in range(-1, cols + 1): cel.append((x0 + i * CB, BASE - 8 * CB, PIEDRA2))
    # frontón escalonado
    for f, (a, b) in enumerate(((0, cols), (2, cols - 2), (4, cols - 4))):
        for i in range(a, b): cel.append((x0 + i * CB, BASE - (9 + f) * CB, PIEDRA))
    # cúpula
    for f, (a, b) in enumerate(((5, 10), (6, 9))):
        for i in range(a, b): cel.append((x0 + i * CB, BASE - (12 + f) * CB, ESM2))
    cel.append((x0 + 7 * CB, BASE - 14 * CB, ESM))
    return cel
CELDAS = _celdas()
PUERTA = (540 - 1.5 * CB, BASE - 7 * CB, 3 * CB, 5 * CB)

def edificio(F, t, k=1.0, t0=0.0, luz=0.0, puerta=0.0):
    """k: fracción construida (los cubos caen en orden)"""
    n = len(CELDAS)
    px, py, pw, ph = PUERTA
    # interior iluminado por la puerta
    c = F.c
    c.set_source(lgrad(px, py, px, py + ph, [(0, hx("FFD27A")), (1, hx("C9822E"))])); c.rectangle(px, py, pw, ph); c.fill()
    F.g.set_source_rgba(1, 0.8, 0.4, 0.5 + 0.4 * luz); F.g.rectangle(px, py, pw, ph); F.g.fill()
    # hojas de la puerta
    ab = ease(puerta)
    for lado in (0, 1):
        w = pw / 2 * (1 - ab * 0.85)
        x = px if lado == 0 else px + pw - w
        c.set_source(lgrad(x, py, x + w, py, [(0, hx("5B3A1E")), (1, hx("3A2410"))])); c.rectangle(x, py, w, ph); c.fill()
    for i, (x, y, col) in enumerate(CELDAS):
        p = (k * n - i)
        if p <= 0: continue
        dy = -160 * (1 - ease(min(1, p / 1.0)))
        cubo(F, x, y + dy, CB, col, a=min(1, p * 2))
    # brillo en la cúpula
    if k >= 1:
        F.g.set_source_rgba(*ESM[:3], 0.35 + 0.15 * math.sin(t * 3)); F.g.arc(540, BASE - 13 * CB, 120, 0, 6.3); F.g.fill()

def libro(F, x, y, s, rot=0.0, col=ROJO, candado=0.0, abierto=0.0, tacha=0.0, renglones=0.0, a=1.0):
    """libro de frente (cerrado) o abierto; tacha = cuántos renglones con franja negra"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    if abierto < 0.5:
        c.set_source_rgba(*[v * 0.6 for v in col[:3]], 1); rrect(c, -95, -125, 200, 250, 14); c.fill()
        c.set_source_rgba(*CREMA[:3], 1); rrect(c, -88, -118, 186, 236, 10); c.fill()
        c.set_source_rgba(*col[:3], 1); rrect(c, -100, -130, 188, 250, 14); c.fill()
        c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(-80, -130, 10, 250); c.fill()
        c.set_source_rgba(*ORO[:3], 1); rrect(c, -50, -70, 110, 26, 6); c.fill(); rrect(c, -36, -28, 82, 12, 5); c.fill()
    else:
        for lado in (-1, 1):
            c.set_source_rgba(*CREMA[:3], 1); rrect(c, 0 if lado > 0 else -230, -150, 230, 300, 12); c.fill()
        c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(-4, -150, 8, 300); c.fill()
        nr = 8
        for lado in (-1, 1):
            for j in range(nr):
                if j >= renglones * nr: break
                xx = 24 if lado > 0 else -206; yy = -118 + j * 32
                c.set_source_rgba(*TINTA[:3], 0.55); c.rectangle(xx, yy, 182 - (40 if j % 3 == 2 else 0), 9); c.fill()
                idx = j * 2 + (0 if lado < 0 else 1)
                if idx < tacha * nr * 2:
                    c.set_source_rgba(0.04, 0.04, 0.06, 1); c.rectangle(xx - 6, yy - 9, 194, 26); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    if candado > 0:
        k = candado
        c.save(); c.translate(0, 90); c.scale(k, k)
        c.set_source_rgba(0.85, 0.85, 0.9, 1); c.set_line_width(14); c.arc(0, -40, 38, math.pi, 2 * math.pi); c.stroke()
        c.set_source_rgba(*ROJO[:3], 1); rrect(c, -58, -40, 116, 92, 16); c.fill()
        c.set_source_rgba(0.1, 0.02, 0.04, 1); c.arc(0, -2, 12, 0, 6.3); c.fill(); c.rectangle(-5, 0, 10, 28); c.fill()
        c.restore()
    c.restore()

def globo(F, x, y, r, t, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source(rgrad(-r * 0.3, -r * 0.3, r * 0.1, r * 1.1, [(0, hx("3FA7FF")), (1, hx("0F3D7A"))])); c.arc(0, 0, r, 0, 6.3); c.fill()
    c.save(); c.arc(0, 0, r, 0, 6.3); c.clip()
    rr = np.random.default_rng(7)
    for i in range(7):   # manchas de tierra inventadas, giran
        ang = rr.uniform(0, 6.3); la = rr.uniform(-0.8, 0.8); w = rr.uniform(0.3, 0.6) * r
        xx = r * math.sin(ang + t * 0.6) * math.cos(la); yy = r * math.sin(la)
        if math.cos(ang + t * 0.6) < 0: continue
        c.set_source_rgba(*ESM2[:3], 0.9); c.save(); c.translate(xx, yy); c.scale(1, 0.7); c.arc(0, 0, w * 0.5, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2)
    for j in range(-2, 3):
        c.save(); c.scale(1, 0.35); c.arc(0, j * r * 0.9, r, 0, 6.3); c.restore(); c.stroke()
    for j in range(4):
        ph = (t * 0.6 + j * math.pi / 4) % math.pi
        c.save(); c.scale(abs(math.cos(ph)) + 0.01, 1); c.arc(0, 0, r, 0, 6.3); c.restore(); c.stroke()
    c.restore()
    F.g.set_source_rgba(0.3, 0.7, 1, 0.5); F.g.set_line_width(10); F.g.arc(x, y, r * k, 0, 6.3); F.g.stroke()
    c.restore()

COLS_P = [hx("FF7AA2"), hx("7AD7FF"), hx("FFD24A"), hx("9B7BFF"), hx("4FE3A0"), hx("FF9F5A")]
def personita(F, x, y, s, col, paso=0.0, a=1.0):
    """personita inventada: cuerpo de gota redonda y carita (no es ningún personaje)"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 4 * math.sin(paso * 9)); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(*col[:3], 1); rrect(c, -22, -60, 44, 56, 20); c.fill()
    c.arc(0, -78, 22, 0, 6.3); c.fill()
    c.set_source_rgba(0.08, 0.06, 0.12, 1); c.arc(-7, -80, 3.5, 0, 6.3); c.fill(); c.arc(7, -80, 3.5, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def celular(F, x, y, s, t, tachas=0.0, verde=0.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.08, 0.09, 0.12, 1); rrect(c, -190, -340, 380, 680, 48); c.fill()
    c.set_source(lgrad(0, -310, 0, 310, [(0, hx("EEF3F8")), (1, hx("CBD6E2"))])); rrect(c, -168, -300, 336, 600, 24); c.fill()
    for j in range(4):
        yy = -260 + j * 140
        c.set_source_rgba(0.75, 0.8, 0.88, 1); rrect(c, -146, yy, 292, 112, 14); c.fill()
        c.set_source_rgba(0.35, 0.4, 0.5, 1); c.rectangle(-126, yy + 22, 160, 16); c.fill(); c.rectangle(-126, yy + 54, 230, 10); c.fill(); c.rectangle(-126, yy + 76, 190, 10); c.fill()
        if j < 3 and tachas * 3 > j:
            k = back(min(1, (tachas * 3 - j) / 0.6))
            c.save(); c.translate(0, yy + 56); c.scale(k, k)
            c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-60, -40); c.line_to(60, 40); c.stroke(); c.move_to(60, -40); c.line_to(-60, 40); c.stroke()
            c.restore()
    if verde > 0:
        yy = -260 + 3 * 140
        k = back(verde)
        F.g.save(); F.g.translate(x + 0, y + (yy + 56) * s); F.g.scale(s, s)
        F.g.set_source_rgba(*ESM[:3], 0.8 * verde); rrect(F.g, -150, -60, 300, 120, 18); F.g.fill(); F.g.restore()
        c.set_source_rgba(*ESM[:3], 1); c.set_line_width(8); rrect(c, -146, yy, 292, 112, 14); c.stroke()
        cubo(F, -36 * k, yy + 30, 56 * k, ESM2)
    c.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # edificio chico y abajo: nada en y 300–820 salvo el gancho (la cúpula queda en y > 840)
    z = lerp(0.62, 0.58, ease(lt / 1.2)) + 0.006 * math.sin(t * 2)
    F.save(); F.cam(zoom=z, cx=540, cy=BASE, dy=1290 - H / 2)
    fondo(F, t)
    k = 1.0 if final else min(1.0, 0.6 + lt / 2.0)
    edificio(F, t, k=k)
    F.restore()
    # libro con candado que tiembla, a la derecha (fuera de la zona de la mascota)
    tb = 0.04 * math.sin(t * 28) * (0.5 + 0.5 * math.sin(t * 3))
    libro(F, 760, 1450, 0.62, rot=tb, candado=1.0)
    if final:
        if t < tw(7, "Minecraft"):
            chip(F, W / 2, 560, "POR ESO…", 100, col=ESM, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 560, "LA BIBLIOTECA PROHIBIDA", 66, col=ROJO, k=back((t - tw(7, "Minecraft")) / 0.3))

def esc_B(F, t, lt, e):
    tmi = tw(1, "millones"); t24 = tw(1, "24"); t16 = tw(1, "16")
    # contador
    p = ease((t - ini(1)) / max(0.6, tmi + 0.9 - ini(1)))
    n = int(12_500_000 * p)
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / 5)), cx=540, cy=1000)
    fondo(F, t)
    edificio(F, t, k=1.0)
    F.restore()
    if t < t24 - 0.2:
        chip(F, W / 2, 560, f"{n:,}", 104, col=ORO, k=back((t - ini(1)) / 0.3))
        chip(F, W / 2, 700, "BLOQUES", 56, col=CREMA, k=back((t - ini(1) - 0.2) / 0.3))
    else:
        # globo y 24 cubitos que salen hacia el edificio
        k = back((t - t24 + 0.2) / 0.4)
        F.c.set_source_rgba(0.02, 0.06, 0.05, 0.55 * min(1, k)); F.c.rectangle(0, 0, W, H); F.c.fill()
        globo(F, 540, 820, 190, t, k)
        for i in range(24):
            ang = i / 24 * 2 * math.pi + t * 0.5
            pr = ease((t - t24 - i * 0.03) / 0.8)
            rad = lerp(0, 330, pr)
            x = 540 + rad * math.cos(ang) - 18; y = 820 + rad * math.sin(ang) * 0.9 - 18
            if pr > 0: cubo(F, x, y, 36, COLS_P[i % 6])
        chip(F, W / 2, 470, "24 CONSTRUCTORES", 70, col=ORO, k=back((t - t24) / 0.3))
        if t >= t16 - 0.1:
            chipb(F, 1290, "DE 16 PAÍSES", 68, col=ESM, k=back((t - t16 + 0.1) / 0.3))

def estantes(F, t, brillo=1.0, cy=0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("2A1A0E")), (1, hx("120A05"))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    rr = np.random.default_rng(12)
    for fila in range(-6, 16):
        y = 120 + fila * 150
        c.set_source_rgba(0.45, 0.28, 0.12, 1); c.rectangle(-900, y + 110, W + 1800, 18); c.fill()
        x = -700
        while x < W + 700:
            w = rr.uniform(26, 48); h = rr.uniform(80, 108); col = COLS_P[int(rr.uniform(0, 6))]
            c.set_source_rgba(*[v * 0.75 for v in col[:3]], 1); c.rectangle(x, y + 110 - h, w - 4, h); c.fill()
            c.set_source_rgba(*ORO[:3], 0.7); c.rectangle(x + 4, y + 110 - h + 14, w - 12, 5); c.fill()
            if rr.uniform() < 0.18:
                a = brillo * (0.4 + 0.4 * math.sin(t * 3 + x * 0.01 + fila))
                F.g.set_source_rgba(*col[:3], a); F.g.rectangle(x, y + 110 - h, w - 4, h); F.g.fill()
            x += w

def esc_C(F, t, lt, e):
    tpo = tw(2, "pociones"); tte = tw(2, "tesoros"); tli = tw(2, "libros")
    d = e["fin"] - e["ini"]
    if t < tli - 0.35:
        # la cámara entra por la puerta que se abre
        p = eio(lt / max(0.8, tli - 0.35 - e["ini"]))
        F.save(); F.cam(zoom=lerp(1.0, 3.2, p), cx=540, cy=lerp(1050, BASE - 4.5 * CB, p))
        fondo(F, t); edificio(F, t, k=1.0, puerta=min(1, lt / 0.8), luz=p)
        F.restore()
        if t >= tpo - 0.1:
            chip(F, W / 2, 560, "¿POCIONES?" if t < tte - 0.05 else "¿TESOROS?", 96, col=ESM if t < tte - 0.05 else ORO, k=back((t - (tpo if t < tte - 0.05 else tte)) / 0.3))
            # tachón rojo
            tt0 = tpo if t < tte - 0.05 else tte
            pk = ease((t - tt0 - 0.25) / 0.25)
            if pk > 0:
                F.c.set_source_rgba(*ROJO[:3], 1); F.c.set_line_width(14); F.c.move_to(W / 2 - 280, 560); F.c.line_to(W / 2 - 280 + 560 * pk, 560); F.c.stroke()
    else:
        F.save(); F.cam(zoom=lerp(1.25, 1.0, ease((t - tli + 0.35) / 1.2)), cx=540, cy=960)
        estantes(F, t)
        F.restore()
        # libros que salen volando de los estantes y brillan
        for i in range(5):
            pk = ease((t - tli - i * 0.08) / 0.6)
            libro(F, 260 + i * 140, lerp(1150, 980 - 40 * (i % 2), pk), 0.45 * pk, rot=0.15 * (i - 2), col=COLS_P[i])
        chip(F, W / 2, 560, "HAY LIBROS", 112, col=ORO, k=back((t - tli) / 0.3))
        destellos(F, W / 2, 560, t, n=10, rad=330, k=back((t - tli) / 0.4), col=ORO)

def esc_D(F, t, lt, e):
    tpe = tw(3, "periodistas"); tpr = tw(3, "prohibidos"); tru = tw(3, "Rusia"); teg = tw(3, "Egipto"); tar = tw(3, "Arabia")
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / 4)), cx=540, cy=960)
    estantes(F, t, brillo=0.4)
    F.c.set_source_rgba(0, 0, 0, 0.45); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()
    F.restore()
    ren = ease((t - ini(3)) / 0.9)
    ta = ease((t - tpr) / 0.9) if t >= tpr else 0.0
    libro(F, 540, 1000, 1.65, abierto=1.0, renglones=ren, tacha=ta)
    if t < tpr:
        chip(F, W / 2, 560, "ARTÍCULOS DE PERIODISTAS", 62, col=CREMA, k=back((t - tpe + 0.3) / 0.3))
    else:
        chip(F, W / 2, 560, "PROHIBIDOS", 112, col=ROJO, k=back((t - tpr) / 0.3))
    for j, (tt, nom) in enumerate(((tru, "RUSIA"), (teg, "EGIPTO"), (tar, "ARABIA SAUDITA"))):
        if t >= tt - 0.05:
            chip(F, [430, 770, 540][j], 1290, nom, 64, col=ROJO, k=back((t - tt + 0.05) / 0.3)) if j < 2 else chipb(F, 1490, nom, 64, col=ROJO, k=back((t - tt + 0.05) / 0.3))

def esc_E(F, t, lt, e):
    tra = tw(4, "raro"); tcu = tw(4, "cualquiera"); tle = tw(4, "leerlos")
    F.save(); F.cam(zoom=lerp(1.0, 1.12, eio(lt / 3.5)), cx=540, cy=BASE - 4 * CB)
    fondo(F, t); edificio(F, t, k=1.0, puerta=1.0, luz=1.0)
    # personitas que llegan y entran por la puerta
    if t >= tcu - 0.2:
        for i in range(60):
            t0 = tcu - 0.2 + i * 0.045
            p = (t - t0) / 1.6
            if p <= 0 or p >= 1: continue
            lado = -1 if i % 2 else 1
            x = lerp(540 + lado * (420 + (i % 5) * 60), 540 + ((i % 3) - 1) * 30, ease(p))
            y = lerp(BASE + 300 + (i % 4) * 60, BASE - 2 * CB, ease(p))
            personita(F, x, y, lerp(1.0, 0.45, ease(p)), COLS_P[i % 6], paso=t + i, a=1 - ease((p - 0.8) / 0.2))
    F.restore()
    if t < tcu - 0.1:
        chip(F, W / 2, 560, "Y HAY ALGO MÁS RARO", 70, col=ESM, k=back((t - ini(4)) / 0.3))
    else:
        chip(F, W / 2, 560, "CUALQUIERA ENTRA", 88, col=ORO, k=back((t - tcu) / 0.3))
        destellos(F, W / 2, 560, t, n=10, rad=330, k=back((t - tcu) / 0.4), col=ORO)
    # libro: el candado se cae
    pk = ease((t - tle) / 0.5) if t >= tle else 0.0
    libro(F, 760, 1450 + 300 * pk * pk, 0.55, rot=0.4 * pk, candado=1.0, a=1 - pk)

def esc_F(F, t, lt, e):
    tpq = tw(5, "Porque"); tbl = tw(5, "bloquean"); tpa = tw(5, "páginas"); tpe = tw(5, "periódicos"); tju = tw(5, "juego"); tab = tw(5, "abierto")
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("071512")), (1, hx("0E2E28"))])); c.rectangle(0, 0, W, H); c.fill()
    for i in range(30):   # rejilla que pasa
        y = (i * 90 + t * 120) % (H + 100) - 50
        F.g.set_source_rgba(*ESM[:3], 0.08); F.g.rectangle(0, y, W, 2); F.g.fill()
    s = lerp(1.08, 1.0, ease(lt / 0.8)) + 0.01 * math.sin(t * 2)
    tachas = ease((t - tbl) / max(0.6, tju - tbl)) if t >= tbl else 0.0
    verde = ease((t - tju) / 0.4) if t >= tju else 0.0
    celular(F, 600, 1050, s * 0.95, t, tachas=tachas, verde=verde)
    if t < tpq:
        chip(F, W / 2, 560, "¿POR QUÉ AHÍ?", 100, col=ESM, k=back((t - ini(5)) / 0.3))
    elif t < tju - 0.1:
        chip(F, W / 2, 560, "BLOQUEAN PÁGINAS", 84, col=ROJO, k=back((t - tbl + 0.15) / 0.3))
    else:
        chip(F, W / 2, 560, "EL JUEGO SIGUE ABIERTO", 64, col=ESM, k=back((t - tju) / 0.3))
        destellos(F, W / 2, 560, t, n=12, rad=360, k=back((t - tab) / 0.4), col=ESM)

def esc_G(F, t, lt, e):
    tre = tw(6, "Reporteros"); t20 = tw(6, "2020")
    F.save(); F.cam(zoom=lerp(1.15, 1.0, ease(lt / 1.6)), cx=540, cy=980, rot=0.02 * math.sin(t))
    estantes(F, t, brillo=0.6)
    F.c.set_source_rgba(0, 0, 0, 0.35); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()
    F.restore()
    libro(F, 540, 1080, 1.2, col=ESM2)
    if t >= t20 - 0.1:
        k = ease((t - t20 + 0.1) / 0.3)
        sz = lerp(2.4, 1.0, k)
        c = F.c; c.save(); c.translate(540, 1080); c.rotate(-0.18); c.scale(sz, sz)
        c.set_source_rgba(*ROJO[:3], k); c.set_line_width(10); rrect(c, -150, -70, 300, 140, 20); c.stroke()
        texto(c, "2020", 0, 0, 96, (ROJO[0], ROJO[1], ROJO[2], k)); c.restore()
        chispa(F, 540, 1080, (t - t20) / 0.5, col=ROJO, n=14)
    chip(F, W / 2, 560, "REPORTEROS SIN FRONTERAS", 58, col=CREMA, k=back((t - tre + 0.2) / 0.3))

def gesto_lib(t):
    if t < ini(1) or tw(3, "prohibidos") <= t < ini(4) or tw(4, "cualquiera") <= t < ini(5): return "wow"
    if ini(5) <= t < tw(5, "Porque"): return "duda"
    return "feliz"
usar_gestos(gesto_lib)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.18), ("pop", 0.25, 0.1, 600), ("pop", 0.55, 0.1, 700), ("pop", 0.85, 0.1, 800), ("buzz", tw(0, "gobiernos"), 0.12),
            ("ding", tw(1, "millones"), 0.18, 1318), ("whoosh", tw(1, "24") - 0.2, 0.2), ("pop", tw(1, "24"), 0.16, 900), ("ding", tw(1, "16"), 0.16, 1046),
            ("whoosh", tw(2, "Adentro"), 0.16), ("buzz", tw(2, "pociones") + 0.25, 0.1), ("buzz", tw(2, "tesoros") + 0.25, 0.1), ("boom", tw(2, "libros"), 0.2), ("ding", tw(2, "libros") + 0.1, 0.18, 1568),
            ("pop", tw(3, "periodistas"), 0.14, 800), ("buzz", tw(3, "prohibidos"), 0.16), ("pop", tw(3, "Rusia"), 0.14, 700), ("pop", tw(3, "Egipto"), 0.14, 800), ("pop", tw(3, "Arabia"), 0.14, 900),
            ("whoosh", tw(4, "raro"), 0.16), ("boom", tw(4, "cualquiera"), 0.2), ("ding", tw(4, "leerlos"), 0.18, 1175),
            ("pop", tw(5, "Por"), 0.12, 600), ("buzz", tw(5, "bloquean"), 0.14), ("buzz", tw(5, "periódicos"), 0.12), ("ding", tw(5, "juego"), 0.22, 1568),
            ("whoosh", tw(6, "Reporteros") - 0.2, 0.16), ("boom", tw(6, "2020"), 0.22),
            ("whoosh", tw(7, "Por"), 0.16), ("ding", tw(7, "leas"), 0.22, 784)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
