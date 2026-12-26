import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
NAME=sys.argv[1]
W,H=3600,1300;S=1.5;w,h=int(W*S),int(H*S);rng=np.random.default_rng(3)
DK=(4,44,48);FO='#e6f1ec';OR=(255,92,31);MU='#9dbab4'
def F(z,f='an'):return ImageFont.truetype(f+'.ttf',int(z*S))
NW,NH,NX,NY=870,424,1285,236
def word(t,H1):
    f=ImageFont.truetype('a9.ttf',600);b=f.getbbox(t);i=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(i).text((-b[0],-b[1]),t,font=f,fill=255);return i.resize((int(NW*S),int(H1*S)),Image.LANCZOS)
wd=Image.new('L',(int(NW*S),int(NH*S)));wd.paste(word('HIGH',200),(0,0));wd.paste(word('WATER',200),(0,int(224*S)))
# corrente: funzione di flusso (Laplace) con ostacoli = nome, testi, pannelli
G=12;gw,gh=W//G,H//G+1;ob=np.zeros((gh,gw),int);val={}
def rect(x0,y0,x1,y1,k,v):ob[int(y0/G):int(y1/G)+1,int(x0/G):int(x1/G)+1]=k;val[k]=v
rect(NX-14,NY-18,NX+NW+14,NY+NH+18,1,.60);rect(1262,784,2168,1300,2,1.);rect(2200,84,2374,1238,5,.52);rect(20,70,975,1090,3,.42);rect(2625,70,3580,1090,4,.42)
idx=np.arange(gh*gw).reshape(gh,gw);r=[];c=[];v=[];B=np.zeros(gh*gw)
for y in range(gh):
    for x in range(gw):
        i=idx[y,x];k=ob[y,x]
        if y==0 or y==gh-1 or k:r.append(i);c.append(i);v.append(1);B[i]=val[k] if k else (0 if y==0 else 1)
        else:
            r+=[i]*5;c+=[i,idx[y-1,x],idx[y+1,x],idx[y,(x-1)%gw],idx[y,(x+1)%gw]];v+=[4,-1,-1,-1,-1]
P=spsolve(coo_matrix((v,(r,c))).tocsr(),B).reshape(gh,gw)
def up(a):
    Yi=np.linspace(0,(H-1)/G,h);Xi=np.linspace(0,W/G,w,endpoint=False);yy,xx=np.meshgrid(Yi,Xi,indexing='ij');return nd.map_coordinates(a,[yy,xx],order=3,mode='grid-wrap' if 0 else 'nearest')
pad=np.concatenate([P,P[:,:3]],1);P=up(pad)
dst=nd.distance_transform_edt(ob==0);dst=np.clip(up(np.concatenate([dst,dst[:,:3]],1)),0,None)
def ns(sx,sy):
    a=rng.random((int(H/sy)+4,int(W/sx))).astype('f4')-.5;a=np.concatenate([a,a[:,:4]],1)
    yy,xx=np.meshgrid(np.arange(h)/S/sy,np.arange(w)/S/sx,indexing='ij');return nd.map_coordinates(a,[yy,xx],order=3,mode='nearest')
cal=np.clip(dst/9,0,1)
P=P+cal*(.085*ns(300,150)+.035*ns(120,60))
gy,gx=np.gradient(P);sp=np.hypot(gx,gy)*S+1e-6
N=46;u=P*N;fr=np.abs(u-np.round(u))/(sp*N)          # distanza in px dalla linea
k=np.round(u).astype(int);wt=rng.random(400)[(k+150)%400]
lw=(1.6+4.6*wt**2)*(.55+.45*np.clip(ns(420,70)+.6,0,1.3))
# linee sfumate se troppo fitte
dens=1/(sp*N);lw=np.minimum(lw,dens*.33);a=np.clip(lw-fr+.5,0,1)*np.clip(dst/1.6-.25,0,1)*np.clip((dens-2.2)/3,0,1)
img=np.full((h,w,3),DK,'f4');lc=np.array([190,222,212.])*(.42+.58*wt[...,None]);img=img*(1-a[...,None])+lc*a[...,None]
im=Image.fromarray(np.clip(img,0,255).astype('u1'));d=ImageDraw.Draw(im)
T=lambda x,y,t,z,c,f='an',a='mm',**k:d.text((x*S,y*S),t,font=F(z,f),fill=c,anchor=a,**k)
im.paste(Image.new('RGB',wd.size,FO),(int(NX*S),int(NY*S)),wd)
T(NX,862,'Pump',92,OR,'a9','ls');T(NX+NW,862,'Pre-workout senza caffeina',50,FO,a='rs')
for i,(x,y) in enumerate([('Glicerolo 65%','10 g'),('L-citrullina','6 g'),('Creatina','3 g')]):
    yy=952+i*76;d.line([NX*S,(yy-54)*S,(NX+NW)*S,(yy-54)*S],fill=(86,124,120),width=int(2*S));T(NX,yy,x,56,FO,a='ls');T(NX+NW,yy,y,56,FO,a='rs')
T(NX,1216,'Integratore alimentare',42,MU,a='ls');T(NX+NW,1216,'620 g, 20 dosi',42,MU,a='rs')
# asta idrometrica: finestra con la polvere e tacche delle dosi
x0,x1,y0,y1=2222,2276,110,1216
d.rectangle([(x0-16)*S,(y0-16)*S,(x1+92)*S,(y1+16)*S],fill=DK);d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],27*S,fill=(214,226,220))
d.rounded_rectangle([x0*S,(y0+70)*S,x1*S,y1*S],27*S,fill=(240,78,30));d.rectangle([x0*S,(y0+70)*S,x1*S,(y0+120)*S],fill=(240,78,30))
for i in range(21):
    y=y1-20-i*(y1-y0-90)/20;big=i%5==0;d.line([(x1+8)*S,y*S,(x1+(34 if big else 20))*S,y*S],fill=OR if big else MU,width=int((5 if big else 3)*S))
    if big and i:T(x1+42,y,str(i),38,FO,a='lm')
Y0=OR;exec(open('lati.py').read());im.save('R-col.png')
