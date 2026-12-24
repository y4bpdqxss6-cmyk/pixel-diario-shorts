"""Demostración del director de arte, 24 dic 2026 (para los temas que vienen: Apolo 11, Atari en el desierto, romanos, Napoleón).
Nuevo: persona("astronauta"), persona("romano"), persona("general"), cohete() que despega con fuego, humo y temblor,
excavadora() con oruga, cabina, escape y pala, y sonidos "despegue" y "motor_diesel".
ANTES=1 → lo que se podía hacer con el motor de ayer (piloto y helicóptero en vez de astronauta y cohete; coche en vez de excavadora;
soldado y rey en vez de legionario y oficial de 1800)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
SEG = [("A", "Tu cargador es más potente que el Apolo 11.", "Tu cargador es más potente que el Apolo once.", 1.0),
       ("B", "Y aun así, el cohete llegó a la Luna.", "Y aun así, el cohete llegó a la Luna.", 1.0),
       ("C", "Atari enterró sus juegos en el desierto.", "Atari enterró sus juegos en el desierto.", 1.0),
       ("D", "Y Napoleón no era bajito, como un romano.", "Y Napoleón no era bajito, como un romano.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "MÁS QUE EL APOLO 11"; GANCHO["resalta"] = ["APOLO"]; GANCHO["y"] = 300
def esc_A(F, t, lt, e):
    escenario(F, t, "desierto", piso=1420)
    if ANTES:
        helicoptero(F, 700, 1160, 560, t=t, k=entra(lt))
        persona(F, "piloto", 880, 1720, 430, t=t, lt=lt, gesto="saluda", k=entra(lt, 0.25))
    else:
        cohete(F, 680, 1420, 760, t=t, k=entra(lt), fuego=0.25 + 0.2 * math.sin(t * 3))
        persona(F, "astronauta", 880, 1720, 430, t=t, lt=lt, gesto="saluda", k=entra(lt, 0.25))
def esc_B(F, t, lt, e):
    escenario(F, t, "desierto", piso=1420)
    u = min(1.0, max(0.0, (lt - 0.3) / 2.2))
    if ANTES:
        helicoptero(F, 640, 1160 - 900 * u * u, 560, t=t)
    else:
        cohete(F, 640, 1420, 760, t=t, despega=u)
    chip(F, 540, 760, "3, 2, 1…", 100, k=entra(lt, 0.1))
def esc_C(F, t, lt, e):
    escenario(F, t, "desierto", piso=1380)
    for i, (px, py, cc) in enumerate(((880, 1480, "cielo"), (980, 1540, "coral"), (840, 1600, "lima"), (950, 1650, "oro"))):
        cartucho(F, px, py, 190, col=cc, t=t, k=entra(lt, 0.2 + 0.08 * i), flota=0.0)
    xx = 470 + 90 * min(1, lt / 2.5)
    if ANTES:
        coche(F, xx + 40, 1560, 540, t=t, vel=1, k=entra(lt))
    else:
        excavadora(F, xx, 1600, 520, t=t, vel=1, pala=0.2 + 0.4 * max(0, math.sin(lt * 2)), k=entra(lt),
                   quien=lambda f, x, y, tam: persona(f, "civil", x, y, tam, gesto="maneja", t=t))
def esc_D(F, t, lt, e):
    escenario(F, t, "castillo", piso=1420)
    if ANTES:
        persona(F, "soldado", 520, 1700, 470, t=t, lt=lt, k=entra(lt))
        persona(F, "rey", 850, 1700, 470, t=t, lt=lt, gesto="apunta", mira=-1, k=entra(lt, 0.2))
    else:
        persona(F, "romano", 520, 1700, 470, t=t, lt=lt, k=entra(lt))
        persona(F, "general", 850, 1700, 470, t=t, lt=lt, gesto="apunta", mira=-1, k=entra(lt, 0.2), cara="contento")
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D}
def sfx():
    s = [("whoosh", ini(i), 0.16) for i in range(1, 4)]
    if not ANTES: s += [("despegue", ini(1) + 0.2, 0.55), ("motor_diesel", ini(2) + 0.1, 0.4)]
    return s
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
