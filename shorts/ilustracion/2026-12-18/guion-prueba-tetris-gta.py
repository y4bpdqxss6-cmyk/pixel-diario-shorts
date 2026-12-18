"""PRUEBA del director de arte (18 dic): bolsa, piezas, torre, dado, coches, helicóptero, lancha, policía, ladrones, animales de la costa,
playa, autopista y mar. No es un Short para publicar. Copiar la carpeta a shorts/videos/ de noticias-bots para correrlo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
SEG = [("A", "Este juego nunca te da las piezas al azar.", "Este juego nunca te da las piezas al azar.", 1.08),
       ("B", "Mete las siete en una bolsa y las va sacando.", "Mete las siete en una bolsa y las va sacando.", 1.08),
       ("C", "Por eso la larga siempre llega, tarde o temprano.", "Por eso la larga siempre llega, tarde o temprano.", 1.08),
       ("D", "Y ahora, una persecución en una ciudad tropical.", "Y ahora, una persecución en una ciudad tropical.", 1.08),
       ("E", "En la playa te esperan un cocodrilo y un flamenco.", "En la playa te esperan un cocodrilo y un flamenco.", 1.08),
       ("F", "Y si se escapan por el mar, hay un tiburón.", "Y si se escapan por el mar, hay un tiburón.", 1.08)]
preparar(SEG)
GANCHO["texto"] = "NO ES AL AZAR"; GANCHO["resalta"] = ["AZAR"]; GANCHO["y"] = 480
AMA = hx("FFE53B"); CIAN = hx("3FE3FF"); N7 = ["te", "larga", "cuadro", "ese", "ele", "zeta", "jota"]
def esc_A(F, t, lt, e):
    escenario(F, t, "arcade", piso=1330)
    bx, by = bolsa(F, 600, 1420, tam=640, t=t, sacude=1)
    for i in range(5):
        x, y, r, k = arco((lt + 1.1) % 2.2, 0.42 * i, bx, by + 60, (980, 250, 830, 180, 620)[i], (900, 860, 700, 1120, 760)[i], alto=170, dur=0.8, vueltas=0.5)
        if 0 < k and (lt + 1.1) % 2.2 < 0.42 * i + 1.0: pieza(F, x, y, N7[i], 78, rot=r, t=t, a=min(1, max(0, (0.42 * i + 1.0 - (lt + 1.1) % 2.2) / 0.15)))
def esc_B(F, t, lt, e):
    escenario(F, t, "castillo", piso=1330); n = int(max(0, min(7, (lt - 0.3) / 0.28)))
    bx, by = bolsa(F, 600, 1400, tam=560, t=t, ver=1, piezas=[None] * n + N7[n:], sacude=0.5)
    for i in range(7):
        x, y, r, k = arco(lt, 0.3 + 0.28 * i, bx, by + 40, 170 + (i % 4) * 245 + (110 if i > 3 else 0), 250 + 170 * (i // 4), alto=120, dur=0.35, vueltas=1)
        if k > 0: pieza(F, x, y, N7[i], 52, rot=r, t=t)
def esc_C(F, t, lt, e):
    escenario(F, t, "circuito", piso=1330); c_ = 92
    xh, yb = torre(F, 560, 1420, cel=c_, t=t, limpia=(lt - 1.5) / 0.7)
    if lt < 1.5: dy = cae(lt, 0.7, alto=560, dur=0.5)[0]; pieza(F, xh, yb - 2 * c_ - dy, "larga", c_, rot=math.pi / 2, t=t, brilla=0.6)
    if lt > 1.5: persona(F, "civil", 600, 1420, tam=470, t=t, lt=lt - 1.9, gesto="festeja", cara="contento", k=back((lt - 1.9) / 0.3))
P = lambda of, t, **kw: (lambda f, x, y, s: persona(f, of, x, y, tam=s, t=t, mira=0.6, **kw))
def esc_D(F, t, lt, e):
    escenario(F, t, "autopista", x=900 * lt, piso=1230); helicoptero(F, 330 + 60 * math.sin(t), 830, tam=480, t=t, faro=1)
    coche(F, 700 + 90 * lt, 1290, tam=620, t=t, quien=P("ladron", t, gesto="maneja", prop=False), copiloto=P("ladrona", t, gesto="festeja", cara="contento"))
    coche(F, lerp(-250, 470, ease(lt / 1.6)), 1480, tam=700, tipo="patrulla", t=t, quien=P("policia", t, gesto="maneja", cara="enojo", prop=False))
def esc_E(F, t, lt, e):
    escenario(F, t, "playa", piso=1280, x=60 * lt); animal(F, 330, 1330, "flamenco", tam=420, t=t, k=entra(lt, 0.9), camina=0)
    animal(F, lerp(1300, 790, ease(lt / 1.0)), 1380, "cocodrilo", tam=520, t=t, camina=1 if lt < 1.0 else 0); persona(F, "turista", 545, 1460, tam=330, t=t, lt=lt - 1.2, gesto="sorpresa", cara="sorpresa", k=entra(lt, 0.5), prop=False)
def esc_F(F, t, lt, e):
    escenario(F, t, "mar", x=500 * lt, piso=1200); lancha(F, 600, 1190, tam=760, t=t, quien=P("ladron", t, gesto="maneja", prop=False), copiloto=P("ladrona", t, cara="sorpresa")); billetes(F, t, n=10, y0=720, y1=1250)
    animal(F, lerp(1400, 640, ease((lt - 0.8) / 0.7)), 1620, "tiburon", tam=560, t=t, cara="feliz", voltea=False)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F}
def sfx(): return [("rompe", ini(2) + 1.5, 0.22), ("acelera", ini(3) + 0.1, 0.15), ("sirena", ini(3) + 0.5, 0.07), ("derrape", ini(3) + 1.7, 0.08), ("caja", ini(5) + 0.4, 0.14)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
