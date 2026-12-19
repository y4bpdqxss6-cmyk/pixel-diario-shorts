import bpy, math, random, sys, os, time, numpy as np
from mathutils import Vector, Euler, Matrix
A=sys.argv[1:]; ANCHO=int(A[0]); MUES=int(A[1]); SAL=A[2]; TS=A[3:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
RAIZ=bpy.data.objects.new('raiz',None); RAIZ.rotation_euler=(math.pi/2,0,0); col.objects.link(RAIZ)      # adentro: x derecha, y arriba, z hacia la cámara
def hexa(h): return tuple((((v/255)+.055)/1.055)**2.4 if v/255>.04045 else v/255/12.92 for v in ((h>>16)&255,(h>>8)&255,h&255))
def grupo(p=None,x=0,y=0,z=0):
    o=bpy.data.objects.new('g',None); col.objects.link(o); o.parent=p or RAIZ; o.location=(x,y,z); o.rotation_mode='ZYX'; return o
def malla(p,V,F,m,x=0,y=0,z=0,suave=True,uv=None):
    me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.materials.append(m)
    if suave: me.shade_smooth()
    if uv is not None:
        l=me.uv_layers.new(); [setattr(l.data[i],'uv',uv[lo.vertex_index]) for i,lo in enumerate(me.loops)]
    o=bpy.data.objects.new('o',me); col.objects.link(o); o.parent=p or RAIZ; o.location=(x,y,z); o.rotation_mode='ZYX'; return o
def torno(p,perfil,m,n=48,**k):                              # (radio, altura) alrededor del eje y
    V=[(r*math.cos(2*math.pi*i/n),h,r*math.sin(2*math.pi*i/n)) for r,h in perfil for i in range(n)]; F=[((j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for j in range(len(perfil)-1) for i in range(n)]; return malla(p,V,[f[::-1] for f in F],m,**k)
def esf(p,r,m,x=0,y=0,z=0,a0=0.0,a1=math.pi,n=48): return torno(p,[(max(1e-4,r*math.sin(t)),-r*math.cos(t)) for t in [math.pi-a1+(a1-a0)*i/28 for i in range(29)]],m,n,x=x,y=y,z=z)
def caps(p,r,m,a,b):
    a,b=Vector(a),Vector(b); L=(b-a).length; pf=[(max(1e-4,r*math.sin(t)),-r*math.cos(t)) for t in [math.pi/2*i/10 for i in range(11)]]+[(max(1e-4,r*math.cos(t)),L+r*math.sin(t)) for t in [math.pi/2*i/10 for i in range(11)]]
    o=torno(p,pf,m,24); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,1,0)).rotation_difference((b-a).normalized()); o.location=a; return o
def toro(p,R,r,m,x=0,y=0,z=0,acostado=False,n=160,k=20):
    V=[]
    for i in range(n):
        a=2*math.pi*i/n
        for j in range(k): b=2*math.pi*j/k; q=R+r*math.cos(b); V.append((q*math.cos(a),r*math.sin(b),q*math.sin(a)) if acostado else (q*math.cos(a),q*math.sin(a),r*math.sin(b)))
    F=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]; return malla(p,V,[f[::-1] for f in F] if acostado else F,m,x,y,z)
def caja(p,w,h,d,m,x=0,y=0,z=0,bis=0.0):
    V=[(sx*w/2,sy*h/2,sz*d/2) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]; o=malla(p,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,x,y,z,bis>0)
    if bis: b=o.modifiers.new('b','BEVEL'); b.width=bis; b.segments=6
    return o
def mat(c,rug=.45,coat=.4,sub=0.0,emi=None,ef=0.0,met=0.0,bump=None,telar=None):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF'); N,L=m.node_tree.nodes,m.node_tree.links
    c=hexa(c) if isinstance(c,int) else c; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rug; b.inputs['Metallic'].default_value=met; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12
    if sub: b.inputs['Subsurface Weight'].default_value=sub; b.inputs['Subsurface Radius'].default_value=(.25,.09,.05); b.inputs['Subsurface Scale'].default_value=.25
    if emi is not None: b.inputs['Emission Color'].default_value=(*hexa(emi),1); b.inputs['Emission Strength'].default_value=ef
    if telar:                                                # tela: tejido o punto en relieve
        tc=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexWave'); w.bands_direction=telar[0]; w.inputs['Scale'].default_value=telar[1]; w.inputs['Distortion'].default_value=telar[2]; w.inputs['Detail Scale'].default_value=3; bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=telar[3]; bu.inputs['Distance'].default_value=.02
        L.new(tc.outputs['Object'],w.inputs['Vector']); L.new(w.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs['Normal'],b.inputs['Normal']); b.inputs['Sheen Weight'].default_value=.6
    return m
def luzm(c,f):
    m=bpy.data.materials.new('e'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*hexa(c),1); e.inputs[1].default_value=f; o=N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
random.seed(7); R=random.random
# mundo: atardecer
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); cr=N.new('ShaderNodeValToRGB'); L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs['Z'],cr.inputs[0]); L.new(cr.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=.85
e=cr.color_ramp.elements; e[0].position=0; e[0].color=(*hexa(0xff9a5e),1); e[1].position=.9; e[1].color=(*hexa(0x120a44),1)
for p_,c_ in ((.07,0xf2607a),(.18,0xa83a92),(.34,0x4a1c80)): q=e.new(p_); q.color=(*hexa(c_),1)
sol=esf(None,4.2,luzm(0xffc060,3.0),6.5,5.2,-46)
# ciudad
paleta=(0x5a3fa8,0x2f6a9e,0x9a4a8c,0x3e3488,0x7348b4); vc,vf=luzm(0xffd080,2.6),luzm(0x66dcff,2.6); neon=[luzm(c,5) for c in (0x3ff0e0,0xff5fb0,0xffd040)]; pms=[mat(c,.5,.25) for c in paleta]
for i in range(26):
    wd=1.6+R()*1.5; h=2.5+R()*8; x=-17+i*1.36+R()*.6; z=-13-R()*9; caja(None,wd,h,wd,pms[i%5],x,h/2-.1,z,.07); n=int(h*1.4)
    for lado in (0,1,2):
        for mt,f_ in ((vc,0),(vf,1)):
            V,F=[],[]
            rr=random.Random(i*10+lado)
            for a in range(4):
                for b in range(n):
                    u=rr.random(); 
                    if u<.35 or (u>.85)!=bool(f_): continue
                    cx=(-.5+(a+.5)/4)*wd*.9; cy=-h/2+(b+.6)*h/n; hx=wd*.075; hy=h/n*.27; k=len(V); d=wd/2+.012
                    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)): q=(cx+sx*hx,cy+sy*hy); V.append((q[0],q[1],d) if lado==0 else (d,q[1],-q[0]) if lado==1 else (-d,q[1],q[0]))
                    F.append((k,k+1,k+2,k+3))
            if V: malla(None,V,F,mt,x,h/2-.1,z,False)
    if i%2: caja(None,wd*1.03,.09,wd*1.03,neon[i%3],x,h-.35,z)
# calle mojada: charcos por ruido en la aspereza
ms=mat(0x1c1436,.25,.0,met=.1); N,L=ms.node_tree.nodes,ms.node_tree.links; b=N['Principled BSDF']; no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=4; rp=N.new('ShaderNodeMapRange'); rp.inputs[1].default_value=.42; rp.inputs[2].default_value=.60; rp.inputs[3].default_value=.04; rp.inputs[4].default_value=.42; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],no.inputs['Vector']); L.new(no.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Roughness'])
malla(None,[(-50,0,50),(50,0,50),(50,0,-60),(-50,0,-60)],[(0,1,2,3)],ms,suave=False)
for i in range(7): caja(None,.9,.015,.14,mat(0xffd25a,.5,0,emi=0xffc040,ef=.5),-6+i*2,.01,1.9)
caja(None,60,.22,.4,mat(0x8d7ad8),0,.11,-3.4,.04); caja(None,60,.06,.06,neon[1],0,.25,-3.2)
# palmeras
hj=[]; mh=mat(0x2a9a5c,.4,.3); mt_=mat(0x8a5a44,.8,0)
for x,z,h,inc in ((-3.6,-2.6,5.2,.7),(4.1,-3.0,5.8,-.8),(-6,-6,5.6,.5)):
    g=grupo(None,x,0,z); V,F=[],[]; n=14
    for j in range(31):
        u=j/30; px=2*u*(1-u)*.1+u*u*inc; rr=.16-.06*u+.018*(j%2)
        for i in range(n): a=2*math.pi*i/n; V.append((px+rr*math.cos(a),u*h,rr*math.sin(a)))
    F=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(30) for i in range(n)]; malla(g,V,F,mt_); H_=grupo(g,inc,h,0); hj.append(H_); [esf(H_,.13,mt_,.13*math.cos(a),-.12,.13*math.sin(a),n=20) for a in (0,2.1,4.2)]
    for i in range(11):
        ho=grupo(H_); ho.rotation_euler=(0,i*2*math.pi/11,0); V,F=[],[]
        for j in range(25):
            u=j/24; wd=.34*math.sin(math.pi*(.08+.9*u))*(1 if j%2 else .5); X=u*2.1; Y=.55*math.sin(u*2.1)-.95*u*u; k=len(V); V+=[(X+.10,Y-.16,wd),(X,Y+.04,0),(X+.10,Y-.16,-wd)]
            if j: F+=[(k-3,k,k+1,k-2),(k-2,k+1,k+2,k-1)]
        malla(ho,V,F,mh,suave=False)
# portal
PO=grupo(None,.25,2.05,-.6); ES=grupo(PO); ES.scale=(1,1.28,1)
aros=[]
for R_,r_,m_,am,fr in ((1.36,.15,mat(0xff2f9c,.12,1,emi=0xff2090,ef=1.1),.07,5),(1.25,.075,luzm(0xff8ad8,4.5),.06,7),(1.52,.05,mat(0x7a1fd0,.15,1,emi=0x8a2fff,ef=1.6),.12,4)):
    o=toro(ES,R_,r_,m_); co=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',co); aros.append((o,co.reshape(-1,3).copy(),am,fr))
T_=384; img=bpy.data.images.new('p',T_,T_,float_buffer=True); md=bpy.data.materials.new('d'); md.use_nodes=True; N,L=md.node_tree.nodes,md.node_tree.links; N.clear(); ti=N.new('ShaderNodeTexImage'); ti.image=img; em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=1.5; ou=N.new('ShaderNodeOutputMaterial'); L.new(ti.outputs[0],em.inputs[0]); L.new(em.outputs[0],ou.inputs[0])
V=[(0,0,0)]+[(1.27*math.cos(2*math.pi*i/96),1.27*math.sin(2*math.pi*i/96),0) for i in range(96)]; malla(ES,V,[(0,i+1,(i+1)%96+1) for i in range(96)],md,0,0,-.02,uv=[(.5+v[0]/2.54,.5+v[1]/2.54) for v in V])
yy,xx=np.mgrid[0:T_,0:T_]; xx=(xx+.5)/T_*2-1; yy=(yy+.5)/T_*2-1; rr=np.hypot(xx,yy); an=np.arctan2(yy,xx); ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
def remolino(t):
    s=ss(.35,.75,.5+.5*np.sin(an*6+9*np.log(rr+.06)+t*5))[...,None]; s2=(.5+.5*np.sin(an*3-5*np.log(rr+.05)-t*3))[...,None]; c=np.array([.05,.005,.16])*(1-s*.85)+np.array([.95,.09,.48])*s*.85; c=c*(1-s2*.35)+np.array([.30,.08,1.])*s2*.35
    c=c+np.array([.5,.25,.5])*(ss(.9,1,.5+.5*np.sin(26*rr**.5+t*9))*.5)[...,None]+np.array([3.2,1.7,2.8])*np.exp(-rr**2*20)[...,None]; c=c*(1-.5*ss(.5,1,rr))[...,None]; img.pixels.foreach_set(np.dstack([c,np.ones((T_,T_))]).astype(np.float32).ravel()); img.update()
chm=[luzm(0xffc0ee,9),luzm(0xff4fb8,9)]; chis=[]
for i in range(80): chis.append((esf(PO,.026,chm[i%3==0],n=10),R()*6.3,.3+R()*.4,R(),(R()-.2)*1.6))
# luces
def luz(tipo,pos,mira,en,c,tam=1.0):
    d=bpy.data.lights.new('l',tipo); d.energy=en; d.color=hexa(c)
    if tipo=='AREA': d.size=tam
    if tipo=='SUN': d.angle=.06
    o=bpy.data.objects.new('l',d); col.objects.link(o); P=Vector((pos[0],-pos[2],pos[1])); o.location=P; o.rotation_euler=(Vector((mira[0],-mira[2],mira[1]))-P).to_track_quat('-Z','Y').to_euler(); return o
luz('AREA',(-4.5,6.5,7),(.2,1.4,0),620,0xfff0dc,2.6); luz('SUN',(7,5,-9),(0,1,0),2.6,0xff8a50); luz('AREA',(4.5,3,6),(.5,1.5,0),300,0xffd8c8,3)
# ladrón genérico
LA=grupo(); LI=grupo(LA,0,-1.05,0); piel=mat(0xffc49a,.42,.15,sub=.35); negro=mat(0x181330,.3,.6); gorro=mat(0x4a54a4,.9,0,telar=('X',9,.6,.5)); panta=mat(0x2f3c80,.85,0,telar=('DIAGONAL',30,0,.3)); manga=mat(0xf2ece4,.85,0,telar=('Y',22,.2,.2))
raya=mat(0xf2ece4,.85,0,telar=('Y',30,.2,.25)); N,L=raya.node_tree.nodes,raya.node_tree.links; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=7.4; fr_=N.new('ShaderNodeMath'); fr_.operation='FRACT'; gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.5; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*hexa(0xf2ece4),1); mx.inputs[7].default_value=(*hexa(0x1c1840),1)
L.new(tc.outputs['Object'],sp.inputs[0]); L.new(sp.outputs['Y'],mu.inputs[0]); L.new(mu.outputs[0],fr_.inputs[0]); L.new(fr_.outputs[0],gt.inputs[0]); L.new(gt.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],N['Principled BSDF'].inputs['Base Color'])
ctrl=[(.001,.36),(.42,.36),(.47,.44),(.46,.62),(.42,.85),(.36,1.02),(.22,1.12),(.001,1.14)]; pf=[]
for i in range(len(ctrl)-1):
    p0,p1,p2,p3=[Vector(ctrl[max(0,min(len(ctrl)-1,i+k))]) for k in(-1,0,1,2)]
    for j in range(6): u=j/6; q=.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3); pf.append((max(.001,q[0]),q[1]))
to=torno(LI,pf+[ctrl[-1]],raya); to.scale=(1,1,.8)
cab=grupo(LI,0,1.5,0); cz=esf(cab,.54,piel); cz.scale=(1,.95,.94); esf(cab,.585,gorro,0,.07,0,0,1.36); [caps(cab,.036,gorro,(.575*math.sin(a),.14,.575*math.cos(a)),(.575*math.sin(a),.26,.575*math.cos(a))) for a in [i*math.pi/15 for i in range(30)]]; toro(cab,.555,.075,gorro,0,.2,0,True,60,14)
V,F=[],[]; nu,nv=40,10                                       # antifaz: banda sobre la cara
for i in range(nu+1):
    for j in range(nv+1): a=-1.45+2.9*i/nu; b=1.28+.54*j/nv; V.append((.556*math.sin(b)*math.sin(a),.54*math.cos(b),.53*math.sin(b)*math.cos(a)))
F=[(i*(nv+1)+j,i*(nv+1)+j+1,(i+1)*(nv+1)+j+1,(i+1)*(nv+1)+j) for i in range(nu) for j in range(nv)]; an_=malla(cab,V,F,negro); so=an_.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=1
blanco=mat(0xffffff,.08,1); pup=mat(0x0c0818,.05,1); ojos=[]
for s in(-1,1):
    o=grupo(cab,s*.19,0,.515); q=esf(o,.14,blanco); q.scale=(1,1.06,.55); q=esf(o,.068,pup,0,0,.062); q.scale=(1,1,.5); q=esf(o,.02,luzm(0xffffff,4),.026,.034,.098,n=16); ojos.append(o); q=esf(cab,.12,piel,s*.53,-.04,0); q.scale=(.6,1,1); q=esf(cab,.06,mat(0xff7a78,.6,0),s*.32,-.17,.425); q.scale=(1,1,.3)
boca=esf(cab,.07,mat(0x6a0f28,.25,.8),0,-.27,.455); brazos=[]; piernas=[]
for s in(-1,1):
    b=grupo(LI,s*.37,1.0,0); caps(b,.115,manga,(0,0,0),(0,-.5,0)); toro(b,.1,.035,negro,0,-.56,0,True,30,12); esf(b,.135,piel,0,-.68,0); esf(b,.06,piel,-s*.1,-.64,.07,n=20); brazos.append(b)
    p=grupo(LI,s*.2,.42,0); caps(p,.135,panta,(0,0,0),(0,-.24,0)); z=esf(p,.2,negro,0,-.335,.07); z.scale=(.82,.5,1.2); piernas.append(p)
# mascota del canal
MA=grupo(); lav=mat(0xa994f0,.22,.8); mor=mat(0x4a2fae,.25,.8); ros=mat(0xff55bc,.25,.8); cian=luzm(0x2fe0ff,6); mc=grupo(MA,0,1.02,0); caja(mc,.92,.8,.5,lav,bis=.14); caja(mc,.72,.56,.06,mat(0x030810,.06,1),0,0,.245,.028)
for s in(-1,1):
    for a in(0,1):
        for b in(0,1): caja(mc,.055,.055,.02,cian,s*.17-.032+a*.064,.05+b*.064,.285)
for x,y in((-.16,-.1),(-.1,-.14),(-.035,-.14),(.035,-.14),(.1,-.14),(.16,-.1)): caja(mc,.05,.04,.02,cian,x,y,.285)
caps(mc,.018,lav,(.02,.38,0),(.02,.64,0)); esf(mc,.07,luzm(0xffc830,6),.02,.68,0); caja(MA,.58,.5,.38,mor,0,.4,0,.1); [esf(MA,.04,luzm(c,3.5),-.12+i*.12,.42,.19,n=20) for i,c in enumerate((0x3f7bff,0xffa830,0xff55bc))]; mb=[]
for s in(-1,1):
    caps(MA,.05,lav,(s*.14,.08,0),(s*.14,.2,0)); z=esf(MA,.12,ros,s*.15,.05,.05); z.scale=(1.1,.5,1.3); b=grupo(MA,s*.3,.55,0); caps(b,.045,lav,(0,0,0),(0,-.3,0)); esf(b,.085,ros,0,-.36,0); mb.append(b)
# cámara
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); col.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.angle_y=math.radians(36); cd.dof.use_dof=True; cd.dof.aperture_fstop=.28
cl=lambda x:max(0.,min(1.,x)); ea=lambda x:cl(x)**2*(3-2*cl(x)); mix=lambda a,b,u:a+(b-a)*u; V3=lambda *v:Vector(v)
def pon(t):
    a=mix(-.34,.26,ea(t/5)); d=mix(11.6,10.2,ea(t/5)); P=V3(.2+d*math.sin(a),2.5+.35*math.sin(t*.8),d*math.cos(a)); Q=V3(.12,1.95,0); p=V3(P[0],-P[2],P[1]); q=V3(Q[0],-Q[2],Q[1]); cam.location=p; cam.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance=(q-p).length-1.1
    MA.location=(-.98*math.cos(a)+1.9*math.sin(a),0,.98*math.sin(a)+1.9*math.cos(a)); MA.rotation_euler=(0,a+.25,0); remolino(t)
    for i,(o,b,am,fr) in enumerate(aros): an=np.arctan2(b[:,1],b[:,0]); k=1+am*(.6*np.sin(fr*an+t*5+i)+.4*np.sin(11*an-t*7)); n=b.copy(); n[:,:2]*=k[:,None]; o.data.vertices.foreach_set('co',n.ravel()); o.data.update()
    pul=1+.05*math.sin(t*4)+.16*math.exp(-((t-2.35)/.2)**2); PO.scale=(pul,)*3
    for o,a0,v,f,z in chis: u=(t*v+f)%1; r=mix(2.5,.2,u*u); an=a0+u*4; o.location=(r*math.cos(an),1.28*r*math.sin(an),z*(1-u)+.05); o.scale=(max(.01,min(1,5*u)*(1-.4*u)),)*3
    for i,h in enumerate(hj): h.rotation_euler=(.04*math.sin(t*1.2+i),0,.06*math.sin(t*1.6+i))
    pc,ini,fin=V3(.25,2.05,-.45),V3(.95,1.75,.75),V3(.75,1.06,1.75); esc=es=1.; ro=(0,0,0); vis=True; arr=2
    if t<1.2: pos=ini+V3(.06*math.sin(t*9),.07*math.sin(t*7),0); ro=(.25,-.35,-.85+.09*math.sin(t*11)); es=1.05+.04*math.sin(t*8); arr=2.5
    elif t<2.2: u=cl(t-1.2); k=u**3; pos=ini.lerp(pc,k); ro=(.25+k*2,-.35,-.85+k*9); esc=max(.02,1-u**2.2); es=1.05+.45*math.sin(math.pi*min(1,u*1.1)); arr=2.7
    elif t<2.75: vis=False; pos=pc
    else:
        u=cl((t-2.75)/.75); pos=pc.lerp(fin,u); pos.y+=math.sin(math.pi*u); ro=((1-u)*-6.28,0,0); esc=mix(.1,1,ea(u*1.6)); k=t-3.5; es=1-.26*math.exp(-k*6)*math.cos(k*17) if k>0 else 1.1
        if k>0: pos.y+=(.16*abs(math.sin(k*5.5)) if k>.3 else 0)-(1-es)*1.05
        arr=2.65 if k>.1 else 1.6
    LA.location=pos; LA.rotation_euler=ro; LA.scale=(esc/math.sqrt(es),esc*es,esc/math.sqrt(es)) if vis else (1e-4,)*3
    for i,b in enumerate(brazos): b.rotation_euler=(0,0,(1 if i else -1)*(arr+.16*math.sin(t*10+i*2)))
    for i,p in enumerate(piernas): p.rotation_euler=(.5*math.sin(t*13+i*3.1) if t<2.75 else 0,0,0)
    boca.scale=(1.5,.8,.4) if t>3.6 else (1,1.25,.4); par=.12 if t%2.7>2.6 else 1
    for o in ojos: o.scale=(1,par,1)
    mc.rotation_euler=(0,0,.06*math.sin(t*2.4)); mc.location.y=1.02+.02*math.sin(t*5); mb[0].rotation_euler=(0,0,-.5+.1*math.sin(t*4)); mb[1].rotation_euler=(0,0,2.4+.35*math.sin(t*9))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=MUES; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=5; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.sample_clamp_indirect=4; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.caustics_reflective=cy.caustics_refractive=False
sc.render.use_persistent_data=True; sc.render.resolution_x=ANCHO; sc.render.resolution_y=ANCHO*16//9; sc.render.image_settings.file_format='PNG'; sc.view_settings.view_transform='Khronos PBR Neutral'
os.makedirs(SAL,exist_ok=True); L_=[(i,i/24) for i in range(120)] if TS==['todo'] else [(i,float(t)) for i,t in enumerate(TS)]
for i,t in L_:
    f=f'{SAL}/{i:04d}.png'
    if os.path.exists(f): continue
    pon(t); sc.render.filepath=os.path.abspath(f); z=time.time(); bpy.ops.render.render(write_still=True); print('cuadro',i,round(time.time()-z,1),flush=True)
