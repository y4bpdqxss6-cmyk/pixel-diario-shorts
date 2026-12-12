import sys, math
sys.path.insert(0,'/home/claude/noticias-bots/shorts')
import motor, cairo, numpy as np
from PIL import Image, ImageFilter
# --- mascota grande ---
motor.MX, motor.MY, motor.MS = 540, 600, 3.2
F = motor.Fr()
try:
    motor.mascota(F, 0.9)
except Exception as e:
    print("err", e)
a = np.ndarray((motor.H, motor.W, 4), np.uint8, F.surf.get_data())[:, :, [2,1,0,3]].copy()
g = np.ndarray((motor.H, motor.W, 4), np.uint8, F.gs.get_data())[:, :, [2,1,0,3]].copy()
m = Image.fromarray(a, "RGBA"); gl = Image.fromarray(g, "RGBA").filter(ImageFilter.GaussianBlur(14))
bb = m.getbbox(); print("bbox", bb)
# --- fondo del banner ---
W,H = 2560,1440
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
lg = cairo.LinearGradient(0,0,0,H); lg.add_color_stop_rgb(0,0.05,0.04,0.13); lg.add_color_stop_rgb(1,0.10,0.05,0.22)
c.set_source(lg); c.paint()
# suelo de baldosas neon en perspectiva
hor = 760; cx = W/2
for i in range(1,24):
    z = i/23.0
    y = hor + (H-hor)*(z**2.2)
    c.set_source_rgba(0.25,0.55,1.0,0.25+0.5*z); c.set_line_width(1+3*z); c.move_to(0,y); c.line_to(W,y); c.stroke()
for k in range(-30,31):
    c.set_source_rgba(0.85,0.35,1.0,0.35); c.set_line_width(2)
    c.move_to(cx+k*18, hor); c.line_to(cx+k*260, H); c.stroke()
# brillo de horizonte
rg = cairo.RadialGradient(cx,hor,0,cx,hor,1100); rg.add_color_stop_rgba(0,0.95,0.3,0.9,0.35); rg.add_color_stop_rgba(1,0,0,0,0)
c.set_source(rg); c.paint()
# estrellas/pixeles
import random; random.seed(3)
for _ in range(160):
    x,y = random.uniform(0,W), random.uniform(0,hor-40); r=random.choice([3,4,6])
    c.set_source_rgba(0.6,0.85,1,random.uniform(0.2,0.8)); c.rectangle(x,y,r,r); c.fill()
s.write_to_png("fondo.png")
bg = Image.open("fondo.png").convert("RGBA")
# textos con PIL? usamos cairo toy text con Inter
c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
def txt(t, size, y, col, x=None, glow=None):
    c.set_font_size(size); e = c.text_extents(t); xx = (W-e.width)/2 - e.x_bearing if x is None else x
    if glow:
        for w,al in ((14,0.15),(8,0.25),(4,0.4)):
            c.move_to(xx,y); c.text_path(t); c.set_source_rgba(*glow,al); c.set_line_width(w); c.stroke()
    c.move_to(xx,y); c.set_source_rgba(*col); c.show_text(t)
# zona segura central 1546x423 -> x 507..2053, y 508..931
txt("TU PIXEL DIARIO", 112, 670, (1,1,1,1), x=1020, glow=(0.3,0.8,1.0))
txt("Un secreto de videojuegos cada día", 54, 765, (1,0.84,0.35,1), x=1024)
txt("2 Shorts diarios  ·  Series lunes y jueves", 40, 845, (0.75,0.9,1,1), x=1026)
s.write_to_png("texto.png")
img = Image.open("texto.png").convert("RGBA")
mc = m.crop(bb); gc = gl.crop((bb[0]-40,bb[1]-40,bb[2]+40,bb[3]+40))
hgt = 420; sc = hgt/mc.height
mc = mc.resize((int(mc.width*sc), hgt), Image.LANCZOS); gc = gc.resize((int(gc.width*sc), int(gc.height*sc)), Image.LANCZOS)
px, py = 560, 505
img.alpha_composite(gc, (px-int(40*sc), py-int(40*sc)))
img.alpha_composite(mc, (px, py))
img.convert("RGB").save("banner.jpg", quality=92)
img.convert("RGB").resize((1280,720)).save("preview.jpg", quality=85)
