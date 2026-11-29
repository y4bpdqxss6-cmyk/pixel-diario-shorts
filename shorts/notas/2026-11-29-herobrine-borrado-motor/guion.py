"""Short Pixel Diario 2026-11-29 (2.ª ejecución) — Minecraft borra a alguien que nunca existió (Herobrine).
Tema de temas.md (#53, Herobrine nunca existió). Nada de dibujar a Steve, a Herobrine, creepers ni el logo:
bosque genérico de árboles cuadrados con niebla, dos puntitos de luz blanca, ventana de foro genérica,
hoja de notas de versión genérica, goma de borrar. Paleta "bosque con niebla": verde menta + gris niebla + blanco frío.
Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Minecraft lleva años borrando a alguien que nunca existió.", "Máincraft lleva años borrando a alguien que nunca existió.", 0.98),
 ("B", "Se llama Herobrine. Nació en 2010, en un foro de internet.", "Se llama Jérobrain. Nació en dos mil diez, en un foro de internet.", 1.05),
 ("C", "Un jugador vio a otro minero mirándolo desde la niebla… y jugaba solo.", "Un jugador vio a otro minero mirándolo desde la niebla... y jugaba solo.", 1.02),
 ("D", "Pero en el juego no había nada. Y eso no es lo más raro.", "Pero en el juego no había nada. Y eso no es lo más raro.", 1.06),
 ("E", "Decían que era el hermano muerto de Notch, el creador.", "Decían que era el hermano muerto de Noch, el creador.", 1.05),
 ("F", "Pero Notch lo dijo claro: nunca tuvo un hermano.", "Pero Noch lo dijo claro: nunca tuvo un hermano.", 1.04),
 ("G", "Entonces, ¿por qué lo siguen borrando?", "Entonces, ¿por qué lo siguen borrando?", 1.0),
 ("H", "Es una broma: las notas de actualización dicen: «Removed Herobrine».", "Es una broma: las notas de actualización dicen: Rimúvd Jérobrain.", 1.03),
 ("I", "Y lo han repetido en muchas versiones.", "Y lo han repetido en muchas versiones.", 1.05),
 ("J", "Así que cada actualización borra otra vez… a alguien que nunca existió.", "Así que cada actualización borra otra vez... a alguien que nunca existió.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "BORRAN AL QUE NO EXISTE"
GANCHO["resalta"] = ["NO", "EXISTE"]
GANCHO["col"] = hx("7DFFC4")

MENTA, NIEBLA, BLANCO, VERDE, ROJO, PINO = hx("7DFFC4"), hx("B9C7C2"), hx("F2FFF9"), hx("2F6B4F"), hx("FF5A5F"), hx("143826")

# ---------- fondo: bosque de árboles cuadrados con niebla que se mueve ----------
rng = np.random.default_rng(1129)
ARBOLES = sorted([(rng.uniform(-80, W + 80), rng.uniform(0.35, 1.0), rng.uniform(0, 6.3)) for _ in range(22)], key=lambda a: a[1])
NIEBLAS = [(rng.uniform(-300, W), rng.uniform(600, 1700), rng.uniform(260, 520), rng.uniform(10, 30)) for _ in range(16)]
LUCES = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 3.5), rng.uniform(0, 6)) for _ in range(90)]
def fondo(F, t, oscuro=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("0B1A16")), (0.55, hx("16302A")), (1, hx("08110E"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # árboles: tronco + copa cuadrada, más claros y chicos al fondo
    for x, d, ph in ARBOLES:
        s = 120 * d; base = 1100 + 450 * d
        a = 0.25 + 0.6 * d
        xx = x + 6 * math.sin(t * 0.5 + ph)
        c.set_source_rgba(0.12 * d + 0.05, 0.09 * d + 0.04, 0.05, a); c.rectangle(xx - s * 0.18, base - s * 2.4, s * 0.36, s * 2.4); c.fill()
        c.set_source_rgba(0.08 + 0.1 * d, 0.22 + 0.2 * d, 0.14 + 0.1 * d, a); c.rectangle(xx - s * 0.75, base - s * 3.9, s * 1.5, s * 1.6); c.fill()
        c.set_source_rgba(0, 0, 0, 0.18 * a); c.rectangle(xx - s * 0.75, base - s * 2.6, s * 1.5, s * 0.3); c.fill()
    # suelo
    c.set_source(lgrad(0, 1500, 0, H, [(0, hx("1D3B2C", 0.0)), (0.3, hx("1D3B2C", 0.9)), (1, hx("0D1F17"))])); c.rectangle(0, 1500, W, H - 1500); c.fill()
    # bancos de niebla que se desplazan
    for x, y, r, v in NIEBLAS:
        xx = (x + t * v) % (W + 600) - 300
        c.set_source(rgrad(xx, y, 0, r, [(0, (*NIEBLA[:3], 0.16)), (1, (*NIEBLA[:3], 0))])); c.rectangle(xx - r, y - r, 2 * r, 2 * r); c.fill()
    for x, y, s, ph in LUCES:
        a = 0.25 + 0.25 * math.sin(t * 2.2 + ph); yy = (y - t * 10 * s) % H
        F.g.set_source_rgba(*MENTA[:3], a * 0.6); F.g.arc(x + 12 * math.sin(t + ph), yy, s, 0, 6.3); F.g.fill()
    if oscuro < 1:
        c.set_source_rgba(0, 0, 0, 1 - oscuro); c.rectangle(0, 0, W, H); c.fill()

# ---------- objetos genéricos ----------
def ojos(F, x, y, s, t, k=1.0):
    """dos puntitos de luz blanca en la niebla, que parpadean"""
    if k <= 0.01: return
    parp = 1.0 if (t % 3.1) > 0.15 else 0.15
    for dx in (-1, 1):
        for cc, a in ((F.c, 1), (F.g, 0.9)):
            cc.save(); cc.translate(x + dx * 46 * s, y); cc.scale(s * k, s * k * parp)
            cc.rectangle(-18, -10, 36, 20); cc.set_source_rgba(*BLANCO[:3], a * min(1, k)); cc.fill(); cc.restore()
    F.g.set_source(rgrad(x, y, 0, 190 * s, [(0, (*BLANCO[:3], 0.35 * k)), (1, (*BLANCO[:3], 0))])); F.g.arc(x, y, 190 * s, 0, 6.3); F.g.fill()

def goma(F, x, y, s, rot, k=1.0):
    """goma de borrar genérica (rosa con funda azul)"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -140, -50, 300, 120, 22); c.fill()
    c.set_source(lgrad(0, -60, 0, 60, [(0, hx("FFB3C1")), (1, hx("E06A86"))])); rrect(c, -150, -60, 300, 120, 22); c.fill()
    c.set_source(lgrad(0, -64, 0, 64, [(0, hx("6FA8FF")), (1, hx("2A5BC4"))])); c.rectangle(-30, -64, 180, 128); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3); rrect(c, -140, -50, 120, 22, 10); c.fill()
    c.restore()

def ventana_foro(F, x, y, w, h, t, k, lineas):
    """ventana de foro genérica con mensajes en barras"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 14, -h / 2 + 18, w, h, 22); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("E9F2EE")), (1, hx("C9D6D1"))])); rrect(c, -w / 2, -h / 2, w, h, 22); c.fill()
    c.set_source_rgba(*VERDE[:3], 1); rrect(c, -w / 2, -h / 2, w, 70, 22); c.fill(); c.rectangle(-w / 2, -h / 2 + 40, w, 30); c.fill()
    for i, col in enumerate((ROJO, hx("FFC94A"), MENTA)):
        c.set_source_rgba(*col[:3], 1); c.arc(-w / 2 + 40 + i * 40, -h / 2 + 35, 12, 0, 6.3); c.fill()
    for i in range(lineas):
        yy = -h / 2 + 120 + i * 95
        c.set_source_rgba(*VERDE[:3], 0.9); c.arc(-w / 2 + 60, yy + 20, 26, 0, 6.3); c.fill()
        ln = 0.45 + 0.4 * ((i * 37) % 10) / 10
        c.set_source_rgba(0.2, 0.25, 0.23, 0.75); rrect(c, -w / 2 + 110, yy, (w - 160) * ln, 18, 9); c.fill()
        c.set_source_rgba(0.2, 0.25, 0.23, 0.45); rrect(c, -w / 2 + 110, yy + 28, (w - 160) * ln * 0.7, 14, 7); c.fill()
    c.restore()

def hoja_notas(F, x, y, w, h, t, k, scroll=0.0, resalta=0.0, tachado=0.0, version="NOTAS DE VERSIÓN"):
    """hoja de notas de versión genérica; una línea dice 'Removed Herobrine'"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -w / 2 + 14, -h / 2 + 18, w, h, 16); c.fill()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, hx("F7FBF9")), (1, hx("DCE6E2"))])); rrect(c, -w / 2, -h / 2, w, h, 16); c.fill()
    texto(c, version, 0, -h / 2 + 60, 40, (*PINO[:3], 1), "Black")
    c.save(); c.rectangle(-w / 2, -h / 2 + 100, w, h - 120); c.clip()
    items = ["- Arreglos de iluminación", "- Más rápido al cargar", "- Nuevos bloques", "- Removed Herobrine", "- Corrige errores de sonido", "- Mejoras en cuevas"]
    for i, s in enumerate(items):
        yy = -h / 2 + 170 + i * 78 - scroll
        if "Herobrine" in s:
            if resalta > 0:
                c.set_source_rgba(*MENTA[:3], 0.55 * resalta); rrect(c, -w / 2 + 24, yy - 38, w - 48, 64, 12); c.fill()
            texto(c, s, -w / 2 + 44, yy, 40, (*PINO[:3], 1), "Black", ancla="l")
            if tachado > 0:
                font(c, 40); ww = c.text_extents(s).x_advance
                c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(8); c.move_to(-w / 2 + 40, yy - 12); c.line_to(-w / 2 + 40 + ww * tachado, yy - 12); c.stroke()
        else:
            texto(c, s, -w / 2 + 44, yy, 36, (0.3, 0.36, 0.34, 1), "Bold", ancla="l")
    c.restore(); c.restore()

def sello(F, x, y, s, txt, k, col=ROJO, rot=-0.15):
    if k <= 0.01: return
    kk = 1 + 1.6 * (1 - min(1, k))
    for cc, a in ((F.c, 1), (F.g, 0.6)):
        cc.save(); cc.translate(x, y); cc.rotate(rot); cc.scale(kk, kk)
        font(cc, s); w = cc.text_extents(txt).x_advance + s * 0.6
        rrect(cc, -w / 2, -s * 0.75, w, s * 1.5, 18); cc.set_source_rgba(*col[:3], a * min(1, k)); cc.set_line_width(10); cc.stroke()
        texto(cc, txt, 0, 0, s, (*col[:3], a * min(1, k)))
        cc.restore()

def caja(F, x, y, w, h, txt, k, col=MENTA, size=50):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0.05, 0.12, 0.1, 0.92); rrect(c, -w / 2, -h / 2, w, h, 20); c.fill_preserve()
    c.set_source_rgba(*col[:3], 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*col[:3], 1), "Black")
    c.restore()

def lupa(F, x, y, s, k=1.0):
    if k <= 0.01: return
    for cc, a in ((F.c, 1), (F.g, 0.4)):
        cc.save(); cc.translate(x, y); cc.scale(s * k, s * k)
        cc.set_source_rgba(*NIEBLA[:3], a); cc.set_line_width(22); cc.arc(0, 0, 110, 0, 6.3); cc.stroke()
        cc.set_line_width(36); cc.move_to(80, 80); cc.line_to(200, 200); cc.stroke()
        if cc is F.c: cc.set_source_rgba(0.7, 1, 0.9, 0.12); cc.arc(0, 0, 100, 0, 6.3); cc.fill()
        cc.restore()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / dur)), cy=H / 2 + 6 * math.sin(t * 9) * (1 if not final else 0.5))
    ojos(F, W / 2, 1040, 1.6, t, 1.0)
    # la goma pasa por encima de los ojos una y otra vez; los ojos vuelven a aparecer
    gx = W / 2 + 330 * math.sin(t * 2.4)
    goma(F, gx, 1130, 1.0, -0.25 + 0.08 * math.sin(t * 4.8), 1.0)
    for i in range(6):
        F.g.set_source_rgba(1, 0.75, 0.85, 0.35); F.g.arc(gx - 120 + 40 * i, 1210 + 12 * math.sin(t * 8 + i), 7, 0, 6.3); F.g.fill()
    F.restore()
    if final:
        kv = back((t - tw(9, "nunca")) / 0.35)
        if kv > 0: chip(F, W / 2, 470, "NUNCA EXISTIÓ", 64, col=MENTA, k=kv)

def esc_B(F, t, lt, e):
    fondo(F, t, 0.75)
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.2)))
    kf = back((t - tw(1, "foro")) / 0.45)
    ventana_foro(F, W / 2, 1060, 760, 520, t, kf, 4)
    F.restore()
    kn = back(lt / 0.35)
    glitch = 8 * math.sin(t * 40) if (t % 0.9) < 0.12 else 0
    texto(F.c, "HEROBRINE", W / 2 + glitch, 470, 110, (*BLANCO[:3], min(1, kn)), "Black")
    texto(F.g, "HEROBRINE", W / 2 - glitch, 470, 110, (*MENTA[:3], 0.6 * min(1, kn)), "Black")
    ka = back((t - tw(1, "2010")) / 0.35)
    if ka > 0: chip(F, W / 2, 620, "2010", 80, col=MENTA, k=ka)
    kb = back((t - tw(1, "foro")) / 0.35)
    if kb > 0: chipb(F, 1440, "UN FORO DE INTERNET", 52, col=MENTA, k=kb)

def esc_C(F, t, lt, e):
    fondo(F, t)
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.18, eio(lt / dur)), cx=W / 2 + lerp(0, 60, eio(lt / dur)))
    ko = ease((t - tw(2, "mirándolo")) / 0.6)
    ojos(F, 740, 980, 1.0, t, ko)
    F.restore()
    kj = back(lt / 0.35); km = back((t - tw(2, "minero")) / 0.35)
    if km <= 0.01: chip(F, W / 2, 450, "UN JUGADOR", 70, col=MENTA, k=kj)
    else: chip(F, W / 2, 450, "OTRO MINERO", 70, col=BLANCO, k=km)
    lin = ease(lt / 0.8)   # linterna que barre la niebla desde el primer cuadro
    F.g.set_source(rgrad(W / 2 + 280 * math.sin(lt * 1.6), 1000, 0, 260, [(0, (*NIEBLA[:3], 0.3 * lin)), (1, (*NIEBLA[:3], 0))]))
    F.g.rectangle(0, 600, W, 800); F.g.fill()
    ks = back((t - tw(2, "solo")) / 0.35)
    if ks > 0: chipb(F, 1440, "Y JUGABA SOLO", 58, col=ROJO, k=ks)

def esc_D(F, t, lt, e):
    fondo(F, t, 0.6)
    F.save(); F.cam(zoom=lerp(1.05, 1.0, ease(lt / 1.0)))
    # cuadrícula de bloques revisada con lupa
    for i in range(6):
        for j in range(4):
            x = 180 + i * 126; y = 720 + j * 126
            c = F.c; c.set_source_rgba(0.18, 0.32 + 0.04 * ((i + j) % 2), 0.25, 0.9); c.rectangle(x, y, 120, 120); c.fill()
    lx = W / 2 + 240 * math.sin(lt * 2.2); ly = 940 + 120 * math.sin(lt * 3.1)
    lupa(F, lx, ly, 1.0, back(lt / 0.4))
    F.restore()
    kn = back((t - tw(3, "nada")) / 0.35)
    if kn > 0: sello(F, W / 2, 470, 70, "NO HABÍA NADA", kn)
    kr = back((t - tw(3, "raro")) / 0.35)
    if kr > 0: chipb(F, 1440, "Y ESO NO ES LO MÁS RARO", 46, col=MENTA, k=kr)

def esc_E(F, t, lt, e):
    fondo(F, t, 0.55)
    F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / (e["fin"] - e["ini"]))), dx=lerp(-30, 30, eio(lt / 3)))
    kn = back((t - tw(4, "Notch")) / 0.4)
    caja(F, 310, 1000, 300, 140, "NOTCH", kn, col=BLANCO, size=60)
    kh = back((t - tw(4, "hermano")) / 0.4)
    if kh > 0:
        F.c.set_source_rgba(*NIEBLA[:3], 0.8 * min(1, kh)); F.c.set_line_width(8)
        F.c.move_to(460, 1000); F.c.line_to(550, 1000); F.c.stroke()
    caja(F, 750, 1000, 400, 140, "¿HERMANO?", kh, col=MENTA, size=50)
    F.restore()
    sello(F, W / 2, 760, 64, "RUMOR", back(lt / 0.35), col=hx("FFC94A"), rot=0.1)
    kc = back((t - tw(4, "creador")) / 0.35)
    if kc > 0: chip(F, W / 2, 470, "EL CREADOR", 64, col=MENTA, k=kc)

def esc_F(F, t, lt, e):
    fondo(F, t, 0.55)
    F.save(); F.cam(zoom=lerp(1.06, 1.12, eio(lt / (e["fin"] - e["ini"]))))
    caja(F, 310, 1000, 300, 140, "NOTCH", 1.0, col=BLANCO, size=60)
    F.c.set_source_rgba(*NIEBLA[:3], 0.8); F.c.set_line_width(8); F.c.move_to(460, 1000); F.c.line_to(550, 1000); F.c.stroke()
    caja(F, 750, 1000, 400, 140, "¿HERMANO?", 1.0, col=MENTA, size=50)
    kx = ease((t - tw(5, "nunca")) / 0.3)
    if kx > 0:
        for cc, a in ((F.c, 1), (F.g, 0.6)):
            cc.set_source_rgba(*ROJO[:3], a); cc.set_line_width(22); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            cc.move_to(590, 900); cc.line_to(590 + 320 * kx, 900 + 200 * kx); cc.stroke()
            if kx > 0.5:
                k2 = (kx - 0.5) * 2
                cc.move_to(910, 900); cc.line_to(910 - 320 * k2, 900 + 200 * k2); cc.stroke()
    F.restore()
    kc = back((t - tw(5, "claro")) / 0.35)
    if kc > 0: chip(F, W / 2, 470, "NUNCA TUVO HERMANO", 58, col=ROJO, k=kc)

def esc_G(F, t, lt, e):
    fondo(F, t, 0.7)
    F.save(); F.cam(zoom=lerp(1.15, 1.0, ease(lt / 1.0)))
    ojos(F, W / 2, 1000, 1.2, t, 1.0)
    gx = W / 2 + 280 * math.sin(t * 3)
    goma(F, gx, 1090, 0.85, -0.2, back(lt / 0.4))
    F.restore()
    for i in range(3):
        k = back((lt - 0.25 * i) / 0.35)
        if k > 0: texto(F.c, "?", W / 2 + (i - 1) * 260, 520 + 30 * math.sin(t * 3 + i), 150, (*MENTA[:3], min(1, k)), "Black")

def esc_H(F, t, lt, e):
    fondo(F, t, 0.5)
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / (e["fin"] - e["ini"]))))
    tr = tw(7, "Removed")
    sc = lerp(0, 78, ease((t - tw(7, "notas")) / 1.0))
    hoja_notas(F, W / 2 + 20, 900, 800, 640, t, back(lt / 0.45), scroll=sc, resalta=ease((t - tr) / 0.3), tachado=ease((t - tr - 0.5) / 0.6))
    F.restore()
    kb = back((t - tw(7, "broma")) / 0.35)
    if kb > 0: chip(F, W / 2, 470, "ES UNA BROMA", 72, col=MENTA, k=kb)

def esc_I(F, t, lt, e):
    fondo(F, t, 0.5)
    F.save(); F.cam(zoom=lerp(1.08, 1.0, ease(lt / 1.2)), dx=lerp(0, -30, eio(lt / 2)))
    for n in range(5):
        k = back((lt - 0.28 * n) / 0.4)
        hoja_notas(F, W / 2 - 90 + 50 * n, 1010 - 45 * n, 600, 480, t, k * 0.9, scroll=78, resalta=1, tachado=1, version="VERSIÓN NUEVA")
    F.restore()
    km = back((t - tw(8, "muchas")) / 0.35)
    if km > 0: chip(F, W / 2, 470, "UNA Y OTRA VEZ", 70, col=MENTA, k=km)

def gesto_hb(t):
    if ini(6) <= t < ini(7): return "duda"
    if tw(2, "solo") - 0.3 <= t < ini(3) + 0.5 or ini(5) <= t < ini(6) or ini(7) <= t < ini(8): return "wow"
    return "feliz"
usar_gestos(gesto_hb)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("whoosh", 0.05, 0.16), ("ding", tw(0, "existió"), 0.2, 1318),
            ("buzz", tw(1, "Herobrine"), 0.12), ("pop", tw(1, "2010"), 0.2, 900), ("pop", tw(1, "foro"), 0.2, 1100),
            ("whoosh", tw(2, "niebla"), 0.18), ("buzz", tw(2, "solo"), 0.14),
            ("boom", tw(3, "nada"), 0.2), ("ding", tw(3, "raro"), 0.18, 1568),
            ("pop", tw(4, "Notch"), 0.2, 800), ("pop", tw(4, "hermano"), 0.2, 1000),
            ("boom", tw(5, "nunca"), 0.22), ("whoosh", ini(6), 0.16),
            ("ding", tw(7, "broma"), 0.2, 1760), ("pop", tw(7, "Removed"), 0.22, 1300), ("whoosh", tw(7, "Removed") + 0.5, 0.16),
            ("pop", tw(8, "repetido"), 0.18, 900), ("pop", tw(8, "muchas"), 0.18, 1200),
            ("ding", tw(9, "nunca"), 0.2, 1318)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
