import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from fontTools.ttLib import TTFont
for a,b in [('russo-one/files/russo-one-latin-400-normal','ru'),('archivo-narrow/files/archivo-narrow-latin-700-normal','an')]:
    f=TTFont(f'node_modules/@fontsource/{a}.woff2');f.flavor=None;f.save(b+'.ttf')
W,H=3600,1300;S=1.5;w,h=int(W*S),int(H*S);rng=np.random.default_rng(4)
Y,X=np.mgrid[0:h,0:w].astype('f4');X/=S;Y/=S
def smooth(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def noise(sc):
    a=rng.random((int(H/sc)+3,int(W/sc)+3)).astype('f4');z=nd.zoom(a,(h/a.shape[0],w/a.shape[1]),order=3);return z[:h,:w]
def mask(txt,size,cx,cy,skew=.16,font='ru',width=None):
    f=ImageFont.truetype(font+'.ttf',int(size*S));bb=f.getbbox(txt);tw,th=bb[2]-bb[0],bb[3]-bb[1]
    im=Image.new('L',(tw+40,th+40));ImageDraw.Draw(im).text((20-bb[0],20-bb[1]),txt,font=f,fill=255)
    if width:im=im.resize((int(width*S),im.height),Image.LANCZOS)
    p=int(im.height*skew);im=im.transform((im.width+p,im.height),Image.AFFINE,(1,skew,-p,0,1,0),Image.BICUBIC)
    o=Image.new('L',(w,h));o.paste(im,(int(cx*S-im.width/2),int(cy*S-im.height/2)));return np.asarray(o,'f4')/255
def ramp(t,st):
    p=[s[0] for s in st];return np.stack([np.interp(t,p,[s[1][i] for s in st]) for i in range(3)],-1)
def over(img,c,a):return img*(1-a[...,None])+c*a[...,None]
def bev(m,r):
    d=nd.distance_transform_edt(m>.5)/S;z=np.clip(d/r,0,1);z=nd.gaussian_filter(z,1.2*S);gy,gx=np.gradient(z);k=r*S*1.0;return gx*k,gy*k,z
CH=[(0,(16,20,34)),(.18,(70,88,120)),(.38,(214,226,240)),(.47,(255,255,255)),(.5,(24,28,44)),(.62,(96,112,146)),(.8,(226,234,246)),(1,(255,255,255))]
FI=[(0,(120,0,0)),(.3,(214,22,0)),(.6,(255,130,0)),(.85,(255,224,40)),(1,(255,255,210))]
def chrome(img,m,r,st,cyc):
    gx,gy,z=bev(m,r);flat=(gx**2+gy**2)<.02
    ys=np.where(m.max(1)>.5)[0];v=np.clip((Y*S-ys[0])/(ys[-1]-ys[0]),0,1)
    t=np.where(flat,1-v if st is FI else v,np.clip(.5-.62*gy-.4*gx,0,1));t=nd.gaussian_filter(t.astype('f4'),.8)
    return over(img,ramp(t,st),m)
def grow(m,r):return smooth(r+1,r-1,nd.distance_transform_edt(m<.5)/S)
# fondo: blu elettrico al centro, nero ai lati
r=np.hypot((X-1800)/760,(Y-470)/560);n=noise(260)*.6+noise(90)*.3+noise(34)*.1
g=np.clip(np.exp(-r**2*1.25)*(.45+1.1*n),0,1)
img=ramp(g,[(0,(6,7,12)),(.3,(6,24,78)),(.65,(16,92,220)),(1,(150,222,255))])
# fulmini
L=Image.new('L',(w,h));D=ImageDraw.Draw(L)
def bolt(x,y,a,l,wd,dep=0):
    p=[(x,y)]
    while l>0:
        s=rng.uniform(16,42);a2=a+rng.normal(0,.55);x+=np.cos(a2)*s;y+=np.sin(a2)*s;l-=s;p.append((x,y))
        if dep<2 and rng.random()<.16:bolt(x,y,a+rng.choice([-1,1])*rng.uniform(.4,.9),l*.55,wd*.55,dep+1)
    D.line([(q*S,u*S) for q,u in p],fill=255,width=max(1,int(wd*S)),joint='curve')
for a in np.linspace(0,6.283,15)[:-1]+rng.normal(0,.12,14):bolt(1800+np.cos(a)*290,430+np.sin(a)*290,a,620,6)
b=np.asarray(L,'f4')/255;side=smooth(1130,1290,X)*smooth(2470,2310,X)
gl=(nd.gaussian_filter(b,26*S)*7+nd.gaussian_filter(b,7*S)*1.7)*side
img=img+gl[...,None]*np.array([30,110,255]);img=over(img,np.array([235,246,255.]),np.clip(nd.gaussian_filter(b,.8)*side,0,1))
# disco di ghisa
R=np.hypot(X-1800,Y-430);th=np.arctan2(Y-430,X-1800)
pr=np.select([R<34,R<80,R<250,R<330],[-1,.9,.25,1.],0)+0.
for k in range(3):
    dd=np.hypot(X-1800-170*np.cos(k*2.094-1.57),Y-430-170*np.sin(k*2.094-1.57));pr=np.where(dd<46,-.6,pr)
pr=nd.gaussian_filter(pr.astype('f4'),4*S)+noise(5)*.05;gy,gx=np.gradient(pr);sh=np.clip(.30-(gx+gy)*S*4.2,0,1)+.05*np.cos(th*2+.8)
dm=smooth(333,329,R)*smooth(33,37,R);img=img*(1-.75*np.exp(-np.clip(R-330,0,None)/26)*(R>330))[...,None]
img=over(img,ramp(sh,[(0,(5,6,9)),(.3,(44,50,62)),(.6,(150,162,182)),(1,(250,252,255))]),dm)
# lamiera mandorlata in basso, su tutto il giro
def plate(img,m):
    px=62;u=(X%px)-px/2;v=(Y%px)-px/2;alt=((X//px+Y//px)%2)*2-1;a=(u+alt*v)/1.414;c=(u-alt*v)/1.414
    e=np.clip(1-((a/27)**2+(c/8)**2),0,1)**.5;gy,gx=np.gradient(nd.gaussian_filter(e.astype('f4'),1.2*S));t=np.clip(.42-(gx+gy)*S*3.2+.10*np.sin(X/170),0,1)
    return over(img,ramp(t,[(0,(14,16,22)),(.42,(92,100,114)),(.7,(190,200,214)),(1,(255,255,255))]),m)
img=plate(img,(Y>1118).astype('f4')*smooth(1117,1119,Y));img[(Y>1110)&(Y<1119)]=(255,204,0)
# nome
FL=sys.argv[1];sub=sys.argv[2];col=sys.argv[3]
m=mask('GHISA',330,1800,470,width=1010)
o=grow(m,30);img=img*(1-.55*nd.gaussian_filter(np.roll(o,(int(16*S),int(8*S)),(0,1)),10*S))[...,None]
img=over(img,np.array([4,8,26.]),o);img=over(img,np.array([40,150,255.]),grow(m,17));img=over(img,np.array([4,8,26.]),grow(m,10));img=chrome(img,m,17,CH,1)
m2=mask(sub,190,1800,772);o=grow(m2,18);img=over(img,np.array([5,5,8.]),o);img=chrome(img,m2,10,FI,1)
# riflessi a stella
for x0,y0,q in [(1392,352,120),(2262,340,150),(2010,590,80)]:
    dx,dy=np.abs(X-x0),np.abs(Y-y0);s=np.exp(-dx/ (q*.28)-dy/3.2)+np.exp(-dy/(q*.28)-dx/3.2)+.9*np.exp(-(dx**2+dy**2)/90);img=img+255*np.clip(s,0,1)[...,None]
im=Image.fromarray(np.clip(img,0,255).astype('u1'));d=ImageDraw.Draw(im)
F=lambda z,f='an':ImageFont.truetype(f+'.ttf',int(z*S));T=lambda x,y,t,z,c,f='an',a='mm',**k:d.text((x*S,y*S),t,font=F(z,f),fill=c,anchor=a,**k)
T(1800,72,'INTEGRATORE ALIMENTARE PER SPORTIVI',46,'#fff',stroke_width=int(4*S),stroke_fill='#050a1e')
Y0=(255,204,0)
for i,l in enumerate(FL.split('|')):
    a,bq=l.split('=');x=1800+(i-1)*345
    d.rounded_rectangle([(x-163)*S,892*S,(x+163)*S,1082*S],14*S,fill=(5,7,14),outline=Y0,width=int(5*S));T(x,956,a,92,Y0,'ru');T(x,1042,bq,44,'#fff')
d.rounded_rectangle([1420*S,1156*S,2180*S,1262*S],12*S,fill=(5,7,14));T(1800,1209,sys.argv[4],52,'#fff')
if sub=='PUMP':
    # lati: tabella e testi
    def box(x0,x1):d.rounded_rectangle([x0*S,60*S,x1*S,1084*S],16*S,fill=(8,10,17),outline=(70,130,230),width=int(4*S))
    box(2640,3560);y=112;T(2680,y,'VALORI PER DOSE (31 g)',48,Y0,'an','lm')
    for a,c in [('Glicerolo in polvere (GlycoPump®)','10 g'),('  di cui glicerolo','6,5 g'),('L-citrullina (Kyowa Quality®)','6 g'),('Creatina monoidrato (Creapure®)','3,4 g'),('  di cui creatina','3 g'),('Barbabietola rossa e.s. (nitrati 60 mg)','3 g'),('L-tirosina (Ajipure®)','2 g'),('Betaina anidra (BetaPower®)','1,5 g'),('Citicolina (Cognizin®)','500 mg'),('Sodio','393 mg'),('Potassio (15% VNR*)','300 mg'),('Caffeina aggiunta','0 mg')]:
        y+=59;d.line([2680*S,(y-29)*S,3520*S,(y-29)*S],fill=(60,72,100),width=2);T(2680,y,a,40,'#fff',a='lm');T(3520,y,c,40,'#fff',a='rm')
    y+=52;T(2680,y,'*Valori Nutritivi di Riferimento, Reg. UE 1169/2011',29,'#c4ccda',a='lm')
    def para(x,y,t,z,wd):
        ln='';f=F(z)
        for q in t.split():
            if f.getlength(ln+q)>wd*S:T(x,y,ln,z,'#fff',a='ls');y+=z*1.17;ln=''
            ln+=q+' '
        T(x,y,ln,z,'#fff',a='ls');return y+z*1.17
    y+=54;T(2680,y,"MODO D'USO",40,Y0,a='lm');para(2680,y+58,"1 dose al giorno in 600 ml di acqua, 45 minuti prima dell'allenamento. Bere altri 400 ml nell'attesa.",35,840)
    box(40,960);y=122
    for t,c,z in [('INGREDIENTI','Glicerolo in polvere [glicerolo, biossido di silicio], L-citrullina, creatina monoidrato, barbabietola rossa (Beta vulgaris L.) radice e.s. tit. 2% nitrati, L-tirosina, betaina anidra, correttore di acidità: acido citrico; sale, aroma, potassio citrato, citicolina, antiagglomerante: biossido di silicio; edulcorante: sucralosio.',34),('INDICAZIONI','La creatina aumenta le prestazioni fisiche in caso di attività ripetitive, di breve durata e ad alta intensità (con 3 g al giorno). Il potassio contribuisce alla normale funzione muscolare.',34),('AVVERTENZE','Non superare la dose giornaliera consigliata. Gli integratori non sostituiscono una dieta varia ed equilibrata e uno stile di vita sano. Tenere fuori dalla portata dei bambini. Prodotto destinato ai soli adulti. Non utilizzare in gravidanza e allattamento. Non assumere altri integratori di creatina, betaina o citicolina nello stesso giorno. In caso di patologie o uso di farmaci consultare il medico. Bozza grafica, non per la vendita.',33)]:
        T(80,y,t,42,Y0,a='ls');y=para(80,y+44,c,z,840)+22
    print('fine testi',y)
im.save(sys.argv[5])
