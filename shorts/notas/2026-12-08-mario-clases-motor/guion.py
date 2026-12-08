"""Short Pixel Diario 2026-12-08 (mañana) — Super Mario Bros. te da clases sin avisar.
Guion de la cola (shorts/cola/2026-12-08-1-mario-te-da-clases.md). Nada de Mario, Goomba, el hongo real, el bloque "?"
original, los tubos verdes ni logos: cubito amarillo inventado, bichito morado con cejas, hongo morado con puntos
amarillos y sin cara, bloques de ladrillo rosa, bloque cian con estrella, tubos cian y un pizarrón genérico.
Paleta "clase de noche": azul marino + amarillo + rosa coral + cian. Música "retro". Gancho: pizarrón que cae con rebote.
Subtítulos propios: 3-6 palabras, 76 px, en y 780 sobre caja oscura, palabra actual en cian.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Super Mario Bros. te da una clase y nunca lo notaste.", "Súper Mario Bros te da una clase y nunca lo notaste.", 1.02),
 ("B", "Es 1985, y casi ningún juego trae tutorial.", "Es mil novecientos ochenta y cinco, y casi ningún juego trae tutorial.", 1.08),
 ("C", "Así que el primer nivel, el 1-1, lo armaron para enseñarte solo.", "Así que el primer nivel, el uno uno, lo armaron para enseñarte solo.", 1.08),
 ("D", "El primer enemigo es lento y viene directo hacia ti.", "El primer enemigo es lento y viene directo hacia ti.", 1.06),
 ("E", "Pero lo raro viene después: de un bloque sale un hongo…", "Pero lo raro viene después: de un bloque sale un hongo...", 1.06),
 ("F", "y casi todos intentan esquivarlo.", "y casi todos intentan esquivarlo.", 1.06),
 ("G", "Creen que es otro enemigo.", "Creen que es otro enemigo.", 1.04),
 ("H", "Pero hay bloques justo encima.", "Pero hay bloques justo encima.", 1.02),
 ("I", "Saltas, chocas con el techo, caes sobre el hongo… y creces.", "Saltas, chocas con el techo, caes sobre el hongo... y creces.", 1.04),
 ("J", "Esos bloques están ahí para enseñarte.", "Esos bloques están ahí para enseñarte.", 1.04),
 ("K", "Porque Super Mario Bros. te da una clase y nunca lo notaste.", "Porque Súper Mario Bros te da una clase y nunca lo notaste.", 1.02),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 780, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "ese", "se", "le", "lo", "no", "te", "es"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:," and not re.fullmatch(r"Bros\.", w)
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if (_p[0][-1] in ".?…" and _fin_frase(_p[0])) or _p[0][-1] in ",:":
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and not _fin_frase(_ng[-1][-1][0]) and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):   # nada de terminar un grupo en "de", "y", "la"…
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and not _fin_frase(_ng[i][-1][0]):
            _ng[i + 1].insert(0, _ng[i].pop())
    for i in range(1, len(_ng)):    # "Super Mario Bros." nunca se parte
        while _ng[i] and _ng[i][0][0].startswith("Bros") and len(_ng[i]) > 0:
            _ng[i - 1].append(_ng[i].pop(0))
            while _ng[i] and len(_ng[i - 1]) > 3 and _lw(_ng[i - 1]) in ("te", "da"): _ng[i].insert(0, _ng[i - 1].pop())
    _ng = [g for g in _ng if g]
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.03, 0.1, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.28, 0.9, 1, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MARIO TE DA CLASES"
GANCHO["resalta"] = ["CLASES"]
GANCHO["col"] = hx("FFD23F")

# ---------- paleta ----------
N1, N2, N3 = hx("070B24"), hx("14206A"), hx("1E3392")
AMA, AMA2 = hx("FFD23F"), hx("D99A0B")
ROSA, ROSA2 = hx("FF6B7D"), hx("B8304A")
CIAN, CIAN2 = hx("3FE6FF"), hx("1488B0")
MORA, MORA2 = hx("A65CFF"), hx("5A23B0")
CREMA = hx("FFF2D6")
TINTA = hx("161A33")
ROJO = hx("FF3B4E")
CHIP_Y = 410
GY = 1440            # línea del suelo
BS = 120             # tamaño de un bloque

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def flash(F, t, t0, col=(1, 0.97, 0.88), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.85 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

# ---------- fondos ----------
def fondo_nivel(F, t, top=N1, mid=N2, suelo=ROSA2, scroll=0.0, gy=GY, estrellas=True):
    """cielo de noche con estrellas, colinas redondas lejanas (paralaje) y suelo de baldosas que avanza"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, gy, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, gy + 900); c.fill()
    if estrellas:
        rr = np.random.default_rng(11)
        for i in range(70):
            x = (rr.uniform(-100, W + 100) - scroll * 0.1) % (W + 200) - 100; y = rr.uniform(0, gy - 300)
            c.set_source_rgba(1, 1, 1, 0.25 + 0.25 * math.sin(t * 3 + i)); c.arc(x, y, 2 + i % 3, 0, 6.3); c.fill()
    for capa, (yb, r, col, vel) in enumerate(((gy - 40, 260, mezcla(mid, CIAN, 0.18), 0.25), (gy + 10, 190, mezcla(mid, (0, 0, 0, 1), 0.35), 0.5))):
        c.set_source_rgba(*col[:3], 1)
        for i in range(-1, 6):
            x = (i * 420 - scroll * vel) % (W + 840) - 420
            c.arc(x, yb, r, math.pi, 2 * math.pi); c.fill()
    c.set_source(lgrad(0, gy, 0, H, [(0, suelo), (1, mezcla(suelo, (0, 0, 0, 1), 0.6))])); c.rectangle(-900, gy, W + 1800, H - gy + 900); c.fill()
    c.set_source_rgba(0, 0, 0, 0.45); c.set_line_width(5)
    off = scroll % BS
    for x in range(-BS * 2, W + BS * 2, BS):
        c.move_to(x - off, gy); c.line_to(x - off, gy + BS); c.stroke()
    c.move_to(-900, gy + BS); c.line_to(W + 900, gy + BS); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(-900, gy, W + 1800, 8); c.fill()

def fondo_rayos(F, t, col1, col2, rayos=AMA, cy=1100):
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

def fondo_cuadricula(F, t, top=hx("06102A"), bot=hx("0E2A5A"), col=CIAN):
    """papel de plano: cuadrícula que se desliza (para el plano del nivel)"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, top), (1, bot)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_line_width(2); off = (t * 40) % 60
    for x in range(-900, W + 900, 60):
        c.set_source_rgba(*col[:3], 0.12 if (x // 60) % 5 else 0.25); c.move_to(x - off, -900); c.line_to(x - off, H + 900); c.stroke()
    for y in range(-900, H + 900, 60):
        c.set_source_rgba(*col[:3], 0.12 if (y // 60) % 5 else 0.25); c.move_to(-900, y); c.line_to(W + 900, y); c.stroke()

# ---------- objetos (todos genéricos e inventados) ----------
def ladrillo(c, x, y, s=1.0, col=ROSA, col2=ROSA2, brillo=0.0, a=1.0):
    """bloque de ladrillo genérico (centro x,y)"""
    if a <= 0.01 or s <= 0.01: return
    b = BS * s
    c.save(); c.translate(x, y)
    c.push_group()
    c.set_source(lgrad(0, -b / 2, 0, b / 2, [(0, mezcla(col, (1, 1, 1, 1), 0.25 + 0.4 * brillo)), (1, col2)])); c.rectangle(-b / 2, -b / 2, b, b); c.fill()
    c.set_source_rgba(0, 0, 0, 0.55); c.set_line_width(4 * s)
    for k in (1, 2, 3): c.move_to(-b / 2, -b / 2 + k * b / 4); c.line_to(b / 2, -b / 2 + k * b / 4); c.stroke()
    for fila in range(4):
        for xx in ((0,) if fila % 2 else (-b / 4, b / 4)):
            c.move_to(xx, -b / 2 + fila * b / 4); c.line_to(xx, -b / 2 + (fila + 1) * b / 4); c.stroke()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6 * s); c.rectangle(-b / 2, -b / 2, b, b); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35 + 0.4 * brillo); c.rectangle(-b / 2 + 6 * s, -b / 2 + 6 * s, b - 12 * s, 7 * s); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def bloque_estrella(F, x, y, s=1.0, t=0.0, golpe=0.0, vacio=False):
    """bloque cian con una estrella blanca (genérico); `golpe` 0-1 lo hace saltar"""
    c = F.c; b = BS * s
    y = y - 30 * s * math.sin(math.pi * max(0, min(1, golpe)))
    if not vacio:
        F.g.set_source_rgba(*CIAN[:3], 0.18 + 0.08 * math.sin(t * 5)); F.g.arc(x, y, b * 0.95, 0, 6.3); F.g.fill()
    c.save(); c.translate(x, y)
    col, col2 = (CIAN, CIAN2) if not vacio else (hx("6A7294"), hx("3A4060"))
    c.set_source(lgrad(0, -b / 2, 0, b / 2, [(0, mezcla(col, (1, 1, 1, 1), 0.35)), (1, col2)])); rrect(c, -b / 2, -b / 2, b, b, 10 * s); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6 * s); c.stroke()
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        c.set_source_rgba(0, 0, 0, 0.5); c.arc(dx * b * 0.36, dy * b * 0.36, 5 * s, 0, 6.3); c.fill()
    if not vacio:
        c.save(); c.rotate(0.15 * math.sin(t * 3)); c.set_source_rgba(1, 1, 1, 1)
        for i in range(10):
            an = -math.pi / 2 + i * math.pi / 5; r = (b * 0.3 if i % 2 == 0 else b * 0.13)
            (c.move_to if i == 0 else c.line_to)(math.cos(an) * r, math.sin(an) * r)
        c.close_path(); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 0.6); c.set_line_width(3 * s); c.stroke(); c.restore()
    c.restore()

def tubo(F, x, base, h, s=1.0):
    """tubo cian genérico"""
    c = F.c; w = 150 * s
    c.set_source(lgrad(x - w / 2, 0, x + w / 2, 0, [(0, CIAN2), (0.35, mezcla(CIAN, (1, 1, 1, 1), 0.3)), (1, CIAN2)]))
    c.rectangle(x - w / 2 + 10 * s, base - h + 50 * s, w - 20 * s, h - 50 * s); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6 * s); c.stroke()
    c.set_source(lgrad(x - w / 2, 0, x + w / 2, 0, [(0, CIAN2), (0.35, mezcla(CIAN, (1, 1, 1, 1), 0.4)), (1, CIAN2)]))
    rrect(c, x - w / 2 - 8 * s, base - h, w + 16 * s, 60 * s, 8 * s); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.stroke()

def hongo(F, x, y, s=1.0, t=0.0, a=1.0, glow=0.0):
    """hongo inventado: sombrero morado con puntos amarillos, tallo crema, sin cara (x,y = base)"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    if glow > 0:
        F.g.set_source(rgrad(x, y - 60 * s, 10, 160 * s, [(0, (*AMA[:3], 0.6 * glow)), (1, (*AMA[:3], 0))])); F.g.arc(x, y - 60 * s, 160 * s, 0, 6.3); F.g.fill()
    sombra(F, x, y + 4, 70 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(-40, 0, 40, 0, [(0, hx("E8D6B0")), (0.5, CREMA), (1, hx("D8C090"))])); rrect(c, -38, -70, 76, 70, 18); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.move_to(-82, -62); c.curve_to(-86, -150, 86, -150, 82, -62); c.close_path()
    c.set_source(lgrad(0, -140, 0, -60, [(0, mezcla(MORA, (1, 1, 1, 1), 0.3)), (1, MORA2)])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    for dx, dy, r in ((-40, -95, 14), (10, -118, 12), (48, -88, 11), (-8, -78, 8)):
        c.set_source_rgba(*AMA[:3], 1); c.arc(dx, dy, r, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); c.save(); c.translate(-30, -122); c.scale(22, 9); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def bicho(F, x, y, s=1.0, t=0.0, a=1.0, paso=True):
    """bichito redondo morado-azul con cejas enojadas (inventado); x,y = pies"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    sombra(F, x, y + 4, 80 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    ph = math.sin(t * 7) if paso else 0
    for d in (-1, 1):
        c.set_source_rgba(*TINTA[:3], 1); c.save(); c.translate(d * 30 + 8 * ph * d, -10 - 6 * max(0, ph * d)); c.scale(30, 16); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source(lgrad(0, -150, 0, -10, [(0, hx("6FA0FF")), (1, hx("2A3FB8"))])); c.save(); c.translate(0, -78); c.scale(78, 70); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    for d in (-1, 1):
        c.set_source_rgba(1, 1, 1, 1); c.save(); c.translate(d * 26, -88); c.scale(17, 22); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(d * 26 - 6, -84, 9, 0, 6.3); c.fill()
        c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(d * 48, -122); c.line_to(d * 10, -108); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); c.save(); c.translate(-30, -125); c.scale(22, 10); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.restore()

def cubito(F, x, y, s=1.0, t=0.0, a=1.0, cara="feliz", salto=False):
    """jugador inventado: cubito amarillo con ojos y patitas (x,y = pies)"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    if not salto: sombra(F, x, y + 4, 70 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    for d in (-1, 1):
        c.set_source_rgba(*TINTA[:3], 1); rrect(c, d * 26 - 16, -24, 32, 26, 10); c.fill()
    c.set_source(lgrad(0, -150, 0, -20, [(0, mezcla(AMA, (1, 1, 1, 1), 0.35)), (1, AMA2)])); rrect(c, -60, -150, 120, 128, 28); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    for d in (-1, 1):
        c.set_source_rgba(1, 1, 1, 1); c.save(); c.translate(d * 24, -100); c.scale(15, 20 if cara != "wow" else 24); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(d * 24 + 3, -96, 8, 0, 6.3); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if cara == "wow": c.arc(0, -55, 11, 0, 6.3); c.fill()
    elif cara == "miedo": c.move_to(-16, -52); c.curve_to(-6, -62, 6, -62, 16, -52); c.stroke()
    else: c.arc(0, -66, 16, 0.3, math.pi - 0.3); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.45); rrect(c, -46, -140, 60, 12, 6); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def pizarron(F, x, y, s, t, contenido=None, a=1.0, rot=0.0):
    """pizarrón genérico: marco naranja, tablero azul oscuro, gis blanco"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    sombra(F, x, y + 270 * s, 330 * s, 0.5)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -230, 0, 230, [(0, hx("FFB25A")), (1, hx("C2620F"))])); rrect(c, -340, -230, 680, 460, 26); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source(lgrad(0, -200, 0, 200, [(0, hx("1F3A5E")), (1, hx("102238"))])); rrect(c, -306, -196, 612, 392, 14); c.fill()
    c.set_source_rgba(1, 1, 1, 0.07)
    for i in range(5): c.save(); c.translate(-200 + i * 110, -60 + (i % 2) * 90); c.scale(90, 30); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    for d in (-1, 1):   # patas
        c.set_source_rgba(*hx("C2620F")[:3], 1); c.save(); c.translate(d * 250, 230); c.rotate(d * 0.12); rrect(c, -14, 0, 28, 70, 8); c.fill(); c.restore()
    c.set_source_rgba(1, 1, 1, 0.9); rrect(c, 120, 196, 90, 18, 6); c.fill()   # gis
    if contenido: contenido(c, t)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def gis(c, s, x, y, size, a=1.0, col=(1, 1, 1)):
    texto(c, s, x, y, size, (*col, 0.92 * a))

def manual(F, x, y, s, t, candado=1.0, tache=0.0):
    """manual cerrado con candado y una tache roja"""
    c = F.c
    sombra(F, x, y + 260 * s, 260 * s)
    c.save(); c.translate(x, y); c.rotate(-0.05 + 0.02 * math.sin(t * 2)); c.scale(s, s)
    c.set_source_rgba(*CREMA[:3], 1); rrect(c, -190, -238, 400, 490, 18); c.fill()
    c.set_source(lgrad(0, -250, 0, 250, [(0, mezcla(CIAN2, (1, 1, 1, 1), 0.25)), (1, hx("0C4A6A"))])); rrect(c, -210, -250, 400, 500, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -210, -250, 46, 500, 18); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9); rrect(c, -120, -170, 260, 70, 12); c.fill()
    texto(c, "MANUAL", 10, -135, 50, (*TINTA[:3], 1))
    if candado > 0:
        k = min(1, candado)
        c.save(); c.translate(0, 70 - (1 - k) * 200); c.scale(k, k)
        c.set_line_width(22); c.set_source_rgba(*hx("C8CEDC")[:3], 1); c.arc(0, -40, 55, math.pi, 2 * math.pi); c.stroke()
        c.set_source(lgrad(0, -40, 0, 80, [(0, hx("FFE27A")), (1, AMA2)])); rrect(c, -85, -40, 170, 130, 18); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
        c.arc(0, 15, 16, 0, 6.3); c.fill(); c.rectangle(-6, 15, 12, 40); c.fill()
        c.restore()
    c.restore()
    if tache > 0:
        k = ease(tache); c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(46); c.set_source_rgba(*ROJO[:3], 1)
        L = 300 * s
        c.move_to(x - L, y - L); c.line_to(x - L + 2 * L * min(1, k * 2), y - L + 2 * L * min(1, k * 2)); c.stroke()
        if k > 0.5:
            kk = (k - 0.5) * 2; c.move_to(x + L, y - L); c.line_to(x + L - 2 * L * kk, y - L + 2 * L * kk); c.stroke()
        c.restore()

def sello(F, x, y, s, txt, col=ROJO, rot=-0.2, a=1.0, size=150):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    font(c, size); w = c.text_extents(txt).x_advance + 90
    c.set_source_rgba(0.03, 0.03, 0.1, 0.8 * a); rrect(c, -w / 2, -size * 0.8, w, size * 1.6, 26); c.fill()
    c.set_source_rgba(*col[:3], a); c.set_line_width(14); rrect(c, -w / 2, -size * 0.8, w, size * 1.6, 26); c.stroke()
    texto(c, txt, 0, 0, size, (*col[:3], a))
    c.restore()
    F.g.set_source_rgba(*col[:3], 0.2 * a); F.g.arc(x, y, 300 * s, 0, 6.3); F.g.fill()

def etiqueta(F, x, y, txt, col, k, size=64):
    """etiqueta con flecha hacia abajo (para el plano del nivel)"""
    if k <= 0: return
    c = F.c; kk = min(1.15, k)
    c.save(); c.translate(x, y); c.scale(kk, kk)
    font(c, size); w = c.text_extents(txt).x_advance + 60
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -size * 0.75, w, size * 1.5, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.set_source_rgba(*col[:3], 1); c.move_to(-26, size * 0.75 - 2); c.line_to(26, size * 0.75 - 2); c.line_to(0, size * 0.75 + 40); c.close_path(); c.fill()
    texto(c, txt, 0, 0, size, (*TINTA[:3], 1))
    c.restore()

def exclam(F, x, y, s, t, col=ROJO, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y + 10 * math.sin(t * 8)); c.rotate(0.12 * math.sin(t * 5)); c.scale(s, s)
    F.g.set_source_rgba(*col[:3], 0.25 * a); F.g.arc(x, y, 120 * s, 0, 6.3); F.g.fill()
    texto(c, "!", 0, 0, 220, (*col[:3], a))
    c.restore()

def estrellitas(F, x, y, t, k, n=7, col=AMA):
    if k <= 0 or k >= 1: return
    c = F.c
    for i in range(n):
        an = i * 2 * math.pi / n + 0.3; r = 40 + 170 * ease(k)
        px, py = x + math.cos(an) * r, y + math.sin(an) * r * 0.7
        c.save(); c.translate(px, py); c.rotate(k * 5); c.set_source_rgba(*col[:3], 1 - k)
        for j in range(10):
            a2 = -math.pi / 2 + j * math.pi / 5; rr = 26 if j % 2 == 0 else 11
            (c.move_to if j == 0 else c.line_to)(math.cos(a2) * rr, math.sin(a2) * rr)
        c.close_path(); c.fill(); c.restore()

def fila_ladrillos(F, x0, y, n, t, brillo=0.0, hueco=None, estrella_t=None, golpe=0.0):
    """fila de bloques; `hueco` = índice del bloque estrella"""
    for i in range(n):
        x = x0 + i * BS
        if hueco is not None and i == hueco:
            bloque_estrella(F, x, y, 1.0, t, golpe=golpe)
        else:
            ladrillo(F.c, x, y, 1.0, brillo=brillo * (0.6 + 0.4 * math.sin(t * 8 + i)))

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: pizarrón que cae con rebote sobre un nivel genérico, cubito y bichito moviéndose
    t0 = ini(10) if final else 0.0
    fondo_nivel(F, t, scroll=t * 90)
    zA = lerp(1.14, 1.0, ease((t - t0) / 0.9)) + 0.012 * math.sin(t * 2.2)
    cyA = 1200
    if final:
        tcl = tw(10, "clase") - 0.1
        if t >= tcl: zA += 0.25 * ease((t - tcl) / 0.25); cyA = lerp(1200, 1180, ease((t - tcl) / 0.25))
    F.save(); camf(F, zoom=zA, cx=620, cy=cyA)
    tubo(F, 960, GY, 260)
    k = back((t - t0 + (0.25 if not final else 0.1)) / 0.55)
    pizarron(F, 610, lerp(700, 1075, min(1, max(0, k))), 0.95 * min(1, max(0.05, k)), t, rot=-0.04 + 0.02 * math.sin(t * 2),
             contenido=lambda c, tt: (gis(c, "1-1", -120, -30, 150), gis(c, "LECCIÓN", 140, -90, 52, col=(1, 0.85, 0.3)), gis(c, "SALTA ↑", 140, 0, 52), gis(c, "CRECE ★", 140, 80, 52)))
    cubito(F, 490 + 30 * math.sin(t * 1.7), GY - 6 * abs(math.sin(t * 5)), 1.1, t)
    bicho(F, 800 - 20 * math.sin(t * 1.3), GY, 1.05, t)
    F.restore()
    if final:
        flash(F, t, tw(10, "clase") - 0.1, d=0.18)
        chip(F, W / 2, CHIP_Y, "EL NIVEL 1-1", 100, col=AMA, k=back((t - tw(10, "Super") + 0.1) / 0.3))

def esc_B(F, t, lt, e):
    ttu = tw(1, "tutorial"); tca = tw(1, "casi")
    if t < tca - 0.1:
        # toma 1: sello 1985 enorme que cae con rebote
        fondo_rayos(F, t, hx("0A0E2E"), hx("23308A"), rayos=AMA, cy=1150)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)), cx=540, cy=1150)
        k = back((t - ini(1) - 0.05) / 0.4)
        sello(F, 560, 1130, lerp(2.0, 1.2, min(1, max(0, ease((t - ini(1)) / 0.3)))) * min(1, max(0.01, k * 2)), "1985", col=AMA, rot=-0.12, size=210, a=min(1, max(0, k * 3)))
        if k > 0.7: destellos(F, 560, 1130, t, n=12, rad=420, k=min(1, k), col=AMA)
        F.restore()
        chip(F, W / 2, CHIP_Y, "HACE 41 AÑOS", 96, col=AMA, k=back((t - ini(1)) / 0.3))
    else:
        # toma 2: manual con candado y tache roja
        fondo_rayos(F, t, hx("1E0612"), hx("5A1230"), rayos=ROSA, cy=1150)
        flash(F, t, tca - 0.1)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tca) / 0.4)), cx=600, cy=1150, rot=0.015 * math.sin(t * 3))
        manual(F, 600, 1130, 1.0, t, candado=back((t - tca) / 0.4), tache=(t - ttu) / 0.5 if t >= ttu else 0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "NADIE TE EXPLICA", 92, col=ROSA, k=back((t - tca) / 0.3))

def plano_nivel(F, t, x0, y, k_lbl=(0, 0, 0)):
    """plano genérico del nivel visto de lado: suelo, bloques, tubos y huecos"""
    c = F.c
    for i in range(26):
        x = x0 + i * 100
        if i in (11, 19): continue   # huecos
        c.set_source_rgba(*ROSA2[:3], 1); c.rectangle(x, y, 100, 300); c.fill()
        c.set_source_rgba(0, 0, 0, 0.5); c.set_line_width(4); c.rectangle(x, y, 100, 100); c.stroke()
    for i in (4, 7, 8, 9):
        ladrillo(c, x0 + i * 100 + 50, y - 330, 0.83)
    bloque_estrella(F, x0 + 8 * 100 + 50, y - 330, 0.83, t)
    for xx, h in ((13, 200), (16, 300), (22, 250)):
        tubo(F, x0 + xx * 100 + 50, y, h, 0.8)
    bicho(F, x0 + 6 * 100, y, 0.6, t)
    etiqueta(F, x0 + 2 * 100 + 50, y - 220, "CORRE →", AMA, k_lbl[0], 54)
    etiqueta(F, x0 + 6 * 100, y - 220, "SALTA", CIAN, k_lbl[1], 54)
    etiqueta(F, x0 + 8 * 100 + 50, y - 470, "CRECE", ROSA, k_lbl[2], 54)

def esc_C(F, t, lt, e):
    tni = tw(2, "11"); ten = tw(2, "enseñarte")
    fondo_cuadricula(F, t)
    if t < tni - 0.1:
        # toma 1: la cámara vuela sobre el plano del nivel (de derecha a izquierda)
        F.save(); camf(F, zoom=lerp(0.75, 0.9, ease(lt / 1.2)), cx=600, cy=1150, rot=-0.03)
        plano_nivel(F, t, lerp(-1500, -300, ease(lt / 1.6)), 1300)
        F.restore()
        chip(F, W / 2, CHIP_Y, "MUNDO 1, NIVEL 1", 90, col=CIAN, k=back((t - ini(2)) / 0.3))
    else:
        # toma 2: zoom al inicio del nivel y aparecen las etiquetas de la "clase"
        flash(F, t, tni - 0.1, col=(0.8, 0.95, 1))
        F.save(); camf(F, zoom=lerp(1.25, 1.05, ease((t - tni) / 0.5)), cx=560, cy=1100)
        plano_nivel(F, t, -40, 1350, k_lbl=(back((t - tni - 0.2) / 0.3), back((t - ten + 0.3) / 0.3), back((t - ten) / 0.3)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "SIN UNA SOLA PALABRA", 80, col=AMA, k=back((t - tni) / 0.3))

def esc_D(F, t, lt, e):
    tle = tw(3, "lento"); tdi = tw(3, "directo")
    fondo_nivel(F, t, top=hx("0A0820"), mid=hx("2A1A6A"), suelo=hx("7A2A8A"), scroll=0)
    if t < tdi - 0.1:
        # toma 1: el bichito entra caminando despacio
        F.save(); camf(F, zoom=lerp(1.3, 1.1, ease(lt / 0.6)), cx=760, cy=1260)
        bx = lerp(1000, 760, ease((t - ini(3)) / 2.0))
        bicho(F, bx, GY, 1.6, t * 0.6)
        if t >= tle:   # caracolito de "lento"
            k = back((t - tle) / 0.3)
            texto(F.c, "LENTO", bx, GY - 320 - 10 * math.sin(t * 4), int(64 * min(1, max(0.01, k))), (*CIAN[:3], 1))
        F.restore()
        chip(F, W / 2, CHIP_Y, "EL PRIMER RIVAL", 96, col=CIAN, k=back((t - ini(3)) / 0.3))
    else:
        # toma 2: plano abierto: cubito vs bichito, flecha de salto
        flash(F, t, tdi - 0.1)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease((t - tdi) / 0.4)), cx=640, cy=1200)
        bx = lerp(920, 820, ease((t - tdi) / 2.0))
        bicho(F, bx, GY, 1.4, t * 0.6)
        cubito(F, 500, GY, 1.4, t, cara="wow")
        k = ease((t - tdi - 0.2) / 0.5)
        c = F.c; c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*AMA[:3], 1)
        c.move_to(500, GY - 240)
        pts = [(lerp(500, 880, u), GY - 240 - 300 * math.sin(math.pi * u)) for u in np.linspace(0, k, 20)]
        for px, py in pts: c.line_to(px, py)
        c.stroke()
        if k > 0.95: texto(c, "SALTA", 690, GY - 600, 90, (*AMA[:3], 1))
        F.restore()
        chip(F, W / 2, CHIP_Y, "LECCIÓN 1", 110, col=AMA, k=back((t - tdi) / 0.3))

def esc_E(F, t, lt, e):
    tbl = tw(4, "un") - 0.3; tho = tw(4, "hongo")
    if t < tbl - 0.1:
        # toma 1: "lo raro": signos de alerta que caen
        fondo_rayos(F, t, hx("1A0410"), hx("5A0A26"), rayos=ROJO, cy=1150)
        F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.4)), cx=600, cy=1150, rot=0.02 * math.sin(t * 4))
        for i, (x, y) in enumerate(((420, 1050), (620, 1000), (820, 1080))):
            k = back((t - ini(4) - 0.15 * i) / 0.35)
            exclam(F, x, lerp(700, y, min(1, max(0, k))), 1.1 * min(1, max(0.01, k)), t + i, col=(ROJO, AMA, ROSA)[i], a=min(1, max(0, k * 2)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "OJO AQUÍ", 110, col=ROJO, k=back((t - ini(4)) / 0.3))
    else:
        # toma 2: el bloque estrella suelta un hongo
        fondo_nivel(F, t, top=hx("060A22"), mid=hx("15306A"), suelo=ROSA2, scroll=0)
        flash(F, t, tbl - 0.1)
        F.save(); camf(F, zoom=lerp(1.65, 1.45, ease((t - tbl) / 0.5)), cx=660, cy=1200)
        golpe = ease((t - tbl) / 0.3) if t < tbl + 0.3 else 0
        ladrillo(F.c, 500, 1080, 1.0); bloque_estrella(F, 620, 1080, 1.0, t, golpe=golpe, vacio=t > tho); ladrillo(F.c, 740, 1080, 1.0)
        if t >= tho - 0.3:
            k = ease((t - tho + 0.3) / 0.6)
            hongo(F, 620 + 160 * ease((t - tho - 0.3) / 1.2), lerp(1080, 1020, k) if k < 1 else 1020, 0.9, t, glow=0.6)
        cubito(F, 520, GY, 0.9, t, cara="wow" if t > tho else "feliz")
        F.restore()
        chip(F, W / 2, CHIP_Y, "SORPRESA", 110, col=MORA, k=back((t - tbl) / 0.3))

def esc_F(F, t, lt, e):
    # el hongo resbala hacia el cubito; el cubito salta para esquivarlo
    tin = tw(5, "intentan"); tes = tw(5, "esquivarlo")
    fondo_nivel(F, t, top=hx("060A22"), mid=hx("15306A"), suelo=ROSA2, scroll=t * 60)
    F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.4)), cx=620, cy=1200)
    hx_ = lerp(1000, 460, ease((t - ini(5)) / max(0.6, voz[5]["fin"] - ini(5) - 0.1)))
    hongo(F, hx_, GY, 1.6, t)
    js = ease((t - tin) / 0.25) if t >= tin else 0
    u = max(0, min(1, (t - tin) / 0.9)) if t >= tin else 0
    jy = GY - 420 * math.sin(math.pi * u)
    cubito(F, 640 - 60 * u, jy, 1.6, t, cara="miedo", salto=u > 0 and u < 1)
    for i in range(3):
        exclam(F, 440 + i * 200, 930, 0.7 * min(1, js), t + i, col=AMA, a=js)
    F.restore()
    flash(F, t, ini(5), d=0.15)
    chip(F, W / 2, CHIP_Y, "LO ESQUIVAN", 104, col=AMA, k=back((t - tin) / 0.3))

def esc_G(F, t, lt, e):
    # "Creen que es otro enemigo.": hongo y bichito lado a lado con un "=" que parpadea
    teq = tw(6, "otro")
    fondo_rayos(F, t, hx("0E0626"), hx("36126A"), rayos=MORA, cy=1200)
    F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.4)) + 0.03 * math.sin(t * 2), cx=600, cy=1200)
    hongo(F, 420, 1340, 2.2, t)
    kb = back((t - teq + 0.1) / 0.35)
    bicho(F, 830, 1340, 2.0 * min(1, max(0.01, kb)), t)
    if t >= teq:
        texto(F.c, "=", 625, 1190, int(200 * min(1, back((t - teq) / 0.3))), (1, 1, 1, 0.6 + 0.4 * math.sin(t * 10)))
    F.restore()
    flash(F, t, ini(6), col=(0.9, 0.8, 1), d=0.18)
    chip(F, W / 2, CHIP_Y, "PARECE PELIGRO", 100, col=MORA, k=back((t - ini(6)) / 0.3))

def esc_H(F, t, lt, e):
    # el cambio más fuerte: zoom de golpe a la fila de bloques de arriba, que brilla
    tbl = tw(7, "bloques"); ten = tw(7, "encima")
    fondo_nivel(F, t, top=hx("02040E"), mid=hx("0A1240"), suelo=ROSA2, scroll=0)
    z = lerp(1.25, 1.6, ease((t - tbl + 0.1) / 0.35)) if t >= tbl - 0.1 else 1.25 + 0.05 * ease(lt / 1.0)
    F.save(); camf(F, zoom=z, cx=620, cy=lerp(1250, 1100, ease((t - tbl) / 0.35)) if t >= tbl else 1250)
    br = ease((t - tbl) / 0.3) if t >= tbl else 0
    F.g.set_source_rgba(*AMA[:3], 0.25 * br); F.g.rectangle(260, 1000, 720, 160); F.g.fill()
    fila_ladrillos(F, 380, 1080, 5, t, brillo=br)
    cubito(F, 580, GY, 1.0, t, cara="feliz")
    hongo(F, 760, GY, 1.0, t)
    if t >= ten:
        k = ease((t - ten) / 0.4); c = F.c
        c.set_source_rgba(*AMA[:3], 1); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(620, 1180); c.line_to(620, 1180 + 120 * k); c.stroke()
        c.move_to(590, 1170); c.line_to(620, 1140); c.line_to(650, 1170); c.stroke()
    F.restore()
    flash(F, t, tbl - 0.1, d=0.22)
    chip(F, W / 2, CHIP_Y, "EL TECHO", 120, col=AMA, k=back((t - tbl) / 0.3))

def esc_I(F, t, lt, e):
    # 3 golpes: salto, choque con el techo (estrellitas), caída sobre el hongo y el cubito crece al doble
    tsa = tw(8, "Saltas"); tch = tw(8, "chocas"); tca = tw(8, "caes"); tcr = tw(8, "creces")
    fondo_nivel(F, t, top=hx("040A1E"), mid=hx("123C7A") if t < tcr else hx("3A2A8A"), suelo=ROSA2, scroll=0)
    zz = 1.45 if t < tca else lerp(1.45, 1.3, ease((t - tca) / 0.4))
    F.save(); camf(F, zoom=zz + 0.03 * math.sin(t * 3), cx=680, cy=1250, rot=(0.02 * math.sin((t - tch) * 40) * max(0, 1 - (t - tch) / 0.3)) if t >= tch else 0)
    fila_ladrillos(F, 440, 1060, 5, t, brillo=0.3 if tch <= t < tch + 0.3 else 0)
    hongo_x = 680
    # posición del cubito
    top_y = 1060 + BS / 2 + 150   # pies cuando la cabeza toca el techo
    if t < tch:
        u = ease((t - tsa) / max(0.2, tch - tsa)); cy_ = lerp(GY, top_y, u); cx_ = lerp(560, 640, u); cara = "feliz"; s_ = 0.9
    elif t < tca:
        u = ease((t - tch) / max(0.2, tca - tch)); cy_ = lerp(top_y, GY - 130, u * 0.5); cx_ = 640; cara = "wow"; s_ = 0.9
    else:
        u = min(1, (t - tca) / 0.25); cy_ = lerp(GY - 130, GY - 0, u); cx_ = lerp(640, 680, u); cara = "wow"; s_ = 0.9
    comido = t >= tca + 0.25
    if not comido: hongo(F, hongo_x, GY, 0.9, t)
    if t >= tcr - 0.2:
        g = back((t - tcr + 0.2) / 0.5); s_ = lerp(0.9, 1.7, min(1.1, g)); cara = "feliz"
        F.g.set_source(rgrad(cx_, GY - 140 * s_, 10, 320, [(0, (*AMA[:3], 0.55)), (1, (*AMA[:3], 0))])); F.g.arc(cx_, GY - 140 * s_, 320, 0, 6.3); F.g.fill()
        if g > 0.5: destellos(F, cx_, GY - 140 * s_, t, n=12, rad=330, k=min(1, g), col=AMA)
    elif comido:
        # parpadeo entre tamaños antes de crecer
        s_ = 0.9 if int((t - tca) * 14) % 2 else 1.2
    cubito(F, cx_, cy_, s_, t, cara=cara, salto=cy_ < GY - 5)
    if t >= tch: estrellitas(F, 640, 1060 + BS / 2, t, (t - tch) / 0.5)
    F.restore()
    flash(F, t, tch, col=(1, 0.95, 0.7), d=0.15); flash(F, t, tcr - 0.1, col=(1, 0.95, 0.75), d=0.22)
    if t >= tcr - 0.1: chip(F, W / 2, CHIP_Y, "×2 DE TAMAÑO", 100, col=AMA, k=back((t - tcr) / 0.3))
    elif t >= tca: chip(F, W / 2, CHIP_Y, "ERA BUENO", 110, col=MORA, k=back((t - tca) / 0.3))
    elif t >= tch: chip(F, W / 2, CHIP_Y, "SIN QUERER", 110, col=ROSA, k=back((t - tch) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "PASO 1", 110, col=CIAN, k=back((t - tsa) / 0.3))

def esc_J(F, t, lt, e):
    # el pizarrón explica: bloque + hongo = crecer
    ten = tw(9, "enseñarte"); tah = tw(9, "ahí")
    if t < tah - 0.15:
        # toma 1: los bloques de arriba, gigantes y brillando
        fondo_rayos(F, t, hx("2A0A02"), hx("8A3A0A"), rayos=AMA, cy=1150)
        F.save(); camf(F, zoom=lerp(1.3, 1.05, ease(lt / 0.5)) + 0.02 * math.sin(t * 3), cx=600, cy=1150)
        F.g.set_source(rgrad(600, 1100, 20, 520, [(0, (*AMA[:3], 0.5)), (1, (*AMA[:3], 0))])); F.g.arc(600, 1100, 520, 0, 6.3); F.g.fill()
        for i in range(3):
            k = back((t - ini(9) - 0.1 * i) / 0.35)
            ladrillo(F.c, 380 + i * 220, lerp(800, 1100, min(1, max(0, k))), 1.8 * min(1, max(0.01, k)), brillo=0.5 + 0.5 * math.sin(t * 6 + i))
        F.restore()
        chip(F, W / 2, CHIP_Y, "PUESTOS A PROPÓSITO", 82, col=AMA, k=back((t - ini(9)) / 0.3))
        return
    flash(F, t, tah - 0.15)
    fondo_rayos(F, t, hx("1E0420"), hx("6A1660"), rayos=ROSA, cy=1150)
    F.save(); camf(F, zoom=lerp(1.3, 1.0, ease((t - tah + 0.15) / 0.4)) + 0.02 * math.sin(t * 2), cx=600, cy=1150)
    def cont(c, tt):
        k1 = ease((tt - ini(9)) / 0.4); k2 = ease((tt - tah) / 0.4); k3 = ease((tt - ten) / 0.4)
        c.save(); c.translate(-200, -40); c.scale(0.7 * k1 + 0.01, 0.7 * k1 + 0.01); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(8)
        c.rectangle(-60, -60, 120, 120); c.stroke(); c.move_to(-60, 0); c.line_to(60, 0); c.stroke(); c.move_to(0, -60); c.line_to(0, 0); c.stroke(); c.restore()
        if k2 > 0:
            gis(c, "+", -90, -40, 90, a=k2)
            c.save(); c.translate(10, -10); c.scale(0.8 * k2 + 0.01, 0.8 * k2 + 0.01); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(8)
            c.move_to(-60, -20); c.curve_to(-60, -100, 60, -100, 60, -20); c.close_path(); c.stroke(); c.rectangle(-25, -20, 50, 50); c.stroke(); c.restore()
        if k3 > 0:
            gis(c, "=", 110, -40, 90, a=k3)
            gis(c, "↑", 210, -40, 140 * k3 + 1, a=k3, col=(1, 0.85, 0.3))
            gis(c, "LECCIÓN 2", 0, 130, 60, a=k3, col=(1, 0.85, 0.3))
    k = back((t - tah + 0.2) / 0.4)
    pizarron(F, 610, 1130, 1.15 * min(1, max(0.05, k)), t, contenido=cont, rot=0.02 * math.sin(t * 2))
    F.restore()
    chip(F, W / 2, CHIP_Y, "NADA ESTÁ AL AZAR", 92, col=ROSA, k=back((t - tah) / 0.3))

def gesto_mario(t):
    if t < ini(1) or ini(4) <= t < ini(6) or tw(8, "chocas") <= t < ini(9): return "wow"
    if ini(6) <= t < ini(7): return "duda"
    return "feliz"
usar_gestos(gesto_mario)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I, "J": esc_J,
           "K": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("pop", 0.35, 0.1, 520), ("ding", 0.8, 0.1, 1318)]
    ev += [("whoosh", ini(1), 0.14), ("boom", tw(1, "1985"), 0.16), ("whoosh", tw(1, "casi") - 0.1, 0.16), ("pop", tw(1, "casi") + 0.2, 0.1, 600),
           ("buzz", tw(1, "tutorial"), 0.1),
           ("whoosh", ini(2), 0.16), ("whoosh", tw(2, "11") - 0.1, 0.16), ("pop", tw(2, "11") + 0.2, 0.1, 700),
           ("pop", tw(2, "enseñarte") - 0.3, 0.1, 800), ("pop", tw(2, "enseñarte"), 0.1, 900),
           ("whoosh", ini(3), 0.14), ("pop", tw(3, "lento"), 0.08, 500), ("whoosh", tw(3, "directo") - 0.1, 0.14), ("ding", tw(3, "directo") + 0.6, 0.1, 1568),
           ("buzz", ini(4) + 0.1, 0.1), ("pop", ini(4) + 0.25, 0.1, 400), ("pop", ini(4) + 0.4, 0.1, 450),
           ("pew", tw(4, "bloque"), 0.14), ("ding", tw(4, "hongo"), 0.14, 1975),
           ("whoosh", tw(5, "intentan"), 0.16), ("pop", tw(5, "esquivarlo"), 0.1, 600),
           ("whoosh", ini(6), 0.14), ("buzz", tw(6, "otro"), 0.1),
           ("boom", tw(7, "bloques") - 0.1, 0.22), ("ding", tw(7, "encima"), 0.12, 1318),
           ("whoosh", tw(8, "Saltas"), 0.14), ("boom", tw(8, "chocas"), 0.16), ("pop", tw(8, "caes") + 0.2, 0.12, 700),
           ("ding", tw(8, "creces"), 0.18, 1568), ("ding", tw(8, "creces") + 0.15, 0.16, 1975),
           ("whoosh", ini(9), 0.14), ("pop", tw(9, "ahí"), 0.1, 800), ("ding", tw(9, "enseñarte"), 0.12, 1568),
           ("whoosh", ini(10), 0.16), ("boom", tw(10, "Super"), 0.14)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
