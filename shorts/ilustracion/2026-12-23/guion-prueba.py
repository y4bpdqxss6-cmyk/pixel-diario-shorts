"""Demostración del director de arte, 23 dic 2026 (para el Short de esta noche, "Mario 3 iba a dejarte montar un caballo", en RETRO).
Nuevo: animal("caballo") que galopa, monta() (persona montada con silla, estribo y riendas), cuaderno() con dibujo a lápiz que se
va dibujando y luego cobra color, humo(), sombra_de() y sonidos "galope" y "vapor".
ANTES=1 → lo que se podía hacer con el motor de ayer (no había caballo ni forma de montar, ni hoja de cuaderno, ni humo)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
motor.RETRO["on"] = True
SEG = [("A", "Mario 3 iba a dejarte montar un caballo.", "Mario tres iba a dejarte montar un caballo.", 1.0),
       ("B", "Y su sombra tiene otra forma.", "Y su sombra tiene otra forma.", 1.0),
       ("C", "Todo empezó en una hoja, y la consola echaba humo.", "Todo empezó en una hoja, y la consola echaba humo.", 1.0),
       ("D", "Hasta que el dibujo cobró vida.", "Hasta que el dibujo cobró vida.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "MARIO A CABALLO"; GANCHO["resalta"] = ["CABALLO"]; GANCHO["y"] = 300
def jinete(F, t, lt, x=520, y=1290, tam=620, cara="feliz"):
    if ANTES:                                                     # ayer: no había caballo; lo más cercano era un perro caminando al lado
        animal(F, x + 80, y, "perro", tam * 0.55, t=t, camina=1)
        persona(F, "plomero", x - 170, y, tam * 0.7, t=t, lt=lt, camina=1, prop=False)
    else:
        monta(F, x, y, tam, "caballo", "plomero", t=t, lt=lt, camina=1, cara=cara)
def esc_A(F, t, lt, e):
    mundo_pixel(F, t, lt, lugar="dia", quien=None)
    jinete(F, t, lt)
def esc_B(F, t, lt, e):
    mundo_pixel(F, t, lt + 3, lugar="dia", quien=None)
    if not ANTES:
        sombra_de(F, lambda f: animal(f, 560, 1290, "cocodrilo", 560, t=t), 600, 1290, a=min(0.8, lt * 1.2), largo=0.55)
    jinete(F, t, lt + 3, cara="sorpresa" if lt > 0.8 else "feliz")
    chip(F, 540, 520, "¿QUIÉN?", 100, k=entra(lt, 0.3))
def dib(F, t): monta(F, 560, 1180, 470, "caballo", "plomero", t=t, cara="feliz")
def esc_C(F, t, lt, e):
    escenario(F, t, "oficina", piso=1420)
    if ANTES:
        carpeta(F, 560, 980, 620, t=t, abre=min(1, lt), k=entra(lt))
        consola(F, 760, 1620, 380, t=t, k=entra(lt, 0.3))
    else:
        cuaderno(F, 560, 930, 700, t=t, k=entra(lt), p=min(1.0, lt / 2.2), dibujo=lambda f: dib(f, t))
        consola(F, 760, 1640, 380, t=t, k=entra(lt, 0.3))
        humo(F, 760, 1540, t, fuerza=min(1, lt), calor=min(1, lt * 0.8))
def esc_D(F, t, lt, e):
    escenario(F, t, "oficina", piso=1420)
    if ANTES:
        with aparece(F, lt, 560, 1300, 0.1, modo="gira"): animal(F, 560, 1300, "lagartija", 640, t=t)
        persona(F, "plomero", 820, 1420, 420, t=t, lt=lt, gesto="festeja", k=entra(lt, 0.4))
    else:
        u = min(1.0, lt / 0.9)
        cuaderno(F, 560, 930, 700, t=t, p=1.0, color=u, a=1 - max(0, (lt - 1.2) * 2), dibujo=lambda f: dib(f, t))
        if lt > 1.2:
            with aparece(F, lt, 560, 1400, 1.2, modo="gira"): monta(F, 560, 1400, 640, "lagartija", "plomero", t=t, lt=lt, gesto="festeja")
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D}
def sfx():
    s = [("whoosh", ini(i), 0.16) for i in range(1, 4)]
    if not ANTES: s += [("galope", 0.4, 0.5), ("galope", ini(1) + 0.2, 0.4), ("vapor", ini(2) + 0.5, 0.35)]
    return s
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
