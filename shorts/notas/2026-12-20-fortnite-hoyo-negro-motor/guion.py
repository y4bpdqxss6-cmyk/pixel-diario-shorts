"""Short Pixel Diario 2026-12-20 (noche) — Fortnite se tragó su propio MAPA. Guion de la cola (2026-12-20-2-fortnite-agujero-negro).
Todo genérico: hoyo negro, isla inventada, autobús escolar sin letras, personas civiles; sin logos, letras ni mapa del juego. Técnica NORMAL, todo 2D.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Fortnite se tragó su propio mapa, y millones lo vieron.", "Fornait se tragó su propio mapa, y millones lo vieron.", 1.08),
 ("B", "Con todo adentro: la isla, el autobús y tú.", "Con todo adentro: la isla, el autobús y tú.", 1.06),
 ("C", "Solo quedó un círculo negro. Y nada más.", "Solo quedó un círculo negro. Y nada más.", 1.06),
 ("D", "Pasó una hora, pasó la noche… y seguía igual.", "Pasó una hora, pasó la noche... y seguía igual.", 1.02),
 ("E", "Pero cuando apareció el hoyo, siete millones lo veían a la vez.", "Pero cuando apareció el hoyo, siete millones lo veían a la vez.", 1.04),
 ("F", "¿Por qué borrar tu propio juego? Para estrenar otro mapa.", "¿Por qué borrar tu propio juego? Para estrenar otro mapa.", 1.0),
 ("G", "Día y medio después, del hoyo salió una isla nueva.", "Día y medio después, del hoyo salió una isla nueva.", 1.08),
 ("H", "Por eso Fortnite se tragó su propio mapa.", "Por eso Fornait se tragó su propio mapa.", 1.06),
]
preparar(SEG)
motor.SUBS["claves"] = ["mapa", "millones", "autobús", "tú", "negro", "noche", "igual", "siete", "estrenar", "nueva"]
GANCHO["texto"] = "SE TRAGÓ SU MAPA"; GANCHO["resalta"] = ["MAPA"]; GANCHO["y"] = 330

AMA, ROSA, CIAN, LIMA = hx("FFE53B"), hx("FF6FB0"), hx("3FE3FF"), hx("6BF178")
CHIP_Y = 470
HX, HY, HR = 560, 880, 400                                    # el hoyo: mismo lugar y tamaño en A, B, C, F, G, H
IX, IY, IT = 600, 1330, 740                                   # la isla del cuadro 0
def T(s, p, d=0.0): return tw(s, p) + d - ini(s)
def hoyo(F, t, f=1.0): hoyo_negro(F, HX, HY, HR, t=t, fuerza=f)
def destello(F, u, dur=0.12):
    al = max(0.0, 1 - abs(u) / dur)
    if al > 0: F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(0.85, 0.95, 1, al * 0.85); F.c.paint(); F.c.restore()
def negro(F, al=1.0):
    F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(0, 0, 0.012, al); F.c.paint(); F.c.restore()

def gancho(F, t, lt):
    """cuadro 0: la isla ya a medio romper, jalada por el hoyo"""
    escenario(F, t, "espacio", piso=1500)
    with despedaza(F, lt + 1.3, (IX, IY), (HX, HY), t0=0, dur=3.8, radio=400, hasta=1.0): isla(F, IX, IY, IT, t)
    hoyo(F, t)

def esc_A(F, t, lt, e): gancho(F, t, lt)

def esc_B(F, t, lt, e):
    tb, tu = T(1, "autobús", -0.35), T(1, "tú", -0.3)
    escenario(F, t, "espacio", piso=1500); hoyo(F, t)
    if lt < tb + 1.0:
        with traga(F, lt, (620, 1560), (HX, HY), 400, t0=tb + 0.1, dur=0.8): autobus(F, 620, 1560, 680, t, k=back(lt / 0.35))
    if lt > tu - 0.15:
        with traga(F, lt, (780, 1580), (HX, HY), 420, t0=tu + 0.2, dur=1.4, hasta=0.55):
            persona(F, "civil", 780, 1580, tam=420, t=t, lt=lt - tu, gesto="sorpresa", cara="sorpresa", col=hx("6BD45A"))
    if lt > 0.35: chip(F, 540, CHIP_Y, "EN VIVO", size=96, k=back((lt - 0.35) / 0.3), col=CIAN)

def esc_C(F, t, lt, e):
    tn = T(2, "nada", -0.2)
    negro(F); motor._ESCENARIO[0] = True
    with camara(F, lt, desde=1.0, hasta=1.45, centro=(HX, HY), t0=tn, dur=0.15): hoyo(F, t, max(0.0, 1 - lt / 0.3))
    if lt > tn: destello(F, lt - tn, 0.10)
    control(F, 640, 1450, tam=470, t=t, k=back((lt - 0.7) / 0.35), late=1)
    if lt > tn:                                               # aprieta y nada: el botón parpadea en rojo
        for j in range(3):
            u = ((lt - tn) * 1.6 + j / 3) % 1; F.c.arc(820, 1400, 60 + 160 * u, 0, 6.3); F.c.set_source_rgba(1, 0.3, 0.35, 0.8 * (1 - u)); F.c.set_line_width(10); F.c.stroke()
    if lt > 0.5: chip(F, 540, CHIP_Y, "NADIE PODÍA JUGAR", size=80, k=back((lt - 0.5) / 0.3), col=ROSA)
    destello(F, lt, 0.10)

def pant_negra(f, x, y, w, h, t):
    f.c.rectangle(x, y, w, h); f.c.set_source_rgba(0, 0, 0.01, 1); f.c.fill(); hoyo_negro(f, x + w / 2, y + h * 0.45, w * 0.55, t=t, fuerza=0)
def esc_D(F, t, lt, e):
    d = e["fin"] - e["ini"]; tn = T(3, "noche", -0.2); ts = T(3, "seguía", -0.15); u = min(1, lt / d)
    escenario(F, t, "ciudad", piso=1330)
    pan = lambda f, x, y, w, h: pant_negra(f, x, y, w, h, t)
    if lt < tn:                                               # de día: lo mira y espera
        celular(F, 430, 1560, tam=700, t=t, rot=-0.03, k=back(lt / 0.35), pantalla=pan)
        persona(F, "civil", 820, 1560, tam=500, t=t, lt=lt, gesto="piensa", cara="confundido", col=hx("8B5CF6"))
    elif lt < ts:                                             # de noche: el celular de cerca, sigue igual
        F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(0.02, 0.02, 0.14, 0.7); F.c.paint(); F.c.restore()
        celular(F, 560, 1640, tam=1000, t=t, rot=0.04, pantalla=pan); destello(F, lt - tn, 0.10)
    else:                                                     # otra vez de día: se rinde
        celular(F, 430, 1560, tam=700, t=t, rot=-0.03, pantalla=pan)
        persona(F, "civil", 820, 1560, tam=500, t=t, lt=lt - ts, gesto="sorpresa", cara="triste", col=hx("FF7A5C")); destello(F, lt - ts, 0.10)
    horas = 1 + int(34 * ease(u * 1.05))
    chip(F, 540, CHIP_Y, f"{horas} H", size=96, k=back((lt - 0.1) / 0.3), col=AMA)

def esc_E(F, t, lt, e):
    tm = T(4, "siete", -0.2); n = int(7_000_000 * ease(max(0, (lt - tm) / 1.1))) if lt > tm else 0
    with camara(F, lt, desde=7.0, hasta=1.0, centro=(540, 960), t0=0.3, dur=1.5): muro_pantallas(F, t)
    if lt > tm: chip(F, 540, CHIP_Y, f"{n:,}", size=110, k=back((lt - tm) / 0.3), col=AMA)
    glitch(F, 850, 1690, tam=270, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)

def esc_F(F, t, lt, e):
    tp = T(5, "Para", -0.2); c = F.c
    escenario(F, t, "espacio", piso=1500)
    with camara(F, lt, desde=1.0, hasta=1.9, centro=(HX, HY), t0=0.1, dur=1.2):
        hoyo(F, t, 0.6)
        if lt > tp:                                           # por dentro se asoma algo verde
            al = ease((lt - tp) / 0.6)
            c.save(); c.arc(HX, HY, HR * 0.27, 0, 6.3); c.clip(); isla(F, HX, HY + 70, 300, t, tipo="nueva", a=al); c.restore()
    if lt > tp + 0.3: chip(F, 540, CHIP_Y, "PLAN SECRETO", size=92, k=back((lt - tp - 0.3) / 0.3), col=LIMA)
    glitch(F, 850, 1690, tam=270, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)

def esc_G(F, t, lt, e):
    ts = T(6, "salió", -0.25)
    escenario(F, t, "espacio", piso=1500); hoyo(F, t, 0.5 + 0.5 * min(1, lt / 0.6))
    with traga(F, lt, (IX, IY), (HX, HY), 480, t0=ts, dur=0.9, al_reves=True): isla(F, IX, IY, IT, t, tipo="nueva")
    if lt > ts + 0.2: destellos(F, IX, 1200, t, n=14, rad=420, k=back(min(1, (lt - ts - 0.2) / 0.3)), col=LIMA)
    chip(F, 540, CHIP_Y, "36 HORAS" if lt < ts else "CAPÍTULO 2", size=96, k=back((lt - 0.2) / 0.3), col=CIAN)

def esc_H(F, t, lt, e): gancho(F, t, lt)

def gesto_m(t):
    if t < ini(1): return "wow"
    if ini(3) <= t < ini(4): return "duda"
    if ini(4) <= t < ini(5) + 1.0: return "wow"
    if ini(5) + 1.0 <= t < ini(7): return "feliz"
    return "wow"
usar_gestos(gesto_m)
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDEFGH"}

def sfx():
    r = [("portal", 0.05, 0.14), ("rompe", 1.0, 0.2), ("whoosh", tw(1, "autobús") - 0.2, 0.2), ("whoosh", tw(1, "tú"), 0.16)]
    r += [("boom", ini(2), 0.16), ("tecla", tw(2, "nada"), 0.2), ("tecla", tw(2, "nada") + 0.3, 0.2), ("tecla", tw(3, "hora"), 0.15)]
    r += [("whoosh", ini(4) + 0.3, 0.2), ("magia", tw(4, "siete"), 0.16), ("descarga", tw(5, "Para"), 0.12)]
    r += [("portal", tw(6, "salió") - 0.2, 0.16), ("magia", tw(6, "nueva"), 0.16), ("rompe", ini(7) + 1.0, 0.2)]
    return r

if __name__ == "__main__": producir(ESCENAS, sfx, modo="misterio")
