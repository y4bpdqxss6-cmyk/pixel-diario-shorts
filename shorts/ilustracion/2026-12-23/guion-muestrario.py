"""Muestrario del director de arte, 23 dic 2026: lo nuevo junto y en movimiento (liso, sin RETRO)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
SEG = [("A", "Caballo, jinete, cuaderno y humo.", "Caballo, jinete, cuaderno y humo.", 1.0), ("B", "Todo lo nuevo, junto.", "Todo lo nuevo, junto.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "LO NUEVO"; GANCHO["resalta"] = ["NUEVO"]; GANCHO["y"] = 300
def todo(F, t, lt):
    escenario(F, t, "bosque", piso=1330)
    cuaderno(F, 300, 760, 420, t=t, p=min(1, (lt % 3) / 2), rot=-0.08, dibujo=lambda f: animal(f, 300, 900, "caballo", 300, t=t))
    animal(F, 800, 820, "caballo", 360, t=t, cara="contento", voltea=True)
    humo(F, 820, 1000, t, fuerza=0.8, calor=0.5, ancho=0.7)
    sombra_de(F, lambda f: animal(f, 560, 1500, "cocodrilo", 480, t=t), 560, 1500, a=0.6, largo=0.55)
    monta(F, 560, 1500, 600, "caballo", "plomero", t=t, lt=lt, camina=1)
def esc_A(F, t, lt, e): todo(F, t, lt)
def esc_B(F, t, lt, e): todo(F, t, lt + 2)
ESCENAS = {"A": esc_A, "B": esc_B}
def sfx(): return [("galope", 0.3, 0.5), ("galope", 1.6, 0.5)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
