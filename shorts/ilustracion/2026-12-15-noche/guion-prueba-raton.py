"""Short Pixel Diario 2026-12-15 (noche) — Pikachu iba a tener una evolución más.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-15-2-pikachu-tercera-evolucion.md).
Nada de Pikachu, Raichu, Gorochu ni ningún diseño de Pokémon: criaturas genéricas del motor (azul y verde menta, con antenitas),
silueta negra con cuernos genéricos, balanza, cartucho y carpeta del motor.
Técnica: PIXEL ART (Game Boy): motor.RETRO["on"] = True.
Paleta "tormenta eléctrica": violeta + amarillo rayo; el giro en rojo. Música "epico".
Gancho: tres vitrinas; en el s ~1.55 un rayo rompe la tercera y sale la silueta gigante.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Pikachu iba a tener una evolución más, con colmillos y cuernos.", "Píkachu iba a tener una evolución más, con colmillos y cuernos.", 1.04),
 ("B", "Y no es un rumor: la imaginaron como un dios del trueno.", "Y no es un rumor: la imaginaron como un dios del trueno.", 1.04),
 ("C", "Iba a ser la tercera forma, justo después de Raichu.", "Iba a ser la tercera forma, justo después de Ráichu.", 1.06),
 ("D", "Hasta tenía nombre: Gorochu.", "Hasta tenía nombre: Górochu.", 1.0),
 ("E", "Pero cuando salió el juego, Pikachu solo evolucionaba una vez.", "Pero cuando salió el juego, Píkachu solo evolucionaba una vez.", 1.04),
 ("F", "La quitaron por dos cosas: el balance del juego… y el espacio del cartucho.", "La quitaron por dos cosas: el balance del juego... y el espacio del cartucho.", 1.04),
 ("G", "Y no fue la única: a varios les quitaron una forma para ahorrar memoria.", "Y no fue la única: a varios les quitaron una forma para ahorrar memoria.", 1.08),
 ("H", "Años después se filtró un dibujo… pero solo de espaldas.", "Años después se filtró un dibujo... pero solo de espaldas.", 1.04),
 ("I", "Y pensar que Pikachu iba a tener una evolución más, con colmillos y cuernos.", "Y pensar que Píkachu iba a tener una evolución más, con colmillos y cuernos.", 1.06),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 640, 76, 800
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
        col = (1, 0.9, 0.25, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "PIKACHU TENÍA OTRA EVOLUCIÓN"
GANCHO["resalta"] = ["OTRA"]
GANCHO["col"] = hx("FFE53B")

AMA, ROJO, LIMA, CIAN, LILA = hx("FFE53B"), hx("FF6A7A"), hx("B6FF3B"), hx("3FE3FF"), hx("D9B8FF")
CHIP_Y, PISO = 450, 1330
XS, YV, TV = (190, 530, 870), 1250, 290            # vitrinas

def sil(F, x, y, tam, t, lt, gesto="quieto", k=1.0, colm=False, **kw):
    """la evolución que nadie vio: silueta negra con cuernos (y colmillos claros a mano)"""
    criatura(F, x, y, tam=tam, col="violeta", forma="frijol", cara="enojo", t=t, lt=lt, gesto=gesto, cuernos=True, silueta=True, k=k, **kw)
    if colm and k > 0.9:
        c = F.c; yb = y - 0.47 * tam
        for s in (-1, 1):
            c.move_to(x + s * 0.17 * tam, yb); c.line_to(x + s * 0.05 * tam, yb); c.line_to(x + s * 0.11 * tam, yb + 0.12 * tam); c.close_path()
            c.set_source_rgba(1, 1, 0.94, 1); c.fill()

def espalda(F, x, y, tam, t, lt, k=1.0):
    """la misma silueta vista por detrás: sin ojos, con cola y picos en el lomo (genérica, no copia el dibujo filtrado)"""
    criatura(F, x, y, tam=tam, col="violeta", forma="frijol", cara="neutral", t=t, lt=lt, gesto="quieto", cuernos=True, silueta=True, k=k, cola=True)
    if k < 0.9: return
    c = F.c; c.rectangle(x - 0.36 * tam, y - 0.60 * tam, 0.72 * tam, 0.28 * tam); c.set_source_rgba(0.035, 0.02, 0.09, 1); c.fill()
    for i in range(4):
        yy, r = y - (0.84 - 0.18 * i) * tam, (0.06 + 0.018 * i) * tam
        c.move_to(x - r, yy + r); c.line_to(x, yy - r); c.line_to(x + r, yy + r); c.close_path(); c.set_source_rgba(*hx("8A5CF0")[:3], 1); c.fill()

def uno(F, x, y, tam, t, lt, cara="feliz", gesto=None, k=1.0):
    if tam > 160: poder(F, x, y - tam * 0.5, "chispas", t, r=tam * 0.72, k=k, capa="atras")
    animal(F, x, y, "raton", tam=tam * 0.95, t=t, cara=cara, k=k)
    if tam > 160: poder(F, x, y - tam * 0.5, "chispas", t, r=tam * 0.72, k=k, capa="frente")
def dos(F, x, y, tam, t, lt, cara="feliz", gesto=None, k=1.0):
    if tam > 200: poder(F, x, y - tam * 0.55, "chispas", t, r=tam * 0.75, k=k, capa="atras")
    animal(F, x, y, "raton", tam=tam * 1.0, col=hx("9A7358"), t=t, cara=cara, k=k)
    if tam > 200: poder(F, x, y - tam * 0.55, "chispas", t, r=tam * 0.75, k=k, capa="frente")

def vitrinas(F, t, lt, ks=(1, 1, 1), brilla=1.0, tercera=True, caras=("feliz", "feliz"), gestos=("quieto", "saluda"), salto3=0.0):
    for i, col in enumerate(("cielo", "menta", "oro")):
        if i == 2 and not tercera: continue
        casilla(F, XS[i], YV, TV, col=col, t=t, num=i + 1, k=ks[i], brilla=brilla if i == 2 else 0)
        if ks[i] < 0.95: continue
        if i == 0: uno(F, XS[0], YV - 14, 150, t, lt, cara=caras[0], gesto=gestos[0])
        elif i == 1: dos(F, XS[1], YV - 14, 172, t, lt, cara=caras[1], gesto=gestos[1])
        else: sil(F, XS[2], YV - 14 - salto3, 178, t, lt)
    for i in ((0, 1) if tercera else (0,)):
        if ks[i + 1] > 0.9: flecha(F, (XS[i] + XS[i + 1]) / 2, 880, 84, t=t)

def destello_total(F, u, col=LILA, dur=0.16):
    """golpe de luz corto y parcial (no lava el cuadro): solo detrás del protagonista"""
    if 0 <= u < dur:
        F.g.set_source(rgrad(540, 1050, 0, 620, [(0, (*col[:3], 0.28 * (1 - u / dur))), (1, (*col[:3], 0))])); F.g.arc(540, 1050, 620, 0, 6.3); F.g.fill()

# ---------- escenas ----------
def gigante(F, t, u, tam=440, gesto="quieto", colm=True):
    sil(F, 560, PISO + 40, tam, t, u, gesto=gesto, colm=colm)

def esc_A(F, t, lt, e, final=False):
    t2 = 1.55
    escenario(F, t, "tormenta", piso=PISO)
    if final or lt < t2:
        vitrinas(F, t, lt + 1, brilla=1.0, salto3=26 * abs(math.sin(lt * 9)), caras=("sorpresa", "sorpresa"), gestos=("sorpresa", "apunta"))
        rayo(F, 930, 830, 870, 950, p=1.0, ancho=22, semilla=int(t * 10) % 4)
    else:
        u = lt - t2
        rayo(F, 700, 700, 560, 900, p=min(1, u / 0.08), ancho=40, semilla=int(t * 10) % 4, a=1 - max(0, (u - 0.3) / 0.2))
        with desarma(F, u, t0=0.02, caja=(370, 930, 750, 1370), dur=0.9): casilla(F, 560, 1300, 340, col="oro", t=t)
        k = 1.25 - 0.25 * ease(u / 0.16)
        sil(F, 560, PISO + 60, 375 * k, t, u, gesto="festeja" if u > 1.3 else "quieto", colm=u > 0.75)
        if u > 1.3:
            for x0, x1 in ((90, 200), (990, 900)): rayo(F, x0, 840, x1, PISO - 10, p=min(1, (u - 1.3) / 0.1), ancho=36, semilla=int(t * 10) % 4)

def esc_B(F, t, lt, e):
    td, tt = tw(1, "imaginaron"), tw(1, "trueno")
    escenario(F, t, "tormenta", x=200, piso=PISO)
    if t < td - 0.1:
        # toma 1: la misma silueta, del mismo tamaño; un sello cae y se vuelve más cercana
        F.save(); z = 1.0 if lt < 0.5 else 1.22; F.cam(zoom=z, cx=560, cy=1080 if z > 1 else H / 2, dx=0, dy=0) if z > 1 else None
        gigante(F, t, lt, gesto="enojo"); F.restore()
        chip(F, W / 2, CHIP_Y, "NO ES UN RUMOR", 100, col=AMA, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: dios del trueno: rayos en las dos manos
        u = t - td + 0.1; sm = int(t * 10) % 4
        fu = t > tt - 0.1
        for x0, x1 in (((120, 190), (980, 930)) if not fu else ((60, 130), (1020, 960))):
            rayo(F, x0, 720, x1, PISO - 90, p=min(1, u / 0.1), ancho=56 if fu else 40, semilla=sm)
        gigante(F, t, u, tam=465 if fu else 420, gesto="festeja")
        destello_total(F, t - tt + 0.1)
        chip(F, W / 2, CHIP_Y, "DIOS DEL TRUENO", 88, col=LILA, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    tj = tw(2, "justo")
    if t < tj - 0.1:
        # toma 1: caen las tres vitrinas, una por una
        escenario(F, t, "bosque", piso=PISO)
        ks = [entra(lt, 0.05 + 0.32 * i, 0.3) for i in range(3)]
        vitrinas(F, t, lt, ks=ks, brilla=1.0)
        chip(F, W / 2, CHIP_Y, "LA TERCERA FORMA", 94, col=AMA, k=back((t - tw(2, "tercera") + 0.1) / 0.3))
    else:
        # toma 2: de la 2 a la 3, en grande
        u = t - tj + 0.1
        escenario(F, t, "bosque", x=500, piso=PISO)
        dos(F, 300, PISO - 40, 330, t, u, cara="sorpresa", gesto="apunta")
        flecha(F, 545, 960, 130, t=t, k=entra(u, 0.1, 0.25))
        sil(F, 800, PISO + 30, 360, t, u, k=entra(u, 0.25, 0.3), gesto="quieto")
        chip(F, W / 2, CHIP_Y, "DESPUÉS DEL 2", 100, col=AMA, k=back(u / 0.3))

def esc_D(F, t, lt, e):
    tg = tw(3, "gorochu"); escenario(F, t, "cueva", piso=PISO)
    sil(F, 560, PISO + 40, 420, t, lt, gesto="quieto" if t < tg else "festeja")
    n = int(max(0, (t - tg + 0.35)) / 0.075) if t > tg - 0.35 else 0
    nom = "GOROCHU"; c = F.c
    rrect(c, 110, 372, 860, 160, 26); c.set_source_rgba(0.97, 0.96, 1, 1); c.fill_preserve(); c.set_source_rgba(*hx("3A1C7A")[:3], 1); c.set_line_width(14); c.stroke()
    for i, l in enumerate(nom):
        x = 190 + i * 117
        if i < n: texto(c, l, x, 452, 118, (0.13, 0.05, 0.3, 1))
        else: c.rectangle(x - 36, 492, 72, 12); c.set_source_rgba(0.13, 0.05, 0.3, 0.6); c.fill()

def esc_E(F, t, lt, e):
    ts = tw(4, "pikachu") - 0.1
    if t < ts:
        # toma 1: cae el cartucho: salió el juego
        escenario(F, t, "ciudad", piso=PISO)
        dy = cae(lt, 0.0, alto=500, dur=0.35)[0]
        cartucho(F, 560, PISO + 50 - dy, tam=460, col="rojo", t=t, icono="rayo")
        chip(F, W / 2, CHIP_Y, "SALE EL JUEGO", 104, col=ROJO, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: la tercera vitrina se rompe en píxeles
        u = t - ts; tr = max(0.35, tw(4, "solo") - ts)
        c = F.c; c.set_source(lgrad(0, 300, 0, PISO, [(0, hx("1A0410")), (1, hx("8E1030"))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
        triste = u > tr + 0.3
        F.save()
        if 0 < u - tr < 0.4: F.cam(zoom=1.0 + 0.06 * math.exp(-8 * (u - tr)), rot=0.02 * math.sin((u - tr) * 45))
        vitrinas(F, t, u, tercera=False, caras=("sorpresa", "triste") if triste else ("feliz", "feliz"), gestos=("sorpresa", "triste") if triste else ("quieto", "saluda"))
        with desarma(F, u, t0=tr, caja=(690, 900, 1060, 1320), dur=1.1):
            casilla(F, XS[2], YV, TV, col="oro", t=t, num=3, brilla=0); sil(F, XS[2], YV - 14, 178, t, u)
            flecha(F, (XS[1] + XS[2]) / 2, 880, 84, t=t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SOLO UNA VEZ" if u > tr else "PERO…", 112, col=ROJO, k=back((u - (tr if u > tr else 0)) / 0.25))
        if u > tr + 0.7: glitch(F, 870, 1290, tam=205, gesto="sorpresa", t=t, lt=u - tr - 0.7, texto="¿Y el 3?", k=back((u - tr - 0.7) / 0.35))

def esc_F(F, t, lt, e):
    tb, te = tw(5, "balance"), tw(5, "espacio") - 0.15
    if t < tb - 0.12:
        # toma 1: las dos razones como dos tarjetas
        escenario(F, t, "oficina", piso=PISO)
        for i, (x, col) in enumerate(((320, "violeta"), (760, "turquesa"))):
            k = entra(lt, 0.25 + 0.4 * i, 0.3)
            casilla(F, x, 1250, 390, col=col, t=t, k=k, brilla=1)
            if k > 0.95: texto(F.c, "?", x, 1050, 260, AMA)
        chip(F, W / 2, CHIP_Y, "2 RAZONES", 120, col=AMA, k=back((lt - 0.05) / 0.3))
    elif t < te:
        u = t - tb + 0.12
        escenario(F, t, "oficina", x=300, piso=PISO)
        ang = 0.26 * ease(u / 0.5) + 0.04 * math.sin(u * 7) * math.exp(-2 * u)
        pl = balanza(F, 560, 850, ang)
        uno(F, pl[0][0], pl[0][1] + 14, 170, t, u, cara="sorpresa"); sil(F, pl[1][0], pl[1][1] + 14, 215, t, u)
        chip(F, W / 2, CHIP_Y, "1. EL BALANCE", 108, col=AMA, k=back(u / 0.3))
    else:
        u = t - te
        with camara(F, u, desde=2.3, hasta=1.0, centro=(560, 1190), t0=0.15, dur=0.9):
            escenario(F, t, "circuito", piso=PISO)
            cartucho(F, 560, PISO + 50, tam=440, col="plata", t=t, icono="rayo", flota=0.2)
            barra(F, 560, 845, w=620, h=80, p=0.55 + 0.45 * ease((u - 0.3) / 0.9), t=t, lleno_rojo=True)
        chip(F, W / 2, CHIP_Y, "2. SIN ESPACIO", 108, col=ROJO, k=back(u / 0.3))

def esc_G(F, t, lt, e):
    tv, tm = tw(6, "varios"), tw(6, "ahorrar")
    escenario(F, t, "desierto", piso=1290)
    filas = (("rosa", "nube"), ("lima", "gota"), ("naranja", "bola"))
    c = F.c
    for j, (col, forma) in enumerate(filas):
        y = 905 + j * 190
        kf = entra(lt, 0.05 + 0.15 * j, 0.3)
        rrect(c, 70, y - 168, 940, 178, 22); c.set_source_rgba(0.10, 0.03, 0.18, 0.78 * kf); c.fill()
        for i, x in enumerate((210, 520, 830)):
            q = t - (tv + 0.15 + 0.36 * j)
            def cr(): criatura(F, x, y, tam=(104, 122, 136)[i], col=col, forma=forma, cara="sorpresa" if i < 2 and q > 0.1 else "feliz", t=t, lt=lt, k=kf, semilla=j, cuernos=i == 2)
            if i < 2: cr()
            else:
                with desarma(F, q, t0=0.0, caja=(730, y - 180, 930, y + 12), dur=0.8): cr()
                if q > 0.35:
                    k = back((q - 0.35) / 0.25)
                    for lw, cc in ((34, (0.1, 0, 0.1)), (18, ROJO[:3])):
                        c.set_line_width(lw); c.set_source_rgba(*cc, 1)
                        for s in (-1, 1): c.move_to(830 - s * 46 * k, y - 80 - 46 * k); c.line_to(830 + s * 46 * k, y - 80 + 46 * k); c.stroke()
        for x in (365, 675): flecha(F, x, y - 75, 66, t=t, k=kf)
    if t < tm - 0.1: chip(F, W / 2, CHIP_Y, "NO FUE LA ÚNICA", 96, col=AMA, k=back((lt - 0.05) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "MENOS MEMORIA", 92, col=LIMA, k=back((t - tm + 0.1) / 0.3))

def esc_H(F, t, lt, e):
    td, ts = tw(7, "dibujo"), tw(7, "solo") - 0.15
    if t < ts:
        # toma 1: la carpeta se abre y asoma algo
        escenario(F, t, "cueva", x=260, piso=PISO)
        ab = ease((t - td + 0.5) / 0.4)
        F.save(); F.c.save()
        if ab > 0.05: sil(F, 600, 1250 - 150 * ab, 320, t, lt)
        F.c.restore(); F.restore()
        sac = 8 * math.sin(lt * 40) * (1 if 0.3 < lt and ab < 0.05 else 0)
        carpeta(F, 600 + sac, PISO + 50, tam=560, t=t, abre=ab, k=entra(lt, 0.0, 0.3))
        chip(F, W / 2, CHIP_Y, "SE FILTRÓ", 124, col=AMA, k=back((t - tw(7, "filtró") + 0.1) / 0.3))
    else:
        # toma 2: gira y queda de espaldas
        u = t - ts
        escenario(F, t, "cueva", x=700, piso=PISO)
        if u < 0.14: sil(F, 560, PISO + 40, 450, t, u)
        else: espalda(F, 560, PISO + 40, 450, t, u)
        chip(F, W / 2, CHIP_Y, "SOLO DE ESPALDAS", 84, col=CIAN, k=back((u - 0.1) / 0.3))
        glitch(F, 905, 1330, tam=180, gesto="duda", t=t, lt=u - 0.6, texto="¿Y la cara?", k=back((u - 0.6) / 0.35))

def esc_I(F, t, lt, e):
    tp = tw(8, "pikachu") - 0.1
    if t < tp:
        escenario(F, t, "tormenta", piso=PISO)
        vitrinas(F, t, lt, tercera=False)
        with desarma(F, lt, t0=0.0, caja=(690, 900, 1060, 1320), dur=max(0.4, tp - ini(8)), al_reves=True):
            casilla(F, XS[2], YV, TV, col="oro", t=t, num=3); sil(F, XS[2], YV - 14, 178, t, lt)
    else: esc_A(F, t, t - tp, e, final=True)

def gesto_m(t):
    if t < ini(1) or tw(4, "solo") <= t < ini(5) or tw(7, "solo") <= t < ini(8): return "wow"
    if ini(3) <= t < tw(3, "gorochu") or ini(5) <= t < tw(5, "espacio") or ini(7) <= t < tw(7, "solo"): return "duda"
    return "feliz"
usar_gestos(gesto_m)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I}

def sfx():
    tv = tw(6, "varios") + 0.15
    ev = [("whoosh", 0.02, 0.12), ("trueno", 1.5, 0.34), ("rompe", 1.57, 0.28), ("trueno", 2.82, 0.24),
          ("pop", ini(1) + 0.1, 0.1, 700), ("trueno", tw(1, "imaginaron") - 0.1, 0.22), ("trueno", tw(1, "trueno") - 0.1, 0.34)]
    ev += [("boom", ini(2) + 0.2 + 0.32 * i, 0.13) for i in range(3)] + [("ding", tw(2, "tercera"), 0.12, 1175), ("whoosh", tw(2, "justo") - 0.1, 0.12), ("pop", tw(2, "justo") + 0.2, 0.1, 500)]
    ev += [("tecla", tw(3, "gorochu") - 0.28 + 0.075 * i, 0.2) for i in range(7)]
    ev += [("boom", ini(4) + 0.33, 0.15), ("rompe", tw(4, "solo"), 0.32), ("buzz", tw(4, "solo") + 0.05, 0.1), ("pop", tw(4, "solo") + 0.75, 0.1, 900),
           ("pop", ini(5) + 0.3, 0.1, 700), ("pop", ini(5) + 0.7, 0.1, 850), ("ding", tw(5, "balance"), 0.12, 988), ("whoosh", tw(5, "espacio") - 0.1, 0.14), ("buzz", tw(5, "espacio") + 0.9, 0.1)]
    ev += [("rompe", tv + 0.36 * i, 0.2) for i in range(3)]
    ev += [("pop", ini(7) + 0.1, 0.1, 600), ("magia", tw(7, "dibujo") - 0.4, 0.2), ("boom", tw(7, "solo") - 0.1, 0.16), ("pop", tw(7, "solo") + 0.5, 0.1, 900),
           ("magia", ini(8) + 0.05, 0.16), ("trueno", tw(8, "pikachu"), 0.2)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
