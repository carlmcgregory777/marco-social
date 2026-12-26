# lati: tabella e testi
def box(x0,x1):d.rounded_rectangle([x0*S,60*S,x1*S,1084*S],16*S,fill=None,outline=None)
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
