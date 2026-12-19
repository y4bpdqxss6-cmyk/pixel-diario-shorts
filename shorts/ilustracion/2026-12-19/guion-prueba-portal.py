"""PRUEBA del director de arte (19 dic): portal, figuras de 2002, discoteca, mirador, torres con cables, sobre, camisa y moto, con las tomas del
guion de la cola "GTA VI esconde un portal". No es el Short para publicar (le falta afinar); sirve de ejemplo de cómo usar las funciones nuevas.
Con el motor de ayer (sin portal) dibuja lo que se podía hacer entonces: es el ANTES de la comparación."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
NUEVO = hasattr(motor, "portal")
SEG = [("A", "GTA VI esconde un portal que te manda al año 2002.", "Ge Te A seis esconde un portal que te manda al año dos mil dos.", 1.10),
       ("B", "Lo cruzas, y hasta tú te ves como en un juego viejo.", "Lo cruzas, y hasta tú te ves como en un juego viejo.", 1.08),
       ("C", "Caes en la discoteca de Vice City, con los gráficos de aquella época.", "Caes en la discoteca de Vais Síti, con los gráficos de aquella época.", 1.10),
       ("D", "Pero encontrarlo no es fácil: el primero que lo contó tardó tres días.", "Pero encontrarlo no es fácil: el primero que lo contó tardó tres días.", 1.10),
       ("E", "La pista está en la luz: doce subestaciones, cada una con un botón.", "La pista está en la luz: doce subestaciones, cada una con un botón.", 1.10),
       ("F", "En el orden correcto, escriben un truco del juego viejo… y te llega un mensaje.", "En el orden correcto, escriben un truco del juego viejo, y te llega un mensaje.", 1.10),
       ("G", "De regreso traes una camisa y una moto de 2002.", "De regreso traes una camisa y una moto de dos mil dos.", 1.08)]
preparar(SEG)
GANCHO["texto"] = "GTA VI TIENE UN PORTAL"; GANCHO["resalta"] = ["PORTAL"]; GANCHO["y"] = 470
motor.SUBS["claves"] = ["portal", "2002", "viejo", "discoteca", "época", "fácil", "días", "luz", "botón", "truco", "mensaje", "camisa", "moto"]
PX, PY = 620, 1080
def aros(F, t):                                                # lo que se podía antes: aros a mano
    c = F.c
    for i in range(6): c.save(); c.translate(PX, PY); c.scale(1, 1.3); c.arc(0, 0, 260 - i * 42, 0, 6.3); c.restore(); c.set_source_rgba(*(hx("FF6FB0") if i % 2 == 0 else hx("3A1280"))); c.fill()
    F.g.arc(PX, PY, 260, 0, 6.3); F.g.set_source_rgba(1, 0.4, 0.8, 0.25); F.g.fill()
def esc_A(F, t, lt, e):
    escenario(F, t, "ciudad" if lt < 1.7 else "playa", piso=1330)
    if not NUEVO: aros(F, t); persona(F, "ladron", 800, 1440, tam=520, t=t, lt=lt + 1, gesto="sorpresa", cara="sorpresa"); return
    portal(F, PX, PY, 250, t=t + 1, capa="atras")
    with traga(F, 9 if lt < 2.2 else lt - 2.2, (800, 1440), (PX, PY), 520, t0=0, dur=0.7, hasta=(0.40 + 0.03 * math.sin(t * 5)) if lt < 2.2 else 1.0): persona(F, "ladron", 800, 1440, tam=520, t=t, lt=lt + 1, gesto="sorpresa", cara="sorpresa", prop=False)
    portal(F, PX, PY, 250, t=t + 1, capa="frente")
    al = max(0, 1 - abs(lt - 1.7) / 0.14)
    if al > 0: F.c.set_source_rgba(1, 0.85, 1, al); F.c.paint()
def esc_B(F, t, lt, e):
    escenario(F, t, "playa", piso=1330)
    if not NUEVO: aros(F, t); persona(F, "ladron", 600, 1450, tam=560, t=t, lt=lt, gesto="quieto", cara="sorpresa"); return
    portal(F, PX, PY, 250, t=t + 1)
    with bloques(F, t) as q:
        with traga(F, lt, (560, 1450), (PX, PY), 560, t0=0.15, dur=0.7, al_reves=True): persona(F, "ladron", 560, 1450, tam=560, t=q, lt=lt - 1.0, gesto="sorpresa" if 1.0 < lt < 2.4 else "quieto", cara="sorpresa" if lt < 2.4 else "feliz", prop=False)
    if lt > 1.2: chip(F, 540, 420, "VERSIÓN RETRO", size=76, k=back((lt - 1.2) / 0.35))
def esc_C(F, t, lt, e):
    gente = ((250, 1400, 400, "turquesa", "civil", 0.0), (860, 1410, 420, "lima", "civil", 0.7), (560, 1470, 520, None, "ladron", 0.3))
    if not NUEVO: escenario(F, t, "arcade", piso=1330); [persona(F, o, x, y, tam=m, t=t, lt=lt + d, gesto="festeja", col=cc, prop=False) for x, y, m, cc, o, d in gente]; return
    with camara(F, lt, desde=1.9, hasta=1.0, centro=(540, 300), t0=0.0, dur=1.0):
        with bloques(F, t) as q: escenario(F, q, "discoteca", piso=1290); [persona(F, o, x, y, tam=m, t=q, lt=q + d, gesto="baila", col=cc, prop=False) for x, y, m, cc, o, d in gente]
    if lt > 1.5: chip(F, 540, 470, "24 AÑOS ATRÁS", size=72, k=back((lt - 1.5) / 0.35))
def esc_D(F, t, lt, e):
    d = 1 + min(2, int(lt / 1.35)); escenario(F, t, ("mirador", "playa", "autopista")[d - 1] if NUEVO else "ciudad", piso=1330)      # cada día, otro lugar
    persona(F, "civil" if NUEVO else "explorador", 640, 1450, tam=540, t=t, lt=lt, gesto="sostiene", cara="confundido" if lt < 2.7 else "contento", **({"prop": "lupa"} if NUEVO else {}))
    chip(F, 540, 430, f"DÍA {d}", size=100, k=back((lt % 1.35) / 0.3) if lt < 4.0 else 1)
TORRES = ((330, 1200, 430), (625, 1300, 560), (920, 1200, 430))
def esc_E(F, t, lt, e):
    if NUEVO:                                                  # primero el botón de cerca; luego la cámara se abre y se ven todas
        with camara(F, lt, desde=2.3, hasta=1.0, centro=(330, 1230), t0=1.5, dur=0.45):
            escenario(F, t, "mirador", piso=1330); helicoptero(F, 780 - 60 * lt, 790, tam=330, t=t, faro=1); pr = [ease((lt - 0.8 - 0.9 * i) / 0.3) for i in range(3)]
            pt = [torre_electrica(F, x, y + 100, tam=m, t=t, luz=pr[i], k=1) for i, (x, y, m) in enumerate(TORRES)]
            for i in range(2): cable(F, *pt[i], *pt[i + 1], t=t, p=ease((lt - 1.3 - 0.9 * i) / 0.4))
    else:
        escenario(F, t, "ciudad", piso=1330); helicoptero(F, 780 - 60 * lt, 800, tam=330, t=t, faro=1)
        for x, y, m in TORRES: F.c.move_to(x - 70, y + 100); F.c.line_to(x, y + 100 - m); F.c.line_to(x + 70, y + 100); F.c.set_source_rgba(*hx("FFC83A")); F.c.set_line_width(14); F.c.stroke()
    n = int(max(0, min(12, (lt - 0.5) / 0.22))); chip(F, 540, 430, f"{n}/12", size=100)
def esc_F(F, t, lt, e):
    if lt < 2.4:
        escenario(F, t, "mirador" if NUEVO else "ciudad", piso=1330)
        with camara(F, lt, desde=2.6, hasta=1.0, centro=(560, 1330), t0=0.2, dur=1.3):
            for i, (x, y, m) in enumerate(TORRES):
                if NUEVO: torre_electrica(F, x, y + 130, tam=m * 1.1, t=t, luz=1, letra="ABC"[i] if i != 1 else "R")
                else: chip(F, x, y, "ARC"[i], size=100)
        return
    escenario(F, t, "oficina", piso=1330)
    celular(F, 560, 1500, tam=800, t=t, vibra=1 if lt < 3.2 else 0, pantalla=(lambda F, x, y, w, h: (F.c.set_source(lgrad(0, y, 0, y + h, [(0, hx("3A1C9E")), (1, hx("FF5FA8"))])), F.c.paint(), sobre(F, x + w / 2, y + h * 0.55, tam=w * 0.74, t=t, abre=(lt - 3.0) / 0.5, k=entra(lt, 2.5)))) if NUEVO else None)
def esc_G(F, t, lt, e):
    escenario(F, t, "playa", piso=1330); dy, ax, ay = cae(lt, 0.7, alto=900)
    persona(F, "ladron", 330 if NUEVO else 560, 1430, tam=470, t=t, lt=lt, gesto="festeja", cara="contento", prop=False)
    if NUEVO:
        if lt > 0.7: moto(F, 730, 1540 - dy, tam=560, t=t)
        with aparece(F, lt, 800, 930, t0=0.15, modo="cae"): camisa(F, 800, 930, tam=310, t=t)
    chip(F, 540, 420, "TE LAS QUEDAS", size=76, k=back((lt - 1.6) / 0.3) if lt > 1.6 else 0.001)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G}
def sfx():
    v = [("boom", 1.7, 0.25)]
    if NUEVO: v += [("portal", 0.0, 0.16), ("portal", ini(1) - 0.2, 0.14), ("ritmo", ini(2) + 0.1, 0.12), ("ritmo", ini(2) + 2.1, 0.10)] + [("descarga", ini(4) + 0.8 + 0.9 * i, 0.10) for i in range(3)] + [("mensaje", ini(5) + 2.6, 0.14), ("boom", ini(6) + 1.25, 0.2)]
    return v
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
