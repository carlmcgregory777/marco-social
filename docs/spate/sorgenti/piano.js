const{chromium}=require('playwright'),fs=require('fs'),{svg,PIENA}=require('./logo.js');
const T=(h,r,w)=>`<table>${w?'<colgroup>'+w.map(x=>`<col style="width:${x}%">`).join('')+'</colgroup>':''}<tr>${h.map(x=>`<th>${x}</th>`).join('')}</tr>${r.map(x=>`<tr>${x.map(y=>`<td>${y}</td>`).join('')}</tr>`).join('')}</table>`;
const A=(u,t)=>`<a href="${u}">${t}</a>`;
const h=`<!DOCTYPE html><html lang=it><meta charset=utf8><title>SPATE: piano per raccogliere i fondi</title><style>
@font-face{font-family:A;src:url(a9.ttf)}@page{size:A4;margin:17mm 16mm}*{box-sizing:border-box}
body{font:10.6pt/1.45 "Liberation Sans",Arial,sans-serif;color:#2b1014;margin:0}h1,h2,h3{font-family:A;font-weight:400;letter-spacing:-.01em;line-height:1.1;break-after:avoid}
h1{font-size:30pt;margin:0}h2{font-size:18pt;margin:26pt 0 7pt;color:#3d0a12}h3{font-size:12pt;margin:13pt 0 3pt}p,ul,ol{margin:0 0 7pt}ul,ol{padding-left:16pt}li{margin-bottom:3pt}
table{width:100%;border-collapse:collapse;margin:5pt 0 10pt;font-size:9.4pt;line-height:1.35}th{background:#ff4a26;color:#3d0a12;text-align:left;padding:5pt 6pt}td{border-bottom:1px solid #ebcfc8;padding:5pt 6pt;vertical-align:top}tr{break-inside:avoid}
a{color:#b02a0d}.hero{background:#ff4a26;color:#3d0a12;padding:22pt;margin-bottom:14pt}.hero p{font-size:12.5pt;margin:8pt 0 0;max-width:430pt}.box{background:#ffe3dc;padding:11pt 13pt;margin:8pt 0 12pt;break-inside:avoid}.box>:last-child{margin-bottom:0}.msg{border:1.5px solid #ff4a26;padding:12pt;break-inside:avoid}</style>
<div class=hero>${svg(PIENA,'#ffe3dc','width:190pt;display:block;margin-bottom:18pt')}<h1>Piano per raccogliere i fondi</h1><p>Dove lanciare, quanto serve, cosa offrire, chi coinvolgere. 26 dicembre 2026.</p></div>
<div class=box><h3 style="margin-top:0">In breve</h3><ul>
<li><b>Kickstarter: sconsigliato per Pump.</b> Tutte le copie delle sue regole che ho trovato vietano le bevande energetiche. Indiegogo vieta gli integratori in modo esplicito.</li>
<li><b>Meglio una campagna uguale, ma sul nostro sito:</b> stessi pacchetti, stessa scadenza, commissioni circa 2% invece di 10%.</li>
<li><b>Lanciare Pump e Forza costa circa 134.000 €</b>, imprevisti compresi. La linea completa circa 220.000 €. La prova per capire se la gente compra: circa 3.200 €.</li>
<li><b>La campagna da sola non paga tutto.</b> Con i prezzi attuali serve un socio o capitale prima. Per questo Theory conta più della piattaforma.</li></ul></div>
<img src="spate-linea.jpg" style="width:100%;height:190pt;object-fit:cover">
<h2>1. Dove si può fare</h2>
${T(['Piattaforma','Cosa dicono le regole','Giudizio'],[
['Kickstarter',`Le copie trovate elencano ${A('https://www.merchantmaverick.com/reviews/kickstarter-review/','cibi e bevande energetiche')} tra le cose vietate. Alcune copie vecchie vietano anche ${A('http://rbwhitaker.wikidot.com/forum/t-779514/kickstater-guidelines','gli integratori')}. La pagina ufficiale non si è aperta da qui: va letta da te.`,'Pump: quasi certamente no. Forza e Sali: dubbio, da chiedere per iscritto.'],
['Indiegogo',`Le ${A('https://www.indiegogo.com/en/terms/contentpolicy','regole ufficiali')} mettono gli integratori tra i prodotti vietati.`,'No.'],
['Eppela, Produzioni dal Basso, Ulule','Commissioni tra 3% e 8% secondo le fonti. Nessuna regola sugli integratori trovata.','Possibile. Chiedere prima per iscritto.'],
['Sito nostro','Valgono le leggi italiane su integratori e vendita online, non il regolamento di una piattaforma.','Consigliato.']],[20,52,28])}
<p>Se Kickstarter desse l’ok scritto, l’Italia è tra i ${A('https://help.kickstarter.com/hc/en-us/articles/115005128594','Paesi ammessi')}. Servono 18 anni, documento italiano, conto corrente e carta intestati a chi raccoglie i fondi. Con una società vanno verificati anche i titolari.</p>
<h2>2. Cosa insegnano i progetti simili</h2>
${T(['Progetto','Risultato','Lezione per noi'],[
['Soylent, pasto in polvere',`Obiettivo 100.000 $, arrivata a ${A('https://www.bevnet.com/news/2015/soylent-2-0-puts-algae-in-a-bottle/','oltre 3 milioni')} di preordini. Usava Tilt, non Kickstarter.`,`Il più grande caso trovato è fuori da Kickstarter. Però ${A('https://www.crowdfundinsider.com/2014/01/29806-self-crowdfunding-superstar-soylent-delays-shipping/','consegnò in ritardo')}: prima il terzista, poi la data.`],
['Exo, barrette proteiche di grillo',`${A('https://en.wikipedia.org/wiki/Exo_Inc.','54.911 $')} su 20.000 $ richiesti`,'Una sola idea strana, facile da raccontare.'],
['PODlife, proteine in capsule',`${A('https://www.kickstarter.com/projects/podlife/podlife-protein-in-pods/faqs','51.666 $')} da 849 persone`,'Vinse il formato, non la formula. Circa 61 $ a testa.'],
['Greenbelly, pasto da viaggio',`${A('https://www.crowdcrux.com/how-a-healthy-meal-on-the-go-raised-17k-on-kickstarter/','oltre 17.000 $')} da più di 250 persone`,'Un pubblico preciso: chi cammina in montagna.'],
['Genki-Su, aceto da bere',`${A('https://www.foodnavigator.com/Article/2015/01/16/Kickstarter-helped-Genki-Su-launch-but-isn-t-ideal-for-foods-drinks/','14.450 $')} da 279 persone`,'La stampa di settore dice che la piattaforma non è l’ideale per cibo e bevande.'],
['Protygo, mini shake proteico',`${A('https://www.kickstarter.com/projects/protygo/protygo-worlds-smallest-protein-shake','6.303 €')} da 54 persone, Austria`,'Senza un pubblico già pronto si resta piccoli.']],[24,38,38])}
<p>Il cibo è una delle categorie più difficili: arriva all’obiettivo tra il ${A('https://guildframe.com/guides/kickstarter-statistics-by-category','26%')} e il ${A('https://kicksonar.com/categories/food','39%')} dei progetti, secondo la fonte. Non ho trovato nessun pre-workout o creatina andati forte su Kickstarter.</p>
<p><b>Cosa copiamo:</b> una sola idea visibile (l’asta che mostra quante dosi restano), un pubblico preciso, una lista di persone pronta prima del lancio, una data di consegna larga.</p>
<h2 style="break-before:page">3. Quanto serve</h2>
${T(['Tappa','Cosa comprende','Totale con 20% di imprevisti'],[
['1. Prova','Ricerca marchio, primi campioni, controllo dei testi, sito con lista d’attesa, 500 € di pubblicità','<b>3.240 €</b>'],
['2. Lancio','Società, 1.000 Pump da 20 dosi, 1.000 da 10, 1.000 Forza, analisi, assicurazione, sito, video, influencer','<b>133.704 €</b>'],
['3. Linea completa','Tutto il lancio, più 1.000 Sali e 1.000 Sonno e più comunicazione','<b>219.769 €</b>']],[18,56,26])}
<p>Nel lancio, 55.000 € sono produzione, 56.420 € costi fissi e 22.284 € imprevisti. Le voci sono tutte nel foglio di calcolo allegato: cambi un numero blu e il resto si aggiorna.</p>
<p>Sono stime mie, non preventivi. Dati con una fonte: notifica al Ministero ${A('https://apex-srl.pro/guide/notifica-integratori-ministero-salute/','160,20 € a prodotto')}, marchio europeo ${A('https://adoraip.com/trademarks/eu-trademark-registration','850 € per una classe')}. Per l’assicurazione non ho trovato prezzi pubblici. Non sono compresi stipendi, tasse sugli utili, una sede.</p>
<h3>Perché la campagna non basta</h3>
<p>Il pacchetto principale, Pump più Forza a 72 €, lascia poco: 12,72 € su Kickstarter, 18,48 € sul sito. Con quei soldi si pagano i costi fissi.</p>
${T(['','Kickstarter','Nostro sito','Nostro sito, Pump snella'],[
['Coppie da vendere per coprire tutto','5.325','3.665','2.766'],['Incasso necessario','383.400 €','263.880 €','185.322 €'],
['Se il 70% dei costi fissi (47.393 €) lo mette un socio','1.598 coppie','1.100 coppie','830 coppie'],['Obiettivo della campagna in quel caso','115.056 €','<b>79.200 €</b>','<b>55.610 €</b>'],['Iscritti alla lista, se compra il 5%','31.960','22.000','16.600']],[37,19,20,24])}
<p>Prima della campagna servono quindi 47.393 €, più 15.900 € per i 1.000 Pump da 10 dosi, che si rivendono dopo: <b>circa 63.000 €</b>.</p><p>La versione snella toglie citicolina, tirosina e barbabietola: la Coppia scende a 67 € e lascia 24,48 €. Il 5% è un’ipotesi: la prova serve proprio a misurarlo.</p>
<h2>4. Cosa si offre</h2>
${T(['Pacchetto','Prezzo pieno','In campagna','Resta sul sito'],[['Prova: Pump 10 dosi','29,90 €','28 €','6,49 €'],['Pump 20 dosi','49,90 €','47 €','8,88 €'],['Forza','29,90 €','26 €','10,39 €'],['<b>Coppia: Pump 20 + Forza</b>','79,80 €','<b>72 €</b>','18,48 €'],['Scorta: 2 Pump 20 + Forza','129,70 €','118 €','26,56 €'],['Linea: tutti e quattro','124,60 €','109 €','30,06 €']],[40,20,20,20])}
<p>Spedizione a parte. Lo sconto è piccolo perché di più non reggerebbe. Il prezzo pieno va davvero applicato dopo la campagna. Il pacchetto Linea si apre solo se si produce la tappa 3.</p>
<h2>5. Testo pronto per la pagina</h2>
<div class=msg><h3 style="margin-top:0;font-size:17pt">Guardi il barattolo e sai quante dosi ti restano.</h3>
<p>SPATE Pump è un pre-workout senza caffeina. Ogni ingrediente ha la sua dose scritta davanti, e un’asta sul lato segna quante ne restano.</p>
<p><b>Cosa c’è in una dose da 31 g.</b> 10 g di GlycoPump, 6 g di citrullina, 3 g di creatina, 1,5 g di betaina, 2 g di tirosina, 500 mg di citicolina. Niente miscele segrete.</p>
<p><b>Cosa possiamo dire.</b> La creatina aumenta la prestazione fisica in serie ripetute di esercizio breve e intenso, con 3 g al giorno. Per gli altri ingredienti trovi la dose, non una promessa.</p>
<p><b>Il difetto.</b> Una dose pesa 31 g: è tanta polvere, e costa più di molti pre-workout.</p>
<p><b>A cosa servono i soldi.</b> Primo lotto, analisi di laboratorio, etichette. Se non arriviamo all’obiettivo, ti rimborsiamo tutto.</p>
<p><b>Cosa può andare storto.</b> Un’analisi può non passare o una materia prima può tardare. In quel caso te lo scriviamo subito e puoi chiedere il rimborso.</p>
<p><b>Voglio la Coppia a 72 €</b></p></div>
<p style="margin-top:7pt">Da far rileggere al consulente. Le immagini 3D vanno indicate come tali finché non ci sono foto vere.</p>
<h2>6. Influencer</h2>
<p>Prima quelli che si allenano davvero e hanno un pubblico piccolo ma attento, poi un nome grosso. Il nome grosso serve il giorno del lancio, quando la pagina ha già dimostrato di vendere.</p>
${T(['Chi','Tariffa indicativa a contenuto','Cosa chiediamo'],[['8-10 creator da 10.000 a 100.000 follower',A('https://collabios.com/it/blog/fitness-influencer-italiane-2026','150-450 €')+' nel fitness','Prova vera di 3 settimane, un video, codice personale'],['2-3 sopra 100.000','600-1.500 € nel fitness','Video dell’asta delle dosi e storie nei giorni del lancio'],['1 nome top, 300.000 - 1 milione',A('https://noonic.com/risorse/guide/influencer-marketing-2026-costi-roi','5.500-9.500 €')+' in generale','Solo dopo la prova. Meglio fisso basso più percentuale']],[32,32,36])}
<p>I 12.000 € del lancio coprono circa questo gruppo. Una percentuale del 10% sulla Coppia vale 5,90 € senza IVA: è un terzo di quello che resta, quindi va contata.</p>
<p>Regole: scritta ${A('https://www.agcom.it/comunicazione/comunicati-stampa/comunicato-stampa-82','«Pubblicità» o «ADV»')} ben visibile e nessuna promessa sulla salute fuori da quelle autorizzate. Ogni creator riceve la lista delle frasi permesse.</p>
<h2>7. Green Theory</h2>
<p>È il canale più forte che possiamo avere: palestre, pubblico e capacità di prevendere. Dai tuoi appunti, la prima palestra raccolse 186.000 € di prevendite.</p>
<div class=box><p><b>Attenzione:</b> possono essere anche concorrenti. Nel 2023 Il Tirreno parlava di un loro ${A('https://www.iltirreno.it/massa/cronaca/2023/11/08/news/l-impero-theory-si-allarga-ecco-come-ci-riusciamo-1.100417128','laboratorio per integratori')}, e nelle palestre il ${A('https://www.iltirreno.it/livorno/cronaca/2026/05/26/news/palestre-greentheory-cala-il-poker-a-livorno-quarto-centro-fitness-in-via-dei-carabinieri-1.100874803','fitness bar')} vende già integratori.</p></div>
<ol><li><b>Primo passo: prova in una palestra.</b> Pump da 10 dosi al fitness bar per 60 giorni, in conto vendita. Pagano solo il venduto.</li><li><b>Se vende: più palestre.</b> Va rifatto il prezzo all’ingrosso. Pump completa oggi costa 28,70 € e, tolta l’IVA, si vende a 40,90 €: restano 12,20 € da dividere in due.</li><li><b>Se vende bene: soci.</b> Loro mettono laboratorio, palestre e capitale, noi marchio, prodotto e comunicazione. Prima di parlarne servono marchio depositato e accordo di riservatezza.</li></ol>
<h3>Messaggio pronto, da mandare solo quando ci sono i campioni</h3>
<div class=msg><p>Ciao Alex, sono Marco. Ho studiato i corsi della Theory University e ho applicato il metodo a un prodotto: SPATE, un pre-workout senza caffeina con le dosi scritte davanti e un’asta che mostra quante ne restano.</p><p>Ti propongo una prova piccola: una palestra, 60 giorni, il formato da 10 dosi al fitness bar, in conto vendita. Se non gira lo ritiro a mie spese.</p><p>So che avete già i vostri integratori. Per questo ti porto un prodotto che va accanto, non al posto.</p><p>Ti mando due barattoli da provare?</p></div>
<h2>8. Calendario</h2>
${T(['Quando','Cosa succede','Si va avanti se'],[
['Gennaio','Lettura delle regole, ricerca del nome, 3 preventivi da terzisti, primi campioni, pagina con lista d’attesa','Il nome è libero e Pump costa meno di 29 €'],
['Febbraio','Prova con 500 € di pubblicità e i primi creator. Nessun pagamento raccolto','Almeno 250 iscritti, cioè 2 € l’uno, e almeno 12 dicono di sì al prezzo'],
['Marzo - aprile','Deposito del marchio, società, campioni finali, analisi, notifica, contatto con Theory','C’è chi copre circa 63.000 €'],
['Maggio','Foto e video veri, lista d’attesa, creator che provano il prodotto','La lista basta per l’obiettivo, col tasso misurato'],
['Giugno','Campagna di 30 giorni','Obiettivo raggiunto, altrimenti rimborso a tutti'],
['Luglio - ottobre','Produzione e consegna. Data promessa: ottobre','Analisi del lotto a posto']],[19,48,33])}
<h2>9. Chi fa cosa</h2>
${T(['Io','Tu'],[['Pagina, testi, grafiche, video, email, messaggi ai terzisti e ai creator, conti, risposte pronte alle domande','Documento, conto corrente, verifica dell’identità, firme, pagamenti'],['Impostazione della campagna, passo per passo, con te collegato','Assaggio dei campioni, video in cui ci sei tu, telefonate importanti'],['Controllo dei numeri ogni settimana','Ultimo ok prima di ogni invio o pubblicazione']],[50,50])}
<p>Servono anche tre persone vere: commercialista (IVA sugli incassi e società), consulente per le etichette, avvocato (preordini, recesso, rimborsi). I soldi dei preordini vanno tenuti fermi fino al raggiungimento dell’obiettivo.</p></html>`;
fs.writeFileSync('piano.html',h);(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+__dirname+'/piano.html');await p.pdf({path:'SPATE-piano-fondi.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})();
