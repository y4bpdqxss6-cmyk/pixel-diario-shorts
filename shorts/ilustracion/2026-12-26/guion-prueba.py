"""Demostración del director de arte, 26 dic 2026 (para el Short de esta noche: Street Fighter II, "¿qué pasa si eligen al mismo?").
Nuevo: seleccion() (pantalla de elegir luchador con cursores 1P/2P, choque y X roja), maquinita() (mueble de arcade que se prende
como tele vieja), persona(gesto="guardia") y repinta() (barrido de color con franja de luz), sonidos "cursor", "rechazo" y "prende_tele".
ANTES=1 → lo que se podía hacer con el motor de ayer (cuadrícula de rectángulos a mano, escenario arcade solo, "festeja", cambio de color de golpe).
LISO=1 → sin RETRO (para revisar el dibujo vectorial)."""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", "/home/claude/noticias-bots/shorts"))
os.chdir(os.environ.get("SALIDA_DIR", os.path.dirname(os.path.abspath(__file__))))
import motor
from motor import *
ANTES = bool(os.environ.get("ANTES"))
motor.RETRO["on"] = not os.environ.get("LISO")
SEG = [("A", "Street Fighter II no te dejaba elegir al mismo luchador.", "Strit Fáiter dos no te dejaba elegir al mismo luchador.", 1.0),
       ("B", "Tú apuntabas a tu favorito, y nada.", "Tú apuntabas a tu favorito, y nada.", 1.0),
       ("C", "Pero salió otra versión en las maquinitas.", "Pero salió otra versión en las maquinitas.", 1.0),
       ("D", "Y ahí sí: los dos podían agarrar al mismo.", "Y ahí sí: los dos podían agarrar al mismo.", 1.0),
       ("E", "Uno sale con otros colores.", "Uno sale con otros colores.", 1.0)]
preparar(SEG)
GANCHO["texto"] = "DOS IGUALES: PROHIBIDO"; GANCHO["resalta"] = ["PROHIBIDO"]; GANCHO["y"] = 300
COLS = ["FF5F6E", "3FA7FF", "5CD66B", "F2B33D", "9B6BFF", "FF8A5C", "2FC6B8", "FF6FB0"]
def rejilla_vieja(F, t, lt, sel2=1.0, xr=0.0, k=1.0):
    """lo que se hacía a mano antes: rectángulos de color y dos marcos"""
    c = F.c
    for i in range(8):
        bx, by = 120 + (i % 4) * 215, 760 + (i // 4) * 260
        rrect(c, bx, by, 195, 235, 14); c.set_source_rgba(*hx(COLS[i])[:3], k); c.fill()
        c.arc(bx + 97, by + 100, 48, 0, 6.3); c.set_source_rgba(1, 0.85, 0.7, k); c.fill()
    for cc, m, sel in (((1, 0.9, 0.2), 10, 1.0), ((0.25, 0.9, 1), 2, sel2)):
        bx = 120 + int(sel) % 4 * 215
        rrect(c, bx - m, 760 - m, 195 + 2 * m, 235 + 2 * m, 16); c.set_source_rgba(*cc, k); c.set_line_width(10); c.stroke()
    if xr > 0: chip(F, 540 - 105, 880, "X", 200, col=hx("FF3B4E"), k=xr)
def esc_A(F, t, lt, e):
    escenario(F, t, "arcade", piso=1500)
    if ANTES: rejilla_vieja(F, t, lt, xr=entra(lt, 0.3))
    else: seleccion(F, 540, 1000, 960, sel1=1, sel2=1, t=t, lt=lt, x_roja=entra(lt, 0.3, 0.5) if lt > 0.05 else 1.0, k=1.0)
def esc_B(F, t, lt, e):
    escenario(F, t, "arcade", piso=1500)
    intento = [0.25, 1.05, 1.85]; ult = max([v for v in intento if v <= lt], default=None)
    s2 = 2.0 - (min(1.0, (lt - ult) / 0.25) if ult is not None and lt - ult < 0.25 else 0.0) if ult is not None else 2.0
    if ANTES: rejilla_vieja(F, t, lt, sel2=s2)
    else: seleccion(F, 540, 1000, 960, sel1=1, sel2=1 if ult is not None and lt - ult < 0.5 else 2, t=t, lt=lt, choque=(lt - ult) if ult is not None else None, x_roja=0.6 + 0.4 * (ult is not None))
    chip(F, 540, 640, "2P", 110, col=hx("3FE3FF"), k=entra(lt, 0.1))
def pantalla_sel(F, x0, y0, w, h):
    seleccion(F, x0 + w / 2, y0 + h / 2, w * 0.92, t=F_t[0], lt=F_t[0], sel1=1, sel2=1)
F_t = [0.0]
def esc_C(F, t, lt, e):
    escenario(F, t, "arcade", piso=1560)
    F_t[0] = t
    if ANTES:
        chip(F, 540, 900, "VERSIÓN 2", 110, k=entra(lt, 0.3))
    else:
        maquinita(F, 540, 1640, 1080, col="violeta", encendida=min(1.0, max(0.0, (lt - 0.35) / 1.0)), pantalla=pantalla_sel, t=t, k=entra(lt))
        chip(F, 540, 560, "VERSIÓN 2", 100, k=entra(lt, 0.3))
def peleadores(F, t, lt, col_der="lima", g="guardia"):
    persona(F, "civil", 400, 1640, 440, col="lima", t=t, lt=lt, gesto=g, musculo=1, cara="concentrado")
    persona(F, "civil", 760, 1640, 440, col=col_der, t=t + 0.4, lt=lt, gesto=g, musculo=1, cara="concentrado")
def esc_D(F, t, lt, e):
    mundo_pixel(F, t, lt, lugar="desierto", quien=None, accion="quieto", monedas=False, plataformas=False, hoyos=False, hud=None, piso=1640)
    peleadores(F, t, lt, g="festeja" if ANTES else "guardia")
def esc_E(F, t, lt, e):
    mundo_pixel(F, t, lt, lugar="desierto", quien=None, accion="quieto", monedas=False, plataformas=False, hoyos=False, hud=None, piso=1640)
    p = min(1.0, max(0.0, (lt - 0.3) / 0.9))
    g = "festeja" if ANTES else "guardia"
    persona(F, "civil", 400, 1640, 440, col="lima", t=t, lt=lt, gesto=g, musculo=1, cara="concentrado")
    der = lambda col: (lambda f: persona(f, "civil", 760, 1640, 440, col=col, t=t + 0.4, lt=lt, gesto=g, musculo=1, cara="concentrado"))
    if ANTES: der("cielo" if p > 0.5 else "lima")(F)
    else: repinta(F, der("lima"), der("cielo"), p, 1180, 1660, 640, 880, t=t)
    chip(F, 540, 640, "1P · 2P", 100, k=entra(lt, 0.9))
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E}
def sfx():
    s = [("whoosh", ini(i), 0.16) for i in range(1, 5)]
    if not ANTES: s += [("cursor", ini(0) + 0.1, 0.4)] + [("rechazo", ini(1) + v, 0.4) for v in (0.25, 1.05, 1.85)] + [("prende_tele", ini(2) + 0.35, 0.5), ("magia", ini(4) + 0.3, 0.3)]
    return s
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
