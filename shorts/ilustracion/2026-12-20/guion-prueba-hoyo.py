"""Prueba del director de arte (20 dic): tomas para "Fortnite se tragó su propio MAPA". Todo genérico e inventado."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
SEG = [("A", "Fortnite se tragó su propio mapa, y millones lo vieron.", "Fornait se tragó su propio mapa, y millones lo vieron.", 1.08),
       ("B", "Con todo adentro: la isla, el autobús y tú.", "Con todo adentro: la isla, el autobús y tú.", 1.06),
       ("C", "Solo quedó un círculo negro. Y nada más.", "Solo quedó un círculo negro. Y nada más.", 1.06),
       ("D", "Pero cuando apareció el hoyo, siete millones lo veían a la vez.", "Pero cuando apareció el hoyo, siete millones lo veían a la vez.", 1.08),
       ("E", "Día y medio después, del hoyo salió una isla nueva.", "Día y medio después, del hoyo salió una isla nueva.", 1.08)]
preparar(SEG)
GANCHO["texto"] = "SE TRAGÓ SU MAPA"; GANCHO["resalta"] = ["MAPA"]; GANCHO["y"] = 330
HX, HY, HR = 560, 900, 400
def T(s, p, d=0): return tw(s, p) + d - ini(s)
def hoyo(F, t, f=1.0): hoyo_negro(F, HX, HY, HR, t=t, fuerza=f)
def esc_A(F, t, lt, e):
    escenario(F, t, "espacio", piso=1500)
    with despedaza(F, lt + 1.15, (560, 1370), (HX, HY), t0=0, dur=3.6, radio=420, hasta=1.0): isla(F, 560, 1370, 800, t)
    hoyo(F, t)
def esc_B(F, t, lt, e):
    tb, tu = T(1, "autobús", -0.3), T(1, "tú", -0.25); escenario(F, t, "espacio", piso=1500); hoyo(F, t)
    if lt < tb + 1.0:
        with traga(F, lt, (560, 1560), (HX, HY), 420, t0=tb + 0.15, dur=0.8): autobus(F, 560, 1560, 700, t, k=back(lt / 0.35))
    if lt > tu - 0.1:
        with traga(F, lt, (760, 1560), (HX, HY), 420, t0=tu, dur=1.6, hasta=0.5): persona(F, "civil", 760, 1560, tam=430, t=t, lt=lt - tu, gesto="sorpresa", cara="sorpresa", col=hx("6BD45A"))
def esc_C(F, t, lt, e):
    F.c.set_source_rgba(0, 0, 0.01, 1); F.c.paint(); motor._ESCENARIO[0] = True; hoyo(F, t, max(0, 1 - lt / 0.25)); control(F, 620, 1480, tam=480, t=t, k=back((lt - 1.0) / 0.35), late=1)
def esc_D(F, t, lt, e):
    tm = T(3, "siete", -0.3)
    with camara(F, lt, desde=7.0, hasta=1.0, centro=(540, 960), t0=0.6, dur=1.5): muro_pantallas(F, t)
def esc_E(F, t, lt, e):
    ti = T(4, "salió", -0.1); escenario(F, t, "espacio", piso=1500); hoyo(F, t)
    with traga(F, lt, (560, 1330), (HX, HY), 500, t0=ti, dur=0.9, al_reves=True): isla(F, 560, 1330, 820, t, tipo="nueva")
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDE"}
if __name__ == "__main__": producir(ESCENAS, lambda: [("portal", 0.1, 0.14), ("whoosh", tw(1, "autobús"), 0.2), ("boom", ini(2), 0.16)])
