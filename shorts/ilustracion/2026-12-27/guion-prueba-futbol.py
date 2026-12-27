"""Demostración del director de arte, 27 dic 2026 (para el Short del 29: "Winning Eleven tenía un Roberto LARCOS").
Nuevo: tarjeta_jugador() (tarjeta de menú inventada con letras que brillan y cambian de lugar), escenario("cancha") (estadio de noche),
balon(), persona("futbolista") con número (motor.DORSAL), alineacion() y sello(); sonidos "sello", "silbato" y "tribuna".
ANTES=1 → lo que se podía hacer con el motor de ayer (rectángulos y chips a mano, pasto liso). Todo genérico: sin escudos, marcas ni uniformes reales."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
if not ANTES: motor.DORSAL["n"] = "6"
SEG = [("A", "Winning Eleven tenía a Roberto Larcos, y no es error de dedo.", "Uíning Ileven tenía a Roberto Larcos, y no es error de dedo.", 1.0),
       ("B", "Mira la lista: el mismo lateral, el mismo cañonazo, otro nombre.", "Mira la lista: el mismo lateral, el mismo cañonazo, otro nombre.", 1.0),
       ("C", "Y a una selección entera le pusieron números.", "Y a una selección entera le pusieron números.", 1.0),
       ("D", "El problema: el juego no tenía permiso para usar los nombres reales.", "El problema: el juego no tenía permiso para usar los nombres reales.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "SE LLAMABA LARCOS"; GANCHO["resalta"] = ["LARCOS"]; GANCHO["y"] = 300
def pasto_viejo(F, t):
    c = F.c; c.set_source_rgb(*hx("10183A")[:3]); c.paint()
    c.rectangle(0, 1250, W, H - 1250); c.set_source_rgb(*hx("2E9E4C")[:3]); c.fill()
    c.move_to(540, 1250); c.line_to(540, H); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(8); c.stroke()
def tarjeta_vieja(F, t, lt, nombre="R. LARCOS", k=1.0):
    c = F.c
    rrect(c, 320, 570, 560, 780, 30); c.set_source_rgba(0.75, 0.78, 0.85, k); c.fill()
    rrect(c, 345, 595, 510, 730, 24); c.set_source_rgba(0.08, 0.1, 0.3, k); c.fill()
    persona(F, "civil", 600, 1150, 380, col="cielo", t=t, lt=lt)
    chip(F, 600, 1240, nombre, 90, k=k)
def esc_A(F, t, lt, e):
    if ANTES: pasto_viejo(F, t); tarjeta_vieja(F, t, lt, k=entra(lt, 0.1))
    else: escenario(F, t, "cancha", piso=1250); tarjeta_jugador(F, 600, 960, 560, t=t, lt=lt, k=entra(lt, 0.1, 0.4))
def esc_B(F, t, lt, e):
    cm = 0.5 - 0.5 * math.cos(min(2, lt / 0.9) * math.pi) if lt < 1.8 else 0.0
    if ANTES: pasto_viejo(F, t); tarjeta_vieja(F, t, lt, nombre="R. CARLOS" if cm > 0.5 else "R. LARCOS")
    else:
        escenario(F, t, "cancha", piso=1250); tarjeta_jugador(F, 600, 960, 560, t=t, lt=lt, cambia=cm)
        u = max(0.0, (lt - 1.9) / 0.8)
        if u > 0: balon(F, 860 - 700 * u, 1560 - 900 * u + 1200 * u * u, 120, t=t, gira=2, estela=(-700, -900 + 2400 * u), sombra_y=1640)
    chip(F, 540, 560, "DEFENSA · 6", 90, k=entra(lt, 0.2))
def esc_C(F, t, lt, e):
    p = min(1.0, lt / 2.2)
    if ANTES:
        pasto_viejo(F, t)
        for i in range(int(p * 11) + 1): chip(F, 540, 560 + i * 70, f"{i + 1:03d}", 60)
    else: escenario(F, t, "cancha", piso=1250); alineacion(F, 640, 560, 640, p=p, t=t, k=entra(lt, 0.0, 0.3), resalta=5)
def esc_D(F, t, lt, e):
    if ANTES:
        pasto_viejo(F, t); carpeta(F, 560, 1350, 560, texto="LICENCIA", abre=min(1, lt / 0.6), t=t)
        if lt > 1.0: chip(F, 560, 1050, "SIN PERMISO", 100, col=hx("FF3B4E"))
    else:
        escenario(F, t, "cancha", piso=1250); carpeta(F, 560, 1350, 560, texto="LICENCIA", abre=min(1, lt / 0.6), t=t)
        sello(F, 580, 1060, 620, "SIN PERMISO", p=max(0.0, (lt - 0.6) / 1.4), t=t)
        persona(F, "futbolista", 880, 1640, 380, t=t, lt=lt, cara="sorpresa", gesto="sorpresa" if lt > 1.1 else "quieto", mira=-0.7)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D}
def sfx():
    s = [("whoosh", ini(i), 0.16) for i in range(1, 4)]
    if not ANTES: s += [("tribuna", ini(0), 0.22), ("silbato", ini(1) + 1.9, 0.3), ("sello", ini(3) + 0.6 + 0.35 * 1.4, 0.6)]
    return s
if __name__ == "__main__": producir(ESCENAS, sfx, modo="epico")
