"""Guion de PRUEBA del director de arte (15 dic, noche): modo POLÍGONOS + Glitch con entrada, segundo gesto y salida. No se publica."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
if hasattr(motor, "POLIGONOS"): motor.POLIGONOS["on"] = True
SEG = [("A", "Los juegos de 1996 se armaban con triángulos.", "Los juegos de mil novecientos noventa y seis se armaban con triángulos.", 1.05),
       ("B", "Por eso todo tenía picos: el bosque, la espada y hasta la cara del héroe.", "Por eso todo tenía picos: el bosque, la espada y hasta la cara del héroe.", 1.05),
       ("C", "Y los dragones también.", "Y los dragones también.", 1.05)]
preparar(SEG)
GANCHO["on"] = False
def esc_A(F, t, lt, e): escenario(F, t, "desierto"); animal(F, 560, 1400, "zorro" if "zorro" in motor.ANIMAL_COLORES else "perro", tam=520, t=t, k=ease(lt / 0.45) if lt > 0 else 1)
def esc_B(F, t, lt, e):
    escenario(F, t, "bosque"); persona(F, "caballero", 470, 1400, tam=560, t=t, lt=lt, k=ease(lt / 0.4), gesto="sorpresa" if lt > 2.6 else "quieto")
    glitch(F, 850, 1400, tam=270, gesto="duda", t=t, lt=lt - 0.5, texto="¿Con picos?", k=back((lt - 0.5) / 0.35))
def esc_C(F, t, lt, e): escenario(F, t, "tormenta"); animal(F, 560, 1400, "dragon", tam=600, t=t, k=ease(lt / 0.4))
if __name__ == "__main__": producir({"A": esc_A, "B": esc_B, "C": esc_C}, lambda: [], modo="aventura")
