"""Short Pixel Diario 2026-12-06 (noche) — Minecraft corre dentro de Minecraft.
Guion de la cola (shorts/cola/2026-12-06-2-minecraft-dentro-de-minecraft.md). Nada de bloques con textura del juego,
personajes, Creeper ni logos: cubos lisos de colores, cables rojos, una pantalla de cuadritos con un paisaje inventado,
un monito cuadrado genérico y planos azules.
Paleta "taller de redstone": carbón + rojo vivo + verde lima (con tomas cian). Música "retro".
Subtítulos propios: 3-6 palabras, 76 px, en y 700 sobre caja oscura (antes y 760); chips abajo con chipb (antes arriba).
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Minecraft corre dentro de Minecraft, en una computadora hecha de bloques.", "Máinkraft corre dentro de Máinkraft, en una computadora hecha de bloques.", 1.0),
 ("B", "En 2022, un jugador llamado Sammyuri terminó su proyecto más loco.", "En dos mil veintidós, un jugador llamado Sámiuri terminó su proyecto más loco.", 1.13),
 ("C", "Una computadora de redstone: tiene procesador y pantalla, todo con piezas del juego.", "Una computadora de rédston: tiene procesador y pantalla, todo con piezas del juego.", 1.15),
 ("D", "Pero es lentísima: su reloj da un solo paso por segundo.", "Pero es lentísima: su reloj da un solo paso por segundo.", 1.04),
 ("E", "Y la pantalla tiene apenas 96 por 64 puntos… en una máquina del tamaño de una ciudad.", "Y la pantalla tiene apenas noventa y seis por sesenta y cuatro puntos... en una máquina del tamaño de una ciudad.", 1.15),
 ("F", "¿Cómo lograron jugar? Con un servidor especial que acelera la redstone miles de veces.", "¿Cómo lograron jugar? Con un servidor especial que acelera la rédston miles de veces.", 1.13),
 ("G", "Y ahí adentro puedes picar, fabricar y hasta caerte.", "Y ahí adentro puedes picar, fabricar y hasta caerte.", 1.06),
 ("H", "Le tomó meses de trabajo, entre clases de la escuela.", "Le tomó meses de trabajo, entre clases de la escuela.", 1.12),
 ("I", "Así que sí: Minecraft corre dentro de Minecraft, en una computadora hecha de bloques.", "Así que sí: Máinkraft corre dentro de Máinkraft, en una computadora hecha de bloques.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura, cortados en cada signo ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 700, 76, 900
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".,?…:" and len(_cur) >= 2: _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and _ng[-1][-1][0][-1] not in ".?…:" and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    _s["grp"] = _ng

def subs_grandes(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1])
    g = None
    for gg in s["grp"]:
        if gg[0][1] - 0.05 <= t: g = gg
    if g is None: g = s["grp"][0]
    c = F.c; font(c, SUB_SIZE, "Black")
    esp = c.text_extents("A A").x_advance - c.text_extents("AA").x_advance
    ws = [(p, c.text_extents(p[0]).x_advance) for p in g]
    tot = sum(w for _, w in ws) + esp * (len(ws) - 1)
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(0.92 + 0.08 * k, 0.92 + 0.08 * k); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.03, 0.02, 0.03, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.55, 1, 0.33, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MINECRAFT DENTRO DE MINECRAFT"
GANCHO["resalta"] = ["DENTRO"]
GANCHO["col"] = hx("7CFF4F")

# ---------- paleta ----------
CAR1, CAR2, CAR3 = hx("0B0A0E"), hx("1C1218"), hx("2E161C")
ROJO, ROJO2 = hx("FF3B3B"), hx("B0141E")
LIMA, LIMA2 = hx("7CFF4F"), hx("2FA81E")
CIAN, CIAN2 = hx("3FE6FF"), hx("1488B0")
AMAR = hx("FFD43B")
GRIS, GRIS2 = hx("9AA0B4"), hx("5A5F74")
PAPEL = hx("F4F0E6")
CHIP_Y = 1580

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def aclara(col, f): return tuple(min(1, v + (1 - v) * f) for v in col[:3]) + (1,)
def oscurece(col, f): return tuple(v * (1 - f) for v in col[:3]) + (1,)

# ---------- objetos básicos ----------
def cubo(c, x, y, a, col, al=1.0):
    """cubo isométrico liso: arriba claro, izquierda color, derecha oscuro"""
    top, izq, der = aclara(col, 0.35), col, oscurece(col, 0.4)
    c.move_to(x, y - a); c.line_to(x + a, y - a / 2); c.line_to(x, y); c.line_to(x - a, y - a / 2); c.close_path()
    c.set_source_rgba(*top[:3], al); c.fill()
    c.move_to(x - a, y - a / 2); c.line_to(x, y); c.line_to(x, y + a); c.line_to(x - a, y + a / 2); c.close_path()
    c.set_source_rgba(*izq[:3], al); c.fill()
    c.move_to(x, y); c.line_to(x + a, y - a / 2); c.line_to(x + a, y + a / 2); c.line_to(x, y + a); c.close_path()
    c.set_source_rgba(*der[:3], al); c.fill()

def tile(c, x, y, s, col, al=1.0):
    """bloque de frente con bisel (esquina arriba-izquierda en x, y)"""
    c.set_source_rgba(*col[:3], al); c.rectangle(x, y, s, s); c.fill()
    b = s * 0.16
    c.set_source_rgba(*aclara(col, 0.45)[:3], al); c.move_to(x, y); c.line_to(x + s, y); c.line_to(x + s - b, y + b); c.line_to(x + b, y + b); c.line_to(x + b, y + s - b); c.line_to(x, y + s); c.close_path(); c.fill()
    c.set_source_rgba(*oscurece(col, 0.45)[:3], al); c.move_to(x + s, y); c.line_to(x + s, y + s); c.line_to(x, y + s); c.line_to(x + b, y + s - b); c.line_to(x + s - b, y + s - b); c.line_to(x + s - b, y + b); c.close_path(); c.fill()

TCOLS = [ROJO, GRIS, LIMA, GRIS2, CIAN, GRIS]
def marco(c, x, y, w, nivel=0):
    """monitor hecho de bloques de frente; devuelve el rectángulo de su pantalla"""
    h = w * 0.75; b = w / 10
    x0, y0 = x - w / 2, y - h / 2
    nx, ny = 10, max(3, int(round(h / b)))
    bh = h / ny
    for i in range(nx):
        for j in range(ny):
            if 0 < i < nx - 1 and 0 < j < ny - 1: continue
            tile(c, x0 + i * b, y0 + j * bh, min(b, bh) * 1.0 + 0.5, TCOLS[(i + j + nivel) % len(TCOLS)])
    sx, sy, sw, sh = x0 + b, y0 + bh, w - 2 * b, h - 2 * bh
    c.set_source(lgrad(0, sy, 0, sy + sh, [(0, hx("06140A")), (1, hx("020804"))])); c.rectangle(sx, sy, sw, sh); c.fill()
    return sx, sy, sw, sh

def espejo(F, x, y, w, t, vel=0.55, glow=1.0):
    """monitor de bloques con otro monitor adentro, y otro, y otro (zoom infinito continuo)"""
    c = F.c
    sombra(F, x, y + w * 0.45, w * 0.6)
    F.g.set_source(rgrad(x, y, 20, w * 0.9, [(0, (*LIMA[:3], 0.22 * glow)), (1, (*LIMA[:3], 0))])); F.g.arc(x, y, w * 0.9, 0, 6.3); F.g.fill()
    sx, sy, sw, sh = marco(c, x, y, w, 0)
    r = 0.66
    k = (t * vel) % 1.0
    lvl = int(t * vel)
    c.save(); c.rectangle(sx, sy, sw, sh); c.clip()
    cyi = sy + sh / 2
    for i in range(7):
        wi = w * r ** (i + 1 - k)
        if wi < 6: break
        marco(c, x, cyi, wi, i + 1 + lvl)
    c.restore()
    # líneas de barrido en la pantalla
    for j in range(0, int(sh), 9):
        c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(sx, sy + j, sw, 3); c.fill()
    F.g.set_source_rgba(*LIMA[:3], 0.18 * glow); F.g.rectangle(sx, sy, sw, sh); F.g.fill()

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

# ---------- fondos ----------
def fondo_taller(F, t, top=CAR1, mid=CAR2, bot=CAR3, piso=1340, lin=ROJO, luz=ROJO):
    """pared oscura con cubitos que flotan lejos, luz detrás del protagonista y piso de cuadrícula en perspectiva"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, piso, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, piso + 900); c.fill()
    F.g.set_source(rgrad(W / 2, piso - 240, 20, 720, [(0, (*luz[:3], 0.17)), (1, (*luz[:3], 0))])); F.g.arc(W / 2, piso - 240, 720, 0, 6.3); F.g.fill()
    rr = np.random.default_rng(11)
    for i in range(26):
        x = rr.uniform(-40, W + 40); y = (rr.uniform(0, piso) - t * 26 * rr.uniform(0.5, 1.5)) % (piso + 80) - 40
        cubo(c, x, y, rr.uniform(8, 20), (lin, GRIS2, CIAN2)[i % 3], al=0.22)
    c.set_source(lgrad(0, piso, 0, H, [(0, mid), (1, bot)])); c.rectangle(-900, piso, W + 1800, H - piso + 900); c.fill()
    c.set_source_rgba(*lin[:3], 0.32); c.set_line_width(2)
    for i in range(-12, 13):
        c.move_to(W / 2 + i * 30, piso); c.line_to(W / 2 + i * 260, H + 200); c.stroke()
    for j in range(9):
        yy = piso + (H - piso) * ((j + (t * 0.5) % 1) / 9) ** 1.8
        c.move_to(-900, yy); c.line_to(W + 900, yy); c.stroke()

def fondo_rayos(F, t, col1, col2, rayos=LIMA, cy=1100):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    F.g.save(); F.g.translate(W / 2, cy); F.g.rotate(t * 0.4)
    for i in range(14):
        a = i * 2 * math.pi / 14; F.g.move_to(0, 0); F.g.arc(0, 0, 1500, a, a + 0.13); F.g.close_path()
        F.g.set_source_rgba(*rayos[:3], 0.08); F.g.fill()
    F.g.restore()

def fila_cubos(F, t, y, vel=120, a=26, al=0.8):
    """fila de cubos que corre por el piso (llena el tercio de abajo)"""
    c = F.c
    for i in range(-2, 16):
        x = (i * 2.2 * a + t * vel) % (W + 200) - 100
        if x < 340: continue   # zona libre de la mascota
        cubo(c, x, y + 8 * math.sin(i * 1.7), a, (ROJO, GRIS, LIMA, GRIS2)[i % 4], al=al)

# ---------- pantalla de cuadritos (96 x 64) con paisaje inventado ----------
def _paisaje():
    rr = np.random.default_rng(4); img = np.zeros((64, 96, 4), np.uint8)
    cielo = np.array([255, 196, 120]); cielo2 = np.array([255, 130, 60])   # BGR: azul claro → más fuerte
    for j in range(64):
        col = cielo + (cielo2 - cielo) * (j / 64)
        img[j, :, :3] = col.astype(np.uint8)
    alt = 38 + 6 * np.sin(np.arange(96) / 9) + 3 * np.sin(np.arange(96) / 3.3)
    for i in range(96):
        h = int(alt[i])
        img[h:h + 2, i, :3] = (60, 200, 90)     # pasto
        img[h + 2:h + 9, i, :3] = (40, 90, 150)  # tierra
        img[h + 9:, i, :3] = (110, 110, 120)     # piedra lisa
    for i in (14, 52, 80):                       # árboles cuadrados
        h = int(alt[i])
        img[h - 6:h, i:i + 2, :3] = (30, 70, 120)
        img[h - 12:h - 5, i - 3:i + 5, :3] = (40, 150, 50)
    img[6:12, 70:76, :3] = (120, 240, 255)        # sol cuadrado
    img[:, :, 3] = 255
    return img
_PAI = _paisaje()
_PAI_SURF = cairo.ImageSurface.create_for_data(bytearray(_PAI.tobytes()), cairo.FORMAT_ARGB32, 96, 64, 96 * 4)

def pantalla_pix(F, x, y, w, t, rejilla=1.0, a=1.0):
    """pantalla de 96 x 64 cuadritos (se dibuja escalada sin suavizar) dentro de un marco de bloques"""
    c = F.c; h = w * 64 / 96
    sombra(F, x, y + h * 0.62, w * 0.55)
    marco_w = w / 0.8
    c.save(); c.push_group()
    marco(c, x, y, marco_w, 2)
    sx, sy = x - w / 2, y - h / 2
    c.save(); c.translate(sx, sy); c.scale(w / 96, h / 64)
    c.set_source_surface(_PAI_SURF, 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.rectangle(0, 0, 96, 64); c.fill()
    c.restore()
    if rejilla > 0:
        c.set_source_rgba(0, 0, 0, 0.35 * rejilla); c.set_line_width(1)
        for i in range(97): c.move_to(sx + i * w / 96, sy); c.line_to(sx + i * w / 96, sy + h); c.stroke()
        for j in range(65): c.move_to(sx, sy + j * h / 64); c.line_to(sx + w, sy + j * h / 64); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    F.g.set_source_rgba(*CIAN[:3], 0.1 * a); F.g.rectangle(sx, sy, w, h); F.g.fill()
    return sx, sy, w, h

# ---------- otros objetos ----------
def plano(F, x, y, s, rot, a=1.0):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35 * a); c.rectangle(-182, -122, 380, 260); c.fill()
    c.set_source(lgrad(0, -130, 0, 130, [(0, hx("2E6FD8")), (1, hx("1A4AA8"))])); c.rectangle(-190, -130, 380, 260); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25 * a); c.set_line_width(1.5)
    for i in range(1, 19): c.move_to(-190 + i * 20, -130); c.line_to(-190 + i * 20, 130); c.stroke()
    for j in range(1, 13): c.move_to(-190, -130 + j * 20); c.line_to(190, -130 + j * 20); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.9 * a); c.set_line_width(5)
    c.rectangle(-130, -80, 120, 90); c.stroke(); c.rectangle(30, -60, 100, 140); c.stroke()
    c.move_to(-10, -35); c.line_to(30, -35); c.move_to(-70, 10); c.line_to(-70, 90); c.line_to(80, 90); c.stroke()
    c.restore()

def sello(F, x, y, s, txt, col, rot=-0.12, a=1.0):
    if s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    font(c, 150); w = c.text_extents(txt).x_advance + 90
    c.set_source_rgba(*col[:3], a); c.set_line_width(14); rrect(c, -w / 2, -110, w, 220, 30); c.stroke()
    texto(c, txt, 0, 0, 150, (*col[:3], a))
    c.restore()
    F.g.set_source_rgba(*col[:3], 0.3 * a); F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s, s); rrect(F.g, -w / 2, -110, w, 220, 30); F.g.set_line_width(14); F.g.stroke(); F.g.restore()

def cables(F, t, p, x0=120, y0=900, x1=960, y1=1450, col=ROJO):
    """pistas de cable rojo en ángulo recto que se encienden por partes (p de 0 a 1)"""
    c = F.c; rr = np.random.default_rng(21)
    rutas = []
    for k in range(9):
        xa = rr.uniform(x0, x1); ya = rr.uniform(y0, y1)
        pts = [(xa, ya)]
        for _ in range(4):
            if len(pts) % 2: pts.append((min(x1, max(x0, pts[-1][0] + rr.uniform(-300, 300))), pts[-1][1]))
            else: pts.append((pts[-1][0], min(y1, max(y0, pts[-1][1] + rr.uniform(-200, 200)))))
        rutas.append(pts)
    for k, pts in enumerate(rutas):
        on = p * 9 - k
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(0.35, 0.05, 0.07, 1); c.set_line_width(14)
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
        if on > 0:
            al = min(1, on) * (0.85 + 0.15 * math.sin(t * 9 + k))
            for cc, lw in ((c, 9), (F.g, 16)):
                cc.set_source_rgba(*col[:3], al); cc.set_line_width(lw)
                cc.move_to(*pts[0]); [cc.line_to(*q) for q in pts[1:]]; cc.stroke()
            for q in (pts[0], pts[-1]):
                cubo(c, q[0], q[1] - 6, 16, ROJO)

def chip_cubos(F, x, y, s, t, k=1.0):
    """procesador hecho de bloques: cuadro gris con patitas y núcleo que late"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    for i in range(7):
        for side in (-1, 1):
            c.set_source_rgba(*AMAR[:3], 1); c.rectangle(-150 + i * 46, side * 190 - (20 if side > 0 else 0) + (0 if side > 0 else 0), 24, 40 if side > 0 else 40); c.fill()
            c.rectangle(side * 190 - (20 if side > 0 else 0), -150 + i * 46, 40, 24); c.fill()
    for i in range(6):
        for j in range(6):
            tile(c, -170 + i * 57, -170 + j * 57, 57, GRIS2 if (i + j) % 2 else GRIS)
    pulse = 0.6 + 0.4 * math.sin(t * 6)
    tile(c, -57, -57, 114, ROJO)
    c.restore()
    F.g.set_source(rgrad(x, y, 10, 160 * s, [(0, (*ROJO[:3], 0.7 * pulse)), (1, (*ROJO[:3], 0))])); F.g.arc(x, y, 160 * s, 0, 6.3); F.g.fill()

def reloj(F, x, y, r, t, a=1.0):
    """reloj de pared: la manecilla da un solo salto por segundo"""
    c = F.c
    sombra(F, x, y + r * 1.15, r * 0.9)
    c.set_source(lgrad(0, y - r, 0, y + r, [(0, hx("FFFFFF")), (1, hx("D6DAE6"))])); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(r * 0.1); c.arc(x, y, r, 0, 6.3); c.stroke()
    for i in range(12):
        an = i * math.pi / 6
        c.set_source_rgba(0.1, 0.1, 0.15, 1); c.set_line_width(r * 0.04)
        c.move_to(x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78); c.line_to(x + math.cos(an) * r * 0.9, y + math.sin(an) * r * 0.9); c.stroke()
    paso = math.floor(t) + back((t % 1) / 0.18)
    an = -math.pi / 2 + paso * math.pi / 6
    c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(r * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.line_to(x + math.cos(an) * r * 0.72, y + math.sin(an) * r * 0.72); c.stroke()
    c.set_source_rgba(0.1, 0.1, 0.15, 1); c.arc(x, y, r * 0.08, 0, 6.3); c.fill()
    F.g.set_source_rgba(*ROJO[:3], 0.35); F.g.set_line_width(r * 0.1); F.g.arc(x, y, r, 0, 6.3); F.g.stroke()

def caracol(F, x, y, s, t):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    sombra(F, x, y + 40 * s, 140 * s)
    c.set_source(lgrad(0, -20, 0, 40, [(0, aclara(LIMA, 0.3)), (1, LIMA2)]))
    c.move_to(-130, 40); c.curve_to(-130, 0, -60, 10, 120, 10); c.curve_to(150, 10, 160, 40, 130, 40); c.close_path(); c.fill()
    for dx in (-118, -100):
        c.set_source_rgba(*LIMA2[:3], 1); c.set_line_width(6); c.move_to(-110, 10); c.line_to(dx - 10, -50); c.stroke()
        c.set_source_rgba(1, 1, 1, 1); c.arc(dx - 10, -55, 10, 0, 6.3); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(dx - 8, -55, 5, 0, 6.3); c.fill()
    c.set_source(rgrad(30, -40, 10, 90, [(0, aclara(ROJO, 0.4)), (1, ROJO2)])); c.arc(30, -40, 80, 0, 6.3); c.fill()
    c.set_source_rgba(0.35, 0.03, 0.06, 1); c.set_line_width(8)
    for i in range(40):
        a = i * 0.4; rr = 70 - i * 1.7
        (c.move_to if i == 0 else c.line_to)(30 + math.cos(a + t) * rr, -40 + math.sin(a + t) * rr)
    c.stroke(); c.restore()

def ciudad(F, t, cx, cy, a=34, n=13, glow=1.0, vel=0.0):
    """ciudad vista desde arriba: torres de cubos y cables rojos; en el centro, la torre de la pantalla"""
    c = F.c; rr = np.random.default_rng(7)
    alturas = rr.integers(1, 6, size=(n, n))
    for s_ in range(2 * n - 1):              # de atrás hacia adelante
        for i in range(n):
            j = s_ - i
            if not (0 <= j < n): continue
            x = cx + (i - j) * a; y = cy + (i + j - n) * a / 2
            centro = (i == n // 2 and j == n // 2)
            hh = 9 if centro else int(alturas[i, j])
            colb = (GRIS2, GRIS, CAR3, GRIS2)[(i * 3 + j) % 4]
            for k in range(hh):
                cubo(c, x, y - k * a, a, LIMA if (centro and k == hh - 1) else (ROJO if (k == hh - 1 and (i + j) % 5 == 0) else colb))
            if (i + j) % 5 == 0:
                ph = (t * (2 + vel * 20) + i * 0.3 + j * 0.2) % 1
                F.g.set_source_rgba(*ROJO[:3], (0.5 + 0.5 * math.sin(ph * 6.3)) * glow); F.g.arc(x, y - hh * a, a * 0.6, 0, 6.3); F.g.fill()
    return cx, cy - 9 * a

def boton_adelantar(F, x, y, s, t, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.4); rrect(c, -210, -120, 430, 250, 60); c.fill()
    c.set_source(lgrad(0, -130, 0, 130, [(0, aclara(LIMA, 0.35)), (1, LIMA2)])); rrect(c, -220, -130, 440, 250, 60); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); rrect(c, -190, -116, 380, 18, 9); c.fill()
    of = 18 * math.sin(t * 14)
    for dx in (-110, 10):
        c.set_source_rgba(0.04, 0.12, 0.04, 1); c.move_to(dx + of, -70); c.line_to(dx + 110 + of, 0); c.line_to(dx + of, 70); c.close_path(); c.fill()
    c.restore()
    F.g.set_source(rgrad(x, y, 20, 320 * s, [(0, (*LIMA[:3], 0.5 * k)), (1, (*LIMA[:3], 0))])); F.g.arc(x, y, 320 * s, 0, 6.3); F.g.fill()

def estelas(F, t, col=LIMA, n=26):
    rr = np.random.default_rng(13)
    for i in range(n):
        y = rr.uniform(850, 1700); L = rr.uniform(120, 420); v = rr.uniform(1800, 3200)
        x = (rr.uniform(0, W) + t * v) % (W + L) - L
        F.g.set_source_rgba(*col[:3], 0.45); F.g.rectangle(x, y, L, 5); F.g.fill()

def monito(c, x, y, s, rot=0.0, cara="feliz"):
    """monito cuadrado genérico de la pantallita (no es ningún personaje)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*AMAR[:3], 1); c.rectangle(-10, -24, 20, 18); c.fill()
    c.set_source_rgba(*CIAN2[:3], 1); c.rectangle(-9, -6, 18, 18); c.fill()
    c.set_source_rgba(0.2, 0.2, 0.3, 1); c.rectangle(-9, 12, 7, 12); c.rectangle(2, 12, 7, 12); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(-6, -19, 3, 4); c.rectangle(3, -19, 3, 4); c.fill()
    if cara == "ay": c.rectangle(-3, -12, 6, 4); c.fill()
    c.restore()

def pico(c, x, y, s, rot):
    """herramienta genérica: mango de madera y cabeza curva gris"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(0.6, 0.38, 0.18, 1); c.rectangle(-8, -10, 16, 130); c.fill()
    c.set_source_rgba(*GRIS[:3], 1); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(0, 60, 80, math.pi * 1.2, math.pi * 1.8); c.stroke()
    c.restore()

def calendario(F, x, y, s, n, t, a=1.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -170, -190, 360, 400, 20); c.fill()
    c.set_source_rgba(*PAPEL[:3], a); rrect(c, -180, -200, 360, 400, 20); c.fill()
    c.set_source_rgba(*ROJO[:3], a); rrect(c, -180, -200, 360, 110, 20); c.fill(); c.rectangle(-180, -120, 360, 30); c.fill()
    texto(c, f"MES {n}", 0, -145, 60, (1, 1, 1, a))
    for i in range(7):
        for j in range(4):
            c.set_source_rgba(0.2, 0.2, 0.3, 0.35 * a); c.rectangle(-150 + i * 43, -60 + j * 60, 30, 40); c.fill()
    c.restore()

def mochila(F, x, y, s, rot=0.0):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    sombra(F, x, y + 190 * s, 170 * s)
    c.set_source_rgba(*CIAN2[:3], 1); c.set_line_width(22); c.arc(0, -150, 70, math.pi, 0); c.stroke()
    c.set_source(lgrad(0, -170, 0, 180, [(0, aclara(CIAN, 0.2)), (1, CIAN2)])); rrect(c, -150, -170, 300, 350, 70); c.fill()
    c.set_source(lgrad(0, 20, 0, 160, [(0, CIAN2), (1, oscurece(CIAN2, 0.3))])); rrect(c, -110, 20, 220, 140, 36); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, -120, -150, 240, 16, 8); c.fill()
    c.restore()

def libros(F, x, y, s):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    for i, col in enumerate((ROJO, AMAR, LIMA2, CIAN2)):
        yy = -i * 52; off = (i % 2) * 20 - 10
        c.set_source_rgba(*col[:3], 1); rrect(c, -150 + off, yy - 46, 300, 46, 8); c.fill()
        c.set_source_rgba(*PAPEL[:3], 1); c.rectangle(130 + off, yy - 40, 14, 34); c.fill()
    c.restore()

def flash(F, t, t0, col=(1, 1, 1)):
    if t0 <= t < t0 + 0.18:
        F.c.set_source_rgba(*col, 0.75 * (1 - (t - t0) / 0.18)); F.c.rectangle(0, 0, W, H); F.c.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820: abajo el monitor de bloques con otro monitor adentro, ya en zoom infinito desde el fotograma 0
    fondo_taller(F, t, top=hx("06100A"), mid=hx("102016"), bot=hx("183020"), lin=LIMA, luz=LIMA)
    z = lerp(1.18, 1.0, ease(lt / 0.8)) + 0.012 * math.sin(t * 2)
    if not final and t >= tw(0, "computadora"):
        z = lerp(1.3, 1.0, ease((t - tw(0, "computadora")) / 0.5))   # golpe de zoom: cambio visible dentro del gancho
    if final:
        tdm = tw(8, "dentro")
        z = lerp(1.35, 1.0, ease((t - ini(8)) / 0.6)) if t < tdm else lerp(1.12, 1.0, ease((t - tdm) / 0.4))
    F.save(); camf(F, zoom=z, cx=640, cy=1130)
    fila_cubos(F, t, 1520, vel=140, a=28)
    espejo(F, 640, 1110, 580, t, vel=0.6)
    F.restore()
    if final:
        chipb(F, CHIP_Y, "DENTRO DE SÍ MISMO", 62, col=LIMA, k=back((t - ini(8)) / 0.3))

def esc_B(F, t, lt, e):
    tsa = tw(1, "Sammyuri"); tte = tw(1, "terminó")
    if t < tsa - 0.1:
        # toma 1: sello 2022 que cae sobre los planos
        fondo_taller(F, t, top=hx("0A0C1C"), mid=hx("14183A"), bot=hx("1C2250"), lin=CIAN, luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(lt / 0.6)), cx=540, cy=1100)
        for i, (dx, dy, rt) in enumerate(((-150, 40, -0.15), (140, -30, 0.12), (0, 90, 0.02))):
            plano(F, 540 + dx, 1150 + dy, 1.0 * back((lt - 0.1 * i) / 0.35), rt)
        sello(F, 540, 1120, lerp(2.4, 1.0, ease((lt - 0.15) / 0.25)) if lt > 0.15 else 0, "2022", ROJO, a=min(1, max(0, (lt - 0.15) / 0.1)))
        F.restore()
        chipb(F, CHIP_Y, "AÑO 2022", 62, col=CIAN, k=back((lt - 0.2) / 0.3))
    else:
        # toma 2: zoom de golpe a los planos que se despliegan, etiqueta con el nombre
        fondo_rayos(F, t, hx("06142A"), hx("103466"), rayos=CIAN)
        k = back((t - tsa) / 0.35)
        F.save(); camf(F, zoom=lerp(1.45, 1.0, ease((t - tsa) / 0.4)), cx=540, cy=1120, rot=0.02 * math.sin(t * 2))
        plano(F, 540, 1120, 1.9 * k, -0.04)
        F.restore()
        chipb(F, CHIP_Y, "SAMMYURI", 70, col=CIAN, k=k)
        if t >= tte - 0.05:
            sello(F, 760, 1330, 0.45 * back((t - tte) / 0.3), "¡LISTO!", LIMA, rot=0.15)

def esc_C(F, t, lt, e):
    tpr = tw(2, "procesador"); tpa = tw(2, "pantalla"); tpi = tw(2, "piezas")
    if t < tpa - 0.1:
        # toma 1: cables rojos que se encienden; entra el procesador de bloques
        fondo_taller(F, t, top=hx("120608"), mid=hx("2A0C10"), bot=hx("3A1016"), lin=ROJO, luz=ROJO)
        F.save(); camf(F, zoom=lerp(0.9, 1.0, ease(lt / 0.6)), cx=540, cy=1150)
        cables(F, t, min(1, lt / 1.6))
        chip_cubos(F, 560, 1130, 0.95, t, k=back((t - tpr) / 0.35) if t >= tpr - 0.05 else 0)
        F.restore()
        chipb(F, CHIP_Y, "REDSTONE" if t < tpr else "PROCESADOR", 64, col=ROJO, k=back((lt) / 0.3))
    else:
        # toma 2: la pantalla de cuadritos se arma de golpe; "piezas del juego" llueven cubos
        fondo_taller(F, t, top=hx("061218"), mid=hx("0C2A36"), bot=hx("103A4A"), lin=CIAN, luz=LIMA)
        F.save(); camf(F, zoom=lerp(1.4, 1.0, ease((t - tpa) / 0.4)), cx=560, cy=1100)
        p = ease((t - tpa) / 0.6)
        fila_cubos(F, t, 1530, vel=160, a=26)
        pantalla_pix(F, 610, 1060, 560 * max(0.05, p), t, a=min(1, p * 2))
        if t >= tpi - 0.1:
            rr = np.random.default_rng(31)
            for i in range(14):
                x = rr.uniform(330, 980); d = (t - tpi) * 900 - rr.uniform(0, 500)
                if d > 0: cubo(F.c, x, min(1480, 820 + d), 30, (ROJO, LIMA, GRIS)[i % 3])
        F.restore()
        chipb(F, CHIP_Y, "PANTALLA" if t < tpi else "PIEZAS DEL JUEGO", 62, col=LIMA, k=back((t - tpa) / 0.3))

def esc_D(F, t, lt, e):
    tre = tw(3, "reloj")
    if t < tre - 0.1:
        # toma 1: caracol cruzando la pantalla
        fondo_taller(F, t, top=hx("0E0612"), mid=hx("24102E"), bot=hx("321642"), lin=LIMA, luz=ROJO)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)), cx=540, cy=1200)
        caracol(F, lerp(300, 820, lt / 3.0), 1250, 1.9, t)
        F.restore()
        chipb(F, CHIP_Y, "LENTÍSIMA", 70, col=ROJO, k=back(lt / 0.3))
    else:
        # toma 2: reloj enorme con un solo salto por segundo
        fondo_rayos(F, t, hx("1C0606"), hx("4A1010"), rayos=ROJO, cy=1120)
        F.save(); camf(F, zoom=lerp(1.5, 1.0, ease((t - tre) / 0.35)), cx=560, cy=1120)
        reloj(F, 580, 1110, 300 * back((t - tre) / 0.35), t)
        caracol(F, 820, 1460, 0.8, t)
        F.restore()
        chipb(F, CHIP_Y, "1 PASO POR SEGUNDO", 60, col=AMAR, k=back((t - tre) / 0.3))

def esc_E(F, t, lt, e):
    t96 = tw(4, "96"); tma = tw(4, "máquina"); tci = tw(4, "ciudad")
    if t < tma - 0.1:
        # toma 1: la pantalla de 96 x 64 con su rejilla de cuadritos, zoom a los puntos
        fondo_taller(F, t, top=hx("061218"), mid=hx("0C2A36"), bot=hx("103A4A"), lin=CIAN, luz=CIAN)
        zz = 1.0 if t < t96 else lerp(1.12, 1.0, ease((t - t96) / 0.5))
        F.save(); camf(F, zoom=zz, cx=610, cy=1060)
        fila_cubos(F, t, 1530, vel=-120, a=26)
        pantalla_pix(F, 610, 1060, 560, t, rejilla=1.0, a=back(lt / 0.35))
        F.restore()
        flash(F, t, t96, (0.7, 1, 0.6))
        chipb(F, CHIP_Y, "96 × 64", 80, col=CIAN, k=back((t - t96) / 0.3) if t >= t96 - 0.05 else 0)
    else:
        # toma 2 (cambio fuerte): la cámara se aleja hasta ver una ciudad entera de cubos y cables
        fondo_taller(F, t, top=hx("08060C"), mid=hx("1A1018"), bot=hx("26141C"), lin=ROJO, luz=ROJO)
        p = eio((t - tma + 0.1) / 1.0)
        F.save(); camf(F, zoom=lerp(5.0, 1.0, p), cx=lerp(560, 560, p), cy=lerp(870, 1080, p))
        ciudad(F, t, 560, 1290, a=36, n=13)
        F.restore()
        chipb(F, CHIP_Y, "DEL TAMAÑO DE UNA CIUDAD", 56, col=ROJO, k=back((t - tci) / 0.3) if t >= tci - 0.05 else 0)

def esc_F(F, t, lt, e):
    tse = tw(5, "servidor"); tmi = tw(5, "miles")
    if t < tse - 0.1:
        # toma 1: la ciudad a oscuras con un "?" gigante
        fondo_taller(F, t, top=hx("040408"), mid=hx("0C0A16"), bot=hx("141020"), lin=GRIS2, luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.0, 1.15, eio(lt / 1.5)), cx=560, cy=1100)
        ciudad(F, t, 560, 1290, a=36, n=13, glow=0.25)
        F.restore()
        k = back(lt / 0.35)
        texto(F.c, "?", 560, 1020, int(300 * k) + 1, (*AMAR[:3], 1))
        F.g.set_source_rgba(*AMAR[:3], 0.4); font(F.g, int(300 * k) + 1); texto(F.g, "?", 560, 1020, int(300 * k) + 1, (*AMAR[:3], 0.5))
        chipb(F, CHIP_Y, "¿CÓMO JUGARON?", 64, col=AMAR, k=k)
    else:
        # toma 2 (el giro): botón de adelantar gigante; la ciudad se acelera con estelas
        fondo_rayos(F, t, hx("041206"), hx("0E3A14"), rayos=LIMA, cy=1150)
        rapido = t >= tmi - 0.05
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease((t - tse) / 0.4)) + (0.03 * math.sin(t * 40) if rapido else 0), cx=560, cy=1150)
        ciudad(F, t, 560, 1420, a=30, n=11, vel=1.0 if rapido else 0.3)
        boton_adelantar(F, 560, 960, 1.0, t, k=back((t - tse) / 0.35))
        F.restore()
        if rapido: estelas(F, t)
        flash(F, t, tmi, (0.8, 1, 0.7))
        chipb(F, CHIP_Y, "MILES DE VECES MÁS RÁPIDO" if rapido else "SERVIDOR ESPECIAL", 54, col=LIMA, k=back((t - (tmi if rapido else tse)) / 0.3))

def esc_G(F, t, lt, e):
    tpi = tw(6, "picar"); tfa = tw(6, "fabricar"); tca = tw(6, "caerte")
    fondo_taller(F, t, top=hx("0A100A"), mid=hx("16281A"), bot=hx("1E3A24"), lin=LIMA, luz=CIAN)
    c = F.c
    zz = 1.0 if t < tpi else (lerp(1.25, 1.0, ease((t - tpi) / 0.3)) if t < tfa else (lerp(1.25, 1.0, ease((t - tfa) / 0.3)) if t < tca else lerp(1.3, 1.05, ease((t - tca) / 0.3))))
    F.save(); camf(F, zoom=zz, cx=580, cy=1080)
    fila_cubos(F, t, 1530, vel=140, a=26)
    sx, sy, sw, sh = pantalla_pix(F, 610, 1060, 560, t, rejilla=0.4, a=back(lt / 0.3))
    u = sw / 96
    if tpi - 0.05 <= t < tfa - 0.05:
        # picar: la herramienta golpea un cuadrito y salta en pedazos
        gx, gy = sx + 40 * u, sy + 42 * u
        golpe = math.sin((t - tpi) * 14)
        pico(c, gx + 40, gy - 80, 1.1, -0.6 + 0.5 * max(0, golpe))
        if golpe > 0.6:
            for i in range(8):
                an = i * 0.8; d = 20 + 60 * ((t * 3) % 1)
                c.set_source_rgba(0.43, 0.43, 0.47, 1); c.rectangle(gx + math.cos(an) * d, gy + math.sin(an) * d, 10, 10); c.fill()
    elif tfa - 0.05 <= t < tca - 0.05:
        # fabricar: cuadrícula de 3 x 3 que se llena y da un cubo nuevo
        n = int(min(9, (t - tfa) / 0.07))
        for k in range(9):
            i, j = k % 3, k // 3
            xx, yy = 440 + i * 70, 940 + j * 70
            c.set_source_rgba(0.1, 0.1, 0.14, 0.85); c.rectangle(xx, yy, 62, 62); c.fill()
            if k < n: tile(c, xx + 6, yy + 6, 50, (ROJO, GRIS, LIMA)[k % 3])
        c.set_source_rgba(1, 1, 1, 1); c.set_line_width(8); c.move_to(670, 1045); c.line_to(720, 1045); c.stroke()
        if n >= 9: cubo(c, 780, 1040, 40 * back((t - tfa - 0.63) / 0.3), AMAR)
    elif t >= tca - 0.05:
        # caerte: el monito se cae de un acantilado de cuadritos
        p = min(1, (t - tca) / 0.5)
        mx, my = sx + 62 * u, sy + lerp(20, 44, p * p) * u
        monito(c, mx, my, 1.6, rot=p * 1.2, cara="ay" if p > 0.3 else "feliz")
        if p >= 1: texto(c, "¡AY!", mx + 40, my - 60, 56, (*AMAR[:3], 1))
    F.restore()
    lab = "PICAR" if t < tfa - 0.05 else ("FABRICAR" if t < tca - 0.05 else "¡Y CAERTE!")
    t0 = tpi if t < tfa - 0.05 else (tfa if t < tca - 0.05 else tca)
    chipb(F, CHIP_Y, lab, 70, col=LIMA if lab != "¡Y CAERTE!" else AMAR, k=back((t - t0) / 0.3) if t >= t0 - 0.05 else 0)

def esc_H(F, t, lt, e):
    tcl = tw(7, "clases")
    if t < tcl - 0.1:
        # toma 1: hojas de calendario que vuelan, MES 1, MES 2...
        fondo_taller(F, t, top=hx("120A04"), mid=hx("2E1A08"), bot=hx("3E240C"), lin=AMAR, luz=AMAR)
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.5)), cx=560, cy=1100)
        n = int(lt / 0.3)
        calendario(F, 580, 1100, 1.25, n + 2, t)
        pv = (lt % 0.3) / 0.3
        c = F.c; c.save(); c.translate(580 + pv * 500, 1100 - pv * 500); c.rotate(pv * 1.5)
        calendario(F, 0, 0, 1.25 * (1 - pv * 0.4), n + 1, t, a=1 - pv)
        c.restore()
        F.restore()
        chipb(F, CHIP_Y, "MESES", 72, col=AMAR, k=back(lt / 0.3))
    else:
        # toma 2: mochila y libros junto a los planos
        fondo_taller(F, t, top=hx("061018"), mid=hx("0E2236"), bot=hx("143048"), lin=CIAN, luz=AMAR)
        F.save(); camf(F, zoom=lerp(1.35, 1.0, ease((t - tcl) / 0.4)), cx=560, cy=1150)
        plano(F, 780, 1250, 0.9, 0.1)
        mochila(F, 470, 1120, 1.0 * back((t - tcl) / 0.35), rot=0.05 * math.sin(t * 3))
        libros(F, 780, 1180, 0.9 * back((t - tcl - 0.15) / 0.35))
        F.restore()
        chipb(F, CHIP_Y, "ENTRE CLASES", 66, col=CIAN, k=back((t - tcl) / 0.3))

def gesto_mc(t):
    if t < ini(1) or ini(4) + 2.0 <= t < ini(5) or tw(5, "miles") <= t < ini(6) or t >= tw(8, "dentro"): return "wow"
    if ini(5) <= t < tw(5, "servidor") or ini(3) <= t < tw(3, "reloj"): return "duda"
    return "feliz"
usar_gestos(gesto_mc)

def con_destello(fn, seg):
    """destello corto al entrar a la escena: corte visible (el fundido solo no lo nota el medidor)"""
    def f(F, t, lt, e):
        fn(F, t, lt, e); flash(F, t, ini(seg) + 0.3, (1, 0.97, 0.9))
    return f

ESCENAS = {"A": esc_A, "B": con_destello(esc_B, 1), "C": esc_C, "D": esc_D, "E": con_destello(esc_E, 4), "F": esc_F, "G": esc_G, "H": esc_H,
           "I": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("ding", 0.1, 0.12, 1318), ("whoosh", 0.8, 0.12)]
    ev += [("boom", ini(1) + 0.18, 0.2), ("whoosh", tw(1, "Sammyuri") - 0.1, 0.16), ("ding", tw(1, "terminó"), 0.14, 1568),
           ("pew", ini(2) + 0.1, 0.1), ("pop", tw(2, "procesador"), 0.12, 700), ("whoosh", tw(2, "pantalla") - 0.1, 0.16), ("pop", tw(2, "piezas"), 0.1, 900),
           ("buzz", ini(3) + 0.1, 0.08), ("pop", tw(3, "reloj"), 0.14, 500)]
    for k in range(4): ev.append(("pop", tw(3, "reloj") + 0.4 + k, 0.12, 1200))
    ev += [("ding", tw(4, "96"), 0.14, 1318), ("whoosh", tw(4, "máquina") - 0.1, 0.22), ("boom", tw(4, "ciudad"), 0.22),
           ("buzz", ini(5) + 0.1, 0.08), ("whoosh", tw(5, "servidor") - 0.1, 0.18), ("boom", tw(5, "miles"), 0.26), ("ding", tw(5, "miles") + 0.05, 0.18, 1975),
           ("pop", tw(6, "picar"), 0.14, 500), ("pop", tw(6, "picar") + 0.22, 0.12, 450), ("pop", tw(6, "fabricar") + 0.6, 0.14, 1000), ("whoosh", tw(6, "caerte"), 0.16),
           ("whoosh", ini(7), 0.12), ("pop", tw(7, "clases"), 0.12, 800),
           ("whoosh", ini(8), 0.16), ("boom", tw(8, "dentro"), 0.18), ("ding", tw(8, "dentro") + 0.05, 0.16, 1975)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
