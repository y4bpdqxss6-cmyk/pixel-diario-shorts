"""Short Pixel Diario 2026-12-15 (mañana) — Yoshi no lleva una silla de montar.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-15-1-yoshi-no-lleva-silla.md).
Nada de Yoshi, Mario, logo ni arte de Nintendo: dinosaurio REAL de cuello largo (saurópodo de cuatro patas, naranja con manchas
violeta), "silla" cian, plomero genérico del motor (casco amarillo, overol verde, sin bigote) y tortuga real del motor.
Técnica: PIXEL ART (juego de SNES): motor.RETRO["on"] = True.
Paleta "valle prehistórico": azul noche + naranja + cian; el giro en rojo vino. Música "misterio".
Gancho: una X roja cae sobre la silla desde el cuadro 0, rebota y vuelve a golpear en el s ~1.6.
Subtítulos propios: 3-6 palabras, 76 px, en y 640 sobre caja oscura, palabra actual en cian.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True

SEG = [
 ("A", "Yoshi no lleva una silla de montar en la espalda.", "Yóshi no lleva una silla de montar en la espalda.", 1.02),
 ("B", "Y no es un rumor: lo dijo Nintendo en una entrevista oficial.", "Y no es un rumor: lo dijo Nintendo en una entrevista oficial.", 1.05),
 ("C", "Todos creímos que era para sentar al plomero.", "Todos creímos que era para sentar al plomero.", 1.02),
 ("D", "Tiene borde, tiene otro color… y está justo donde te sientas.", "Tiene borde, tiene otro color... y está justo donde te sientas.", 1.02),
 ("E", "Pero el director del juego insistía una y otra vez: es otra cosa.", "Pero el director del juego insistía una y otra vez: es otra cosa.", 1.0),
 ("F", "Según él, Yoshi es pariente de las tortugas.", "Según él, Yóshi es pariente de las tortugas.", 1.02),
 ("G", "Esa silla… es su caparazón.", "Esa silla... es su caparazón.", 1.0),
 ("H", "O sea, cada vez que te subías, te sentabas en su caparazón.", "O sea, cada vez que te subías, te sentabas en su caparazón.", 1.06),
 ("I", "Por eso Yoshi no lleva una silla de montar en la espalda.", "Por eso Yóshi no lleva una silla de montar en la espalda.", 1.04),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 640, 76, 800
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "se", "le", "lo", "no", "te", "es",
         "su", "sus", "por", "si", "o", "tu", "para", "son", "más", "como", "ahí", "detrás", "atrás", "eso", "él", "sin", "sobre"}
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
        col = (0.35, 0.95, 1, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "YOSHI: NO ES SILLA"
GANCHO["resalta"] = ["SILLA"]
GANCHO["col"] = hx("3FE3FF")

# ---------- paleta "valle prehistórico" ----------
AZ1, AZ2 = hx("060A24"), hx("1B2B6B")
NAR, CIAN, ORO = hx("FF8A2B"), hx("2FD6F5"), hx("FFD447")
VIO, ROJO, TINTA = hx("7A3BD6"), hx("FF2E45"), hx("0A0C14")
VINO1, VINO2 = hx("1A0414"), hx("5E0F33")
CHIP_Y, PISO = 450, 1390
P = motor._pieza

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def fondo(F, t, top=AZ1, bot=AZ2, luz=NAR, sc=0.0, piso=PISO, monte=True):
    """valle prehistórico de bloques: sol bajo, volcán lejano, palmas; sc = desplazamiento al caminar"""
    c = F.c
    c.set_source(lgrad(0, 300, 0, piso, [(0, (*top[:3], 1)), (1, (*bot[:3], 1))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    c.set_source(rgrad(620, piso - 250, 40, 760, [(0, (*luz[:3], 0.30)), (1, (*luz[:3], 0))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    far, mid = motor._mezcla(bot, (1, 1, 1), 0.12), motor._mezcla(bot, top, 0.65)
    if monte:
        for q in range(-1, 4):                                   # volcanes
            x = 200 + q * 620 - (sc * 0.25) % 620
            c.move_to(x - 300, piso); c.line_to(x - 70, piso - 420); c.line_to(x + 70, piso - 420); c.line_to(x + 300, piso); c.close_path()
            c.set_source_rgba(*far, 1); c.fill()
        for q in range(-1, 5):                                   # palmas
            x = 60 + q * 430 - (sc * 0.6) % 430
            c.set_source_rgba(*mid, 1); c.rectangle(x - 14, piso - 300, 28, 300); c.fill()
            for s in (-1, 1):
                for dy in (0, 50):
                    c.move_to(x, piso - 310); c.curve_to(x + s * 60, piso - 380 + dy, x + s * 130, piso - 350 + dy, x + s * 160, piso - 270 + dy)
                    c.curve_to(x + s * 110, piso - 310 + dy, x + s * 50, piso - 320 + dy, x, piso - 290); c.close_path(); c.fill()
    c.set_source_rgba(*hx("2A1440")[:3], 1); c.rectangle(-900, piso, W + 1800, 1200); c.fill()
    c.set_source_rgba(*motor._mezcla(luz, (0, 0, 0), 0.25), 1); c.rectangle(-900, piso - 6, W + 1800, 14); c.fill()
    for q in range(-1, 9):
        x = q * 160 - sc % 160; c.set_source_rgba(*hx("47246A")[:3], 1); c.rectangle(x, piso + 40 + 50 * (q % 2), 70, 16); c.fill()

# ---------- dinosaurio de cuello largo (perfil, mira a la izquierda) con silla/caparazón en el lomo; 1 unidad = 100·s px ----------
def silla(c, u=0.0, base=CIAN, t=0.0, borde=0.0):
    """u 0 = silla de montar; 1 = caparazón con placas. Origen = centro del lomo"""
    b = base[:3]; luz, osc, linea = motor._ob_tonos(b)
    L = lambda a, d: lerp(a, d, u)
    def asiento(cc):
        cc.move_to(L(-1.25, -1.62), L(0.25, 0.42))
        cc.curve_to(L(-1.45, -1.62), L(-0.35, -0.4), L(-1.2, -1.1), L(-0.85, -1.35), L(-0.85, 0.0), L(-0.62, -1.35))
        cc.curve_to(L(-0.55, 0.35), L(-0.12, -1.35), L(0.55, 0.8), L(-0.12, -1.25), L(0.95, 1.05), L(-0.72, -0.95))
        cc.curve_to(L(1.35, 1.45), L(-0.95, -0.6), L(1.5, 1.62), L(-0.3, -0.1), L(1.25, 1.62), L(0.25, 0.42))
        cc.curve_to(0.7, L(0.5, 0.62), -0.7, L(0.5, 0.62), L(-1.25, -1.62), L(0.25, 0.42)); cc.close_path()
    if u < 0.6:                                                  # faldón y correa de la silla
        k = 1 - u / 0.6
        def faldon(cc): motor._pe_traza_rr(-0.55, 0.1, 1.1, 1.25 * k + 0.1, 0.2)(cc)
        P(c, faldon, osc, (-0.55, 0.1, 0.55, 1.4), lw=0.07, brillo=False)
    P(c, asiento, b, (-1.6, L(-0.9, -1.35), 1.6, 0.6), lw=0.08)
    if u > 0.3:                                                  # placas
        a = min(1, (u - 0.3) / 0.5)
        c.save(); c.new_path(); asiento(c); c.clip()
        for px, py, pr in ((0, -0.72, 0.42), (-0.82, -0.4, 0.38), (0.82, -0.4, 0.38), (-0.42, 0.12, 0.34), (0.42, 0.12, 0.34), (-1.3, 0.15, 0.28), (1.3, 0.15, 0.28)):
            c.new_path()
            for i in range(6):
                an = i * math.pi / 3 + math.pi / 6; c.line_to(px + pr * a * math.cos(an), py + pr * a * 0.85 * math.sin(an))
            c.close_path(); c.set_source_rgba(*motor._mezcla(b, (1, 1, 0.9), 0.5), 1); c.fill_preserve(); c.set_source_rgba(*linea, 1); c.set_line_width(0.07); c.stroke()
        c.restore()
    # borde claro de abajo
    c.move_to(L(-1.25, -1.6), L(0.25, 0.42)); c.curve_to(-0.7, L(0.5, 0.62), 0.7, L(0.5, 0.62), L(1.25, 1.6), L(0.25, 0.42))
    c.set_source_rgba(*linea, 1); c.set_line_width(0.32 + 0.1 * borde); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
    c.set_source_rgba(*motor._mezcla((1, 0.96, 0.8), ORO[:3], borde), 1); c.set_line_width(0.17 + 0.1 * borde); c.stroke()

def dino(F, x, y, s=1.0, t=0.0, cara="feliz", camina=0.0, u=0.0, col=NAR, csilla=CIAN, dy=0.0, borde=0.0, pata=0.0, con_silla=True, sube=0.0):
    c = F.c; b = col[:3]; osc = motor._mezcla(b, (0.25, 0.05, 0.2), 0.4); panza = motor._mezcla(b, (1, 0.97, 0.8), 0.65)
    iris = (0.09, 0.07, 0.16); tb = (t + 1.0) % 3.1; parp = 0.1 if tb < 0.13 else 1.0
    S = 100 * s
    motor._ob_sombra(c, x, y, 300 * s * (1 - min(0.5, dy / 500)), 26 * s, 0.9)
    c.save(); c.translate(x, y - dy); c.scale(S, S)
    an = math.sin(t * 9) * 0.28 * camina + pata * math.sin(t * 16) * 0.4
    bob = 0.06 * abs(math.sin(t * 9)) * camina
    def pierna(px, r):
        def f(cc):
            cc.save(); cc.translate(px, -1.55); cc.rotate(r); cc.move_to(-0.42, 0); cc.line_to(0.42, 0)
            cc.curve_to(0.36, 0.7, 0.36, 1.1, 0.44, 1.55); cc.line_to(-0.48, 1.55); cc.curve_to(-0.38, 1.1, -0.36, 0.7, -0.42, 0); cc.close_path(); cc.restore()
        return f
    for px, r in ((-0.85, -an), (1.0, an)): P(c, pierna(px, r), osc, (px - 0.5, -1.55, px + 0.5, 0), lw=0.08, brillo=False)
    c.translate(0, -bob)
    cb = 0.12 * math.sin(t * 2.4)
    def cuerpo(cc):                                              # cola + cuerpo + cuello + cabeza en una sola silueta
        cc.move_to(-1.3, -3.2); cc.curve_to(-0.6, -3.62, 0.8, -3.62, 1.6, -3.0)
        cc.curve_to(2.5, -2.3, 3.1, -1.9, 4.1, -2.1 + cb * 2); cc.curve_to(3.2, -1.35, 2.4, -1.2, 1.7, -1.35)
        cc.curve_to(0.8, -1.0, -0.9, -1.0, -1.6, -1.35); cc.curve_to(-2.3, -1.7, -2.55, -2.6, -2.75, -3.3 + cb)
        cc.curve_to(-2.95, -3.85 + cb, -3.5, -3.65 + cb, -3.95, -3.85 + cb); cc.curve_to(-4.5, -4.1 + cb, -4.4, -4.75 + cb, -3.85, -4.85 + cb)
        cc.curve_to(-3.2, -5.3 + cb, -2.3, -5.1 + cb, -2.1, -4.4 + cb); cc.curve_to(-1.95, -3.8 + cb, -1.8, -3.4, -1.3, -3.2); cc.close_path()
    P(c, cuerpo, b, (-4.5, -5.2, 3.2, -1.0), lw=0.09, brillo=False)
    c.save(); c.new_path(); cuerpo(c); c.clip()
    motor._elipse(-0.1, -1.0, 1.9, 0.62)(c); c.set_source_rgba(*panza, 1); c.fill()
    for px, py, r in ((1.75, -2.45, 0.3), (2.5, -1.95, 0.2), (-2.35, -3.6, 0.2), (-2.15, -2.75, 0.26), (1.95, -1.75, 0.18)):
        c.arc(px, py, r, 0, 6.3); c.set_source_rgba(*VIO[:3], 0.9); c.fill()
    c.restore()
    for px, r in ((-1.15, an), (1.35, -an)): P(c, pierna(px, r), b, (px - 0.5, -1.55, px + 0.5, 0), lw=0.08, brillo=False)
    c.set_source_rgba(*iris, 1); c.arc(-4.1, -4.45 + cb, 0.07, 0, 6.3); c.fill()
    ab = 0.15 if parp < 0.5 else 1.0                             # cara de sprite: ojo grande y boca de un trazo
    R = 0.5 if cara == "sorpresa" else 0.42
    c.save(); c.translate(-3.05, -4.58 + cb); c.scale(1, ab)
    c.arc(0, 0, R + 0.1, 0, 6.3); c.set_source_rgba(*iris, 1); c.fill(); c.arc(0, 0, R, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill()
    c.arc(-0.12, 0.02, 0.17 if cara == "sorpresa" else 0.25, 0, 6.3); c.set_source_rgba(*iris, 1); c.fill(); c.restore()
    c.set_source_rgba(*iris, 1); c.set_line_width(0.12)
    if cara == "sorpresa": motor._elipse(-3.75, -3.98 + cb, 0.16, 0.2)(c); c.fill()
    elif cara == "concentrado": c.move_to(-4.1, -4.0 + cb); c.line_to(-3.35, -4.0 + cb); c.stroke()
    else: c.move_to(-4.15, -4.12 + cb); c.curve_to(-3.9, -3.9 + cb, -3.5, -3.85 + cb, -3.2, -4.02 + cb); c.stroke()
    if con_silla:
        c.translate(0.1, -3.42 - sube); silla(c, u, csilla, t, borde)
    c.restore()

def lomo(s, y=PISO): return y - 342 * s                          # altura del lomo (px)

def jinete(F, x, y, s, t, lt, u=0.0, dy=0.0, cara="feliz", gesto="quieto", camina=0.0, alto=0.0, **k):
    """el plomero va sentado: sus piernas quedan detrás de la silla"""
    persona(F, "plomero", x + 10 * s, lomo(s, y) + 95 - 100 * s * u - dy - alto, tam=380, cara=cara, gesto=gesto, t=t, lt=lt)
    dino(F, x, y, s, t, camina=camina, u=u, dy=dy, **k)

def equis(F, x, y, r, k=1.0, rot=0.0):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for lw, col in ((r * 0.5, TINTA), (r * 0.3, ROJO), (r * 0.08, hx("FF9AA4"))):
        for s in (-1, 1):
            e = 1.07 if lw > r * 0.4 else 1
            c.move_to(-r * s * e, -r * e); c.line_to(r * s * e, r * e)
        c.set_line_width(lw); c.set_source_rgba(*col[:3], 1); c.stroke()
    c.restore()

def flecha(F, x, y, t, col=ORO):
    """flecha grande hacia abajo; (x, y) = punta"""
    y = y - 18 * abs(math.sin(t * 6)); c = F.c
    for g, cc in ((14, TINTA), (0, col)):
        c.move_to(x, y + g); c.line_to(x - 80 - g, y - 90 - g * 0.4); c.line_to(x - 34 - g, y - 90 - g * 0.4); c.line_to(x - 34 - g, y - 190 - g)
        c.line_to(x + 34 + g, y - 190 - g); c.line_to(x + 34 + g, y - 90 - g * 0.4); c.line_to(x + 80 + g, y - 90 - g * 0.4); c.close_path()
        c.set_source_rgba(*cc[:3], 1); c.fill()

def solo_silla(F, x, y, s, t, u=0.0, rot=0.0, col=CIAN):
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(100 * s, 100 * s); silla(c, u, col, t); c.restore()

DX, DS = 590, 0.95

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    t2 = 1.55
    golpe2 = (not final) and lt >= t2
    fondo(F, t, *((VINO1, VINO2, ROJO) if golpe2 else (AZ1, AZ2, NAR)))
    c = F.c
    u = lt - t2 if golpe2 else lt
    sac = 0.025 * math.sin(u * 45) * math.exp(-7 * u) if (golpe2 or lt > 0.3) else 0
    F.save(); camf(F, zoom=1.14 if golpe2 else 1.0, cx=560, cy=1180, rot=sac)
    sal = 4 * 60 * min(1, u / 0.45) * (1 - min(1, u / 0.45)) if golpe2 else 0
    dino(F, DX, PISO, DS, t, cara="sorpresa" if golpe2 else "feliz", dy=sal)
    if final: dyx, k = 0, 1 if lt > 0.25 else back(lt / 0.25)
    elif golpe2: dyx, k = 0, 1.35 - 0.2 * ease(u / 0.15)
    else: dyx, k = cae(lt, 0.0, alto=70, dur=0.4)[0], 1.0
    equis(F, DX + 10, lomo(DS) - 30 - dyx - sal, 118, k, rot=0.06 * math.sin(lt * 5))
    F.restore()
    if not final:
        chipb(F, 1600, "¿ENTONCES QUÉ ES?", 60, col=CIAN, k=back((lt - 2.3) / 0.3))

def esc_B(F, t, lt, e):
    te = tw(1, "entrevista")
    if t < te - 0.1:
        # toma 1: zoom de golpe a la silla + sello
        fondo(F, t, luz=CIAN)
        F.save(); camf(F, zoom=lerp(1.0, 1.55, ease(lt / 0.2)), cx=560, cy=1080)
        dino(F, DX, PISO, DS, t, cara="contento")
        F.restore()
        tn = tw(1, "nintendo") - ini(1)
        chip(F, W / 2, CHIP_Y, "LO DIJO NINTENDO" if lt > tn else "NO ES RUMOR", 88, col=CIAN, k=back((lt - (tn if lt > tn else 0.05)) / 0.25 ))
    else:
        # toma 2: un gancho de grúa jala la silla y se lleva al dinosaurio entero: no se quita
        u = t - te + 0.1
        fondo(F, t, top=hx("0A1E2E"), bot=hx("14606B"), luz=CIAN)
        c = F.c; up = 150 * ease(u / 0.5) + 12 * math.sin(u * 7); y = lomo(0.85) - up - 60
        for lw, col in ((26, TINTA), (12, hx("C8D2E8"))):
            c.set_source_rgba(*col[:3], 1); c.set_line_width(lw); c.move_to(600, 700); c.line_to(600, y - 60); c.stroke()
            c.set_line_width(lw + 10); c.arc(600, y - 20, 42, -math.pi / 2, math.pi * 0.95); c.stroke()
        dino(F, 590, PISO, 0.85, t, cara="sorpresa", dy=up, pata=1.0)
        chip(F, W / 2, CHIP_Y, "ENTREVISTA OFICIAL", 82, col=ORO, k=back(u / 0.3))

def esc_C(F, t, lt, e):
    ts = tw(2, "para")
    s = 0.82
    if t < ts - 0.1:
        # toma 1: la silla sola, gigante, girando como en vitrina
        fondo(F, t, top=hx("120A36"), bot=hx("3A1C7A"), luz=VIO)
        solo_silla(F, 560, 1120 - flota(t, 16), 2.35 * back(lt / 0.35), t, rot=0.1 * math.sin(lt * 4))
        chip(F, W / 2, CHIP_Y, "¿UNA SILLA?", 112, col=ORO, k=back((lt - 0.05) / 0.3))
    else:
        u = t - ts + 0.1
        fondo(F, t, sc=360 * max(0, u - 0.5))
        al = cae(u, 0.0, alto=260, dur=0.4)[0]
        jinete(F, 600, PISO, s, t, u, alto=al, gesto="saluda" if u > 0.5 else "quieto", camina=1.0 if u > 0.5 else 0.0)
        chip(F, W / 2, CHIP_Y, "PARA SENTARSE", 100, col=ORO, k=back(u / 0.3))

def esc_D(F, t, lt, e):
    tc, tj = tw(3, "otro"), tw(3, "justo")
    if t < tc - 0.1:
        fondo(F, t, luz=ORO)
        F.save(); camf(F, zoom=1.75, cx=600, cy=1090)
        dino(F, DX, PISO, DS, t, borde=0.5 + 0.5 * math.sin(lt * 14)); F.restore()
        chip(F, W / 2, CHIP_Y, "TIENE BORDE", 110, col=ORO, k=back((lt - 0.05) / 0.3))
    elif t < tj - 0.25:
        u = t - tc + 0.1
        cs = (CIAN, hx("FF4FB0"), hx("B6FF3B"), CIAN)[min(3, int(u / 0.3))]
        fondo(F, t, top=hx("0C0C2E"), bot=hx("2A1466"), luz=cs)
        F.save(); camf(F, zoom=1.2, cx=600, cy=1150)
        dino(F, DX, PISO, DS, t, csilla=cs); F.restore()
        chip(F, W / 2, CHIP_Y, "OTRO COLOR", 112, col=cs, k=back(u / 0.3))
    else:
        u = t - tj + 0.25
        fondo(F, t, top=hx("0A1E2E"), bot=hx("14606B"), luz=ORO)
        dino(F, DX, PISO, DS, t, cara="contento")
        flecha(F, DX + 10, lomo(DS) - 45 - 500 * (1 - back(u / 0.35)), t)
        chip(F, W / 2, CHIP_Y, "JUSTO DONDE TE SIENTAS", 66, col=ORO, k=back(u / 0.3))

def esc_E(F, t, lt, e):
    ti, to = tw(4, "insistía"), tw(4, "otra", ) if False else tw(4, "cosa") - 0.35
    if t < ti - 0.1:
        # toma 1: corte a fondo vino: cae un letrero "SILLA" y Glitch duda
        fondo(F, t, VINO1, VINO2, ROJO)
        solo_silla(F, 540, 1130, 2.0 * back(lt / 0.3), t, rot=0.05 * math.sin(lt * 6))
        chip(F, W / 2, CHIP_Y, "PERO EL DIRECTOR…", 88, col=hx("FF6A7A"), k=back((lt - 0.05) / 0.3))
        glitch(F, 880, 1390, tam=190, gesto="duda", t=t, lt=lt - 0.3, texto="¿No es?", k=back((lt - 0.3) / 0.35))
    elif t < to:
        # toma 2: "NO" golpea una y otra vez
        u = t - ti + 0.1
        fondo(F, t, hx("2A0206"), hx("8E0A1A"), ROJO)
        n = min(4, 1 + int(u / 0.38)); v = u - 0.38 * (n - 1) if n < 4 else max(0, u - 1.14)
        F.save(); camf(F, zoom=1.0 + 0.1 * math.exp(-8 * v), cx=540, cy=1100, rot=0.03 * math.sin(v * 45) * math.exp(-8 * v))
        solo_silla(F, 540, 1130, 2.0, t)
        F.restore()
        pos = ((540, 1120, 150, 0), (300, 880, 90, -0.2), (800, 890, 90, 0.2), (790, 1340, 90, 0.1))
        for i in range(n): equis(F, pos[i][0], pos[i][1], pos[i][2], 1.0 + (0.5 * (1 - ease(v / 0.12)) if i == n - 1 else 0), pos[i][3])
        chip(F, W / 2, CHIP_Y, "NO. " * min(3, n), 120, col=hx("FF6A7A"), k=1.0)
    else:
        # toma 3: la silla se vuelve silueta negra con "?"
        u = t - to
        fondo(F, t, hx("05060F"), hx("1C1E3C"), CIAN, monte=False)
        solo_silla(F, 560, 1130, 2.2 * back(u / 0.3), t, col=hx("10131F"))
        texto(F.c, "?", 560, 1120, 330, (1, 0.83, 0.28, 1))
        chip(F, W / 2, CHIP_Y, "ES OTRA COSA", 110, col=ORO, k=back(u / 0.3))

def esc_F(F, t, lt, e):
    tp = tw(5, "pariente")
    piso = 1285
    fondo(F, t, top=hx("04201C"), bot=hx("0F6A55"), luz=hx("B6FF3B"), piso=piso)
    def todo(a):
        animal(F, 285, piso, "tortuga", tam=440, t=t, cara="feliz")
        dino(F, 735, piso, 0.66, t, cara="contento")
    if t < tp - 0.1:
        # toma 1: pegado al dinosaurio
        F.save(); camf(F, zoom=1.65, cx=790, cy=1090); todo(0); F.restore()
        chip(F, W / 2, CHIP_Y, "SEGÚN EL DIRECTOR", 84, col=CIAN, k=back((lt - 0.05) / 0.3))
    else:
        # toma 2: la cámara se abre desde la tortuga y los muestra juntos
        u = t - tp + 0.1
        with camara(F, u, desde=2.3, hasta=1.0, centro=(300, 1150), t0=0.25, dur=0.9): todo(1)
        chip(F, W / 2, CHIP_Y, "PARIENTE DE LAS TORTUGAS", 62, col=hx("B6FF3B"), k=back(u / 0.3))

def esc_G(F, t, lt, e):
    tc = tw(6, "caparazón")
    u = t - tc + 0.15
    fondo(F, t, *((hx("0A0A2E"), hx("3A2A9A"), CIAN) if u > 0 else (hx("05060F"), hx("1C1E3C"), CIAN)))
    m = ease(u / 0.45)
    F.save(); camf(F, zoom=1.3 if u < 0 else lerp(1.45, 1.12, ease(u / 0.3)), cx=560, cy=1130, rot=0.02 * math.sin(max(0, u) * 45) * math.exp(-6 * max(0, u)))
    dino(F, 560, PISO, 0.95, t, cara="sorpresa" if u > 0 else "concentrado", u=m, borde=0.5 if u < 0 else 0)
    if 0 < u < 1.2: destellos(F, 570, lomo(0.95) - 40, t, n=12, rad=260, k=1 - u / 1.2, col=CIAN)
    F.restore()
    chip(F, W / 2, CHIP_Y, "ES SU CAPARAZÓN" if u > 0 else "ESA SILLA…", 98 if u > 0 else 112, col=CIAN if u > 0 else ORO, k=back((u if u > 0 else lt) / 0.3))
    if u > 0.1: glitch(F, 890, 1390, tam=185, gesto="sorpresa", t=t, lt=u - 0.1, texto="¡¿Qué?!", k=back((u - 0.1) / 0.35))

def esc_H(F, t, lt, e):
    ts = tw(7, "sentabas")
    if t < ts - 0.1:
        fondo(F, t, sc=420 * lt, luz=ORO)
        jinete(F, 600, PISO, 0.82, t, lt, u=1.0, gesto="saluda", camina=1.0)
        chip(F, W / 2, CHIP_Y, "CADA VEZ QUE SUBÍAS", 82, col=ORO, k=back((lt - 0.05) / 0.3))
    else:
        u = t - ts + 0.1
        fondo(F, t, top=hx("120A36"), bot=hx("3A1C7A"), luz=CIAN)
        F.save(); camf(F, zoom=1.12, cx=600, cy=1390)
        jinete(F, 600, PISO + 60, 0.82, t, u, u=1.0, cara="sorpresa", gesto="quieto", alto=cae(u, 0.0, alto=90, dur=0.35)[0])
        F.restore()
        flecha_k = back((u - 0.35) / 0.3)
        chip(F, W / 2, CHIP_Y, "¡SOBRE SU CAPARAZÓN!", 72, col=CIAN, k=back(u / 0.3))

def esc_I(F, t, lt, e):
    tn = tw(8, "no")
    if t < tn - 0.1:
        # el caparazón vuelve a parecer silla
        fondo(F, t)
        dino(F, DX, PISO, DS, t, u=1 - ease(lt / 0.5))
    else: esc_A(F, t, t - tn + 0.1, e, final=True)

def gesto_m(t):
    if t < ini(1) or ini(6) <= t < ini(7): return "wow"
    if ini(2) <= t < ini(3) or ini(4) <= t < ini(5): return "duda"
    return "feliz"
usar_gestos(gesto_m)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I}

def sfx():
    ti = tw(4, "insistía") - 0.1
    ev = [("whoosh", 0.02, 0.12), ("boom", 0.38, 0.16), ("boom", 1.55, 0.18), ("pop", 2.3, 0.1, 900),
          ("whoosh", ini(1), 0.12), ("ding", tw(1, "nintendo"), 0.13, 1175), ("whoosh", tw(1, "entrevista") - 0.1, 0.12), ("pop", tw(1, "entrevista") + 0.35, 0.1, 500),
          ("pop", ini(2) + 0.1, 0.1, 700), ("boom", tw(2, "para") + 0.3, 0.13),
          ("ding", ini(3) + 0.1, 0.12, 988), ("pop", tw(3, "otro"), 0.1, 800), ("pop", tw(3, "otro") + 0.3, 0.1, 950), ("whoosh", tw(3, "justo") - 0.25, 0.12),
          ("buzz", ini(4) + 0.05, 0.12)]
    ev += [("boom", ti + 0.38 * i, 0.15) for i in range(4)]
    ev += [("whoosh", tw(4, "cosa") - 0.35, 0.12), ("pop", ini(5) + 0.1, 0.1, 700), ("whoosh", tw(5, "pariente") + 0.1, 0.13), ("ding", tw(5, "tortugas"), 0.14, 1318),
           ("boom", tw(6, "caparazón") - 0.1, 0.16), ("ding", tw(6, "caparazón") + 0.2, 0.15, 1568),
           ("pop", ini(7) + 0.1, 0.1, 800), ("boom", tw(7, "sentabas") + 0.25, 0.13), ("boom", tw(8, "no") + 0.05, 0.15)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
