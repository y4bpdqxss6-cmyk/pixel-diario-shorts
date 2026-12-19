"""Short Pixel Diario 2026-12-19 (noche) — GTA VI esconde un portal al año 2002. Guion de la cola (2026-12-19-2-gta-vi-portal-2002).
Todo genérico: ladrón de antifaz y rayas, ciudad tropical, discoteca, camisa y moto inventadas; sin logos ni diseños del juego.
Técnica NORMAL; las tomas de "2002" van con bloques(). Toma 3D lista: portal-ladron (motor3d/tomas/listas).
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "GTA VI esconde un portal que te manda al año 2002.", "Ge Te A seis esconde un portal que te manda al año dos mil dos.", 1.08),
 ("B", "Lo cruzas, y hasta tú te ves como en un juego viejo.", "Lo cruzas, y hasta tú te ves como en un juego viejo.", 1.07),
 ("C", "Caes en la discoteca de Vice City, con los gráficos de aquella época.", "Caes en la discoteca de Vais Síti, con los gráficos de aquella época.", 1.10),
 ("D", "Pero encontrarlo no es fácil: el primero que lo contó tardó tres días.", "Pero encontrarlo no es fácil: el primero que lo contó tardó tres días.", 1.08),
 ("E", "La pista está en la luz: doce subestaciones, cada una con un botón.", "La pista está en la luz: doce subestaciones, cada una con un botón.", 1.08),
 ("F", "En el orden correcto, escriben un truco del juego viejo… y te llega un mensaje.", "En el orden correcto, escriben un truco del juego viejo... y te llega un mensaje.", 1.07),
 ("G", "De regreso traes una camisa y una moto de 2002.", "De regreso traes una camisa y una moto de dos mil dos.", 1.06),
 ("H", "Y todo porque GTA VI esconde un portal que te manda al año 2002.", "Y todo porque Ge Te A seis esconde un portal que te manda al año dos mil dos.", 1.07),
]
preparar(SEG)
motor.SUBS["claves"] = ["portal", "2002", "viejo", "discoteca", "época", "fácil", "días", "luz", "doce", "botón", "truco", "mensaje", "camisa", "moto"]
motor.SUBS["ancho"] = 730; motor._UNION = set(motor._UNION) | {"gta"}
GANCHO["texto"] = "GTA VI TIENE UN PORTAL"; GANCHO["resalta"] = ["PORTAL"]; GANCHO["y"] = 400

AMA, ROSA, BLA, CIAN, LIMA = hx("FFE53B"), hx("FF6FB0"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178")
CHIP_Y = 450
PX, PY, PR = 540, 1075, 275                                   # el portal: mismo lugar y tamaño en A, B y H
def T(seg, pal, d=0.0): return tw(seg, pal) + d - ini(seg)     # tiempo local de una palabra

def destello(F, u, dur=0.16):
    al = max(0.0, 1 - abs(u) / dur)
    if al > 0: F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(1, 0.86, 1, al); F.c.paint(); F.c.restore()

def plano_2d(F, t, lt):
    """cuadro 0 y bucle: el portal ya se está tragando al ladrón"""
    escenario(F, t, "ciudad", piso=1400); portal(F, 540, 960, 285, t=t + 1, capa="atras", col="violeta")
    with traga(F, 9, (330, 1400), (540, 960), 560, t0=0, dur=0.7, hasta=0.40 + 0.03 * math.sin(t * 5)): persona(F, "ladron", 330, 1400, tam=560, t=t, lt=lt + 1, gesto="sorpresa", cara="sorpresa", prop=False)
    portal(F, 540, 960, 285, t=t + 1, capa="frente", col="violeta")

def esc_A(F, t, lt, e): losetas3d(F, "portal-ladron", lt, lambda f: plano_2d(f, t, lt), t, t0=1.30, dur=0.9)

def esc_B(F, t, lt, e):
    """mismo portal: sale hecho de bloques, se mira, y en 'juego viejo' todo el lugar se vuelve de bloques"""
    tv = T(1, "juego", -0.1); viejo = lt > tv
    def lugar(f, q): escenario(f, q, "playa", piso=1330); portal(f, PX, PY, PR, t=q + 1, col="violeta")
    if viejo:
        with bloques(F, t) as q: lugar(F, q)
    else: lugar(F, t)
    with bloques(F, t) as q:
        with traga(F, lt, (600, 1500), (PX, PY), 600, t0=0.05, dur=0.6, al_reves=True):
            g = "sorpresa" if 0.8 < lt < 1.9 else "festeja" if viejo else "quieto"
            persona(F, "ladron", 600, 1500, tam=600, t=q, lt=lt - (0.8 if lt < 1.9 else tv), gesto=g, cara="sorpresa" if lt < 1.9 else "feliz", prop=False)
    destello(F, lt, 0.2); destello(F, lt - tv, 0.12)
    if lt > 0.9: chip(F, 540, CHIP_Y, "VERSIÓN RETRO", size=84, k=back((lt - 0.9) / 0.35), col=AMA)

def esc_C(F, t, lt, e):
    tg = T(2, "gráficos", -0.35); D = e["fin"] - e["ini"]
    if lt < tg:                                               # la bola de espejos y la pista
        with camara(F, lt, desde=1.8, hasta=1.0, centro=(540, 420), t0=0.0, dur=0.8):
            with bloques(F, t) as q:
                escenario(F, q, "discoteca", piso=1290)
                for x, y, m, cc, o, d in ((430, 1370, 400, "turquesa", "civil", 0.0), (860, 1380, 410, "lima", "civila", 0.7), (640, 1500, 540, None, "ladron", 0.3)): persona(F, "civil" if o == "civila" else o, x, y, tam=m, t=q, lt=q + d, gesto="baila", col=cc, prop=False)
    else:                                                     # corte: de cerca, cara de bloque y manos de cubo
        u = lt - tg
        with bloques(F, t) as q:
            escenario(F, q + 3, "discoteca", piso=1500)
            persona(F, "ladron", 600, 1800, tam=1000, t=q, lt=q, gesto="baila", cara="feliz", prop=False)
        destello(F, u, 0.12)
        if u > 0.1: chip(F, 540, CHIP_Y, "24 AÑOS ATRÁS", size=84, k=back((u - 0.1) / 0.35), col=CIAN)

def esc_D(F, t, lt, e):
    """busca por todo el mapa: un lugar distinto por día"""
    tp = T(3, "el", -0.1); D = e["fin"] - e["ini"]; paso = (D - tp) / 3
    if lt < tp:
        with camara(F, lt, desde=1.0, hasta=1.25, centro=(560, 1000), t0=0.0, dur=tp):
            escenario(F, t, "mirador", piso=1330)
            persona(F, "civil", 470, 1460, tam=560, t=t, lt=lt, gesto="piensa", cara="confundido", col=hx("FF7A5C"), k=back((lt + 0.2) / 0.3))
        chip(F, 540, CHIP_Y, "MAPA GIGANTE", size=84, k=back((lt - 0.15) / 0.3), col=AMA)
    else:
        d = min(2, int((lt - tp) / paso)); u = lt - tp - d * paso
        escenario(F, t, ("playa", "autopista", "mirador")[d], piso=1330)
        persona(F, "civil", (450, 560, 480)[d], 1470, tam=560, t=t, lt=u, gesto="sostiene", cara=("feliz", "confundido", "mareado")[d], prop="lupa", col=hx("FF7A5C"), k=back((u + 0.2) / 0.3))
        destello(F, u, 0.08)
        chip(F, 540, CHIP_Y, f"DÍA {d + 1}", size=118, k=back((u + 0.05) / 0.3), col=(LIMA, AMA, ROSA)[d])
    glitch(F, 870, 1330, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.1)

TORRES = ((405, 1290, 470), (660, 1400, 600), (905, 1290, 470))
def torres(F, t, luz, letras=None, cables=1.0):
    pt = []
    for i in (0, 2, 1):
        x, y, m = TORRES[i]; pt.append((i, torre_electrica(F, x, y + 60, tam=m, t=t, luz=luz[i], letra=letras[i] if letras else None)))
    pt = [p for _, p in sorted(pt)]
    for i in range(2): cable(F, *pt[i], *pt[i + 1], t=t, p=cables if isinstance(cables, (int, float)) else cables[i])

def esc_E(F, t, lt, e):
    td = T(4, "doce", -0.1); tb = T(4, "cada", -0.05); D = e["fin"] - e["ini"]
    if lt < td:                                               # de noche, el faro barre el mapa y se prende la primera
        escenario(F, t, "mirador", piso=1330); l0 = ease((lt - 0.7) / 0.3)
        torres(F, t, (l0, 0, 0), cables=(ease((lt - 0.9) / 0.5), 0)); helicoptero(F, 820 - 90 * lt, 840, tam=330, t=t, faro=1)
    elif lt < tb:                                             # doce: filas de torres que se prenden
        u = lt - td; n = int(min(12, 12 * u / max(0.4, (tb - td) * 0.75))); escenario(F, t, "ciudad", piso=1330)
        for j in range(12):
            f, c_ = divmod(j, 4); torre_electrica(F, 345 + c_ * 185, 975 + f * 222, tam=225, t=t, luz=ease((n - j) / 1.0) if n > j else 0)
        chip(F, 540, CHIP_Y, f"{n}/12", size=120, k=1, col=AMA)
    else:                                                     # el botón, gigante, y alguien lo aprieta
        u = lt - tb; tp = T(4, "botón", -0.15) - tb; l = ease((u - tp) / 0.12)
        with camara(F, lt, desde=1.0, hasta=1.12, centro=(650, 1180), t0=tb + tp, dur=0.25):
            escenario(F, t, "autopista", piso=1330)
            torre_electrica(F, 650, 1540, tam=1480, t=t, luz=l, boton=l)
        if u > tp: destellos(F, 650, 1330, t, n=14, rad=330, k=back((u - tp) / 0.3))
        destello(F, u, 0.08)

def mensaje(F, x, y, w, h, t, lt, tm):
    F.c.set_source(lgrad(0, y, 0, y + h, [(0, hx("3A1C9E")), (1, hx("FF5FA8"))])); F.c.paint()
    sobre(F, x + w / 2, y + h * 0.55, tam=w * 0.8, t=t, abre=(lt - tm - 0.75) / 0.5, k=entra(lt, tm + 0.2))

def esc_F(F, t, lt, e):
    tt = T(5, "escriben", -0.1); tm = T(5, "te", -0.4)
    if lt < tt:                                               # recorre los botones: D, A, W
        with camara(F, lt, desde=2.5, hasta=1.0, centro=(660, 1330), t0=0.15, dur=1.0):
            escenario(F, t, "mirador", piso=1330); torres(F, t, (1, 1, 1), letras="DAW")
    elif lt < tm:                                             # las letras suben y arman una frase
        u = lt - tt; escenario(F, t, "arcade", piso=1330); c = F.c
        rrect(c, 90, 775, 900, 490, 46); c.set_source_rgba(*hx("120A2E")); c.fill_preserve(); c.set_source_rgba(*hx("FF6FB0")); c.set_line_width(14); c.stroke()
        rrect(F.g, 90, 775, 900, 490, 46); F.g.set_source_rgba(1, 0.4, 0.7, 0.35); F.g.set_line_width(12); F.g.stroke()
        vis = u / 0.075; i = 0                                # el truco del juego viejo (Gizmodo, Kotaku), letra por letra
        for f, fila in enumerate(("LIFE IS", "PASSING", "ME BY")):
            for q, l in enumerate(fila):
                if l == " ": continue
                x, y = 540 + (q - (len(fila) - 1) / 2) * 116, 872 + f * 148; k = back(min(1, max(0, vis - i) / 2.2)); i += 1
                if k <= 0.01: continue
                c.save(); c.translate(x, y - 160 * (1 - min(1, k))); c.scale(k, k); rrect(c, -50, -63, 100, 126, 20); c.set_source(lgrad(0, -63, 0, 63, [(0, hx("FFE98A")), (1, hx("FF9E2E"))])); c.fill_preserve(); c.set_source_rgba(*hx("2A1150")); c.set_line_width(7); c.stroke(); texto(c, l, 0, 2, 84, hx("2A1150")); c.restore()
        if u > 0.5: chip(F, 540, CHIP_Y, "LETRA POR LETRA", size=80, k=back((u - 0.5) / 0.3), col=CIAN)
    else:
        u = lt - tm; escenario(F, t, "oficina", piso=1330)
        celular(F, 600, 1580, tam=860, t=t, vibra=1 if u < 1.0 else 0, k=back((u + 0.1) / 0.3), pantalla=lambda f, x, y, w, h: mensaje(f, x, y, w, h, t, lt, tm))
        if u > 0.8: chip(F, 540, CHIP_Y, "SOLO DE NOCHE", size=84, k=back((u - 0.8) / 0.3), col=AMA)

def esc_G(F, t, lt, e):
    tc = T(6, "camisa", -0.3); tm = T(6, "moto", -0.3)
    escenario(F, t, "playa", piso=1330); dy, ax, ay = cae(lt, tm, alto=900)
    persona(F, "ladron", 400, 1390, tam=470, t=t, lt=lt, gesto="sorpresa" if lt < tc else "festeja", cara="sorpresa" if lt < tc else "contento", prop=False, k=back((lt + 0.2) / 0.3))
    if lt > tm: moto(F, 650, 1640 - dy, tam=620, t=t)
    with aparece(F, lt, 800, 950, t0=tc, modo="cae"): camisa(F, 800, 950, tam=330, t=t)
    if lt > tm + 0.5: chip(F, 540, CHIP_Y, "TE LAS QUEDAS", size=84, k=back((lt - tm - 0.5) / 0.3), col=LIMA)

def esc_H(F, t, lt, e):
    tp = T(7, "portal", -0.35)
    if lt < tp:                                               # el portal se abre otra vez junto a él
        escenario(F, t, "ciudad", piso=1400); portal(F, 540, 960, 285, t=t + 1, abre=ease((lt - 0.1) / 0.5), col="violeta")
        persona(F, "ladron", 330, 1400, tam=560, t=t, lt=lt, gesto="festeja" if lt < 0.7 else "sorpresa", cara="feliz" if lt < 0.7 else "sorpresa", prop=False)
    else:
        escenario(F, t, "ciudad", piso=1400); portal(F, 540, 960, 285, t=t + 1, capa="atras", col="violeta"); u = min(1, (lt - tp) / 0.35)
        with traga(F, 9, (330, 1400), (540, 960), 560, t0=0, dur=0.7, hasta=ease(u) * (0.40 + 0.03 * math.sin(t * 5))): persona(F, "ladron", 330, 1400, tam=560, t=t, lt=lt + 1, gesto="sorpresa", cara="sorpresa", prop=False)
        portal(F, 540, 960, 285, t=t + 1, capa="frente", col="violeta")
    glitch(F, 830, 1690, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)

def gesto_m(t):
    if t < ini(2): return "wow"
    if ini(3) <= t < ini(4): return "duda"
    if tw(5, "te") - 0.5 < t < ini(6) or t >= ini(7): return "wow"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDEFGH"}

def sfx():
    r = [("portal", 0.0, 0.16), ("rompe", 1.25, 0.22), ("whoosh", 1.3, 0.25), ("portal", 2.3, 0.16), ("portal", ini(1) - 0.05, 0.14), ("boom", ini(1) + 0.65, 0.16)]
    r += [("ritmo", ini(2) + 0.1, 0.12), ("ritmo", ini(2) + 2.1, 0.11), ("whoosh", ini(3), 0.14)]
    r += [("descarga", ini(4) + 0.7, 0.10), ("descarga", tw(4, "doce"), 0.10), ("tecla", tw(4, "botón") - 0.1, 0.25), ("descarga", tw(4, "botón"), 0.12)]
    r += [("whoosh", ini(5) + 0.2, 0.15)] + [("tecla", tw(5, "escriben") + 0.12 * i, 0.14) for i in range(8)] + [("mensaje", tw(5, "te") - 0.3, 0.15)]
    r += [("boom", tw(6, "moto") - 0.05, 0.18), ("portal", ini(7) + 0.1, 0.14), ("portal", tw(7, "portal") - 0.3, 0.14)]
    return r

if __name__ == "__main__": producir(ESCENAS, sfx, modo="misterio")
