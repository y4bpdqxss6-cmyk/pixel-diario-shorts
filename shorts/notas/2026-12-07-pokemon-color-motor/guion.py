"""Short Pixel Diario 2026-12-07 (mañana) — Pokémon tiene un color que casi nunca sale.
Guion de la cola (shorts/cola/2026-12-07-1-pokemon-color-1-de-8192.md). Nada de Pokémon dibujados, Poké Ball,
ni logos: siluetas de huevo que cambian de color, cartuchos lisos, pasto, reloj, mapa inventado y una sombra
roja ondulada bajo el agua (sin el diseño del personaje).
Paleta "lago de noche": verde azulado profundo + dorado + rojo coral. Música "aventura".
Subtítulos propios: 3-6 palabras, 76 px, en y 780 sobre caja oscura, palabra actual en dorado.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon tiene colores que salen una vez cada 8,192.", "Pokemon tiene colores que salen una vez cada ocho mil ciento noventa y dos.", 1.02),
 ("B", "Desde Oro y Plata, cada criatura salvaje tiene una versión de otro color.", "Desde Oro y Plata, cada criatura salvaje tiene una versión de otro color.", 1.1),
 ("C", "Pero sale tan poco que puedes jugar años y no ver ni una.", "Pero sale tan poco que puedes jugar años y no ver ni una.", 1.08),
 ("D", "Haz las cuentas: con una por minuto, son casi seis días seguidos, en promedio.", "Haz las cuentas: con una por minuto, son casi seis días seguidos, en promedio.", 1.1),
 ("E", "Y eso no es lo más raro.", "Y eso no es lo más raro.", 1.0),
 ("F", "Hay un lugar donde el juego te la pone a la fuerza.", "Hay un lugar donde el juego te la pone a la fuerza.", 1.06),
 ("G", "En el Lago de la Furia te espera un Gyarados rojo.", "En el Lago de la Furia te espera un Gáiarados rojo.", 1.02),
 ("H", "Siempre. No es suerte: está ahí para todos.", "Siempre. No es suerte: está ahí para todos.", 1.02),
 ("I", "Así que si viste uno rojo, fue regalo.", "Así que si viste uno rojo, fue regalo.", 1.04),
 ("J", "Los demás… salen una vez cada 8,192.", "Los demás... salen una vez cada ocho mil ciento noventa y dos.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, en el tercio central, sobre caja oscura ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 780, 76, 900
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".?…" or (_p[0][-1] in ",:" and len(_cur) >= 2):
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and _ng[-1][-1][0][-1] not in ".?…" and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.01, 0.05, 0.06, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.84, 0.29, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "POKÉMON: 1 DE CADA 8,192"
GANCHO["resalta"] = ["8,192"]
GANCHO["col"] = hx("FFD54A")

# ---------- paleta ----------
T1, T2, T3 = hx("021216"), hx("06323A"), hx("0B4E58")
ORO, ORO2 = hx("FFD54A"), hx("C9930F")
AZUL, AZUL2 = hx("5C8DFF"), hx("2A4FC2")
CIAN = hx("4FF0E0")
CORAL, CORAL2 = hx("FF5A4E"), hx("A8201A")
MAG = hx("FF5FC0")
PLATA, PLATA2 = hx("E4E9F2"), hx("8D97AA")
PAPEL = hx("F3EBD6")
TINTA = hx("23303A")
CHIP_Y = 410

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

# ---------- fondos ----------
def fondo_lago(F, t, top=T1, mid=T2, agua=T3, hor=1240, luz=ORO, ondas=CIAN):
    """cielo con estrellas, luz detrás del protagonista y agua con ondas que llenan el tercio de abajo"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, hor, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, hor + 900); c.fill()
    rr = np.random.default_rng(11)
    for i in range(70):
        x = rr.uniform(-60, W + 60); y = rr.uniform(0, hor - 60)
        c.set_source_rgba(1, 1, 1, 0.12 + 0.12 * math.sin(t * 2.5 + i)); c.arc(x, y, 1.5 + i % 3, 0, 6.3); c.fill()
    F.g.set_source(rgrad(W / 2, hor - 200, 20, 700, [(0, (*luz[:3], 0.18)), (1, (*luz[:3], 0))])); F.g.arc(W / 2, hor - 200, 700, 0, 6.3); F.g.fill()
    c.set_source(lgrad(0, hor, 0, H, [(0, agua), (1, top)])); c.rectangle(-900, hor, W + 1800, H - hor + 900); c.fill()
    c.set_line_width(3)
    for j in range(14):
        yy = hor + (H - hor) * ((j + (t * 0.35) % 1) / 14) ** 1.6
        c.set_source_rgba(*ondas[:3], 0.12 + 0.18 * (yy - hor) / (H - hor))
        c.move_to(-100, yy)
        for x in range(-100, W + 120, 40): c.line_to(x, yy + 6 * math.sin(x / 70 + t * 2 + j))
        c.stroke()

def fondo_rayos(F, t, col1, col2, rayos=ORO, cy=1100):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    F.g.save(); F.g.translate(W / 2, cy); F.g.rotate(-t * 0.35)
    for i in range(16):
        a = i * 2 * math.pi / 16; F.g.move_to(0, 0); F.g.arc(0, 0, 1500, a, a + 0.12); F.g.close_path()
        F.g.set_source_rgba(*rayos[:3], 0.08); F.g.fill()
    F.g.restore()
    rr = np.random.default_rng(8)
    for i in range(60):
        x = (rr.uniform(0, W) - t * 12 * (1 + i % 3)) % W; y = (rr.uniform(0, H) - t * 30) % H
        F.c.set_source_rgba(*rayos[:3], 0.1 + 0.06 * math.sin(t * 2 + i)); F.c.arc(x, y, 2 + i % 3, 0, 6.3); F.c.fill()

# ---------- objetos ----------
def huevo_path(c, x, y, r):
    c.save(); c.translate(x, y); c.scale(r, r * 1.25)
    c.move_to(0, -1); c.curve_to(0.75, -1, 0.95, 0.15, 0.85, 0.45); c.curve_to(0.7, 0.95, -0.7, 0.95, -0.85, 0.45)
    c.curve_to(-0.95, 0.15, -0.75, -1, 0, -1); c.close_path(); c.restore()

def huevo(F, x, y, r, t, mix=0.0, a=1.0, rot=0.0, cara=True):
    """silueta de huevo genérica; mix 0 = azul común, 1 = dorado brillante"""
    if a <= 0.01 or r <= 1: return
    c = F.c
    sombra(F, x, y + r * 1.2, r * 1.1, 0.5)
    if mix > 0.05:
        F.g.set_source(rgrad(x, y, r * 0.2, r * 2.0, [(0, (*ORO[:3], 0.55 * mix * a)), (1, (*ORO[:3], 0))])); F.g.arc(x, y, r * 2.0, 0, 6.3); F.g.fill()
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    c.push_group()
    claro = mezcla(hx("A9C2FF"), hx("FFF2B0"), mix); base = mezcla(AZUL, ORO, mix); osc = mezcla(AZUL2, ORO2, mix)
    huevo_path(c, x, y, r); c.set_source(lgrad(x, y - r * 1.25, x, y + r * 1.1, [(0, claro), (0.5, base), (1, osc)])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(max(4, r * 0.05)); c.stroke()
    # manchas
    for (dx, dy, rr) in ((-0.35, -0.2, 0.18), (0.4, 0.15, 0.14), (-0.1, 0.5, 0.12)):
        c.set_source_rgba(*mezcla(osc, (1, 1, 1, 1), 0.1)[:3], 0.8); c.arc(x + dx * r, y + dy * r, rr * r, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.save(); c.translate(x - r * 0.35, y - r * 0.6); c.scale(r * 0.16, r * 0.26); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    if cara:   # ojos grandes y cejas (expresión)
        for lado in (-1, 1):
            ex, ey = x + lado * r * 0.3, y - r * 0.05
            c.set_source_rgba(1, 1, 1, 1); c.arc(ex, ey, r * 0.15, 0, 6.3); c.fill()
            c.set_source_rgba(0.05, 0.05, 0.1, 1); c.arc(ex + r * 0.03 * math.sin(t * 1.3), ey + r * 0.02, r * 0.08, 0, 6.3); c.fill()
            c.set_source_rgba(0.05, 0.05, 0.1, 1); c.set_line_width(r * 0.05); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(ex - r * 0.12, ey - r * 0.24 - lado * r * 0.0); c.line_to(ex + r * 0.12, ey - r * 0.27); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if mix > 0.4: destellos(F, x, y, t, n=10, rad=r * 1.5, k=mix, col=ORO)

def ruleta(F, x, y, valor, t, s=1.0, col=ORO, a=1.0):
    """marcador tipo odómetro con un número"""
    if a <= 0.01: return
    c = F.c; txt = f"{int(valor):,}"
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(0, 0, 0, 0.45); rrect(c, -222, -78, 452, 170, 30); c.fill()
    c.set_source(lgrad(0, -86, 0, 86, [(0, hx("1F2B33")), (1, hx("0A1014"))])); rrect(c, -230, -86, 460, 172, 30); c.fill()
    c.set_source_rgba(*col[:3], 0.9); c.set_line_width(6); rrect(c, -230, -86, 460, 172, 30); c.stroke()
    texto(c, txt, 0, 0, 110, (*col[:3], 1))
    c.set_source_rgba(1, 1, 1, 0.12); rrect(c, -210, -76, 420, 50, 20); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    F.g.set_source_rgba(*col[:3], 0.18 * a); rrect(F.g, x - 240 * s, y - 96 * s, 480 * s, 192 * s, 34 * s); F.g.fill()

def cartucho(F, x, y, s, col, col2, etiqueta, rot=0.0, a=1.0):
    """cartucho liso sin marca; solo una palabra de color"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    sombra(F, x, y + 300 * s, 300 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -280, 0, 280, [(0, mezcla(col, (1, 1, 1, 1), 0.35)), (0.5, col), (1, col2)]))
    c.move_to(-220, -280); c.line_to(160, -280); c.line_to(220, -220); c.line_to(220, 280); c.line_to(-220, 280); c.close_path(); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -170, -230, 340, 280, 18); c.fill()
    texto(c, etiqueta, 0, -90, 76, (1, 1, 1, 1))
    for i in range(7): c.set_source_rgba(0.95, 0.8, 0.35, 1); c.rectangle(-180 + i * 52, 210, 30, 60); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); rrect(c, -200, -266, 330, 12, 6); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def pasto(F, t, y, alto=170, col=hx("1FA866"), col2=hx("0B5A36"), n=46, fase=0.0):
    """fila de pasto alto de borde a borde, meciéndose"""
    c = F.c
    for i in range(n):
        x = -40 + i * (W + 80) / (n - 1)
        h = alto * (0.75 + 0.25 * math.sin(i * 1.7))
        sw = 26 * math.sin(t * 2.2 + i * 0.6 + fase)
        c.move_to(x - 22, y); c.curve_to(x - 10, y - h * 0.5, x + sw * 0.5, y - h * 0.8, x + sw, y - h)
        c.curve_to(x + sw * 0.4 + 6, y - h * 0.7, x + 14, y - h * 0.4, x + 22, y); c.close_path()
        c.set_source(lgrad(0, y - h, 0, y, [(0, col), (1, col2)])); c.fill()

def reloj(F, x, y, r, ang, a=1.0):
    c = F.c
    sombra(F, x, y + r * 1.1, r, 0.5)
    c.save(); c.push_group()
    c.set_source(lgrad(x, y - r, x, y + r, [(0, hx("FFFFFF")), (1, hx("CFD8E0"))])); c.arc(x, y, r, 0, 6.3); c.fill_preserve()
    c.set_source_rgba(*ORO[:3], 1); c.set_line_width(r * 0.1); c.stroke()
    for i in range(12):
        an = i * math.pi / 6
        c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(r * 0.03)
        c.move_to(x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78); c.line_to(x + math.cos(an) * r * 0.88, y + math.sin(an) * r * 0.88); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(r * 0.07)
    c.move_to(x, y); c.line_to(x + math.sin(ang / 12) * r * 0.5, y - math.cos(ang / 12) * r * 0.5); c.stroke()
    c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(r * 0.04)
    c.move_to(x, y); c.line_to(x + math.sin(ang) * r * 0.75, y - math.cos(ang) * r * 0.75); c.stroke()
    c.set_source_rgba(*TINTA[:3], 1); c.arc(x, y, r * 0.06, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def sol(c, x, y, r, a=1.0):
    c.set_source_rgba(*ORO[:3], a); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_line_width(r * 0.18); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        an = i * math.pi / 4
        c.move_to(x + math.cos(an) * r * 1.3, y + math.sin(an) * r * 1.3); c.line_to(x + math.cos(an) * r * 1.7, y + math.sin(an) * r * 1.7); c.stroke()

def luna(c, x, y, r, a=1.0, fondo=T2):
    c.set_source_rgba(*PLATA[:3], a); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_source_rgba(*fondo[:3], a); c.arc(x + r * 0.45, y - r * 0.2, r * 0.85, 0, 6.3); c.fill()

def mapa(F, x, y, s, t, luz=0.0, abre=1.0, a=1.0):
    """mapa genérico en papel: caminos, árboles redondos y un lago que puede iluminarse"""
    if a <= 0.01 or abre <= 0.01: return
    c = F.c
    sombra(F, x, y + 330 * s, 420 * s)
    c.save(); c.translate(x, y); c.scale(s * abre, s)
    c.push_group()
    c.set_source(lgrad(0, -300, 0, 300, [(0, PAPEL), (1, hx("D9CBA6"))])); rrect(c, -380, -300, 760, 600, 18); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(0.75, 0.62, 0.4, 1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-340, 220); c.curve_to(-200, 120, -150, -60, 0, -100); c.curve_to(120, -130, 180, -220, 340, -250); c.stroke()
    c.move_to(-20, -100); c.line_to(-60, 260); c.stroke()
    rr = np.random.default_rng(4)
    for i in range(16):
        tx, ty = rr.uniform(-340, 340), rr.uniform(-260, 260)
        if (tx - 170) ** 2 / 1.6 + (ty - 90) ** 2 < 150 ** 2: continue
        c.set_source_rgba(0.2, 0.55, 0.3, 1); c.arc(tx, ty, 22, 0, 6.3); c.fill()
    # lago
    c.save(); c.translate(170, 90); c.scale(170, 120)
    c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source(lgrad(0, -30, 0, 210, [(0, mezcla(hx("4AA8E8"), CORAL, luz * 0.6)), (1, mezcla(hx("1E5FA8"), CORAL2, luz * 0.6))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if luz > 0:
        F.g.set_source(rgrad(x + 170 * s, y + 90 * s, 20, 320 * s, [(0, (*CORAL[:3], 0.6 * luz)), (1, (*CORAL[:3], 0))])); F.g.arc(x + 170 * s, y + 90 * s, 320 * s, 0, 6.3); F.g.fill()

def flecha(F, x0, y0, x1, y1, p, col=ORO, w=12):
    if p <= 0: return
    c = F.c; xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(w + 8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(xe, ye); c.stroke()
    c.set_source_rgba(*col[:3], 1); c.set_line_width(w)
    c.move_to(x0, y0); c.line_to(xe, ye); c.stroke()
    an = math.atan2(ye - y0, xe - x0)
    for d in (-0.5, 0.5):
        c.move_to(xe, ye); c.line_to(xe - 44 * math.cos(an + d), ye - 44 * math.sin(an + d)); c.stroke()

def serpiente(F, x, y, s, t, sube=1.0, a=1.0):
    """sombra roja ondulada bajo el agua con ojos brillantes (genérica, sin diseño de personaje)"""
    if a <= 0.01 or sube <= 0.01: return
    c = F.c
    yy = y + (1 - sube) * 260 * s
    F.g.set_source(rgrad(x, yy, 20, 520 * s, [(0, (*CORAL[:3], 0.45 * sube * a)), (1, (*CORAL[:3], 0))])); F.g.arc(x, yy, 520 * s, 0, 6.3); F.g.fill()
    c.save(); c.push_group()
    pts = []
    for i in range(41):
        u = i / 40
        px = x + (u - 0.5) * 760 * s
        py = yy + math.sin(u * 3 * math.pi + t * 3) * 70 * s
        pts.append((px, py, (22 + 70 * math.sin(u * math.pi) ** 0.7) * s))
    for px, py, r in pts:
        c.set_source_rgba(*CORAL2[:3], 0.9); c.arc(px, py, r, 0, 6.3); c.fill()
    for px, py, r in pts:
        c.set_source_rgba(*CORAL[:3], 0.75); c.arc(px, py - r * 0.25, r * 0.7, 0, 6.3); c.fill()
    hx_, hy, hr = pts[-1][0] + 40 * s, pts[-1][1] - 30 * s, 80 * s
    c.set_source_rgba(*CORAL[:3], 0.95); c.arc(hx_, hy, hr, 0, 6.3); c.fill()
    for d in (-1, 1):
        ex, ey = hx_ + 20 * s + d * 30 * s, hy - 20 * s
        c.set_source_rgba(1, 0.97, 0.7, 1); c.arc(ex, ey, 16 * s, 0, 6.3); c.fill()
        c.set_source_rgba(0.1, 0, 0, 1); c.set_line_width(7 * s)
        c.move_to(ex - 22 * s, ey - 26 * s - d * 6 * s); c.line_to(ex + 20 * s, ey - 20 * s + d * 6 * s); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a * 0.92); c.restore()
    for px, py, r in pts[::6]:   # brillo de los ojos y del lomo
        F.g.set_source_rgba(*CORAL[:3], 0.22 * a * sube); F.g.arc(px, py, r * 0.5, 0, 6.3); F.g.fill()
    F.g.set_source_rgba(1, 0.95, 0.6, 0.8 * a * sube); F.g.arc(hx_ + 20 * s, hy - 20 * s, 30 * s, 0, 6.3); F.g.fill()

def agua_encima(F, y, t, a=0.55):
    """capa de agua semitransparente con ondas (para que la sombra se vea 'debajo')"""
    c = F.c
    c.set_source_rgba(0.02, 0.2, 0.25, a); c.rectangle(-900, y, W + 1800, H); c.fill()
    c.set_line_width(4)
    for j in range(10):
        yy = y + 30 + j * 70
        c.set_source_rgba(*CIAN[:3], 0.25); c.move_to(-60, yy)
        for x in range(-60, W + 80, 40): c.line_to(x, yy + 8 * math.sin(x / 60 + t * 2.4 + j))
        c.stroke()

def dado(F, x, y, s, t, tache=0.0, rot=0.0):
    c = F.c
    sombra(F, x, y + 170 * s, 180 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source(lgrad(0, -140, 0, 140, [(0, hx("FFFFFF")), (1, hx("C8D2DC"))])); rrect(c, -140, -140, 280, 280, 40); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    for dx, dy in ((-70, -70), (70, 70), (0, 0), (70, -70), (-70, 70)):
        c.set_source_rgba(*TINTA[:3], 1); c.arc(dx, dy, 24, 0, 6.3); c.fill()
    c.restore()
    if tache > 0:
        c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(36 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
        L = 230 * s * tache
        c.move_to(x - L, y - L); c.line_to(x + L, y + L); c.stroke()
        if tache > 0.5:
            L2 = 230 * s * (tache - 0.5) * 2
            c.move_to(x + 230 * s, y - 230 * s); c.line_to(x + 230 * s - 2 * L2, y - 230 * s + 2 * L2); c.stroke()

def regalo(F, x, y, s, t, abre=0.0, a=1.0):
    c = F.c
    sombra(F, x, y + 230 * s, 300 * s)
    if abre > 0:
        F.g.set_source(rgrad(x, y - 200 * s, 20, 500 * s, [(0, (*CORAL[:3], 0.7 * abre)), (1, (*CORAL[:3], 0))])); F.g.arc(x, y - 200 * s, 500 * s, 0, 6.3); F.g.fill()
        F.g.save(); F.g.translate(x, y - 160 * s); F.g.rotate(t * 0.8)
        for i in range(10):
            an = i * 2 * math.pi / 10; F.g.move_to(0, 0); F.g.arc(0, 0, 600 * s * abre, an, an + 0.14); F.g.close_path()
            F.g.set_source_rgba(*ORO[:3], 0.18 * abre); F.g.fill()
        F.g.restore()
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source(lgrad(0, -150, 0, 230, [(0, hx("FF7FD0")), (1, hx("B0207A"))])); rrect(c, -230, -110, 460, 340, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*ORO[:3], 1); c.rectangle(-36, -110, 72, 340); c.fill()
    c.save(); c.translate(0, -150 - 260 * abre); c.rotate(-0.5 * abre)
    c.set_source(lgrad(0, -50, 0, 40, [(0, hx("FF9BDB")), (1, hx("C8308C"))])); rrect(c, -260, -50, 520, 90, 18); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*ORO[:3], 1); c.rectangle(-36, -50, 72, 90); c.fill()
    for d in (-1, 1):
        c.save(); c.translate(d * 60, -70); c.scale(70, 40); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(*ORO[:3], 1); c.fill()
    c.restore()
    c.restore()

def calendario(F, x, y, s, txt, col=CORAL, rot=0.0, a=1.0):
    if a <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source_rgba(1, 1, 1, 1); rrect(c, -170, -190, 340, 380, 22); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*col[:3], 1); rrect(c, -170, -190, 340, 110, 22); c.fill(); c.rectangle(-170, -110, 340, 30); c.fill()
    texto(c, "AÑO", 0, -135, 54, (1, 1, 1, 1))
    texto(c, txt, 0, 60, 170, (*TINTA[:3], 1))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def jugadores(F, cx, cy, rx, ry, n, t, marca=0.0):
    """puntitos de colores (jugadores genéricos) alrededor del lago; marca>0 les pone un brillo rojo a todos"""
    c = F.c
    cols = [CIAN, ORO, MAG, AZUL, hx("8CFF6A"), PLATA]
    for i in range(n):
        an = i * 2 * math.pi / n + t * 0.2
        x = cx + math.cos(an) * rx; y = cy + math.sin(an) * ry
        k = back((marca * n - i) / 1.5) if marca > 0 else 0
        if k > 0:
            F.g.set_source_rgba(*CORAL[:3], 0.6 * min(1, k)); F.g.arc(x, y - 60, 30 * min(1.2, k), 0, 6.3); F.g.fill()
            c.set_source_rgba(*CORAL[:3], 1); c.arc(x, y - 60, 16 * min(1.2, k), 0, 6.3); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(x, y, 26, 0, 6.3); c.fill()
        c.set_source_rgba(*cols[i % len(cols)][:3], 1); c.arc(x, y, 20, 0, 6.3); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5); c.arc(x - 6, y - 6, 6, 0, 6.3); c.fill()

def flash(F, t, t0, col=(1, 0.96, 0.85), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.85 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: el huevo que cambia de color y el marcador, abajo, moviéndose desde el fotograma 0
    fondo_rayos(F, t, hx("03161A"), hx("0B4450"), rayos=ORO, cy=1150)
    t0 = ini(9) if final else 0.0
    zA = lerp(1.18, 1.0, ease((t - t0) / 0.9)) + 0.012 * math.sin(t * 2.2)
    F.save(); camf(F, zoom=zA, cx=540, cy=1150)
    pasto(F, t, 1700, alto=150, n=40, fase=1.0)
    mix = 0.5 + 0.5 * math.sin((t - t0) * 6.5)
    if final and t >= tw(9, "salen"): mix = 0.5 + 0.5 * math.sin((t - t0) * 9)
    huevo(F, 540, 1110, 175, t, mix=mix, rot=0.06 * math.sin(t * 3))
    F.restore()
    if final:
        val = 8192
        chip(F, W / 2, CHIP_Y, "1 DE CADA 8,192", 92, col=ORO, k=back((t - t0) / 0.3))
    else:
        val = max(1, 8192 * ease(min(1, (t + 0.05) / 1.3))) if t < 1.25 else 8192
    ruleta(F, 640, 1530, val, t, s=0.82, col=ORO)

def esc_B(F, t, lt, e):
    tor = tw(1, "Oro"); tpl = tw(1, "Plata"); tca = tw(1, "cada"); tve = tw(1, "versión"); tco = tw(1, "color")
    if t < tca - 0.1:
        # toma 1: dos cartuchos lisos (dorado y plateado) caen con rebote
        fondo_lago(F, t, luz=ORO)
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 0.6)), cx=540, cy=1080)
        k1 = back((t - tor + 0.15) / 0.4); k2 = back((t - tpl + 0.1) / 0.4)
        cartucho(F, 360, lerp(900, 1180, min(1, k1)), 0.8, ORO, ORO2, "ORO", rot=-0.08, a=min(1, max(0, k1 * 3)))
        cartucho(F, 730, lerp(900, 1200, min(1, k2)), 0.8, PLATA, PLATA2, "PLATA", rot=0.08, a=min(1, max(0, k2 * 3)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "ORO Y PLATA", 96, col=ORO, k=back((t - ini(1)) / 0.3))
    else:
        # toma 2: dos huevos iguales, uno azul y uno dorado
        fondo_lago(F, t, top=hx("040E22"), mid=hx("0C2450"), agua=hx("123A70"), luz=AZUL)
        flash(F, t, tca - 0.1)
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease((t - tca) / 0.4)), cx=540, cy=1100)
        kL = back((t - tca + 0.1) / 0.35); kR = back((t - tve) / 0.4) if t >= tve - 0.05 else 0
        huevo(F, 330, 1110, 140 * kL, t, mix=0.0)
        huevo(F, 760, 1110, 140 * kR, t, mix=1.0 if kR > 0.3 else 0.0)
        if kR > 0.3: texto(F.c, "=", 545, 1110, 120, (1, 1, 1, min(1, kR)))
        F.restore()
        if t >= tve - 0.05: chip(F, W / 2, CHIP_Y, "OTRO COLOR", 104, col=ORO, k=back((t - tve) / 0.3))
        else: chip(F, W / 2, CHIP_Y, "CADA CRIATURA", 90, col=AZUL, k=back((t - tca) / 0.3))

def esc_C(F, t, lt, e):
    tpo = tw(2, "poco"); tan = tw(2, "años"); tni = tw(2, "ni")
    if t < tan - 0.1:
        # toma 1: pasto alto que se mueve y un contador de encuentros que sube
        fondo_lago(F, t, top=hx("02140C"), mid=hx("0A3A22"), agua=hx("0E4A2C"), luz=hx("8CFF6A"), ondas=hx("8CFF6A"))
        F.save(); camf(F, zoom=lerp(1.0, 1.12, eio(lt / 2.0)), cx=540, cy=1200)
        pasto(F, t, 1500, alto=260, n=34)
        pasto(F, t, 1720, alto=300, n=30, fase=2.0, col=hx("2CC97A"), col2=hx("0F6B40"))
        F.restore()
        val = lerp(1, 5000, eio((t - ini(2)) / max(0.5, tan - ini(2))))
        ruleta(F, 560, 1080, val, t, s=1.0, col=CIAN)
        texto(F.c, "ENCUENTROS", 560, 960, 48, (*CIAN[:3], 1))
        chip(F, W / 2, CHIP_Y, "SALE TAN POCO", 92, col=hx("8CFF6A"), k=back((t - tpo) / 0.3))
    else:
        # toma 2: calendarios que vuelan (año 1, 2, 3) y caras de "?"
        fondo_rayos(F, t, hx("1A0814"), hx("4A1236"), rayos=MAG, cy=1100)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tan) / 0.4)), cx=540, cy=1100)
        for i in range(3):
            k = back((t - tan - 0.25 * i) / 0.35)
            if k > 0: calendario(F, 330 + i * 220, 1120 - 30 * i, 0.72 * k, str(i + 1), col=MAG if i == 2 else CORAL, rot=(-0.15 + 0.15 * i), a=min(1, k))
        F.restore()
        if t >= tni - 0.05: chip(F, W / 2, CHIP_Y, "NI UNA", 110, col=MAG, k=back((t - tni) / 0.3))
        else: chip(F, W / 2, CHIP_Y, "AÑOS", 110, col=CORAL, k=back((t - tan) / 0.3))

def esc_D(F, t, lt, e):
    tmi = tw(3, "minuto"); tse = tw(3, "seis"); tpr = tw(3, "promedio")
    if t < tse - 0.1:
        # toma 1: reloj que gira rapidísimo
        fondo_rayos(F, t, hx("0E1206"), hx("3A3A0C"), rayos=ORO, cy=1120)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)) + 0.04 * eio(lt / 2), cx=540, cy=1120, rot=0.02 * math.sin(t * 3))
        reloj(F, 540, 1120, 260, (t - ini(3)) * 18)
        F.restore()
        if t >= tmi - 0.1: chip(F, W / 2, CHIP_Y, "1 POR MINUTO", 96, col=ORO, k=back((t - tmi) / 0.3))
        else: chip(F, W / 2, CHIP_Y, "HAZ LAS CUENTAS", 86, col=ORO, k=back((t - ini(3)) / 0.3))
    else:
        # toma 2: seis días: soles y lunas que aparecen en dos filas
        fondo_lago(F, t, top=hx("0A0820"), mid=hx("2A2058"), agua=hx("342870"), luz=ORO, ondas=ORO)
        flash(F, t, tse - 0.1)
        c = F.c
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease((t - tse) / 0.5)), cx=540, cy=1080)
        for i in range(6):
            k = back((t - tse - 0.15 * i) / 0.3)
            if k <= 0: continue
            x = 410 + (i % 3) * 215; y = 1020 + (i // 3) * 250
            c.set_source_rgba(0, 0, 0, 0.35); rrect(c, x - 98, y - 98, 196, 196, 26); c.fill()
            c.set_source_rgba(0.1, 0.12, 0.3, 0.9); rrect(c, x - 94, y - 94 * min(1, k), 188, 188 * min(1, k), 26); c.fill()
            sol(c, x - 35, y - 25, 34 * min(1.1, k)); luna(c, x + 45, y + 35, 32 * min(1.1, k), fondo=hx("1A1E4C"))
            texto(c, f"DÍA {i + 1}", x, y + 124, 38, (1, 1, 1, min(1, k)))
        F.restore()
        flash(F, t, tpr - 0.05, col=(1, 0.9, 0.6), d=0.2)
        chip(F, W / 2, CHIP_Y, "8,192 MIN ≈ 6 DÍAS", 80, col=ORO, k=back((t - tse) / 0.3))

def esc_E(F, t, lt, e):
    # "Y eso no es lo más raro.": el huevo dorado tiembla y salen signos de "!" (mascota en duda)
    tra = tw(4, "raro")
    fondo_rayos(F, t, hx("1A0606"), hx("50140E"), rayos=CORAL, cy=1120)
    F.save(); camf(F, zoom=lerp(1.4, 1.0, ease(lt / 0.35)), cx=540, cy=1120, rot=0.03 * math.sin(t * 20) * (t >= tra))
    huevo(F, 540, 1110, 150, t, mix=1.0, rot=0.12 * math.sin(t * 18) * (t >= tra - 0.2))
    for i, d in enumerate((-1, 1)):
        k = back((t - tra - 0.1 * i) / 0.3)
        if k > 0: texto(F.c, "!", 540 + d * 290, 1000 - 40 * i, int(190 * min(1.2, k)), (*CORAL[:3], 1))
    F.restore()
    flash(F, t, ini(4), col=(1, 0.6, 0.5), d=0.25); flash(F, t, tra - 0.05, col=(1, 0.85, 0.6), d=0.2)
    chip(F, W / 2, CHIP_Y, "LO MÁS RARO", 100, col=CORAL, k=back((t - ini(4)) / 0.3))

def esc_F(F, t, lt, e):
    tlu = tw(5, "lugar"); tfu = tw(5, "fuerza")
    fondo_lago(F, t, top=hx("041016"), mid=hx("0C2E36"), agua=hx("104650"), luz=CORAL, ondas=CIAN)
    luz = ease((t - tlu) / 0.5) if t >= tlu else 0
    if t < tfu - 0.15: z, cx, cy = lerp(0.9, 1.0, ease(lt / 0.6)), 540, 1110
    else: z, cx, cy = lerp(1.0, 1.55, ease((t - tfu + 0.15) / 0.3)), 690, 1180
    F.save(); camf(F, zoom=z, cx=cx, cy=cy)
    mapa(F, 540, 1190, 0.95, t, luz=luz, abre=ease(lt / 0.45))
    flecha(F, 360, 1500, 650, 1300, ease((t - tlu - 0.1) / 0.35), col=ORO)
    F.restore()
    flash(F, t, ini(5), d=0.25); flash(F, t, tlu, col=(1, 0.9, 0.6), d=0.2); flash(F, t, tfu - 0.15, col=(1, 0.55, 0.5), d=0.25)
    if t >= tfu - 0.1: chip(F, W / 2, CHIP_Y, "A LA FUERZA", 100, col=CORAL, k=back((t - tfu) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "UN LUGAR", 104, col=ORO, k=back((t - tlu) / 0.3))

def esc_G(F, t, lt, e):
    tla = tw(6, "Lago"); tgy = tw(6, "Gyarados"); tro = tw(6, "rojo")
    fondo_lago(F, t, top=hx("05060E"), mid=hx("1A0A14"), agua=hx("2A0E14"), hor=1000, luz=CORAL, ondas=CORAL)
    sube = ease((t - tgy + 0.1) / 0.8) if t >= tgy - 0.1 else 0
    F.save(); camf(F, zoom=lerp(1.0, 1.15, eio(lt / 3.0)) if t < tgy else lerp(1.3, 1.05, ease((t - tgy) / 0.6)), cx=540, cy=1200)
    serpiente(F, 650, 1170, 0.8, t, sube=sube)
    for i in range(3):
        rr_ = ((t * 0.8 + i / 3) % 1)
        F.c.set_source_rgba(*CORAL[:3], 0.6 * (1 - rr_) * (1 - sube)); F.c.set_line_width(6)
        F.c.save(); F.c.translate(600, 1150); F.c.scale(1, 0.3); F.c.arc(0, 0, 60 + 380 * rr_, 0, 6.3); F.c.restore(); F.c.stroke()
    agua_encima(F, 1000, t, a=0.4)
    F.restore()
    flash(F, t, tgy - 0.05, col=(1, 0.5, 0.45))
    if t >= tro - 0.1: chip(F, W / 2, CHIP_Y, "ROJO", 120, col=CORAL, k=back((t - tro) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "LAGO DE LA FURIA", 84, col=CIAN, k=back((t - tla) / 0.3))

def esc_H(F, t, lt, e):
    tsi = ini(7); tsu = tw(7, "suerte"); tto = tw(7, "todos")
    if t < tsu - 0.25:
        # toma 1: SIEMPRE, golpe de zoom sobre la sombra roja
        fondo_lago(F, t, top=hx("05060E"), mid=hx("1A0A14"), agua=hx("2A0E14"), hor=1000, luz=CORAL, ondas=CORAL)
        F.save(); camf(F, zoom=lerp(1.6, 1.25, ease(lt / 0.4)), cx=700, cy=1150)
        serpiente(F, 650, 1170, 0.8, t, sube=1.0)
        agua_encima(F, 1000, t, a=0.35)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SIEMPRE", 124, col=ORO, k=back((t - tsi) / 0.25))
    elif t < tto - 0.1:
        # toma 2: un dado que se tacha (no es suerte)
        fondo_rayos(F, t, hx("10061A"), hx("3A1050"), rayos=MAG, cy=1120)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease((t - tsu) / 0.4)), cx=540, cy=1120)
        dado(F, 540, 1110, 1.0, t, tache=ease((t - tsu - 0.15) / 0.4), rot=0.2 * math.sin(t * 2))
        F.restore()
        chip(F, W / 2, CHIP_Y, "NO ES SUERTE", 96, col=MAG, k=back((t - tsu) / 0.3))
    else:
        # toma 3: lago visto desde arriba con muchos jugadores, a todos les toca
        fondo_lago(F, t, top=hx("041016"), mid=hx("0C2E36"), agua=hx("104650"), luz=CORAL, ondas=CIAN)
        c = F.c
        F.save(); camf(F, zoom=lerp(0.85, 1.0, ease((t - tto) / 0.5)), cx=560, cy=1130)
        c.save(); c.translate(580, 1120); c.scale(300, 190); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source(lgrad(0, 930, 0, 1310, [(0, hx("3A8ED0")), (1, hx("16508E"))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
        serpiente(F, 560, 1120, 0.42, t, sube=1.0)
        jugadores(F, 580, 1120, 380, 260, 14, t, marca=ease((t - tto) / 0.9))
        F.restore()
        chip(F, W / 2, CHIP_Y, "PARA TODOS", 104, col=ORO, k=back((t - tto) / 0.3))

def esc_I(F, t, lt, e):
    tvi = tw(8, "viste"); tre = tw(8, "regalo")
    fondo_rayos(F, t, hx("1A0618"), hx("4E1240"), rayos=ORO, cy=1080)
    F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.4)) + (0.12 * ease((t - tre) / 0.3) if t >= tre else 0), cx=540, cy=1150)
    ab = ease((t - tre + 0.1) / 0.5) if t >= tre - 0.1 else 0
    regalo(F, 540, 1220, 0.95 * back(lt / 0.35), t, abre=ab)
    if ab > 0.2: serpiente(F, 540, 1000 - 40 * ab, 0.38, t, sube=ab)
    F.restore()
    if t >= tre - 0.1: chip(F, W / 2, CHIP_Y, "FUE REGALO", 104, col=ORO, k=back((t - tre) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "SI VISTE UNO ROJO", 80, col=CORAL, k=back((t - tvi) / 0.3))

def gesto_color(t):
    if t < ini(1) or ini(4) <= t < ini(5) or tw(6, "Gyarados") <= t < tw(7, "suerte") or ini(8) + 0.8 <= t < ini(9): return "wow"
    if ini(2) <= t < ini(3) or ini(5) <= t < tw(5, "lugar") + 0.4: return "duda"
    return "feliz"
usar_gestos(gesto_color)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I,
           "J": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("ding", 0.1, 0.12, 1568), ("ding", 1.35, 0.16, 1975)]
    ev += [("whoosh", tw(1, "Oro") - 0.2, 0.14), ("pop", tw(1, "Oro") + 0.2, 0.12, 700), ("pop", tw(1, "Plata") + 0.2, 0.12, 820),
           ("whoosh", tw(1, "cada") - 0.1, 0.16), ("pop", tw(1, "cada"), 0.1, 600), ("ding", tw(1, "versión") + 0.1, 0.16, 1975),
           ("pop", tw(2, "poco"), 0.1, 900), ("whoosh", tw(2, "años") - 0.1, 0.16), ("pop", tw(2, "años") + 0.1, 0.1, 600), ("pop", tw(2, "años") + 0.35, 0.1, 700), ("pop", tw(2, "años") + 0.6, 0.1, 800), ("buzz", tw(2, "ni"), 0.1),
           ("whoosh", ini(3), 0.14), ("ding", tw(3, "minuto"), 0.12, 1318), ("whoosh", tw(3, "seis") - 0.1, 0.16),
           ] + [("pop", tw(3, "seis") + 0.15 * i, 0.09, 600 + 80 * i) for i in range(6)] + [
           ("boom", ini(4), 0.2), ("buzz", tw(4, "raro"), 0.1),
           ("whoosh", ini(5), 0.14), ("ding", tw(5, "lugar") + 0.2, 0.14, 1568), ("boom", tw(5, "fuerza"), 0.18),
           ("whoosh", ini(6), 0.14), ("boom", tw(6, "Gyarados"), 0.32), ("ding", tw(6, "rojo"), 0.16, 1318),
           ("boom", ini(7), 0.22), ("whoosh", tw(7, "suerte") - 0.2, 0.16), ("buzz", tw(7, "suerte") + 0.3, 0.1), ("whoosh", tw(7, "todos") - 0.1, 0.14), ("ding", tw(7, "todos") + 0.3, 0.16, 1975),
           ("pop", tw(8, "viste"), 0.12, 800), ("boom", tw(8, "regalo"), 0.2), ("ding", tw(8, "regalo") + 0.1, 0.18, 1975),
           ("whoosh", ini(9), 0.16), ("ding", tw(9, "8"), 0.18, 1975)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
