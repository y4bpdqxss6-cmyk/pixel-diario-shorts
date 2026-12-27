"""Demostración del director de arte, 27 dic 2026 (para el Short de esta noche: "Zelda Link's Awakening: ¿Qué pasa si robas en la tienda?").
Nuevo: pantalla_nombre() (pantalla de guardar de 8 bits: el nombre se borra y se escribe letra por letra, selector en la cuadrícula de
letras, cursor) con candado de píxeles que se cierra, persona("tendero") con mandil y paliacate, sonidos "letra8" y "candado".
ANTES=1 → lo que se podía hacer con el motor de ayer (recuadro y chip a mano, tendero = civil). Todo genérico: nada del menú del juego."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
motor.RETRO["on"] = not os.environ.get("LISO")
SEG = [("A", "Zelda Link's Awakening te cambia el nombre si robas en la tienda.", "Zelda Links Awéikening te cambia el nombre si robas en la tienda.", 1.0),
       ("B", "Agarras algo, le das vueltas al tendero, y sales sin pagar.", "Agarras algo, le das vueltas al tendero, y sales sin pagar.", 1.0),
       ("C", "Pero cuando guardas la partida, tu nombre ya no es el tuyo.", "Pero cuando guardas la partida, tu nombre ya no es el tuyo.", 1.0),
       ("D", "Los programadores lo dejaron así, como castigo.", "Los programadores lo dejaron así, como castigo.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "ROBAS Y PIERDES TU NOMBRE"; GANCHO["resalta"] = ["NOMBRE"]; GANCHO["y"] = 300
def caja_vieja(F, nombre, k=1.0, candado=False):
    c = F.c
    rrect(c, 120, 640, 840, 360, 18); c.set_source_rgba(0.05, 0.05, 0.1, k); c.fill_preserve(); c.set_source_rgba(1, 1, 1, k); c.set_line_width(10); c.stroke()
    chip(F, 540, 820, nombre or " ", 130, col=hx("FFFFFF"), k=k)
    if candado: chip(F, 820, 820, "X", 110, col=hx("FFC23A"), k=1.0)
def esc_A(F, t, lt, e):
    escenario(F, t, "tienda", piso=1520)
    persona(F, "explorador", 330 + 40 * lt, 1640, 440, col="lima", t=t, lt=lt, camina=1.0, prop="lupa")
    persona(F, "civil" if ANTES else "tendero", 800, 1620, 440, t=t, lt=lt, mira=-0.8)
    if ANTES: caja_vieja(F, "TU", k=entra(lt, 0.2))
    else: pantalla_nombre(F, 540, 820, 760, antes="TU", despues="TU", p=0.0, t=t, lt=lt, k=entra(lt, 0.2), letras=False)
def esc_B(F, t, lt, e):
    escenario(F, t, "tienda", piso=1520)
    an = lt * 2 * math.pi / 1.5
    persona(F, "civil" if ANTES else "tendero", 560, 1600, 480, t=t, lt=lt, mira=math.sin(lt * 4), cara="sorpresa" if ANTES else "concentrado")
    persona(F, "explorador", 560 + 300 * math.cos(an), 1640 + 60 * math.sin(an), 400, col="lima", t=t, lt=lt, camina=1.0, gesto="corre")
    chip(F, 540, 640, "PRECIO: 980", 100, k=entra(lt, 0.2))
def esc_C(F, t, lt, e):
    mundo_pixel(F, t, lt, lugar="cueva", quien=None, accion="quieto", monedas=False, plataformas=False, hoyos=False, hud=None, piso=1700)
    p = min(1.0, lt / (e["fin"] - e["ini"] - 0.3))
    if ANTES: caja_vieja(F, "TU" if p < 0.35 else "THIEF"[:max(0, int((p - 0.35) / 0.65 * 5.99))], k=1.0)
    else: pantalla_nombre(F, 610, 1000, 640, antes="TU", despues="THIEF", p=p, t=t, lt=lt, k=entra(lt, 0.0, 0.3))
    pass
def esc_D(F, t, lt, e):
    mundo_pixel(F, t, lt, lugar="cueva", quien=None, accion="quieto", monedas=False, plataformas=False, hoyos=False, hud=None, piso=1700)
    cd = min(1.0, max(0.0, (lt - 0.3) / 1.4))
    if ANTES: caja_vieja(F, "THIEF", candado=cd > 0.5)
    else: pantalla_nombre(F, 610, 1000, 640, antes="TU", despues="THIEF", p=1.0, t=t, lt=lt, candado=cd)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D}
def sfx():
    s = [("whoosh", ini(i), 0.16) for i in range(1, 4)]
    if not ANTES:
        d = ini(3) - ini(2) - 0.3
        s += [("letra8", ini(2) + j * 0.35 / 2.999 * d, 0.35) for j in (1, 2)] + [("letra8", ini(2) + (0.35 + 0.65 * i / 5 + 0.01) * d, 0.4) for i in range(5)]
        s += [("candado", ini(3) + 1.0, 0.55)]
    return s
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
