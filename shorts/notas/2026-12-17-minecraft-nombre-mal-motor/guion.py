"""Short Pixel Diario 2026-12-17 (mañana) — Minecraft escribe MAL su nombre (Parte 1). Serie minecraft-nombres 1/2.
Guion de la cola (pixel-diario-shorts/shorts/cola/2026-12-17-1-minecraft-nombre-mal-escrito.md).
Nada del logo, la letra, la piedra gris ni personajes de Minecraft: cubos redondeados de colores vivos con la tipografía del canal.
Técnica NORMAL (juego moderno). Paleta azul noche + cubos de colores, rojo solo para las dos letras cambiadas.
Ejecutar: python3 guion.py [--test t1 t2 ...]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Minecraft escribe mal su propio nombre, y casi nadie lo nota.", "Máincraft escribe mal su propio nombre, y casi nadie lo nota.", 1.06),
 ("B", "Léelo otra vez, despacio. No dice Minecraft: dice Minceraft.", "Léelo otra vez, despacio. No dice Máincraft: dice Mínceraft.", 1.04),
 ("C", "La C y la E cambiaron de lugar. Todo lo demás está igualito.", "La ce y la e cambiaron de lugar. Todo lo demás está igualito.", 1.08),
 ("D", "Pero no es un error: alguien lo puso ahí a propósito.", "Pero no es un error: alguien lo puso ahí a propósito.", 1.06),
 ("E", "Hasta Guinness lo anotó: es la pantalla de inicio más rara del juego.", "Hasta Guínes lo anotó: es la pantalla de inicio más rara del juego.", 1.08),
 ("F", "¿Qué tan rara? Sale una vez… de cada diez mil.", "¿Qué tan rara? Sale una vez... de cada diez mil.", 1.05),
 ("G", "Ábrelo una vez al día, y te tocaría verla cada 27 años.", "Ábrelo una vez al día, y te tocaría verla cada veintisiete años.", 1.07),
 ("H", "Así que fíjate bien: Minecraft escribe mal su propio nombre.", "Así que fíjate bien: Máincraft escribe mal su propio nombre.", 1.06),
]
preparar(SEG)
motor.SUBS["claves"] = ["despacio", "minceraft", "lugar", "igualito", "error", "propósito", "guinness", "rara", "mil", "27", "bien", "mal"]
GANCHO["texto"] = "MINECRAFT ESCRIBE MAL SU NOMBRE"
GANCHO["resalta"] = ["MAL"]
GANCHO["y"] = 545

AMA, ROJO, BLA, CIAN, LIMA = hx("FFE53B"), hx("FF2E4D"), hx("FFFFFF"), hx("3FE3FF"), hx("6BF178")
TINTA = hx("120818")
CHIP_Y, PISO = 450, 1270
LETRAS = "MINCERAFT"
COLS = ["FF8A1F", "FFC61A", "8A5BFF", "FF2E4D", "FF2E4D", "12B8D8", "3B82FF", "FF4FB0", "19B86A"]

# ---------- dibujos propios ----------
def liso(F, arriba, abajo):
    c = F.c; c.set_source(lgrad(0, 250, 0, 1500, [(0, hx(arriba)), (1, hx(abajo))])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()

def rayos(F, x, y, t, col, a=0.16, n=14):
    c = F.c; c.save(); c.translate(x, y); c.rotate(t * 0.35)
    for i in range(n):
        an = i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, 1700, an, an + math.pi / n); c.close_path()
    c.set_source_rgba(*col[:3], a); c.fill(); c.restore()

def cubo(F, x, y, s, letra, col, rot=0.0, sx=1.0, sy=1.0, brillo=0.0, a=1.0):
    """cubo redondeado de color vivo con una letra del canal; (x, y) = centro, s = lado"""
    if s <= 1: return
    c = F.c; base = hx(col) if isinstance(col, str) else col
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s * sy)
    if a < 1: c.push_group()
    osc = motor._mezcla(base, (0.05, 0, 0.1), 0.5)
    rrect(c, -0.5, -0.42, 1.0, 1.02, 0.17); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(0.07); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*osc, 1); c.fill()
    motor._pieza(c, lambda q: rrect(q, -0.5, -0.52, 1.0, 1.0, 0.17), base, (-0.5, -0.52, 0.5, 0.48), lw=0.03)
    font(c, 0.8); e = c.text_extents(letra)
    c.move_to(-e.x_advance / 2, 0.27); c.text_path(letra); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(0.13); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
    if brillo > 0:
        g = F.g; g.save(); g.translate(x, y); g.rotate(rot); g.scale(s * sx, s * sy); rrect(g, -0.56, -0.58, 1.12, 1.16, 0.2); g.set_source_rgba(*base[:3], 0.8 * brillo); g.set_line_width(0.1); g.stroke(); g.restore()

def pos(i, s=172, paso=182, y1=945, y2=1135):
    return (540 + (i - 2) * paso, y1) if i < 5 else (540 + (i - 5 - 1.5) * paso, y2)

def nombre(F, t, s=172, tiembla=0.0, salta=1.0, resalte=0.0, otros=None, dx=0, y1=945, y2=1135, paso=182, alza=None):
    for i, L in enumerate(LETRAS):
        x, y = pos(i, s, paso, y1, y2); malo = i in (3, 4)
        b = salta * 26 * abs(math.sin(t * 4.2 + i * 0.55)); r = 0.05 * salta * math.sin(t * 3 + i)
        if malo and tiembla: x += tiembla * 9 * math.sin(t * 47 + i * 2); r += tiembla * 0.13 * math.sin(t * 31 + i)
        col = COLS[i] if malo or otros is None else otros
        z = 1 + (0.13 * resalte if malo else 0)
        if alza is not None: q = max(0, 1 - abs(alza - i) / 0.9); b += 46 * q; z += 0.12 * q
        cubo(F, x + dx, y - b, s * z, L, col, rot=r, brillo=(resalte * (0.6 + 0.4 * math.sin(t * 9)) if malo else 0))

def lapiz(F, x, y, L, rot, col="FF2E4D"):
    """lápiz genérico; (x, y) = punta"""
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(L, L)
    motor._pieza(c, lambda q: rrect(q, 0.2, -0.085, 0.66, 0.17, 0.02), hx(col), (0.2, -0.085, 0.86, 0.085), lw=0.014)
    motor._pieza(c, lambda q: rrect(q, 0.85, -0.085, 0.13, 0.17, 0.05), hx("FF9BC8"), (0.85, -0.085, 0.98, 0.085), lw=0.014, brillo=False)
    motor._pieza(c, lambda q: (q.move_to(0, 0), q.line_to(0.21, -0.085), q.line_to(0.21, 0.085), q.close_path()), hx("FFD9A0"), (0, -0.085, 0.21, 0.085), lw=0.014, brillo=False)
    c.move_to(0, 0); c.line_to(0.075, -0.03); c.line_to(0.075, 0.03); c.close_path(); c.set_source_rgba(*hx(col)); c.fill(); c.restore()

def garabato(F, x, y, rx, ry, p):
    """óvalo rojo a mano alrededor de las dos letras"""
    if p <= 0.01: return (x + rx, y)
    c = F.c; n = max(2, int(60 * min(1, p))); pts = []
    for i in range(n + 1):
        an = -0.5 + 2 * math.pi * 1.08 * i / 60; k = 1 + 0.05 * i / 60 + 0.015 * math.sin(i * 0.9)
        pts.append((x + rx * k * math.cos(an), y + ry * k * math.sin(an)))
    for w, col in ((30, TINTA), (17, BLA)):
        c.new_path(); [c.line_to(*q) for q in pts]; c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col[:3], 1); c.stroke()
    return pts[-1]

def lupa(F, x, y, r, rot=0.75):
    c = F.c; c.save(); c.translate(x, y); c.save(); c.rotate(rot)
    motor._pieza(c, lambda q: rrect(q, r * 1.02, -r * 0.14, r * 0.95, r * 0.28, r * 0.12), hx("FF8A1F"), (r, -r * 0.14, r * 2, r * 0.14), lw=r * 0.05)
    c.restore(); c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(0.6, 0.95, 1, 0.16); c.fill_preserve()
    c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(r * 0.27); c.stroke_preserve(); c.set_source_rgba(*hx("EAF2FF")[:3], 1); c.set_line_width(r * 0.15); c.stroke()
    c.arc(0, 0, r * 0.76, -2.5, -1.8); c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(r * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()

def monitor(F, x, y, w, t, k=1.0):
    """pantalla de computadora genérica con las 9 letras; (x, y) = base"""
    if k <= 0.01: return
    c = F.c; h = w * 0.62; F.save()
    for q in F.both(): q.translate(x, y); q.scale(k, k); q.translate(-x, -y)
    motor._pieza(c, lambda q: rrect(q, x - w * 0.09, y - h * 0.22, w * 0.18, h * 0.2, 8), hx("8C93C8"), (x - w * 0.09, y - h * 0.22, x + w * 0.09, y), lw=8, brillo=False)
    motor._pieza(c, lambda q: rrect(q, x - w * 0.22, y - h * 0.08, w * 0.44, h * 0.08, 14), hx("A9B0E0"), (x - w * 0.22, y - h * 0.08, x + w * 0.22, y), lw=8, brillo=False)
    yt = y - h * 1.2
    motor._pieza(c, lambda q: rrect(q, x - w / 2, yt, w, h, 34), hx("D7DCFF"), (x - w / 2, yt, x + w / 2, yt + h), lw=10, brillo=False)
    rrect(c, x - w / 2 + 28, yt + 28, w - 56, h - 56, 18); c.set_source(lgrad(0, yt, 0, yt + h, [(0, hx("2A1466")), (1, hx("0E6E8C"))])); c.fill()
    s = w * 0.148
    nombre(F, t, s=s, dx=x - 540, y1=yt + h * 0.35, y2=yt + h * 0.67, paso=s * 1.07, salta=0.25, resalte=1)
    F.restore()

def calendario(F, x, y, w, t, dia, vel=1.0):
    """calendario de pared: hojas que vuelan; (x, y) = centro"""
    c = F.c; h = w * 1.02
    if vel:
        for j in range(5):
            u = (t * 2.2 + j / 5) % 1; c.save(); c.translate(x + (j % 2 * 2 - 1) * 620 * u, y - 60 - 330 * math.sin(u * 2.6) + 260 * u * u); c.rotate((j % 2 * 2 - 1) * 2.4 * u)
            s = w * 0.36; rrect(c, -s / 2, -s / 2, s, s, 12); c.set_source_rgba(1, 1, 1, 1 - u * 0.6); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1 - u * 0.6); c.set_line_width(6); c.stroke()
            rrect(c, -s / 2, -s / 2, s, s * 0.25, 12); c.set_source_rgba(*ROJO[:3], 1 - u * 0.6); c.fill(); c.restore()
    rrect(F.g, x - w / 2, y - h / 2, w + 28, h + 28, 34); F.g.set_source_rgba(0, 0, 0, 1); F.g.fill()
    for j in range(3): rrect(c, x - w / 2 + 14 * (2 - j), y - h / 2 + 14 * (2 - j), w, h, 34); c.set_source_rgba(*hx("C9CDEB" if j < 2 else "FFFFFF")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(9); c.stroke()
    motor._pieza(c, lambda q: rrect(q, x - w / 2, y - h / 2, w, h * 0.25, 34), hx("FF2E4D"), (x - w / 2, y - h / 2, x + w / 2, y - h / 4), lw=7, brillo=False)
    for dx in (-0.25, 0.25): rrect(c, x + dx * w - 13, y - h / 2 - 34, 26, 76, 13); c.set_source_rgba(*hx("EAF2FF")); c.fill_preserve(); c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(7); c.stroke()
    texto(c, "DÍA", x, y - h * 0.36, w * 0.17, BLA)
    tx = f"{dia:,}"; texto(c, tx, x, y + h * 0.12, w * (0.46 if len(tx) < 4 else 0.31 if len(tx) < 6 else 0.27), TINTA)

COLN, FILN = 125, 80      # 125 x 80 = 10,000 cubitos de verdad
def muro(F, t, u):
    """de un solo cubo rojo al muro completo de 10,000"""
    c = F.c; cel = 7.2; x0, y0 = 540 - COLN * cel / 2, 735; ir, jr = 71, 36
    rx, ry = x0 + (ir + .5) * cel, y0 + (jr + .5) * cel
    z = math.exp(math.log(46) * (1 - eio(u))); m = min(1, (z - 1) / 8)
    cx, cy = lerp(rx, 540, m), lerp(ry, 1000, m)                        # el rojo queda al centro mientras está cerca
    pt = lambda i, j: (cx + (x0 + i * cel - rx) * z, cy + (y0 + j * cel - ry) * z)
    L = cel * z * 0.8
    i0, i1 = max(0, int(ir - 620 / (cel * z) - 2)), min(COLN, int(ir + 620 / (cel * z) + 3)); j0, j1 = max(0, int(jr - 1100 / (cel * z) - 2)), min(FILN, int(jr + 1000 / (cel * z) + 3))
    if z < 1.6: i0, j0, i1, j1 = 0, 0, COLN, FILN
    for tono in (0, 1):
        for j in range(j0, j1):
            for i in range(i0, i1):
                if (i, j) == (ir, jr) or (i * 7 + j * 13) % 3 == 0 and tono or (i * 7 + j * 13) % 3 and not tono: continue
                px, py = pt(i, j)
                if L > 14: rrect(c, px, py, L, L, L * 0.16)
                else: c.rectangle(px, py, L, L)
        c.set_source_rgba(*(hx("8FA6FF") if not tono else hx("DDE4FF"))[:3], 1); c.fill()
    c.set_source(lgrad(0, 0, 0, 640, [(0, (0.02, 0.03, 0.14, 0.95)), (0.5, (0.02, 0.03, 0.14, 0.75)), (1, (0.02, 0.03, 0.14, 0))])); c.rectangle(-200, -200, W + 400, 840); c.fill()
    px, py = pt(ir, jr); qx, qy = px + L / 2, py + L / 2
    if L > 40: cubo(F, qx, qy, L, "?", "FF2E4D", brillo=1)
    else:
        s = max(L, 15); c.rectangle(qx - s / 2, qy - s / 2, s, s); c.set_source_rgba(*ROJO[:3], 1); c.fill()
        r = 52 + 9 * math.sin(t * 8)
        for w, col in ((22, TINTA), (12, ROJO)): c.arc(qx, qy, r, 0, 6.3); c.set_source_rgba(*col[:3], 1); c.set_line_width(w); c.stroke()
        F.g.arc(qx, qy, r, 0, 6.3); F.g.set_source_rgba(*ROJO[:3], 0.8); F.g.set_line_width(12); F.g.stroke()
    return (i1 - i0) * (j1 - j0)

def parte(F): chip(F, 880, 143, "PARTE 1/2", 40, col=AMA, k=1.0, glow=0.5)

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    escenario(F, t, "circuito", piso=PISO)
    u = lt - 1.45
    nombre(F, t if not final else lt, tiembla=0 if final else (1 if u > 0 else 0), resalte=0 if final else ease(u / 0.3) * (u > 0))
    if u <= 0 or final:
        lapiz(F, 862 + 16 * math.sin(lt * 7), 1235 + 12 * math.cos(lt * 7), 310, 1.0)
    else:
        px, py = garabato(F, 813, 935, 198, 122, min(1, u / 0.7)); lapiz(F, px, py, 330, 0.75)
    parte(F)

def esc_B(F, t, lt, e):
    tn, td = tw(1, "no") - 0.08, tw(1, "minceraft") - 0.12
    if t < tn:
        # la lupa recorre los cubos; cada uno salta al pasar
        liso(F, "1B0B4A", "6A1FB8"); rayos(F, 540, 1040, t, CIAN, 0.10)
        u = min(1, lt / max(0.1, tn - e["ini"])); q = lerp(-0.6, 8.6, u)
        nombre(F, t, salta=0.15, alza=q)
        i = min(8, max(0, int(round(q)))); x, y = pos(i); x2, y2 = pos(min(8, i + 1))
        lupa(F, lerp(x, x2, 0), y - 30, 128)
        chip(F, W / 2, CHIP_Y, "9 LETRAS", 104, col=CIAN, k=back(lt / 0.3))
    elif t < td:
        u = t - tn; liso(F, "3A0616", "8E1230"); rayos(F, 813, 945, t, AMA, 0.10)
        nombre(F, t, salta=0.1, resalte=1, tiembla=0.6, otros="54507A")
        chip(F, W / 2, CHIP_Y, "POSICIÓN 4 Y 5", 90, col=AMA, k=back(u / 0.3))
    else:
        u = t - td; liso(F, "0B2A5A", "0FA3B8"); rayos(F, 540, 1040, t, BLA, 0.12)
        z = 1 + 0.16 * math.exp(-6 * u)
        F.save(); [(q.translate(540, 1040), q.scale(z, z), q.translate(-540, -1040)) for q in F.both()]
        nombre(F, t, salta=0.9, resalte=1); F.restore()
        chip(F, W / 2, CHIP_Y, "LETRA POR LETRA", 84, col=AMA, k=back(u / 0.3))
    parte(F)

def esc_C(F, t, lt, e):
    tt, ti = tw(2, "todo") - 0.08, tw(2, "igualito") - 0.1
    if t < tt:
        escenario(F, t, "bosque", piso=PISO)
        tc = tw(2, "cambiaron") - 0.15; u = t - tc
        # E-C (bien) -> C-E (mal): se cruzan en el aire, ida; y otra vez al final
        p = eio(u / 0.65); arco = math.sin(math.pi * max(0, min(1, u / 0.65)))
        for L, xa, xb, s in (("E", 330, 750, -1), ("C", 750, 330, 1)):
            x = lerp(xa, xb, p); y = 1040 + s * 165 * arco - (12 * abs(math.sin(t * 5 + xa)))
            cubo(F, x, y, 350 * entra(lt, 0, 0.2), L, "FF2E4D" if L == "C" else "FF8A1F", rot=s * 0.35 * arco * (1 if L == "E" else -1), brillo=arco)
        chip(F, W / 2, CHIP_Y, "SOLO EN PC (JAVA)", 78, col=CIAN, k=back((lt - 0.1) / 0.3))
    else:
        u = t - tt; liso(F, "04352E", "12A26B"); rayos(F, 540, 1040, t, BLA, 0.08)
        nombre(F, t, salta=0.2)
        n = 0
        for j, i in enumerate((0, 1, 2, 5, 6, 7, 8)):
            k = back((u - 0.1 - j * 0.14) / 0.22)
            if k <= 0.02: continue
            n += 1; x, y = pos(i); c = F.c; c.save(); c.translate(x + 52, y + 62); c.scale(k, k)
            c.arc(0, 0, 37, 0, 6.3); c.set_source_rgba(*TINTA[:3], 1); c.fill(); c.arc(0, 0, 30, 0, 6.3); c.set_source_rgba(*hx("19D46A")[:3], 1); c.fill()
            c.move_to(-14, 1); c.line_to(-3, 12); c.line_to(15, -11); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
        chip(F, W / 2, CHIP_Y, f"{n} DE 9 BIEN", 100, col=LIMA, k=back(u / 0.3))
    parte(F)

def esc_D(F, t, lt, e):
    ta, tp = tw(3, "alguien") - 0.1, tw(3, "propósito") - 0.25
    if t < ta:
        # de golpe, todo oscuro: una linterna encuentra las dos letras
        liso(F, "03030C", "0A0A22")
        x = 540 + 260 * math.sin(lt * 3.4 - 1.4); F.c.set_source(rgrad(x, 935, 30, 430, [(0, (1, 0.92, 0.5, 0.75)), (0.6, (1, 0.85, 0.4, 0.35)), (1, (1, 0.8, 0.3, 0))])); F.c.paint()
        cubo(F, 385, 935, 270, "C", "FF2E4D", rot=-0.08 + 0.04 * math.sin(t * 5)); cubo(F, 700, 935, 270, "E", "FF2E4D", rot=0.08 + 0.04 * math.cos(t * 5))
        chip(F, W / 2, CHIP_Y, "HAY UN CULPABLE", 76, col=ROJO, k=back((lt - 0.1) / 0.3))
    else:
        u = t - ta; escenario(F, t, "oficina", piso=PISO)
        z = t - tp; b = 1 if z < 0 else 0
        persona(F, "civil", 330, 1285, tam=500, col=hx("19B86A"), cara="feliz", gesto="apunta" if z < 0 else "festeja", mira=1, t=t, lt=u if z < 0 else z)
        p = eio(u / 0.7); arco = math.sin(math.pi * min(1, max(0, u / 0.7)))
        cubo(F, lerp(905, 690, p), 905 - 60 * arco, 200, "C", "FF2E4D", rot=0.5 * arco, brillo=1); cubo(F, lerp(690, 905, p), 905 + 60 * arco, 200, "E", "FF2E4D", rot=-0.5 * arco, brillo=1)
        chip(F, W / 2, CHIP_Y, "BROMA DEL ESTUDIO" if z >= 0 else "A ESCONDIDAS", 78, col=AMA, k=back((u if z < 0 else z) / 0.3))
    glitch(F, 830, 1600, tam=262, gesto="duda", gesto2="sorpresa", t=t, lt=lt - 0.05)
    parte(F)

def esc_E(F, t, lt, e):
    tp, tr = tw(4, "pantalla") - 0.12, tw(4, "rara") - 0.25
    if t < tp:
        liso(F, "2A0E5E", "7A2BD6"); rayos(F, 540, 1000, t, AMA, 0.16)
        dy, ax, ay = cae(lt, 0, alto=560, dur=0.42)
        F.save(); [(q.translate(540, 1290), q.scale(ax, ay), q.translate(-540, -1290)) for q in F.both()]
        trofeo(F, 540, 1290 - dy, tam=430, t=t); F.restore()
        if lt > 0.5: destellos(F, 540, 1060, t, n=14, rad=400, k=min(1, (lt - 0.5) / 0.3))
        chip(F, W / 2, CHIP_Y, "RÉCORD 2015", 108, col=AMA, k=back((lt - 0.25) / 0.3))
    else:
        u = t - tp; escenario(F, t, "oficina", x=500, piso=PISO)
        monitor(F, 540, 1310, 800, t, k=back(u / 0.3))
        if t > tr:
            v = t - tr; k = back(v / 0.25); trofeo(F, 890, 1330, tam=250, t=t, k=k)
            chip(F, W / 2, CHIP_Y, "NÚMERO 1", 108, col=AMA, k=k)
        else: chip(F, W / 2, CHIP_Y, "MENÚ PRINCIPAL", 90, col=CIAN, k=back(u / 0.3))
    parte(F)

def esc_F(F, t, lt, e):
    ts, tm = tw(5, "sale") - 0.1, tw(5, "de") - 0.15
    if t < ts:
        liso(F, "FF5A1F", "C21C34"); rayos(F, 540, 1010, t, BLA, 0.14)
        z = 1 + 0.06 * math.sin(t * 8)
        cubo(F, 540, 1010, 430 * z * entra(lt, 0, 0.22), "?", "FF2E4D", rot=0.12 * math.sin(t * 6))
    else:
        u = t - ts; liso(F, "050A24", "101C55")
        d = max(0.8, e["fin"] - ts - 0.9)
        n = muro(F, t, (u - 0.35) / d)
        if u < 0.45: n = 1
        if n > 1: chip(F, W / 2, CHIP_Y, f"{n:,} CUBOS" if n < 10000 else "0.01 %", 108 if n < 10000 else 130, col=CIAN if n < 10000 else AMA)
        else: chip(F, W / 2, CHIP_Y, "1 CUBO ROJO", 100, col=ROJO, k=back(u / 0.25))
    parte(F)

def esc_G(F, t, lt, e):
    tt, tv = tw(6, "te") - 0.1, tw(6, "27") - 0.1
    tot = tv - e["ini"]
    if t < tt:
        liso(F, "083A5E", "12A6C8"); rayos(F, 540, 1000, t, BLA, 0.12)
        calendario(F, 540, 975, 430, t, 1 + int(lt * 9) if lt < 1 else int(10 * math.exp(3.2 * (lt - 1))))
        chip(F, W / 2, CHIP_Y, "HAZ LA CUENTA", 88, col=AMA, k=back((lt - 0.1) / 0.3))
    else:
        u = t - tt; escenario(F, t, "desierto", x=900 * u, piso=PISO)
        v = min(1, u / max(0.2, tv - tt)); ya = t >= tv
        pelo = "cafe" if v < 0.4 else "gris" if v < 0.95 else "blanco"
        persona(F, "civil", 300, 1285, tam=480, col=hx("FF7A5C"), pelo=pelo, cara="sorpresa" if ya else "confundido" if v > 0.4 else "feliz", gesto="sorpresa" if ya else "quieto", camina=0 if ya else 1, t=t, lt=(t - tv) if ya else u)
        calendario(F, 745, 945, 350, t, 10000 if ya else int(lerp(1500, 9900, v)), vel=0 if ya else 1)
        chip(F, W / 2, CHIP_Y, "EN PROMEDIO", 100, col=CIAN, k=back(u / 0.3))
    glitch(F, 830, 1600, tam=265, gesto="sorpresa", gesto2="feliz", t=t, lt=lt - 0.05)
    parte(F)

def esc_H(F, t, lt, e):
    tm = tw(7, "minecraft") - 0.1
    if t < tm:
        liso(F, "5A0A20", "E3263C"); rayos(F, 540, 1010, t, AMA, 0.14)
        cubo(F, 330, 1010, 330, "C", "FF2E4D", rot=0.06 * math.sin(t * 9)); cubo(F, 750, 1010, 330, "E", "FF2E4D", rot=-0.06 * math.sin(t * 9))
        lupa(F, lerp(250, 760, eio(lt / max(0.2, tm - e["ini"]))), 1000, 215)
    else:
        esc_A(F, t, t - tm, e, final=True)
        chipb(F, 1590, "PARTE 2 HOY →", 64, col=AMA, k=back((t - (e["fin"] - 1.2)) / 0.3))
        return
    parte(F)

def gesto_m(t):
    if t < tw(0, "casi") or tw(1, "minceraft") - 0.1 <= t < ini(2) or tw(5, "de") <= t < ini(6) or t >= tw(6, "27") and t < ini(7): return "wow"
    if ini(1) <= t < tw(1, "no") or ini(3) <= t < tw(3, "propósito") or ini(5) <= t < tw(5, "de"): return "duda"
    return "feliz"
usar_gestos(gesto_m)
ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H}

def sfx():
    return [("boom", 0.04, 0.16), ("tecla", 1.5, 0.2), ("whoosh", 1.6, 0.12), ("boom", tw(1, "no") - 0.08, 0.14), ("magia", tw(1, "minceraft") - 0.1, 0.2),
            ("whoosh", tw(2, "cambiaron") - 0.1, 0.18), ("boom", tw(2, "cambiaron") + 0.5, 0.12)] + [("tecla", tw(2, "todo") + 0.05 + 0.14 * j, 0.16) for j in range(7)] + [
            ("buzz", ini(3), 0.1), ("whoosh", tw(3, "alguien"), 0.15), ("boom", ini(4) + 0.42, 0.2), ("magia", tw(4, "rara") - 0.2, 0.16),
            ("whoosh", tw(5, "de") - 0.2, 0.2)] + [("tecla", ini(6) + 0.1 + 0.16 * j, 0.14) for j in range(8)] + [("boom", tw(6, "27") - 0.1, 0.16), ("magia", tw(7, "minecraft") - 0.1, 0.14)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")
