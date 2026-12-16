"""Short Pixel Diario 2026-12-16 (noche) — Sonic lleva los colores de Santa Claus.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-16-2-sonic-zapatos-santa.md).
Nada de Sonic, SEGA, sus zapatos, ni retrato/portada de Michael Jackson: gorro navideño, cubetas, vinilo, bota de motociclista y un erizo real café.
Técnica: PIXEL ART (Mega Drive, 16 bits): motor.RETRO["on"] = True. Paleta noche de ciudad + rojo/blanco; pista en atardecer.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Sonic lleva en los pies colores de Santa Claus.", "Sónic lleva en los pies colores de Santa Claus.", 1.05),
 ("B", "Lo contó el mismo que lo dibujó: ese rojo salió de Santa.", "Lo contó el mismo que lo dibujó: ese rojo salió de Santa.", 1.05),
 ("C", "Pero Santa es solo la mitad de la historia.", "Pero Santa es solo la mitad de la historia.", 1.05),
 ("C", "La otra mitad salió de un disco… de Michael Jackson.", "La otra mitad salió de un disco... de Máikel Yákson.", 1.05),
 ("E", "En la portada de Bad llevaba botas con correas, y de ahí salió la idea.", "En la portada de Bad llevaba botas con correas, y de ahí salió la idea.", 1.06),
 ("F", "Pero queda una duda: ¿por qué justo rojo?", "Pero queda una duda: ¿por qué justo rojo?", 1.05),
 ("F", "Porque, según su creador, le quedaba a alguien que corre muchísimo.", "Porque, según su creador, le quedaba a alguien que corre muchísimo.", 1.06),
 ("G", "Por eso Sonic lleva en los pies colores de Santa Claus.", "Por eso Sónic lleva en los pies colores de Santa Claus.", 1.06),
]
preparar(SEG)
SUB_Y = 640
motor.SUBS["claves"] = ["santa", "rojo", "mitad", "disco", "jackson", "bad", "correas", "idea", "corre"]

GANCHO["texto"] = "SONIC VISTE COMO SANTA"
GANCHO["resalta"] = ["SANTA"]
GANCHO["y"] = 530

AMA, ROJO, BLA, CIAN = hx("FFE53B"), hx("FF6A7A"), hx("FFFFFF"), hx("3FE3FF")
CHIP_Y, PISO = 450, 1330

def nieve(F, t, n=34, a=0.9):
    for i in range(n):
        yy = ((i * 173) % 1500 + t * (130 + 13 * (i % 9))) % 1500 + 250; xx = (i * 311) % 1080 + 26 * math.sin(t * 1.4 + i)
        F.c.arc(xx, yy, 7 + i % 8, 0, 6.3); F.c.set_source_rgba(1, 1, 1, a); F.c.fill()

def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, PISO + 200, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()

def charco(F, x, y, w, col, u):
    """charco de pintura que crece en el suelo"""
    e = ease(u)
    if e <= 0.02: return
    c = F.c; c.save(); c.translate(x, y); c.scale(w * e, w * 0.16 * e); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(*hx("1A0B20")[:3], 1); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgba(*hx(col)[:3], 1); c.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    t2 = 1.45
    escenario(F, t, "ciudad", piso=PISO)
    if final or lt < t2:
        dy = 34 * abs(math.sin(lt * 6))
        gorro_navidad(F, 520, 1330 - dy, tam=760, t=t * 1.6, sacude=1.0)
    else:
        u = lt - t2; nieve(F, t)
        charco(F, 570, 1440, 420, "E3263C", (u - 0.35) / 0.5)
        animal(F, 570, 1440, "erizo", tam=440, cara="sorpresa", t=t)
        cubeta(F, 230, 1130, tam=330, col="rojo", t=t, vuelca=min(1, 0.35 + u / 0.45), chorro=330)
        cubeta(F, 900, 1130, tam=330, col="blanco", t=t, vuelca=min(1, 0.2 + u / 0.5), voltea=True, chorro=330)

def esc_B(F, t, lt, e):
    td, tr, ts = tw(1, "dibujó") - 0.15, tw(1, "rojo") - 0.1, tw(1, "santa") - 0.1
    if t < td:
        # toma 1: el gorro enorme se sacude, pegado
        escenario(F, t, "bosque", piso=PISO)
        gorro_navidad(F, 500, 1330, tam=780 + 60 * math.exp(-5 * lt), t=t * 2, sacude=1.0)
        chip(F, W / 2, CHIP_Y, "ENTREVISTA REAL", 92, col=CIAN, k=back((lt - 0.1) / 0.3))
    elif t < tr:
        # toma 2: se exprime: el gorro gotea pintura en una cubeta
        u = t - td
        escenario(F, t, "bosque", x=300, piso=PISO)
        gorro_navidad(F, 560, 1060 - 10 * abs(math.sin(u * 9)), tam=640, t=t * 2, sacude=2.0, nieve=False)
        for i in range(7):
            q = (u * 1.9 + i / 7) % 1; F.c.arc(400 + (i * 137) % 330, 1070 + 260 * q * q, 22, 0, 6.3); F.c.set_source_rgba(*hx("1A0B20")[:3], 1); F.c.set_line_width(12); F.c.stroke_preserve(); F.c.set_source_rgba(*hx("E3263C")[:3], 1); F.c.fill()
        cubeta(F, 570, 1470, tam=360, col="rojo", t=t, k=entra(u, 0, 0.25))
    elif t < ts:
        # toma 3: todo rojo
        u = t - tr; liso(F, "3A0616", "E3263C")
        cubeta(F, 330, 1180, tam=560, col="rojo", t=t, vuelca=min(1, 0.3 + u / 0.4), chorro=460)
        chip(F, W / 2, CHIP_Y, "COLOR PRESTADO", 86, col=AMA, k=back(u / 0.25))
    else:
        u = t - ts; liso(F, "3A0616", "B3162E")
        gorro_navidad(F, 510, 1340 - cae(u, 0, alto=500, dur=0.35)[0], tam=770, t=t, sacude=math.exp(-3 * u))
        chip(F, W / 2, CHIP_Y, "COLOR PRESTADO", 86, col=AMA)

def mitades(F, t, u, misterio=True):
    c = F.c; liso(F, "5A0A20", "C21C34")
    sep = 540 + 14 * math.sin(t * 2)
    c.save(); c.rectangle(sep, -900, 2000, H + 1800); c.clip(); liso(F, "0A0A30", "3B2FA0"); c.restore()
    c.move_to(sep, -900); c.line_to(sep, H + 900); c.set_source_rgba(*hx("120818")[:3], 1); c.set_line_width(34); c.stroke(); c.move_to(sep, -900); c.line_to(sep, H + 900); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(14); c.stroke()
    gorro_navidad(F, 250, 1150, tam=420, t=t, k=entra(u, 0, 0.3), nieve=False)

def esc_C(F, t, lt, e):
    tm, to, td, tj = tw(2, "mitad") - 0.1, ini(3), tw(3, "disco") - 0.1, tw(3, "michael") - 0.1
    if t < tm:
        # toma 1: el gorro se parte
        escenario(F, t, "tormenta", piso=PISO)
        gorro_navidad(F, 510, 1320, tam=740, t=t, sacude=1.5, k=entra(lt, 0, 0.2))
        chip(F, W / 2, CHIP_Y, "FALTA ALGO", 112, col=ROJO, k=back((lt - 0.1) / 0.3))
    elif t < td:
        u = t - tm; mitades(F, t, u)
        z = 1 + 0.08 * math.sin(t * 7)
        texto(F.c, "?", 810, 984, 400 * z * back(u / 0.3), (0.07, 0.03, 0.12, 1)); texto(F.c, "?", 800, 970, 375 * z * back(u / 0.3), AMA)
        chip(F, W / 2, CHIP_Y, "50 % + 50 %", 112, col=BLA, k=back(u / 0.3))
    elif t < tj:
        u = t - td; mitades(F, t, 9)
        vinilo(F, 805, 975 - cae(u, 0, alto=500, dur=0.35)[0], r=205, t=t)
        chip(F, W / 2, CHIP_Y, "AÑO 1987", 124, col=CIAN, k=back(u / 0.3))
    else:
        # revelación: el disco llena la pantalla
        u = t - tj
        escenario(F, t, "cueva", piso=PISO)
        vinilo(F, 560, 1070, r=330 * (1 + 0.3 * math.exp(-7 * u)), t=t * 1.3, col="rojo")
        destellos(F, 560, 1070, t, n=14, rad=430, k=min(1, u / 0.3))
        chip(F, W / 2, CHIP_Y, "REY DEL POP", 118, col=AMA, k=back(u / 0.25))
    g0 = tm + 0.25
    glitch(F, 820, 1540, tam=265, gesto="duda", gesto2="sorpresa", t=t, lt=t - g0)

def esc_E(F, t, lt, e):
    tb, tc, ta = tw(4, "botas") - 0.1, tw(4, "correas") - 0.1, tw(4, "ahí") - 0.2
    if t < tb:
        escenario(F, t, "oficina", piso=PISO)
        vinilo(F, 690, 1080, r=275, t=t, funda=True, col="violeta", k=entra(lt, 0, 0.3))
        chip(F, W / 2, CHIP_Y, "SU SÉPTIMO DISCO", 88, col=CIAN, k=back((lt - 0.1) / 0.3))
    elif t < ta:
        u = t - tb; v = t - tc; dy, ax, ay = cae(u, 0, alto=620, dur=0.36)
        escenario(F, t, "circuito", piso=PISO)
        F.save()
        for q in F.both(): q.translate(540, 1410); q.scale(ax, ay); q.translate(-540, -1410)
        bota_moto(F, 540, 1390 - dy, tam=500, t=t, correas=ease(v / 0.7) if v > 0 else 0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "CALZADO DE ROCK" if v < 0 else f"{min(3, 1 + int(v / 0.28))} DE 3 HEBILLAS", 88, col=AMA, k=back((u if v < 0 else v) / 0.25))
    else:
        # toma 3: bota + pintura roja = idea
        u = t - ta
        escenario(F, t, "bosque", x=600, piso=PISO)
        bota_moto(F, 330, 1250, tam=400, t=t)
        texto(F.c, "+", 585, 1040, 260 * back((u - 0.15) / 0.25), BLA)
        gorro_navidad(F, 800, 1250, tam=350, t=t, k=entra(u, 0.25, 0.3), nieve=False, sacude=1)
        chip(F, W / 2, CHIP_Y, "ROCK + NAVIDAD", 86, col=ROJO, k=back(u / 0.25))

def pista(F, t, u, n=26):
    """líneas de velocidad que cruzan la pantalla"""
    for i in range(n):
        y = 780 + (i * 97) % 720; L = 180 + (i * 53) % 300; x = 1300 - ((u * (1500 + 60 * (i % 7)) + i * 211) % 1900)
        F.c.rectangle(x, y, L, 12 + 4 * (i % 3)); F.c.set_source_rgba(*(hx("FF2E46") if i % 3 else hx("FFFFFF"))[:3], 0.95); F.c.fill()

def esc_F(F, t, lt, e):
    tp, tc = ini(6) - 0.05, tw(6, "corre") - 0.15
    if t < tp:
        liso(F, "3A0616", "E3263C")
        texto(F.c, "?", 475, 1056, 600 * back(lt / 0.3), (0.12, 0.02, 0.06, 1)); texto(F.c, "?", 460, 1040, 570 * back(lt / 0.3), BLA)
        chip(F, W / 2, CHIP_Y, "¿AZUL? ¿VERDE?", 88, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        u = t - tp
        with camara(F, u, desde=1.8, hasta=1.0, centro=(460, 1180), t0=0.35, dur=0.8):
            escenario(F, t, "desierto", x=1500 * u, piso=PISO)
            pista(F, t, u)
            animal(F, 450 + 30 * math.sin(u * 5), 1330 - 44 * abs(math.sin(u * 13)), "erizo", tam=560, cara="feliz", t=t)
        if t < tc: chip(F, W / 2, CHIP_Y, "NAOTO OHSHIMA", 88, col=CIAN, k=back((u - 0.2) / 0.3))
        else: chip(F, W / 2, CHIP_Y, "ROJO = VELOCIDAD", 80, col=AMA, k=back((t - tc) / 0.25))
    glitch(F, 820, 1560, tam=260, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.1)

def esc_G(F, t, lt, e):
    tc = tw(7, "pies") + 0.2
    if t < tc:
        escenario(F, t, "ciudad", x=200, piso=PISO); nieve(F, t)
        bota_moto(F, 480, 1320, tam=430, t=t, k=entra(lt, 0, 0.25))
        cubeta(F, 800, 1000, tam=340, col="rojo", t=t, vuelca=min(1, 0.2 + lt / 0.6), voltea=True, chorro=330)
    else: esc_A(F, t, t - tc, e, final=True)

def gesto_m(t):
    if t < ini(1) or tw(3, "michael") - 0.1 <= t < ini(4) or ini(6) <= t < ini(7): return "wow"
    if ini(2) <= t < tw(3, "michael") or ini(5) <= t < ini(6): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "E": esc_E, "F": esc_F, "G": esc_G}

def sfx():
    return [("magia", 0.05, 0.18), ("whoosh", 1.42, 0.16), ("boom", 1.85, 0.14), ("whoosh", tw(1, "dibujó") - 0.15, 0.1),
            ("boom", tw(1, "rojo") - 0.05, 0.18), ("rompe", tw(2, "mitad") - 0.1, 0.22), ("boom", tw(3, "disco") + 0.2, 0.14),
            ("boom", tw(3, "michael") - 0.1, 0.2), ("magia", tw(3, "michael") - 0.05, 0.22), ("boom", tw(4, "botas") + 0.22, 0.2),
            ("tecla", tw(4, "correas"), 0.2), ("tecla", tw(4, "correas") + 0.25, 0.2), ("tecla", tw(4, "correas") + 0.5, 0.2),
            ("buzz", ini(5), 0.1), ("whoosh", ini(6) - 0.05, 0.2), ("whoosh", tw(6, "corre") - 0.1, 0.18), ("magia", tw(7, "pies") + 0.2, 0.14)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
