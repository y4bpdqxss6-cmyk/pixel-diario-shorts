"""Muestrario del director de arte, 22 dic 2026: todo lo nuevo junto y en movimiento."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
SEG = [("A", "Todo lo nuevo, junto.", "Todo lo nuevo, junto.", 1.0), ("B", "Pato, sala, tele y sillón.", "Pato, sala, tele y sillón.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "LO NUEVO"; GANCHO["resalta"] = ["NUEVO"]; GANCHO["y"] = 300
def todo(F, t, lt, px=0):
    escenario(F, t, "sala", piso=1250)
    tele(F, 290, 1250, 400, t=t, k=entra(lt))
    sillon(F, 700, 1580, 600, t=t, k=entra(lt, 0.1), quien=[lambda F: persona(F, "civil", 620, 1495, 300, t=t, lt=lt, gesto="festeja", col="coral"),
                                                      lambda F: persona(F, "civil", 800, 1495, 300, t=t, lt=lt, cara="enojo", col="cielo", pelo="largo")])
    pistola_juguete(F, 870, 1410, 180, t=t, dispara=max(0, 1 - (lt % 0.8) * 5), ang=-0.3)
    animal(F, 300 + 520 * ((lt * 0.35) % 1), 760, "pato_vuela", 380, t=t, cara="sorpresa")
    animal(F, 420, 1720, "pato", 280, t=t, camina=1, voltea=True)
def esc_A(F, t, lt, e): todo(F, t, lt)
def esc_B(F, t, lt, e): todo(F, t, lt + 2)
ESCENAS = {"A": esc_A, "B": esc_B}
def sfx(): return []
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
