"""Short Pixel Diario 2026-12-19 (mañana) — Pokémon tiene un número antes del 1 (responde un comentario).
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-19-1-…). Conejo real gris con fuego aparte; sin Poké Ball,
Pokédex ni logos. Técnica NORMAL (juego de 2010-2011).
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon tiene un número que va antes del 1.", "Pokémon tiene un número que va antes del uno.", 1.04),
 ("B", "Es el cero, y sale antes que los tres iniciales.", "Es el cero, y sale antes que los tres iniciales.", 1.06),
 ("C", "En Pokémon Negro y Blanco abres la lista, y ahí está, solito.", "En Pokémon Negro y Blanco abres la lista, y ahí está, solito.", 1.10),
 ("D", "Pero no podías atraparlo sin un boleto que se regaló unas semanas.", "Pero no podías atraparlo sin un boleto que se regaló unas semanas.", 1.08),
 ("E", "Y en la lista grande, ese mismo Pokémon es el 494.", "Y en la lista grande, ese mismo Pokémon es el cuatrocientos noventa y cuatro.", 1.10),
 ("F", "Entonces… ¿por qué le dieron el cero?", "Entonces... ¿por qué le dieron el cero?", 1.02),
 ("G", "Te lo dice la profesora del juego: para contagiarte su poder de ganar.", "Te lo dice la profesora del juego: para contagiarte su poder de ganar.", 1.06),
 ("H", "Se llama Victini, el Pokémon de la victoria.", "Se llama Victíni, el Pokémon de la victoria.", 1.06),
 ("I", "Así que tenías algo de razón: Pokémon tiene un número que va antes del 1.", "Así que tenías algo de razón: Pokémon tiene un número que va antes del uno.", 1.07),
]
preparar(SEG)
motor.SUBS["claves"] = ["cero", "iniciales", "lista", "solito", "boleto", "semanas", "494", "contagiarte", "ganar", "victini", "victoria", "razón", "antes"]
motor.SUBS["ancho"] = 780
GANCHO["texto"] = "EL POKÉMON NÚMERO 0"
GANCHO["resalta"] = ["0"]
GANCHO["y"] = 545
motor._LARGO.add("cientifico")                                # la profesora: pelo largo

AMA, ROJO, BLA, CIAN, LIMA, ROSA, NAR = hx("FFE53B"), hx("FF2E4D"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178"), hx("FF6FB0"), hx("FF8A2E")
CHIP_Y, PISO = 450, 1300
CX, CY, CR = 500, 1225, 222                                   # el 0 del gancho: mismo lugar y tamaño en A, B, F y el cierre

def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, 1500, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()

def rayos(F, x, y, t, col, a=0.16, n=14):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 0.35)
    for i in range(n):
        an = i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, 1700, an, an + math.pi / n); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill(); c.restore()

def _osc(col, f): return tuple(v * f for v in col[:3])
def _volumen3(c, ruta, col, prof, grosor):
    """cuerpo 3D: contorno, costado oscuro, cara con degradado y brillo. ruta(c) traza la cara"""
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i in (prof, 0):
        c.save(); c.translate(i, i * 0.8); ruta(c); c.restore(); c.set_source_rgba(*hx("1A0E30")); c.set_line_width(grosor); c.stroke()
    for i in range(int(prof), 0, -2):
        c.save(); c.translate(i, i * 0.8); ruta(c); c.restore(); c.set_source_rgba(*_osc(col, 0.5), 1); c.fill()
    ruta(c); c.set_source(lgrad(-260, -300, 260, 300, [(0, tuple(min(1, v * 0.6 + 0.4) for v in col[:3]) + (1,)), (0.45, (*col[:3], 1)), (1, (*_osc(col, 0.78), 1))])); c.fill()

def cero(F, x, y, r, t, col=AMA, rot=0.0, k=1.0, adentro=None, sombra=True):
    """el 0 gigante: dona 3D; adentro(F) dibuja lo que se ve por el hueco (coordenadas locales)"""
    if k <= 0.01: return
    c = F.c
    if sombra: c.save(); c.translate(x, y + r * 1.22 * k); c.scale(1, 0.16); c.arc(0, 0, r * 1.05 * k, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    F.save()
    for q in F.both(): q.translate(x, y); q.rotate(rot); q.scale(k, k)
    def oval(q, a, b): q.save(); q.scale(a, b); q.arc(0, 0, 1, 0, 2 * math.pi); q.restore(); q.close_path()
    ra, rb, ia, ib = r, r * 1.2, r * 0.56, r * 0.76
    oval(c, ia + 6, ib + 6); c.set_source(rgrad(0, 0, 5, ib, [(0, hx("4A1E8A")), (1, hx("170830"))])); c.fill()
    if adentro:
        F.save()
        for q in F.both(): oval(q, ia + 4, ib + 4); q.clip()
        adentro(F); F.restore()
    def ruta(q): oval(q, ra, rb); q.new_sub_path(); oval(q, ia, ib)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    _volumen3(c, ruta, col, r * 0.12, r * 0.1)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.save(); c.scale(1, 1.2); c.arc(0, 0, r * 0.80, 3.5, 4.5); c.restore(); c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(r * 0.09); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    F.restore()

def cifra(F, s, x, y, size, t=0.0, col=CIAN, rot=0.0, k=1.0):
    """número 3D con volumen; (x, y) = centro"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); font(c, size); ex = c.text_extents(s)
    def ruta(q): font(q, size); q.move_to(-ex.x_advance / 2, size * 0.36); q.text_path(s)
    _volumen3(c, ruta, col, size * 0.07, size * 0.07); c.restore()

def conejo(F, x, y, tam, t, cara="feliz", k=1.0, fuego=True, **kw):
    if fuego: poder(F, x, y - tam * 0.42, "fuego", t, r=tam * 0.62, k=k, capa="atras")
    animal(F, x, y, "conejo", tam=tam, cara=cara, t=t, k=k, **kw)

def burbuja(F, t, y=880, k=1.0, palomita=0.0):
    """burbuja de comentario anónima (sin nombre ni foto)"""
    c = F.c; c.save(); c.translate(540, y); c.scale(k, k); c.rotate(0.012 * math.sin(t * 3))
    w, h = 820, 118
    rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 40); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(-60, h / 2 - 8); c.line_to(0, h / 2 - 8); c.line_to(-66, h / 2 + 40); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 40); c.set_source_rgba(1, 1, 1, 1); c.fill()
    texto(c, "“De hecho NO EXISTE pokemon #1”", 0, 2, 45, hx("1C1438"), "Bold")
    rrect(c, -265, -h / 2 - 44, 530, 60, 24); c.set_source_rgba(*hx("E5265A")); c.fill()
    texto(c, "UN SEGUIDOR NOS CORRIGIÓ", 0, -h / 2 - 14, 34, BLA)
    if palomita > 0:
        c.translate(w / 2 + 2, -h / 2 - 18); c.scale(palomita, palomita); c.new_path(); c.arc(0, 0, 54, 0, 6.3); c.set_source_rgba(*hx("17B85A")); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(8); c.stroke()
        c.move_to(-24, 2); c.line_to(-6, 22); c.line_to(26, -20); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

def lineas_golpe(F, x, y, t, col=BLA, n=9, r0=70, r1=150):
    c = F.c
    for i in range(n):
        an = i * 2 * math.pi / n + 0.3; z = 0.6 + 0.4 * math.sin(t * 22 + i * 2)
        c.move_to(x + r0 * math.cos(an), y + r0 * math.sin(an)); c.line_to(x + r1 * z * math.cos(an), y + r1 * z * math.sin(an))
    c.set_source_rgba(*col[:3], 0.95); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def empujon(F, t, lt, u):
    """el 0 empuja al 1 (u<0) y lo saca volando (u>=0). Mismo dibujo en el gancho y en el cierre"""
    emp = abs(math.sin(lt * 7.5 + 1.1))
    if u < 0:
        cifra(F, "1", 858 + 22 * emp, 1215 - 10 * emp, 400, t, CIAN, rot=0.10 + 0.16 * emp)
        cero(F, CX + 34 * emp, CY, CR, t, AMA, rot=0.05 + 0.07 * emp)
        lineas_golpe(F, 765 + 26 * emp, 1060, t, BLA, r0=40, r1=85)
    else:
        if u < 0.9: cifra(F, "1", 870 + 620 * u, 1205 - 1150 * u + 900 * u * u, 400, t, CIAN, rot=0.2 + 7 * u)
        q = math.exp(-4 * u) * math.sin(u * 16)
        cero(F, CX + 60 * ease(u / 0.2) * math.exp(-2.5 * u), CY - 40 * abs(q), CR, t, AMA, rot=0.12 * q)
        if u < 0.3: lineas_golpe(F, 800, 1130, t, AMA, r0=90, r1=270)

# ---------- escenas ----------
def esc_A(F, t, lt, e):
    u = t - (tw(0, "antes") - 0.25)
    if u < 0: liso(F, "1B1A7A", "6A2BE0"); rayos(F, 540, 1100, t, CIAN, 0.16)
    else: liso(F, "D0134F", "FF7A1E"); rayos(F, 540, 1100, t, AMA, 0.22)
    empujon(F, t, lt, u); burbuja(F, t)

def esc_B(F, t, lt, e):
    tr = tw(1, "sale") - 0.1 - e["ini"]; u = lt - tr
    if u < 0: liso(F, "D0134F", "FF7A1E"); rayos(F, 540, 1100, t, AMA, 0.22)
    else: liso(F, "04506B", "12B5A8"); rayos(F, 540, 1100, t, BLA, 0.16)
    v = lt - 0.15
    def dentro0(G):
        sube = back(min(1, max(0, v) / 0.4)); poder(G, 0, 60, "fuego", t, r=115, k=ease(v / 0.3)); animal(G, 0, 175 + 330 * (1 - sube), "conejo", tam=250, cara="sorpresa" if u < 0.9 else "feliz", t=t)
    bote = 0.0
    if u > 0:                                                 # llegan 1, 2 y 3 y chocan con él
        for i, (n, col) in enumerate((("3", LIMA), ("2", ROSA), ("1", CIAN))):
            j = 2 - i; q = ease((u - 0.12 - j * 0.28) / 0.3); w = max(0, u - 0.42 - j * 0.28)
            cifra(F, n, lerp(1350, (905, 905, 905)[i], q), (860, 1090, 1320)[j] - 14 * abs(math.sin(w * 8)), 215, t, col, rot=-0.12 * math.exp(-5 * w))
        bote = math.exp(-3 * u) * math.sin(u * 14)
    cero(F, CX - 14 * bote, CY, CR, t, AMA, rot=0.06 * bote + (0.05 * math.sin(t * 9) if v < 0.5 else 0), adentro=dentro0)
    if u > 0.9: chip(F, W / 2, CHIP_Y, "PRIMERO EN LA FILA", 70, col=AMA, k=back((u - 0.9) / 0.3))

def tarjeta(F, x, y, w, h, num, t, k=1.0, gira=1.0, rot=0.0, col="FFB52E", bicho=True, cara="feliz"):
    """tarjeta de coleccionista propia del canal: número arriba y el conejo en su ventana"""
    if k <= 0.01: return
    F.save()
    for q in F.both(): q.translate(x, y); q.rotate(rot); q.scale(max(0.03, abs(gira)) * k, k)
    c = F.c
    rrect(c, -w / 2 + 14, -h / 2 + 16, w, h, 40); c.set_source_rgba(0, 0, 0, 0.4); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 40); c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, hx("FFFFFF")), (1, hx("D9D3F2"))])); c.fill_preserve(); c.set_source_rgba(*hx("1A0E30")); c.set_line_width(12); c.stroke()
    b = h * 0.27
    rrect(c, -w / 2 + 24, -h / 2 + 24, w - 48, b, 24); c.set_source_rgba(*hx(col)); c.fill()
    texto(c, num, 0, -h / 2 + 24 + b / 2, min(b * 0.92, (w - 48) / 2.1), BLA if col != "FFB52E" else hx("2A1150"))
    hy = -h / 2 + b + 44; hh = h - b - 68
    rrect(c, -w / 2 + 24, hy, w - 48, hh, 24); c.set_source(lgrad(0, hy, 0, hy + hh, [(0, hx("3A2AA8")), (1, hx("7A48F0"))])); c.fill()
    if bicho: animal(F, 0, hy + hh - 18, "conejo", tam=min(w * 0.66, hh * 0.86), cara=cara, t=t)
    else: texto(c, "?", 0, hy + hh / 2, hh * 0.6, hx("FFFFFF", 0.35))
    F.restore()

def esc_C(F, t, lt, e):
    ta = tw(2, "ahí") - 0.15 - e["ini"]; tl = tw(2, "abres") - 0.1 - e["ini"]; u = lt - ta
    if u < 0:
        escenario(F, t, "bosque", x=60 * lt, piso=PISO)
        ab = ease((lt - tl) / 0.45)
        carpeta(F, 395, 1400, tam=540, col="rojo", t=t, abre=ab, k=back((lt + 0.2) / 0.35), texto="LISTA")
        if lt > tl:
            for i in range(4):
                q = ease((lt - tl - 0.08 * i) / 0.5); tarjeta(F, lerp(395, (165, 335, 520, 720)[i], q), lerp(1150, (930, 840, 840, 900)[i], q), 170, 226, f"00{3 - i}" if i < 3 else "000", t, k=q, rot=(-0.25, -0.08, 0.08, 0.2)[i], bicho=False, col=("17A56B", "E0529A", "1F8FE0", "FFB52E")[i])
        persona(F, "civil", 850, 1480, tam=430, cara="feliz" if lt < tl else "sorpresa", gesto="apunta" if lt < tl else "sorpresa", t=t, lt=lt, col=hx("3FA7FF"), k=back((lt + 0.2) / 0.3))
        chip(F, W / 2, CHIP_Y, "REGIÓN TESELIA", 82, col=CIAN, k=back((lt - 0.15) / 0.3))
    else:
        liso(F, "120B3A", "3B1FA0"); c = F.c
        c.move_to(540, 560); c.line_to(130, 1480); c.line_to(950, 1480); c.close_path(); c.set_source(lgrad(0, 560, 0, 1480, [(0, hx("FFF3B0", 0.55)), (1, hx("FFF3B0", 0.08))])); c.fill()
        tarjeta(F, 560, 1120 + flota(t, 10), 520, 690, "000", t, k=back(u / 0.35), rot=0.03 * math.sin(t * 2.4), cara="feliz" if u > 0.7 else "sorpresa")
        chip(F, W / 2, CHIP_Y, "ANTES DEL 001", 88, col=AMA, k=back((u - 0.1) / 0.3))

def boleto(F, x, y, t, k=1.0, sello=0.0, rot=-0.05):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); w, h = 800, 350
    def ruta(q):
        q.new_path(); q.move_to(-w / 2, -h / 2); q.line_to(w / 2, -h / 2)
        for i in range(4): yy = -h / 2 + h * (i + 0.5) / 4; q.line_to(w / 2, yy - 22); q.arc_negative(w / 2, yy, 22, -math.pi / 2, math.pi / 2)
        q.line_to(w / 2, h / 2); q.line_to(-w / 2, h / 2)
        for i in range(4): yy = h / 2 - h * (i + 0.5) / 4; q.line_to(-w / 2, yy + 22); q.arc_negative(-w / 2, yy, 22, math.pi / 2, -math.pi / 2)
        q.close_path()
    _volumen3(c, ruta, hx("FFC13A"), 22, 20)
    rrect(c, -w / 2 + 48, -h / 2 + 34, w - 96, h - 68, 18); c.set_source_rgba(*hx("8A3A00", 0.8)); c.set_line_width(6); c.set_dash([18, 12]); c.stroke(); c.set_dash([])
    c.move_to(-320, 70); c.line_to(-100, 70); c.line_to(-135, 112); c.line_to(-285, 112); c.close_path(); c.set_source_rgba(*hx("C22E3E")); c.fill()   # barquito
    c.move_to(-205, 58); c.line_to(-205, -95); c.line_to(-110, 58); c.close_path(); c.set_source_rgba(*hx("FFFFFF")); c.fill(); c.move_to(-220, 58); c.line_to(-220, -60); c.line_to(-295, 58); c.close_path(); c.fill()
    texto(c, "BARCO A", 110, -62, 72, hx("5A1E00")); texto(c, "LA ISLA", 110, 18, 72, hx("5A1E00"))
    for i in range(11): c.rectangle(-30 + i * 24, 78, 8 + 6 * (i * 7 % 3), 44)
    c.set_source_rgba(*hx("5A1E00")); c.fill()
    if sello > 0:
        c.translate(335, 105); c.rotate(-0.25); c.scale(lerp(2.4, 1, sello), lerp(2.4, 1, sello)); c.arc(0, 0, 88, 0, 6.3); c.set_source_rgba(*hx("E0143C", 0.93 * sello)); c.fill_preserve(); c.set_source_rgba(1, 1, 1, sello); c.set_line_width(9); c.stroke(); texto(c, "GRATIS", 0, 0, 40, hx("FFFFFF", sello))
    c.restore()

def calendario(F, x, y, t, u, dur, n=5):
    """calendario que pierde hojas"""
    c = F.c; paso = dur / n
    c.save(); c.translate(x, y); w, h = 360, 370
    rrect(c, -w / 2 + 12, -h / 2 + 14, w, h, 26); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    idx = max(0, min(n, int(u / paso)))
    def hoja(i):
        rrect(c, -w / 2, -h / 2, w, h, 26); c.set_source_rgba(*hx("FFFFFF")); c.fill_preserve(); c.set_source_rgba(*hx("1A0E30")); c.set_line_width(9); c.stroke()
        rrect(c, -w / 2 + 5, -h / 2 + 5, w - 10, 90, 22); c.set_source_rgba(*ROJO); c.fill()
        if i < n: texto(c, "QUEDAN", 0, -h / 2 + 50, 50, BLA); texto(c, str(n - i), 0, 48, 230, hx("2A1150"))
        else: texto(c, "FIN", 0, 48, 150, ROJO)
    hoja(idx)
    if 0 < idx <= n:
        q = (u - idx * paso) / 0.5
        if q < 1: c.save(); c.translate(260 * q, -120 * q + 620 * q * q); c.rotate(1.8 * q); c.push_group(); hoja(idx - 1); c.pop_group_to_source(); c.paint_with_alpha(1 - q * 0.6); c.restore()
    c.restore()

def esc_D(F, t, lt, e):
    tb = tw(3, "sin") - 0.05 - e["ini"]; ts = tw(3, "que") - 0.05 - e["ini"]; u = lt - tb
    if u < 0:                                                 # el conejo está en su isla y el jugador no puede pasar
        escenario(F, t, "mar", piso=1120)
        c = F.c; c.save(); c.translate(770, 1135); c.scale(1, 0.24); c.arc(0, 0, 260, 0, 6.3); c.restore(); c.set_source(lgrad(0, 1070, 0, 1200, [(0, hx("FFE29A")), (1, hx("D99A4A"))])); c.fill()
        arbol(F, 905, 1120, tam=400, tipo="palma", t=t); conejo(F, 720, 1135, 270, t, "feliz")
        c.rectangle(-60, 1440, 620, 60); c.set_source(lgrad(0, 1440, 0, 1500, [(0, hx("C98548")), (1, hx("7A4520"))])); c.fill()
        for i in range(5): c.rectangle(20 + i * 120, 1500, 34, 300); c.set_source_rgba(*hx("5E3418")); c.fill()
        persona(F, "civil", 390, 1450, tam=470, cara="triste", gesto="saluda", t=t, lt=lt, col=hx("3FA7FF"), k=back((lt + 0.2) / 0.3))
        chip(F, W / 2, CHIP_Y, "EN UNA ISLA", 96, col=BLA, k=back((lt - 0.15) / 0.3))
    else:
        v = lt - ts
        if v < 0: liso(F, "0C5E9E", "28C4E8"); rayos(F, 540, 1000, t, BLA, 0.16)
        else: liso(F, "5A0F86", "E0398E"); rayos(F, 540, 1000, t, AMA, 0.16)
        q = eio(v / 0.35)
        if v > 0: calendario(F, 500, 1290 + 500 * (1 - back(min(1, v / 0.35))), t, v - 0.3, max(0.7, e["fin"] - e["ini"] - ts - 0.6))
        boleto(F, 540, lerp(1080, 890, q), t, k=back(u / 0.3) * lerp(1.0, 0.86, q), sello=min(1, max(0, (u - 0.42) / 0.14)))
        if v > 0.3: chip(F, W / 2, CHIP_Y, "MARZO-ABRIL 2011", 78, col=AMA, k=back((v - 0.3) / 0.3))
    glitch(F, 850, 1660, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)

def esc_E(F, t, lt, e):
    tg = tw(4, "494") - 0.1 - e["ini"]; u = lt - tg
    if u < 0: escenario(F, t, "espacio", piso=PISO)
    else: liso(F, "E8480C", "FFB52E"); rayos(F, 560, 1120, t, BLA, 0.22)
    c = F.c
    if u < 0:                                                 # lluvia de tarjetas: la lista grande
        for i in range(12):
            x = 130 + (i * 337) % 830; y = 780 + ((i * 211 + lt * 620) % 900); a = min(1, (y - 760) / 120)
            tarjeta(F, x, y, 120, 160, str(37 + i * 41), t, k=0.95 * a, rot=0.3 * math.sin(i * 2 + t * 2), bicho=False, col=("17A56B", "E0529A", "1F8FE0")[i % 3])
    if 0.15 < u < 0.55: lineas_golpe(F, 560, 1120, t, BLA, n=14, r0=300, r1=560)
    g = math.cos(math.pi * ease(u / 0.35)) if u > 0 else 1.0
    tarjeta(F, 560, 1120, 500, 660, "494" if g < 0 else "000", t, k=back((lt + 0.15) / 0.3), gira=g, rot=0.04 * math.sin(t * 3), col="1F8FE0" if g < 0 else "FFB52E", cara="confundido" if g < 0 else "feliz")
    if u > 0.2: chip(F, W / 2, CHIP_Y, "TIENE DOS NÚMEROS", 72, col=CIAN, k=back((u - 0.2) / 0.3))

def esc_F(F, t, lt, e):
    tp = tw(5, "por") - 0.1 - e["ini"]; D = e["fin"] - e["ini"]
    liso(F, "0A1440", "2340B0"); rayos(F, 540, 1150, t, CIAN, 0.12)
    z = 1 + 5.5 * eio((lt - tp) / max(0.5, D - tp)) ** 2
    def luz(G):
        r = 60 + 190 * ease(lt / D); cc = G.c; cc.set_source(rgrad(0, 0, 4, r * 1.2, [(0, hx("FFFFFF")), (0.4, hx("FFE27A")), (1, hx("FF8A2E", 0))])); cc.arc(0, 0, r * 1.2, 0, 6.3); cc.fill()
        rayos(G, 0, 0, t * 3, hx("FFF6C0"), 0.35, 10)
    F.save()
    for q in F.both(): q.translate(CX + 40, CY); q.scale(z, z); q.translate(-(CX + 40), -CY)
    cero(F, CX + 40, CY, CR * 1.1, t, AMA, rot=0.05 * math.sin(t * 5), adentro=luz, k=back((lt + 0.2) / 0.3)); F.restore()

def esc_G(F, t, lt, e):
    tp = tw(6, "para") - 0.12 - e["ini"]; u = lt - tp
    if u < 0:
        escenario(F, t, "oficina", piso=PISO)
        persona(F, "cientifico", 660, 1500, tam=620, cara="feliz", gesto="apunta", t=t, lt=lt, k=back((lt + 0.2) / 0.3), pelo="cafe", prop=False)
        tarjeta(F, 205, 985, 250, 330, "000", t, k=back((lt - 0.35) / 0.35), rot=0.06 * math.sin(t * 3))
    else:
        tg = max(0.5, tw(6, "poder") - 0.1 - e["ini"] - tp)
        llega = u > tg
        if not llega: liso(F, "8A1060", "FF6A3A"); rayos(F, 300, 1080, t, AMA, 0.2)
        else: liso(F, "008A7A", "7BEA5A"); rayos(F, 770, 1200, t, BLA, 0.28)
        cero(F, 300, 1040, 165, t, AMA, rot=0.06 * math.sin(t * 6), adentro=lambda G: animal(G, 0, 122, "conejo", tam=172, cara="feliz", t=t))
        c, g = F.c, F.g
        for i in range(16):                                   # el brillo le llega al jugador
            q = (u * 1.25 - i * 0.07) % 1.0 if u * 1.25 > i * 0.07 else -1
            if q < 0: continue
            x = lerp(420, 760, q); y = 1040 + 130 * q - 170 * math.sin(math.pi * q) + 34 * math.sin(i * 2.1); r = 13 + 9 * (i % 3)
            for cc, al in ((c, 1), (g, 0.8)): motor._estrella_camino(cc, x, y, r * 1.4, rot=t * 4 + i); cc.set_source_rgba(*(AMA if i % 2 else BLA)[:3], al); cc.fill()
        persona(F, "civil", 770, 1500, tam=560, cara="feliz" if llega else "sorpresa", gesto="festeja" if llega else "quieto", t=t, lt=u - tg if llega else u, col=hx("3FA7FF"), salto=0.0)
        if llega: destellos(F, 770, 1180, t, n=14, rad=300, k=back((u - tg) / 0.3)); chip(F, W / 2, CHIP_Y, "UN REGALO PARA TI", 76, col=AMA, k=back((u - tg) / 0.3))

def esc_H(F, t, lt, e):
    tv = tw(7, "victoria") - 0.35 - e["ini"]; u = lt - tv
    c = F.c
    if u < 0: escenario(F, t, "castillo", piso=PISO)
    else: liso(F, "3A12B8", "FF4FA0"); rayos(F, 625, 1080, t, AMA, 0.34)
    for x, h, n, w in ((405, 110, "2", 220), (845, 80, "3", 220), (625, 200, "1", 240)):
        rrect(c, x - w / 2, 1480 - h, w, h + 40, 14); c.set_source(lgrad(x - w / 2, 0, x + w / 2, 0, [(0, hx("FFE38A")), (1, hx("D98A1E"))])); c.fill_preserve(); c.set_source_rgba(*hx("1A0E30")); c.set_line_width(9); c.stroke(); texto(c, n, x, 1480 - h / 2 + 6, min(100, h * 0.8), hx("6A3200"))
    dy, ax, ay = cae(lt, 0.0, alto=160, dur=0.25)
    conejo(F, 625, 1280 - dy, 440, t, "feliz")
    if u > 0:
        trofeo(F, 868, 1398, tam=270, t=t, k=back(u / 0.3)); destellos(F, 625, 1080, t, n=18, rad=380, k=back(u / 0.3))
    chip(F, W / 2, CHIP_Y, "MIDE 40 CM", 100, col=CIAN, k=back((lt - 0.3) / 0.3))

def esc_I(F, t, lt, e):
    tp = tw(8, "pokémon") - 0.12 - e["ini"]; u = lt - tp
    if u < 0:
        liso(F, "0A7A4B", "4FD67E"); rayos(F, 540, 1100, t, AMA, 0.18)
        persona(F, "civil", 560, 1520, tam=455, cara="feliz", gesto="festeja", t=t, lt=lt, col=hx("FF7A5C"), k=back((lt + 0.2) / 0.3))
        burbuja(F, t, y=890, k=back((lt + 0.15) / 0.3), palomita=back(max(0, lt - (tw(8, "razón") - 0.2 - e["ini"])) / 0.25))
    else:
        liso(F, "1B1A7A", "6A2BE0"); rayos(F, 540, 1100, t, CIAN, 0.16)
        empujon(F, t, u, -1); burbuja(F, t, palomita=1.0)
    glitch(F, 850, 1750, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05, dur=3.9)

def gesto_m(t):
    if t < ini(1) or tw(4, "494") - 0.1 <= t < ini(5) or t > tw(6, "para"): return "wow"
    if ini(3) <= t < ini(4) or ini(5) <= t < ini(6): return "duda"
    return "feliz"
usar_gestos(gesto_m)

ESCENAS = dict(A=esc_A, B=esc_B, C=esc_C, D=esc_D, E=esc_E, F=esc_F, G=esc_G, H=esc_H, I=esc_I)

def sfx():
    r = [("boom", 0.02, 0.18), ("whoosh", tw(0, "antes") - 0.25, 0.2), ("rompe", tw(0, "antes") - 0.22, 0.2)]
    r += [("salto", ini(1) + 0.15, 0.14), ("boom", tw(1, "sale") + 0.3, 0.14), ("whoosh", tw(2, "abres") - 0.1, 0.16), ("magia", tw(2, "ahí") - 0.1, 0.16)]
    r += [("whoosh", tw(3, "sin"), 0.16), ("caja", tw(3, "sin") + 0.45, 0.16), ("whoosh", tw(4, "494") - 0.1, 0.18), ("boom", tw(4, "494") + 0.15, 0.16)]
    r += [("whoosh", tw(5, "por"), 0.18), ("magia", tw(6, "para"), 0.2), ("ding", tw(8, "razón"), 0.16), ("whoosh", tw(8, "pokémon") - 0.1, 0.15)]
    return r

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
