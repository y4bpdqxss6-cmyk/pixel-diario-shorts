"""Muestrario del director de arte, 24 dic 2026: lo nuevo junto y en movimiento."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
SEG = [("A", "Astronauta, romano, general, cohete y excavadora.", "Astronauta, romano, general, cohete y excavadora.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "LO NUEVO"; GANCHO["resalta"] = ["NUEVO"]; GANCHO["y"] = 300
def esc_A(F, t, lt, e):
    escenario(F, t, "desierto", piso=1330)
    cohete(F, 830, 1330, 560, t=t, fuego=0.6, despega=max(0, (lt - 2.0) / 2.5))
    persona(F, "astronauta", 200, 1300, 320, t=t, lt=lt, gesto="saluda")
    persona(F, "romano", 430, 1300, 320, t=t, lt=lt, gesto="festeja")
    excavadora(F, 520, 1840, 480, t=t, vel=1, pala=0.5 + 0.5 * math.sin(t * 2), quien=lambda f, x, y, tam: persona(f, "civil", x, y, tam, gesto="maneja", t=t))
    persona(F, "general", 920, 1860, 300, t=t, lt=lt, gesto="apunta", mira=-1, cara="contento")
ESCENAS = {"A": esc_A}
def sfx(): return [("motor_diesel", 0.3, 0.4), ("despegue", 2.0, 0.5)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
