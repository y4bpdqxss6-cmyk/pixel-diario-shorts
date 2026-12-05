"""Short Pixel Diario 2026-12-05 (mañana) — Tetris dio más de 3,000 vueltas a la Tierra.
Guion de la cola (shorts/cola/2026-12-05-1-tetris-vueltas-a-la-tierra.md). Nada con la forma ni los colores del Game Boy
original, ni logo de Tetris, de Guinness o de agencias espaciales, sin banderas ni retrato del cosmonauta: consola portátil
genérica morada en horizontal, cartucho sin etiqueta, cohete y estación espacial inventados, traje sin rostro,
planeta con manchas inventadas (sin continentes reales). Las piezas de cuatro cuadritos son geometría genérica.
Paleta "espacio profundo": azul marino + cian + naranja cohete. Música "epico".
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Tetris dio más de 3,000 vueltas a la Tierra.", "Tétris dio más de tres mil vueltas a la Tierra.", 1.0),
 ("B", "Y no hablo de una partida larga. Hablo de un cartucho de verdad.", "Y no hablo de una partida larga. Hablo de un cartucho de verdad.", 1.1),
 ("C", "En 1993, un Game Boy con Tetris despegó en un cohete ruso.", "En mil novecientos noventa y tres, un Guéim Boi con Tétris despegó en un cohete ruso.", 1.1),
 ("D", "Pero no era un experimento. Iba en el equipaje de un cosmonauta, Aleksandr Serebrov.", "Pero no era un experimento. Iba en el equipaje de un cosmonauta, Aleksándr Serebróv.", 1.08),
 ("E", "Y eso no es lo más raro… lo llevó a la estación Mir por casi 200 días.", "Y eso no es lo más raro... lo llevó a la estación Mir por casi doscientos días.", 1.06),
 ("F", "Y tiene sentido: Tetris nació en la Unión Soviética. Un juego ruso, jugado por un ruso, en órbita.", "Y tiene sentido: Tétris nació en la Unión Soviética. Un juego ruso, jugado por un ruso, en órbita.", 1.08),
 ("G", "Así se volvió el primer videojuego en el espacio. Tiene récord Guinness.", "Así se volvió el primer videojuego en el espacio. Tiene récord Guínes.", 1.06),
 ("H", "Por eso Tetris dio más de 3,000 vueltas a la Tierra.", "Por eso Tétris dio más de tres mil vueltas a la Tierra.", 1.0),
]
preparar(SEG)
# subtítulos: parte los grupos que no caben a lo ancho
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10)); font(_cx, 64, "Bold")
for _s in voz:
    _ng = []
    for _g in _s["grp"]:
        _cur = []
        for _p in _g:
            if _cur and _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > 900: _ng.append(_cur); _cur = []
            _cur.append(_p)
        if _cur: _ng.append(_cur)
    _s["grp"] = _ng
GANCHO["texto"] = "3,000 VUELTAS A LA TIERRA"
GANCHO["resalta"] = ["3,000"]
GANCHO["col"] = hx("38E1FF")

ESP1, ESP2, ESP3 = hx("02040F"), hx("0A1640"), hx("16246A")
CIAN, CIAN2 = hx("38E1FF"), hx("1A8FB8")
NAR, NAR2 = hx("FF8A2A"), hx("FFC24A")
MORA, MORA2 = hx("8B5CF6"), hx("5B34C9")
VERDEP = hx("A8D86A")
CREMA2 = hx("F4F1E8")
PIEZA_COLS = [hx("38E1FF"), hx("FF8A2A"), hx("FFD84A"), hx("B57BFF"), hx("4FE38A"), hx("FF5A7A")]
# formas de cuatro cuadritos (geometría genérica)
FORMAS = [[(0, 0), (1, 0), (2, 0), (1, 1)], [(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 0), (1, 0), (0, 1), (1, 1)],
          [(0, 0), (0, 1), (0, 2), (1, 2)], [(1, 0), (2, 0), (0, 1), (1, 1)]]
TX, TY, TR = 640, 1190, 250     # planeta: centro y radio (fuera de la zona de la mascota y de y 300–820)

# ---------- fondo ----------
def espacio(F, t, sem=5, vel=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, ESP1), (0.55, ESP2), (1, ESP3)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    # nebulosa
    F.g.set_source(rgrad(220, 520, 10, 520, [(0, (0.35, 0.2, 0.8, 0.22)), (1, (0.35, 0.2, 0.8, 0))])); F.g.arc(220, 520, 520, 0, 6.3); F.g.fill()
    F.g.set_source(rgrad(900, 1500, 10, 480, [(0, (0.1, 0.7, 0.9, 0.16)), (1, (0.1, 0.7, 0.9, 0))])); F.g.arc(900, 1500, 480, 0, 6.3); F.g.fill()
    rr = np.random.default_rng(sem)
    for i in range(140):
        x, y = rr.uniform(-300, W + 300), rr.uniform(-300, H + 300)
        x = (x - t * 8 * vel * (1 + i % 3)) % (W + 600) - 300
        a = 0.35 + 0.35 * math.sin(t * 2.1 + i * 1.7)
        r = 1.2 + (i % 4) * 0.7
        c.set_source_rgba(1, 1, 1, a); c.arc(x, y, r, 0, 6.3); c.fill()
        if i % 9 == 0: F.g.set_source_rgba(0.7, 0.9, 1, a * 0.7); F.g.arc(x, y, r * 2.5, 0, 6.3); F.g.fill()

def planeta(F, x, y, r, t, k=1.0, glow=0.22):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    if glow > 0:
        F.g.set_source(rgrad(x, y, r * k * 0.95, r * k * 1.3, [(0, (0.3, 0.75, 1, glow)), (1, (0.3, 0.75, 1, 0))])); F.g.arc(x, y, r * k * 1.3, 0, 6.3); F.g.fill()
    c.set_source(rgrad(-r * 0.35, -r * 0.35, r * 0.1, r * 1.05, [(0, hx("4FB4FF")), (0.7, hx("1650A8")), (1, hx("0A2A66"))])); c.arc(0, 0, r, 0, 6.3); c.fill()
    c.save(); c.arc(0, 0, r, 0, 6.3); c.clip()
    rr = np.random.default_rng(11)
    for i in range(9):   # manchas de tierra inventadas que giran
        ang = rr.uniform(0, 6.3); la = rr.uniform(-0.9, 0.9); w = rr.uniform(0.25, 0.55) * r
        a2 = ang + t * 0.35
        if math.cos(a2) < 0: continue
        xx = r * math.sin(a2) * math.cos(la); yy = r * math.sin(la)
        c.set_source_rgba(*VERDEP[:3], 0.85); c.save(); c.translate(xx, yy); c.scale(math.cos(a2) * 0.8 + 0.2, 0.7); c.arc(0, 0, w * 0.5, 0, 6.3); c.restore(); c.fill()
    for i in range(5):   # nubes
        ang = rr.uniform(0, 6.3); la = rr.uniform(-0.8, 0.8)
        a2 = ang + t * 0.5
        if math.cos(a2) < 0: continue
        c.set_source_rgba(1, 1, 1, 0.5); c.save(); c.translate(r * math.sin(a2) * math.cos(la), r * math.sin(la)); c.scale(1.6, 0.35); c.arc(0, 0, r * 0.12, 0, 6.3); c.restore(); c.fill()
    # sombra del lado oscuro
    c.set_source(lgrad(-r, 0, r, 0, [(0, (0, 0, 0, 0)), (0.6, (0, 0, 0.05, 0.1)), (1, (0, 0, 0.05, 0.6))])); c.rectangle(-r, -r, 2 * r, 2 * r); c.fill()
    c.restore(); c.restore()

def pieza(F, x, y, s, forma=0, col=CIAN, rot=0.0, a=1.0, glow=0.6):
    if a <= 0.01 or s <= 0.01: return
    cel = FORMAS[forma]
    mx = (max(p[0] for p in cel) + 1) / 2; my = (max(p[1] for p in cel) + 1) / 2
    for cc, gl in ((F.c, False), (F.g, True)):
        if gl and glow <= 0: continue
        cc.save(); cc.translate(x, y); cc.rotate(rot)
        for (i, j) in cel:
            px, py = (i - mx) * s, (j - my) * s
            if gl:
                cc.set_source_rgba(*col[:3], glow * a); cc.rectangle(px, py, s, s); cc.fill(); continue
            cc.set_source_rgba(*col[:3], a); cc.rectangle(px, py, s, s); cc.fill()
            cc.set_source_rgba(1, 1, 1, 0.35 * a); cc.rectangle(px, py, s, s * 0.18); cc.fill(); cc.rectangle(px, py, s * 0.18, s); cc.fill()
            cc.set_source_rgba(0, 0, 0, 0.3 * a); cc.rectangle(px, py + s * 0.82, s, s * 0.18); cc.fill()
            cc.set_source_rgba(0, 0, 0, 0.45 * a); cc.set_line_width(2); cc.rectangle(px + 1, py + 1, s - 2, s - 2); cc.stroke()
        cc.restore()

def orbita_pos(t, vel=1.4, rx=410, ry=120, fase=0.0):
    a = t * vel + fase
    return TX + rx * math.cos(a), TY - 40 + ry * math.sin(a), math.sin(a)

def escena_orbita(F, t, z=1.0):
    """planeta + órbita con la pieza (la pieza pasa por detrás del planeta)"""
    F.save(); F.cam(zoom=z, cx=TX, cy=TY)
    x, y, prof = orbita_pos(t)
    def estela():
        for j in range(16):
            xx, yy, pp = orbita_pos(t - j * 0.035)
            F.g.set_source_rgba(*CIAN[:3], 0.5 * (1 - j / 16)); F.g.arc(xx, yy, 14 - j * 0.7, 0, 6.3); F.g.fill()
    # anillo de la órbita
    F.c.set_source_rgba(*CIAN[:3], 0.3); F.c.set_line_width(3); F.c.set_dash([14, 12])
    F.c.save(); F.c.translate(TX, TY - 40); F.c.scale(410, 120); F.c.arc(0, 0, 1, 0, 6.3); F.c.restore(); F.c.stroke(); F.c.set_dash([])
    if prof < 0: estela(); pieza(F, x, y, 44, 0, NAR2, rot=t * 2)
    planeta(F, TX, TY, TR, t)
    if prof >= 0: estela(); pieza(F, x, y, 52, 0, NAR2, rot=t * 2)
    F.restore()

def cartucho(F, x, y, s, rot=0.0, a=1.0):
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(0.62, 0.64, 0.7, 1)
    c.move_to(-120, -150); c.line_to(90, -150); c.line_to(120, -120); c.line_to(120, 150); c.line_to(-120, 150); c.close_path(); c.fill()
    c.set_source_rgba(0.5, 0.52, 0.58, 1)
    for i in range(5): c.rectangle(-100 + i * 10, -140, 4, 30); c.fill()
    c.set_source_rgba(*CREMA2[:3], 1); rrect(c, -95, -95, 190, 170, 10); c.fill()        # etiqueta en blanco, sin marca
    for j in range(4): c.set_source_rgba(*PIEZA_COLS[j][:3], 1); c.rectangle(-60 + j * 30, -40 + (j % 2) * 30, 30, 30); c.fill()
    c.set_source_rgba(0.85, 0.7, 0.2, 1)
    for i in range(10): c.rectangle(-100 + i * 20, 125, 12, 25); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def portatil(F, x, y, s, t, rot=0.0, a=1.0, juego=True):
    """consola portátil genérica, horizontal y morada (no es ningún modelo real)"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -150, 0, 150, [(0, MORA), (1, MORA2)])); rrect(c, -300, -150, 600, 300, 110); c.fill()
    c.set_source_rgba(0.08, 0.06, 0.14, 1); rrect(c, -150, -110, 300, 220, 22); c.fill()
    c.set_source_rgba(*hx("9BC53D")[:3], 1); rrect(c, -125, -88, 250, 176, 10); c.fill()
    if juego:   # piezas cayendo en la pantallita
        for k in range(3):
            yy = ((t * 70 + k * 60) % 180) - 90
            pieza(F, -40 + k * 40, yy, 16, k % 5, hx("2E4A12"), glow=0)
        c.set_source_rgba(*hx("2E4A12")[:3], 1); c.rectangle(-110, 60, 220, 22); c.fill()
    # cruz y botones redondos (distintos a cualquier consola real)
    c.set_source_rgba(0.12, 0.1, 0.2, 1); c.rectangle(-250, -14, 76, 28); c.fill(); c.rectangle(-226, -38, 28, 76); c.fill()
    for i, (bx, by) in enumerate(((215, -30), (250, 10), (215, 50), (180, 10))):
        c.set_source_rgba(*PIEZA_COLS[i][:3], 1); c.arc(bx, by, 16, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def cohete(F, x, y, s, t, fuego=1.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    if fuego > 0:
        for i in range(3):
            fl = 1 + 0.15 * math.sin(t * 40 + i)
            F.g.set_source_rgba(1, 0.6 - i * 0.15, 0.2, 0.7 * fuego); F.g.save(); F.g.translate(x, y + 230 * s); F.g.scale(s, s * fl)
            F.g.move_to(-50 + i * 15, 0); F.g.line_to(0, 260 - i * 50); F.g.line_to(50 - i * 15, 0); F.g.close_path(); F.g.fill(); F.g.restore()
        c.set_source_rgba(1, 0.75, 0.3, fuego); c.move_to(-40, 230); c.line_to(0, 230 + 200 * (1 + 0.1 * math.sin(t * 50))); c.line_to(40, 230); c.close_path(); c.fill()
    c.set_source(lgrad(-70, 0, 70, 0, [(0, hx("C9D2E0")), (0.5, hx("FFFFFF")), (1, hx("8E9AB0"))]))
    c.move_to(0, -300); c.curve_to(70, -220, 70, -120, 70, 200); c.line_to(-70, 200); c.curve_to(-70, -120, -70, -220, 0, -300); c.fill()
    c.set_source_rgba(*NAR[:3], 1)
    c.move_to(-70, 90); c.line_to(-140, 230); c.line_to(-70, 200); c.fill(); c.move_to(70, 90); c.line_to(140, 230); c.line_to(70, 200); c.fill()
    c.move_to(0, -300); c.curve_to(30, -265, 45, -240, 52, -210); c.line_to(-52, -210); c.curve_to(-45, -240, -30, -265, 0, -300); c.fill()
    c.set_source_rgba(*CIAN[:3], 1); c.arc(0, -100, 30, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.12, 0.2, 1); c.set_line_width(8); c.arc(0, -100, 30, 0, 6.3); c.stroke()
    c.set_source_rgba(0.3, 0.32, 0.4, 1); c.rectangle(-60, 200, 120, 30); c.fill()
    c.restore()

def humo(F, x, y, t, p):
    rr = np.random.default_rng(3)
    for i in range(40):
        ang = rr.uniform(-math.pi, 0) if i % 2 else rr.uniform(0, math.pi)
        d = p * rr.uniform(80, 420)
        xx = x + math.cos(ang) * d * 1.4; yy = y + abs(math.sin(ang)) * d * 0.3
        r = 40 + p * rr.uniform(40, 110)
        F.c.set_source_rgba(0.9, 0.9, 0.95, 0.75 * (1 - p * 0.6)); F.c.arc(xx, yy, r, 0, 6.3); F.c.fill()

def maleta(F, x, y, s, t, tapa=0.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.2, 0.15, 0.1, 1); c.set_line_width(16); rrect(c, -70, -230, 140, 70, 20); c.stroke()
    c.set_source(lgrad(0, -180, 0, 180, [(0, hx("C2622D")), (1, hx("7E3A16"))])); rrect(c, -260, -180, 520, 360, 34); c.fill()
    c.set_source_rgba(0.35, 0.18, 0.08, 1)
    for xx in (-170, 170): c.rectangle(xx - 14, -180, 28, 360); c.fill()
    c.set_source_rgba(*NAR2[:3], 1); rrect(c, -40, -20, 80, 40, 8); c.fill()
    # etiqueta de equipaje colgando
    sw = 0.15 * math.sin(t * 3)
    c.save(); c.translate(150, -180); c.rotate(0.5 + sw)
    c.set_source_rgba(0.95, 0.92, 0.8, 1); c.set_line_width(4); c.move_to(0, 0); c.line_to(0, 70); c.stroke()
    rrect(c, -60, 70, 120, 150, 12); c.fill()
    c.set_source_rgba(0.2, 0.2, 0.3, 1); c.arc(0, 90, 8, 0, 6.3); c.fill()
    for j in range(4): c.rectangle(-40, 120 + j * 22, 80 - (j % 2) * 24, 8); c.fill()
    c.restore()
    c.restore()

def traje(F, x, y, s, t, a=1.0):
    """silueta genérica de traje espacial, visor reflejante sin rostro"""
    if a <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 10 * math.sin(t * 1.5)); c.rotate(0.05 * math.sin(t)); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(0.88, 0.9, 0.95, 1)
    rrect(c, -150, 0, 300, 330, 90); c.fill()
    rrect(c, -230, 30, 90, 240, 45); c.fill(); rrect(c, 140, 30, 90, 240, 45); c.fill()
    c.arc(0, -90, 150, 0, 6.3); c.fill()
    c.set_source(lgrad(-110, -190, 110, 10, [(0, hx("1B2D6B")), (0.5, hx("2B6FD6")), (1, hx("0B1640"))])); rrect(c, -110, -175, 220, 160, 70); c.fill()
    c.set_source_rgba(1, 1, 1, 0.45); c.move_to(-80, -150); c.curve_to(-40, -170, 20, -170, 50, -155); c.set_line_width(12); c.stroke()
    c.set_source_rgba(*NAR[:3], 1); rrect(c, -70, 80, 140, 80, 16); c.fill()
    c.set_source_rgba(*CIAN[:3], 1); c.arc(-30, 120, 10, 0, 6.3); c.fill(); c.arc(10, 120, 10, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def estacion(F, x, y, s, t, rot=0.0, ventana=0.0):
    """estación espacial inventada: módulos cilíndricos y paneles"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def modulo(x0, y0, w, h, col):
        c.set_source(lgrad(0, y0, 0, y0 + h, [(0, hx("F2F4F8")), (0.5, col), (1, hx("6C778A"))])); rrect(c, x0, y0, w, h, h * 0.4); c.fill()
        c.set_source_rgba(0, 0, 0, 0.2)
        for i in range(int(w / 40)): c.rectangle(x0 + 20 + i * 40, y0, 3, h); c.fill()
    for lado in (-1, 1):   # paneles
        for k in range(2):
            px = lado * (300 + k * 230) - 100
            c.set_source_rgba(0.6, 0.62, 0.7, 1); c.rectangle(lado * 170 - (0 if lado > 0 else 140), -6, 140 + k * 230, 12); c.fill()
            c.set_source(lgrad(px, -160, px + 200, 160, [(0, hx("1C3FA0")), (1, hx("0A1C55"))])); c.rectangle(px, -150, 200, 300); c.fill()
            c.set_source_rgba(*CIAN[:3], 0.5); c.set_line_width(2)
            for i in range(1, 5): c.move_to(px + i * 40, -150); c.line_to(px + i * 40, 150); c.stroke()
            for j in range(1, 6): c.move_to(px, -150 + j * 50); c.line_to(px + 200, -150 + j * 50); c.stroke()
            F.g.set_source_rgba(*CIAN[:3], 0.12 + 0.08 * math.sin(t * 2 + k)); F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s, s); F.g.rectangle(px, -150, 200, 300); F.g.fill(); F.g.restore()
    modulo(-200, -60, 400, 120, hx("C3CBD8"))
    modulo(-60, -230, 120, 180, hx("BFC7D4"))
    modulo(-60, 50, 120, 180, hx("BFC7D4"))
    c.set_source_rgba(0.2, 0.2, 0.28, 1); c.arc(0, 0, 70, 0, 6.3); c.fill()
    c.set_source_rgba(1, 0.85, 0.5, 0.9); c.arc(0, 0, 54, 0, 6.3); c.fill()
    F.g.set_source_rgba(1, 0.8, 0.4, 0.6 + 0.3 * ventana); F.g.save(); F.g.translate(x, y); F.g.scale(s, s); F.g.arc(0, 0, 60, 0, 6.3); F.g.fill(); F.g.restore()
    # luces que parpadean
    for i, (lx, ly) in enumerate(((-195, 0), (195, 0), (0, -225), (0, 225))):
        if math.sin(t * 5 + i) > 0.3: F.g.set_source_rgba(1, 0.3, 0.3, 0.9); F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s, s); F.g.arc(lx, ly, 10, 0, 6.3); F.g.fill(); F.g.restore()
    c.restore()

def calendario(F, x, y, s, n, flip=0.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.95, 0.95, 0.98, 1); rrect(c, -170, -150, 340, 300, 24); c.fill()
    c.set_source_rgba(*NAR[:3], 1); rrect(c, -170, -150, 340, 80, 24); c.fill(); c.rectangle(-170, -100, 340, 30); c.fill()
    c.set_source_rgba(0.3, 0.3, 0.4, 1)
    for xx in (-90, 90): rrect(c, xx - 10, -175, 20, 50, 8); c.fill()
    texto(c, "DÍA", 0, -110, 40, (1, 1, 1, 1))
    texto(c, f"{n}", 0, 40, 130, (0.08, 0.08, 0.15, 1))
    if flip > 0:   # hoja que se dobla hacia arriba
        h = 220 * (1 - flip)
        c.set_source_rgba(0.85, 0.85, 0.9, 0.9); c.rectangle(-170, -70, 340, h * 0.4); c.fill()
    c.restore()

def medalla(F, x, y, s, t, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(*CIAN2[:3], 1); c.move_to(-90, -330); c.line_to(-20, -100); c.line_to(20, -100); c.line_to(-40, -330); c.fill()
    c.set_source_rgba(*NAR[:3], 1); c.move_to(90, -330); c.line_to(20, -100); c.line_to(-20, -100); c.line_to(40, -330); c.fill()
    c.set_source(rgrad(-40, -40, 10, 190, [(0, hx("FFF0A8")), (0.6, hx("FFC24A")), (1, hx("B97A12"))])); c.arc(0, 40, 160, 0, 6.3); c.fill()
    c.set_source_rgba(0.6, 0.4, 0.05, 1); c.set_line_width(10); c.arc(0, 40, 128, 0, 6.3); c.stroke()
    texto(c, "1.º", 0, 40, 120, (0.35, 0.2, 0.0, 1))
    c.restore()
    destellos(F, x, y + 40 * s, t, n=12, rad=260 * s * k, k=k, col=NAR2)

# ---------- escenas ----------
def contador(t, t0, t1):
    return int(3000 * ease((t - t0) / max(0.3, t1 - t0)))

def esc_A(F, t, lt, e, final=False):
    # planeta y órbita abajo: nada en y 300–820 salvo el gancho
    z = lerp(1.18, 1.0, ease(lt / 1.0)) + 0.008 * math.sin(t * 2)
    espacio(F, t)
    escena_orbita(F, t, z=z)
    if not final:
        n = contador(t, 0.0, e["fin"] - 0.2)
        chipb(F, 1560, f"VUELTAS: {n:,}", 60, col=NAR2, k=back(t / 0.25))
    else:
        if t < tw(7, "Tetris"):
            chip(F, W / 2, 560, "POR ESO…", 100, col=CIAN, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 560, "3,000 VUELTAS", 96, col=NAR2, k=back((t - tw(7, "Tetris")) / 0.3))
            destellos(F, W / 2, 560, t, n=10, rad=330, k=back((t - tw(7, "Tetris")) / 0.4), col=NAR2)
        chipb(F, 1560, "VUELTAS: 3,000+", 60, col=NAR2, k=back((t - ini(7)) / 0.3))

def esc_B(F, t, lt, e):
    tpa = tw(1, "partida"); thb = tw(1, "larga") + 0.45; tca = tw(1, "cartucho")
    espacio(F, t, vel=2.0)
    p = eio((t - ini(1)) / max(0.6, tca - ini(1)))
    # la cámara persigue la pieza; la pieza se vuelve cartucho
    x, y, _ = orbita_pos(t)
    F.save(); F.cam(zoom=lerp(1.0, 1.7, p), cx=lerp(TX, x, p), cy=lerp(TY, y, p))
    planeta(F, TX, TY, TR, t, glow=0.0)
    F.restore()
    m = ease((t - tca + 0.25) / 0.5)
    F.c.set_source_rgba(0.01, 0.02, 0.08, 0.6 * m); F.c.rectangle(0, 0, W, H); F.c.fill()
    pieza(F, 540, 1040, 110 * (1 - m), 0, NAR2, rot=t * 1.5, a=1 - m)
    if m > 0:
        cartucho(F, 540, 1040, 1.6 * back(m), rot=0.08 * math.sin(t * 2))
        chispa(F, 540, 1040, (t - tca) / 0.5, col=CIAN, n=14)
    if t < thb:
        chip(F, W / 2, 560, "¿UNA PARTIDA LARGA?", 72, col=CREMA2, k=back((t - tpa + 0.2) / 0.3))
        pk = ease((t - tpa - 0.35) / 0.25)
        if pk > 0:
            F.c.set_source_rgba(*RED[:3], 1); F.c.set_line_width(14); F.c.move_to(W / 2 - 360, 560); F.c.line_to(W / 2 - 360 + 720 * pk, 560); F.c.stroke()
    else:
        chip(F, W / 2, 560, "UN CARTUCHO REAL", 84, col=CIAN, k=back((t - thb) / 0.3))

def esc_C(F, t, lt, e):
    t93 = tw(2, "1993"); tgb = tw(2, "Game"); tde = tw(2, "despegó"); tco = tw(2, "cohete")
    c = F.c
    if t < tde - 0.15:
        # cuarto de preparación: la consola entra en la mochila
        c.set_source(lgrad(0, 0, 0, H, [(0, hx("101A3C")), (1, hx("1E2C5C"))])); c.rectangle(0, 0, W, H); c.fill()
        for i in range(14):
            c.set_source_rgba(1, 1, 1, 0.04); c.rectangle(0, i * 140 + (t * 30) % 140, W, 2); c.fill()
        F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / 2.5)), cx=540, cy=1050)
        # mochila
        c.set_source(lgrad(0, 980, 0, 1450, [(0, hx("2F7D5B")), (1, hx("1B4A36"))])); rrect(c, 320, 1000, 440, 420, 80); c.fill()
        c.set_source_rgba(0.12, 0.3, 0.22, 1); rrect(c, 380, 1180, 320, 180, 30); c.fill()
        pk = ease((t - tgb) / 0.9)
        portatil(F, 540, lerp(880, 1060, pk), 0.62, t, rot=lerp(-0.2, 0, pk))
        c.set_source(lgrad(0, 1000, 0, 1120, [(0, hx("3B9A70")), (1, hx("2F7D5B"))])); rrect(c, 300, 1080, 480, 70, 30); c.fill()
        F.restore()
        sello = ease((t - t93) / 0.3)
        if sello > 0:
            sz = lerp(2.2, 1.0, sello)
            c.save(); c.translate(W / 2, 560); c.rotate(-0.12); c.scale(sz, sz)
            c.set_source_rgba(*NAR[:3], sello); c.set_line_width(12); rrect(c, -190, -80, 380, 160, 22); c.stroke()
            texto(c, "1993", 0, 0, 120, (NAR[0], NAR[1], NAR[2], sello)); c.restore()
        if t >= tgb: chipb(F, 1560, "CON TETRIS ADENTRO", 54, col=CIAN, k=back((t - tgb - 0.3) / 0.3))
    else:
        p = (t - tde + 0.15)
        espacio(F, t, sem=9)
        c.set_source(lgrad(0, 1300, 0, H, [(0, (0, 0, 0, 0)), (1, (0.5, 0.25, 0.1, 0.6))])); c.rectangle(0, 1300, W, 620); c.fill()
        c.set_source_rgba(0.12, 0.1, 0.16, 1); c.rectangle(-100, 1560, W + 200, 400); c.fill()
        sube = 160 * p * p
        sh = 0.006 * math.sin(t * 60) * max(0, 1 - p)
        F.save(); F.cam(zoom=1.0, cx=540, cy=960, rot=sh)
        humo(F, 640, 1540, t, min(1, p / 1.5))
        cohete(F, 640, 1200 - sube, 0.95, t)
        F.restore()
        chip(F, W / 2, 470, "DESPEGÓ", 104, col=NAR2, k=back((t - tde) / 0.3))
        if t >= tco: chipb(F, 1660, "EN UN COHETE RUSO", 50, col=CREMA2, k=back((t - tco) / 0.3))

def esc_D(F, t, lt, e):
    tex = tw(3, "experimento"); teq = tw(3, "equipaje"); tcs = tw(3, "cosmonauta"); tse = tw(3, "Serebrov")
    espacio(F, t, sem=21, vel=0.5)
    c = F.c
    if t < teq - 0.1:
        # tubo de ensayo tachado
        F.save(); F.cam(zoom=lerp(1.0, 1.06, eio(lt / 2)), cx=540, cy=1000)
        c.set_source_rgba(0.85, 0.95, 1, 0.9); c.set_line_width(14); rrect(c, 470, 820, 140, 420, 60); c.stroke()
        lv = 0.5 + 0.05 * math.sin(t * 4)
        c.set_source_rgba(*hx("4FE38A")[:3], 0.9); rrect(c, 484, 820 + 420 * (1 - lv), 112, 406 * lv, 50); c.fill()
        for i in range(6):
            yy = 1200 - ((t * 120 + i * 60) % 300)
            F.g.set_source_rgba(0.6, 1, 0.7, 0.6); F.g.arc(520 + (i % 3) * 20, yy, 8, 0, 6.3); F.g.fill()
        F.restore()
        chip(F, W / 2, 560, "¿UN EXPERIMENTO?", 84, col=CREMA2, k=back((t - ini(3)) / 0.3))
        pk = ease((t - tex) / 0.3)
        if pk > 0:
            c.set_source_rgba(*RED[:3], 1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(400, 860); c.line_to(400 + 280 * pk, 860 + 400 * pk); c.stroke()
            c.move_to(680, 860); c.line_to(680 - 280 * pk, 860 + 400 * pk); c.stroke()
    else:
        p = ease((t - teq + 0.1) / 0.5)
        F.save(); F.cam(zoom=lerp(1.0, 1.08, eio((t - teq) / 3)), cx=540, cy=1050)
        maleta(F, lerp(540, 600, ease((t - tcs) / 0.6)), 1150 + (1 - p) * 500, 0.85, t)
        if t >= tcs - 0.1:
            traje(F, 830, 1050, 0.62 * back((t - tcs + 0.1) / 0.5), t)
        F.restore()
        chip(F, W / 2, 470, "EN SU EQUIPAJE", 90, col=NAR2, k=back((t - teq) / 0.3))
        if t >= tse - 0.1:
            chipb(F, 1580, "SEREBROV", 68, col=CIAN, k=back((t - tse + 0.1) / 0.3))
        elif t >= tcs:
            chipb(F, 1580, "UN COSMONAUTA", 60, col=CREMA2, k=back((t - tcs) / 0.3))

def esc_E(F, t, lt, e):
    tra = tw(4, "raro"); tmi = tw(4, "Mir"); t200 = tw(4, "200"); tdi = tw(4, "días")
    espacio(F, t, sem=33, vel=1.5)
    c = F.c
    pe = back((t - tmi + 0.3) / 0.7) if t >= tmi - 0.3 else 0.0
    if pe > 0:
        F.save(); F.cam(zoom=lerp(1.0, 1.05, eio(lt / 3)), cx=540, cy=1000)
        estacion(F, 540, 1000, 0.85 * pe, t, rot=lerp(1.2, 0, min(1, pe)) + 0.05 * math.sin(t * 0.8), ventana=0.5)
        F.restore()
    else:
        # estelas veloces antes de que entre la estación
        for i in range(30):
            y = 300 + (i * 53) % 1300; x = (i * 97 + t * 1600) % (W + 400) - 200
            F.g.set_source_rgba(*CIAN[:3], 0.5); F.g.rectangle(x, y, 160, 4); F.g.fill()
    if t < tmi - 0.1:
        chip(F, W / 2, 560, "Y AÚN HAY MÁS", 92, col=CIAN, k=back((t - ini(4)) / 0.3))
    else:
        chip(F, W / 2, 470, "ESTACIÓN MIR", 92, col=CREMA2, k=back((t - tmi) / 0.3))
    if t >= t200 - 0.4:
        p = ease((t - t200 + 0.4) / max(0.5, tdi + 0.3 - t200 + 0.4))
        n = max(1, int(196 * p))
        fl = (t * 12) % 1 if p < 1 else 0
        calendario(F, 780, 1500, 0.72 * back((t - t200 + 0.4) / 0.3), n, flip=fl)
        if p >= 1:
            chipb(F, 1700, "196 DÍAS", 56, col=NAR2, k=back((t - tdi - 0.3) / 0.3))

def esc_F(F, t, lt, e):
    tsen = tw(5, "sentido"); tun = tw(5, "Unión"); tju = tw(5, "juego"); tor = tw(5, "órbita")
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("1A0E2E")), (1, hx("3A1838"))])); c.rectangle(0, 0, W, H); c.fill()
    # rejilla de pozo
    gx0, gw, cs = 330, 10, 50
    c.set_source_rgba(0.05, 0.03, 0.1, 0.8); c.rectangle(gx0, 760, gw * cs, 800); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(1)
    for i in range(gw + 1): c.move_to(gx0 + i * cs, 760); c.line_to(gx0 + i * cs, 1560); c.stroke()
    for j in range(17): c.move_to(gx0, 760 + j * cs); c.line_to(gx0 + gw * cs, 760 + j * cs); c.stroke()
    # piezas que caen y se apilan
    caidas = [(0, 3, 0), (1, 6, 1), (2, 0, 2), (3, 8, 3), (4, 4, 4), (0, 1, 5), (2, 6, 0), (1, 2, 3)]
    alturas = [15, 15, 14, 13, 13, 12, 12, 11]
    for i, (forma, col_x, ci) in enumerate(caidas):
        t0 = ini(5) + i * 0.55
        p = ease((t - t0) / 0.5)
        if p <= 0: continue
        yfin = 760 + alturas[i] * cs
        pieza(F, gx0 + col_x * cs + 50, lerp(700, yfin, p), cs, forma, PIEZA_COLS[ci], glow=0.3)
    if t < tun:
        chip(F, W / 2, 560, "TIENE SENTIDO", 96, col=CIAN, k=back((t - tsen) / 0.3))
    elif t < tju - 0.1:
        chip(F, W / 2, 560, "HECHO EN LA URSS", 84, col=NAR2, k=back((t - tun) / 0.3))
    else:
        chip(F, W / 2, 470, "UN JUEGO RUSO…", 78, col=NAR2, k=back((t - tju) / 0.3))
        if t >= tor - 0.3:
            chip(F, W / 2, 640, "…EN ÓRBITA", 84, col=CIAN, k=back((t - tor + 0.3) / 0.3))
            estacion(F, 760, 1450, 0.35 * back((t - tor + 0.3) / 0.4), t, rot=0.2 * math.sin(t))

def esc_G(F, t, lt, e):
    tpr = tw(6, "primer"); tes = tw(6, "espacio"); tre = tw(6, "récord")
    espacio(F, t, sem=44)
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.4)), cx=540, cy=1000)
    # ventana redonda de la estación con la consola flotando adentro
    c = F.c
    c.set_source_rgba(0.75, 0.78, 0.85, 1); c.arc(540, 1080, 330, 0, 6.3); c.fill()
    c.set_source(rgrad(540, 1080, 20, 300, [(0, hx("2A3A6A")), (1, hx("101830"))])); c.arc(540, 1080, 290, 0, 6.3); c.fill()
    for i in range(8):
        a = i * math.pi / 4; c.set_source_rgba(0.4, 0.42, 0.5, 1); c.arc(540 + 310 * math.cos(a), 1080 + 310 * math.sin(a), 12, 0, 6.3); c.fill()
    portatil(F, 540, 1080 + 20 * math.sin(t * 1.4), 0.62, t, rot=0.25 * math.sin(t * 0.9))
    F.restore()
    if t < tre - 0.1:
        chip(F, W / 2, 560, "EL PRIMERO EN EL ESPACIO", 62, col=CIAN, k=back((t - tpr + 0.2) / 0.3))
    else:
        medalla(F, 790, 1440, 0.62, t, k=back((t - tre + 0.1) / 0.45))
        chip(F, W / 2, 560, "RÉCORD", 120, col=NAR2, k=back((t - tre) / 0.3))

def gesto_tet(t):
    if t < ini(1) or tw(4, "Mir") <= t < ini(5) or tw(6, "récord") <= t < ini(7): return "wow"
    if ini(1) <= t < tw(1, "larga") + 0.45 or ini(3) <= t < tw(3, "equipaje"): return "duda"
    return "feliz"
usar_gestos(gesto_tet)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.18), ("whoosh", 0.3, 0.14), ("ding", tw(0, "Tierra"), 0.18, 1318)]
    ev += [("pop", 0.5 + i * 0.5, 0.08, 700 + i * 80) for i in range(4)]
    ev += [("whoosh", tw(1, "partida"), 0.14), ("buzz", tw(1, "partida") + 0.35, 0.12), ("boom", tw(1, "cartucho"), 0.2), ("ding", tw(1, "cartucho") + 0.1, 0.18, 1568),
           ("boom", tw(2, "1993"), 0.2), ("pop", tw(2, "Game"), 0.14, 800), ("boom", tw(2, "despegó"), 0.26), ("whoosh", tw(2, "cohete"), 0.2),
           ("buzz", tw(3, "experimento"), 0.16), ("whoosh", tw(3, "equipaje") - 0.1, 0.16), ("pop", tw(3, "cosmonauta"), 0.14, 900), ("ding", tw(3, "Serebrov"), 0.16, 1175),
           ("whoosh", tw(4, "raro"), 0.18), ("boom", tw(4, "Mir"), 0.24), ("ding", tw(4, "días"), 0.2, 1568),
           ("pop", tw(5, "sentido"), 0.12, 600), ("ding", tw(5, "Unión"), 0.16, 1046), ("pop", tw(5, "juego"), 0.14, 800), ("ding", tw(5, "órbita"), 0.18, 1318),
           ("whoosh", tw(6, "primer") - 0.2, 0.16), ("boom", tw(6, "récord"), 0.24), ("ding", tw(6, "récord") + 0.1, 0.2, 1568),
           ("whoosh", tw(7, "Por"), 0.16), ("ding", tw(7, "Tierra"), 0.22, 784)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")
