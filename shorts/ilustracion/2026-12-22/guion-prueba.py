"""Demostración del director de arte, 22 dic 2026 (pato real, sala de los 90, ciudad y mirador de día).
ANTES=1 → lo que se podía hacer con el motor de ayer (pájaro amarillo de frente, oficina, tele a mano, ciudad y mirador de noche)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
SEG = [("A", "Un pato que vuela y esquiva la mira.", "Un pato que vuela y esquiva la mira.", 1.0),
       ("B", "La sala donde lo jugabas de niño, con la tele de bulbo.", "La sala donde lo jugabas de niño, con la tele de bulbo.", 1.0),
       ("C", "La ciudad ya también sale de día.", "La ciudad ya también sale de día.", 1.0),
       ("D", "Y la azotea, con el sol arriba.", "Y la azotea, con el sol arriba.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "EL PATO ESQUIVA"; GANCHO["resalta"] = ["ESQUIVA"]; GANCHO["y"] = 300
def tele_a_mano(F, x, y, tam, t):
    c = F.c; rrect(c, x - tam / 2, y - tam * 0.75, tam, tam * 0.75, 20); c.set_source_rgba(*hx("8A5A3A")[:3], 1); c.fill()
    rrect(c, x - tam * 0.42, y - tam * 0.68, tam * 0.62, tam * 0.5, 14); c.set_source_rgba(*hx("6FC8FF")[:3], 1); c.fill()
def esc_A(F, t, lt, e):
    escenario(F, t, "bosque", piso=1300)
    px, py = 540 + 170 * math.sin(lt * 2.2), 900 + 90 * math.sin(lt * 3.7)
    if ANTES: animal(F, px, py + 200, "pajaro", 520, t=t, cara="sorpresa", pixel=10)
    else: animal(F, px, py + 200, "pato_vuela", 620, t=t, cara="sorpresa", pixel=10)
    mx, my = 540 + 220 * math.sin(lt * 1.5 + 1.2), 860 + 120 * math.cos(lt * 1.9)
    mira(F, mx, my, 70, col=hx("FF4D5E"))
    if not ANTES: animal(F, 800, 1560, "pato", 300, t=t, pixel=10, k=entra(lt, 0.3))
def esc_B(F, t, lt, e):
    def pant(F, x0, y0, w, h, t):
        F.c.set_source(lgrad(0, y0, 0, y0 + h, [(0, hx("6FC8FF")), (1, hx("BFEFFF"))])); F.c.paint()
        F.c.rectangle(x0, y0 + h * 0.75, w, h * 0.25); F.c.set_source_rgba(*hx("4FAF5A")[:3], 1); F.c.fill()
        animal(F, x0 + w * 0.5 + w * 0.2 * math.sin(t * 2), y0 + h * 0.6, "pato_vuela", w * 0.45, t=t, pixel=6)
    p1 = lambda F: persona(F, "civil", 600, 1470, 330, t=t, lt=lt, gesto="festeja" if lt > 1.2 else "quieto", col="coral")
    p2 = lambda F: persona(F, "civil", 800, 1470, 330, t=t, lt=lt, cara="enojo" if lt > 1.2 else "concentrado", col="cielo", pelo="largo")
    if ANTES:
        escenario(F, t, "oficina", piso=1250); tele_a_mano(F, 300, 1250, 430, t)
        persona(F, "civil", 620, 1560, 330, t=t, lt=lt, gesto="festeja" if lt > 1.2 else "quieto", col="coral", k=entra(lt, 0.1))
        persona(F, "civil", 840, 1560, 330, t=t, lt=lt, cara="enojo" if lt > 1.2 else "concentrado", col="cielo", pelo="largo", k=entra(lt, 0.1))
    else:
        escenario(F, t, "sala", piso=1250); tele(F, 300, 1250, 430, t=t, pantalla=pant, k=entra(lt))
        sillon(F, 690, 1560, 640, t=t, k=entra(lt, 0.1), quien=[p1, p2])
        pistola_juguete(F, 880, 1390, 200, t=t, dispara=max(0, 1 - (lt % 0.9) * 5) if lt > 0.6 else 0, ang=-0.3, k=entra(lt, 0.3))
    control(F, 590, 1330 if not ANTES else 1420, 150, t=t, late=1, k=entra(lt, 0.3))
def esc_C(F, t, lt, e):
    escenario(F, t, "ciudad" if ANTES else "ciudad_dia", x=200 * lt, piso=1300)
    coche(F, 560, 1520, 640, t=t, tipo="deportivo", k=entra(lt), quien=lambda f, x, y, tam: persona(f, "ladrona", x, y, tam=tam, t=t, gesto="maneja"))
def esc_D(F, t, lt, e):
    escenario(F, t, "mirador" if ANTES else "mirador_dia", piso=1330)
    persona(F, "turista", 700, 1500, 420, t=t, lt=lt, gesto="apunta", k=entra(lt))
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D}
def sfx(): return [("whoosh", ini(i), 0.16) for i in range(1, 4)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
