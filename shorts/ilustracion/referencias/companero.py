import sys, math, cairo
sys.path.insert(0,'/home/claude/noticias-bots/shorts')
import motor
from PIL import Image, ImageFilter
import numpy as np
W,H=1800,1000
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def joy(c, cx, cy, s, cara="duda", t=0.0):
    c.save(); c.translate(cx, cy+math.sin(t)*6); c.scale(s,s)
    # sombra en el piso
    c.save(); c.translate(0,175); c.scale(1,0.2); rg=cairo.RadialGradient(0,0,0,0,0,150); rg.add_color_stop_rgba(0,0,0,0,0.5); rg.add_color_stop_rgba(1,0,0,0,0); c.set_source(rg); c.arc(0,0,150,0,7); c.fill(); c.restore()
    # agarraderas (forma de control) - cuerpo
    def cuerpo():
        c.new_path()
        c.move_to(-150,-60); c.curve_to(-150,-110,-110,-120,-60,-110); c.line_to(60,-110); c.curve_to(110,-120,150,-110,150,-60)
        c.curve_to(165,20,175,110,120,120); c.curve_to(85,125,70,70,40,60); c.line_to(-40,60); c.curve_to(-70,70,-85,125,-120,120)
        c.curve_to(-175,110,-165,20,-150,-60); c.close_path()
    cuerpo(); c.set_source_rgb(0.08,0.10,0.18); c.set_line_width(14); c.stroke_preserve()
    lg=cairo.LinearGradient(-150,-120,150,125); lg.add_color_stop_rgb(0,0.55,1.0,0.80); lg.add_color_stop_rgb(1,0.10,0.62,0.55); c.set_source(lg); c.fill()
    # brillo
    c.save(); c.translate(-80,-80); c.rotate(-0.35); c.scale(1,0.45); c.arc(0,0,48,0,7); c.set_source_rgba(1,1,1,0.45); c.fill(); c.restore()
    # cruceta y botones (sin marcas)
    c.set_source_rgb(0.08,0.10,0.18)
    for dx,dy,w,h in ((-120,-28,56,18),(-101,-47,18,56)): rr(c,dx,dy,w,h,5); c.fill()
    for bx,by,col in ((92,-38,(1,0.45,0.55)),(118,-14,(1,0.82,0.3)),(92,10,(0.4,0.7,1))):
        c.arc(bx,by,11,0,7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(0.08,0.10,0.18); c.set_line_width(4); c.stroke()
    # pantalla-cara
    rr(c,-62,-80,124,104,26); c.set_source_rgb(0.08,0.10,0.18); c.fill()
    ink=(0.6,1,0.85)
    def ojo(x,y,r=13):
        c.arc(x,y,r,0,7); c.set_source_rgb(*ink); c.fill(); c.arc(x+4,y-4,4,0,7); c.set_source_rgb(1,1,1); c.fill()
    c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if cara=="duda":
        ojo(-26,-34); ojo(26,-30,11)
        c.move_to(10,-58); c.line_to(42,-52); c.set_source_rgb(*ink); c.stroke()   # ceja levantada
        c.move_to(-42,-58); c.line_to(-12,-62); c.stroke()
        c.move_to(-18,2); c.curve_to(-4,-6,8,6,20,-2); c.stroke()
    elif cara=="wow":
        ojo(-26,-36,15); ojo(26,-36,15)
        c.arc(0,4,11,0,7); c.set_source_rgb(*ink); c.fill()
    else:  # feliz
        c.arc(-26,-34,12,math.pi,0); c.set_source_rgb(*ink); c.stroke(); c.arc(26,-34,12,math.pi,0); c.stroke()
        c.arc(0,-6,18,0.2,math.pi-0.2); c.stroke()
    c.restore()
def burbuja(c,x,y,txt,col):
    c.select_font_face("Inter",0,1); c.set_font_size(36); e=c.text_extents(txt); w=e.x_advance+50
    rr(c,x-w/2,y-50,w,80,30); c.set_source_rgba(1,1,1,0.95); c.fill()
    c.move_to(x-10,y+30); c.line_to(x+10,y+30); c.line_to(x-6,y+56); c.close_path(); c.fill()
    c.move_to(x-e.x_advance/2,y+5); c.set_source_rgb(*col); c.show_text(txt)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
lg=cairo.LinearGradient(0,0,0,H); lg.add_color_stop_rgb(0,0.05,0.04,0.13); lg.add_color_stop_rgb(1,0.11,0.05,0.22); c.set_source(lg); c.paint()
for i in range(1,16):
    z=i/15; y=700+(H-700)*z**2; c.set_source_rgba(0.3,0.55,1,0.15+0.4*z); c.set_line_width(1+2*z); c.move_to(0,y); c.line_to(W,y); c.stroke()
c.select_font_face("Inter",0,1); c.set_font_size(54); c.set_source_rgb(1,1,1); c.move_to(60,95); c.show_text("Compañero de la mascota — propuesta")
c.set_font_size(30); c.set_source_rgba(0.75,0.88,1,1); c.move_to(60,145); c.show_text("Un control de juego con cara: pregunta, duda y se sorprende. Original, sin marcas.")
for i,(cara,txt,col) in enumerate((("duda","¿En serio?",(0.9,0.3,0.4)),("wow","¡NO PUEDE SER!",(0.2,0.45,1)),("feliz","¡Otro secreto!",(0.1,0.6,0.45)))):
    x=1040+i*260 if False else 860+i*330
    joy(c,x,610,0.95,cara,i)
    burbuja(c,x,360 if i!=1 else 290,txt,col)
s.write_to_png("fondo.png")
# mascota del canal a la izquierda
motor.MX,motor.MY,motor.MS=300,520,1.9
F=motor.Fr(); motor.mascota(F,0.9)
m=Image.fromarray(np.ndarray((motor.H,motor.W,4),np.uint8,F.surf.get_data())[:,:,[2,1,0,3]].copy(),"RGBA")
bb=m.getbbox(); m=m.crop(bb)
img=Image.open("fondo.png").convert("RGBA"); img.alpha_composite(m,(300-m.width//2+40,835-m.height))
from PIL import ImageDraw, ImageFont
d=ImageDraw.Draw(img); f=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf",30)
d.text((150,880),"Mascota actual (cuenta el dato)",font=f,fill=(255,210,90))
d.text((830,880),"Compañero nuevo (duda y reacciona)",font=f,fill=(140,255,215))
img.convert("RGB").save("compañero-propuesta.jpg",quality=92)
