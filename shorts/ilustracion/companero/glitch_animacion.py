import math, cairo, numpy as np, subprocess, random
S=720; FPS=30; T=6.0; N=int(T*FPS)
INK=(0.07,0.07,0.14)
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def cont(c,w=10): c.set_source_rgb(*INK); c.set_line_width(w); c.stroke_preserve()
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def fondo():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); c=cairo.Context(s)
    g=cairo.LinearGradient(0,0,0,S); g.add_color_stop_rgb(0,0.05,0.04,0.13); g.add_color_stop_rgb(1,0.12,0.05,0.24); c.set_source(g); c.paint()
    for i in range(1,14):
        z=i/13; y=520+(S-520)*z**2; c.set_source_rgba(0.3,0.55,1,0.15+0.4*z); c.set_line_width(1+2*z); c.move_to(0,y); c.line_to(S,y); c.stroke()
    return np.ndarray((S,S,4),np.uint8,s.get_data()).copy()
BG=fondo()
def ojo(c,x,y,r,abre,mx,my):
    if abre<0.15:
        c.move_to(x-r,y); c.line_to(x+r,y); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); return
    c.save(); c.translate(x,y); c.scale(1,abre); c.arc(0,0,r,0,7); c.restore()
    c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(x+mx,y+my,r*0.5*min(1,abre+0.2),0,7); c.set_source_rgb(*INK); c.fill()
    c.arc(x+mx+r*0.2,y+my-r*0.25,r*0.17,0,7); c.set_source_rgb(1,1,1); c.fill()
def burbuja(c,x,y,t,a):
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(0.6+0.4*a,0.6+0.4*a)
    c.select_font_face("Inter",0,1); c.set_font_size(40); e=c.text_extents(t); w=e.x_advance+44
    rr(c,-w/2,-40,w,70,26); c.set_source_rgba(1,1,1,0.96*a); c.fill()
    c.move_to(-12,30); c.line_to(10,30); c.line_to(-16,56); c.close_path(); c.fill()
    c.move_to(-e.x_advance/2,8); c.set_source_rgba(0.9,0.25,0.55,a); c.show_text(t); c.restore()
random.seed(4)
PIX=[(random.uniform(-1,1),random.uniform(-1,0.6),random.choice([14,18,24]),random.random()<0.5) for _ in range(14)]
frames=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{S}x{S}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","glitch-animacion.mp4"],stdin=subprocess.PIPE)
for f in range(N):
    t=f/FPS
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); c=cairo.Context(s)
    # estado
    bob=math.sin(t*3.2)*8
    blink=0.1 if (0.95<t<1.08 or 4.0<t<4.12) else 1.0
    duda=ease((t-1.4)/0.3)*(1-ease((t-2.4)/0.2))
    sorp=ease((t-2.6)/0.12)*(1-ease((t-3.6)/0.4))
    feliz=ease((t-3.9)/0.3)
    salto= -abs(math.sin((t-3.9)*6))*30*(1-ease((t-4.6)/0.4)) if t>3.9 else 0
    tilt=0.12*duda - 0.05*sorp
    explota=ease((t-2.6)/0.25)*(1-ease((t-3.3)/0.6))
    cx,cy=S/2,350+bob+salto
    # sombra
    c.save(); c.translate(S/2,560); c.scale(1,0.18); g=cairo.RadialGradient(0,0,0,0,0,140); g.add_color_stop_rgba(0,0,0,0,0.5); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.arc(0,0,140,0,7); c.fill(); c.restore()
    c.save(); c.translate(cx,cy); c.rotate(tilt); sc=1+0.08*sorp; c.scale(sc,1/sc if sorp>0 else 1)
    # pies
    for x in (-45,45):
        rr(c,x-22,105,44,48,12); c.set_source_rgb(0.45,0.12,0.7); c.fill_preserve(); cont(c,7); c.new_path()
    # antena
    c.move_to(-40,-70); c.curve_to(-50,-120,-90,-120-20*sorp,-95,-150-25*sorp); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.arc(-95,-152-25*sorp,12+4*sorp,0,7); c.set_source_rgb(0.3,1,0.95); c.fill_preserve(); cont(c,5); c.new_path()
    # cuerpo
    rr(c,-95,-70,190,180,34); g=cairo.LinearGradient(-95,-70,95,110); g.add_color_stop_rgb(0,1,0.35,0.75); g.add_color_stop_rgb(1,0.55,0.15,0.85); c.set_source(g); c.fill_preserve(); cont(c); c.new_path()
    c.rectangle(-95,15+6*math.sin(t*11),190,10); c.set_source_rgba(0.3,1,0.95,0.8); c.fill()
    # pixeles que salen y regresan
    for i,(dx,dy,sz,cy_) in enumerate(PIX):
        base=(70+i%3*20,-95+i%4*18) if i<5 else (-120+i%2*20,30+i%3*15)
        r=explota*200
        px=base[0]+dx*r; py=base[1]+dy*r - 20*explota
        if i>=5 and explota<0.05: continue
        rr(c,px,py,sz,sz,4); c.set_source_rgb(0.3,1,0.95) if cy_ else c.set_source_rgb(1,0.35,0.75); c.fill_preserve(); cont(c,4); c.new_path()
    # ojos
    mx=3+6*duda; my=-2*duda
    ojo(c,-38,-12,36*(1+0.25*sorp),blink,mx,my)
    ojo(c,42,-4,20*(1+0.6*sorp),blink,mx*0.6,my)
    # ceja de duda
    if duda>0.02:
        c.move_to(20,-38-14*duda); c.line_to(64,-30-24*duda); c.set_source_rgba(*INK,duda); c.set_line_width(8); c.stroke()
    # boca
    c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1)
    if sorp>0.3: c.arc(0,58,14*sorp,0,7); c.fill()
    elif feliz>0.3: c.arc(0,40,26,0.25,math.pi-0.25); c.stroke()
    else:
        c.move_to(-20,55); c.line_to(-5,45); c.line_to(10,58); c.line_to(25,46); c.line_to(40,56); c.stroke()
    # brazo (saluda al final)
    ang=math.sin(t*10)*0.5*feliz if t>4.3 else 0
    c.save(); c.translate(92,20); c.rotate(-0.4+ang - 0.6*sorp)
    c.move_to(0,0); c.curve_to(0,30,40,-20,62,-48); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    c.move_to(0,0); c.curve_to(0,30,40,-20,62,-48); c.set_source_rgb(1,0.35,0.75); c.set_line_width(9); c.stroke()
    c.arc(62,-48,15,0,7); c.set_source_rgb(1,0.35,0.75); c.fill_preserve(); cont(c,6); c.new_path(); c.restore()
    c.restore()
    burbuja(c,S/2+150,150,"¿En serio?",ease((t-1.5)/0.2)*(1-ease((t-2.5)/0.15)))
    burbuja(c,S/2+150,130,"¡NO PUEDE SER!",ease((t-2.65)/0.15)*(1-ease((t-3.7)/0.2)))
    burbuja(c,S/2+150,150,"¡Otro secreto!",ease((t-4.3)/0.2))
    a=np.ndarray((S,S,4),np.uint8,s.get_data()).astype(np.float32)/255
    # efecto glitch: separar colores y cortar bandas
    g_amt=explota
    if g_amt>0.05 or (int(t*7)%9==0 and t<2.5):
        k=int(10*max(g_amt,0.3)); a[:,:,2]=np.roll(a[:,:,2],k,axis=1); a[:,:,0]=np.roll(a[:,:,0],-k,axis=1)
        for _ in range(3):
            y0=random.randint(150,520); h=random.randint(6,18); a[y0:y0+h]=np.roll(a[y0:y0+h],random.randint(-25,25),axis=1)
    al=a[:,:,3:4]; out=BG.astype(np.float32)/255*(1-al)+a[:,:,:3].__array__() if False else None
    bg=BG.astype(np.float32)/255
    comp=bg[:,:,:3]*(1-al)+a[:,:,:3]
    o=np.dstack([np.clip(comp,0,1)*255,np.full((S,S,1),255)]).astype(np.uint8)
    frames.stdin.write(o.tobytes())
frames.stdin.close(); frames.wait()
