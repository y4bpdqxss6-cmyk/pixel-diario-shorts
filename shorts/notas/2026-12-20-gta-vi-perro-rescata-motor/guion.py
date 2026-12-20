"""Short Pixel Diario 2026-12-20 (mañana) — GTA VI tiene un perro que te rescata. Guion de la cola (2026-12-20-1-gta-vi-perro-rescata).
Todo genérico: perro gris inventado, golden real, moto de agua propia, isla inventada; sin logos ni diseños del juego. Técnica NORMAL, todo 2D.
Juego = atardecer (escenario "mar"); vida real = de día (fondo propio dia()).
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
from motor import _pieza, _pe_traza_rr, _elipse, _mezcla, _ob_tonos

SEG = [
 ("A", "GTA VI tiene un perro que te rescata en moto de agua.", "Ge Te A seis tiene un perro que te rescata en moto de agua.", 1.08),
 ("B", "Trae lentes, chaleco, y maneja él solo.", "Trae lentes, chaleco, y maneja él solo.", 1.06),
 ("C", "Nada mar adentro, espera… y oirás ladridos.", "Nada mar adentro, espera... y oirás ladridos.", 1.06),
 ("D", "Si te subes, te lleva a una isla llena de perros.", "Si te subes, te lleva a una isla llena de perros.", 1.10),
 ("E", "Y ahí, uno te desentierra una cartera con 1,200 dólares.", "Y ahí, uno te desentierra una cartera con mil doscientos dólares.", 1.12),
 ("F", "Pero lo más raro está fuera del juego:", "Pero lo más raro está fuera del juego:", 1.08),
 ("G", "en Florida, una perra de verdad ya paseaba así.", "en Florida, una perra de verdad ya paseaba así.", 1.08),
 ("H", "Se llama Loosy, y todo apunta a que se inspiraron en ella.", "Se llama Lusi, y todo apunta a que se inspiraron en ella.", 0.91),
 ("I", "Por eso GTA VI tiene un perro que te rescata en moto de agua.", "Por eso Ge Te A seis tiene un perro que te rescata en moto de agua.", 1.10),
]
preparar(SEG)
motor.SUBS["claves"] = ["perro", "lentes", "chaleco", "solo", "ladridos", "isla", "cartera", "dólares", "raro", "Florida", "verdad", "Loosy", "ella", "agua"]
motor.SUBS["ancho"] = 620; motor._UNION = (set(motor._UNION) | {"gta"}) - {"más", "mas"}
GANCHO["texto"] = "UN PERRO TE RESCATA"; GANCHO["resalta"] = ["PERRO"]; GANCHO["y"] = 420

AMA, ROSA, BLA, CIAN, LIMA = hx("FFE53B"), hx("FF6FB0"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178")
GRIS, DORADO = hx("A9B2C6"), hx("F2B45C")
CHIP_Y = 450
FX, FY, FT = 610, 1575, 600                                   # el perro de frente: mismo lugar y tamaño en A, B e I
def T(seg, pal, d=0.0): return tw(seg, pal) + d - ini(seg)
def destello(F, u, dur=0.14):
    al = max(0.0, 1 - abs(u) / dur)
    if al > 0: F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(1, 1, 0.92, al * 0.9); F.c.paint(); F.c.restore()
def az(i, j=0): return (math.sin(i * 127.1 + j * 311.7) * 43758.5453) % 1

# ---------- perro sentado con lentes y chaleco propios ----------
def perro(F, x, y, tam, t, col=GRIS, cara="feliz", lentes=None, chaleco=0.0, vcol="6BD45A", lcol="FF4B4B", mira=None, voltea=False, k=1.0, camina=0.0):
    """lentes: None = no; 0 = puestos; >0 = arriba de los ojos (en unidades del perro, 0.42 = en la frente)"""
    animal(F, x, y, "perro", tam=tam, col=col, cara=cara, t=t, mira=mira, voltea=voltea, k=k, camina=camina)
    if k < 0.98: return
    s = tam / 2; c = F.c; c.save(); c.translate(x, y - s); c.scale(s * (-1 if voltea else 1), s)
    if chaleco > 0.02:
        q = chaleco; c.save(); c.translate(0, 0.55); c.scale(0.75 + 0.25 * q, 0.75 + 0.25 * q); c.translate(0, -0.55); v = hx(vcol)
        for sd in (-1, 1):
            def pan(c, sd=sd): c.move_to(sd * 0.05, 0.34); c.curve_to(sd * 0.2, 0.2, sd * 0.36, 0.14, sd * 0.46, 0.22); c.curve_to(sd * 0.68, 0.42, sd * 0.66, 0.74, sd * 0.56, 0.86); c.curve_to(sd * 0.4, 0.92, sd * 0.2, 0.92, sd * 0.05, 0.88); c.close_path()
            _pieza(c, pan, v, (-0.6, 0.14, 0.6, 0.92), lw=0.035, brillo=False)
        for yy in (0.46, 0.68): _pieza(c, _pe_traza_rr(-0.62, yy, 1.24, 0.085, 0.03), hx("2E3452"), (-0.62, yy, 0.62, yy + 0.085), lw=0.015, brillo=False); _pieza(c, _pe_traza_rr(-0.09, yy - 0.025, 0.18, 0.135, 0.03), hx("FFE04A"), (-0.09, yy, 0.09, yy + 0.12), lw=0.02, brillo=False)
        c.restore()
    if lentes is not None:
        c.translate(0, -lentes); m = hx(lcol)
        _pieza(c, _pe_traza_rr(-0.71, -0.53, 1.42, 0.09, 0.04), _mezcla(m, (0.1, 0.05, 0.2), 0.35), (-0.7, -0.53, 0.7, -0.44), lw=0.02, brillo=False)
        for sd in (-1, 1):
            _pieza(c, _pe_traza_rr(sd * 0.3 - 0.235, -0.66, 0.47, 0.36, 0.14), m, (sd * 0.3 - 0.235, -0.66, sd * 0.3 + 0.235, -0.3), lw=0.03, brillo=False)
            rrect(c, sd * 0.3 - 0.175, -0.60, 0.35, 0.24, 0.09); c.set_source(lgrad(sd * 0.3 - 0.17, -0.6, sd * 0.3 + 0.17, -0.36, [(0, hx("3B2C7A")), (0.6, hx("191038")), (1, hx("FF8A5C"))])); c.fill()
            b = sd * 0.3 - 0.11 + 0.10 * ((t * 0.5) % 1); c.move_to(b, -0.40); c.line_to(b + 0.09, -0.58); c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(0.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

# ---------- moto de agua propia (turquesa, blanco y amarillo) ----------
TUR, CRE, OSC = hx("19C8C0"), hx("FFF6E4"), hx("2E3452")
def espuma(c, pts, t, al=0.9):
    for i, (x, y, r) in enumerate(pts): c.arc(x, y, max(0.1, r), 0, 6.3); c.set_source_rgba(0.94, 1, 1, al); c.fill()
def moto_frente(F, x, y, tam, t, giro=0.0, manos=GRIS, luz=0.0):
    """de frente, viene hacia la cámara; y = línea de agua"""
    s = tam / 200.0; c = F.c; F.save(); [(q.translate(x, y), q.scale(s, s)) for q in F.both()]
    for sd in (-1, 1):                                        # cortina de agua a los lados
        for i in range(34):
            u = (t * 1.5 + az(i, sd)) % 1; a = 0.35 + 0.8 * az(i, 3); c.arc(sd * (48 + 95 * u * math.cos(a)), 6 - 120 * u * (1 - u) * math.sin(a) * 1.9 + 14 * u, (4 + 9 * az(i, 5)) * (1 - 0.6 * u), 0, 6.3); c.set_source_rgba(0.93, 1, 1, 0.9 * (1 - u)); c.fill()
    c.save(); c.rotate(giro * 0.4)
    c.save(); c.translate(0, -88); c.rotate(giro)
    _pieza(c, _pe_traza_rr(-76, -5, 152, 10, 5), OSC, (-76, -5, 76, 5), lw=2.5, brillo=False)
    for sd in (-1, 1):
        _pieza(c, _pe_traza_rr(sd * 64 - 17, -8, 34, 16, 8), hx("FFD23E"), (sd * 64 - 17, -8, sd * 64 + 17, 8), lw=2.5, brillo=False)
        _pieza(c, _elipse(sd * 52, -2, 17, 14), manos, (sd * 52 - 17, -16, sd * 52 + 17, 12), lw=2.5, brillo=False)
        for j in (-6, 0, 6): c.move_to(sd * 52 + j, 2); c.line_to(sd * 52 + j, 9)
        c.set_source_rgba(0.15, 0.12, 0.25, 0.8); c.set_line_width(2.2); c.stroke()
    c.restore()
    casco = lambda c: (c.move_to(-82, -40), c.curve_to(-50, -54, 50, -54, 82, -40), c.curve_to(78, -12, 46, 10, 0, 22), c.curve_to(-46, 10, -78, -12, -82, -40), c.close_path())
    _pieza(c, casco, CRE, (-82, -54, 82, 22), lw=3)
    cofre = lambda c: (c.move_to(-34, -86), c.curve_to(-12, -94, 12, -94, 34, -86), c.curve_to(58, -66, 70, -48, 66, -36), c.curve_to(40, -14, 16, -4, 0, 6), c.curve_to(-16, -4, -40, -14, -66, -36), c.curve_to(-70, -48, -58, -66, -34, -86), c.close_path())
    _pieza(c, cofre, TUR, (-66, -94, 66, 6), lw=3)
    c.save(); c.new_path(); cofre(c); c.clip()
    for sd in (-1, 1): c.move_to(sd * 8, -96); c.line_to(sd * 20, -96); c.line_to(sd * 6, 10); c.line_to(0, 10); c.close_path(); c.set_source_rgba(*hx("FFD23E")); c.fill()
    c.restore()
    for sd in (-1, 1):
        _pieza(c, lambda c, sd=sd: (c.move_to(sd * 24, -44), c.curve_to(sd * 36, -54, sd * 52, -54, sd * 58, -48), c.curve_to(sd * 52, -34, sd * 38, -30, sd * 26, -32), c.close_path()), hx("FFF9D0"), (sd * 24, -54, sd * 58, -30), lw=2.2, brillo=False)
        F.g.arc(sd * 41, -42, 16, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.35 + 0.5 * luz); F.g.fill()
    c.restore()
    espuma(c, [(-80 + 160 * i / 19, 17 + 3.5 * math.sin(t * 9 + i * 1.7), 9 + 5 * az(i, 9)) for i in range(20)], t)
    F.restore()
def moto_lado(F, x, y, tam, t, detras=None, delante=None, vel=1.0, voltea=False, k=1.0):
    """de perfil hacia la derecha; detras/delante = f(F, px, py, escala) sentados en el asiento"""
    if k <= 0.01: return
    s = tam / 200.0; c = F.c; sal = abs(math.sin(t * 3.4)) * 8 * vel; F.save(); [(q.translate(x, y), q.scale(s * k * (-1 if voltea else 1), s * k)) for q in F.both()]
    for i in range(22):
        u = (t * 1.6 + i / 22) % 1; c.arc(-84 - 60 * u, -2 - 46 * math.sin(math.pi * u) * (0.35 + az(i)) * vel, 4 + 10 * u, 0, 6.3); c.set_source_rgba(0.93, 1, 1, 0.85 * (1 - u) * vel); c.fill()
    F.save(); [(q.translate(0, -sal), q.rotate(-0.07 * vel + 0.04 * math.sin(t * 3.4) * vel)) for q in F.both()]
    c.move_to(26, -46); c.line_to(16, -84); c.set_source_rgba(*OSC); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _pieza(c, _pe_traza_rr(-84, -58, 104, 26, 11), OSC, (-84, -58, 20, -32), lw=2.4, brillo=False)
    s0 = motor._SIN_SOMBRA[0]; motor._SIN_SOMBRA[0] = True
    if detras: detras(F, -58, -42)
    if delante: delante(F, -10, -42)
    motor._SIN_SOMBRA[0] = s0
    _pieza(c, _pe_traza_rr(6, -90, 26, 9, 4.5), hx("FFD23E"), (6, -90, 32, -81), lw=2.2, brillo=False)
    casco = lambda c: (c.move_to(-92, -36), c.line_to(20, -36), c.curve_to(26, -60, 40, -64, 52, -62), c.curve_to(76, -56, 94, -44, 104, -32), c.curve_to(92, -10, 70, 2, 42, 6), c.line_to(-78, 6), c.curve_to(-90, -4, -94, -20, -92, -36), c.close_path())
    _pieza(c, casco, TUR, (-92, -64, 104, 6), lw=2.6)
    c.save(); c.new_path(); casco(c); c.clip(); c.move_to(-100, -18); c.curve_to(0, -12, 60, -16, 110, -36); c.line_to(110, 20); c.line_to(-100, 20); c.close_path(); c.set_source_rgba(*CRE); c.fill()
    c.move_to(-100, -24); c.curve_to(0, -18, 60, -22, 110, -42); c.set_source_rgba(*hx("FFD23E")); c.set_line_width(6); c.stroke(); c.restore(); F.restore()
    espuma(c, [(-92 + 178 * i / 21, 6 + 3 * math.sin(t * 9 + i * 1.7), 6 + 4 * az(i, 9)) for i in range(22)], t); F.restore()

def noche(F, al):
    c = F.c; c.save(); c.identity_matrix(); c.set_source_rgba(0.02, 0.02, 0.13, al); c.paint(); c.restore()
def frente(F, t, lt, cara="feliz", lentes=0.40, chaleco=0.0, giro=0.0, salta=0.0):
    """el perro enorme viene hacia la cámara brincando olas"""
    y = FY - 34 * abs(math.sin(t * 3.0)) - salta; ro = 0.035 * math.sin(t * 2.3) + giro * 0.12
    F.save(); [(q.translate(FX, y), q.rotate(ro), q.translate(-FX, -y)) for q in F.both()]
    perro(F, FX, y - 135, 640, t, cara=cara, lentes=lentes, chaleco=chaleco); moto_frente(F, FX, y, FT, t, giro=0.05 * math.sin(t * 4) + giro); F.restore()
def en_agua(F, x, y, tam, t, lt, hund=0.5, **kw):
    """persona flotando: solo se ve de la línea de agua para arriba"""
    y_ = y + 10 * math.sin(t * 2.2); c = F.c
    F.save(); [(q.new_path(), q.rectangle(-600, -600, 2400, y_ + 600), q.clip()) for q in F.both()]
    s0 = motor._SIN_SOMBRA[0]; motor._SIN_SOMBRA[0] = True; persona(F, "civil", x, y_ + hund * tam, tam=tam, t=t, lt=lt, col=hx("FF7A5C"), prop=False, **kw); motor._SIN_SOMBRA[0] = s0; F.restore()
    for j in range(3):
        u = (t * 0.5 + j / 3) % 1; c.save(); c.translate(x, y_ + 4); c.scale(1, 0.2); c.arc(0, 0, tam * (0.20 + 0.34 * u), 0, 6.3); c.restore(); c.set_source_rgba(0.95, 1, 1, 0.85 * (1 - u)); c.set_line_width(9); c.stroke()

def jefe(f, px, py, **kw): perro(f, px, py + 2, 96, tg[0], lentes=0, chaleco=1, **kw)
def civ(f, px, py): persona(f, "civil", px, py + 26, tam=104, t=tg[0], lt=tg[0], gesto="festeja", cara="contento", col=hx("FF7A5C"), prop=False)
tg = [0.0]

def esc_A(F, t, lt, e):
    tc = T(0, "rescata", -0.25)
    if lt < tc: escenario(F, t, "mar", x=70 * math.sin(t), piso=1430); frente(F, t, lt, lentes=0.40, salta=26 * ease(lt / 0.5))
    else:                                                     # de perfil: el náufrago salta del agua al asiento
        u = lt - tc; tg[0] = t; p = min(1, max(0, (u - 0.30) / 0.42)); escenario(F, t, "mar", x=900 * u, piso=1430)
        moto_lado(F, 640, 1475, 780, t, delante=lambda f, px, py: perro(f, px, py + 2, 100, t, lentes=0.40), detras=civ if p >= 1 else None)
        if p < 1:
            xx, yy = lerp(190, 415, p), lerp(1480, 1390, p) - 330 * math.sin(math.pi * p)
            if p <= 0: en_agua(F, 190, 1440, 400, t, u, gesto="sorpresa", cara="sorpresa")
            else: persona(F, "civil", xx, yy, tam=400, t=t, lt=u, gesto="festeja", cara="sorpresa", col=hx("FF7A5C"), prop=False)
        if p > 0: espuma(F.c, [(190 + 260 * (az(i) - 0.5), 1450 - 420 * (u - 0.3) * (0.3 + az(i, 2)) + 700 * (u - 0.3) ** 2, 22 * max(0, 1 - (u - 0.3))) for i in range(16)], t, max(0, 1 - (u - 0.3) / 0.7))
        destello(F, u, 0.10)

def esc_B(F, t, lt, e):
    tl = T(1, "lentes", -0.05); tv = T(1, "chaleco", -0.1); tm = T(1, "maneja", -0.15)
    escenario(F, t, "mar", x=70 * math.sin(t), piso=1430)
    le = 0.40 * (1 - back(min(1, max(0, (lt - tl) / 0.35)))); ch = back(min(1, max(0, (lt - tv) / 0.35))) if lt > tv else 0.0
    gi = 0.30 * math.sin((lt - tm) * 5.2) if lt > tm else 0.0
    with camara(F, lt, desde=1.0, hasta=1.12, centro=(FX, 1000), t0=tm, dur=0.22): frente(F, t, lt, lentes=le, chaleco=ch, giro=gi, cara="feliz")
    if tl < lt < tl + 0.8: destellos(F, FX, 1010, t, n=12, rad=330, k=back(min(1, (lt - tl) / 0.3)))
    if tv < lt < tv + 0.7: destellos(F, FX, 1270, t, n=12, rad=380, k=back(min(1, (lt - tv) / 0.3)), col=LIMA)
    destello(F, lt - tm, 0.08)
    if lt > tm + 0.15: chip(F, 540, CHIP_Y, "SIN LICENCIA", size=92, k=back((lt - tm - 0.15) / 0.3), col=AMA)

def ladrido(F, x, y, u, s="¡GUAU!", size=120):
    if u <= 0: return
    k = back(min(1, u / 0.25)); c = F.c
    for j in range(4):
        r = 130 + 80 * j + 60 * ((u * 1.6) % 1); c.arc(x + 130, y, r, math.pi * 0.80, math.pi * 1.20); c.set_source_rgba(1, 0.9, 0.3, max(0, 0.9 - 0.2 * j) * min(1, k)); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.save(); c.translate(x, y); c.rotate(-0.10 + 0.04 * math.sin(u * 30)); c.scale(k, k); c.move_to(0, 0); font(c, size); ex = c.text_extents(s); c.move_to(-ex.x_advance / 2, size * 0.36); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0.08, 0.03, 0.2, 1); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*AMA); c.fill(); c.restore()

def esc_C(F, t, lt, e):
    tp = T(2, "espera", -0.1); tl = T(2, "oirás", 0.0)
    escenario(F, t, "mar", x=40 * t, piso=1330); noche(F, 0.50)
    if lt < tp:                                               # mar enorme, él chiquito que nada
        with camara(F, lt, desde=1.25, hasta=1.0, centro=(480, 1300), t0=0, dur=0.9): en_agua(F, 350 + 190 * lt, 1250, 420, t, lt, hund=0.42, gesto="corre", cara="concentrado")
        chip(F, 540, CHIP_Y, "SIN BARCO", size=92, k=back((lt - 0.2) / 0.3), col=CIAN)
    else:
        u = lt - tp; en_agua(F, 430, 1370, 760, t, u, hund=0.45, gesto="sorpresa" if lt > tl else "piensa", cara="sorpresa" if lt > tl else "confundido", mira=0.9)
        if lt > tl:
            z = ease((lt - tl) / 1.0); tg[0] = t; moto_lado(F, 1130 - 290 * z, 1180, 360, t, delante=lambda f, px, py: perro(f, px, py + 2, 100, t, lentes=0, chaleco=1), voltea=True)
            ladrido(F, 800, 860, lt - tl)
        destello(F, u, 0.08)
    glitch(F, 870, 1660, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.02)

def isla(F, t):
    c = F.c; escenario(F, t, "mar", piso=1250)
    for rx, ry, cc in ((600, 215, "EAFBFF"), (570, 195, "F7CE8B"), (520, 165, "FFE3A8")): c.save(); c.translate(590, 1480); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx(cc)); c.fill()
def brinco(lt, i): return 150 * abs(math.sin(lt * 4.2 + i * 1.1))
def esc_D(F, t, lt, e):
    ti = T(3, "isla", -0.25); tg[0] = t
    if lt < ti:
        escenario(F, t, "mar", x=1100 * lt + 400, piso=1430); moto_lado(F, 620, 1460, 790, t, delante=jefe, detras=civ)
        chip(F, 540, CHIP_Y, "AGÁRRATE", size=92, k=back((lt - 0.3) / 0.3), col=AMA)
    else:
        u = lt - ti
        with camara(F, u, desde=2.1, hasta=1.0, centro=(560, 1250), t0=0.1, dur=0.8):
            isla(F, t); arbol(F, 890, 1400, tam=600, tipo="palma", t=t)
            for i, (x, y, m, cc) in enumerate(((345, 1400, 300, "F7F1E6"), (800, 1430, 310, "8A5A3A"), (570, 1560, 400, "4A4658"))):
                perro(F, x, y - brinco(u, i), m, t + i, col=hx(cc), cara="contento")
        destello(F, u, 0.10)
        if u > 0.9: chip(F, 540, CHIP_Y, "NADIE LADRA SOLO", size=78, k=back((u - 0.9) / 0.3), col=LIMA)

def cartera(F, x, y, tam, t, sale=1.0):
    s = tam / 100; c = F.c; c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 3)); c.scale(s, s)
    for i, (dx, r) in enumerate(((-16, -0.22), (2, 0.02), (20, 0.24))):
        c.save(); c.translate(dx, -20 - 24 * sale); c.rotate(r); _pieza(c, _pe_traza_rr(-18, -30, 36, 60, 4), hx("6FD98A"), (-18, -30, 18, 30), lw=2, brillo=False); texto(c, "$", 0, -10, 26, hx("1F6B3C")); c.restore()
    _pieza(c, _pe_traza_rr(-52, -30, 104, 66, 12), hx("B5623A"), (-52, -30, 52, 36), lw=2.8)
    _pieza(c, _pe_traza_rr(22, -8, 36, 22, 9), hx("8A4426"), (22, -8, 58, 14), lw=2.2, brillo=False); c.arc(34, 3, 4.5, 0, 6.3); c.set_source_rgba(*hx("FFD23E")); c.fill()
    c.set_dash([5, 4]); rrect(c, -46, -24, 92, 54, 8); c.set_source_rgba(1, 0.85, 0.6, 0.7); c.set_line_width(1.6); c.stroke(); c.set_dash([]); c.restore()
def esc_E(F, t, lt, e):
    tc = T(4, "cartera", -0.25); td = T(4, "dólares", -0.75); c = F.c
    escenario(F, t, "playa", piso=1330)
    if lt < tc:                                               # escarba
        perro(F, 600, 1500 + 14 * math.sin(t * 22), 560, t, col=hx("4A4658"), cara="concentrado")
        for i in range(44):
            u = (t * 1.7 + az(i)) % 1; sd = 1 if i % 2 else -1; c.arc(600 + sd * (90 + 420 * u * (0.4 + az(i, 2))), 1520 - 900 * u * (1 - u) * (0.5 + az(i, 3)), 10 + 16 * az(i, 4), 0, 6.3); c.set_source_rgba(*(hx("FFE3A8") if i % 3 else hx("E0A860"))[:3], 1); c.fill()
    else:
        u = lt - tc; perro(F, 360, 1480 - 60 * abs(math.sin(u * 6)), 400, t, col=hx("4A4658"), cara="contento")
        dy, ax, ay = cae(u, 0.0, alto=500)
        if lt > td: billetes(F, t, n=20, fuerza=min(1, (lt - td) / 0.5), tam=150)
        cartera(F, 690, 1330 - dy, 520 if lt < td else 520 * (1 + 0.16 * math.exp(-5 * (lt - td))), t, sale=ease((lt - td + 0.1) / 0.3) if lt > td - 0.1 else 0)
        if lt > td + 0.25: chip(F, 540, CHIP_Y, "BUEN CHICO", size=92, k=back((lt - td - 0.25) / 0.3), col=LIMA)
    c.save(); c.translate(600 if lt < tc else 690, 1545); c.scale(330, 60); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*hx("FFE3A8")); c.fill()

def dia(F, t, x=0.0, agua=1290):
    """la vida real: canal de día (fondo propio, sin ningún lugar reconocible)"""
    c = F.c; c.set_source(lgrad(0, 0, 0, agua, [(0, hx("1C86E0")), (0.7, hx("7FD3FF")), (1, hx("DDF6FF"))])); c.rectangle(-400, -400, 1900, 2800); c.fill()
    c.arc(880, 260, 95, 0, 6.3); c.set_source_rgba(1, 0.96, 0.7, 1); c.fill(); F.g.arc(880, 260, 120, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.5); F.g.fill()
    for i in range(5):
        xx = (i * 330 + t * 14 - x * 0.04) % 1650 - 300; yy = 330 + 190 * az(i, 1); [(c.arc(xx + dx, yy + dy, r, 0, 6.3), c.set_source_rgba(1, 1, 1, 0.95), c.fill()) for dx, dy, r in ((0, 0, 52), (55, -22, 62), (115, 0, 50), (58, 16, 56))]
    for i in range(9):
        w = 190; xx = (i * 215 - x * 0.12) % 1935 - 400; h = 190 + 260 * az(i, 2); cc = hx(("FFB9A0", "FFF1D6", "9FE0D2", "FFD27A")[i % 4])
        _pieza(c, _pe_traza_rr(xx, agua - 60 - h, w, h + 60, 8), cc, (xx, agua - 60 - h, xx + w, agua), lw=4, brillo=False)
        for a in range(int(h // 70)):
            for b in range(3): rrect(c, xx + 22 + b * 54, agua - 34 - h + a * 70, 36, 42, 5); c.set_source_rgba(0.25, 0.5, 0.75, 0.75); c.fill()
    for i in range(12): xx = (i * 170 - x * 0.2) % 2040 - 450; c.arc(xx, agua - 20, 74, 0, 6.3); c.set_source_rgba(*hx("2FA562" if i % 2 else "3CBF74")); c.fill()
    c.set_source(lgrad(0, agua, 0, 1920, [(0, hx("38C6D9")), (1, hx("0B5FA8"))])); c.rectangle(-400, agua, 1900, 1400); c.fill()
    for i in range(40):
        yy = agua + 22 + 560 * az(i, 3) ** 1.5; q = 0.5 + (yy - agua) / 400; xx = (az(i, 4) * 1700 - x * q + 40 * math.sin(t + i)) % 1700 - 300; rrect(c, xx, yy, 130 * q, 9 * q, 4 * q); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def en_pantalla(f, x, y, w, h, t, lt):
    f.save(); [(q.translate(x, y), q.scale(w / 1080, w / 1080), q.translate(0, 150)) for q in f.both()]; escenario(f, t, "mar", x=70 * math.sin(t), piso=1430); frente(f, t, lt, lentes=0, chaleco=1); f.restore()
def esc_F(F, t, lt, e):
    with motor._sin_aire(F): toma_F(F, t, lt)
def toma_F(F, t, lt):
    tf = T(5, "fuera", -0.35); u = eio(min(1, max(0, (lt - 0.15) / 0.75)))
    dia(F, t, x=60 * lt); tam = lerp(2560, 880, u); y = lerp(2240, 1610, u)
    if lt > tf:                                               # alguien lo está viendo: se da cuenta y señala afuera
        v = lt - tf; persona(F, "civil", 370, 1560, tam=600, t=t, lt=v, gesto="sorpresa", cara="sorpresa", col=hx("8B5CF6"), prop=False, k=back(min(1, v / 0.3)))
        F.save(); celular(F, 790, 1560, tam=700, t=t, rot=0.07, pantalla=lambda f, x, y, w, h: en_pantalla(f, x, y, w, h, t, lt)); F.restore()
        chip(F, 540, CHIP_Y, "VIDA REAL", size=104, k=back((v - 0.1) / 0.3), col=AMA)
    else: celular(F, 560, y, tam=tam, t=t, rot=-0.04 * u, pantalla=lambda f, x, y, w, h: en_pantalla(f, x, y, w, h, t, lt))

def loosy(f, px, py, t, **kw): perro(f, px, py + 2, 104, t, col=DORADO, lentes=0, chaleco=1, vcol="FF8A3D", lcol="3D8BFF", cara="contento", **kw)
def esc_G(F, t, lt, e):
    tv = T(6, "verdad", -0.35); c = F.c; xw = 500 * lt
    def todo():
        dia(F, t, x=xw, agua=1270); yb = 1075 + 16 * math.sin(t * 3)
        # manguera: de la tabla a la proa
        c.move_to(850, yb + 10); c.curve_to(860, 1330, 760, 1360, 665, 1325); c.set_source_rgba(0.12, 0.12, 0.25, 1); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*hx("FF5A5A")); c.set_line_width(15); c.stroke()
        for sd in (-1, 1):
            for i in range(26): q = (t * 2.4 + az(i, sd)) % 1; c.arc(850 + sd * 46 + (az(i, 6) - 0.5) * 70 * q, yb + 12 + 250 * q, 10 + 18 * q, 0, 6.3); c.set_source_rgba(0.95, 1, 1, 0.85 * (1 - 0.6 * q)); c.fill()
        s0 = motor._SIN_SOMBRA[0]; motor._SIN_SOMBRA[0] = True; persona(F, "civil", 850, yb, tam=270, t=t, lt=lt, gesto="saluda", cara="feliz", col=hx("8B5CF6"), prop=False); motor._SIN_SOMBRA[0] = s0
        _pieza(c, _pe_traza_rr(770, yb - 8, 160, 24, 12), hx("FFD23E"), (770, yb - 8, 930, yb + 16), lw=5, brillo=False)
        moto_lado(F, 440, 1350, 600, t, delante=lambda f, px, py: loosy(f, px - 14, py, t), vel=0.6)
    with camara(F, lt, desde=1.5, hasta=1.0, centro=(400, 1060), t0=tv, dur=0.55): todo()
    if lt > tv + 0.6: chip(F, 540, CHIP_Y, "SE HIZO VIRAL", size=92, k=back((lt - tv - 0.6) / 0.3), col=ROSA)

def esc_H(F, t, lt, e):
    ta = T(7, "todo", -0.15); c = F.c
    if lt < ta:
        with camara(F, lt, desde=1.35, hasta=1.0, centro=(580, 1100), t0=0, dur=0.5):
            dia(F, t, x=100 * t, agua=1270); y = 1560 - 20 * abs(math.sin(t * 3))
            perro(F, 570, y - 130, 620, t, col=DORADO, lentes=0.40 * (1 - ease((lt - 0.4) / 0.25)), chaleco=1, vcol="FF8A3D", lcol="3D8BFF", cara="contento"); moto_frente(F, 570, y, 580, t, manos=DORADO)
        chip(F, 540, CHIP_Y, "GOLDEN RETRIEVER", size=72, k=back((lt - 0.25) / 0.3), col=AMA)
    else:
        u = lt - ta; tl = 0.75; le = 0.40 * (1 - back(min(1, max(0, (u - tl) / 0.3)))); d = 560 * (1 - ease(u / 0.3))
        if d > 1: dia(F, t, x=100 * t, agua=1270)
        for lado in (0, 1):
            F.save(); [(q.new_path(), q.rectangle(lado * 540 + (d if lado else -d), 0, 540, 1920), q.clip()) for q in F.both()]
            if lado: dia(F, t, x=100 * t, agua=1200)
            else: escenario(F, t, "mar", x=70 * math.sin(t), piso=1300)
            F.save(); [q.translate(d if lado else -d, 0) for q in F.both()]; x = 800 if lado else 280; y = 1330 - 16 * abs(math.sin(t * 3))
            perro(F, x, y - 85, 400, t, col=DORADO if lado else GRIS, lentes=le, chaleco=1, vcol="FF8A3D" if lado else "6BD45A", lcol="3D8BFF" if lado else "FF4B4B", cara="contento"); moto_frente(F, x, y, 390, t, manos=DORADO if lado else GRIS); F.restore(); F.restore()
        c.rectangle(533, 0, 14, 1920); c.set_source_rgba(1, 1, 1, ease(u / 0.3)); c.fill()
        if u > tl: destellos(F, 540, 985, t, n=16, rad=470, k=back(min(1, (u - tl) / 0.3)) * max(0, 1 - max(0, u - tl - 0.7) / 0.3))
        if u > 1.1: chip(F, 540, CHIP_Y, "SIN CONFIRMAR", size=92, k=back((u - 1.1) / 0.3), col=CIAN)
    glitch(F, 850, 1700, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)

def esc_I(F, t, lt, e):
    tp = T(8, "perro", -0.3); tg[0] = t
    if lt < tp: escenario(F, t, "mar", x=900 * lt, piso=1430); moto_lado(F, 620, 1475, 820, t, delante=jefe, detras=civ)
    else: escenario(F, t, "mar", x=70 * math.sin(t), piso=1430); frente(F, t, lt, lentes=0.40, salta=120 * math.sin(math.pi * min(1, (lt - tp) / 0.6))); destello(F, lt - tp, 0.10)

def gesto_m(t):
    if t < ini(1): return "wow"
    if ini(2) <= t < tw(2, "oirás"): return "duda"
    if tw(2, "oirás") <= t < ini(3) or ini(5) <= t < tw(6, "verdad") or t >= ini(8): return "wow"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDEFGHI"}

def sfx():
    r = [("acelera", 0.0, 0.10), ("whoosh", tw(0, "rescata") - 0.25, 0.2), ("salto", tw(0, "rescata") + 0.05, 0.12)]
    r += [("magia", tw(1, "lentes"), 0.14), ("boom", tw(1, "chaleco") - 0.05, 0.14), ("derrape", tw(1, "maneja") - 0.1, 0.08)]
    r += [("whoosh", ini(2), 0.16), ("acelera", tw(2, "oirás") + 0.1, 0.10), ("acelera", ini(3), 0.12), ("whoosh", tw(3, "isla") - 0.25, 0.2)]
    r += [("salto", tw(3, "isla") + 0.4 * i, 0.08) for i in range(3)] + [("boom", tw(4, "cartera") + 0.1, 0.14), ("caja", tw(4, "dólares") - 0.7, 0.14)]
    r += [("whoosh", ini(5) + 0.15, 0.22), ("magia", tw(5, "fuera") - 0.3, 0.16), ("acelera", ini(6), 0.09), ("whoosh", tw(6, "verdad") - 0.3, 0.2)]
    r += [("whoosh", tw(7, "todo") - 0.15, 0.2), ("magia", tw(7, "todo") + 0.6, 0.14), ("acelera", ini(8), 0.12), ("boom", tw(8, "perro") - 0.25, 0.14)]
    return r

if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
