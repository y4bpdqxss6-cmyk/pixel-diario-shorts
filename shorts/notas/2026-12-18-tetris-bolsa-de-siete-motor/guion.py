"""Short Pixel Diario 2026-12-18 (noche) — Tetris no te da las piezas al azar.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-18-2-tetris-bolsa-de-siete.md).
Piezas de cubos con colores propios del canal; sin logo, marco ni pantalla del juego. Técnica NORMAL (los Tetris de hoy).
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Tetris nunca te da las piezas al azar, aunque lo parezca.", "Tetris nunca te da las piezas al azar, aunque lo parezca.", 1.04),
 ("B", "Empieza una partida y cuenta siete: ninguna se repite.", "Empieza una partida y cuenta siete: ninguna se repite.", 1.03),
 ("C", "¿Las siete que siguen? Otra vez, una de cada una.", "¿Las siete que siguen? Otra vez, una de cada una.", 1.05),
 ("D", "Pero si todo está tan ordenado… ¿por qué nunca llega la larga?", "Pero si todo está tan ordenado... ¿por qué nunca llega la larga?", 1.00),
 ("E", "Sí llega: entre una y otra caben, máximo, doce piezas.", "Sí llega: entre una y otra caben, máximo, doce piezas.", 1.05),
 ("F", "Es que mete las siete en una bolsa, y no la rellena hasta vaciarla.", "Es que mete las siete en una bolsa, y no la rellena hasta vaciarla.", 1.04),
 ("G", "Así que no es mala suerte: Tetris nunca te da las piezas al azar.", "Así que no es mala suerte: Tetris nunca te da las piezas al azar.", 1.05),
]
preparar(SEG)
motor.SUBS["claves"] = ["azar", "siete", "ninguna", "ordenado", "larga", "doce", "máximo", "bolsa", "rellena", "vaciarla", "suerte"]
motor.SUBS["ancho"] = 780
GANCHO["texto"] = "TETRIS NO ES AL AZAR"
GANCHO["resalta"] = ["AZAR"]
GANCHO["y"] = 545

AMA, ROJO, BLA, CIAN, LIMA, ROSA = hx("FFE53B"), hx("FF2E4D"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178"), hx("FF6FB0")
CHIP_Y, PISO = 450, 1290
PI2 = math.pi / 2
NOM = ["larga", "te", "cuadro", "ese", "ele", "zeta", "jota"]
BX, BY, BT = 520, 1440, 590                                  # la bolsa del gancho: mismo lugar y tamaño en A, B y el cierre

def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, 1500, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()

def rayos(F, x, y, t, col, a=0.16, n=14):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 0.35)
    for i in range(n):
        an = i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, 1700, an, an + math.pi / n); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill(); c.restore()

def numero(F, s, x, y, size, col=BLA):
    """cifra gigante con contorno"""
    c = F.c; c.save(); font(c, size); ex = c.text_extents(s); c.move_to(x - ex.x_advance / 2, y + size * 0.36); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*hx("160A28")); c.set_line_width(size * 0.13); c.stroke_preserve(); c.set_source_rgba(*col); c.fill(); c.restore()

def lluvia(F, lt, t, fase=0.0):
    """piezas gigantes que saltan de la bolsa sin parar, una tras otra, a los dos lados"""
    for i in range(-2, 9):
        t0 = i * 0.42 - fase
        if not (t0 <= lt < t0 + 1.15): continue
        lado = -1 if i % 2 else 1
        x, y, r, k = arco(lt, t0, BX, 960, BX + lado * 560, 1180, alto=40, dur=1.1, vueltas=0.55 * lado)
        pieza(F, x, y, NOM[(i + 2) % 7], cel=92, rot=r, t=t, k=k)

# ---------- escenas ----------
def esc_A(F, t, lt, e, s=0, base=0.0):
    u = t - (tw(s, "azar") - 0.1)
    if u < 0:
        liso(F, "2A1172", "7B2FE0"); rayos(F, 540, 1000, t, CIAN, 0.15)
        lluvia(F, lt, t, 0.3)
        bolsa(F, BX, BY, tam=BT, t=t, sacude=1.0)
        dado(F, 862, 1000, tam=215, t=t, tacha=1.0)
    else:
        liso(F, "C2185B", "FF7A2E"); rayos(F, 540, 1000, t, AMA, 0.2)
        bolsa(F, 330, 1300, tam=430, t=t, sacude=1.0)
        z = back(min(1, u / 0.28))
        dado(F, 690, 1130, tam=520 * max(0.1, z), t=t, rueda=min(0.999, u / 0.5) if u < 0.5 else 0, tacha=min(1, max(0, (u - 0.35) / 0.25)))

POS = [(540, 850, 0), (185, 870, 0), (185, 1040, 0), (185, 1205, 0), (900, 870, 0), (900, 1040, 0), (900, 1205, 0)]
def esc_B(F, t, lt, e):
    tn = tw(1, "ninguna") - 0.08; t1 = 0.0; paso = (tn - e["ini"] - 0.45) / 7
    u = t - tn
    if u < 0: liso(F, "0B4FA8", "16C0D8"); rayos(F, 540, 1050, t, BLA, 0.13)
    else: liso(F, "0A7A4B", "5FE08A"); rayos(F, 540, 1050, t, AMA, 0.2)
    n = min(7, 1 + int(lt / paso)) if u < 0 else 7
    bolsa(F, BX, BY, tam=BT - 60, t=t, sacude=1.0 if u < 0 else 0.15)
    for i in range(7):
        px, py, r = POS[i]; x, y, ro, k = arco(lt, i * paso, BX, 990, px, py, alto=90, dur=0.4, vueltas=1)
        b = max(0.0, math.sin((u - i * 0.06) * 9)) if u > 0 else 0
        pieza(F, x, y - 24 * b, NOM[i], cel=66, rot=ro if lt < i * paso + 0.4 else r, t=t, k=k, brilla=b)
    z = 1 + 0.35 * math.exp(-9 * ((lt % paso) if u < 0 and n < 7 else max(0, lt - 6 * paso)))
    numero(F, str(n), BX, 1270, 250 * z, AMA if n == 7 else BLA)
    chip(F, W / 2, CHIP_Y, "LOS TETRIS DE HOY", 78, col=AMA, k=back((lt - 0.1) / 0.3))

ORD = [4, 1, 6, 0, 5, 2, 3]
def esc_C(F, t, lt, e):
    to = tw(2, "otra") - 0.1 - e["ini"]; u = lt - to
    liso(F, "3A0CA3", "B5179E") if u < 0 else liso(F, "12105A", "3A5BFF")
    rayos(F, 540, 1050, t, CIAN if u >= 0 else ROSA, 0.14)
    xs = [156 + i * 126 for i in range(7)]; rot = [PI2] * 7; rot[2] = 0
    g = F.c
    if u > 0.35:                                              # cada pieza se une con su gemela
        for j in range(7):
            q = ease((u - 0.35 - j * 0.1) / 0.3)
            if q <= 0: continue
            x0, x1 = xs[ORD[j]], xs[j]; cc = motor.PIEZA_COL[NOM[ORD[j]]]
            for w, a in ((26, 0.35), (11, 1.0)): g.move_to(x0, 950); g.line_to(lerp(x0, x1, q), lerp(950, 1130, q)); g.set_source_rgba(*cc[:3], a); g.set_line_width(w); g.set_line_cap(cairo.LINE_CAP_ROUND); g.stroke()
    for i in range(7): pieza(F, xs[i], 875 + 6 * math.sin(t * 5 + i), NOM[i], cel=45, rot=rot[i], t=t, k=back((lt + 0.25 - i * 0.03) / 0.25))
    for j in range(7):
        i = ORD[j]; dy, ax, ay = cae(lt, 0.25 + j * max(0.05, (to - 0.1) / 7), alto=500, dur=0.32)
        if lt < 0.25 + j * max(0.05, (to - 0.1) / 7): continue
        pieza(F, xs[j], 1195 - dy, NOM[i], cel=45, rot=rot[i], t=t)
    bolsa(F, 620, 1660, tam=330, t=t, sacude=1.0 if u < 0.4 else 0.2)
    if u >= 0: chip(F, W / 2, CHIP_Y, "SOLO CAMBIA EL ORDEN", 66, col=AMA, k=back(u / 0.3))

def esc_D(F, t, lt, e):
    tp = tw(3, "por") - 0.12
    if t < tp:
        liso(F, "7A0A24", "FF3048"); rayos(F, 540, 1000, t, hx("120010"), 0.16)
        xh, yb = torre(F, 520, 1290, cel=94, cols=8, filas=5, hueco=6, t=t, k=back((lt + 0.15) / 0.35))
        for i, nm in enumerate(("cuadro", "te", "zeta", "cuadro")):           # caen otras, rebotan en la orilla y se van
            u = lt - 0.25 - i * 0.75
            if 0 <= u < 1.0:
                if u < 0.3: x, y, r = xh, lerp(640, 800, (u / 0.3) ** 2), 0
                else: v = u - 0.3; x, y, r = xh + 420 * v, 800 - 420 * v + 1500 * v * v, 5 * v
                pieza(F, x, y, nm, cel=76, rot=r, t=t)
        pieza(F, xh, yb - 188, "larga", cel=88, rot=PI2, t=t, a=0.5 + 0.25 * math.sin(t * 9))
        chip(F, W / 2, CHIP_Y, "4 FILAS LISTAS", 88, col=BLA, k=back((lt - 0.1) / 0.3))
    else:
        u = t - tp; escenario(F, t, "tormenta", piso=PISO)
        with camara(F, u, desde=1.0, hasta=1.10, centro=(480, 1100), t0=0.0, dur=0.4):
            persona(F, "civil", 450, 1480, tam=560, cara="triste", gesto="sorpresa", t=t, lt=u, col=hx("FF7A5C"))
        f = math.sin(t * 6)
        pieza(F, 860, 1010, "larga", cel=104, rot=PI2, t=t, a=0.85 + 0.15 * f, k=back(u / 0.3), brilla=0.8)
        chip(F, W / 2, CHIP_Y, "LA QUE TE SALVA", 86, col=ROSA, k=back(u / 0.3))
    glitch(F, 830, 1640, tam=265, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)

MED = [2, 4, 1, 6, 3, 5, 5, 1, 2, 3, 6, 4]
def esc_E(F, t, lt, e):
    tc, td = tw(4, "caben") - 0.15 - e["ini"], tw(4, "doce") - 0.05 - e["ini"]
    u = lt - td
    if u < 0: liso(F, "0A2A6A", "0FA3B8"); rayos(F, 540, 1000, t, BLA, 0.12)
    else: liso(F, "FF8A00", "FFC93A"); rayos(F, 540, 1000, t, BLA, 0.2)
    te = tw(4, "entre") - 0.1 - e["ini"]
    if lt < te:                                               # "Sí llega": la larga cae enorme
        dy, ax, ay = cae(lt, 0.0, alto=700, dur=0.3)
        pieza(F, 560, 1040 - dy, "larga", cel=118, rot=PI2, t=t, brilla=0.6)
        return
    v = lt - te; q = eio(v / 0.35)
    pieza(F, lerp(560, 160, q), lerp(1040, 1010, q), "larga", cel=lerp(118, 92, q), rot=PI2, t=t, brilla=0.5)
    dy, ax, ay = cae(v, 0.15, alto=700, dur=0.3)
    if v > 0.15: pieza(F, 912, 1010 - dy, "larga", cel=92, rot=PI2, t=t, brilla=0.5)
    paso = max(0.04, (td - te - 0.45) / 12); n = max(0, min(12, int((v - 0.4) / paso) + 1))
    for i in range(12):
        b = max(0.0, math.sin((u - i * 0.04) * 9)) if u > 0 else 0
        x, y = 284 + (i % 4) * 160, 850 + (i // 4) * 158 - 16 * b
        pieza(F, x, y, NOM[MED[i]], cel=46, rot=0, t=t, k=back((v - 0.4 - i * paso) / 0.22))
    if n: numero(F, str(n), 560, 1440, 290 * (1 + (0.3 * math.exp(-6 * u) if u > 0 else 0)), BLA if n < 12 else ROJO)
    if u > 0: chip(F, W / 2, CHIP_Y, "EL PEOR CASO", 98, col=ROJO, k=back(u / 0.3))

SALE = ["te", "larga", "cuadro", "ese", "ele", "zeta", "jota"]
def esc_F(F, t, lt, e):
    ty, tv = tw(5, "no") - 0.2 - e["ini"], tw(5, "vaciarla") + 0.1 - e["ini"]
    if lt < ty:
        escenario(F, t, "espacio", piso=PISO)
        tb = tw(5, "bolsa") - e["ini"]
        with camara(F, lt, desde=2.5, hasta=1.0, centro=(540, 1250), t0=0.25, dur=max(0.6, tb - 0.35)):
            bolsa(F, 560, 1520, tam=800, t=t, ver=1.0, sacude=0.4)
        if lt > tb - 0.1: chip(F, W / 2, CHIP_Y, "VAN REVUELTAS", 88, col=AMA, k=back((lt - tb + 0.1) / 0.3))
    else:
        u = lt - ty; D = max(0.8, tv - ty); paso = (D - 0.35) / 7
        llena = lt > tv
        if not llena: liso(F, "5A1FB8", "B23FE0"); rayos(F, 540, 1000, t, AMA, 0.13)
        else: liso(F, "0A7A4B", "5FE08A"); rayos(F, 540, 1000, t, AMA, 0.22)
        n = min(7, int(u / paso))
        pz = [None if i < n else SALE[i] for i in range(7)] if not llena else [SALE[i] if lt - tv > 0.12 + i * 0.03 else None for i in range(7)]
        bx, by = bolsa(F, 560, 1520, tam=740, t=t, ver=1.0, piezas=pz, sacude=0.5, lleno=1.0 - 0.45 * n / 7 if not llena else 0.55 + 0.45 * min(1, (lt - tv) / 0.25))
        if not llena:
            for i in range(7):
                x, y, r, k = arco(u, i * paso, 560, 940, (1240, -160)[i % 2], 1150, alto=60, dur=0.6, vueltas=0.6)
                if i * paso <= u < i * paso + 0.6: pieza(F, x, y, SALE[i], cel=74, rot=r, t=t, k=k)
            chip(F, W / 2, CHIP_Y, f"QUEDAN {7 - n}", 112, col=AMA if n < 7 else ROJO, k=back(u / 0.3))
        else: chip(F, W / 2, CHIP_Y, "TRUCO DE 7", 112, col=CIAN, k=back((lt - tv) / 0.3 + 0.3))

def esc_G(F, t, lt, e):
    tt = tw(6, "tetris") - 0.1; u = t - tt
    if u < 0:
        escenario(F, t, "castillo", piso=PISO)
        tl = max(0.45, tw(6, "mala") - e["ini"] - 0.1)
        xh = 520 + (6 - 3.5) * 94; yb = 1290; lleno = lt > tl + 0.12
        if not lleno:
            torre(F, 520, 1290, cel=94, cols=8, filas=4, hueco=6, t=t)
            pieza(F, xh, lerp(800, yb - 188, (min(1, lt / tl)) ** 3), "larga", cel=94, rot=PI2, t=t, brilla=0.7)
        else:
            with desarma(F, lt, t0=tl + 0.18, caja=(130, 880, 930, 1300), dur=0.9):
                torre(F, 520, 1290, cel=94, cols=8, filas=4, hueco=6, t=t); pieza(F, xh, yb - 188, "larga", cel=94, rot=PI2, t=t)
            destellos(F, 540, 1080, t, n=16, rad=330, k=back((lt - tl - 0.12) / 0.3))
        if lt > tl + 0.12: chip(F, W / 2, CHIP_Y, "4 LÍNEAS", 112, col=LIMA, k=back((lt - tl - 0.12) / 0.3))
    else:
        liso(F, "2A1172", "7B2FE0"); rayos(F, 540, 1000, t, CIAN, 0.15)
        lluvia(F, u, t, 0.3); bolsa(F, BX, BY, tam=BT, t=t, sacude=1.0)
        dado(F, 862, 1000, tam=215, t=t, tacha=min(1, max(0, (t - tw(6, "azar") + 0.1) / 0.25)))
    glitch(F, 840, 1640, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05, dur=max(3.6, e["fin"] - e["ini"] - 0.35))

def gesto_m(t):
    if t < ini(1) or tw(4, "doce") - 0.1 <= t < ini(5) or t > ini(6): return "wow"
    if ini(3) <= t < ini(4): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G}

def sfx():
    r = [("boom", 0.04, 0.16), ("salto", 0.35, 0.1), ("salto", 0.8, 0.1), ("buzz", tw(0, "azar") + 0.25, 0.10)]
    p = (tw(1, "ninguna") - 0.08 - ini(1) - 0.45) / 7
    r += [("tecla", ini(1) + i * p, 0.2) for i in range(7)] + [("magia", tw(1, "ninguna"), 0.15), ("whoosh", ini(2), 0.12), ("magia", tw(2, "otra") + 0.25, 0.14)]
    r += [("trueno", ini(3), 0.26), ("whoosh", tw(3, "por") - 0.1, 0.16), ("boom", ini(4) + 0.3, 0.2), ("boom", tw(4, "doce"), 0.16)]
    r += [("whoosh", ini(5) + 0.25, 0.16), ("caja", tw(5, "vaciarla") + 0.1, 0.14), ("rompe", tw(6, "mala"), 0.24), ("whoosh", tw(6, "tetris") - 0.1, 0.14)]
    return r

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
