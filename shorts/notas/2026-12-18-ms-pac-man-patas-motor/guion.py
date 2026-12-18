"""Short Pixel Diario 2026-12-18 (mañana) — Ms. Pac-Man nació con patas y otro nombre.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-18-1-ms-pac-man-patas.md).
Nada de Pac-Man, Ms. Pac-Man, fantasmas, laberintos ni logos reales: una criatura redonda CORAL con antenitas, piernas larguísimas y
zapatos (nunca amarilla, sin moño, sin labios, sin boca de rebanada), monstruos genéricos y un laberinto inventado.
Técnica: PIXEL ART (arcade de 1981-82): motor.RETRO["on"] = True.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True
motor.AIRE["on"] = False      # el espacio bajo los subtítulos se cuida a mano

SEG = [
 ("A", "Ms Pac-Man nació con patas, y ni siquiera era ella.", "Mis Pac Man nació con patas, y ni siquiera era ella.", 1.06),
 ("B", "Era él, una bolita de piernas largas: Crazy Otto.", "Era él, una bolita de piernas largas: Creisi Oto.", 1.08),
 ("C", "Corría por el laberinto y no comía fantasmas: comía monstruos.", "Corría por el laberinto y no comía fantasmas: comía monstruos.", 1.10),
 ("D", "Pero Otto no era de los dueños de Pac-Man.", "Pero Oto no era de los dueños de Pac Man.", 1.07),
 ("D", "Lo armaron unos estudiantes, metiéndole mano a la máquina sin permiso.", "Lo armaron unos estudiantes, metiéndole mano a la máquina sin permiso.", 1.10),
 ("F", "¿Y las patas? Para que no los demandaran: así ya no era Pac-Man.", "¿Y las patas? Para que no los demandaran: así ya no era Pac Man.", 1.08),
 ("G", "Los que vendían Pac-Man lo compraron… y adiós patas.", "Los que vendían Pac Man lo compraron... y adiós patas.", 1.08),
 ("H", "Por eso Ms Pac-Man nació con patas.", "Por eso Mis Pac Man nació con patas.", 1.06),
]
preparar(SEG)
for s in motor.voz:                       # "Ms. Pac-Man" y "Crazy Otto" nunca se parten en dos subtítulos
    p, i = s["pal"], 0
    while i < len(p) - 1:
        if p[i][0] in ("Ms", "Crazy"): p[i] = [("Ms. " if p[i][0] == "Ms" else "Crazy ") + p[i + 1][0], p[i][1], p[i + 1][2]]; del p[i + 1]
        i += 1
SUB_Y = 640
motor.SUBS["claves"] = ["crazyotto", "laberinto", "monstruos", "dueños", "estudiantes", "permiso", "patas", "demandaran", "compraron"]
_cl = {motor._plano(w) for w in motor.SUBS["claves"]} | {"mspacman"}
for s in motor.voz:                       # un poco más de aire antes de la palabra que crece (si no, se pegan)
    for a, b in zip(s["pal"], s["pal"][1:]):
        if motor._plano(b[0]) in _cl and a[0][-1] not in ".?!…:,": a[0] += " "
GANCHO["texto"] = "MS. PAC-MAN TENÍA PATAS"
GANCHO["resalta"] = ["PATAS"]
GANCHO["y"] = 545

AMA, ROJO, BLA, CIAN, LIMA, ROSA = hx("FFE53B"), hx("FF3B55"), hx("FFFFFF"), hx("3FE3FF"), hx("B6FF3B"), hx("FF5FC8")
TINTA = hx("120818")
CHIP_Y, PISO = 450, 1380
ZAP = hx("7A4BFF")

# ---------- el protagonista: criatura() del motor con piernas larguísimas ----------
_piernas0 = motor._cr_piernas
PI = {"L": 0.0, "corre": 0.0, "zap": True}
def _piernas_largas(c, base, luz, osc, linea, lw, t, PL, camina, salto):
    L = PI["L"]
    if L <= 0.02 and not PI["zap"]: return _piernas0(c, base, luz, osc, linea, lw, t, PL, camina, salto)
    n = int(math.floor(t * 8 + 1e-6)) % 4
    for sd in (-1, 1):
        ph = (n + (0 if sd < 0 else 2)) % 4 * math.pi / 2; r = PI["corre"]
        x0, y0 = sd * 0.34, 0.5; fx = lerp(sd * 0.42, 0.10 + sd * 0.16 + 0.62 * math.cos(ph), r); fy = 0.86 + L - 0.42 * min(1, L) * max(0, math.sin(ph)) * r
        kx, ky = (x0 + fx) / 2 + 0.34 * r * min(1, L), (y0 + fy) / 2 - 0.05
        if L > 0.02: motor._cr_pincel(c, lambda q: (q.move_to(x0, y0), q.curve_to(lerp(x0, kx, 0.8), ky - 0.1, lerp(fx, kx, 0.8), ky + 0.1, fx, fy - 0.12)), 0.27, base, luz, osc, linea, lw)
        c.save(); c.translate(fx + (0.14 if r else sd * 0.08), fy); c.rotate(0.35 * max(0, math.sin(ph)) * r); c.save(); c.scale(0.42, 0.21); c.arc(0, 0, 1, math.pi, 0); c.line_to(1, 0.62); c.line_to(-1, 0.62); c.close_path(); c.restore()
        c.set_source_rgba(*linea, 1); c.set_line_width(lw * 1.9); c.stroke_preserve(); c.set_source_rgba(*ZAP[:3], 1); c.fill()
        c.rectangle(-0.40, 0.06, 0.80, 0.08); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore()
motor._cr_piernas = _piernas_largas
_cria = motor.criatura
def otto(F, x, y, tam=360, L=1.65, corre=1.0, cara="feliz", gesto="quieto", t=0.0, lt=None, k=1.0, rebota=True):
    """(x, y) = suelo bajo los zapatos. Alto total ≈ tam * (1.07 + 0.47 L)"""
    if k <= 0.02: return
    u = tam / 2 * 0.94
    def dib(f, tq, lq, kq):
        g0 = dict(PI); PI.update(L=L, corre=corre, zap=True)
        b = (8 if int(math.floor(tq * 8 + 1e-6)) % 2 else 0) * corre if rebota else 0
        try: _cria(f, x, y - (L * u + b) * kq, tam, "coral", "bola", cara, tq, 0.5 if corre else None, kq, 1.0, False, False, 0.0, 0.0, 0, gesto, lq, 0.0)
        finally: PI.clear(); PI.update(g0)
    if motor.RETRO["on"] and motor._NITIDO[0] is not None and not motor._SPRITE[0]:
        motor._sprite(F, dib, x, y, ("otto",), t, lt, k, 1.0, sombra=(tam * 0.46, tam * 0.09), extra=[ZAP, hx("FFFFFF")])
    else: dib(F, t, lt, k)
def monstruo(F, *a, **kw):                # criaturas normales, con sus piernitas de siempre
    g0 = dict(PI); PI.update(L=0.0, zap=False)
    try: criatura(F, *a, **kw)
    finally: PI.clear(); PI.update(g0)
# cuando el motor vuelve a llamar a la función dentro del sprite, PI ya trae su valor (todo es síncrono)
PI["zap"] = False

# ---------- dibujos propios ----------
def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, 1500, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
def rayos(F, x, y, t, col, a=0.16, n=14):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 0.35)
    for i in range(n):
        an = i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, 1900, an, an + math.pi / n); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill(); c.restore()
def piso(F, y, col="1A0B3A", borde=ROSA):
    c = F.c; c.rectangle(-900, y, W + 1800, 1400); c.set_source_rgba(*hx(col)); c.fill(); c.rectangle(-900, y, W + 1800, 12); c.set_source_rgba(*borde[:3], 1); c.fill()

def laberinto(F, x):
    """laberinto inventado que corre hacia la izquierda: bloques redondeados magenta sobre verde noche y puntitos cuadrados"""
    c = F.c; c.set_source_rgba(*hx("04201F")); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    for fila, (y0, h) in enumerate(((-70, 140), (225, 105), (745, 150), (1480, 170), (1720, 260))):
        ws = (300, 180, 420, 240); per = sum(ws) + 4 * 90; q = -((x * 1.0 + fila * 170) % per) - per
        while q < W + 200:
            for w in ws:
                if q + w > -100 and q < W + 100:
                    rrect(c, q, y0, w, h, 46); c.set_source_rgba(*hx("0C3D3A")); c.fill_preserve(); c.set_source_rgba(*ROSA[:3], 1); c.set_line_width(17); c.stroke()
                    rrect(F.g, q, y0, w, h, 46); F.g.set_source_rgba(*ROSA[:3], 0.28); F.g.set_line_width(14); F.g.stroke()
                q += w + 90
    for i in range(-1, 12):
        q = i * 120 - (x % 120); c.rectangle(q, 1432, 24, 24)
        c.rectangle(q, 1672, 24, 24)
    c.set_source_rgba(*CIAN[:3], 1); c.fill()

def sello(F, x, y, w, tx1, tx2, u, rot=-0.12):
    if u <= 0: return
    c = F.c; z = 1 + 1.6 * (1 - ease(u / 0.16)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); h = w * 0.62
    rrect(c, -w / 2, -h / 2, w, h, 28); c.set_source_rgba(*hx("FFF1F1")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(15); c.stroke()
    texto(c, tx1, 0, -h * 0.2, w * 0.27, ROJO); texto(c, tx2, 0, h * 0.2, w * 0.2, ROJO); c.restore()

def placa(F, x, y, w, tx, rot=0.0):
    """gafete con el nombre"""
    c = F.c; h = w * 0.52; c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 30); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(14); c.stroke()
    rrect(c, -w / 2 + 8, -h / 2 + 8, w - 16, h * 0.3, 22); c.set_source_rgba(*hx("12A6C8")); c.fill()
    texto(c, tx, 0, h * 0.14, h * 0.5, TINTA); c.restore()

def maquina(F, x, y, w, t, abre=0.0):
    """maquinita genérica vista por detrás, con la tapa abierta; (x, y) = centro de la base"""
    c = F.c; h = w * 1.45; x0, y0 = x - w / 2, y - h
    motor._pieza(c, lambda q: rrect(q, x0, y0, w, h, 36), hx("12A6C8"), (x0, y0, x0 + w, y), lw=12, brillo=False)
    rrect(c, x0 + w * 0.12, y0 + h * 0.2, w * 0.76, h * 0.62, 20); c.set_source_rgba(*hx("0B1030")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(10); c.stroke()
    bx, by, bw, bh = x0 + w * 0.17, y0 + h * 0.25, w * 0.66, h * 0.52
    if abre > 0.05:
        rrect(c, bx, by, bw, bh, 12); c.set_source_rgba(*hx("1B8A4B")); c.fill()
        for i in range(5):
            yy = by + bh * (0.14 + 0.18 * i); c.move_to(bx + 12, yy); c.line_to(bx + bw * 0.4, yy); c.line_to(bx + bw * 0.5, yy + 26); c.line_to(bx + bw - 12, yy + 26)
        c.set_source_rgba(*hx("B6FF3B")); c.set_line_width(9); c.stroke()
        for i, (u, v) in enumerate(((0.12, 0.08), (0.58, 0.12), (0.14, 0.58), (0.56, 0.62))):
            rrect(c, bx + bw * u, by + bh * v, bw * 0.3, bh * 0.22, 6); c.set_source_rgba(*(TINTA if int(t * 6) % 4 != i else AMA)); c.fill_preserve(); c.set_source_rgba(*hx("DDE4FF")); c.set_line_width(8); c.stroke()
    if abre < 0.98:                        # la tapa se cae de lado
        c.save(); c.translate(x0 + w * 0.12, y - h * 0.18); c.rotate(-1.45 * ease(abre)); rrect(c, 0, -h * 0.62, w * 0.76, h * 0.62, 20); c.set_source_rgba(*hx("0A6E8C")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(10); c.stroke()
        for j in range(4): rrect(c, w * 0.14, -h * 0.5 + j * h * 0.09, w * 0.48, 16, 8); c.set_source_rgba(*TINTA[:3], 1); c.fill()
        c.restore()
    return x0 + w / 2, by + bh / 2
def chispas(F, x, y, t, r=240, n=10):
    c = F.c
    for i in range(n):
        u = (t * 2.3 + i * 0.37) % 1; an = i * 2.4 + int(t * 2.3 + i * 0.37) * 1.7; q = r * (0.25 + 0.75 * u); s = 30 * (1 - u) + 8
        c.rectangle(x + q * math.cos(an) - s / 2, y + q * math.sin(an) * 0.8 + 130 * u * u - s / 2, s, s); c.set_source_rgba(*(AMA if i % 2 else BLA)[:3], 1); c.fill()

def maletin(F, x, y, w, t, abre, k=1.0):
    """maletín lleno de monedas; (x, y) = centro de la base"""
    if k <= 0.02: return
    c = F.c; h = w * 0.46; F.save()
    for q in F.both(): q.translate(x, y); q.scale(k, k); q.translate(-x, -y)
    ht = h * 1.0 * ease(abre); cu = hx("8A3FD6")
    if ht > 20: motor._pieza(c, lambda q: rrect(q, x - w / 2, y - h - ht, w, ht + 30, 26), hx("6A2BB0"), (x - w / 2, y - h - ht, x + w / 2, y - h), lw=12, brillo=False); rrect(c, x - w / 2 + 28, y - h - ht + 28, w - 56, max(4, ht - 30), 14); c.set_source_rgba(*hx("2A0E5E")); c.fill()
    if abre > 0.4:
        for i in range(9): moneda(F, x - w * 0.38 + i * w * 0.095, y - h - 8 - 34 * (i % 2) - 12 * abs(math.sin(t * 6 + i)), r=58, t=t, giro=0, simbolo="1")
    motor._pieza(c, lambda q: rrect(q, x - w / 2, y - h, w, h, 30), cu, (x - w / 2, y - h, x + w / 2, y), lw=12, brillo=False)
    rrect(c, x - 70, y - h + 24, 140, 54, 14); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(9); c.stroke()
    F.restore()

def lluvia_monedas(F, t, n=9):
    for i in range(n):
        u = (t * 0.9 + i * 0.377) % 1; moneda(F, 90 + (i * 397) % 900, 760 + 760 * u, r=52, t=t + i, giro=1, simbolo="1")

# ---------- escenas ----------
OX, OY, OT = 600, 1475, 372       # Otto en el gancho: mismo lugar y tamaño en A, B y H
T_CORTE = 1.45
def esc_A(F, t, lt, e, final=False):
    if final or lt < T_CORTE:
        escenario(F, t, "arcade", x=420 * lt, piso=PISO)
        otto(F, OX, OY, OT, L=1.45, corre=1, cara="feliz", t=t if not final else lt, lt=lt)
    else:
        u = lt - T_CORTE
        liso(F, "0E4A6E", "16B8C8"); rayos(F, OX, 1130, t, AMA, 0.22); piso(F, PISO, "0A2A4A", AMA)
        otto(F, OX, OY, OT, L=1.45, corre=0, cara="sorpresa" if t > tw(0, "ni") else "feliz", gesto="saluda", t=t, lt=u)

def esc_B(F, t, lt, e):
    tp, tc = tw(1, "piernas") - 0.12, tw(1, "crazy") - 0.12
    if t < tp:
        # sin piernas largas: se encogen de golpe, la bolita queda en el suelo
        liso(F, "5A1E9E", "C23BD6"); rayos(F, OX, 1300, t, BLA, 0.14); piso(F, PISO, "2A0E5E", CIAN)
        q = 1 - ease(lt / 0.28); otto(F, OX, OY, OT, L=1.45 * q, corre=0, cara="feliz", gesto="festeja" if lt > 0.3 else "quieto", t=t, lt=lt)
        chip(F, W / 2, CHIP_Y, "1981", 150, col=AMA, k=back((lt - 0.1) / 0.3))
        flecha_y = 1050 + 18 * math.sin(t * 9)
        if lt > 0.35: flecha(F, OX, flecha_y - 60, tam=120, col="oro", rot=math.pi / 2, t=t)
    elif t < tc:
        u = t - tp; escenario(F, t, "ciudad", x=520 * u, piso=PISO)
        L = 1.45 + 0.0 if u > 0.6 else 1.45 * (1 + 0.16 * math.exp(-5 * u) * math.cos(20 * u)) * ease(u / 0.16)
        otto(F, OX, OY, OT, L=max(0.05, L), corre=1 if u > 0.35 else 0, cara="feliz", t=t, lt=u)
        chip(F, W / 2, CHIP_Y, "CASI PURA RODILLA", 84, col=LIMA, k=back(u / 0.3))
    else:
        u = t - tc; liso(F, "0A5A3A", "19C46A"); rayos(F, OX, 1130, t, AMA, 0.16); piso(F, PISO, "063A2A", AMA)
        dy = 0
        otto(F, OX - 110, OY, OT, L=1.45, corre=0, cara="contento", gesto="apunta", t=t, lt=u)
        placa(F, lerp(1300, 860, back(u / 0.35)), 1190, 280, "OTTO", rot=0.1 * math.exp(-3 * u) * math.sin(u * 18) - 0.06)
        chip(F, W / 2, CHIP_Y, "SU NOMBRE DE ANTES", 68, col=AMA, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    tn, tm = tw(2, "no") - 0.1, tw(2, "monstruos") - 0.25
    x = 640 * lt; laberinto(F, x)
    if t < tn:
        otto(F, 410, 1440, 255, L=1.35, corre=1, cara="feliz", t=t, lt=lt)
        for i, (col, fm) in enumerate((("violeta", "gota"), ("cielo", "nube"), ("lima", "frijol"))):
            monstruo(F, 635 + i * 135 + 12 * math.sin(t * 7 + i), 1440 - 150 * (i % 2) * 0, tam=180, col=col, forma=fm, cara="sorpresa", gesto="miedo", camina=1, t=t + i * 0.12, lt=1, mira=-1, semilla=i)
        chip(F, W / 2, CHIP_Y, "TODOS CON PRISA", 92, col=AMA, k=back((lt - 0.1) / 0.3))
    else:
        # acercamiento: Otto alcanza al monstruo violeta y se lo traga
        u = t - tn; v = t - tm
        c = F.c; c.rectangle(-100, 560, W + 200, 1000); c.set_source_rgba(*hx("04201F", 0.80)); c.fill(); piso(F, 1440, "0C3D3A", ROSA)
        p = ease(v / 0.35)
        if v < 0.35:
            monstruo(F, lerp(840, 550, p), lerp(1440, 1080, p), tam=310 * (1 - 0.8 * p), col="violeta", forma="gota", cara="sorpresa", gesto="miedo", t=t, lt=1, mira=-1)
        if v >= 0.35: chispas(F, 520, 1080, v, r=430, n=12)
        otto(F, 480 + (25 * math.sin(math.pi * min(1, max(0, v / 0.4)))), 1440, 350, L=1.3, corre=0 if v > 0.35 else 1, cara="feliz" if v < 0.35 else "contento", gesto="quieto" if v < 0.35 else "festeja", t=t, lt=u if v < 0.35 else v - 0.35)
        if v >= 0.35: texto(c, "¡ÑAM!", 835, 1260 - 30 * ease((v - 0.35) / 0.3), 112, AMA)
        chip(F, W / 2, CHIP_Y, "LA CENA CORRE" if v < 0 else "MENÚ DEL DÍA", 96, col=CIAN, k=back((u if v < 0 else v) / 0.3))

def esc_D(F, t, lt, e):
    if t < ini(4): toma_tormenta(F, t, lt, e)
    else: esc_E(F, t, t - ini(4), e)
    if lt < 4.35: glitch(F, 830, 1600, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05, dur=4.2)

def toma_tormenta(F, t, lt, e):
    tc = tw(3, "de") - 0.1
    escenario(F, t, "tormenta", piso=PISO)
    if t < tc and int(lt * 3.1) % 3 == 0: rayo(F, 820, 560, 700, 1050, p=min(1, (lt * 3.1 % 1) * 4), semilla=int(t * 10) % 4)
    otto(F, 460, 1440, 330, L=1.45, corre=0, cara="sorpresa" if t > tc else "triste", gesto="miedo", t=t, lt=lt)
    sello(F, 790, 985, 370, "NO", "OFICIAL", t - tc)
    chip(F, W / 2, CHIP_Y, "PROBLEMA EN CAMINO", 68, col=ROJO, k=back((lt - 0.1) / 0.3))

def esc_E(F, t, lt, e):
    tm, ts = tw(4, "metiéndole") - 0.1, tw(4, "sin") - 0.12
    if t < tm:
        escenario(F, t, "arcade", x=500, piso=PISO)
        maquina(F, 640, 1400, 350, t, abre=0)
        persona(F, "civil", 415, 1430, tam=470, col=hx("FF7A5C"), cara="feliz", gesto="piensa", mira=1, t=t, lt=lt, k=entra(lt, 0.05, 0.25))
        persona(F, "civil", 870, 1430, tam=470, col=hx("FFC23A"), pelo="negro", piel="clara", cara="contento", gesto="saluda", t=t, lt=lt, k=entra(lt, 0.2, 0.25))
        chip(F, W / 2, CHIP_Y, "EQUIPO DEL MIT", 100, col=CIAN, k=back(lt / 0.3))
    elif t < ts:
        u = t - tm; liso(F, "3A0E2E", "B0245A"); rayos(F, 540, 1080, t, AMA, 0.14)
        mx, my = maquina(F, 590, 1500, 560, t, abre=min(1, u / 0.35))
        if u > 0.25:
            c = F.c                         # dos manos con desarmador
            for sd, col in ((-1, "FF7A5C"), (1, "FFC23A")):
                q = ease((u - 0.25) / 0.25); hx0 = mx + sd * lerp(760, 190, q); yy = my + 40 + sd * 70 + 12 * math.sin(t * 22)
                motor._cr_pincel(c, lambda k_: (k_.move_to(mx + sd * 900, yy + 150), k_.line_to(hx0 + sd * 90, yy + 20)), 105, hx(col)[:3], hx("FFFFFF")[:3], tuple(v * 0.5 for v in hx(col)[:3]), TINTA[:3], 14)
                c.rectangle(hx0 - sd * 10 - (80 if sd > 0 else 0), yy - 10, 80, 20); c.set_source_rgba(*hx("DDE4FF")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(8); c.stroke()
                motor._pieza(c, motor._elipse(hx0 + sd * 70, yy + 10, 72, 62), hx("E8AE7E"), (hx0 + sd * 70 - 72, yy - 52, hx0 + sd * 70 + 72, yy + 72), lw=12, brillo=False)
            chispas(F, mx, my, t, r=300, n=12)
        chip(F, W / 2, CHIP_Y, "SIN LOS PLANOS", 100, col=AMA, k=back(u / 0.3))
    else:
        u = t - ts; escenario(F, t, "arcade", x=900, piso=PISO)
        F.c.rectangle(-200, -200, W + 400, H + 400); F.c.set_source_rgba(0.75, 0.02, 0.12, 0.42 + 0.18 * (int(t * 6) % 2)); F.c.fill()
        persona(F, "civil", 440, 1430, tam=500, col=hx("FF7A5C"), cara="sorpresa", gesto="sorpresa", t=t, lt=u)
        persona(F, "civil", 800, 1430, tam=500, col=hx("FFC23A"), pelo="negro", piel="clara", cara="sorpresa", gesto="sorpresa", t=t, lt=u)
        chip(F, W / 2, CHIP_Y, "¡ALARMA!", 130, col=ROJO, k=back(u / 0.25))

def esc_F(F, t, lt, e):
    tp, ta = tw(5, "para") - 0.12, tw(5, "así") - 0.12
    if t < tp:
        # pies gigantes
        liso(F, "FF7A1F", "D6283C"); rayos(F, 540, 1100, t, AMA, 0.2); piso(F, 1400, "5A0A20", AMA)
        otto(F, 600, 1500, 700, L=1.9, corre=1, t=t, lt=lt)
        c = F.c; c.set_source(lgrad(0, 250, 0, 800, [(0, hx("FF7A1F")), (0.8, hx("F9671F")), (1, hx("F9671F", 0))])); c.rectangle(-100, -100, W + 200, 900); c.fill()
        chip(F, W / 2, CHIP_Y, "TALLA 45", 130, col=AMA, k=back(lt / 0.25))
    else:
        u = t - tp; v = t - ta
        ang = 0.16 * math.sin(t * 4) * (v < 0) + (0.24 * (1 - math.exp(-7 * v) * math.cos(13 * v)) if v >= 0 else 0)
        with camara(F, u, desde=2.0, hasta=1.0, centro=(850, 1000), t0=0.15, dur=0.75):
            escenario(F, t, "castillo", piso=PISO)
            F.save(); [(q.translate(540, 1440), q.scale(0.85, 0.85), q.translate(-540, -1440)) for q in F.both()]
            a, b = balanza(F, 540, 880, ang)
            otto(F, a[0], a[1] + 6, 215, L=0.0, corre=0, cara="enojo" if v >= 0 else "confundido", gesto="quieto", t=t, lt=u)
            otto(F, b[0], b[1] + 6, 185, L=1.05, corre=0, cara="contento" if v >= 0 else "concentrado", gesto="festeja" if v >= 0 else "quieto", t=t, lt=max(0, v)); F.restore()
        chip(F, W / 2, CHIP_Y, "PLAN LEGAL" if v < 0 else "OTRO PERSONAJE", 110 if v < 0 else 84, col=CIAN if v < 0 else LIMA, k=back((u if v < 0 else v) / 0.3))

def esc_G(F, t, lt, e):
    tc, td = tw(6, "compraron") - 0.15, tw(6, "adiós") - 0.1
    if t < tc:
        liso(F, "3B1480", "8E3BFF"); rayos(F, 540, 1200, t, AMA, 0.18); piso(F, PISO, "1A0B3A", AMA)
        maletin(F, 590, 1470, 600, t, min(1, max(0, (lt - 0.35) / 0.35)), k=entra(lt, 0, 0.25))
        chip(F, W / 2, CHIP_Y, "TRATO HECHO", 110, col=AMA, k=back((lt - 0.1) / 0.3))
    elif t < td:
        u = t - tc; escenario(F, t, "oficina", x=200, piso=PISO); lluvia_monedas(F, t)
        otto(F, 530, 1450, 340, L=1.45, corre=0, cara="contento", gesto="festeja", t=t, lt=u)
        chip(F, W / 2, CHIP_Y, "OCTUBRE DE 1981", 92, col=LIMA, k=back(u / 0.3))
    else:
        u = t - td; liso(F, "0B1440", "2A4BD6"); rayos(F, 530, 1250, t, CIAN, 0.14); piso(F, PISO, "0A0F30", CIAN)
        x, y, T = 530, 1475, 372; L = 1.45; alto = L * T / 2 * 0.94
        with desarma(F, u, t0=0.02, caja=(x - 230, int(y - alto - 30), x + 250, y + 30), dur=0.9):
            for q in F.both(): q.rectangle(x - 230, y - alto - 30, 480, alto + 60); q.clip()
            otto(F, x, y, T, L=L, corre=0, t=t, lt=0, rebota=False)
        for q in F.both(): q.reset_clip()
        dy = alto * max(0, 1 - max(0, (u - 0.18) / 0.3) ** 2)
        # solo el cuerpo, sin zapatos
        g0 = dict(PI); ap = 1 - 0.0
        otto_cuerpo(F, x, y - dy, T, "sorpresa" if u < 0.9 else "triste", t, u)
        chip(F, W / 2, CHIP_Y, "A LA VENTA: ENERO 1982", 70, col=AMA, k=back((u - 0.25) / 0.3))
    glitch(F, 875, 1600, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.02, dur=e["fin"] - e["ini"] - 0.05)

def otto_cuerpo(F, x, y, tam, cara, t, lt):
    global _sin
    g = motor._cr_piernas; motor._cr_piernas = lambda *a, **k: None
    try:
        dib = lambda f, tq, lq, kq: _cria(f, x, y + tam * 0.06, tam, "coral", "bola", cara, tq, None, kq, 1.0, False, False, 0.0, 0.0, 0, "sorpresa" if cara == "sorpresa" else "triste", lq, 0.0)
        motor._sprite(F, dib, x, y, ("otto",), t, lt, 1.0, 1.0, sombra=(tam * 0.46, tam * 0.09), extra=[ZAP, hx("FFFFFF")]) if motor._NITIDO[0] is not None else dib(F, t, lt, 1.0)
    finally: motor._cr_piernas = g

def esc_H(F, t, lt, e):
    tm = tw(7, "nació") - 0.15
    if t < tm:
        liso(F, "0E4A6E", "16B8C8"); rayos(F, OX, 1130, t, AMA, 0.22); piso(F, PISO, "0A2A4A", AMA)
        a = lt - 0.35
        if a < 0: otto_cuerpo(F, OX, OY, OT, "sorpresa", t, lt)
        else: otto(F, OX, OY, OT, L=1.45 * ease(a / 0.16) * (1 + 0.18 * math.exp(-5 * a) * math.cos(18 * a)), corre=0, cara="contento", gesto="festeja" if a > 0.3 else "quieto", t=t, lt=lt)
        chip(F, W / 2, CHIP_Y, "¡REGRESARON!", 100, col=AMA, k=back(a / 0.3))
    else: esc_A(F, t, t - tm, e, final=True)

def gesto_m(t):
    if t < ini(1) or t >= tw(6, "adiós") - 0.1 and t < ini(7) or tw(2, "monstruos") <= t < ini(3): return "wow"
    if ini(3) <= t < ini(4) or ini(5) <= t < tw(5, "para"): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "F": esc_F, "G": esc_G, "H": esc_H}

def sfx():
    ev = [("boom", 0.04, 0.16)] + [("tecla", 0.15 + 0.25 * j, 0.1) for j in range(5)] + [("salto", T_CORTE, 0.16),
          ("salto", tw(1, "piernas") - 0.1, 0.18), ("boom", tw(1, "crazy") + 0.25, 0.16),
          ("magia", tw(2, "monstruos") + 0.08, 0.2), ("trueno", ini(3) + 0.05, 0.34), ("boom", tw(3, "de") + 0.03, 0.2),
          ("rompe", tw(4, "metiéndole"), 0.2), ("buzz", tw(4, "metiéndole") + 0.45, 0.1), ("buzz", tw(4, "sin") - 0.1, 0.14),
          ("boom", tw(5, "así"), 0.14), ("boom", ini(6) + 0.4, 0.14), ("magia", tw(6, "compraron") - 0.1, 0.2),
          ("rompe", tw(6, "adiós") - 0.08, 0.3), ("boom", tw(6, "adiós") + 0.35, 0.18), ("salto", ini(7) + 0.35, 0.18), ("whoosh", tw(7, "nació") - 0.15, 0.12)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
