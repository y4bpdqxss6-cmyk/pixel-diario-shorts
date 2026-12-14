"""Short Pixel Diario 2026-12-14 (noche) — Mario 3 tiene un súper zapato que solo existe en un nivel (Parte 2 de 2).
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-14-2-mario-3-zapato-de-un-nivel.md).
Nada de Mario, Goomba, Toad, logo, tipografía ni arte de Nintendo: bota de lluvia genérica del motor (lima, sin hebilla
ni forma del juego), criatura inventada violeta con cuernos (no un hongo café), plomero genérico del motor (casco amarillo,
overol verde, sin gorra roja ni bigote), pinchos y planta con dientes genéricos del motor, caja-meta con estrella, mapa de cuadros lisos.
Técnica: PIXEL ART (juego de NES): motor.RETRO["on"] = True.
Paleta "pantano de noche": verde petróleo + lima + magenta; el golpe en rojo. Música "aventura".
Gancho: la bota cae con gravedad sobre la fila de pinchos desde el cuadro 0, los dobla en el s ~0.5 y sigue rebotando.
Subtítulos propios: 3-6 palabras, 76 px, en y 650 sobre caja oscura, palabra actual en amarillo.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Mario 3 tiene un súper zapato que solo existe en un nivel.", "Mário tres tiene un súper zapato que solo existe en un nivel.", 1.0),
 ("B", "Y con él saltas sobre pinchos sin que te pase nada.", "Y con él saltas sobre pinchos sin que te pase nada.", 1.1),
 ("C", "Lo trae un enemigo del nivel 5-3.", "Lo trae un enemigo del nivel cinco tres.", 1.08),
 ("D", "Para quitárselo, golpeas desde abajo el bloque donde está parado.", "Para quitárselo, golpeas desde abajo el bloque donde está parado.", 1.12),
 ("E", "Te subes y pisas plantas con dientes y bichos con picos.", "Te subes y pisas plantas con dientes y bichos con picos.", 1.1),
 ("F", "Pero si te pegan, lo pierdes…", "Pero si te pegan, lo pierdes...", 1.04),
 ("G", "Y al llegar a la meta, desaparece. Ningún otro nivel te lo da.", "Y al llegar a la meta, desaparece. Ningún otro nivel te lo da.", 1.08),
 ("H", "Por eso Mario 3 tiene un súper zapato que solo existe en un nivel.", "Por eso Mário tres tiene un súper zapato que solo existe en un nivel.", 1.04),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 650, 76, 800
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "para", "son", "más", "como", "ahí", "detrás", "atrás", "eso", "él", "sin", "sobre"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 4 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".?…,:":
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and not _fin_frase(_ng[-1][-1][0]) and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    _ng = [g for g in _ng if g]
    _s["grp"] = _ng

def subs_grandes(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1])
    g = None
    for gg in s["grp"]:
        if gg[0][1] - 0.05 <= t: g = gg
    if g is None: g = s["grp"][0]
    c = F.c; font(c, SUB_SIZE, "Black")
    esp = c.text_extents("A A").x_advance - c.text_extents("AA").x_advance
    ws = [(p, c.text_extents(p[0]).x_advance) for p in g]
    tot = sum(w for _, w in ws) + esp * (len(ws) - 1)
    sc = min(1.0, 960 / max(1, tot + 68))
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(sc * (0.92 + 0.08 * k), sc * (0.92 + 0.08 * k)); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.02, 0.08, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.88, 0.2, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MARIO 3: ZAPATO DE 1 NIVEL"
GANCHO["resalta"] = ["1"]
GANCHO["col"] = hx("B6FF3B")

# ---------- paleta "pantano de noche" ----------
PET1, PET2 = hx("04161A"), hx("0E3B3A")
LIMA, LIMA_D = hx("B6FF3B"), hx("5E9E10")
MAG = hx("FF3FA4")
CIAN = hx("2EE6D6")
ORO = hx("FFD447")
ROJO1, ROJO2 = hx("2A0206"), hx("8E0A1A")
LADR, LADR_D = hx("E0703A"), hx("8A3A16")
GRIS = hx("262B3A")
TINTA = hx("0A0C14")
CHIP_Y = 450
PISO = 1330
BOTA_T = 400           # bota: alto ≈ 0.9·tam (cuerpo de -1.62·s a 0)

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def parte(F, t):
    chip(F, 880, 143, "PARTE 2/2", 40, col=LIMA, k=1.0, glow=0.5)

def fondo(F, t, top=PET1, bot=PET2, luz=LIMA):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, (*top[:3], 1)), (1, (*bot[:3], 1))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(560, 1100, 40, 760, [(0, (*luz[:3], 0.26)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    # colinas lejanas de bloques
    for n in range(7):
        x = -60 + n * 190; h = 160 + 90 * ((n * 37) % 3)
        c.set_source_rgba(*hx("123F3C")[:3], 1); c.rectangle(x, PISO - h, 150, h); c.fill()
        c.set_source_rgba(*hx("1C5A55")[:3], 1); c.rectangle(x, PISO - h, 150, 16); c.fill()
    c.set_source_rgba(*hx("2B1E3A")[:3], 1); c.rectangle(-900, PISO, W + 1800, 900); c.fill()
    c.set_source_rgba(*LIMA_D[:3], 1); c.rectangle(-900, PISO - 6, W + 1800, 12); c.fill()

def ladrillo(F, x, y, w, h, k=1.0):
    """bloque naranja liso; (x, y) = centro de la cara de arriba"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(*TINTA[:3], 1); c.rectangle(-w / 2 - 6, -6, w + 12, h + 12); c.fill()
    c.set_source_rgba(*LADR[:3], 1); c.rectangle(-w / 2, 0, w, h); c.fill()
    c.set_source_rgba(*hx("FFB27A")[:3], 1); c.rectangle(-w / 2, 0, w, 14); c.fill()
    c.set_source_rgba(*LADR_D[:3], 1); c.rectangle(-w / 2, h - 16, w, 16); c.fill()
    c.rectangle(-4, 14, 8, h - 30); c.fill()
    c.restore()

def jinete(F, x, y, t, lt, quien="plomero", dy=0.0, k=1.0, cara=None, gesto="quieto", a=1.0, voltea=False):
    """alguien dentro de la bota: primero el que va adentro, luego la bota encima (tapa las piernas)"""
    if quien == "plomero":
        persona(F, "plomero", x - 10, y - dy - 120, tam=380, cara=cara or "feliz", gesto=gesto, t=t, lt=lt, k=k)
    elif quien == "bicho":
        criatura(F, x - 10, y - dy - 200, tam=300, col="violeta", forma="bola", cuernos=True, cara=cara or "enojo", t=t, k=k)
    bota(F, x, y - dy, tam=BOTA_T, col="lima", t=t, k=k, a=a, voltea=voltea)

def brinco(lt, per=0.8, h=110):
    p = (lt % per) / per
    return 4 * h * p * (1 - p)

def mapa(F, t, u, k=1.0, todo_gris=False):
    """mapa genérico de 5 × 3 niveles: todos grises y uno solo encendido"""
    c = F.c
    for r in range(3):
        for q in range(5):
            x = 220 + q * 160; y = 880 + r * 150
            kk = back((u - 0.03 * (r * 5 + q)) / 0.3) * k
            if kk <= 0.01: continue
            on = (r == 1 and q == 2) and not todo_gris
            c.save(); c.translate(x, y); c.scale(kk, kk)
            c.set_source_rgba(*TINTA[:3], 1); c.rectangle(-62, -62, 124, 124); c.fill()
            c.set_source_rgba(*((MAG if on else GRIS)[:3]), 1); c.rectangle(-54, -54, 108, 108); c.fill()
            c.restore()
            if on:
                F.g.save(); F.g.set_source(rgrad(x, y, 10, 260, [(0, (*MAG[:3], 0.35)), (1, (*MAG[:3], 0))])); F.g.rectangle(x - 300, y - 300, 600, 600); F.g.fill(); F.g.restore()
                texto(c, "5-3", x, y + 4, 64 * kk, (1, 1, 1, 1))

def estrella(F, x, y, r, rot, col=ORO, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k); c.new_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45; a_ = rot - math.pi / 2 + i * math.pi / 5
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(a_), rr * math.sin(a_))
    c.close_path(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(14); c.stroke_preserve()
    c.set_source_rgba(*col[:3], 1); c.fill(); c.restore()

def meta(F, x, y, t, tam=280, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(*TINTA[:3], 1); c.rectangle(-tam / 2 - 14, -tam / 2 - 14, tam + 28, tam + 28); c.fill()
    c.set_source_rgba(*hx("5A1E8A")[:3], 1); c.rectangle(-tam / 2, -tam / 2, tam, tam); c.fill()
    c.set_source_rgba(*MAG[:3], 1); c.rectangle(-tam / 2, -tam / 2, tam, 14); c.fill()
    c.restore()
    estrella(F, x, y, tam * 0.34 * k, t * 3.0)

def rompe(F, x, y, u, col=LIMA, n=26):
    """la bota se deshace en cuadritos que salen volando"""
    c = F.c
    for i in range(n):
        ang = (i * 2.399) % (2 * math.pi); vel = 380 + (i * 53) % 260
        px = x + math.cos(ang) * vel * u; py = y - 180 + math.sin(ang) * vel * u + 900 * u * u
        s = 34 - (i % 3) * 8; a = max(0.0, 1 - u / 1.1)
        c.set_source_rgba(*TINTA[:3], a); c.rectangle(px - s / 2 - 4, py - s / 2 - 4, s + 8, s + 8); c.fill()
        c.set_source_rgba(*((col, LIMA_D, hx("F4EEDC"))[i % 3][:3]), a); c.rectangle(px - s / 2, py - s / 2, s, s); c.fill()

# ---------- escenas ----------
BX = 600   # x de la bota en el gancho

def esc_A(F, t, lt, e, final=False):
    fondo(F, t)
    z = lerp(1.0, 1.06, ease(lt / 2.5))
    F.save(); camf(F, zoom=z, cx=560, cy=1150)
    dy, ax, ay = cae(lt, 0.0, alto=110, dur=0.5) if not final else (brinco(lt, 0.9, 60), 1, 1)
    if not final and lt > 1.6: dy = brinco(lt - 1.6, 0.9, 60)
    dobl = ease((lt - 0.5) / 0.15) if not final else 1.0
    pinchos(F, 130, 1000, PISO, alto=120, t=t, doblados=dobl, centro=BX)
    c = F.c; c.save(); c.translate(BX, PISO - 40); c.scale(ax, ay); c.translate(-BX, -(PISO - 40))
    bota(F, BX, PISO - 40 - dy, tam=420, col="lima", t=t)
    c.restore()
    F.restore()
    if not final:
        flash(F, t, 0.5, col=(0.8, 1.0, 0.6), d=0.16)
        if lt > 0.5: destellos(F, BX, PISO - 60, t, n=10, rad=220, k=ease((lt - 0.5) / 0.3) * max(0, 1 - (lt - 0.5) / 1.2), col=LIMA)
    chipb(F, 1600, "NIVELES CON ZAPATO: 1", 54, col=LIMA, k=back((lt - (0.9 if not final else 0.0)) / 0.3))
    parte(F, t)

def esc_B(F, t, lt, e):
    tn = tw(1, "nada")
    fondo(F, t, top=hx("0A0A26"), bot=hx("123A44"), luz=CIAN)
    if t < tn - 0.1:
        # toma 1: cerca de los pinchos: la bota los aplasta una y otra vez, chispas
        F.save(); camf(F, zoom=1.35, cx=540, cy=1200)
        dy = brinco(lt, 0.7, 140)
        pinchos(F, 140, 960, PISO, alto=130, t=t, doblados=1.0 if dy < 30 else 0.4, centro=540)
        bota(F, 540, PISO - 40 - dy, tam=440, col="lima", t=t)
        F.restore()
        if dy < 20: destellos(F, 540, 1250, t, n=8, rad=180, k=1.0, col=ORO)
        chip(F, W / 2, CHIP_Y, "PINCHOS", 104, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: corte: barra de vida llena con escudo
        u = t - tn + 0.1
        fondo(F, t, top=hx("061A10"), bot=hx("0E3B2A"), luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(u / 0.4)), cx=540, cy=1150)
        pinchos(F, 140, 960, PISO, alto=120, t=t, doblados=1.0, centro=540)
        bota(F, 560, PISO - 40 - brinco(u, 0.7, 90), tam=440, col="lima", t=t, k=back(u / 0.3))
        F.restore()
        chip(F, W / 2, CHIP_Y, "SIN DAÑO", 116, col=LIMA, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    te = tw(2, "nivel")
    fondo(F, t, luz=MAG)
    if t < te - 0.1:
        # toma 1: un bicho inventado brinca dentro de la bota
        F.save(); camf(F, zoom=lerp(1.0, 1.1, lt / 1.5), cx=580, cy=1150)
        jinete(F, 600, PISO - 10, t, lt, quien="bicho", dy=brinco(lt, 0.75, 100), k=back(lt / 0.35))
        F.restore()
        chip(F, W / 2, CHIP_Y, "LO TRAE UN ENEMIGO", 80, col=MAG, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: zoom de golpe + letrero del nivel
        u = t - te + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.3, ease(u / 0.25)), cx=600, cy=1150)
        jinete(F, 600, PISO - 10, t, lt, quien="bicho", dy=brinco(lt, 0.75, 100))
        F.restore()
        chip(F, W / 2, CHIP_Y, "NIVEL 5-3", 120, col=LIMA, k=back(u / 0.3))

def esc_D(F, t, lt, e):
    ta = tw(3, "abajo")
    fondo(F, t, top=hx("12082A"), bot=hx("2A1A4A"), luz=ORO)
    YB = 1130
    if t < ta - 0.05:
        # toma 1: el bicho en su bota, parado sobre un bloque; una flecha desde abajo
        F.save(); camf(F, zoom=lerp(1.05, 1.15, lt / 2), cx=560, cy=1080)
        ladrillo(F, 600, YB, 300, 110)
        jinete(F, 600, YB, t, lt, quien="bicho", dy=brinco(lt, 0.8, 50))
        F.restore()
        ar = ease((lt - 0.2) / 0.4)
        F.c.set_source_rgba(*ORO[:3], ar); F.c.move_to(600, YB + 140); F.c.line_to(560, YB + 210); F.c.line_to(640, YB + 210); F.c.close_path(); F.c.fill()
        F.c.rectangle(585, YB + 210, 30, 50); F.c.fill()
        chip(F, W / 2, CHIP_Y, "PARA QUITÁRSELO…", 84, col=ORO, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: ¡golpe! el bloque salta, el bicho sale volando y la bota queda sola
        u = t - ta + 0.05
        F.save(); camf(F, zoom=1.0, cx=560, cy=1080, rot=0.02 * math.exp(-6 * u) * math.sin(u * 50))
        golpe = 40 * math.exp(-8 * u) * max(0, math.sin(min(u, 0.4) * 8))
        ladrillo(F, 600, YB - golpe, 300, 110)
        # el bicho sale volando girando
        bx, by = 600 + 700 * u, YB - 200 - 900 * u + 900 * u * u
        if u < 1.2:
            F.c.save(); F.c.translate(bx, by); F.c.rotate(u * 9); F.c.translate(-bx, -by)
            criatura(F, bx, by, tam=260, col="violeta", forma="bola", cuernos=True, cara="mareado", t=t)
            F.c.restore()
        dyb = brinco(max(0, u - 0.15), 0.7, 120 * math.exp(-1.2 * u))
        bota(F, 600, YB - golpe - dyb, tam=BOTA_T, col="lima", t=t)
        F.restore()
        flash(F, t, ta, col=(1, 0.9, 0.5), d=0.15)
        chip(F, W / 2, CHIP_Y, "¡GOLPE DESDE ABAJO!", 78, col=ORO, k=back(u / 0.3))

def esc_E(F, t, lt, e):
    tp, tb = tw(4, "plantas"), tw(4, "bichos")
    fondo(F, t, luz=LIMA)
    if t < tp - 0.1:
        # toma 1: el plomero se sube
        F.save(); camf(F, zoom=lerp(1.2, 1.05, ease(lt / 0.6)), cx=580, cy=1120)
        jinete(F, 600, PISO - 10, t, lt, quien="plomero", dy=brinco(lt, 0.8, 60), gesto="saluda", cara="feliz", k=back(lt / 0.35))
        F.restore()
        chip(F, W / 2, CHIP_Y, "TE SUBES", 110, col=LIMA, k=back((lt - 0.05) / 0.3))
    elif t < tb - 0.1:
        # toma 2: cae sobre una planta con dientes y la aplasta
        u = t - tp + 0.1
        F.save(); camf(F, zoom=1.0, cx=560, cy=1120)
        aplast = ease((u - 0.45) / 0.15)
        planta_dientes(F, 760, PISO, tam=380, col="menta", t=t, k=1.0 - 0.75 * aplast)
        x = lerp(420, 760, ease(u / 0.5)); dy = 4 * 320 * min(1, u / 0.5) * (1 - min(1, u / 0.5))
        jinete(F, x, PISO - 10, t, u, quien="plomero", dy=dy, gesto="apunta")
        F.restore()
        if u > 0.45: destellos(F, 760, 1260, t, n=8, rad=200, k=max(0, 1 - (u - 0.45) / 0.8), col=MAG)
        chip(F, W / 2, CHIP_Y, "PLANTAS CON DIENTES", 76, col=MAG, k=back(u / 0.3))
    else:
        # toma 3: ahora sobre un bicho con picos
        u = t - tb + 0.1
        fondo(F, t, top=hx("1A0A2A"), bot=hx("3A1A10"), luz=ORO)
        F.save(); camf(F, zoom=lerp(1.25, 1.1, ease(u / 0.4)), cx=600, cy=1120)
        aplast = ease((u - 0.4) / 0.15)
        criatura(F, 780, PISO, tam=280 * (1 - 0.5 * aplast), col="naranja", forma="bola", cuernos=True, cara="enojo" if aplast < 0.5 else "mareado", t=t)
        pinchos(F, 700, 860, PISO - 200 * (1 - 0.5 * aplast), alto=60, col="plata", t=t, k=1 - aplast)
        x = lerp(480, 780, ease(u / 0.4)); dy = 4 * 300 * min(1, u / 0.4) * (1 - min(1, u / 0.4))
        jinete(F, x, PISO - 10, t, u, quien="plomero", dy=dy, gesto="apunta")
        F.restore()
        chip(F, W / 2, CHIP_Y, "TODO SE AGUANTA", 84, col=ORO, k=back(u / 0.3))

def esc_F(F, t, lt, e):
    tp = tw(5, "pierdes")
    fondo(F, t, top=ROJO1, bot=ROJO2, luz=hx("FF3B3B"))
    if t < tp - 0.05:
        # toma 1: algo le pega: sacudida
        F.save(); camf(F, zoom=1.15, cx=520, cy=1120, rot=0.03 * math.sin(lt * 40) * math.exp(-3 * lt))
        jinete(F, 520, PISO - 10, t, lt, quien="plomero", dy=0, gesto="quieto", cara="sorpresa")
        F.restore()
        flash(F, t, ini(5) + 0.1, col=(1, 0.3, 0.3), d=0.2)
        chip(F, W / 2, CHIP_Y, "TE PEGAN", 110, col=hx("FF5A5A"), k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: la bota se rompe en cuadritos; Glitch no lo puede creer
        u = t - tp + 0.05
        F.save(); camf(F, zoom=1.0, cx=520, cy=1120)
        persona(F, "plomero", 480, PISO, tam=380, cara="triste", gesto="sorpresa", t=t, lt=u)
        bota(F, 480, PISO - 10, tam=BOTA_T, col="lima", t=t, a=max(0, 1 - u / 0.15))
        rompe(F, 480, PISO - 10, u)
        F.restore()
        glitch(F, 870, 1330, tam=200, gesto="sorpresa", t=t, lt=u, texto="¡Noo!", k=back((u - 0.15) / 0.35))
        chip(F, W / 2, CHIP_Y, "LO PIERDES", 110, col=hx("FF5A5A"), k=back(u / 0.3))

def esc_G(F, t, lt, e):
    tn = tw(6, "ningún")
    if t < tn - 0.1:
        # toma 1: llega a la meta y la bota se desvanece
        fondo(F, t, top=hx("0E0A2A"), bot=hx("2A1458"), luz=MAG)
        F.save(); camf(F, zoom=lerp(1.0, 1.1, lt / 2.5), cx=560, cy=1100)
        meta(F, 790, 1000, t, tam=260, k=back(lt / 0.35))
        td = tw(6, "desaparece") - ini(6)
        a = 1.0 - ease((lt - td) / 0.5)
        x = lerp(300, 560, ease(lt / 1.0))
        if a > 0.02: jinete(F, x, PISO - 10, t, lt, quien="plomero", dy=brinco(lt, 0.8, 50), a=a, gesto="saluda")
        else: persona(F, "plomero", x - 10, PISO, tam=380, cara="confundido", gesto="piensa", t=t, lt=lt)
        F.restore()
        if lt > td: destellos(F, x, 1150, t, n=10, rad=220, k=max(0, 1 - (lt - td) / 1.0), col=LIMA)
        chip(F, W / 2, CHIP_Y, "META = ADIÓS ZAPATO", 76, col=MAG, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: el mapa de niveles: todos grises, uno solo encendido
        u = t - tn + 0.1
        fondo(F, t, top=hx("05080F"), bot=hx("141A2A"), luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(u / 0.6)), cx=540, cy=1080)
        mapa(F, t, u)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SOLO 1", 130, col=LIMA, k=back(u / 0.3))

def esc_H(F, t, lt, e):
    tma = tw(7, "mario")
    if t < tma - 0.1:
        fondo(F, t, top=hx("05080F"), bot=hx("141A2A"), luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.0, 1.7, ease(lt / 0.5)), cx=540, cy=1030)
        mapa(F, t, 5.0)
        F.restore()
        parte(F, t)
    else:
        esc_A(F, t, t - tma + 0.1, e, final=True)

def con_parte(fn):
    def g(F, t, lt, e):
        fn(F, t, lt, e)
        if fn not in (esc_A, esc_H): parte(F, t)
    return g

def gesto_m(t):
    if t < ini(1) or ini(5) <= t < ini(6): return "wow"
    if ini(2) <= t < ini(3): return "duda"
    return "feliz"
usar_gestos(gesto_m)

ESCENAS = {k: con_parte(v) for k, v in {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H}.items()}

def sfx():
    ev = [("whoosh", 0.02, 0.12), ("boom", 0.5, 0.16), ("pop", 0.9, 0.08, 900)]
    ev += [("whoosh", ini(1), 0.12), ("pop", ini(1) + 0.35, 0.1, 500), ("pop", ini(1) + 1.05, 0.1, 500), ("ding", tw(1, "nada") - 0.05, 0.14, 1175),
           ("pop", ini(2) + 0.1, 0.1, 700), ("whoosh", tw(2, "nivel") - 0.1, 0.12), ("ding", tw(2, "nivel"), 0.12, 988),
           ("pop", ini(3) + 0.2, 0.1, 600), ("boom", tw(3, "abajo"), 0.16), ("pew", tw(3, "abajo") + 0.1, 0.12),
           ("pop", ini(4) + 0.1, 0.1, 800), ("boom", tw(4, "plantas") + 0.35, 0.12), ("boom", tw(4, "bichos") + 0.3, 0.12),
           ("buzz", ini(5) + 0.1, 0.14), ("boom", tw(5, "pierdes"), 0.14), ("whoosh", ini(6), 0.12), ("ding", tw(6, "desaparece"), 0.14, 1318),
           ("whoosh", tw(6, "ningún") - 0.1, 0.12), ("ding", tw(6, "ningún") + 0.6, 0.14, 1568),
           ("whoosh", tw(7, "mario") - 0.1, 0.12), ("ding", voz[7]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
