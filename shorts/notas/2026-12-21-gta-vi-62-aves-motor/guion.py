"""Short Pixel Diario 2026-12-21 (mañana) — GTA VI te pide encontrar 62 aves (Parte 1). Guion de la cola (2026-12-21-1-gta-vi-62-aves).
Todo genérico: aves reales en colores naturales (pelícano, gaviota, búho), binoculares propios, pareja de ladrones con antifaz, explorador;
sin logos, letras ni mapa del juego. Técnica NORMAL, todo 2D. Juego = atardecer; vida real = de día (fondo propio dia()).
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
from motor import _pieza, _pe_traza_rr, _elipse, _mezcla

SEG = [
 ("A", "GTA VI te pide encontrar 62 aves, y solo con binoculares.", "Ge Te A seis te pide encontrar sesenta y dos aves, y solo con binoculares.", 0.98),
 ("B", "Ves una gaviota, la miras un buen rato… y queda anotada.", "Ves una gaviota, la miras un buen rato... y queda anotada.", 0.96),
 ("C", "Entra a un registro de animales, como un álbum de estampas.", "Entra a un registro de animales, como un álbum de estampas.", 0.98),
 ("D", "Pero ojo, esto no es un juego de pájaros: es de ladrones y persecuciones.", "Pero ojo, esto no es un juego de pájaros: es de ladrones y persecuciones.", 1.0),
 ("E", "Y eso no es lo más raro: un experto en aves fue a buscarlas, una por una.", "Y eso no es lo más raro: un experto en aves fue a buscarlas, una por una.", 1.0),
 ("F", "Dijo que viven donde vivirían en la Florida de verdad.", "Dijo que viven donde vivirían en la Florida de verdad.", 0.96),
 ("G", "Las del agua, las de la costa y las del bosque.", "Las del agua, las de la costa y las del bosque.", 0.98),
 ("H", "Por eso GTA VI te pide encontrar 62 aves.", "Por eso Ge Te A seis te pide encontrar sesenta y dos aves.", 0.96),
]
preparar(SEG)
motor.SUBS["claves"] = ["62", "aves", "binoculares", "gaviota", "anotada", "álbum", "ladrones", "raro", "experto", "Florida", "verdad", "agua", "costa", "bosque"]
motor.SUBS["ancho"] = 620
import inspect as _insp                                        # más aire entre palabras del subtítulo ("y persecuciones" salía pegado)
exec(_insp.getsource(motor._subs_fuertes).replace('x_advance) * 1.05', 'x_advance) * 1.9'), motor.__dict__)
motor._UNION = (set(motor._UNION) | {"gta"}) - {"más", "mas"}
GANCHO["texto"] = "62 AVES ESCONDIDAS"; GANCHO["resalta"] = ["AVES"]; GANCHO["y"] = 420

AMA, ROSA, BLA, CIAN, LIMA, NAR = hx("FFE53B"), hx("FF6FB0"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178"), hx("FF9A3D")
GAV = hx("E9EEF4")
CHIP_Y = 450
BX, BY, BR = 540, 1060, 300                                   # vista de binoculares: mismo lugar y tamaño en A, B y H
def T(seg, pal, d=0.0): return tw(seg, pal) + d - ini(seg)
def destello(F, u, dur=0.14):
    al = max(0.0, 1 - abs(u) / dur)
    if al > 0: F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(1, 1, 0.92, al * 0.9); F.c.paint(); F.c.restore()
def az(i, j=0): return (math.sin(i * 127.1 + j * 311.7) * 43758.5453) % 1
def parte(F): chip(F, 880, 143, "PARTE 1/2", 40, col=AMA, k=1.0, glow=0.5)

# ---------- vista de binoculares (dos círculos, todo lo demás en negro) ----------
def binoculares(F, t, dibuja, dx=0.0, dy=0.0):
    dibuja()
    cx1, cx2 = BX - 175 + dx, BX + 175 + dx; cy = BY + dy
    for q in F.both():
        q.save(); q.push_group(); q.set_source_rgba(0.02, 0.02, 0.06, 1); q.paint()
        q.set_operator(cairo.OPERATOR_CLEAR)
        for cx in (cx1, cx2): q.arc(cx, cy, BR, 0, 6.3); q.fill()
        q.pop_group_to_source(); q.paint(); q.restore()
    c = F.c
    for cx, ot in ((cx1, cx2), (cx2, cx1)):                   # aro de goma (solo por fuera) y reflejo
        c.save(); c.rectangle(-500, -500, 2100, 2900); c.arc_negative(ot, cy, BR + 15, 6.3, 0); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
        c.arc(cx, cy, BR + 4, 0, 6.3); c.set_source_rgba(*hx("2C2F45")); c.set_line_width(22); c.stroke(); c.restore()
        c.arc(cx, cy, BR - 10, math.pi * 1.05, math.pi * 1.45); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(BX - 20 + dx, cy - 6); c.line_to(BX + 20 + dx, cy - 6); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(3); c.stroke()

def contador(F, n, k=1.0, y=1470, x=860):
    chip(F, x, y, f"{n}/62", 64, col=LIMA if n >= 62 else AMA, k=k, glow=0.6)

def manglar(F, t, x=0.0):
    escenario(F, t, "pantano", x=x, piso=1240)
def pelicano_vuela(F, t, x, y, tam=520, voltea=False):
    animal(F, x, y + 18 * math.sin(t * 2.2), "pelicano", tam=tam, t=t, voltea=voltea, mira=0.6)

def aro(F, x, y, r, p, col=LIMA):
    c = F.c; c.arc(x, y, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(16); c.stroke()
    if p > 0: c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(1, p)); c.set_source_rgba(*col[:3], 1); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def tarjeta(F, x, y, tam, t, lleno=True, k=1.0, col=GAV, rot=0.0):
    if k <= 0.01: return
    c = F.c; s = tam / 100; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    _pieza(c, _pe_traza_rr(-40, -52, 80, 104, 10), hx("FFF6E4") if lleno else hx("3A3F5C"), (-40, -52, 40, 52), lw=3, brillo=lleno)
    rrect(c, -32, -44, 64, 64, 6); c.set_source_rgba(*(hx("8FD3FF") if lleno else hx("262A40"))); c.fill()
    # silueta de ave genérica
    c.save(); c.translate(0, -12); c.scale(1, 1)
    c.move_to(-20, 6); c.curve_to(-14, -10, 6, -14, 14, -4); c.line_to(24, -6); c.line_to(16, 2); c.curve_to(12, 14, -8, 16, -20, 6); c.close_path()
    c.set_source_rgba(*((col[:3]) if lleno else (0.45, 0.48, 0.62))); c.fill_preserve(); c.set_source_rgba(0.1, 0.08, 0.2, 1); c.set_line_width(2); c.stroke()
    c.restore()
    if lleno:
        for j in range(3): rrect(c, -28, 26 + j * 8, 56 - 14 * j, 4, 2); c.set_source_rgba(0.3, 0.3, 0.45, 0.7); c.fill()
    else: texto(c, "?", 0, 34, 22, hx("8C92B8"))
    c.restore()

def esc_A(F, t, lt, e, final=False):
    sw = 40 * math.sin(t * 0.9)
    def d():
        manglar(F, t, x=120 * t)
        pelicano_vuela(F, t, 540 + 60 * math.sin(t * 0.7) - sw, 1180, tam=560)
    tb = T(0, "binoculares", -0.1) if not final else 99
    with camara(F, lt, desde=1.0, hasta=1.12, centro=(540, 1060), t0=tb, dur=0.12): binoculares(F, t, d, dx=sw * 0.15, dy=8 * math.sin(t * 1.3))
    if not final: destello(F, lt - tb, 0.08)
    contador(F, 0 if not final else 62, k=1.0 if final else back(min(1, (lt + 0.4) / 0.35)))

def esc_B(F, t, lt, e):
    tg = T(1, "gaviota", -0.2); tr = T(1, "rato", -0.2); ta = T(1, "anotada", -0.1)
    sw = 40 * math.sin(t * 0.9)
    def d():
        manglar(F, t, x=120 * t)
        pelicano_vuela(F, t, 330 - sw, 1180, tam=420)
        if lt > tg: animal(F, 720, 1240, "pajaro", tam=420, col=GAV, t=t, k=back(min(1, (lt - tg) / 0.35)), mira=-0.4)
    with camara(F, lt, desde=1.12, hasta=1.0, centro=(540, 1060), t0=tg, dur=0.12): binoculares(F, t, d, dx=sw * 0.15)
    destello(F, lt - tg, 0.08)
    if lt > tr: aro(F, 720, 1080, 250, min(1, (lt - tr) / max(0.3, ta - tr)))
    n = 1 if lt > ta else 0
    contador(F, n, k=1.0 if n == 0 else 1 + 0.25 * math.exp(-6 * (lt - ta)))
    if lt > ta:
        dy, ax, ay = cae(lt - ta, 0.0, alto=500); tarjeta(F, 300, 1180 - dy, 260, t, k=1.0, rot=-0.08)
        destello(F, lt - ta, 0.10)
        chip(F, 540, CHIP_Y, "REGISTRO DE FAUNA", 76, col=LIMA, k=back((lt - ta - 0.15) / 0.3))
    parte(F)

def album(F, t, lt, n_on=1, abre=1.0, zoom_k=1.0):
    c = F.c; x0, y0, w, h = 130, 760, 820, 700
    _pieza(c, _pe_traza_rr(x0 - 20, y0 - 20, w + 40, h + 40, 30), hx("2E7D5B"), (x0 - 20, y0 - 20, x0 + w + 20, y0 + h + 20), lw=6)
    _pieza(c, _pe_traza_rr(x0, y0, w, h, 20), hx("FFF6E4"), (x0, y0, x0 + w, y0 + h), lw=3, brillo=False)
    c.rectangle(x0 + w / 2 - 3, y0, 6, h); c.set_source_rgba(0.6, 0.5, 0.4, 0.5); c.fill()
    cols, filas = 8, 8; cw = (w - 60) / cols; ch = (h - 60) / filas; i = 0
    for fy in range(filas):
        for fx in range(cols):
            if i >= 62: break
            xx = x0 + 30 + fx * cw + cw / 2; yy = y0 + 30 + fy * ch + ch / 2
            ap = min(1, max(0, (lt * 18 - i * 0.6) / 3))
            if ap <= 0: i += 1; continue
            tarjeta(F, xx, yy, ch * 0.92, t, lleno=i < n_on, k=back(ap), col=GAV if i == 0 else hx(("C8C2B4", "8E9CC4", "F4F1EA", "B5623A")[i % 4]))
            i += 1

def esc_C(F, t, lt, e):
    escenario(F, t, "oficina", piso=1330)
    with camara(F, lt, desde=1.6, hasta=1.0, centro=(220, 820), t0=0.0, dur=0.7):
        album(F, t, lt, n_on=1)
    contador(F, 1, y=1540)
    if lt > 1.2: chip(F, 540, CHIP_Y, "61 POR ENCONTRAR", 80, col=AMA, k=back((lt - 1.2) / 0.3))
    parte(F)

def esc_D(F, t, lt, e):
    tl = T(3, "ladrones", -0.25); tp = T(3, "pájaros", 0.35); tq = T(3, "persecuciones", -0.1)
    if lt < tp:                                               # una gaviota tranquila... en la autopista
        escenario(F, t, "autopista", x=60 * lt, piso=1330)
        with camara(F, lt, desde=1.0, hasta=1.15, centro=(540, 1300), t0=0, dur=max(0.3, tp)):
            animal(F, 540, 1480, "pajaro", tam=520, col=GAV, t=t, k=back(min(1, lt / 0.35)))
        chip(F, 540, CHIP_Y, "¿AVES AQUÍ?", 90, col=CIAN, k=back((lt - 0.3) / 0.3))
        parte(F); return
    escenario(F, t, "autopista", x=900 * lt, piso=1330); destello(F, lt - tp, 0.08)
    if lt > tq:
        helicoptero(F, lerp(1300, 820, ease((lt - tq) / 0.6)), 760, tam=440, t=t, faro=1)
    coche(F, 620, 1520, tam=760, tipo="deportivo", t=t, vel=1,
          quien=lambda f, x, y, s: persona(f, "ladron", x, y, tam=s, t=t, gesto="maneja", prop=False),
          copiloto=lambda f, x, y, s: persona(f, "ladrona", x, y, tam=s, t=t, gesto="sorpresa" if lt > tl else "quieto", prop=False))
    if lt > tl: coche(F, lerp(-500, 40, ease((lt - tl) / 0.8)), 1560, tam=560, tipo="patrulla", t=t, vel=1)
    if lt > tl + 0.3: chip(F, 540, CHIP_Y, "ALERTA MÁXIMA", 88, col=ROSA, k=back((lt - tl - 0.3) / 0.3))
    glitch(F, 870, 1250, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)
    parte(F)

def esc_E(F, t, lt, e):
    te = T(4, "experto", -0.25)
    if lt < te:
        manglar(F, t, x=60 * t)
        with camara(F, lt, desde=1.0, hasta=1.15, centro=(540, 1100), t0=0, dur=0.4):
            pelicano_vuela(F, t, 540, 1340, tam=560)
        chip(F, 540, CHIP_Y, "EN UN JUEGO DE ROBOS", 60, col=CIAN, k=back((lt - 0.2) / 0.3))
    else:
        u = lt - te; manglar(F, t, x=400 * lt)
        aerobote(F, 600, 1300, tam=780, t=t, k=back(min(1, u / 0.35)),
                 quien=lambda f, x, y, s: persona(f, "explorador", x, y, tam=s, t=t, lt=u, gesto="apunta", prop="lupa"))
        destello(F, u, 0.08)
        if u > 0.6: chip(F, 540, CHIP_Y, "LIBRETA EN MANO", 84, col=LIMA, k=back((u - 0.6) / 0.3))
    glitch(F, 880, 1720, tam=262, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)
    parte(F)

def dia(F, t, x=0.0, agua=1290):
    """la vida real: canal de día (fondo propio, sin ningún lugar reconocible)"""
    c = F.c; c.set_source(lgrad(0, 0, 0, agua, [(0, hx("1C86E0")), (0.7, hx("7FD3FF")), (1, hx("DDF6FF"))])); c.rectangle(-400, -400, 1900, 2800); c.fill()
    c.arc(880, 260, 95, 0, 6.3); c.set_source_rgba(1, 0.96, 0.7, 1); c.fill(); F.g.arc(880, 260, 120, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.5); F.g.fill()
    for i in range(5):
        xx = (i * 330 + t * 14 - x * 0.04) % 1650 - 300; yy = 330 + 190 * az(i, 1); [(c.arc(xx + dx, yy + dy, r, 0, 6.3), c.set_source_rgba(1, 1, 1, 0.95), c.fill()) for dx, dy, r in ((0, 0, 52), (55, -22, 62), (115, 0, 50), (58, 16, 56))]
    for i in range(9):
        w = 190; xx = (i * 215 - x * 0.12) % 1935 - 400; h = 190 + 260 * az(i, 2); cc = hx(("FFB9A0", "FFF1D6", "9FE0D2", "FFD27A")[i % 4])
        _pieza(c, _pe_traza_rr(xx, agua - 60 - h, w, h + 60, 8), cc, (xx, agua - 60 - h, xx + w, agua), lw=4, brillo=False)
        for a in range(int(h // 70)):
            for b in range(3): rrect(c, xx + 22 + b * 54, agua - 34 - h + a * 70, 36, 42, 5); c.set_source_rgba(0.25, 0.5, 0.75, 0.75); c.fill()
    for i in range(12): xx = (i * 170 - x * 0.2) % 2040 - 450; c.arc(xx, agua - 20, 74, 0, 6.3); c.set_source_rgba(*hx("2FA562" if i % 2 else "3CBF74")); c.fill()
    c.set_source(lgrad(0, agua, 0, 1920, [(0, hx("38C6D9")), (1, hx("0B5FA8"))])); c.rectangle(-400, agua, 1900, 1400); c.fill()
    for i in range(40):
        yy = agua + 22 + 560 * az(i, 3) ** 1.5; q = 0.5 + (yy - agua) / 400; xx = (az(i, 4) * 1700 - x * q + 40 * math.sin(t + i)) % 1700 - 300; rrect(c, xx, yy, 130 * q, 9 * q, 4 * q); c.set_source_rgba(1, 1, 1, 0.5); c.fill()

def esc_F(F, t, lt, e):
    tv = T(5, "verdad", -0.35); c = F.c; u = lt
    d = 560 * (1 - ease(u / 0.35)); juntos = lt > tv
    for lado in (0, 1):
        F.save(); [(q.new_path(), q.rectangle(lado * 540 + (d if lado else -d), 0, 540, 1920), q.clip()) for q in F.both()]
        if lado: dia(F, t, x=60 * t, agua=1200)
        else: escenario(F, t, "playa", x=60 * t, piso=1200)
        F.save(); [q.translate(d if lado else -d, 0) for q in F.both()]
        x = 760 if lado else 220
        animal(F, x, 1210 + 10 * math.sin(t * 2 + lado), "pelicano", tam=330, t=t, mira=0.3)
        animal(F, x + 200, 1230, "pajaro", tam=190, col=GAV, t=t)
        F.restore(); F.restore()
    c.rectangle(533, 0, 14, 1920); c.set_source_rgba(1, 1, 1, ease(u / 0.3)); c.fill()
    chip(F, 270, 760, "JUEGO", 56, col=ROSA, k=back((u - 0.3) / 0.3)); chip(F, 810, 760, "VIDA REAL", 56, col=CIAN, k=back((u - 0.45) / 0.3))
    if juntos:
        destellos(F, 540, 1150, t, n=16, rad=460, k=back(min(1, (lt - tv) / 0.3)) * max(0, 1 - max(0, lt - tv - 0.7) / 0.3))
        chip(F, 540, CHIP_Y, "CASI TODAS", 96, col=AMA, k=back((lt - tv) / 0.3))
    parte(F)

def esc_G(F, t, lt, e):
    tc = T(6, "costa", -0.2); tb = T(6, "bosque", -0.2)
    if lt < tc:
        escenario(F, t, "mar", x=80 * t, piso=1260); animal(F, 560, 1330 + 14 * math.sin(t * 2), "pelicano", tam=560, t=t, k=back(min(1, lt / 0.3)))
        n = 20
    elif lt < tb:
        u = lt - tc; escenario(F, t, "playa", x=80 * t, piso=1300); animal(F, 560, 1440, "pajaro", tam=520, col=GAV, t=t, k=back(min(1, u / 0.3))); destello(F, u, 0.08)
        n = 41
    else:
        u = lt - tb; escenario(F, t, "bosque", x=40 * t, piso=1330)
        F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(0.02, 0.02, 0.15, 0.45); F.c.paint(); F.c.restore()
        animal(F, 560, 1420, "buho", tam=520, t=t, k=back(min(1, u / 0.3))); destello(F, u, 0.08)
        n = 62 if u > 0.5 else 55
    contador(F, n, k=1.0, y=CHIP_Y, x=540)
    parte(F)

def esc_H(F, t, lt, e):
    esc_A(F, t, lt, e, final=True)
    fin = e["fin"] - e["ini"]
    if lt > fin - 1.3: chipb(F, 1590, "PARTE 2 HOY →", 64, col=AMA, k=back((lt - fin + 1.3) / 0.3))
    parte(F)

def gesto_m(t):
    if t < ini(1): return "wow"
    if ini(1) <= t < tw(1, "anotada"): return "duda"
    if tw(1, "anotada") <= t < ini(2) or ini(4) <= t < tw(4, "experto") or tw(5, "verdad") <= t < ini(6) or t >= ini(7): return "wow"
    if ini(3) <= t < ini(4): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDEFGH"}

def sfx():
    r = [("whoosh", 0.0, 0.16), ("magia", tw(1, "gaviota"), 0.14), ("tecla", tw(1, "rato"), 0.14), ("caja", tw(1, "anotada"), 0.14)]
    r += [("whoosh", ini(2), 0.18), ("acelera", ini(3), 0.12), ("sirena", tw(3, "ladrones"), 0.07), ("derrape", tw(3, "persecuciones"), 0.08)]
    r += [("whoosh", tw(4, "experto") - 0.25, 0.2), ("acelera", tw(4, "experto"), 0.08), ("whoosh", ini(5), 0.2), ("magia", tw(5, "verdad") - 0.3, 0.16)]
    r += [("salto", ini(6), 0.12), ("salto", tw(6, "costa"), 0.12), ("salto", tw(6, "bosque"), 0.12), ("whoosh", ini(7), 0.18)]
    return r

if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
