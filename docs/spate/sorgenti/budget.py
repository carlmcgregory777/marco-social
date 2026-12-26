from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
wb=Workbook();K='3D0A12';OR=PatternFill('solid',fgColor='FF4A26');PI=PatternFill('solid',fgColor='FFE3DC');BL=Font(color='1F3FE0')
def head(ws,r,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v);c.font=Font(bold=True,color=K);c.fill=OR;c.alignment=Alignment(wrap_text=True,vertical='center')
def widths(ws,w):
    for i,x in enumerate(w,1):ws.column_dimensions[L(i)].width=x
E='#,##0 "€"';E2='#,##0.00 "€"';P='0%'
# Ipotesi
a=wb.active;a.title='Ipotesi';a['A1']='Ipotesi (in blu: cambiale, tutto si ricalcola). Sono STIME fino ai preventivi.';a['A1'].font=Font(bold=True,size=13)
head(a,3,['Voce','Valore','Nota'])
H=[('IVA sulle vendite',.22,'Caso prudente. Scende al 10% se la Dogana classifica il prodotto nella voce 2106',P),
('Commissioni Kickstarter',.10,'5% piattaforma + 3-5% pagamenti',P),
('Commissioni sito proprio',.02,'Solo pagamento con carta, stima',P),
('Imprevisti',.20,'Restiamo larghi',P)]
for i,(n,v,t,f) in enumerate(H,4):a.cell(i,1,n);c=a.cell(i,2,v);c.font=BL;c.number_format=f;a.cell(i,3,t)
head(a,10,['Prodotto','Costo al pezzo','Prezzo pieno IVA inclusa'])
for i,(n,c1,p1) in enumerate([('Pump 20 dosi, formula completa',28.7,49.9),('Pump 10 dosi, formula completa',15.9,29.9),('Forza 90 dosi',10.4,29.9),('Sali 20 dosi',7.5,19.9),('Sonno 60 dosi',10.5,24.9),('Pump 20 dosi, formula snella',18.7,44.9)],11):
    a.cell(i,1,n)
    for j,v in((2,c1),(3,p1)):c=a.cell(i,j,v);c.font=BL;c.number_format=E2
widths(a,[38,18,75])
# Budget
b=wb.create_sheet('Budget');b['A1']='Quanti soldi servono, per tappa';b['A1'].font=Font(bold=True,size=13)
head(b,3,['Voce','1. Prova','2. Lancio Pump + Forza','3. Linea completa (totale)','Nota'])
R=[('PRODUZIONE',),
('Pezzi Pump 20 dosi',0,1000,1000,'Pezzi, non euro'),('Pezzi Pump 10 dosi',0,1000,1000,'Pezzi'),('Pezzi Forza',0,1000,1000,'Pezzi'),('Pezzi Sali',0,0,1000,'Pezzi'),('Pezzi Sonno',0,0,1000,'Pezzi'),
('Costo della produzione','P','P','P','Pezzi per costo al pezzo. Lotto minimo tipico: circa 1.000'),
('SVILUPPO E REGOLE',),
('Formula, gusti, campioni e stabilità',800,5000,9000,'Terzista'),('Analisi di laboratorio',0,2500,5000,'Microbiologia, metalli, titoli'),
('Consulente regolatorio',300,1500,2800,'Etichette e testi'),('Notifica al Ministero',0,320.4,640.8,'160,20 € a prodotto'),
('Marchio: ricerca e deposito UE',600,2400,2400,'850 € la prima classe, più ricerca e professionista'),
('Avvocato: contratti, condizioni di vendita, licenze',0,2500,3500,''),('Impianti sleeve e tappi colorati',0,3000,6000,''),
('SOCIETÀ',),
('Apertura società e notaio',0,2500,2500,''),('Commercialista, un anno',0,3000,3500,''),('Assicurazione RC prodotto, un anno',0,2000,3000,'Nessun prezzo pubblico trovato: chiedere al broker'),
('VENDITA',),
('Sito, email e strumenti',200,1200,1800,'Il montaggio lo faccio io'),('Foto e video con barattoli veri',300,4000,6000,'Non si possono usare solo immagini 3D'),
('Influencer',0,12000,30000,'Compensi fissi'),('Pubblicità',500,10000,25000,'300-500 € bastano per la prova'),('Prodotti omaggio ai creator',0,1500,3000,''),
('Magazzino, resi e spedizioni non coperte',0,3000,6000,'')]
r=4;prow={};cost=[]
for x in R:
    b.cell(r,1,x[0])
    if len(x)==1:
        for j in range(1,6):b.cell(r,j).fill=PI
        b.cell(r,1).font=Font(bold=True)
    else:
        b.cell(r,5,x[4]);b.cell(r,5).alignment=Alignment(wrap_text=True)
        if x[0].startswith('Pezzi'):prow[x[0]]=r
        for j in(2,3,4):
            c=b.cell(r,j);cl=L(j)
            if x[1]=='P':c.value='='+'+'.join(f'{cl}{pr}*Ipotesi!$B${11+i}' for i,pr in enumerate(prow.values()));c.number_format=E;PR=r
            else:
                c.value=x[j-1];c.font=BL;c.number_format='#,##0' if x[0].startswith('Pezzi') else E
        if not x[0].startswith('Pezzi'):cost.append(r)
    r+=1
fx=r+1
for n,f in(('Totale costi fissi (senza produzione)',lambda c:'='+'+'.join(f'{c}{q}' for q in cost if q!=PR)),('Imprevisti',lambda c:f'=({c}{fx}+{c}{PR})*Ipotesi!$B$7'),('TOTALE CHE SERVE',lambda c:f'={c}{fx}+{c}{PR}+{c}{fx+1}')):
    b.cell(r+1,1,n).font=Font(bold=True)
    for j in(2,3,4):c=b.cell(r+1,j,f(L(j)));c.number_format=E;c.font=Font(bold=True);c.fill=PI
    r+=1
TOT=r;widths(b,[50,14,24,26,60])
# Ricompense
w=wb.create_sheet('Ricompense');w['A1']='Pacchetti della campagna. Spedizione pagata a parte da chi compra.';w['A1'].font=Font(bold=True,size=13)
head(w,3,['Pacchetto','Pump 20','Pump 10','Forza','Sali','Sonno','Prezzo pieno','Prezzo campagna','Sconto','Costo prodotti','Resta su Kickstarter','Resta sul nostro sito'])
for i,x in enumerate([('Prova: Pump 10 dosi',0,1,0,0,0,28),('Pump 20 dosi',1,0,0,0,0,47),('Forza',0,0,1,0,0,26),('Coppia: Pump 20 + Forza',1,0,1,0,0,72),('Scorta: 2 Pump 20 + Forza',2,0,1,0,0,118),('Linea: Pump 20, Forza, Sali, Sonno',1,0,1,1,1,109)],4):
    for j,v in enumerate(x[:6],1):w.cell(i,j,v)
    w.cell(i,7,'='+'+'.join(f'{L(2+q)}{i}*Ipotesi!$C${11+q}' for q in range(5)));c=w.cell(i,8,x[6]);c.font=BL
    w.cell(i,9,f'=1-H{i}/G{i}');w.cell(i,10,'='+'+'.join(f'{L(2+q)}{i}*Ipotesi!$B${11+q}' for q in range(5)))
    w.cell(i,11,f'=H{i}/(1+Ipotesi!$B$4)-H{i}*Ipotesi!$B$5-J{i}');w.cell(i,12,f'=H{i}/(1+Ipotesi!$B$4)-H{i}*Ipotesi!$B$6-J{i}')
    for j in(7,8,10,11,12):w.cell(i,j).number_format=E2
    w.cell(i,9).number_format=P
widths(w,[36]+[9]*5+[13,16,9,15,20,20])
# Obiettivo
o=wb.create_sheet('Obiettivo');o['A1']='Quanto deve incassare la campagna (tappa 2, tutti che comprano la Coppia)';o['A1'].font=Font(bold=True,size=13)
head(o,3,['Voce','Kickstarter','Nostro sito'])
rows=[('Costi fissi da coprire, imprevisti inclusi',f'=Budget!C{fx}*(1+Ipotesi!B7)',f'=Budget!C{fx}*(1+Ipotesi!B7)',E),('Quanto resta per ogni Coppia','=Ricompense!K7','=Ricompense!L7',E2),
('Coppie da vendere per il pareggio pieno','=ROUNDUP(B4/B5,0)','=ROUNDUP(C4/C5,0)','#,##0'),('Incasso per il pareggio pieno','=B6*Ricompense!H7','=C6*Ricompense!H7',E),
('',None,None,E),('Quota dei costi fissi che mette Marco o un socio',.7,.7,P),('Coppie da vendere con quella quota','=ROUNDUP(B4*(1-B9)/B5,0)','=ROUNDUP(C4*(1-C9)/C5,0)','#,##0'),('Obiettivo della campagna','=B10*Ricompense!H7','=C10*Ricompense!H7',E),
('Soldi da mettere prima','=B4*B9','=C4*C9',E),('Conversione della lista email (ipotesi)',.05,.05,P),('Iscritti alla lista che servono','=ROUNDUP(B10/B13,0)','=ROUNDUP(C10/C13,0)','#,##0')]
for i,(n,x,y,f) in enumerate(rows,4):
    o.cell(i,1,n)
    for j,v in((2,x),(3,y)):
        c=o.cell(i,j,v);c.number_format=f
        if isinstance(v,float):c.font=BL
    if n.startswith(('Obiettivo','Soldi')):
        for j in(1,2,3):o.cell(i,j).fill=PI;o.cell(i,j).font=Font(bold=True)
o['D3']='Nostro sito, Pump snella';head(o,3,['Voce','Kickstarter','Nostro sito','Nostro sito, Pump snella'])
D=['=C4','=D15/(1+Ipotesi!B4)-D15*Ipotesi!B6-Ipotesi!B16-Ipotesi!B13','=ROUNDUP(D4/D5,0)','=D6*D15',None,.7,'=ROUNDUP(D4*(1-D9)/D5,0)','=D10*D15','=D4*D9',.05,'=ROUNDUP(D10/D13,0)']
for i,v in enumerate(D,4):
    c=o.cell(i,4,v);c.number_format=o.cell(i,3).number_format
    if isinstance(v,float):c.font=BL
    if i in(11,12):c.fill=PI;c.font=Font(bold=True)
o['A15']='Prezzo della Coppia in campagna'
for q,v in(('B15','=Ricompense!H7'),('C15','=Ricompense!H7'),('D15',67)):o[q]=v;o[q].number_format=E2
o['D15'].font=BL
o['A17']='Il costo dei prodotti è già tolto da ogni Coppia. I pezzi prodotti e non venduti restano in magazzino e vanno pagati lo stesso.'
widths(o,[52,18,18,26])
for s in wb:s.freeze_panes='A4';s.sheet_view.showGridLines=False
wb.save('SPATE-budget.xlsx')
