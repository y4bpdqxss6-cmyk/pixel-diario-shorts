"""Muestrario del director de arte, 21 dic 2026: complexiones de persona(), hamburguesa(), pesa(), calendario(), lluvia() y escenarios de día."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
if os.environ.get("RETRO_TEST"): motor.RETRO["on"] = True
SEG = [("A", "Flaco, normal, gordo y con músculo.", "Flaco, normal, gordo y con músculo.", 1.0),
       ("B", "Y ahora también llueve de día.", "Y ahora también llueve de día.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "LO NUEVO"; GANCHO["resalta"] = ["NUEVO"]; GANCHO["y"] = 420
def esc_A(F, t, lt, e):
    escenario(F, t, "playa_dia", piso=1300)
    for i, (x, cu, mu, ofi, ge, ca) in enumerate(((330, -1, 0, "turista", "saluda", "feliz"), (560, 0, 0, "ladrona", "quieto", "contento"), (790, 1, 0, "ladron", "come", "feliz"), (680, 0, 1, "policia", "levanta", "concentrado"))):
        yy = 1250 if i < 3 else 1560
        persona(F, ofi, x if i < 3 else 760, yy, 360, t=t, lt=lt, cuerpo=cu, musculo=mu, gesto=ge, cara=ca, prop="hamburguesa" if ge == "come" else False, k=entra(lt, 0.15 * i))
def esc_B(F, t, lt, e):
    escenario(F, t, "autopista_dia", x=500 * lt, piso=1300)
    lluvia(F, t, fuerza=1.0, piso=1300)
    hamburguesa(F, 360, 1250, 300, t=t, n=2, mordida=1 + int(lt * 1.5) % 3, bambolea=0.5, k=entra(lt))
    pesa(F, 780, 1300, 380, t=t, tipo="barra", col="rojo", sube=0.5 - 0.5 * math.cos(lt * 3), k=entra(lt, 0.15))
    pesa(F, 760, 1560, 240, t=t, tipo="mancuerna", col="cielo", k=entra(lt, 0.3))
    calendario(F, 760, 820, 260, t=t, dia=5, hojas=lt * 1.2, col="verde", k=entra(lt, 0.2))
    persona(F, "civil", 420, 1600, 320, t=t, lt=lt, cara="cansado", cuerpo=0.5, k=entra(lt, 0.4))
ESCENAS = {"A": esc_A, "B": esc_B}
def sfx(): return [("whoosh", 0.0, 0.16), ("whoosh", ini(1), 0.16)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
