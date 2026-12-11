"""Short Pixel Diario 2026-12-10 (noche) — Pokémon Rojo tiene un ataque al revés (Foco Energía).
Guion de la cola (shorts/cola/2026-12-10-2-pokemon-rojo-ataque-al-reves.md). Nada de Pokémon reales, Pokébola, menú
original, tipografía ni logo del juego: cartucho rojo sin marca, consola portátil genérica, menú y código genéricos,
criaturas inventadas con criatura() del motor.
Paleta "arena de batalla": violeta profundo + magenta + lima (+ blanco). Música "aventura".
Gancho: una flecha gigante que apunta hacia arriba gira de golpe hacia abajo sobre un cartucho rojo que entra con rebote.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en lima.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Pokémon Rojo tiene un ataque que hace justo lo contrario.", "Pokemon Rojo tiene un ataque que hace justo lo contrario.", 1.0),
 ("B", "Se llama Foco Energía, y promete más golpes críticos.", "Se llama Foco Energía, y promete más golpes críticos.", 1.06),
 ("C", "Un crítico pega mucho más fuerte. Así que lo usas antes del golpe grande.", "Un crítico pega mucho más fuerte. Así que lo usas antes del golpe grande.", 1.1),
 ("D", "Tu criatura brilla, se concentra… y nada.", "Tu criatura brilla, se concentra... y nada.", 1.04),
 ("E", "Pero no es mala suerte. En los juegos de Game Boy, el ataque baja tus críticos.", "Pero no es mala suerte. En los juegos de Gueim Boi, el ataque baja tus críticos.", 1.08),
 ("F", "Debía multiplicarlos por cuatro. Un error en el código los divide entre cuatro.", "Debía multiplicarlos por cuatro. Un error en el código los divide entre cuatro.", 1.06),
 ("G", "O sea: cada vez que lo usaste, le quitaste críticos a tu propio equipo.", "O sea: cada vez que lo usaste, le quitaste críticos a tu propio equipo.", 1.08),
 ("H", "Así que sí: Pokémon Rojo tiene un ataque que hace justo lo contrario.", "Así que sí: Pokemon Rojo tiene un ataque que hace justo lo contrario.", 1.0),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "por", "si", "o", "tu", "tus", "tiene", "hace", "pega", "baja", "debía", "divide", "quitaste", "más", "mucho", "justo", "propio", "usas", "antes"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".?…,:":
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and not _fin_frase(_ng[-1][-1][0]) and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    _ng = [g for g in _ng if g]
    _s["grp"] = _ng

# cortes a mano: cada grupo cierra en puntuación o en una idea completa
CORTES = [[3, 3, 4], [4, 5], [6, 4, 4], [2, 2, 3], [5, 6, 5], [4, 5, 4], [2, 5, 3, 4], [3, 3, 3, 4]]
for _s, _ct in zip(voz, CORTES):
    _fl = sum(_s["grp"], [])
    if sum(_ct) != len(_fl):
        print("CORTES no cuadra:", _s["texto"], len(_fl), [[p[0] for p in g] for g in _s["grp"]]); continue
    _ng, _i = [], 0
    for _n in _ct: _ng.append(_fl[_i:_i + _n]); _i += _n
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
    sc = min(1.0, 960 / max(1, tot + 68))
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(sc * (0.92 + 0.08 * k), sc * (0.92 + 0.08 * k)); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.05, 0.02, 0.09, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.68, 1, 0.3, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "POKÉMON: ATAQUE AL REVÉS"
GANCHO["resalta"] = ["REVÉS"]
GANCHO["col"] = hx("B6FF4A")

# ---------- paleta ----------
V1, V2, V3 = hx("0B0418"), hx("24093F"), hx("3A1460")
MAG, MAG2 = hx("FF3FC8"), hx("A3127E")
LIMA, LIMA2 = hx("B6FF4A"), hx("5FA81A")
ROJO, ROJO2 = hx("FF3B4E"), hx("A0121F")
AMA = hx("FFD23F")
CIAN = hx("3FE0FF")
BLANCO = hx("F7F3FF")
TINTA = hx("120A1E")
CHIP_Y = 420

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def fondo(F, t, top=V1, bot=V2, luz=MAG, gx=640, gy=1100, aro=True, vel=1.0):
    """arena de batalla: degradado, luz detrás y un aro de duelo en perspectiva en el piso que gira lento"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (0.62, bot), (1, top)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(gx, gy, 40, 760, [(0, (*luz[:3], 0.32)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    if aro:
        c.save(); c.translate(gx, 1290); c.scale(1, 0.28)
        for r, a in ((520, 0.22), (400, 0.14)):
            c.set_source_rgba(*luz[:3], a); c.set_line_width(14); c.arc(0, 0, r, 0, 6.3); c.stroke()
        for k in range(16):
            ang = k * math.pi / 8 + t * 0.6 * vel
            c.set_source_rgba(1, 1, 1, 0.10); c.set_line_width(8)
            c.move_to(400 * math.cos(ang), 400 * math.sin(ang)); c.line_to(520 * math.cos(ang), 520 * math.sin(ang)); c.stroke()
        c.restore()

def etiqueta(F, x, y, txt, col, k, size=58, fg=TINTA):
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    texto(c, txt, 0, 0, size, (*fg[:3], 1))
    c.restore()

# ---------- objetos genéricos ----------
def cartucho(F, x, y, s, rot=0.0, a=1.0):
    """cartucho rojo genérico, sin logo ni texto"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    F.g.save(); F.g.translate(x, y); F.g.scale(s, s); F.g.set_source_rgba(*ROJO[:3], 0.35 * a); F.g.arc(0, 0, 260, 0, 6.3); F.g.fill(); F.g.restore()
    c.move_to(-170, -210); c.line_to(130, -210); c.line_to(170, -170); c.line_to(170, 210); c.line_to(-170, 210); c.close_path()
    c.set_source(lgrad(-170, -210, 170, 210, [(0, (*hx("FF6A75")[:3], a)), (1, (*ROJO2[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(8); c.stroke()
    for i in range(5):
        c.set_source_rgba(0, 0, 0, 0.25 * a); c.rectangle(-140 + i * 22, -196, 10, 40); c.fill()
    rrect(c, -125, -120, 250, 210, 16); c.set_source(lgrad(0, -120, 0, 90, [(0, (0.98, 0.96, 1, a)), (1, (0.78, 0.74, 0.88, a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(5); c.stroke()
    # dibujo genérico en la etiqueta: rayo de energía en un círculo
    c.set_source_rgba(*MAG[:3], a); c.arc(0, -15, 70, 0, 6.3); c.fill()
    c.set_source_rgba(*AMA[:3], a); c.move_to(10, -75); c.line_to(-30, -5); c.line_to(0, -5); c.line_to(-15, 45); c.line_to(35, -30); c.line_to(5, -30); c.close_path(); c.fill()
    c.restore()

def flecha(F, x, y, largo, ang, col=LIMA, a=1.0, grosor=90):
    """flecha gigante; ang 0 = arriba, pi = abajo"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(ang)
    F.g.save(); F.g.translate(x, y); F.g.rotate(ang)
    def path(cc):
        cc.move_to(-grosor / 2, largo / 2); cc.line_to(-grosor / 2, -largo / 2 + grosor * 1.3); cc.line_to(-grosor * 1.2, -largo / 2 + grosor * 1.3)
        cc.line_to(0, -largo / 2); cc.line_to(grosor * 1.2, -largo / 2 + grosor * 1.3); cc.line_to(grosor / 2, -largo / 2 + grosor * 1.3); cc.line_to(grosor / 2, largo / 2); cc.close_path()
    path(F.g); F.g.set_source_rgba(*col[:3], 0.7 * a); F.g.fill()
    path(c); c.set_source(lgrad(-grosor, -largo / 2, grosor, largo / 2, [(0, (*mezcla(col, (1, 1, 1, 1), 0.4)[:3], a)), (1, (*mezcla(col, (0, 0, 0, 1), 0.35)[:3], a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore(); F.g.restore()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def menu_batalla(F, x, y, sel_k, t, a=1.0):
    """menú de batalla genérico: caja blanca con 4 opciones inventadas y un cursor"""
    c = F.c
    w, h = 720, 420
    rrect(c, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, 30); c.set_source_rgba(*MAG[:3], a); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 22); c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (0.99, 0.98, 1, a)), (1, (0.84, 0.8, 0.94, a))])); c.fill()
    ops = ["ATACAR", "FOCO ENERGÍA", "OBJETO", "HUIR"]
    for i, op in enumerate(ops):
        yy = y - h / 2 + 70 + i * 92
        sel = i == 1 and sel_k > 0
        if sel:
            rrect(c, x - w / 2 + 30, yy - 40, (w - 60) * min(1, sel_k), 80, 18); c.set_source_rgba(*LIMA[:3], a); c.fill()
        texto(c, op, x + 20, yy, 56, (*TINTA[:3], a))
    # cursor triangular que parpadea junto a la opción elegida
    if int(t * 4) % 2 == 0:
        yy = y - h / 2 + 70 + 92
        c.set_source_rgba(*TINTA[:3], a); c.move_to(x - w / 2 + 48, yy - 24); c.line_to(x - w / 2 + 84, yy); c.line_to(x - w / 2 + 48, yy + 24); c.close_path(); c.fill()

def estallido(F, x, y, r, k, col=AMA, txt=None, size=96, rot=0.0):
    """estrella de impacto genérica con texto"""
    if k <= 0: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(min(1.12, k), min(1.12, k))
    n = 12
    c.move_to(r, 0)
    for i in range(1, 2 * n):
        rr = r if i % 2 == 0 else r * 0.62
        a = i * math.pi / n
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source(rgrad(0, 0, 0, r, [(0, (1, 1, 0.9, 1)), (1, (*col[:3], 1))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    if txt: texto(c, txt, 0, 4, size, (*TINTA[:3], 1))
    c.restore()

def barra(F, x, y, w, h, v, col, etiq=None, a=1.0):
    """barra horizontal con su nivel v (0..1)"""
    c = F.c
    if etiq: texto(c, etiq, x, y - h / 2 - 40, 44, (1, 1, 1, a))
    rrect(c, x - w / 2 - 8, y - h / 2 - 8, w + 16, h + 16, h / 2 + 8); c.set_source_rgba(0, 0, 0, 0.8 * a); c.fill()
    if v > 0.01:
        rrect(c, x - w / 2, y - h / 2, w * v, h, h / 2); c.set_source(lgrad(0, y - h / 2, 0, y + h / 2, [(0, (*mezcla(col, (1, 1, 1, 1), 0.35)[:3], a)), (1, (*col[:3], a))])); c.fill()

def consola(F, x, y, s, t, a=1.0):
    """consola portátil genérica (gris, pantalla verdosa, cruceta y dos botones), sin marca"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -190, -300, 380, 600, 40); c.set_source(lgrad(-190, -300, 190, 300, [(0, (0.86, 0.86, 0.9, a)), (1, (0.55, 0.55, 0.62, a))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, a); c.set_line_width(8); c.stroke()
    rrect(c, -150, -260, 300, 250, 20); c.set_source_rgba(0.25, 0.26, 0.34, a); c.fill()
    rrect(c, -110, -230, 220, 190, 6); c.set_source_rgba(*hx("9BBC0F")[:3], a); c.fill()
    # en la pantalla, la barra de críticos bajando
    v = 0.5 + 0.5 * math.cos(t * 2.5)
    c.set_source_rgba(*hx("306230")[:3], a); c.rectangle(-80, -150, 160 * v, 30); c.fill()
    c.set_source_rgba(*hx("306230")[:3], a); c.set_line_width(4); c.rectangle(-80, -150, 160, 30); c.stroke()
    c.set_source_rgba(0.15, 0.15, 0.2, a)
    c.rectangle(-125, 70, 90, 30); c.fill(); c.rectangle(-95, 40, 30, 90); c.fill()
    c.set_source_rgba(*MAG[:3], a); c.arc(80, 100, 26, 0, 6.3); c.fill(); c.arc(130, 60, 26, 0, 6.3); c.fill()
    c.restore()

def codigo(F, x, y, w, h, t, a=1.0):
    """pantalla de código genérica: renglones de barras de colores, sin texto real"""
    c = F.c
    rrect(c, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 26); c.set_source_rgba(0.3, 0.3, 0.4, a); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 18); c.set_source_rgba(0.04, 0.03, 0.08, a); c.fill()
    rr = np.random.default_rng(3)
    cols = [MAG, CIAN, LIMA, AMA, BLANCO]
    for i in range(9):
        yy = y - h / 2 + 40 + i * (h - 60) / 9
        xx = x - w / 2 + 40 + (30 if i % 3 else 0)
        for j in range(int(rr.integers(2, 5))):
            ln = float(rr.uniform(50, 150))
            col = cols[int(rr.integers(0, 5))]
            c.set_source_rgba(*col[:3], 0.75 * a); rrect(c, xx, yy, ln, 18, 9); c.fill()
            xx += ln + 20
    # renglón que se resalta
    c.set_source_rgba(*ROJO[:3], (0.25 + 0.15 * math.sin(t * 8)) * a); c.rectangle(x - w / 2 + 10, y + 10, w - 20, 40); c.fill()

# ---------- escenas ----------
CX, CY = 640, 1080   # centro del objeto del gancho (fuera de y 300-820 y de la zona de la mascota)

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, luz=MAG, vel=2.0)
    if final:
        tg = tw(7, "contrario"); t0 = ini(7)
    else:
        tg = tw(0, "contrario"); t0 = 0.0
    z = lerp(1.0, 1.07, ease((t - t0) / 2.5))
    F.save(); camf(F, zoom=z, cx=CX, cy=CY)
    kc = 1.0 if final else back((t - t0) / 0.35) * 0.0 + 1.0
    # el cartucho se ve completo desde el cuadro 0 y se balancea
    cartucho(F, CX + 170, CY + 60, 0.95, rot=0.12 + 0.05 * math.sin(t * 3))
    # flecha: arriba, tiembla, y en "contrario" gira de golpe hacia abajo (rebote)
    gir = back((t - tg + 0.35) / 0.45) if t >= tg - 0.35 else 0.0
    ang = lerp(0.0, math.pi, min(1.08, gir)) + 0.06 * math.sin(t * 9) * (1 - min(1, gir))
    col = mezcla(LIMA, ROJO, min(1, max(0, gir)))
    flecha(F, CX - 150, CY, 520, ang, col=col)
    if gir > 0.9 and not final: chispa(F, CX - 150, CY + 230, min(1, (t - tg) / 0.6), col=ROJO, n=14)
    F.restore()
    if final:
        if t < tw(7, "Pokémon") - 0.1:
            chip(F, W / 2, CHIP_Y, "SIEMPRE AL REVÉS", 84, col=LIMA, k=back((t - t0) / 0.3))
        else:
            chip(F, W / 2, CHIP_Y, "×4 → ÷4", 100, col=ROJO, k=back((t - tw(7, "Pokémon") + 0.1) / 0.3))
        flash(F, t, t0, d=0.18)

def esc_B(F, t, lt, e):
    tcr = tw(1, "promete")
    fondo(F, t, top=hx("06061A"), bot=hx("1A1250"), luz=CIAN)
    if t < tcr - 0.1:
        # toma 1: menú de batalla genérico, la opción "FOCO ENERGÍA" se resalta
        k = back(lt / 0.4)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 1.5), cx=640, cy=1080)
        c = F.c; c.save(); c.translate(640, 1080); c.scale(min(1.08, k), min(1.08, k)); c.translate(-640, -1080)
        menu_batalla(F, 640, 1080, ease((t - tw(1, "Foco") + 0.05) / 0.3), t)
        c.restore()
        F.restore()
        chip(F, W / 2, CHIP_Y, "UN MOVIMIENTO", 86, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: zoom a la opción y estallido "CRÍTICO ×4"
        lt2 = t - tcr + 0.1
        zz = lerp(1.0, 1.7, ease(lt2 / 0.45))
        F.save(); camf(F, zoom=zz, cx=640, cy=lerp(1080, 1040, ease(lt2 / 0.45)))
        menu_batalla(F, 640, 1080, 1.0, t, a=0.55)
        F.restore()
        estallido(F, 640, 1120, 230, back((t - tw(1, "críticos") + 0.15) / 0.35), col=AMA, txt="×4", size=130, rot=-0.08)
        chip(F, W / 2, CHIP_Y, "PROMETE MÁS CRÍTICOS", 72, col=AMA, k=back(lt2 / 0.3))

def esc_C(F, t, lt, e):
    tas = tw(2, "Así")
    if t < tas - 0.1:
        # toma 1: una criatura inventada da un golpe y sale un crítico enorme
        fondo(F, t, top=hx("1A0610"), bot=hx("4A0A30"), luz=AMA)
        tf = tw(2, "fuerte")
        criatura(F, 470, 1270, tam=400, col="naranja", forma="bola", cara="feliz" if t < tf else "sorpresa", t=t, orejas=True, k=back(lt / 0.4))
        estallido(F, 800, 1000, 200 if t < tf else 260, back((lt - 0.3) / 0.35), col=AMA if t < tf else ROJO, txt="¡CRÍTICO!", size=56, rot=0.1)
        chip(F, W / 2, CHIP_Y, "GOLPE CRÍTICO", 90, col=AMA, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: el plan en dos pasos
        fondo(F, t, top=hx("06120A"), bot=hx("14381A"), luz=LIMA)
        lt2 = t - tas + 0.1
        c = F.c
        for i, (txt, col, tk) in enumerate((("1. FOCO ENERGÍA", LIMA, 0.0), ("2. GOLPE GRANDE", MAG, tw(2, "golpe") - tas))):
            k = back((lt2 - max(0, tk)) / 0.35)
            etiqueta(F, 640, 960 + i * 230, txt, col, k, size=74)
        if lt2 > 0.3:
            p = ease((t - tw(2, "golpe") + 0.1) / 0.3)
            c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(640, 1035); c.line_to(640, 1035 + 80 * p); c.stroke()
            if p > 0.9: c.move_to(610, 1090); c.line_to(640, 1120); c.line_to(670, 1090); c.stroke()
        chip(F, W / 2, CHIP_Y, "EL PLAN", 100, col=LIMA, k=back(lt2 / 0.3))

def esc_D(F, t, lt, e):
    tna = tw(3, "nada")
    if t < tna - 0.1:
        # toma 1: la criatura se concentra y su aura crece
        fondo(F, t, top=hx("0A0420"), bot=hx("2A0A50"), luz=LIMA, vel=2.5)
        au = min(1, lt / 1.6)
        criatura(F, 640, 1300, tam=480, col="turquesa", forma="gota", cara="concentrado" if t > tw(3, "concentra") - 0.1 else "feliz",
                 t=t, aura=au, salto=0.15 * au * abs(math.sin(t * 6)), k=back(lt / 0.4), semilla=2)
        destellos(F, 640, 1080, t, n=12, rad=330, k=au, col=LIMA)
        chip(F, W / 2, CHIP_Y, "CARGANDO…", 96, col=LIMA, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: se apaga todo: fondo gris, nube de "pff" y cara confundida
        fondo(F, t, top=hx("101014"), bot=hx("2A2A34"), luz=(0.6, 0.6, 0.7, 1), vel=0.2)
        lt2 = t - tna + 0.1
        criatura(F, 640, 1300, tam=480, col="turquesa", forma="gota", cara="confundido", t=t, aura=max(0, 0.6 - lt2 * 2), semilla=2)
        k = back(lt2 / 0.35)
        if k > 0:
            c = F.c; c.save(); c.translate(860, 980 - 40 * lt2); c.scale(min(1.1, k), min(1.1, k))
            for (dx, dy, r) in ((-50, 10, 60), (20, -20, 75), (80, 15, 55), (10, 40, 60)):
                c.set_source_rgba(0.8, 0.8, 0.86, max(0, 0.95 - lt2 * 0.3)); c.arc(dx, dy, r, 0, 6.3); c.fill()
            texto(c, "pff", 15, 10, 70, (*TINTA[:3], 1))
            c.restore()
        chip(F, W / 2, CHIP_Y, "NI UN CRÍTICO", 92, col=(0.8, 0.8, 0.86, 1), k=back(lt2 / 0.3))

def esc_E(F, t, lt, e):
    tgb = tw(4, "juegos"); tba = tw(4, "baja")
    if t < tgb - 0.1:
        # toma 1: un dado que se cae y se tacha: no es suerte
        fondo(F, t, top=hx("060A14"), bot=hx("162048"), luz=CIAN)
        c = F.c
        k = back(lt / 0.4)
        c.save(); c.translate(640, 1080); c.rotate(0.3 * math.sin(t * 2) + (1 - min(1, k)) * 2); c.scale(min(1.1, k), min(1.1, k))
        rrect(c, -170, -170, 340, 340, 50); c.set_source(lgrad(-170, -170, 170, 170, [(0, (1, 1, 1, 1)), (1, (0.75, 0.75, 0.88, 1))])); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
        for (dx, dy) in ((-90, -90), (90, -90), (0, 0), (-90, 90), (90, 90)):
            c.set_source_rgba(*TINTA[:3], 1); c.arc(dx, dy, 30, 0, 6.3); c.fill()
        c.restore()
        p = ease((t - tw(4, "mala") + 0.05) / 0.3)
        if p > 0:
            c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(420, 860); c.line_to(lerp(420, 860, p), lerp(860, 1300, p)); c.stroke()
        chip(F, W / 2, CHIP_Y, "NO ES TU SUERTE", 84, col=CIAN, k=back((lt - 0.1) / 0.3))
    elif t < tba - 0.1:
        # toma 2: consola portátil genérica
        fondo(F, t, top=hx("0C0A14"), bot=hx("2E2440"), luz=LIMA)
        lt2 = t - tgb + 0.1
        consola(F, 640, 1080, min(1.05, back(lt2 / 0.4)) * 0.85, t)
        chip(F, W / 2, CHIP_Y, "ROJO, AZUL Y AMARILLO", 66, col=LIMA, k=back(lt2 / 0.3))
    else:
        # toma 3: el cambio más fuerte: fondo rojo, la barra de CRÍTICOS baja en vez de subir
        fondo(F, t, top=hx("3A0008"), bot=hx("B0101E"), luz=(1, 0.8, 0.3, 1), aro=False)
        lt3 = t - tba + 0.1
        v = lerp(0.5, 0.125, ease((lt3 - 0.2) / 0.7))
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt3 / 0.4)), cx=640, cy=1080, rot=0.01 * math.sin(t * 30) * max(0, 1 - lt3))
        barra(F, 640, 1080, 640, 90, v, AMA, etiq="CRÍTICOS")
        flecha(F, 640, 1260, 200, math.pi, col=AMA, grosor=50)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "BAJAN, NO SUBEN", BLANCO, back(lt3 / 0.3), size=80)

def esc_F(F, t, lt, e):
    ter = tw(5, "error")
    fondo(F, t, top=hx("04040C"), bot=hx("141030"), luz=MAG if t < ter - 0.1 else ROJO, aro=False)
    c = F.c
    if t < ter - 0.1:
        # toma 1: pantalla de código y un ×4 gigante, como estaba planeado
        k = back(lt / 0.4)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, lt / 2), cx=640, cy=1080)
        c.save(); c.translate(640, 1080); c.scale(min(1.08, k), min(1.08, k)); c.translate(-640, -1080)
        codigo(F, 640, 1080, 760, 480, t)
        c.restore()
        F.restore()
        estallido(F, 640, 1090, 180, back((t - tw(5, "multiplicarlos")) / 0.35), col=LIMA, txt="×4", size=120)
        chip(F, W / 2, CHIP_Y, "EL PLAN ORIGINAL", 80, col=LIMA, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: el ×4 se voltea y queda ÷4 en rojo
        lt2 = t - ter + 0.1
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt2 / 0.4)), cx=640, cy=1080)
        codigo(F, 640, 1080, 760, 480, t, a=0.6)
        F.restore()
        fl = ease((t - tw(5, "divide") + 0.1) / 0.35)
        sx = abs(math.cos(fl * math.pi))
        col, txt = (LIMA, "×4") if fl < 0.5 else (ROJO, "÷4")
        c.save(); c.translate(640, 1090); c.scale(max(0.03, sx), 1); c.translate(-640, -1090)
        estallido(F, 640, 1090, 200, 1.0, col=col, txt=txt, size=130)
        c.restore()
        if fl >= 1: chispa(F, 640, 1090, min(1, (t - tw(5, "divide") - 0.25) / 0.6), col=ROJO, n=16)
        chip(F, W / 2, CHIP_Y, "UNA INSTRUCCIÓN AL REVÉS", 62, col=ROJO, k=back(lt2 / 0.3))

def esc_G(F, t, lt, e):
    teq = tw(6, "quitaste")
    fondo(F, t, top=hx("0A0418"), bot=hx("2A0E48"), luz=MAG)
    cols = ["coral", "cielo", "lima"]
    formas = ["bola", "frijol", "nube"]
    if t < teq - 0.1:
        # toma 1: tu equipo de tres criaturas inventadas, cada una con su barra de críticos
        for i in range(3):
            x = 350 + i * 260
            k = back((lt - 0.12 * i) / 0.4)
            criatura(F, x, 1230, tam=230, col=cols[i], forma=formas[i], cara="feliz", t=t, k=k, semilla=i)
            barra(F, x, 1310, 190, 30, 0.5, AMA, a=min(1, max(0, k)))
        chip(F, W / 2, CHIP_Y, "CADA BATALLA", 90, col=MAG, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: las barras bajan una por una y las caras se ponen tristes
        lt2 = t - teq + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.12, ease(lt2 / 1.5)), cx=640, cy=1180)
        for i in range(3):
            x = 350 + i * 260
            q = ease((lt2 - 0.25 * i) / 0.4)
            criatura(F, x, 1230, tam=230, col=cols[i], forma=formas[i], cara="triste" if q > 0.5 else "sorpresa", t=t, semilla=i)
            barra(F, x, 1310, 190, 30, lerp(0.5, 0.125, q), ROJO)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "TU PROPIO EQUIPO", ROJO, back(lt2 / 0.3), size=80, fg=BLANCO)

def gesto_foco(t):
    if t < ini(1) or tw(3, "nada") <= t < ini(4) or tw(5, "error") <= t < ini(6): return "wow"
    if ini(4) <= t < tw(4, "baja") or tw(6, "quitaste") <= t < ini(7): return "duda"
    return "feliz"
usar_gestos(gesto_foco)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def _fondo_lleno_ok(fn, on=True):
    def f(F, t, lt, e):
        motor.FONDO_LLENO["on"] = on
        fn(F, t, lt, e)
    return f
ESCENAS = {k: _fondo_lleno_ok(v, True) for k, v in ESCENAS.items()}

# golpe de luz corto en cada toma nueva (se suma a la toma nueva, no la reemplaza)
CORTES_T = [ini(1), tw(1, "promete") - 0.1, ini(2), tw(2, "Así") - 0.1, ini(3), tw(3, "nada") - 0.1, ini(4), tw(4, "juegos") - 0.1,
            tw(4, "baja") - 0.1, ini(5), tw(5, "error") - 0.1, ini(6), tw(6, "quitaste") - 0.1]
def _con_golpe(fn):
    def f(F, t, lt, e):
        fn(F, t, lt, e)
        for t0 in CORTES_T: flash(F, t, t0, col=(1, 0.93, 0.98), d=0.14)
    return f
ESCENAS = {k: _con_golpe(v) for k, v in ESCENAS.items()}

def sfx():
    ev = [("boom", 0.02, 0.16), ("whoosh", tw(0, "contrario") - 0.3, 0.16), ("boom", tw(0, "contrario"), 0.14)]
    ev += [("whoosh", ini(1), 0.14), ("ding", tw(1, "Foco"), 0.12, 1175), ("whoosh", tw(1, "promete") - 0.1, 0.14), ("boom", tw(1, "críticos"), 0.12),
           ("whoosh", ini(2), 0.12), ("boom", tw(2, "fuerte"), 0.14), ("whoosh", tw(2, "Así") - 0.1, 0.12), ("pop", tw(2, "golpe"), 0.12, 800),
           ("whoosh", ini(3), 0.12)] + [("pop", ini(3) + 0.15 * n, 0.04, 900 + 60 * n) for n in range(int((tw(3, "nada") - ini(3)) / 0.15))] + [
           ("buzz", tw(3, "nada"), 0.14),
           ("whoosh", ini(4), 0.12), ("pop", tw(4, "mala"), 0.14, 500), ("whoosh", tw(4, "juegos") - 0.1, 0.12), ("ding", tw(4, "Game"), 0.12, 988),
           ("boom", tw(4, "baja"), 0.16),
           ("whoosh", ini(5), 0.12), ("ding", tw(5, "multiplicarlos"), 0.14, 1318), ("buzz", tw(5, "error"), 0.12), ("boom", tw(5, "divide"), 0.14),
           ("whoosh", ini(6), 0.12), ("pop", tw(6, "quitaste"), 0.12, 600), ("pop", tw(6, "quitaste") + 0.25, 0.12, 500), ("pop", tw(6, "quitaste") + 0.5, 0.12, 400),
           ("boom", ini(7), 0.14), ("whoosh", tw(7, "contrario") - 0.3, 0.14), ("ding", voz[7]["fin"] - 0.4, 0.18, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
