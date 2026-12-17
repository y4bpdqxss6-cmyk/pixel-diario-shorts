"""PRUEBA del director de arte (17 dic): de_cabeza(), etiqueta(), escritorio(), chat(), zombi, animales que caminan. No es un Short para publicar."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
SEG = [("A", "Este cerdo está de cabeza.", "Este cerdo está de cabeza.", 1.06),
       ("B", "Una vaca, una oveja y hasta un zombi: todos patas arriba.", "Una vaca, una oveja y hasta un zombi: todos patas arriba.", 1.06),
       ("C", "Y siguen caminando igual, como si no pasara nada.", "Y siguen caminando igual, como si no pasara nada.", 1.08),
       ("D", "Solo necesitas una etiqueta con este nombre.", "Solo necesitas una etiqueta con este nombre.", 1.06),
       ("E", "Es la broma de uno de los que programan el juego.", "Es la broma de uno de los que programan el juego.", 1.06),
       ("F", "En internet siempre salía volteado.", "En internet siempre salía volteado.", 1.06)]
preparar(SEG)
GANCHO["texto"] = "PRUEBA DE CABEZA"; GANCHO["resalta"] = ["CABEZA"]; GANCHO["y"] = 530
AMA = hx("FFE53B"); CIAN = hx("3FE3FF"); PISO = 1330
def esc_A(F, t, lt, e):
    escenario(F, t, "bosque", piso=PISO)
    with de_cabeza(F, None, 540, 1400, 640): animal(F, 540, 1400, "cerdo", tam=640, t=t, cara="sorpresa")
def esc_B(F, t, lt, e):
    escenario(F, t, "castillo", piso=PISO)
    for i, (w, x) in enumerate((("vaca", 215), ("oveja", 550), ("zombi", 880))):
        t0 = tw(1, w) - 0.15 - e["ini"]
        if lt < t0: continue
        dy = cae(lt, t0, alto=700, dur=0.3)[0]
        with de_cabeza(F, lt, x, 1290 - dy, 330, t0=t0 + 0.35, dur=0.4):
            if w == "zombi": persona(F, "zombi", x, 1290 - dy, tam=360, t=t, gesto="zombi", cara="confundido")
            else: animal(F, x, 1290 - dy, w, tam=320, t=t, cara="sorpresa")
    chip(F, W / 2, 450, "3 DE 3", 110, col=AMA, k=back((lt - 1.9) / 0.3))
def esc_C(F, t, lt, e):
    escenario(F, t, "bosque", x=300 * lt, piso=PISO)
    for i, (n, x) in enumerate((("gallina", 190), ("lobo", 540), ("conejo", 890))):
        y = 1290 - 26 * abs(math.sin(t * 8 + i))
        with de_cabeza(F, None, x, y, 330): animal(F, x, y, n, tam=330, t=t)
    chip(F, W / 2, 450, "NO LES DUELE", 96, col=CIAN, k=back((lt - 0.2) / 0.3))
def esc_D(F, t, lt, e):
    escenario(F, t, "arcade", piso=PISO)
    etiqueta(F, 540, 1010, tam=900, texto="DINNERBONE", p=(lt - 0.5) / 1.0, t=t, k=entra(lt), clave=True, brilla=ease((lt - 1.5) / 0.3))
    chip(F, W / 2, 450, "10 LETRAS", 110, col=AMA, k=back((lt - 1.5) / 0.3))
def esc_E(F, t, lt, e):
    with camara(F, lt, desde=2.0, hasta=1.0, centro=(470, 1000), t0=0.2, dur=1.0):
        escenario(F, t, "oficina", piso=PISO)
        escritorio(F, 540, 1400, tam=860, t=t, quien=lambda f, x, y, s: persona(f, "programador", x, y, tam=s, t=t, gesto="teclea"), volteado=(lt - 1.5) / 0.5)
def esc_F(F, t, lt, e):
    escenario(F, t, "espacio", piso=PISO)
    chat(F, 540, 1010, t=t, lt=lt, retrato=lambda f, x, y, s: persona(f, "programador", x, y, tam=s, t=t), giro=(lt - 0.7) / 0.5, k=entra(lt))
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F}
def sfx(): return [("tecla", ini(3) + 0.5 + 0.1 * i, 0.16) for i in range(10)] + [("salto", ini(4) + 1.5, 0.12)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
