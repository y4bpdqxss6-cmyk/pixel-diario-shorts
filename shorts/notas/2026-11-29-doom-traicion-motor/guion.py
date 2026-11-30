"""Short Pixel Diario 2026-11-29 (noche) — Doom tiene monstruos que se traicionan (infighting).
Tema de temas.md (#54). Nada de dibujar monstruos, armas, al marine ni el logo de Doom: dos bichos inventados
(una gota verde de dos ojos y un triángulo morado de tres ojos), bolas de fuego genéricas, barras de vida,
pasillo industrial genérico con brasas, dos bloques gigantes con ojos y una ventana de código genérica.
Paleta "fundición": carbón + rojo lava + naranja brasa. Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Doom tiene monstruos que se traicionan entre ellos.", "Dum tiene monstruos que se traicionan entre ellos.", 0.98),
 ("B", "Es 1993. Tienes un monstruo enfrente y otro distinto detrás.", "Es mil novecientos noventa y tres. Tienes un monstruo enfrente y otro distinto detrás.", 1.13),
 ("C", "El de atrás dispara, tú te quitas… y el fuego le pega al de enfrente.", "El de atrás dispara, tú te quitas... y el fuego le pega al de enfrente.", 1.05),
 ("D", "Pero aquí viene lo raro: el herido ya no te busca a ti.", "Pero aquí viene lo raro: el herido ya no te busca a ti.", 1.05),
 ("E", "Se voltea y ataca al que le disparó.", "Se voltea y ataca al que le disparó.", 1.04),
 ("F", "Pelean hasta que uno cae. Y eso no es lo más raro.", "Pelean hasta que uno cae. Y eso no es lo más raro.", 1.06),
 ("G", "En Doom 2, hasta los dos jefes más grandes se pelean así.", "En Dum dos, hasta los dos jefes más grandes se pelean así.", 1.05),
 ("H", "¿Por qué? El código tiene una regla muy simple.", "¿Por qué? El código tiene una regla muy simple.", 1.02),
 ("I", "Si alguien te lastima, ese es tu nuevo enemigo. Aunque no sea el jugador.", "Si alguien te lastima, ese es tu nuevo enemigo. Aunque no sea el jugador.", 1.04),
 ("J", "Así que si te rodean, no dispares… deja que los monstruos de Doom se traicionen.", "Así que si te rodean, no dispares... deja que los monstruos de Dum se traicionen.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "MONSTRUOS QUE SE TRAICIONAN"
GANCHO["resalta"] = ["TRAICIONAN"]
GANCHO["col"] = hx("FF7A2F")

LAVA, BRASA, CARBON, VERDEB, MORADO, BLANCO, ROJO = hx("FF3B1F"), hx("FF9A3C"), hx("1A1214"), hx("5BE36B"), hx("A26BFF"), hx("FFF4EA"), hx("FF4D5E")

# ---------- fondo: pasillo de fundición con piso en perspectiva y brasas ----------
rng = np.random.default_rng(2911)
BRASAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.5), rng.uniform(0, 6.3)) for _ in range(120)]
def fondo(F, t, oscuro=1.0, sacude=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("120A0C")), (0.5, hx("2A1214")), (0.72, hx("3D1610")), (1, hx("140B0B"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    hy = 1180  # horizonte del piso
    # paredes: columnas metálicas
    for i in range(7):
        x = -60 + i * 200 + 20 * math.sin(t * 0.4)
        c.set_source_rgba(0.16, 0.1, 0.11, 0.9); c.rectangle(x, 200, 70, hy - 200); c.fill()
        c.set_source_rgba(0.35, 0.16, 0.12, 0.6); c.rectangle(x + 8, 200, 8, hy - 200); c.fill()
        for j in range(5):
            F.g.set_source_rgba(*LAVA[:3], 0.25 + 0.15 * math.sin(t * 3 + i + j)); F.g.arc(x + 35, 300 + j * 180, 6, 0, 6.3); F.g.fill()
    # piso en perspectiva con líneas de lava
    c.set_source(lgrad(0, hy, 0, H, [(0, hx("2B1512")), (1, hx("0E0808"))])); c.rectangle(0, hy, W, H - hy); c.fill()
    for i in range(-8, 9):
        F.g.set_source_rgba(*LAVA[:3], 0.35); F.g.set_line_width(3)
        F.g.move_to(W / 2 + i * 20, hy); F.g.line_to(W / 2 + i * 260, H); F.g.stroke()
    for j in range(8):
        p = ((j + t * 0.6) % 8) / 8; y = hy + (H - hy) * p * p
        F.g.set_source_rgba(*BRASA[:3], 0.3 * p); F.g.set_line_width(2 + 3 * p); F.g.move_to(0, y); F.g.line_to(W, y); F.g.stroke()
    for x, y, s, ph in BRASAS:
        a = 0.35 + 0.3 * math.sin(t * 3 + ph); yy = (y - t * 40 * s) % H
        F.g.set_source_rgba(*BRASA[:3], a); F.g.arc(x + 18 * math.sin(t * 1.3 + ph), yy, s, 0, 6.3); F.g.fill()
    if oscuro < 1:
        c.set_source_rgba(0, 0, 0, 1 - oscuro); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- bichos inventados ----------
def ojo(c, x, y, r, mira, parp=1.0):
    c.save(); c.translate(x, y); c.scale(1, parp)
    c.set_source_rgba(1, 1, 1, 1); c.arc(0, 0, r, 0, 6.3); c.fill()
    c.set_source_rgba(0.08, 0.04, 0.05, 1); c.arc(mira * r * 0.45, 0, r * 0.5, 0, 6.3); c.fill()
    c.restore()

def bicho_gota(F, x, y, s, t, mira=0.0, k=1.0, golpe=0.0, enojo=0.0, a=1.0):
    """gota verde inventada de dos ojos"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; c.save(); c.translate(x + 14 * golpe * math.sin(t * 60), y); sq = 1 + 0.05 * math.sin(t * 5)
    c.scale(s * k / sq, s * k * sq)
    col = (1, 0.55, 0.5) if golpe > 0.3 else VERDEB[:3]
    c.push_group()
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.scale(1, 0.25); c.arc(0, 560, 120, 0, 6.3); c.fill(); c.restore()
    c.move_to(0, -150); c.curve_to(90, -150, 130, -20, 130, 40); c.curve_to(130, 110, 70, 140, 0, 140); c.curve_to(-70, 140, -130, 110, -130, 40); c.curve_to(-130, -20, -90, -150, 0, -150); c.close_path()
    c.set_source(rgrad(-40, -60, 10, 200, [(0, tuple(min(1, v * 1.3) for v in col) + (1,)), (1, tuple(v * 0.55 for v in col) + (1,))])); c.fill()
    parp = 1.0 if (t % 2.7) > 0.12 else 0.15
    ojo(c, -45, -10, 30, mira, parp); ojo(c, 45, -10, 30, mira, parp)
    if enojo > 0:
        c.set_source_rgba(0.1, 0.05, 0.05, enojo); c.set_line_width(12)
        c.move_to(-80, -60); c.line_to(-20, -40); c.stroke(); c.move_to(80, -60); c.line_to(20, -40); c.stroke()
    c.set_source_rgba(0.1, 0.05, 0.05, 1); c.set_line_width(8); c.arc(0, 55, 28, 0.2, 2.9) if enojo <= 0 else c.arc(0, 85, 28, 3.4, 6.0); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
    F.g.set_source(rgrad(x, y, 0, 200 * s * k, [(0, (*VERDEB[:3], 0.18 * a)), (1, (*VERDEB[:3], 0))])); F.g.arc(x, y, 200 * s * k, 0, 6.3); F.g.fill()

def bicho_tri(F, x, y, s, t, mira=0.0, k=1.0, golpe=0.0, enojo=0.0, a=1.0):
    """triángulo morado inventado de tres ojos"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; c.save(); c.translate(x + 14 * golpe * math.sin(t * 60), y + 8 * math.sin(t * 4)); c.scale(s * k, s * k)
    col = (1, 0.55, 0.5) if golpe > 0.3 else MORADO[:3]
    c.push_group()
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.scale(1, 0.25); c.arc(0, 600, 120, 0, 6.3); c.fill(); c.restore()
    c.move_to(0, -170); c.line_to(150, 130); c.line_to(-150, 130); c.close_path()
    c.set_source(lgrad(0, -170, 0, 130, [(0, tuple(min(1, v * 1.3) for v in col) + (1,)), (1, tuple(v * 0.5 for v in col) + (1,))])); c.fill()
    parp = 1.0 if ((t + 1.1) % 3.1) > 0.12 else 0.15
    for ex, ey, r in ((-48, 30, 24), (48, 30, 24), (0, -40, 26)): ojo(c, ex, ey, r, mira, parp)
    if enojo > 0:
        c.set_source_rgba(0.1, 0.05, 0.05, enojo); c.set_line_width(10)
        c.move_to(-80, 0); c.line_to(-25, 12); c.stroke(); c.move_to(80, 0); c.line_to(25, 12); c.stroke()
    c.set_source_rgba(0.1, 0.05, 0.05, 1); c.rectangle(-40, 85, 80, 12); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
    F.g.set_source(rgrad(x, y, 0, 200 * s * k, [(0, (*MORADO[:3], 0.18 * a)), (1, (*MORADO[:3], 0))])); F.g.arc(x, y, 200 * s * k, 0, 6.3); F.g.fill()

def bola(F, x, y, r, t, dx=1.0, k=1.0):
    """bola de fuego genérica con estela"""
    if k <= 0.01: return
    for i in range(8):
        xx = x - dx * i * r * 0.5; rr = r * (1 - i * 0.1)
        F.g.set_source_rgba(*BRASA[:3], 0.5 * (1 - i / 8) * k); F.g.arc(xx, y + 4 * math.sin(t * 30 + i), rr, 0, 6.3); F.g.fill()
    F.c.set_source(rgrad(x, y, 0, r, [(0, (1, 1, 0.85, k)), (0.5, (*BRASA[:3], k)), (1, (*LAVA[:3], 0.0))])); F.c.arc(x, y, r, 0, 6.3); F.c.fill()

def explosion(F, x, y, p, r=180):
    if p <= 0 or p >= 1: return
    a = 1 - p
    F.g.set_source(rgrad(x, y, 0, r * (0.4 + p), [(0, (1, 0.95, 0.7, a)), (0.6, (*BRASA[:3], 0.6 * a)), (1, (*LAVA[:3], 0))])); F.g.arc(x, y, r * (0.4 + p), 0, 6.3); F.g.fill()
    for i in range(12):
        ang = i * 6.283 / 12; d = r * 1.3 * ease(p)
        F.c.set_source_rgba(*BRASA[:3], a); F.c.arc(x + d * math.cos(ang), y + d * math.sin(ang), 10 * a + 2, 0, 6.3); F.c.fill()

def barra(F, x, y, w, v, k=1.0, col=VERDEB):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.7); rrect(c, -w / 2 - 6, -18, w + 12, 36, 12); c.fill()
    vv = max(0, min(1, v)); cc = col if vv > 0.35 else ROJO
    c.set_source_rgba(*cc[:3], 1); rrect(c, -w / 2, -12, w * vv, 24, 8); c.fill()
    c.restore()

def jugador(F, x, y, t, k=1.0):
    """marcador genérico del jugador: mira con la palabra TÚ"""
    if k <= 0.01: return
    mira(F, x, y, 60 * k, col=BLANCO, a=min(1, k), giro=t * 1.5)
    texto(F.c, "TÚ", x, y + 110 * k, 54 * k, (*BLANCO[:3], min(1, k)), "Black")

def ventana_codigo(F, x, y, w, h, k, lineas, resalta=-1, rk=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.45); rrect(c, -w / 2 + 14, -h / 2 + 18, w, h, 22); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("221A1C")), (1, hx("140E10"))])); rrect(c, -w / 2, -h / 2, w, h, 22); c.fill_preserve()
    c.set_source_rgba(*BRASA[:3], 0.7); c.set_line_width(4); c.stroke()
    for i, col in enumerate((ROJO, hx("FFC94A"), VERDEB)):
        c.set_source_rgba(*col[:3], 1); c.arc(-w / 2 + 40 + i * 40, -h / 2 + 38, 12, 0, 6.3); c.fill()
    for i, (s, col) in enumerate(lineas):
        yy = -h / 2 + 130 + i * 86
        if i == resalta and rk > 0:
            c.set_source_rgba(*BRASA[:3], 0.35 * rk); rrect(c, -w / 2 + 20, yy - 40, w - 40, 68, 12); c.fill()
        texto(c, s, -w / 2 + 44, yy, 50, col, "Bold", ancla="l")
    c.restore()

def bloque_gigante(F, x, y, s, t, col, ojos_n=2, mira=0.0, k=1.0, golpe=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x + 10 * golpe * math.sin(t * 50), y + 6 * math.sin(t * 2 + x)); c.scale(s * k, s * k)
    c.set_source(lgrad(0, -260, 0, 260, [(0, tuple(min(1, v * 1.2) for v in col[:3]) + (1,)), (1, tuple(v * 0.4 for v in col[:3]) + (1,))]))
    rrect(c, -200, -260, 400, 520, 40); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25)
    for j in range(4): c.rectangle(-200, -180 + j * 120, 400, 10); c.fill()
    for i in range(ojos_n):
        ex = (i - (ojos_n - 1) / 2) * 110
        ojo(c, ex, -120, 40, mira)
    c.restore()
    F.g.set_source_rgba(*col[:3], 0.25 * k); rrect(F.g, x - 200 * s * k, y - 260 * s * k, 400 * s * k, 520 * s * k, 40); F.g.set_line_width(14); F.g.stroke()

# posiciones fijas del duelo
GX, TX, BY = 250, 830, 1020   # gota a la izquierda (enfrente), triángulo a la derecha (detrás)
PX, PY = W / 2, 1060

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / dur)), cy=H / 2 + 4 * math.sin(t * 11))
    # bolas de fuego que cruzan de un bicho a otro desde el fotograma 0
    p = (lt * 1.1) % 2.0
    if p < 1: bx = lerp(TX - 120, GX + 120, ease(p)); dx = -1; hit_g = p > 0.85
    else: bx = lerp(GX + 120, TX - 120, ease(p - 1)); dx = 1; hit_g = False
    hit_t = p > 1.85
    bicho_gota(F, GX, BY, 1.0, t, mira=1, enojo=1, golpe=1.0 if hit_g else 0.0)
    bicho_tri(F, TX, BY, 1.0, t, mira=-1, enojo=1, golpe=1.0 if hit_t else 0.0)
    bola(F, bx, BY - 20, 46, t, dx=dx)
    F.restore()
    if final:
        kv = back((t - tw(9, "traicionen")) / 0.35)
        if kv > 0: chip(F, W / 2, 470, "SE TRAICIONAN", 72, col=BRASA, k=kv)
        kn = back((t - tw(9, "dispares")) / 0.35)
        if kn > 0: chipb(F, 1440, "NO DISPARES", 58, col=ROJO, k=kn)

def esc_B(F, t, lt, e):
    fondo(F, t, 0.8)
    F.save(); F.cam(zoom=lerp(1.15, 1.0, ease(lt / 1.2)))
    kg = back((t - tw(1, "enfrente")) / 0.4); kt = back((t - tw(1, "distinto")) / 0.4)
    bicho_gota(F, GX, BY, 0.9, t, mira=1, k=kg)
    bicho_tri(F, TX, BY, 0.9, t, mira=-1, k=kt)
    jugador(F, PX, PY, t, back(lt / 0.4))
    F.restore()
    k1 = back(lt / 0.35)
    texto(F.c, "1993", W / 2, 520, 170, (*BRASA[:3], min(1, k1)), "Black")
    texto(F.g, "1993", W / 2, 520, 170, (*LAVA[:3], 0.6 * min(1, k1)), "Black")
    if kt > 0: chipb(F, 1440, "UNO ENFRENTE, OTRO DETRÁS", 50, col=BRASA, k=kt)

def esc_C(F, t, lt, e):
    fondo(F, t, 0.8)
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / (e["fin"] - e["ini"]))))
    td = tw(2, "dispara"); tq = tw(2, "quitas"); tp = tw(2, "pega")
    py = PY - 260 * ease((t - tq) / 0.35)
    # la bola sale del triángulo y viaja a la izquierda; pasa por donde estabas
    pb = (t - td) / max(0.3, (tp - td))
    hit = t >= tp
    bicho_gota(F, GX, BY, 0.9, t, mira=1, golpe=ease(1 - (t - tp) / 0.8) if hit else 0.0)
    bicho_tri(F, TX, BY, 0.9, t, mira=-1, enojo=1)
    jugador(F, PX, py, t)
    if 0 <= pb < 1: bola(F, lerp(TX - 120, GX + 100, pb), BY - 20, 50, t, dx=-1)
    explosion(F, GX + 40, BY - 20, (t - tp) / 0.7)
    F.restore()
    kd = back((t - td) / 0.35)
    if kd > 0 and not hit: chip(F, W / 2, 470, "EL DE ATRÁS DISPARA", 60, col=BRASA, k=kd)
    if hit: chip(F, W / 2, 470, "¡LE PEGA AL OTRO!", 66, col=ROJO, k=back((t - tp) / 0.3))
    if t >= tq: barra(F, GX, BY - 230, 220, 1.0 - 0.35 * ease((t - tp) / 0.4), k=back((t - tq) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, 0.75)
    F.save(); F.cam(zoom=lerp(1.12, 1.25, eio(lt / (e["fin"] - e["ini"]))), cx=lerp(W / 2, GX + 150, eio(lt / 1.5)), cy=BY)
    tb = tw(3, "busca")
    giro = ease((t - tb) / 0.5)
    bicho_gota(F, GX, BY, 0.9, t, mira=lerp(0.2, 1.0, giro), enojo=giro)
    bicho_tri(F, TX, BY, 0.9, t, mira=-1)
    jugador(F, PX, PY - 260, t, 1.0)
    barra(F, GX, BY - 230, 220, 0.65)
    F.restore()
    kr = back((t - tw(3, "raro")) / 0.35)
    if kr > 0: chipb(F, 1440, "PERO AQUÍ VIENE LO RARO", 48, col=BRASA, k=kr)
    kb = back((t - tb) / 0.35)
    if kb > 0: chip(F, W / 2, 470, "YA NO TE BUSCA", 74, col=ROJO, k=kb)

def esc_E(F, t, lt, e):
    fondo(F, t, 0.8)
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / (e["fin"] - e["ini"]))), dx=lerp(30, -30, eio(lt / 2.5)))
    ta = tw(4, "ataca")
    pb = (t - ta) / 0.7
    hit = pb >= 1
    bicho_gota(F, GX, BY, 0.9, t, mira=1, enojo=1)
    bicho_tri(F, TX, BY, 0.9, t, mira=-1, golpe=ease(1 - (t - ta - 0.7) / 0.8) if hit else 0.0)
    if 0 <= pb < 1: bola(F, lerp(GX + 120, TX - 100, pb), BY - 20, 50, t, dx=1)
    explosion(F, TX - 40, BY - 20, (t - ta - 0.7) / 0.7)
    barra(F, GX, BY - 230, 220, 0.65)
    barra(F, TX, BY - 230, 220, 1.0 - 0.35 * ease((t - ta - 0.7) / 0.4), col=MORADO, k=back(lt / 0.3))
    F.restore()
    kv = back((t - tw(4, "voltea")) / 0.35)
    if kv > 0: chip(F, W / 2, 470, "VENGANZA", 90, col=BRASA, k=kv)

def esc_F(F, t, lt, e):
    fondo(F, t, 0.8)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.06, 1.0, eio(lt / dur)), cy=H / 2 + 6 * math.sin(t * 13))
    tc = tw(5, "cae")
    vg = max(0.08, 0.65 - 0.25 * lt); vt = max(0.0, 0.65 - 0.65 * ease((t - (tc - 1.0)) / 1.0))
    cae = ease((t - tc) / 0.6)
    p = (lt * 2.2) % 2.0
    bicho_gota(F, GX, BY, 0.9, t, mira=1, enojo=1, golpe=1.0 if (p % 1) > 0.85 else 0.0)
    bicho_tri(F, TX, BY + 120 * cae, 0.9, t, mira=-1, enojo=1, a=1 - cae)
    if t < tc:
        if p < 1: bola(F, lerp(GX + 120, TX - 100, p), BY - 20, 44, t, dx=1)
        else: bola(F, lerp(TX - 120, GX + 100, p - 1), BY - 20, 44, t, dx=-1)
    barra(F, GX, BY - 230, 220, vg)
    barra(F, TX, BY - 230, 220, vt, col=MORADO, k=1 - cae)
    F.restore()
    if cae > 0: chip(F, W / 2, 470, "UNO CAE", 90, col=ROJO, k=back((t - tc) / 0.3))
    else: chip(F, W / 2, 470, "PELEAN", 90, col=BRASA, k=back(lt / 0.3))
    kr = back((t - tw(5, "raro")) / 0.35)
    if kr > 0: chipb(F, 1440, "Y ESO NO ES LO MÁS RARO", 46, col=BRASA, k=kr)

def esc_G(F, t, lt, e):
    fondo(F, t, 0.6)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.2, 1.0, ease(lt / 1.4)), cy=H / 2 + 8 * math.sin(t * 9))
    kj = back((t - ini(6) - 0.15) / 0.5)
    tp = tw(6, "pelean")
    golpe = 1.0 if t > tp and ((t - tp) % 0.7) < 0.2 else 0.0
    bloque_gigante(F, 300, 980, 0.88, t, hx("B23A2A"), 2, mira=1, k=kj, golpe=golpe)
    bloque_gigante(F, 790, 980, 0.88, t, hx("5B3FA8"), 3, mira=-1, k=kj, golpe=golpe)
    if t > tp:
        pp = ((t - tp) * 1.4) % 1
        bola(F, lerp(420, 670, pp), 960, 40, t, dx=1); bola(F, lerp(670, 420, (pp + 0.5) % 1), 1060, 40, t, dx=-1)
    F.restore()
    k2 = back(lt / 0.35)
    chip(F, W / 2, 470, "DOOM II", 90, col=BRASA, k=k2)
    kl = back((t - tw(6, "jefes")) / 0.35)
    if kl > 0: chip(F, W / 2, 630, "LOS DOS JEFES", 60, col=BLANCO, k=kl)

def esc_H(F, t, lt, e):
    fondo(F, t, 0.5)
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.0)))
    kc = back((t - tw(7, "código")) / 0.45)
    ventana_codigo(F, W / 2, 940, 880, 520, kc, [("// monstruo.c", (0.6, 0.55, 0.55, 1)), ("si (te_lastiman) {", BLANCO), ("   ???", BRASA), ("}", BLANCO)])
    F.restore()
    for i in range(3):
        k = back((lt - 0.2 * i) / 0.35)
        if k > 0 and t < tw(7, "regla"): texto(F.c, "?", W / 2 + (i - 1) * 240, 500 + 26 * math.sin(t * 3 + i), 140, (*BRASA[:3], min(1, k)), "Black")
    kr = back((t - tw(7, "regla")) / 0.35)
    if kr > 0: chip(F, W / 2, 500, "UNA REGLA SIMPLE", 70, col=BRASA, k=kr)

def esc_I(F, t, lt, e):
    fondo(F, t, 0.5)
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / (e["fin"] - e["ini"]))))
    tn = tw(8, "nuevo"); ta = tw(8, "Aunque")
    lin = [("// monstruo.c", (0.6, 0.55, 0.55, 1)), ("si (te_lastiman) {", BLANCO),
           ("   enemigo = quien_fue" if t >= tn else "   ???", BRASA), ("}", BLANCO)]
    if t >= ta: lin.append(("// aunque no sea el jugador", (*VERDEB[:3], 1)))
    res = 4 if t >= ta else 2
    ventana_codigo(F, W / 2, 960, 880, 580, 1.0, lin, resalta=res, rk=ease((t - (ta if t >= ta else tn)) / 0.3))
    F.restore()
    kn = back((t - tn) / 0.35)
    if kn > 0 and t < ta: chip(F, W / 2, 500, "NUEVO ENEMIGO", 72, col=BRASA, k=kn)
    if t >= ta: chip(F, W / 2, 500, "AUNQUE NO SEAS TÚ", 64, col=VERDEB, k=back((t - ta) / 0.3))

def gesto_doom(t):
    if ini(7) <= t < ini(8): return "duda"
    if tw(2, "pega") - 0.2 <= t < ini(3) + 1.2 or ini(6) <= t < ini(7) or tw(8, "Aunque") <= t < ini(9): return "wow"
    return "feliz"
usar_gestos(gesto_doom)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.18), ("pew", 0.3, 0.12), ("ding", tw(0, "traicionan"), 0.2, 1318),
            ("pop", tw(1, "1993"), 0.2, 900), ("pop", tw(1, "enfrente"), 0.2, 800), ("pop", tw(1, "distinto"), 0.2, 1100),
            ("pew", tw(2, "dispara"), 0.22), ("whoosh", tw(2, "quitas"), 0.18), ("boom", tw(2, "pega"), 0.24),
            ("ding", tw(3, "raro"), 0.18, 1568), ("buzz", tw(3, "busca"), 0.14),
            ("pew", tw(4, "ataca"), 0.22), ("boom", tw(4, "ataca") + 0.7, 0.22),
            ("pew", ini(5) + 0.2, 0.14), ("pew", ini(5) + 0.65, 0.14), ("boom", tw(5, "cae"), 0.24), ("ding", tw(5, "raro"), 0.18, 1760),
            ("whoosh", ini(6), 0.16), ("boom", tw(6, "jefes"), 0.24), ("pew", tw(6, "pelean"), 0.16),
            ("whoosh", ini(7), 0.14), ("pop", tw(7, "código"), 0.2, 1000), ("ding", tw(7, "regla"), 0.18, 1318),
            ("pop", tw(8, "nuevo"), 0.22, 1200), ("ding", tw(8, "Aunque"), 0.2, 1568),
            ("buzz", tw(9, "dispares"), 0.12), ("ding", tw(9, "traicionen"), 0.2, 1318)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
