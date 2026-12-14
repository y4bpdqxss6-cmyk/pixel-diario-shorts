"""Short Pixel Diario 2026-12-14 (mañana) — Mario 3 tiene un bloque que te saca del escenario (Parte 1 de 2).
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-14-1-mario-3-bloque-fuera-del-escenario.md).
Nada de Mario, Toad, bloques "?", logo, tipografía ni arte de Nintendo: plomero genérico del motor (casco de obra
amarillo, overol verde, sin gorra roja, sin bigote, sin letras), plataformas de colores lisas, bloque blanco liso,
casita con techo de hongo naranja liso (sin manchas), cofre del motor, silbato genérico y una caja-meta con estrella.
Técnica: PIXEL ART (juego de NES): motor.RETRO["on"] = True (toda la escena en píxeles; textos, chips, Glitch nítidos).
Paleta "teatro": telón rojo vino + dorado + cian; detrás del decorado, azul casi negro. Música "retro".
Gancho: el plomero ya se está hundiendo en el bloque blanco desde el cuadro 0 y cae detrás en el s 1.
Subtítulos propios: 3-6 palabras, 76 px, en y 760 sobre caja oscura, palabra actual en rosa.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Mario 3 tiene un bloque que te saca del escenario.", "Mário tres tiene un bloque que te saca del escenario.", 1.0),
 ("B", "Y no es un error: te lleva a un cuarto escondido.", "Y no es un error: te lleva a un cuarto escondido.", 1.1),
 ("C", "Es un bloque blanco, igual que los demás.", "Es un bloque blanco, igual que los demás.", 1.1),
 ("D", "Pero si te agachas encima… y esperas cinco segundos…", "Pero si te agachas encima... y esperas cinco segundos...", 1.06),
 ("E", "caes detrás del decorado. Ahora caminas por atrás de todo.", "caes detrás del decorado. Ahora caminas por atrás de todo.", 1.1),
 ("F", "Corres por detrás y pasas atrás de la meta.", "Corres por detrás y pasas atrás de la meta.", 1.12),
 ("G", "Y ahí te espera una casita con un silbato que salta mundos enteros.", "Y ahí te espera una casita con un silbato que salta mundos enteros.", 1.08),
 ("H", "Por eso Mario 3 tiene un bloque que te saca del escenario.", "Por eso Mário tres tiene un bloque que te saca del escenario.", 1.04),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 760, 76, 800
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "para", "son", "más", "como", "ahí", "detrás", "atrás", "eso", "igual"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
def _fin_frase(w): return w[-1] in ".?…:,"
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 4 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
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
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.02, 0.02, 0.08, 0.86); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (1, 0.45, 0.72, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "MARIO 3 FUERA DEL ESCENARIO"
GANCHO["resalta"] = ["ESCENARIO"]
GANCHO["col"] = hx("FF6FB0")

# ---------- paleta "teatro" ----------
VINO, VINO_D, VINO_L = hx("8E1430"), hx("4A0718"), hx("D9405E")
TELA_N1, TELA_N2 = hx("12061A"), hx("3A0C2A")
ORO, ORO_D = hx("FFD447"), hx("B8860B")
CIAN = hx("2EC5E6")
ROSA = hx("FF6FB0")
VERDE, VERDE_D = hx("2FA37A"), hx("1F6B4A")
BLANCO, BLANCO_S = hx("F4F7FF"), hx("A9B0CC")
ATRAS1, ATRAS2 = hx("05060F"), hx("141A3A")
NAR = hx("FF8A3D")
TINTA = hx("0C0A16")
CHIP_Y = 440
PISO = 1290

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

def parte(F, t):
    """chip pequeño PARTE 1/2 toda la escena (arriba a la derecha, fuera del gancho y de la mascota)"""
    chip(F, 880, 143, "PARTE 1/2", 40, col=ORO, k=1.0, glow=0.5)

# ---------- fondos ----------
def escenario_fondo(F, t, luz=ORO, top=TELA_N1, bot=TELA_N2, cortina=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, (*top[:3], 1)), (1, (*bot[:3], 1))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(540, 1050, 40, 720, [(0, (*luz[:3], 0.30)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    # telón a los lados (pliegues verticales que se mecen)
    if cortina > 0:
        for lado in (-1, 1):
            for n in range(4):
                x0 = (-60 + n * 52) if lado < 0 else (W + 60 - (n + 1) * 52)
                sw = 6 * math.sin(t * 1.5 + n)
                g = lgrad(x0, 0, x0 + 52, 0, [(0, (*VINO_D[:3], cortina)), (0.5, (*VINO_L[:3], cortina)), (1, (*VINO_D[:3], cortina))])
                c.set_source(g); c.rectangle(x0 + sw, -900, 54, H + 1800); c.fill()
    # tablas del piso
    c.set_source_rgba(*hx("6B3A1E")[:3], 1); c.rectangle(-900, PISO, W + 1800, 900); c.fill()
    for n in range(-6, 14):
        c.set_source_rgba(*hx("3E2010")[:3], 1); c.rectangle(n * 96, PISO, 8, 900); c.fill()
    c.set_source_rgba(*ORO_D[:3], 1); c.rectangle(-900, PISO - 6, W + 1800, 12); c.fill()

def atras_fondo(F, t, luz=CIAN):
    """detrás del decorado: azul casi negro con andamios y una luz fría"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, (*ATRAS1[:3], 1)), (1, (*ATRAS2[:3], 1))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(540, 1100, 40, 700, [(0, (*luz[:3], 0.22)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    for x in range(-200, W + 200, 240):     # andamios
        c.set_source_rgba(0.22, 0.26, 0.42, 1); c.rectangle(x, 860, 16, PISO - 860); c.fill()
        c.rectangle(x, 960, 240, 10); c.fill()
    c.set_source_rgba(*hx("232A4A")[:3], 1); c.rectangle(-900, PISO, W + 1800, 900); c.fill()

def plataforma(F, x, y, w, h, col, a=1.0, k=1.0, brillo=0.0):
    """plataforma lisa: cuerpo, luz arriba-izquierda, sombra abajo; (x, y) = centro de la cara de arriba"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    base = col[:3]; luz = tuple(min(1, v * 0.6 + 0.4) for v in base); osc = tuple(v * 0.55 for v in base)
    c.set_source_rgba(*TINTA[:3], a); c.rectangle(-w / 2 - 6, -6, w + 12, h + 12); c.fill()
    c.set_source_rgba(*base, a); c.rectangle(-w / 2, 0, w, h); c.fill()
    c.set_source_rgba(*luz, a); c.rectangle(-w / 2, 0, w, 14); c.fill(); c.rectangle(-w / 2, 0, 14, h); c.fill()
    c.set_source_rgba(*osc, a); c.rectangle(-w / 2, h - 16, w, 16); c.fill(); c.rectangle(w / 2 - 16, 0, 16, h); c.fill()
    c.restore()
    if brillo > 0:
        F.g.save(); F.g.translate(x, y); F.g.scale(k, k)
        F.g.set_source_rgba(1, 1, 1, 0.45 * brillo); F.g.rectangle(-w / 2 - 20, -20, w + 40, h + 40); F.g.fill(); F.g.restore()

def plomero(F, x, y, t, lt, tam=400, gesto="quieto", cara="feliz", agacha=0.0, sombra=0.0, camina=0.0, k=1.0):
    """plomero genérico del motor; agacha 0→1 lo aplasta; sombra 0→1 lo vuelve silueta (detrás del decorado)"""
    c = F.c
    if sombra > 0.01: c.push_group()
    c.save(); c.translate(x, y); c.scale(1.0 + 0.12 * agacha, 1.0 - 0.32 * agacha); c.translate(-x, -y)
    persona(F, "plomero", x, y, tam=tam, cara=cara, gesto=gesto, t=t, lt=lt, k=k, camina=camina)
    c.restore()
    if sombra > 0.01:   # silueta: oscurece solo la figura (ATOP respeta su forma)
        c.save(); c.set_operator(cairo.OPERATOR_ATOP); c.rectangle(-900, -900, W + 1800, H + 1800)
        c.set_source_rgba(0.04, 0.05, 0.16, 0.7 * sombra); c.fill(); c.restore()
        c.pop_group_to_source(); c.paint()

def bloque_blanco(F, x, y, t, w=320, h=96, brillo=None, k=1.0):
    b = (0.5 + 0.5 * math.sin(t * 6)) if brillo is None else brillo
    plataforma(F, x, y, w, h, BLANCO, k=k, brillo=b)

def estrella(F, x, y, r, rot, col=ORO, k=1.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.new_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45; a_ = rot - math.pi / 2 + i * math.pi / 5
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(a_), rr * math.sin(a_))
    c.close_path(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(14); c.stroke_preserve()
    c.set_source_rgba(*col[:3], 1); c.fill(); c.restore()

def meta(F, x, y, t, tam=300, k=1.0):
    """caja-meta genérica: marco oscuro con una estrella que gira; (x, y) = centro"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(*TINTA[:3], 1); c.rectangle(-tam / 2 - 14, -tam / 2 - 14, tam + 28, tam + 28); c.fill()
    c.set_source_rgba(*hx("1E3F99")[:3], 1); c.rectangle(-tam / 2, -tam / 2, tam, tam); c.fill()
    c.set_source_rgba(*CIAN[:3], 1); c.rectangle(-tam / 2, -tam / 2, tam, 14); c.fill()
    c.restore()
    estrella(F, x, y, tam * 0.34 * k, t * 3.0)

def casita(F, x, y, t, tam=460, k=1.0):
    """casita con techo de hongo naranja liso (sin manchas) y puerta; (x, y) = base"""
    if k <= 0.01: return
    c = F.c; s = tam / 100; c.save(); c.translate(x, y); c.scale(k * s, k * s)
    c.set_source_rgba(*TINTA[:3], 1); c.rectangle(-36, -62, 72, 62); c.fill()
    c.set_source_rgba(*hx("FFF3D6")[:3], 1); c.rectangle(-32, -58, 64, 58); c.fill()
    c.set_source_rgba(*hx("D9C9A6")[:3], 1); c.rectangle(18, -58, 14, 58); c.fill()
    c.set_source_rgba(*VINO[:3], 1); c.rectangle(-12, -36, 24, 36); c.fill()
    c.set_source_rgba(*ORO[:3], 1); c.rectangle(6, -20, 4, 4); c.fill()
    c.new_path(); c.move_to(-58, -58); c.curve_to(-58, -120, 58, -120, 58, -58); c.close_path()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(6); c.stroke_preserve(); c.set_source_rgba(*NAR[:3], 1); c.fill()
    c.set_source_rgba(*hx("FFC08A")[:3], 1); c.rectangle(-40, -96, 30, 8); c.fill()
    c.set_source_rgba(*hx("C2541A")[:3], 1); c.rectangle(-58, -66, 116, 8); c.fill()
    c.restore()

def silbato(F, x, y, t, tam=360, k=1.0, rot=-0.2):
    """silbato genérico dorado con boquilla y agujeros; (x, y) = centro"""
    if k <= 0.01: return
    c = F.c; s = tam / 100; c.save(); c.translate(x, y); c.rotate(rot + 0.05 * math.sin(t * 4)); c.scale(k * s, k * s)
    rrect(c, -50, -14, 100, 28, 12); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(5); c.stroke_preserve()
    c.set_source(lgrad(0, -14, 0, 14, [(0, (*hx("FFF1A8")[:3], 1)), (0.5, (*ORO[:3], 1)), (1, (*ORO_D[:3], 1))])); c.fill()
    rrect(c, 44, -9, 18, 18, 4); c.set_source_rgba(*TINTA[:3], 1); c.stroke_preserve(); c.set_source_rgba(*CIAN[:3], 1); c.fill()
    for n in range(4):
        c.arc(-30 + n * 18, 0, 4.5, 0, 6.3); c.set_source_rgba(*TINTA[:3], 1); c.fill()
    c.restore()
    F.g.save(); F.g.set_source(rgrad(x, y, 10, tam * 0.7, [(0, (*ORO[:3], 0.5 * k)), (1, (*ORO[:3], 0))])); F.g.rectangle(x - tam, y - tam, 2 * tam, 2 * tam); F.g.fill(); F.g.restore()

def notas(F, x, y, t, k=1.0):
    for n in range(3):
        u = (t * 0.9 + n / 3) % 1.0
        nx, ny, al = x + 60 * n + 30 * math.sin(u * 6), y - 260 * u, (1 - u) * k
        F.c.set_source_rgba(*CIAN[:3], al); F.c.arc(nx, ny, 22, 0, 6.3); F.c.fill()
        F.c.rectangle(nx + 14, ny - 80, 10, 80); F.c.fill(); F.c.rectangle(nx + 14, ny - 80, 34, 12); F.c.fill()

# plataformas de fondo del escenario (colores lisos)
PLATS = [(250, 1010, 260, 80, ROSA), (830, 940, 260, 80, CIAN), (560, 860, 200, 70, VERDE)]

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    te = tw(0, "escenario") if not final else 1e9
    escenario_fondo(F, t)
    if t < te:
        z = lerp(1.0, 1.08, ease(lt / 2.2)); cy = 1100
    else:
        z = lerp(1.08, 1.5, ease((t - te) / 0.35)); cy = lerp(1100, 1150, ease((t - te) / 0.35))
    F.save(); camf(F, zoom=z, cx=540, cy=cy)
    for (x, y, w, h, col) in PLATS[:2]:
        plataforma(F, x, y + 160, w, h, col)
    # el plomero se hunde en el bloque: en el s 1.1 cae detrás (se oscurece) y queda asomado
    if final:
        hund = 0.0; sombra = 0.0
    else:
        hund = 70 * ease(lt / 1.1) + (140 * ease((lt - 1.1) / 0.3) if lt > 1.1 else 0)
        sombra = ease((lt - 1.1) / 0.3)
    plomero(F, 540, 1240 + hund, t, lt, tam=380, gesto="sorpresa" if lt > 1.1 and not final else "quieto",
            cara="sorpresa" if lt > 1.1 and not final else "feliz", agacha=0.6 if lt < 1.1 and not final else 0.0, sombra=sombra)
    bloque_blanco(F, 540, 1240, t)
    F.restore()
    if not final: flash(F, t, 1.1, d=0.16)
    parte(F, t)

def esc_B(F, t, lt, e):
    tc = tw(1, "cuarto")
    if t < tc - 0.1:
        # toma 1: el telón de fondo se corre y se ve el detrás del decorado
        p = ease(lt / 0.6)
        atras_fondo(F, t)
        F.save(); camf(F, zoom=lerp(1.2, 1.05, p), cx=540, cy=1100)
        F.c.set_source_rgba(*VINO[:3], 1); F.c.rectangle(-200, 820, lerp(1500, 200, p), 700); F.c.fill()
        plomero(F, 540, PISO, t, lt, tam=380, gesto="sorpresa", cara="sorpresa", sombra=1.0)
        F.restore()
        chip(F, W / 2, CHIP_Y, "NO ES UN ERROR", 92, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: se ilumina una puerta escondida al fondo
        u = t - tc + 0.1
        atras_fondo(F, t, luz=ORO)
        F.save(); camf(F, zoom=lerp(1.0, 1.15, ease(u / 1.5)), cx=700, cy=1080)
        ab = ease((u - 0.2) / 0.5)
        F.c.set_source_rgba(*TINTA[:3], 1); F.c.rectangle(700, 900, 240, 390); F.c.fill()
        F.c.set_source_rgba(*ORO[:3], 0.9 * ab); F.c.rectangle(712, 912, 216, 378); F.c.fill()
        F.c.set_source_rgba(*VINO[:3], 1); F.c.rectangle(712, 912, 216 * (1 - 0.8 * ab), 378); F.c.fill()
        F.g.set_source(rgrad(820, 1100, 20, 420, [(0, (*ORO[:3], 0.7 * ab)), (1, (*ORO[:3], 0))])); F.g.rectangle(300, 600, 1100, 900); F.g.fill()
        plomero(F, 400, PISO, t, u, tam=360, gesto="apunta", cara="feliz", sombra=0.8)
        F.restore()
        chip(F, W / 2, CHIP_Y, "CUARTO ESCONDIDO", 84, col=ORO, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    ti = tw(2, "igual")
    escenario_fondo(F, t, luz=CIAN, top=hx("0A0A26"), bot=hx("2A0E3A"))
    if t < ti - 0.1:
        # toma 1: fila de bloques blancos iguales que entran uno por uno
        F.save(); camf(F, zoom=lerp(1.0, 1.04, lt / 2), cx=540, cy=1100)
        for n, (x, y) in enumerate(((220, 1150), (540, 1050), (860, 1150))):
            dy, ax, ay = cae(lt, 0.12 * n, alto=500, dur=0.4)
            bloque_blanco(F, x, y - dy, t, w=260, h=86, brillo=0.2)
        F.restore()
        chip(F, W / 2, CHIP_Y, "MUNDO 1-3", 100, col=ORO, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: zoom fuerte: uno de ellos brilla
        u = t - ti + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.7, ease(u / 0.4)), cx=540, cy=1080)
        for n, (x, y) in enumerate(((220, 1150), (540, 1050), (860, 1150))):
            bloque_blanco(F, x, y, t, w=260, h=86, brillo=(0.6 + 0.4 * math.sin(t * 8)) if n == 1 else 0.1)
        F.restore()
        destellos(F, 540, 1000, t, n=10, rad=260, k=ease(u / 0.4), col=BLANCO)
        chip(F, W / 2, CHIP_Y, "¿CUÁL?", 110, col=ROSA, k=back(u / 0.3))

def esc_D(F, t, lt, e):
    tes = tw(3, "esperas")
    escenario_fondo(F, t, luz=ROSA)
    if t < tes - 0.1:
        # toma 1: el plomero sobre el bloque se agacha
        ag = ease((lt - 0.3) / 0.4)
        F.save(); camf(F, zoom=lerp(1.25, 1.35, lt / 2), cx=540, cy=1080)
        plomero(F, 540, 1240, t, lt, tam=380, gesto="piensa", cara="concentrado", agacha=ag)
        bloque_blanco(F, 540, 1240, t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "AGÁCHATE", 110, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: cuenta regresiva gigante 5 → 1
        u = t - tes + 0.1
        dur = e["fin"] - tes + 0.1
        n = max(1, 5 - int(u / max(0.3, dur / 5)))
        fondo_col = (hx("2A0A3A"), hx("3A0A2A"), hx("0A2A3A"), hx("2A2A0A"), hx("3A0A0A"))[5 - n]
        escenario_fondo(F, t, luz=ORO, top=TELA_N1, bot=fondo_col)
        F.save(); camf(F, zoom=1.0, cx=540, cy=1100)
        plomero(F, 300, 1290, t, lt, tam=300, gesto="quieto", cara="concentrado", agacha=1.0)
        bloque_blanco(F, 300, 1290, t, w=240, h=80)
        F.restore()
        un = (u % max(0.3, dur / 5)) / max(0.3, dur / 5)
        F.c.save(); F.c.translate(660, 1060); F.c.scale(back(un / 0.4), back(un / 0.4))
        F.c.arc(0, 0, 190, 0, 6.3); F.c.set_source_rgba(*TINTA[:3], 0.9); F.c.fill()
        F.c.set_line_width(22); F.c.set_source_rgba(*ORO[:3], 1); F.c.arc(0, 0, 175, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (n / 5)); F.c.stroke()
        F.c.restore()
        texto(F.c, str(n), 660, 1070 + 0, 240 * back(un / 0.4), (*BLANCO[:3], 1))
        chip(F, W / 2, CHIP_Y, "5 SEGUNDOS", 100, col=ORO, k=back(u / 0.3))

def esc_E(F, t, lt, e):
    tc = tw(4, "caminas")
    if t < tc - 0.1:
        # toma 1: el plomero atraviesa el bloque y cae detrás: todo se oscurece
        escenario_fondo(F, t, luz=CIAN, top=hx("05060F"), bot=hx("1A0A2A"))
        F.save(); camf(F, zoom=lerp(1.3, 1.1, ease(lt / 0.8)), cx=540, cy=1150, rot=0.015 * math.exp(-5 * lt) * math.sin(lt * 40))
        dy, ax, ay = cae(lt, 0.0, alto=220, dur=0.35)
        plomero(F, 540, 1500 - dy, t, lt, tam=380, gesto="sorpresa", cara="sorpresa", sombra=ease(lt / 0.3))
        bloque_blanco(F, 540, 1240, t)
        for (x, y, w, h, col) in PLATS[:2]:
            plataforma(F, x, y + 160, w, h, col)
        F.restore()
        flash(F, t, ini(4), col=(0.6, 0.9, 1.0), d=0.18)
        chip(F, W / 2, CHIP_Y, "DETRÁS DEL DECORADO", 76, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: camina en silueta por detrás de las plataformas; Glitch no lo cree
        u = t - tc + 0.1
        atras_fondo(F, t)
        F.save(); camf(F, zoom=1.0, cx=540, cy=1100)
        x = lerp(200, 640, u / 2.6)
        plomero(F, x, PISO, t, u, tam=360, gesto="quieto", cara="feliz", sombra=1.0, camina=1.0)
        for (px, py, w, h, col) in ((240, 1080, 300, 90, ROSA), (700, 1000, 300, 90, VERDE)):
            plataforma(F, px, py, w, h, col)
        F.restore()
        glitch(F, 870, 1330, tam=200, gesto="sorpresa", t=t, lt=u, texto="¿En serio?", k=back((u - 0.2) / 0.35))
        chip(F, W / 2, CHIP_Y, "POR ATRÁS DE TODO", 80, col=ROSA, k=back(u / 0.3))

def esc_F(F, t, lt, e):
    tm = tw(5, "meta")
    atras_fondo(F, t, luz=ORO)
    if t < tm - 0.15:
        # toma 1: paneo lateral rápido: las plataformas pasan, la silueta corre
        off = -900 * ease(lt / 1.4)
        F.save(); camf(F, zoom=1.05, cx=540, cy=1100)
        plomero(F, 420, PISO, t, lt, tam=340, gesto="quieto", cara="feliz", sombra=1.0, camina=1.0)
        for n, col in enumerate((ROSA, CIAN, VERDE, ROSA, CIAN)):
            plataforma(F, 300 + n * 420 + off, 1000 + (n % 2) * 90, 280, 86, col)
        F.restore()
        chip(F, W / 2, CHIP_Y, "CORRE POR DETRÁS", 84, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: la caja-meta grande; la silueta pasa por atrás
        u = t - tm + 0.15
        F.save(); camf(F, zoom=lerp(1.2, 1.05, ease(u / 0.5)), cx=540, cy=1100)
        x = lerp(160, 940, u / 1.6)
        plomero(F, x, PISO, t, u, tam=340, gesto="quieto", cara="feliz", sombra=1.0, camina=1.0)
        meta(F, 560, 1080, t, tam=320, k=back(u / 0.35))
        F.restore()
        chip(F, W / 2, CHIP_Y, "ATRÁS DE LA META", 84, col=ORO, k=back(u / 0.3))

def esc_G(F, t, lt, e):
    ts, tm = tw(6, "silbato"), tw(6, "mundos")
    if t < ts - 0.1:
        # toma 1: aparece la casita con techo de hongo
        atras_fondo(F, t, luz=NAR)
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.8)), cx=540, cy=1080)
        casita(F, 560, PISO, t, tam=480, k=back(lt / 0.4))
        plomero(F, 230, PISO, t, lt, tam=320, gesto="sorpresa", cara="sorpresa", sombra=0.3)
        F.restore()
        chip(F, W / 2, CHIP_Y, "UNA CASITA SECRETA", 80, col=NAR, k=back((lt - 0.05) / 0.3))
    elif t < tm - 0.1:
        # toma 2: el cofre se abre y sale el silbato
        u = t - ts + 0.1
        atras_fondo(F, t, luz=ORO)
        F.save(); camf(F, zoom=lerp(1.0, 1.12, u / 1.5), cx=540, cy=1080)
        cofre(F, 540, PISO, tam=460, t=t, abre=ease((u - 0.15) / 0.4), k=back(u / 0.3))
        sy = lerp(1200, 930, ease((u - 0.4) / 0.5))
        if u > 0.4: silbato(F, 540, sy, t, tam=360, k=back((u - 0.4) / 0.35))
        F.restore()
        if u > 0.5: destellos(F, 540, sy, t, n=12, rad=260, k=ease((u - 0.5) / 0.3), col=ORO)
        chip(F, W / 2, CHIP_Y, "UN SILBATO", 104, col=ORO, k=back(u / 0.3))
    else:
        # toma 3: el silbato suena y los números de mundo vuelan
        u = t - tm + 0.1
        atras_fondo(F, t, luz=ROSA)
        F.c.set_source_rgba(*hx("2A0A3A")[:3], 0.6); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()
        silbato(F, 330, 1080, t, tam=380, k=1.0, rot=-0.35)
        notas(F, 440, 1000, t)
        for n in range(3):
            k = back((u - 0.12 * n) / 0.3)
            x = 640 + n * 150; y = 1180 - n * 110
            if k > 0.02:
                F.c.save(); F.c.translate(x, y); F.c.scale(k, k)
                rrect(F.c, -62, -62, 124, 124, 20); F.c.set_source_rgba(*(CIAN, VERDE, ROSA)[n][:3], 1); F.c.fill(); F.c.restore()
                texto(F.c, str(n + 2 if n < 2 else 8), x, y + 4, 96 * k, (*TINTA[:3], 1))
        chip(F, W / 2, CHIP_Y, "SALTA MUNDOS", 104, col=ROSA, k=back(u / 0.3))

def esc_H(F, t, lt, e):
    tma = tw(7, "mario")
    if t < tma - 0.1:
        # toma 1: el silbato vuelve a brillar y la luz regresa al escenario
        escenario_fondo(F, t, luz=ORO, cortina=ease(lt / 0.4))
        silbato(F, 540, 1080, t, tam=420, k=lerp(1.0, 0.7, ease(lt / 0.6)))
        notas(F, 640, 1000, t)
        parte(F, t)
    else:
        esc_A(F, t, t - tma + 0.1, e, final=True)
        fin = e["fin"]
        if t > fin - 1.3:
            chipb(F, 1590, "PARTE 2 HOY →", 64, col=ORO, k=back((t - fin + 1.3) / 0.3))

def con_parte(fn):
    def g(F, t, lt, e):
        fn(F, t, lt, e)
        if fn not in (esc_A, esc_H): parte(F, t)
    return g

def gesto_m(t):
    if t < ini(1) or ini(4) <= t < tw(4, "caminas") or tw(6, "mundos") <= t < ini(7): return "wow"
    if ini(2) <= t < ini(3) or ini(3) <= t < ini(4): return "duda"
    return "feliz"
usar_gestos(gesto_m)

ESCENAS = {k: con_parte(v) for k, v in {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H}.items()}

def sfx():
    ev = [("boom", 0.02, 0.14), ("pop", 0.4, 0.08, 700), ("whoosh", 1.05, 0.14), ("boom", 1.15, 0.12), ("whoosh", tw(0, "escenario") - 0.05, 0.12)]
    ev += [("whoosh", ini(1), 0.14), ("ding", tw(1, "cuarto"), 0.14, 1175),
           ("pop", ini(2) + 0.1, 0.1, 700), ("pop", ini(2) + 0.22, 0.1, 800), ("pop", ini(2) + 0.34, 0.1, 900), ("whoosh", tw(2, "igual") - 0.1, 0.12),
           ("pop", ini(3) + 0.3, 0.1, 500), ("whoosh", tw(3, "esperas") - 0.1, 0.12)]
    dur = voz[3]["fin"] - tw(3, "esperas") + 0.1
    for n in range(5): ev.append(("pop", tw(3, "esperas") - 0.1 + n * max(0.3, dur / 5), 0.1, 1200 - n * 100))
    ev += [("pew", ini(4), 0.14), ("boom", ini(4) + 0.3, 0.12), ("whoosh", tw(4, "caminas") - 0.1, 0.12), ("buzz", tw(4, "caminas") + 0.2, 0.1),
           ("whoosh", ini(5), 0.16), ("ding", tw(5, "meta"), 0.12, 988),
           ("pop", ini(6) + 0.1, 0.12, 600), ("pop", tw(6, "silbato") + 0.1, 0.12, 800), ("ding", tw(6, "silbato") + 0.5, 0.16, 1568),
           ("whoosh", tw(6, "mundos") - 0.1, 0.12), ("pop", tw(6, "mundos"), 0.1, 900), ("pop", tw(6, "mundos") + 0.12, 0.1, 1000), ("pop", tw(6, "mundos") + 0.24, 0.1, 1100),
           ("ding", ini(7) + 0.2, 0.14, 1318), ("whoosh", tw(7, "mario") - 0.1, 0.12), ("ding", voz[7]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="retro")
