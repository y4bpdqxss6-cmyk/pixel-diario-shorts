"""Prueba del director de arte, 21 dic 2026: tomas del guion de la cola de esta noche (GTA VI: ¿Qué pasa si comes demasiado?).
Con el motor de ayer (no sabe complexión, hamburguesas, pesas, calendario ni lluvia) se hace lo que pedía el guion a mano:
estirar a la persona en x, pilas de discos planos, chips. Con el de hoy usa persona(cuerpo=, musculo=), hamburguesa(), pesa(),
calendario(), lluvia() y cara="cansado". Todo genérico: pareja de ladrones con antifaz, comida y pesas sin marcas.
Ejecutar: python3 guion-prueba-engordar.py [--test t1 t2 ...]   (MOTOR_DIR = carpeta del motor)"""
import os, sys
sys.path.insert(0, os.environ.get("MOTOR_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
from motor import _pieza, _pe_traza_rr, _mezcla
NUEVO = hasattr(motor, "hamburguesa")

SEG = [
 ("A", "GTA VI te engorda si comes demasiada comida rápida.", "Ge Te A seis te engorda si comes demasiada comida rápida.", 1.0),
 ("B", "Una hamburguesa, otra, otra más… y el cuerpo cambia.", "Una hamburguesa, otra, otra más... y el cuerpo cambia.", 1.0),
 ("C", "Pero vas al gimnasio, baja el peso y sale el músculo.", "Pero vas al gimnasio, baja el peso y sale el músculo.", 1.0),
 ("D", "Y si casi no duermes, se te nota en la cara.", "Y si casi no duermes, se te nota en la cara.", 1.0),
 ("E", "Y las fiestas de varios días también te dejan marcado.", "Y las fiestas de varios días también te dejan marcado.", 1.0),
]
preparar(SEG)
motor.SUBS["claves"] = ["engorda", "comida", "hamburguesa", "cuerpo", "gimnasio", "músculo", "duermes", "cara", "fiestas", "días"]
GANCHO["texto"] = "COMES Y ENGORDAS"; GANCHO["resalta"] = ["ENGORDAS"]; GANCHO["y"] = 420
AMA, ROJ, LIMA = hx("FFE53B"), hx("FF5A6E"), hx("6BF178")
def T(seg, pal, d=0.0): return tw(seg, pal) + d - ini(seg)

def gente(F, x, y, tam, t, lt, cuerpo=0.0, musculo=0.0, gesto="quieto", cara="feliz", prop=True, oficio="ladron"):
    if NUEVO:
        persona(F, oficio, x, y, tam, cara=cara, gesto=gesto, t=t, lt=lt, cuerpo=cuerpo, musculo=musculo, prop=prop)
    else:                                                       # lo que pedía el guion con el motor de ayer: estirar en x
        cara_ = cara if cara != "cansado" else "triste"; g_ = gesto if gesto not in ("levanta", "come") else "sostiene"
        F.save(); [(q.translate(x, y), q.scale(1 + 0.3 * max(0, cuerpo) + 0.12 * musculo, 1), q.translate(-x, -y)) for q in F.both()]
        persona(F, oficio, x, y, tam, cara=cara_, gesto=g_, t=t, lt=lt, prop=prop); F.restore()

def hamb(F, x, y, tam, t, n=1, k=1.0, mordida=0, bambolea=0.0):
    if NUEVO: hamburguesa(F, x, y, tam, t=t, k=k, n=n, mordida=mordida, bambolea=bambolea); return
    c = F.c; s = tam / 200
    for i in range(n):                                          # a mano: tres rrect planos por hamburguesa
        yy = y - i * 120 * s
        for dy, h, col in ((-30, 26, "E9A14C"), (-56, 26, "7A4128"), (-104, 46, "F0A44A")):
            rrect(c, x - 90 * s, yy + dy * s, 180 * s, h * s, 12 * s); c.set_source_rgba(*hx(col)[:3], k); c.fill()

def esc_A(F, t, lt, e):
    escenario(F, t, "tienda", piso=1300)
    cu = min(1.0, 0.25 + 0.25 * sum(1 for w in (0.2, 1.0, 1.8) if lt > w))
    hamb(F, 800, 1330, 300, t, n=4, bambolea=0.8)
    gente(F, 420, 1420, 600, t, lt, cuerpo=cu, gesto="come", prop="hamburguesa" if NUEVO else True)
    barra(F, 540, 330, 560, 70, p=0.3 + 0.5 * cu, col="lima", texto="PESO", t=t, lleno_rojo=True)

def esc_B(F, t, lt, e):
    escenario(F, t, "tienda", piso=1300)
    n = 1 + sum(1 for p in ("otra", "más", "cambia") if lt > T(1, p, -0.2))
    cu = 0.4 + 0.2 * (n - 1)
    hamb(F, 790, 1330, 300, t, n=n, bambolea=0.6)
    gente(F, 400, 1420, 600, t, lt, cuerpo=cu, gesto="come", prop="hamburguesa" if NUEVO else True)
    barra(F, 540, 330, 560, 70, p=0.45 + 0.15 * n, col="lima", texto="PESO", t=t, lleno_rojo=True)
    if lt > T(1, "cambia"): chipb(F, 1180, "+1 TALLA", 70, col=ROJ, k=back((lt - T(1, "cambia")) / 0.3))

def esc_C(F, t, lt, e):
    escenario(F, t, "gimnasio", piso=1320)
    u = ease((lt - T(2, "peso", -0.3)) / 1.6)
    gente(F, 540, 1460, 620, t, lt, cuerpo=1.0 - u, musculo=ease((lt - T(2, "músculo", -0.6)) / 0.8), gesto="levanta" if NUEVO else "sostiene", cara="concentrado")
    if not NUEVO: rrect(F.c, 300, 960, 480, 16, 8); F.c.set_source_rgba(0.75, 0.78, 0.88, 1); F.c.fill()
    barra(F, 540, 300, 520, 64, p=1 - 0.7 * u, col="lima", texto="PESO", t=t, lleno_rojo=True)
    barra(F, 540, 390, 520, 64, p=0.2 + 0.7 * u, col="cielo", texto="MÚSCULO", t=t)

def esc_D(F, t, lt, e):
    escenario(F, t, "ciudad", piso=1330)
    if NUEVO: lluvia(F, t, fuerza=1.0, piso=1330, rayos=True)
    gente(F, 380, 1470, 620, t, lt, cara="cansado" if lt > T(3, "nota", -0.3) else "neutral", gesto="quieto", prop=False)
    if NUEVO: calendario(F, 810, 900, 300, t=t, dia=2, hojas=min(3, max(0, (lt - 0.4) / 0.8)), col="rojo", texto_arriba="DÍA")
    else: chip(F, 810, 900, "3 AM", 80, col=AMA)

def esc_E(F, t, lt, e):
    escenario(F, t, "discoteca", piso=1330)
    gente(F, 470, 1470, 600, t, lt, cara="cansado" if lt > 0.8 else "contento", gesto="baila", cuerpo=0.3, prop=False)
    if NUEVO: calendario(F, 860, 860, 260, t=t, dia=1, hojas=min(3, max(0, (lt - 0.3) / 0.6)), col="morado", texto_arriba="DÍA")
    chipb(F, 1180, "3 DÍAS SEGUIDOS", 64, col=AMA, k=back(lt / 0.3))

ESCENAS = {k: globals()["esc_" + k] for k in "ABCDE"}
def sfx():
    return [("whoosh", 0.0, 0.16), ("pop", tw(1, "otra"), 0.14), ("pop", tw(1, "más"), 0.14), ("whoosh", ini(2), 0.16), ("whoosh", ini(3), 0.16), ("ritmo", ini(4), 0.1)]
if __name__ == "__main__": producir(ESCENAS, sfx, modo="aventura")
