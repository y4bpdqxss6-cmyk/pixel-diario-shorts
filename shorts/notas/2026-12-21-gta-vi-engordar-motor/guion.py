"""Short Pixel Diario 2026-12-21 (noche) — GTA VI: ¿Qué pasa si comes demasiado? (Parte 2). Guion de la cola (2026-12-21-2-gta-vi-engordar).
Todo genérico: persona("ladron") con antifaz y playera a rayas (nunca la ropa, pelo ni tatuajes de los protagonistas), hamburguesas,
pesas, calendario y celular sin marcas; sin logos, letras ni tiendas del juego. Técnica NORMAL (juego de 2026); la versión de 2004 con bloques().
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "GTA VI te engorda si comes demasiada comida rápida.", "Ge Te A seis te engorda si comes demasiada comida rápida.", 0.94),
 ("B", "Una hamburguesa, otra, otra más… y el cuerpo cambia.", "Una hamburguesa, otra, otra más... y el cuerpo cambia.", 0.95),
 ("C", "Pero también funciona al revés: vas al gimnasio…", "Pero también funciona al revés: vas al gimnasio...", 0.97),
 ("D", "baja el peso, poco a poco, y sale el músculo.", "baja el peso, poco a poco, y sale el músculo.", 0.96),
 ("E", "Y eso no es lo más raro: si casi no duermes, se te nota en la cara.", "Y eso no es lo más raro: si casi no duermes, se te nota en la cara.", 0.97),
 ("F", "Y las fiestas de varios días también te dejan marcado.", "Y las fiestas de varios días también te dejan marcado.", 0.95),
 ("G", "La idea no es nueva: viene de San Andreas, de 2004, y volvió.", "La idea no es nueva: viene de San Andreas, de dos mil cuatro, y volvió.", 0.96),
 ("H", "Así que piénsalo dos veces antes de la comida rápida en GTA VI.", "Así que piénsalo dos veces antes de la comida rápida en Ge Te A seis.", 0.94),
]
preparar(SEG)
motor.SUBS["claves"] = ["engorda", "rápida", "hamburguesa", "cuerpo", "revés", "gimnasio", "peso", "músculo", "raro", "duermes", "cara",
                        "fiestas", "marcado", "nueva", "San", "Andreas", "2004", "volvió", "dos", "veces"]
motor._UNION = (set(motor._UNION) | {"gta"}) - {"más", "mas"}
GANCHO["texto"] = "COMES Y ENGORDAS"; GANCHO["resalta"] = ["ENGORDAS"]; GANCHO["y"] = 420

AMA, ROJ, LIMA, CIAN, ROSA = hx("FFE53B"), hx("FF5A6E"), hx("6BF178"), hx("3FE3FF"), hx("FF6FB0")
CHIP_Y = 460
def T(seg, pal, d=0.0): return tw(seg, pal) + d - ini(seg)
def destello(F, u, dur=0.12):
    al = max(0.0, 1 - abs(u) / dur)
    if al > 0: F.c.save(); F.c.identity_matrix(); F.c.set_source_rgba(1, 1, 0.92, al * 0.85); F.c.paint(); F.c.restore()
def parte(F): chip(F, 880, 143, "PARTE 2/2", 40, col=AMA, k=1.0, glow=0.5)
def ladron(F, x, y, tam, t, lt, **kw):
    persona(F, "ladron", x, y, tam, t=t, lt=lt, **kw)

# ---------- A / B / H: la misma tienda, la misma persona, la torre de hamburguesas ----------
PX, PY, PT = 400, 1450, 600                                      # persona: mismo lugar y tamaño en A, B y H
HX, HY = 800, 1360
def tienda(F, t, lt, n_h, cu, gancho=False, golpes=()):
    escenario(F, t, "tienda", piso=1300)
    k_h = 1.0
    # la última hamburguesa cae desde arriba con gravedad
    dy = 0.0
    for g in golpes:
        if lt > g: dy, _, _ = cae(lt, g, alto=520)
    sq = 0.0
    for g in golpes: sq = max(sq, resorte(lt, g) if lt > g else 0.0)
    hamburguesa(F, HX, HY, 170, t=t, n=n_h, bambolea=0.7, k=k_h)
    ladron(F, PX, PY, PT, t, lt, cuerpo=cu, gesto="come", prop="hamburguesa", cara="feliz")

def esc_A(F, t, lt, e, final=False):
    golpes = (0.0, 0.9, 1.8) if not final else (0.0, -1, -2)
    n = sum(1 for g in golpes if lt > g)
    cu = min(1.1, 0.2 + 0.25 * sum(1 for g in golpes if lt > g + 0.15))
    with camara(F, lt, desde=1.08, hasta=1.0, centro=(560, 1150), t0=0.0, dur=0.25):
        tienda(F, t, lt, n, cu, gancho=True)
    for g in golpes: destello(F, lt - g - 0.15, 0.06)

def esc_B(F, t, lt, e):
    pal = [T(1, "otra", -0.15), T(1, "más", -0.15), T(1, "cambia", -0.2)]
    n = 3 + sum(1 for p in pal if lt > p) - (1 if lt > pal[2] else 0)
    cu = 0.95 + 0.1 * sum(1 for p in pal if lt > p)
    tienda(F, t, lt, n, min(1.2, cu))
    for p in pal: destello(F, lt - p, 0.06)
    barra(F, 540, 300, 560, 70, p=min(1, 0.62 + 0.12 * sum(1 for p in pal if lt > p)), col="lima", texto="PESO", t=t, lleno_rojo=True, k=back(min(1, lt / 0.3)))
    if lt > pal[2]: chip(F, 540, CHIP_Y, "+1 TALLA", 84, col=ROJ, k=back((lt - pal[2]) / 0.3))
    parte(F)

# ---------- C / D: gimnasio ----------
def esc_C(F, t, lt, e):
    tg = T(2, "gimnasio", -0.25)
    escenario(F, t, "gimnasio", piso=1320)
    destello(F, lt, 0.08)
    ladron(F, 540, 1480, 600, t, lt, cuerpo=1.2, gesto="levanta" if lt > tg else "quieto", cara="concentrado" if lt > tg else "sorpresa", prop=False)
    barra(F, 540, 300, 520, 64, p=0.98, col="lima", texto="PESO", t=t, lleno_rojo=True)
    if lt > tg: chip(F, 540, CHIP_Y, "DÍA 1", 84, col=CIAN, k=back((lt - tg) / 0.3))
    parte(F)

def esc_D(F, t, lt, e):
    tm = T(3, "músculo", -0.3)
    u = ease(lt / max(0.4, tm))
    escenario(F, t, "gimnasio", x=0, piso=1320)
    with camara(F, lt, desde=1.0, hasta=1.06, centro=(540, 1100), t0=tm, dur=0.1):
        ladron(F, 540, 1480, 600, t, lt, cuerpo=1.2 * (1 - u), musculo=ease((lt - tm) / 0.5), gesto="levanta" if lt < tm else "festeja", cara="concentrado" if lt < tm else "feliz")
        if lt > tm: destellos(F, 540, 1050, t, n=14, rad=420, k=back(min(1, (lt - tm) / 0.3)))
    destello(F, lt - tm, 0.08)
    barra(F, 540, 300, 520, 64, p=0.98 - 0.7 * u, col="lima", texto="PESO", t=t, lleno_rojo=True)
    barra(F, 540, 430, 520, 64, p=0.15 + 0.75 * ease((lt - tm + 0.2) / 0.6), col="cielo", texto="MÚSCULO", t=t, k=back(min(1, lt / 0.3)))
    parte(F)

# ---------- E: no duermes (ciudad de noche, lluvia, celular con la hora) ----------
def pantalla_hora(h):
    def p(F, x, y, w, h_):
        c = F.c; rrect(c, x, y, w, h_, 18); c.set_source_rgba(0.05, 0.06, 0.14, 1); c.fill()
        texto(c, h, x + w / 2, y + h_ * 0.55, w * 0.26, hx("FFFFFF"))
    return p
def esc_E(F, t, lt, e):
    tc = T(4, "cara", -0.35); tdu = T(4, "duermes", -0.3)
    escenario(F, t, "ciudad", piso=1330)
    lluvia(F, t, fuerza=0.8, piso=1330, rayos=False)
    horas = ["1:00", "2:00", "3:00", "4:00", "5:00"]
    i = min(4, int(max(0, lt - 0.2) / 0.9))
    if lt < tc:
        ladron(F, 380, 1470, 540, t, lt, cara="neutral" if lt < tdu else "triste", gesto="sostiene", prop=False)
        celular(F, 680, 1120, tam=360, t=t, pantalla=pantalla_hora(horas[i]), k=back(min(1, lt / 0.3)))
    else:
        u = lt - tc
        with camara(F, lt, desde=1.0, hasta=1.5, centro=(460, 820), t0=tc, dur=0.35):
            ladron(F, 380, 1470, 540, t, lt, cara="cansado", gesto="quieto", prop=False)
        destello(F, u, 0.07)
        chip(F, 540, CHIP_Y, "OJERAS", 90, col=ROSA, k=back(u / 0.3))
    glitch(F, 900, 1320, tam=270, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)
    parte(F)

# ---------- F: fiestas de varios días ----------
def esc_F(F, t, lt, e):
    escenario(F, t, "discoteca", piso=1330)
    can = lt > T(5, "marcado", -0.4)
    ladron(F, 450, 1480, 600, t, lt, cara="cansado" if can else "contento", gesto="baila", cuerpo=0.2, prop=False)
    calendario(F, 850, 900, 270, t=t, dia=1, hojas=min(3, max(0, (lt - 0.2) / 0.55)), col="morado", texto_arriba="DÍA", k=back(min(1, lt / 0.3)))
    if lt > 0.5: chip(F, 540, CHIP_Y, "SIN DORMIR", 84, col=AMA, k=back((lt - 0.5) / 0.3))
    parte(F)

# ---------- G: 2004 (con bloques) junto a ahora ----------
def esc_G(F, t, lt, e):
    tsa = T(6, "San", -0.3); tv = T(6, "volvió", -0.3)
    escenario(F, t, "playa_dia", piso=1320)
    infla = 0.2 + 0.9 * (0.5 + 0.5 * math.sin(lt * 3.2)) * (lt > tsa)
    if lt > tsa:
        with bloques(F, t) as tq:
            persona(F, "ladron", 370, 1470, 480, t=tq, lt=lt, cuerpo=infla, gesto="come", prop="hamburguesa", col=hx("6E8BFF"))
        chip(F, 370, 820, "2004", 64, col=CIAN, k=back((lt - tsa) / 0.3))
        destello(F, lt - tsa, 0.07)
    with camara(F, lt, desde=1.0, hasta=1.0, centro=(540, 1100)):
        ladron(F, 660 if lt > tsa else 540, 1470, 480 if lt > tsa else 580, t, lt, cuerpo=infla, gesto="come", prop="hamburguesa")
    if lt > tsa: chip(F, 660, 820, "HOY", 64, col=ROSA, k=back((lt - tsa - 0.15) / 0.3))
    if lt > tv: chip(F, 540, CHIP_Y, "22 AÑOS DESPUÉS", 72, col=AMA, k=back((lt - tv) / 0.3))
    glitch(F, 945, 1340, tam=250, gesto="feliz", gesto2="sorpresa", t=t, lt=lt - 0.05)
    parte(F)

def esc_H(F, t, lt, e):
    esc_A(F, t, lt, e, final=True)
    fin = e["fin"] - e["ini"]
    if lt > fin - 1.5: chip(F, 520, 240, "¿LO JUGASTE?", 64, col=LIMA, k=back((lt - fin + 1.5) / 0.3))
    parte(F)

def gesto_m(t):
    if t < ini(1): return "wow"
    if ini(2) <= t < ini(3): return "duda"
    if ini(3) <= t < ini(4): return "feliz"
    if ini(4) <= t < tw(4, "cara") or ini(6) <= t < ini(7): return "duda"
    if tw(4, "cara") <= t < ini(5) or tw(6, "volvió") <= t < ini(7): return "wow"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDEFGH"}

def sfx():
    r = [("whoosh", 0.0, 0.16), ("caja", 0.9, 0.1), ("caja", 1.8, 0.1)]
    r += [("caja", tw(1, "otra"), 0.12), ("caja", tw(1, "más"), 0.12), ("rompe", tw(1, "cambia"), 0.12)]
    r += [("whoosh", ini(2), 0.18), ("salto", tw(3, "músculo"), 0.12), ("whoosh", ini(4), 0.18), ("trueno", ini(4) + 0.3, 0.16)]
    r += [("tecla", tw(4, "duermes"), 0.12), ("ritmo", ini(5), 0.12), ("magia", tw(6, "San"), 0.16), ("whoosh", ini(7), 0.18)]
    return r

if __name__ == "__main__": producir(ESCENAS, sfx, modo="epico")
