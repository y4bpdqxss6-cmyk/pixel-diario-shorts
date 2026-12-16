"""Short Pixel Diario 2026-12-16 (mañana) — Mario esconde una canción si no juegas.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-16-1-mario-cancion-escondida.md).
Nada de Mario, Zelda, Animal Crossing ni logos: control, consola portátil inventada, cronómetro, notas, cartuchos y un plomero genérico.
NO suena ni se imita la melodía real (tiene derechos): solo cambia el modo de música del motor.
Técnica: PIXEL ART (Game Boy): motor.RETRO["on"] = True. Paleta cueva cian + naranja; el cambio, en atardecer naranja/oro.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Mario esconde una canción que solo suena sin jugar.", "Mário esconde una canción que solo suena sin jugar.", 1.06),
 ("B", "Y la puedes sacar tú: pierde, y suelta el control.", "Y la puedes sacar tú: pierde, y suelta el control.", 1.08),
 ("C", "En Super Mario Land 2, quédate en la pantalla de Game Over.", "En Súper Mário Land dos, quédate en la pantalla de Guéim Óuver.", 1.10),
 ("D", "Pasa un minuto. Pasan dos. Nada.", "Pasa un minuto. Pasan dos. Nada.", 1.08),
 ("D", "Pero a los dos minutos y medio… la música cambia.", "Pero a los dos minutos y medio... la música cambia.", 1.08),
 ("F", "Y esa melodía también está en Zelda, Animal Crossing y Mario Kart 8.", "Y esa melodía también está en Zelda, Ánimal Crósin y Mário Kart ocho.", 1.10),
 ("G", "Es la firma secreta del que hacía la música.", "Es la firma secreta del que hacía la música.", 1.06),
 ("H", "Por eso Mario esconde una canción que solo suena sin jugar.", "Por eso Mário esconde una canción que solo suena sin jugar.", 1.08),
]
preparar(SEG)
SUB_Y = 640
motor.SUBS["claves"] = ["canción", "suelta", "2", "minuto", "dos", "nada", "medio", "cambia", "zelda", "crossing", "8", "firma"]

GANCHO["texto"] = "MARIO ESCONDE UNA CANCIÓN"
GANCHO["resalta"] = ["CANCIÓN"]
GANCHO["y"] = 530

AMA, ROJO, LIMA, CIAN = hx("FFE53B"), hx("FF6A7A"), hx("B6FF3B"), hx("3FE3FF")
CHIP_Y, PISO = 450, 1330
T_CAMBIO = tw(4, "la") - 0.05            # "la música cambia"
COLN = ("oro", "rosa", "turquesa", "lima")

def arco(F, t, u, n=19, cx=560, cy=1170, rx=420, ry=350, tam=120, vel=0.075):
    """19 notas que aparecen una por una formando un arcoíris"""
    for i in range(n):
        k = entra(u, i * vel, 0.22)
        if k <= 0.02: continue
        a = math.pi * (1 - i / (n - 1))
        nota(F, cx + rx * math.cos(a), cy - ry * math.sin(a) + 10 * math.sin(t * 7 + i), tam=tam, col=COLN[i % 4], t=t + i * 0.1, k=k, late=0, brillo=0.5)

def fila(F, t, u, y=930, n=7, tam=230, amp=60):
    """fila de notas que cruza la pantalla de borde a borde"""
    for i in range(n):
        x = (i * 215 - u * 330) % (n * 215) - 150
        nota(F, x, y + amp * math.sin(x / 130 + t * 2), tam=tam, col=COLN[i % 4], t=t + i * 0.2, late=1, brillo=0.7)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    t2 = 1.5
    if final or lt < t2:
        escenario(F, t, "cueva", piso=PISO)
        control(F, 590, 1150, tam=660, col="naranja", t=t, telarana=1.0)
        nota(F, 560, 925 - 26 * abs(math.sin(lt * 6)), tam=330, col="oro", t=t, late=1)
    else:
        u = lt - t2
        escenario(F, t, "cueva", x=160, piso=PISO)
        control(F, 590, 1180, tam=600, col="naranja", t=t, telarana=1.0, late=1)
        fila(F, t, u + 0.4, y=920, tam=230)

def esc_B(F, t, lt, e):
    tp, ts = tw(1, "pierde") - 0.1, tw(1, "suelta") - 0.1
    if t < tp:
        # toma 1: el mismo control, la nota jala para salir
        escenario(F, t, "cueva", x=160, piso=PISO)
        s = 14 * math.sin(lt * 34)
        control(F, 590 + s, 1170, tam=700, col="naranja", t=t, telarana=max(0, 1 - lt / 0.5))
        nota(F, 590, 960 - 110 * ease(lt / 0.5) * abs(math.cos(lt * 5)), tam=260, col="oro", t=t)
    elif t < ts:
        # toma 2: pierde: todo rojo, la nota se rompe
        u = t - tp; c = F.c
        c.set_source(lgrad(0, 300, 0, PISO, [(0, hx("22040E")), (1, hx("A01236"))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
        control(F, 590, 1180, tam=700, col="naranja", t=t)
        with desarma(F, u, t0=0.06, caja=(400, 760, 780, 1080), dur=0.9): nota(F, 590, 920, tam=270, col="oro", t=t, late=0)
        chip(F, W / 2, CHIP_Y, "0 VIDAS", 124, col=ROJO, k=back(u / 0.25))
    else:
        # toma 3: el control cae y rebota
        u = t - ts; dy, ax, ay = cae(u, 0.0, alto=420, dur=0.4)
        escenario(F, t, "oficina", piso=1300)
        F.save()
        for q in F.both(): q.translate(590, 1370); q.scale(ax, ay); q.translate(-590, -1370)
        control(F, 590, 1130 - dy, tam=720, col="naranja", t=t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "MANOS QUIETAS", 100, col=AMA, k=back((u - 0.15) / 0.3))

def esc_C(F, t, lt, e):
    tq, tg = tw(2, "quédate") - 0.1, tw(2, "game") - 0.1
    if t < tq:
        # toma 1: la consola portátil en grande, todavía jugando
        escenario(F, t, "bosque", piso=PISO)
        v = 3 - min(3, int(lt / 0.42))
        portatil(F, 570, 1330, tam=800, t=t, k=entra(lt, 0.0, 0.3), texto1="VIDAS", texto2=f"{v}")
        chip(F, W / 2, CHIP_Y, "VAS PERDIENDO", 96, col=LIMA, k=back((lt - 0.1) / 0.3))
    elif t < tg:
        # toma 2: el plomero (genérico) se queda quieto frente a la consola
        u = t - tq
        escenario(F, t, "oficina", x=300, piso=PISO)
        portatil(F, 350, 1250, tam=540, t=t, texto1="VIDAS", texto2="0")
        persona(F, "plomero", 815, PISO + 60, tam=470, col=hx("FF9A3D"), cara="concentrado", gesto="piensa", t=t, lt=u, k=entra(u, 0, 0.25))
        chip(F, W / 2, CHIP_Y, "NO TOQUES NADA", 98, col=AMA, k=back(u / 0.3))
    else:
        # toma 3: acercamiento de golpe
        u = t - tg
        escenario(F, t, "bosque", x=500, piso=PISO)
        portatil(F, 560, 1370, tam=940 + 40 * math.exp(-6 * u), t=t, col_pantalla="B6E86A" if int(u * 4) % 2 == 0 else "8FD0FF")

def esc_D(F, t, lt, e):
    tm, td, tn = tw(3, "minuto"), tw(3, "dos"), tw(3, "nada") - 0.1
    if t < T_CAMBIO:
        seg = 60 * eio((t - ini(3)) / max(0.3, tm + 0.25 - ini(3))) + 60 * eio((t - tm - 0.35) / max(0.3, td + 0.1 - tm - 0.35))
        if t > ini(4): seg = 120 + 30 * eio((t - ini(4)) / max(0.3, T_CAMBIO - 0.25 - ini(4)))
        tarde = t >= ini(4)
        escenario(F, t, "ciudad", x=0 if not tarde else 400, piso=PISO)
        if tn <= t < ini(4):
            # la nada: oscurece y todo se apaga
            F.c.set_source_rgba(0.01, 0.01, 0.05, 0.72); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()
        z = 235 if not tarde else 262
        tiembla = 10 * math.sin(t * 50) if t > T_CAMBIO - 0.5 else 0
        cronometro(F, (440 if not tarde else 405) + tiembla, 1080 if not tarde else 1050, r=z, seg=seg, t=t, k=entra(lt, 0, 0.25))
        if not tarde: chip(F, W / 2, CHIP_Y, "SIGUE ESPERANDO" if t < tn else "SILENCIO", 88 if t < tn else 110, col=CIAN, k=back((lt if t < tn else t - tn) / 0.25))
        else: chip(F, W / 2, CHIP_Y, "YA CASI", 124, col=ROJO, k=back((t - ini(4)) / 0.25))
    else:
        u = t - T_CAMBIO
        escenario(F, t, "desierto", piso=PISO)
        nota(F, 570, 1130, tam=430 * (1 + 0.35 * math.exp(-7 * u)), col="oro", t=t, doble=True, late=1)
        arco(F, t, u, vel=0.055)
        chip(F, W / 2, CHIP_Y, f"{max(1, min(19, int(u / 0.055) + 1))} NOTAS", 128, col=AMA, k=back(u / 0.2))
    g0 = tm + 0.1
    glitch(F, 870, PISO + 10, tam=270, gesto="duda", gesto2="sorpresa", t=t, lt=t - g0, texto="¿Ya?", dur=max(3.6, T_CAMBIO - g0))

def esc_F(F, t, lt, e):
    escenario(F, t, "circuito", piso=1200)
    xs, cols = (215, 540, 865), ("lima", "rosa", "rojo")
    ts = (tw(5, "zelda") - 0.1, tw(5, "animal") - 0.1, tw(5, "mario") - 0.1)
    if t < ts[0]:
        # toma 1: las 19 notas completas viajan al circuito
        nota(F, 560, 1010, tam=340, col="oro", t=t, doble=True)
        arco(F, t, 9.0, cy=1090, ry=310)
        chip(F, W / 2, CHIP_Y, "LAS MISMAS 19", 104, col=AMA, k=back(lt / 0.3))
    for i, (x, col, anio) in enumerate(zip(xs, cols, ("1993", "2001", "2014"))):
        u = t - ts[i]
        if u < 0: continue
        dy = cae(u, 0.0, alto=500, dur=0.32)[0]
        cartucho(F, x, 1115 - dy, tam=288, col=col, t=t, etiqueta=" ", flota=0.0)
        texto(F.c, anio, x, 934 - dy, 88, (0.08, 0.03, 0.16, 1))
        for j in range(3):
            q = u - 0.35 - j * 0.28
            if q < 0: continue
            q %= 0.84
            nota(F, x + (j - 1) * 80, 815 - 60 * q / 0.84, tam=130, col="oro", t=t, k=min(1, q / 0.15), a=1, late=0, brillo=0.5)
    n = sum(t >= a for a in ts)
    if n == 0: pass
    else: chip(F, W / 2, CHIP_Y, f"{n} DE MUCHOS" if n < 3 else "Y HAY MÁS", 108, col=LIMA, k=back((t - ts[n - 1]) / 0.25))
    glitch(F, 800, 1490, tam=260, gesto="sorpresa", t=t, lt=lt - 0.2)

def esc_G(F, t, lt, e):
    with camara(F, lt, desde=2.3, hasta=1.0, centro=(800, 1200), t0=0.75, dur=0.8):
        escenario(F, t, "oficina", x=600, piso=PISO)
        partitura(F, 550, 1010, w=900, n=19, p=1.0, t=t, firma=ease((lt - 0.1) / 1.0))
    chip(F, W / 2, CHIP_Y, "KAZUMI TOTAKA", 100, col=CIAN, k=back((t - tw(6, "del") + 0.1) / 0.3))

def esc_H(F, t, lt, e):
    tc = tw(7, "canción") + 0.25
    if t < tc:
        escenario(F, t, "cueva", x=160, piso=PISO)
        control(F, 590, 1180, tam=600, col="naranja", t=t, telarana=min(1, lt / 0.6), late=1)
        fila(F, t, lt, y=920, tam=230)
    else: esc_A(F, t, t - tc, e, final=True)

def gesto_m(t):
    if t < ini(1) or T_CAMBIO <= t < ini(6) : return "wow"
    if ini(3) <= t < T_CAMBIO: return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "F": esc_F, "G": esc_G, "H": esc_H}

# ---------- la música del motor acompaña: misterio → silencio en "Nada" → cambia a retro en el dato → regresa ----------
_musica0 = motor._musica
def _musica_cambia(N, modo):
    a, b = _musica0(N, "misterio"), _musica0(N, "retro") * 1.15
    x = np.arange(N) / SR; tn, tc, th = tw(3, "nada"), T_CAMBIO, ini(7)
    sube = lambda t0, d: np.clip((x - t0) / d, 0, 1)
    ga = (1 - sube(tn - 0.2, 0.25)) + sube(th, 0.4)
    gb = sube(tc, 0.04) * (1 - sube(th, 0.4))
    return a * ga + b * gb
motor._musica = _musica_cambia

def sfx():
    ev = [("magia", 0.05, 0.16), ("whoosh", 1.45, 0.14), ("magia", 1.6, 0.14),
          ("buzz", tw(1, "pierde") - 0.1, 0.14), ("rompe", tw(1, "pierde"), 0.26), ("boom", tw(1, "suelta") + 0.28, 0.2),
          ("whoosh", tw(2, "quédate") - 0.15, 0.12), ("boom", tw(2, "game") - 0.1, 0.16)]
    tt, dt = ini(3) + 0.1, 0.25
    while tt < tw(3, "nada") - 0.15: ev.append(("tecla", tt, 0.12)); tt += dt
    tt = ini(4) + 0.1
    while tt < T_CAMBIO - 0.1: ev.append(("tecla", tt, 0.16)); dt = max(0.1, dt * 0.93); tt += dt
    ev += [("boom", T_CAMBIO, 0.24), ("magia", T_CAMBIO + 0.03, 0.26)]
    ev += [("boom", tw(5, w) + 0.2, 0.13) for w in ("zelda", "animal", "mario")]
    ev += [("magia", ini(6) + 0.1, 0.14), ("whoosh", tw(7, "canción") + 0.2, 0.1)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
