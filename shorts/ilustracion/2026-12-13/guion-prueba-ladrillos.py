"""Short Pixel Diario 2026-12-13 (mañana) — Super Mario Bros. convirtió a su gente en ladrillos.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-13-1-super-mario-bros-gente-hecha-ladrillo.md).
Nada de Mario, Toad, Bowser, Peach, bloques "?", logo, tipografía ni arte del manual: pared de ladrillos lila
(no café/naranja), puño con guante genérico, librito genérico, tortuga real de animal() en píxeles (piel azul, concha
lisa sin picos), casitas con techo de hongo amarillo, figuritas sin rasgos, plomero genérico (casco amarillo de obra,
overol verde, sin gorra roja, sin bigote, sin letras) y corona genérica.
Técnica: PIXEL ART en todo el dibujo (juego de NES, regla 4 de ilustración): cada figura es un mapa de bloques.
Paleta "noche lila": azul noche + lila + amarillo (+ cian; rojo solo en el giro). Música "aventura".
Gancho: la pared ya está en pantalla y el ladrillo del centro parpadea y mira a los lados desde el cuadro 0.
Subtítulos propios: 3-6 palabras, 76 px, en y 740 sobre caja oscura, palabra actual en amarillo.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True   # juego de NES: toda la escena en pixel art (regla 4)
_persona_motor = persona

SEG = [
 ("A", "Super Mario Bros. convirtió a su gente en ladrillos.", "Súper Mário Bros. convirtió a su gente en ladrillos.", 1.02),
 ("B", "Sí, como los bloques que rompes a golpes.", "Sí, como los bloques que rompes a golpes.", 1.08),
 ("C", "No es una teoría de fans: lo dice el manual original del juego.", "No es una teoría de fans: lo dice el manual original del juego.", 1.1),
 ("D", "El rey de las tortugas invadió el reino de los hongos…", "El rey de las tortugas invadió el reino de los hongos...", 1.1),
 ("E", "Y convirtió a sus habitantes en piedras, ladrillos… y hasta en plantas.", "Y convirtió a sus habitantes en piedras, ladrillos... y hasta en plantas.", 1.08),
 ("F", "¿Son los mismos ladrillos que rompes? El manual no lo aclara.", "¿Son los mismos ladrillos que rompes? El manual no lo aclara.", 1.08),
 ("G", "Pero dice algo más raro: el héroe no puede romper el hechizo.", "Pero dice algo más raro: el héroe no puede romper el hechizo.", 1.08),
 ("H", "Solo la princesa puede devolverlos a la normalidad.", "Solo la princesa puede devolverlos a la normalidad.", 1.08),
 ("I", "Así que piénsalo antes del próximo golpe: Super Mario Bros. convirtió a su gente en ladrillos.", "Así que piénsalo antes del próximo golpe: Súper Mário Bros. convirtió a su gente en ladrillos.", 1.04),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 740, 76, 800
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "para", "son", "más", "como", "dice", "puede", "hasta", "antes", "mismos"}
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
        col = (1, 0.84, 0.25, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "LOS LADRILLOS ERAN PERSONAS"
GANCHO["resalta"] = ["PERSONAS"]
GANCHO["col"] = hx("FFD23F")

# ---------- paleta ----------
N1, N2 = hx("070A24"), hx("1A1D5E")
LILA, LILA_L, LILA_D, LILA_K = hx("B784FF"), hx("E6D2FF"), hx("6E3FD0"), hx("2A1060")
AMA, AMA_D = hx("FFD23F"), hx("C98A0A")
CIAN = hx("3FE0FF")
ROJO = hx("FF3B4E")
VERDE, VERDE_D = hx("4DDB6A"), hx("1E7A34")
BLANCO = hx("F4F7FF")
TINTA = hx("0C0A16")
PIEL = hx("FFC9A0")
GRIS, GRIS_L, GRIS_D = hx("9AA0B8"), hx("D4D8E8"), hx("525872")
CHIP_Y = 420
PISO = 1290          # base de los objetos (sobre el suelo en perspectiva del motor)

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def flash(F, t, t0, col=(1, 0.95, 0.9), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.8 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

_EST = [(int(np.random.default_rng(3).uniform(0, 90)) * 12, int(np.random.default_rng(100 + i).uniform(0, 70)) * 12, i) for i in range(1)]
_rr = np.random.default_rng(11)
ESTR = [(int(_rr.uniform(0, 90)) * 12, int(_rr.uniform(16, 70)) * 12, _rr.uniform(0, 6.3)) for _ in range(46)]
def fondo(F, t, top=N1, bot=N2, luz=LILA, gx=540, gy=1080):
    """noche de píxeles: degradado en franjas de 24 px (como en una consola vieja) y estrellitas cuadradas que titilan"""
    c = F.c
    for n in range(0, 80):
        y = n * 24; k = min(1, y / 1500)
        col = tuple(lerp(top[i], bot[i], k) for i in range(3))
        c.set_source_rgba(*col, 1); c.rectangle(-900, y, W + 1800, 25); c.fill()
    c.set_source(rgrad(gx, gy, 40, 700, [(0, (*luz[:3], 0.26)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    for x, y, f in ESTR:
        if 300 < y < 820 and 120 < x < 960: continue
        on = 0.5 + 0.5 * math.sin(t * 3 + f)
        c.set_source_rgba(1, 1, 1, 0.25 + 0.6 * on); c.rectangle(x, y, 12, 12); c.fill()

# ---------- pixel art: mapas de bloques ----------
def spr(F, mapa, x, y, P, pal, k=1.0, a=1.0, centro=False, glow=0.0, rot=0.0):
    """dibuja un mapa de caracteres como bloques de P px; (x, y) = base al centro (o centro si centro=True)"""
    if k <= 0.01 or a <= 0.01: return
    h = len(mapa); w = max(len(r) for r in mapa)
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    x0 = -w * P / 2; y0 = -h * P / 2 if centro else -h * P
    por = {}
    for j, row in enumerate(mapa):
        for i, ch in enumerate(row):
            if ch != "." and ch in pal: por.setdefault(ch, []).append((i, j))
    for ch, cel in por.items():
        col = pal[ch]
        for i, j in cel: c.rectangle(x0 + i * P, y0 + j * P, P + 0.6, P + 0.6)
        c.set_source_rgba(*col[:3], a); c.fill()
    c.restore()
    if glow > 0:
        g = F.g; g.save(); g.translate(x, y); g.rotate(rot); g.scale(k, k)
        g.set_source_rgba(*pal.get("y", AMA)[:3], 0.5 * glow * a); g.rectangle(x0, y0, w * P, h * P); g.fill(); g.restore()

def ladrillo(F, x, y, bw=144, bh=72, P=12, col=(LILA, LILA_L, LILA_D, LILA_K), a=1.0, k=1.0, rot=0.0, grietas=0):
    """un ladrillo de píxeles centrado en (x, y): cuerpo, luz arriba-izquierda, sombra abajo-derecha y borde oscuro"""
    base, luz, osc, borde = col
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    x0, y0 = -bw / 2, -bh / 2
    c.set_source_rgba(*borde[:3], a); c.rectangle(x0, y0, bw, bh); c.fill()
    c.set_source_rgba(*base[:3], a); c.rectangle(x0 + P / 2, y0 + P / 2, bw - P, bh - P); c.fill()
    c.set_source_rgba(*luz[:3], a); c.rectangle(x0 + P / 2, y0 + P / 2, bw - P, P); c.fill(); c.rectangle(x0 + P / 2, y0 + P / 2, P, bh - P); c.fill()
    c.set_source_rgba(*osc[:3], a); c.rectangle(x0 + P / 2, y0 + bh - P * 1.5, bw - P, P); c.fill(); c.rectangle(x0 + bw - P * 1.5, y0 + P / 2, P, bh - P); c.fill()
    for n in range(grietas):
        c.set_source_rgba(*borde[:3], a)
        for s in range(3): c.rectangle(x0 + bw * (0.3 + 0.35 * n) + s * P * 0.5, y0 + P + s * P, P, P); c.fill()
    c.restore()

def ojos(F, x, y, t, P=12, abre=1.0, mira=None, susto=False):
    """dos ojitos de píxel: miran a los lados a saltos y parpadean"""
    c = F.c
    if mira is None: mira = (-1, 0, 1, 0)[int(t / 0.7) % 4]
    parp = ((t + 1.3) % 2.6) < 0.12
    for sx in (-1, 1):
        ex = x + sx * 3 * P
        if parp or abre < 0.3:
            c.set_source_rgba(*TINTA[:3], 1); c.rectangle(ex - P, y, 2 * P, P * 0.6); c.fill(); continue
        tam = 3 if susto else 2
        c.set_source_rgba(*TINTA[:3], 1); c.rectangle(ex - tam * P / 2 - P / 2, y - tam * P / 2 - P / 2, tam * P + P, tam * P + P); c.fill()
        c.set_source_rgba(1, 1, 1, 1); c.rectangle(ex - tam * P / 2, y - tam * P / 2, tam * P, tam * P); c.fill()
        c.set_source_rgba(*TINTA[:3], 1); c.rectangle(ex - P / 2 + mira * P * (0.5 if tam == 2 else 0.9), y - P / 2, P, P); c.fill()

# pared: 7 columnas, filas de 72 px; el ladrillo de los ojitos va centrado en x 540, fila 2
PARED_Y0, PARED_FILAS = 880, 4
def pared(F, t, hueco=False, ojitos=True, susto=False, tiembla=0.0, a=1.0):
    for fila in range(PARED_FILAS):
        y = PARED_Y0 + fila * 72 + 36
        off = 0 if fila % 2 == 1 else 72
        for n in range(-1, 8):
            x = 108 + n * 144 - off
            esp = (fila == 3 and abs(x - 540) < 1)
            if esp and hueco:
                F.c.set_source_rgba(0.02, 0.01, 0.05, a); F.c.rectangle(x - 72, y - 36, 144, 72); F.c.fill(); continue
            if esp: continue
            ladrillo(F, x, y, a=a, grietas=1 if (fila * 7 + n) % 5 == 0 else 0)
    if not hueco:
        x, y = 540, PARED_Y0 + 3 * 72 + 36
        dx = tiembla * 6 * math.sin(t * 60)
        sc = 1.0 + 0.04 * math.sin(t * 5)
        ladrillo(F, x + dx, y, bw=216, bh=108, a=a, k=sc, col=(hx("D8248E"), hx("FF7CC8"), hx("7A0E5A"), TINTA))
        if ojitos: ojos(F, x + dx, y + 4, t, P=18, susto=susto)

GUANTE = [".kkkkkkkk.",
          "kwwkwwkwwk",
          "kwwkwwkwwk",
          "kkkkkkkkkk",
          "kwwwwwwwwk",
          "kwwwwwwwgk",
          ".kwwwwwggk",
          "..kcccck..",
          "..kcccck..",
          "..kcccck.."]
PAL_G = {"k": TINTA, "w": BLANCO, "g": hx("B8C0DC"), "c": CIAN}

LIBRO_CERRADO = ["kkkkkkkkkkkk",
                 "kccccccccccl",
                 "kcyyyyyyyycl",
                 "kcccccccccl.",
                 "kcwwwwwwwwcl",
                 "kcwwwwwwwwcl",
                 "kcccccccccl.",
                 "kccccccccccl",
                 "kccccccccccl",
                 "kccccccccccl",
                 "kccccccccccl",
                 "kkkkkkkkkkkk"]

def libro(F, x, y, t, abre=1.0, k=1.0, pagina="ladrillo", marca=0.0):
    """librito genérico de píxeles; abre 0 = cerrado (tapa cian), 1 = abierto en dos páginas"""
    if k <= 0.01: return
    c = F.c; P = 12
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    if abre < 0.5:
        sx = 1 - abre * 2
        c.save(); c.translate(x, y); c.scale(max(0.05, sx), 1); c.translate(-x, -y)
        spr(F, LIBRO_CERRADO, x, y, 30, {"k": TINTA, "c": CIAN, "l": hx("1FA0C0"), "y": AMA, "w": BLANCO})
        c.restore()
    else:
        p = (abre - 0.5) * 2
        pw, ph = 336, 432
        # tapas
        c.set_source_rgba(*TINTA[:3], 1); c.rectangle(x - pw * p - 24, y - ph - 24, pw * p * 2 + 48, ph + 36); c.fill()
        c.set_source_rgba(*CIAN[:3], 1); c.rectangle(x - pw * p - 12, y - ph - 12, pw * p * 2 + 24, ph + 12); c.fill()
        for lado in (-1, 1):
            x0 = x if lado > 0 else x - pw * p
            c.set_source_rgba(*hx("FFF3D6")[:3], 1); c.rectangle(x0, y - ph, pw * p, ph - 12); c.fill()
            c.set_source_rgba(*hx("D9C9A6")[:3], 1); c.rectangle(x - 12, y - ph, 24, ph - 12); c.fill()
            if p > 0.9 and lado < 0:
                for r in range(9):
                    ww = (pw - 72) * (0.55 + 0.45 * ((r * 37) % 10) / 10)
                    c.set_source_rgba(*hx("8A7F96")[:3], 1); c.rectangle(x0 + 36, y - ph + 48 + r * 40, ww, 14); c.fill()
                if marca > 0:   # renglón marcado en amarillo
                    c.set_source_rgba(*AMA[:3], 0.75 * marca); c.rectangle(x0 + 24, y - ph + 154, pw - 48, 40); c.fill()
                    c.set_source_rgba(*hx("8A7F96")[:3], 1); c.rectangle(x0 + 36, y - ph + 168, pw - 90, 14); c.fill()
            if p > 0.9 and lado > 0:
                cx_, cy_ = x0 + pw / 2, y - ph / 2 - 10
                if pagina == "ladrillo":
                    ladrillo(F, cx_, cy_ - 30, bw=192, bh=96, P=12)
                    ojos(F, cx_, cy_ - 28, t, P=12)
                    texto(c, "= GENTE", cx_, cy_ + 110, 46, (*TINTA[:3], 1))
                elif pagina == "?":
                    texto(c, "?", cx_, cy_, 300, (*LILA_D[:3], 1))
    c.restore()

PERSONA = ["..kk..",
           ".kffk.",
           ".kffk.",
           "..kk..",
           ".kbbk.",
           "kbbbbk",
           "kbbbbk",
           ".kbbk.",
           ".k..k.",
           ".k..k."]
PIEDRA = ["..kkkk..",
          ".kgLggk.",
          "kgLggggk",
          "kggggdgk",
          "kgggddgk",
          ".kkkkkk."]
PLANTA = ["...v...",
          "..vVv..",
          "...v...",
          ".v.v.v.",
          "..vVv..",
          "...v...",
          ".v.v.v.",
          "..vVv..",
          "...v...",
          "...v..."]
PAL_P = {"k": TINTA, "f": PIEL, "g": GRIS, "L": GRIS_L, "d": GRIS_D, "v": VERDE, "V": hx("A6FF8A")}
COLS_P = [hx("FF7AB8"), hx("3FE0FF"), hx("FFB13F")]

def persona(F, x, y, n, k=1.0, salto=0.0, tiembla=0.0, t=0.0):
    pal = dict(PAL_P, b=COLS_P[n % 3])
    spr(F, PERSONA, x + tiembla * 5 * math.sin(t * 50 + n), y - salto, 26, pal, k=k)

def forma(F, x, y, n, que, k=1.0):
    """lo que queda de la persona n: 'piedra', 'ladrillo' o 'planta'"""
    if que == "piedra": spr(F, PIEDRA, x, y, 28, PAL_P, k=k)
    elif que == "ladrillo": ladrillo(F, x, y - 60, bw=192, bh=120, k=k)
    elif que == "planta": spr(F, PLANTA, x, y, 28, PAL_P, k=k)

CASA = ["....yyyyyy....",
        "..yyywyyyyyy..",
        ".yyyyyyyywyyy.",
        "yywyyyyyyyyyyy",
        "yyyyyywyyyyywy",
        "kkkkkkkkkkkkkk",
        "...kbbbbbbk...",
        "...kbbddbbk...",
        "...kbbddbbk...",
        "...kbbddbbk..."]
PAL_C = {"y": AMA, "w": BLANCO, "k": TINTA, "b": hx("F2E6D0"), "d": LILA_D}

PLOMERO = ["....hhhh....",
           "..hhhhhhhh..",
           ".hhhhhhhhhh.",
           "...ffffff...",
           "...fkffkf...",
           "...ffffff...",
           "....ffff....",
           "..wwggggww..",
           ".wwwggggwww.",
           ".ff.gggg.ff.",
           "....gggg....",
           "...gg..gg...",
           "...gg..gg...",
           "..kkk..kkk.."]
PAL_PL = {"h": AMA, "f": PIEL, "k": TINTA, "w": hx("E8ECF8"), "g": VERDE}

CORONA = ["y...y...y",
          "yy.yyy.yy",
          "yyyyyyyyy",
          "yyryycyry",
          "yyyyyyyyy"]
PAL_CO = {"y": AMA, "r": ROJO, "c": CIAN}

def x_roja(F, x, y, r, k):
    if k <= 0.01: return
    for cc, w, al in ((F.c, 52, 1), (F.g, 70, 0.7)):
        cc.save(); cc.translate(x, y); cc.scale(k, k)
        cc.set_source_rgba(*ROJO[:3], al); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_SQUARE)
        cc.move_to(-r, -r); cc.line_to(r, r); cc.move_to(r, -r); cc.line_to(-r, r); cc.stroke(); cc.restore()

def etiqueta(F, x, y, txt, col, k, size=72, tcol=TINTA):
    chip(F, x, y, txt, size, col=col, k=k)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    tz = tw(0, "gente") if not final else 1e9
    if t < tz:
        fondo(F, t)
        z = lerp(1.0, 1.06, ease(lt / 2.5)); cy = 1080
    else:
        # toma 2 del gancho: zoom fuerte al ladrillo de los ojitos, fondo más rosa
        fondo(F, t, top=hx("12062A"), bot=hx("4A1460"), luz=hx("FF6FCB"))
        z = lerp(1.06, 1.55, ease((t - tz) / 0.35)); cy = lerp(1080, 1140, ease((t - tz) / 0.35))
    F.save(); camf(F, zoom=z, cx=540, cy=cy)
    pared(F, t, tiembla=max(0.0, resorte(lt, 0.0, 4, 3)) if not final else 0.0)
    F.restore()
    if final:
        # el puño baja y se va: el bucle queda igual que el cuadro 0
        p = ease(lt / 0.6)
        spr(F, GUANTE, 540, lerp(1400, 2150, p), 16, PAL_G)

def esc_B(F, t, lt, e):
    tg = tw(1, "golpes")
    fondo(F, t, luz=CIAN)
    if t < tg - 0.05:
        # toma 1: el puño sube hacia el ladrillo de los ojitos (que se asusta)
        p = ease(lt / max(0.3, tg - ini(1) - 0.05))
        F.save(); camf(F, zoom=lerp(0.85, 1.25, p), cx=540, cy=1130)
        pared(F, t, susto=p > 0.4, tiembla=p * 0.6)
        spr(F, GUANTE, 540, lerp(1600, 1336, p), 16, PAL_G)
        F.restore()
        chip(F, W / 2, CHIP_Y, "ESTE BLOQUE", 96, col=AMA, k=back((lt - 0.1) / 0.3))
    else:
        # toma 2: ¡crac! el ladrillo se parte en 4 y caen con gravedad
        u = t - tg
        F.save(); camf(F, zoom=1.25, cx=540, cy=1130, rot=0.02 * math.exp(-6 * u) * math.sin(u * 50))
        pared(F, t, hueco=True)
        spr(F, GUANTE, 540, 1336 + 40 * ease(u / 0.3), 16, PAL_G)
        for n, (dx, vx, rv) in enumerate(((-36, -170, -1.6), (36, 160, 1.4), (-36, -60, 0.8), (36, 90, -1.1))):
            y_ini = 1110 + (n // 2) * 42
            dy, ax, ay = cae(u, 0.0, alto=1310 - y_ini, dur=0.5)
            ladrillo(F, 540 + dx + vx * min(1, u / 0.8), 1310 - dy - 18, bw=84, bh=42, rot=rv * min(1, u / 0.8))
            if n == 0: ojos(F, 540 + dx + vx * min(1, u / 0.8), 1310 - dy - 18, t, P=8, mira=(-1, 1)[int(t / 0.15) % 2])
        F.restore()
        if u < 0.6: chispa(F, 540, 1080, u / 0.6, col=AMA, n=14)
        flash(F, t, tg, d=0.14)
        chip(F, W / 2, CHIP_Y, "¡CRAC!", 120, col=ROJO, k=back(u / 0.25))

def esc_C(F, t, lt, e):
    tm = tw(2, "manual")
    fondo(F, t, top=hx("0A0620"), bot=hx("2A1460"), luz=AMA)
    if t < tm - 0.1:
        # toma 1: los pedazos en el suelo con ojitos mareados; "¿teoría de fans?" se tacha
        F.save(); camf(F, zoom=lerp(1.35, 1.2, ease(lt / 1.0)), cx=540, cy=1150)
        for n, (x, rot) in enumerate(((370, -1.6), (700, 1.4), (480, 0.8), (630, -1.1))):
            ladrillo(F, x, 1280, bw=96, bh=48, rot=rot * 0.3)
            if n == 0: ojos(F, x, 1280, t, P=10, mira=(-1, 1)[int(t / 0.2) % 2])
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "¿TEORÍA DE FANS?", CIAN, back((lt - 0.05) / 0.3), size=84)
        tno = tw(2, "fans") + 0.15
        if t > tno:
            u = t - tno; k = back(u / 0.25)
            F.c.save(); F.c.translate(W / 2, 1000); F.c.rotate(-0.12); F.c.scale(k, k)
            rrect(F.c, -190, -100, 380, 200, 20); F.c.set_source_rgba(*ROJO[:3], 1); F.c.fill()
            texto(F.c, "NO", 0, 8, 150, (1, 1, 1, 1)); F.c.restore()
    else:
        # toma 2: cae el librito, rebota y se abre: en la página, el ladrillo con ojitos
        u = t - tm + 0.1
        dy, ax, ay = cae(u, 0.0, alto=500, dur=0.45)
        ab = ease((u - 0.7) / 0.5)
        F.save(); camf(F, zoom=lerp(1.0, 1.06, u / 3), cx=540, cy=1080)
        libro(F, 540, PISO - dy, t, abre=ab)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "EL MANUAL", AMA, back(u / 0.3), size=100)

def esc_D(F, t, lt, e):
    tr = tw(3, "reino")
    fondo(F, t, top=hx("060A20"), bot=hx("173062"), luz=CIAN)
    S = 520; s = S / 2.3
    if t < tr - 0.1:
        # toma 1: entra la tortuga con corona, caminando
        x = lerp(1250, 600, ease(lt / 1.1))
        F.save(); camf(F, zoom=lerp(1.12, 1.0, ease(lt / 1.2)), cx=600, cy=1100)
        animal(F, x, PISO, "tortuga", tam=S, col="cielo", cara="concentrado", t=t, pixel=12)
        hx_ = x + 0.08 * s - 1.0 * s; hy_ = PISO - s * 0.56 - 0.28 * s
        spr(F, CORONA, hx_, hy_ - 10 + 6 * math.sin(t * 6), 14, PAL_CO)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "EL REY TORTUGA", CIAN, back((lt - 0.1) / 0.3), size=90)
    else:
        # toma 2: el pueblito de casas-hongo y la tortuga que llega
        u = t - tr + 0.1
        F.save(); camf(F, zoom=lerp(1.0, 1.05, u / 2), cx=540, cy=1100)
        for n, (x, kk) in enumerate(((330, 1.0), (560, 1.15), (790, 0.95))):
            spr(F, CASA, x, PISO - 20 + 8 * resorte(u, 0.1 * n + 0.5, 6, 4), 16, PAL_C, k=kk * back((u - 0.1 * n) / 0.35))
        x = lerp(1350, 1010, ease(u / 1.2))
        animal(F, x, PISO + 40, "tortuga", tam=420, col="cielo", cara="concentrado", t=t, pixel=12)
        s2 = 420 / 2.3
        spr(F, CORONA, x + 0.08 * s2 - 1.0 * s2, PISO + 40 - s2 * 0.84 - 10, 12, PAL_CO)
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "INVASIÓN", ROJO, back(u / 0.3), size=110)

XS = (320, 560, 800)
def esc_E(F, t, lt, e):
    tp, tl, tpl = tw(4, "piedras"), tw(4, "ladrillos"), tw(4, "plantas")
    fondo(F, t, top=hx("12062A"), bot=hx("3A1470"), luz=LILA)
    c = F.c
    hitos = (tp, tl, tpl); quees = ("piedra", "ladrillo", "planta")
    F.save(); camf(F, zoom=lerp(1.0, 1.08, lt / 4), cx=560, cy=1120)
    for n, x in enumerate(XS):
        th = hitos[n] - 0.1
        if t < th:
            tb_ = 5 * math.sin(t * 50 + n) if t > th - 0.6 else 0.0
            _persona_motor(F, "civil", x + tb_, PISO, tam=400, col=(hx("FF7A5C"), hx("2EC5E6"), hx("FFC23A"))[n], cara="sorpresa" if t > th - 0.6 else "feliz",
                           gesto="sorpresa" if t > th - 0.6 else "quieto", t=t, lt=t - (th - 0.6), k=back((lt - 0.08 * n) / 0.35), piel=("clara", "morena", "media")[n])
        else:
            forma(F, x, PISO, n, quees[n], k=back((t - th) / 0.3))
            if t - th < 0.5: chispa(F, x, PISO - 100, (t - th) / 0.5, col=AMA, n=12)
    F.restore()
    for n in range(3):
        th = hitos[n] - 0.1
        trazo(F, 1000, 320 + 520, XS[n], PISO - 100, (t - th + 0.25) / 0.25, col=AMA)
        flash(F, t, th, col=(0.9, 0.85, 1), d=0.12)
    ya = sum(1 for h in hitos if t >= h - 0.1)
    txt = ("¡UN HECHIZO!", "PIEDRA", "PIEDRA · LADRILLO", "PIEDRA · LADRILLO · PLANTA")[ya]
    tult = ini(4) if ya == 0 else hitos[ya - 1] - 0.1
    etiqueta(F, W / 2, CHIP_Y, txt, (AMA, GRIS_L, LILA, VERDE)[ya], back((t - tult) / 0.25), size=(96, 100, 84, 64)[ya])

def esc_F(F, t, lt, e):
    tm = tw(5, "manual")
    if t < tm - 0.1:
        # toma 1: regresa la pared; un "?" gigante sobre el ladrillo de los ojitos
        fondo(F, t, top=hx("05081C"), bot=hx("14204A"), luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.25, 1.1, ease(lt / 1.2)), cx=540, cy=1080)
        pared(F, t, susto=True)
        F.restore()
        k = back((lt - 0.2) / 0.35)
        if k > 0.02:
            F.c.save(); F.c.translate(540, 980 + 10 * math.sin(t * 4)); F.c.rotate(0.12 * math.sin(t * 3)); F.c.scale(k, k)
            texto(F.c, "?", 0, 0, 300, (*AMA[:3], 1)); F.c.restore()
        glitch(F, 870, 1330, tam=200, gesto="duda", t=t, lt=lt - 0.4, texto="¿En serio?", k=back((lt - 0.3) / 0.35))
        etiqueta(F, W / 2, CHIP_Y, "¿LOS MISMOS?", AMA, back((lt - 0.05) / 0.3), size=100)
    else:
        # toma 2: el manual abierto con un "?" en la página
        u = t - tm + 0.1
        fondo(F, t, top=hx("0A0620"), bot=hx("2A1460"), luz=AMA)
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(u / 0.5)), cx=540, cy=1080)
        libro(F, 540, PISO, t, abre=1.0, pagina="?")
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "NO LO ACLARA", CIAN, back(u / 0.3), size=96)

def esc_G(F, t, lt, e):
    th = tw(6, "héroe")
    if t < th - 0.1:
        # toma 1: el cambio más fuerte: fondo rojo y un renglón del manual se marca
        fondo(F, t, top=hx("2A0008"), bot=hx("7A0A1E"), luz=AMA)
        F.save(); camf(F, zoom=lerp(1.0, 1.3, ease(lt / 1.2)), cx=360, cy=1000)
        libro(F, 540, PISO, t, abre=1.0, marca=ease((lt - 0.3) / 0.4))
        F.restore()
        etiqueta(F, W / 2, CHIP_Y, "ALGO MÁS RARO", AMA, back((lt - 0.05) / 0.3), size=96)
    else:
        # toma 2: el plomero genérico con una X encima
        u = t - th + 0.1
        fondo(F, t, top=hx("1A0006"), bot=hx("5A0818"), luz=ROJO)
        F.save(); camf(F, zoom=lerp(1.1, 1.0, ease(u / 0.5)), cx=540, cy=1100)
        _persona_motor(F, "plomero", 500, PISO + 20, tam=500, cara="triste", gesto="quieto", t=t, lt=u, k=back(u / 0.35))
        ladrillo(F, 840, PISO - 48, bw=144, bh=96, k=back((u - 0.15) / 0.3))
        ojos(F, 840, PISO - 46, t)
        F.restore()
        x_roja(F, 540, 1080, 190, back((u - 0.45) / 0.3))
        etiqueta(F, W / 2, CHIP_Y, "ÉL NO PUEDE", ROJO, back(u / 0.3), size=104)

def esc_H(F, t, lt, e):
    td = tw(7, "devolverlos")
    fondo(F, t, top=hx("120428"), bot=hx("3C0E6A"), luz=AMA)
    c = F.c
    if t < td - 0.1:
        # toma 1: sube una corona brillando
        k = back(lt / 0.4)
        y = lerp(1300, 1080, ease(lt / 0.8)) + 10 * math.sin(t * 3)
        spr(F, CORONA, 540, y, 40, PAL_CO, k=k, glow=0.6)
        destellos(F, 540, y - 100, t, n=12, rad=260, k=k, col=AMA)
        glitch(F, 870, 1330, tam=200, gesto="sorpresa", t=t, lt=lt - 0.4, texto="¡NO PUEDE SER!", k=back((lt - 0.3) / 0.35))
        etiqueta(F, W / 2, CHIP_Y, "SOLO LA PRINCESA", AMA, back((lt - 0.05) / 0.3), size=88)
    else:
        # toma 2: las formas vuelven a ser figuritas y brincan
        u = t - td + 0.1
        spr(F, CORONA, 540, 1000 + 8 * math.sin(t * 3), 22, PAL_CO, glow=0.4)
        for n, x in enumerate(XS):
            tn = 0.15 * n
            if u < tn + 0.2:
                forma(F, x, PISO, n, ("piedra", "ladrillo", "planta")[n])
            else:
                _persona_motor(F, "civil", x, PISO, tam=400, col=(hx("FF7A5C"), hx("2EC5E6"), hx("FFC23A"))[n], cara="feliz", gesto="festeja",
                               t=t, lt=u - tn - 0.2, k=back((u - tn - 0.2) / 0.3), piel=("clara", "morena", "media")[n])
            if 0 < u - tn - 0.2 < 0.5: chispa(F, x, PISO - 100, (u - tn - 0.2) / 0.5, col=AMA, n=10)
        etiqueta(F, W / 2, CHIP_Y, "VUELVEN A SER GENTE", VERDE, back(u / 0.3), size=80)

def esc_I(F, t, lt, e):
    ts = tw(8, "super")
    tg = tw(8, "golpe")
    if t < ts - 0.1:
        # toma 1: el puño sube otra vez… y se detiene justo antes
        fondo(F, t, luz=CIAN)
        p = ease(lt / max(0.3, tg - ini(8)))
        alto = t > tg
        F.save(); camf(F, zoom=lerp(1.0, 1.2, p), cx=540, cy=1080)
        pared(F, t, susto=True, tiembla=0.5 if alto else 0.0)
        spr(F, GUANTE, 540 + (4 * math.sin(t * 60) if alto else 0), lerp(1600, 1400, p), 16, PAL_G)
        F.restore()
        if alto: etiqueta(F, W / 2, CHIP_Y, "¡ALTO!", ROJO, back((t - tg) / 0.25), size=120)
        else: etiqueta(F, W / 2, CHIP_Y, "OTRO GOLPE…", AMA, back((lt - 0.05) / 0.3), size=96)
    else:
        esc_A(F, t, t - ts + 0.1, e, final=True)

def gesto_ladrillo(t):
    if t < ini(1) or tw(1, "golpes") <= t < ini(2) or ini(4) <= t < ini(5) or ini(6) <= t < ini(7): return "wow"
    if ini(2) <= t < tw(2, "manual") or ini(5) <= t < ini(6): return "duda"
    return "feliz"
usar_gestos(gesto_ladrillo)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I}

def sfx():
    ev = [("boom", 0.02, 0.14), ("whoosh", tw(0, "gente") - 0.05, 0.12), ("pop", 0.3, 0.1, 900), ("pop", 1.0, 0.08, 1100), ("pop", 1.7, 0.08, 900)]
    ev += [("whoosh", ini(1), 0.14), ("whoosh", tw(1, "rompes"), 0.12), ("boom", tw(1, "golpes"), 0.2), ("pop", tw(1, "golpes") + 0.5, 0.12, 500),
           ("pop", tw(1, "golpes") + 0.7, 0.1, 450),
           ("whoosh", ini(2), 0.12), ("buzz", tw(2, "fans") + 0.15, 0.12), ("whoosh", tw(2, "manual") - 0.1, 0.14),
           ("boom", tw(2, "manual") + 0.35, 0.12), ("ding", tw(2, "manual") + 0.8, 0.14, 1175),
           ("whoosh", ini(3), 0.12), ("pop", tw(3, "reino"), 0.12, 600), ("pop", tw(3, "reino") + 0.1, 0.12, 700), ("pop", tw(3, "reino") + 0.2, 0.12, 800),
           ("pew", tw(4, "piedras") - 0.2, 0.14), ("boom", tw(4, "piedras"), 0.1), ("pew", tw(4, "ladrillos") - 0.2, 0.14), ("boom", tw(4, "ladrillos"), 0.1),
           ("pew", tw(4, "plantas") - 0.2, 0.14), ("boom", tw(4, "plantas"), 0.1),
           ("whoosh", ini(5), 0.12), ("pop", ini(5) + 0.3, 0.12, 700), ("whoosh", tw(5, "manual") - 0.1, 0.12),
           ("boom", ini(6), 0.16), ("ding", ini(6) + 0.4, 0.12, 988), ("whoosh", tw(6, "héroe") - 0.1, 0.14), ("buzz", tw(6, "héroe") + 0.35, 0.16),
           ("ding", ini(7) + 0.2, 0.16, 1568), ("pop", tw(7, "devolverlos") + 0.1, 0.12, 800), ("pop", tw(7, "devolverlos") + 0.25, 0.12, 950),
           ("pop", tw(7, "devolverlos") + 0.4, 0.12, 1100),
           ("whoosh", ini(8), 0.12), ("boom", tw(8, "golpe"), 0.12), ("whoosh", tw(8, "super") - 0.1, 0.12), ("ding", voz[8]["fin"] - 0.4, 0.16, 1318)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")
