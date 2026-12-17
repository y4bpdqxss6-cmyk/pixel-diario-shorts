"""Short Pixel Diario 2026-12-17 (noche) — Minecraft voltea a quien se llame así (Parte 2). Serie minecraft-nombres 2/2.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-17-2-minecraft-nombre-de-cabeza.md).
Animales reales del motor y personas inventadas: nada de los animales cuadrados, el logo ni los personajes del juego.
Técnica NORMAL (juego moderno). El nombre va escrito exacto ("Dinnerbone"): en el juego importan las mayúsculas.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Minecraft pone de cabeza a casi cualquier animal con este nombre.", "Máincraft pone de cabeza a casi cualquier animal con este nombre.", 1.03),
 ("B", "Un cerdo, una oveja… hasta un zombi: todos patas arriba.", "Un cerdo, una oveja... hasta un zombi: todos patas arriba.", 1.02),
 ("C", "Y siguen caminando igual, como si no pasara nada.", "Y siguen caminando igual, como si no pasara nada.", 1.04),
 ("D", "Solo necesitas una etiqueta, y escribir Dinnerbone, con la D mayúscula.", "Solo necesitas una etiqueta, y escribir Dínerboun, con la de mayúscula.", 1.02),
 ("E", "Pero… ¿por qué justo ese nombre tan raro?", "Pero... ¿por qué justo ese nombre tan raro?", 0.90),
 ("F", "Porque así se hace llamar uno de los que programan el juego.", "Porque así se hace llamar uno de los que programan el juego.", 1.04),
 ("G", "En internet siempre salía volteado, así que en el juego también.", "En internet siempre salía volteado, así que en el juego también.", 1.03),
 ("H", "Por eso Minecraft pone de cabeza a casi cualquier animal con este nombre.", "Por eso Máincraft pone de cabeza a casi cualquier animal con este nombre.", 1.04),
]
preparar(SEG)
motor.SUBS["claves"] = ["cerdo", "oveja", "zombi", "arriba", "igual", "nada", "etiqueta", "dinnerbone", "mayúscula", "raro", "programan", "volteado", "también", "cabeza", "nombre"]
GANCHO["texto"] = "MINECRAFT LOS PONE DE CABEZA"
GANCHO["resalta"] = ["CABEZA"]
GANCHO["y"] = 545

AMA, ROJO, BLA, CIAN, LIMA, ROSA = hx("FFE53B"), hx("FF2E4D"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178"), hx("FF6FB0")
CHIP_Y, PISO = 450, 1270
NOMBRE = "Dinnerbone"          # exacto: con mayúscula solo la D

def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, 1500, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()

def rayos(F, x, y, t, col, a=0.16, n=14):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 0.35)
    for i in range(n):
        an = i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, 1700, an, an + math.pi / n); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill(); c.restore()

def volteado(F, x, y, tipo, tam, t, lt=None, t0=0.0, **kw):
    """animal real (o persona) que cae de cabeza"""
    with de_cabeza(F, lt, x, y, tam, t0=t0, dur=0.42):
        if tipo in OFICIOS: persona(F, tipo, x, y, tam=tam, t=t, lt=t, **kw)
        else: animal(F, x, y, tipo, tam=tam, t=t, **kw)

def parte(F): chip(F, 880, 143, "PARTE 2/2", 40, col=AMA, k=1.0, glow=0.5)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    escenario(F, t, "bosque", x=40 * lt, piso=PISO)
    tn = (tw(7, "este") if final else tw(0, "este")) - 0.1; u = t - tn
    volteado(F, 560, 1345, "cerdo", 530, t, cara="sorpresa" if u < 0 or not final else "feliz")
    g = abs(math.cos(math.pi * min(1, max(0, u) / 0.4)))          # la etiqueta da una vuelta al decir "este nombre"
    etiqueta(F, 655, 1482, tam=590, texto=NOMBRE if final else "?????", t=t, k=1.0 if not final else back((lt + 0.2) / 0.3), clave=final, brilla=(0.5 + 0.5 * math.sin(t * 10)) if u > 0 else 0, rot=0.16 * math.sin(max(0, u) * 14) * math.exp(-3 * max(0, u)))
    parte(F)

def esc_B(F, t, lt, e):
    to, tz, tt = tw(1, "oveja") - 0.2, tw(1, "hasta") - 0.1, tw(1, "todos") - 0.1
    if t < to:
        liso(F, "0B4FA8", "16C0D8"); rayos(F, 540, 1050, t, BLA, 0.13)
        volteado(F, 560, 1345, "cerdo", 530, t, lt=lt, t0=0.02, cara="confundido")
        chip(F, W / 2, CHIP_Y, "EL PRIMERO", 100, col=ROSA, k=back(lt / 0.25))
    elif t < tz:
        u = t - to; liso(F, "5A1FB8", "B23FE0"); rayos(F, 540, 1050, t, AMA, 0.13)
        volteado(F, 290, 1285, "cerdo", 440, t, cara="feliz")
        volteado(F, 765, 1345, "oveja", 500, t, lt=u, t0=0.0, cara="sorpresa")
        chip(F, W / 2, CHIP_Y, "VAN 2", 118, col=AMA, k=back(u / 0.25))
    elif t < tt:
        u = t - tz; escenario(F, t, "cueva", piso=PISO)
        volteado(F, 550, 1350, "zombi", 560, t, lt=u, t0=0.35, gesto="zombi")
        chip(F, W / 2, CHIP_Y, "LOS MONSTRUOS TAMBIÉN", 62, col=LIMA, k=back(u / 0.25))
    else:
        u = t - tt; liso(F, "C21C54", "FF7A2E"); rayos(F, 540, 1050, t, AMA, 0.16)
        b = [26 * abs(math.sin(t * 7 + i)) for i in range(3)]
        volteado(F, 215, 1265 - b[0], "cerdo", 350, t, cara="feliz"); volteado(F, 865, 1265 - b[1], "oveja", 350, t, cara="feliz"); volteado(F, 540, 1360 - b[2], "zombi", 420, t, gesto="festeja")
        chip(F, W / 2, CHIP_Y, "3 DE 3", 125, col=AMA, k=back(u / 0.25))
    parte(F)

def esc_C(F, t, lt, e):
    tc = tw(2, "como") - 0.1
    if t < tc:
        escenario(F, t, "bosque", x=420 * lt, piso=PISO)
        for x, y, q, s in ((205, 1265, "cerdo", 350), (870, 1265, "oveja", 350)): volteado(F, x, y - 16 * abs(math.sin(t * 9 + x)), q, s, t, cara="feliz", camina=1)
        volteado(F, 545, 1365 - 16 * abs(math.sin(t * 9)), "gallina", 350, t, cara="feliz", camina=1)
        chip(F, W / 2, CHIP_Y, "MISMA VELOCIDAD", 80, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        u = t - tc; escenario(F, t, "desierto", x=500 * u, piso=PISO)
        x = lerp(330, 720, min(1, u / max(0.5, e["fin"] - tc)))
        volteado(F, x, 1350 - 18 * abs(math.sin(t * 9)), "vaca", 590, t, cara="feliz", camina=1)
        chip(F, W / 2, CHIP_Y, "SOLO CAMBIA EL DIBUJO", 62, col=AMA, k=back(u / 0.3))
    parte(F)

def esc_D(F, t, lt, e):
    te, tm = tw(3, "escribir") - 0.1, tw(3, "con") - 0.05
    if t < te:
        escenario(F, t, "cueva", piso=PISO)
        dy, ax, ay = cae(lt, 0, alto=600, dur=0.42)
        for i in range(3): roca(F, (160, 900, 560)[i], (1290, 1300, 1330)[i], tam=(260, 280, 520)[i])
        etiqueta(F, 555, 985 - dy, tam=860, texto=" ", p=1, t=t, brilla=0.5 + 0.5 * math.sin(t * 8), rot=-0.12)
        chip(F, W / 2, CHIP_Y, "BÚSCALA EN COFRES", 70, col=AMA, k=back((lt - 0.15) / 0.3))
    elif t < tm:
        u = t - te; liso(F, "0A2A6A", "0FA3B8"); rayos(F, 540, 1000, t, BLA, 0.12)
        p = min(1, u / max(0.4, (tm - te) * 0.8)); n = int(round(p * len(NOMBRE)))
        etiqueta(F, 555, 1000, tam=920, texto=NOMBRE, p=p, t=t, clave=True, brilla=1 if p >= 1 else 0)
        chip(F, W / 2, CHIP_Y, f"{n} DE 10 LETRAS", 92, col=LIMA if n == 10 else CIAN, k=back(u / 0.3))
    else:
        u = t - tm; liso(F, "FFB800", "FF5A1F"); rayos(F, 540, 1010, t, BLA, 0.18)
        c = F.c; z = back(u / 0.3) * (1 + 0.04 * math.sin(t * 8)); c.save(); c.translate(540, 1010); c.rotate(0.07 * math.sin(t * 5)); c.scale(z, z)
        font(c, 640); ex = c.text_extents("D"); c.move_to(-ex.x_advance / 2, 232); c.text_path("D"); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*hx("120818")); c.set_line_width(64); c.stroke_preserve(); c.set_source(lgrad(0, -240, 0, 240, [(0, hx("FF6F8A")), (1, hx("E0143C"))])); c.fill(); c.restore()
        chip(F, W / 2, CHIP_Y, "TAL CUAL", 112, col=BLA, k=back(u / 0.3))
    parte(F)

def esc_E(F, t, lt, e):
    tp = tw(4, "justo") - 0.1
    if t < tp:
        escenario(F, t, "tormenta", piso=PISO)
        with camara(F, lt, desde=1.0, hasta=1.12, centro=(540, 1250), t0=0.1, dur=0.5):
            volteado(F, 480, 1360, "cerdo", 560, t, cara="confundido")
        if lt < 0.5: rayo(F, 930, 330, 820, 1250, p=min(1, lt / 0.12), semilla=int(t * 10) % 4)
    else:
        u = t - tp; liso(F, "8A0F3C", "FF3D5E"); rayos(F, 540, 1000, t, AMA, 0.16)
        g = math.pi * eio((u - 0.35) / 0.5)
        etiqueta(F, 545, 960, tam=930, texto=NOMBRE, t=t, clave=True, rot=g + 0.12 * math.sin(u * 13) * math.exp(-3 * u), brilla=1, cuelga=False)
        chip(F, W / 2, CHIP_Y, "NO ES CASUALIDAD", 78, col=AMA, k=back(u / 0.3))
    glitch(F, 830, 1600, tam=265, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)
    parte(F)

def esc_F(F, t, lt, e):
    tu = tw(5, "uno") - 0.1
    escenario(F, t, "oficina", piso=PISO)
    q = lambda f, x, y, s: persona(f, "programador", x, y, tam=s, t=t, lt=lt, gesto="teclea", cara="feliz")
    with camara(F, lt, desde=2.5, hasta=1.0, centro=(770, 900), t0=max(0.3, tu - e["ini"] - 0.5), dur=0.7):
        escritorio(F, 545, 1370, tam=930, t=t, quien=q, volteado=1.0)
    if t >= tu: chip(F, W / 2, CHIP_Y, "NATHAN ADAMS", 100, col=AMA, k=back((t - tu - 0.2) / 0.3))
    parte(F)

def esc_G(F, t, lt, e):
    ta = tw(6, "así") - 0.12
    if t < ta:
        liso(F, "12105A", "3A5BFF"); rayos(F, 540, 980, t, CIAN, 0.12)
        tv = tw(6, "salía") - e["ini"]
        chat(F, 540, 970, w=890, h=530, t=t, lt=lt + 0.4, nombre=NOMBRE, retrato=lambda f, x, y, s: persona(f, "programador", x, y, tam=s, t=t, lt=t, gesto="saluda", cara="feliz"), giro=min(1, max(0, (lt - tv) / 0.5)))
        chip(F, W / 2, CHIP_Y, "SU FOTO DE PERFIL", 84, col=CIAN, k=back(lt / 0.3))
    else:
        u = t - ta; escenario(F, t, "bosque", x=200 + 60 * u, piso=PISO)
        volteado(F, 500, 1340, "programador", 590, t, lt=u, t0=0.3, gesto="saluda", cara="feliz")
        chip(F, W / 2, CHIP_Y, "HOMENAJE", 108, col=ROSA, k=back(u / 0.3))
    glitch(F, 840, 1640, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)
    parte(F)

def esc_H(F, t, lt, e):
    tm = tw(7, "minecraft") - 0.1
    if t < tm:
        liso(F, "0B5A3A", "19C46A"); rayos(F, 540, 1000, t, AMA, 0.16)
        etiqueta(F, 545, 1000, tam=930 * max(0.1, entra(lt, 0, 0.2)), texto=NOMBRE, t=t, clave=True, brilla=1)
        parte(F)
    else: esc_A(F, t, t - tm, e, final=True)

def gesto_m(t):
    if t < tw(0, "casi") or tw(1, "hasta") <= t < ini(2) or tw(3, "con") <= t < ini(4) or tw(5, "uno") <= t < ini(6): return "wow"
    if ini(4) <= t < tw(5, "uno"): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H}

def sfx():
    te, tm = tw(3, "escribir") - 0.1, tw(3, "con") - 0.05
    return [("boom", 0.04, 0.16), ("magia", tw(0, "este") - 0.1, 0.16), ("salto", ini(1), 0.12), ("boom", ini(1) + 0.42, 0.14), ("salto", tw(1, "oveja") - 0.2, 0.12), ("boom", tw(1, "oveja") + 0.2, 0.14),
            ("salto", tw(1, "hasta") + 0.25, 0.12), ("boom", tw(1, "hasta") + 0.65, 0.14), ("whoosh", ini(2), 0.12), ("boom", ini(3) + 0.42, 0.14)] + [
            ("tecla", te + 0.05 + (tm - te) * 0.08 * j, 0.18) for j in range(10)] + [("boom", tm, 0.18), ("trueno", ini(4), 0.3), ("whoosh", tw(4, "justo") + 0.3, 0.16),
            ("whoosh", tw(5, "uno") - 0.5, 0.18), ("whoosh", tw(6, "salía"), 0.15), ("salto", tw(6, "así") + 0.2, 0.12), ("magia", tw(7, "este") - 0.1, 0.16)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
