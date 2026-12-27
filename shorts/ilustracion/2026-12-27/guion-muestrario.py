"""Muestrario 27 dic: todo lo nuevo junto y en movimiento (pantalla_nombre, candado, tendero, futbolista, tarjeta_jugador, cancha, balon, sello, alineacion)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
motor.DORSAL["n"] = "9"
SEG = [("A", "Todo lo nuevo de hoy, junto y en movimiento, para los próximos Shorts.", "Todo lo nuevo de hoy, junto y en movimiento, para los próximos Shorts.", 1.0)]
preparar(SEG); GANCHO["on"] = False; motor.SUBS["on"] = False
def esc_A(F, t, lt, e):
    escenario(F, t, "cancha", piso=1250)
    tarjeta_jugador(F, 270, 560, 360, t=t, lt=lt, cambia=0.5 - 0.5 * math.cos(lt * 2.2))
    pantalla_nombre(F, 780, 560, 470, antes="TU", despues="THIEF", p=min(1, (lt % 3.2) / 2.2), t=t, lt=lt, letras=True, candado=max(0, (lt % 3.2) - 2.2))
    alineacion(F, 780, 900, 420, p=min(1, lt / 2.5), t=t, resalta=int(lt * 2) % 11)
    sello(F, 300, 1000, 380, "SIN PERMISO", p=(lt % 2.4) / 2.0, t=t)
    u = (lt % 1.2) / 1.2; balon(F, 450 + 120 * math.sin(lt * 1.5), 1600 - 380 * 4 * u * (1 - u), 110, t=t, gira=1.5, sombra_y=1660)
    persona(F, "futbolista", 640, 1680, 380, t=t, lt=lt, gesto="festeja" if int(lt) % 2 else "corre", camina=1)
    persona(F, "tendero", 900, 1680, 380, t=t, lt=lt, gesto="saluda")
ESCENAS = {"A": esc_A}
if __name__ == "__main__": producir(ESCENAS, lambda: [], modo="epico")
