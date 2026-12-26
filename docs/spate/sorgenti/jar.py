import bpy,numpy as np,sys,math
HT=2.12
view,out,W,Hh,SP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def srgb(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in c]+[1]
def mat(n,col,ro,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(col);b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.04;return m,b
def mesh(name,R,Z,U,m):  # griglia (h,w) chiusa in u
    h,w=R.shape;x=R*np.sin(U-math.pi);y=-R*np.cos(U-math.pi);co=np.stack([x,y,Z],-1).reshape(-1,3)
    i=np.arange(h*w).reshape(h,w);n=np.roll(i,-1,1);f=np.stack([i[:-1],n[:-1],n[1:],i[1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name);me.vertices.add(len(co));me.vertices.foreach_set('co',co.astype('f4').ravel())
    me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i4'));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype='i4'))
    me.update();me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    uv=me.uv_layers.new();a=np.arange(w)/w;ua=np.broadcast_to(a,(h,w));va=np.clip(Z/HT,0,1);j,k=np.divmod(f,w)
    uu=ua[j,k].copy();wrap=(k==0)&(k.max(1,keepdims=True)==w-1);uu[wrap]=1.;uv.data.foreach_set('uv',np.stack([uu,va[j,k]],-1).astype('f4').ravel())
    me.materials.append(m);me.validate();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);return o
def lathe(n,p,m,w=256):
    p=np.array(p,float);P=[]
    for a,c in zip(p[:-1],p[1:]):P.append(a+(c-a)*np.linspace(0,1,8,endpoint=False)[:,None])
    P=np.vstack(P+[p[-1:]]);u=np.arange(w)/w*2*np.pi;return mesh(n,np.repeat(P[:,:1],w,1),np.repeat(P[:,1:],w,1),np.repeat(u[None],len(P),0),m)
def fil(r,z0,z1,e):
    a=np.linspace(0,math.pi/2,9);return [[r-e+e*math.sin(x),z0+e-e*math.cos(x)] for x in a]+[[r-e+e*math.cos(x),z1-e+e*math.sin(x)] for x in a]
body,_=mat('pet','#ffffff',.04);bb=body.node_tree.nodes['Principled BSDF'];bb.inputs['Transmission Weight'].default_value=1;bb.inputs['IOR'].default_value=1.45
capm,_=mat('tappo','#eef3f0',.4);pow_,pb=mat('polvere','#e08ba6',.95);pb.inputs['Emission Color'].default_value=srgb('#d8708f');pb.inputs['Emission Strength'].default_value=.55
nn=pow_.node_tree.nodes;no=nn.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=60;bu=nn.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;pow_.node_tree.links.new(no.outputs[0],bu.inputs['Height']);pow_.node_tree.links.new(bu.outputs[0],pb.inputs['Normal'])
import os
TINTE={'pump':'#ff4a26','pump10':'#ff4a26','forza':'#2438e6','sali':'#ffc400','sonno':'#5b1fa8'}
POL={}
def polv(c):
    if c not in POL:
        p,b=mat('pol'+c,c,.95);b.inputs['Emission Color'].default_value=srgb(c);b.inputs['Emission Strength'].default_value=.45;POL[c]=p
    return POL[c]
PC=[.0,.018,.045,.08,2.02,2.055,2.09,2.105];PR=[.93,.97,.99,1,1,.992,.965,.93]
def jar(k,rot,pos=(0,0),sc_=1,level=1.90,col=None,tex=None):
    root=bpy.data.objects.new('r',None);sc.collection.objects.link(root);col=col or TINTE[k]
    m,b=mat('sl',col,.34);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(tex or f'et-{k}.png'));t.interpolation='Cubic';nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha'])
    w=512;zz=np.unique(np.concatenate([np.linspace(.012,2.10,60),PC[1:-1]]));Z=np.repeat(zz[:,None],w,1);U=np.repeat((np.arange(w)/w*2*np.pi)[None],len(zz),0)
    lab=mesh('lab',np.interp(Z,PC,PR)+.004,Z,U,m)
    cm,_=mat('cap',col,.4);wc=1440;prof=[[.90,HT+.03],[.985,HT+.03],[.985,HT+.38]]+[[.935+.05*math.cos(x),HT+.38+.05*math.sin(x)] for x in np.linspace(0,math.pi/2,9)[1:]]+[[.86,HT+.43],[.845,HT+.42],[.001,HT+.42]]
    P=[]
    for p,c in zip(np.array(prof)[:-1],np.array(prof)[1:]):P.append(p+(c-p)*np.linspace(0,1,8,endpoint=False)[:,None])
    P=np.vstack(P+[np.array(prof)[-1:]]);uc=np.arange(wc)/wc*2*np.pi;rib=.013*np.clip(np.cos(uc*120)*1.6,-1,1);on=((P[:,0]>.98)&(P[:,1]>HT+.05)&(P[:,1]<HT+.375))[:,None]
    cap=mesh('cap',P[:,:1]+rib*on,np.repeat(P[:,1:],wc,1),np.repeat(uc[None],len(P),0),cm)
    obs=[lab,cap]
    if not tex:
        obs.append(lathe('b',[[.001,.004],[.93,.004],[.97,.018],[.99,.045],[1,.08],[1,2.02],[.992,2.055],[.965,2.09],[.93,2.105],[.90,2.11],[.90,HT+.07],[.865,HT+.07],[.865,2.08],[.93,2.05],[.96,2.0],[.965,.06],[.93,.03],[.001,.03]],body))
        obs.append(lathe('p',[[.001,.034],[.92,.034],[.962,.07],[.962,level],[.80,level+.012],[.001,level+.02]],polv('#e58aa4' if 'pump' in k else '#f4f1ea')))
    for q_ in obs:q_.parent=root
    root.rotation_euler[2]=math.radians(rot);root.location=(pos[0],pos[1],pos[2] if len(pos)>2 else 0);root.scale=(sc_,)*3
SM=.794;LV10=.975;CB={'pump':'#ff4a26','forza':'#2438e6','sali':'#ffc400','sonno':'#5b1fa8'};CT={'pump':'#f7d9d0','forza':'#d3def7','sali':'#fbeab0','sonno':'#e2d5f3'}
if view=='linea':
    jar('pump',-4,(-1.15,.55));jar('sali',-4,(1.15,.55));jar('forza',-2,(-2.75,-.55),SM);jar('sonno',-6,(2.75,-.55),SM);jar('pump10',-5,(0,-1.35),SM)
elif view=='scaffale':
    def box(x0,x1,y0,y1,z0,z1,mt):
        me=bpy.data.meshes.new('x');me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(mt);sc.collection.objects.link(bpy.data.objects.new('x',me))
    sm,_=mat('sh','#d9d9d6',.5)
    for z in(0,3.25):box(-12,12,-1.3,1.6,z-.16,z,sm)
    box(-12,12,1.6,1.75,-3,8,sm)
    G=['g0','g1','g2','g3'];GC=['#0c0c0e','#f2f2f2','#b3121b','#15151a']
    import random;random.seed(4)
    for r,row in enumerate((['g0','g1',None,'pump','sali','forza','sonno',None,'g3','g2','g1'],['g3','g2','g0','g1','pump','pump','sali','sonno','g0','g2','g3'])):
        row=[x for x in row if x];n=len(row)
        for i,kk in enumerate(row):
            x=(i-(n-1)/2)*2.14;z=3.25 if r==0 else 0
            if kk[0]=='g' and kk[1].isdigit():jar(kk,random.uniform(-6,6),(x,0,z),.99,col=GC[int(kk[1])],tex=kk+'.png')
            else:jar(kk,-2-x*1.2,(x,-.1,z),1)
elif view=='formati':jar('pump',-6,(-1.0,.35));jar('pump10',-6,(1.25,-.5),SM)
elif view[:4]=='cov-':jar(view[4:],-3)
elif view[:3]=='st-':jar(view[3:],80)
elif view=='asta':jar('pump',-46,level=LV10)
else:jar(view.split('-')[0],{'f':-3,'s':-46,'r':-122,'l':80}[view.split('-')[1]])
# sfondo curvo
BGC={'linea':'#f7d9d0','scaffale':'#dddddd','pump-f':'#ff4a26','cov-'+view[4:]:CB.get(view[4:]),'st-'+view[3:]:CT.get(view[3:]),'forza-f':'#2438e6','sali-f':'#ffc400','sonno-f':'#5b1fa8'}.get(view,'#f7d9d0')
bg,_=mat('bg',BGC,.9);p=[(-9,)]
ys=np.concatenate([np.linspace(-14,4,10),4+3*np.sin(np.linspace(0,math.pi/2,16)[1:]),[7]]);zs=np.concatenate([np.zeros(10),3-3*np.cos(np.linspace(0,math.pi/2,16)[1:]),[16]])
v=[(x,y,z) for y,z in zip(ys,zs) for x in(-22,22)];f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)];me=bpy.data.meshes.new('bg');me.from_pydata(v,[],f);me.materials.append(bg);[setattr(p,'use_smooth',True) for p in me.polygons];sc.collection.objects.link(bpy.data.objects.new('bg',me))
from mathutils import Vector
def area(loc,to,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
area((-5,-3.2,5.2),(0,0,1.1),1.6,5,620,(1,.97,.92));area((5.5,-1.5,3),(0,0,1.2),.9,4.5,190,(.86,.95,1));area((0,1,8),(0,0,0),6,4,300)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.8,.95,.97,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.32
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
loc,to,cam.lens={'linea':((0,-14,3.1),(0,0,1.12),60),'scaffale':((0,-19,3.3),(0,0,2.85),50)}.get(view,((0,-11.2,2.7),(0,0,1.24),104))
if view[:4]=='cov-':cam.shift_y=.10
if view[:3]=='st-' or view=='asta':cam.shift_x=-.21
if view=='formati':cam.lens=78;cam.shift_y=.10
if view=='scaffale':
    for o in [o for o in sc.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
    area((0,-10,8),(0,0,2.5),16,3,2300);area((0,-8,-1),(0,0,1),14,1.5,350)
co.location=loc;co.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=False;cam.dof.focus_distance=5.6;cam.dof.aperture_fstop=4
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=SP;cy.use_denoising=True;cy.max_bounces=10;cy.transparent_max_bounces=12;cy.caustics_refractive=True;cy.use_adaptive_sampling=True
sc.view_settings.view_transform='Khronos PBR Neutral';sc.view_settings.exposure=(-.38 if view!='scaffale' else -.75)
sc.render.resolution_x=W;sc.render.resolution_y=Hh;sc.render.filepath=__import__('os').path.abspath(out);bpy.ops.render.render(write_still=True)
