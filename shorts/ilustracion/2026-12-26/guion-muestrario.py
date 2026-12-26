"""Muestrario 26 dic: todo lo nuevo junto y en movimiento (seleccion, maquinita, guardia, repinta, naipes). LISO=1 sin RETRO."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
motor.RETRO["on"] = not os.environ.get("LISO")
SEG = [("A", "Todo lo nuevo de hoy, junto y en movimiento, para los próximos Shorts.", "Todo lo nuevo de hoy, junto y en movimiento, para los próximos Shorts.", 1.0)]
preparar(SEG); GANCHO["on"] = False; motor.SUBS["on"] = False
def esc_A(F, t, lt, e):
    escenario(F, t, "arcade", piso=1640)
    seleccion(F, 540, 560, 760, sel1=1, sel2=int(lt * 1.2) % 8, t=t, lt=lt, x_roja=0.5 + 0.5 * math.sin(t * 2) if int(lt * 1.2) % 8 == 1 else 0.0)
    maquinita(F, 250, 1640, 760, col="cielo", encendida=min(1, lt / 1.2), t=t)
    naipes(F, 820, 1120, 260, abre=0.5 + 0.5 * math.sin(t * 1.5), t=t)
    persona(F, "civil", 620, 1660, 300, col="lima", gesto="guardia", t=t, lt=lt, musculo=1)
    p = (lt % 2.0) / 1.4
    der = lambda col: (lambda f: persona(f, "civil", 880, 1660, 300, col=col, gesto="guardia", t=t, lt=lt, musculo=1))
    repinta(F, der("lima"), der("cielo"), p, 1320, 1670, 800, 960, t=t)
ESCENAS = {"A": esc_A}
if __name__ == "__main__": producir(ESCENAS, lambda: [], modo="aventura")
