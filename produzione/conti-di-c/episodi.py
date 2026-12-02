# I CONTI DI C — copioni dei reel (formato a costo zero, 02/12/2026)
# Ogni segmento: p = posa di C (tazza, penna, cappello, gesto, largo, fermo, none)
#                s = scheda mostrata da quando la voce arriva a questo segmento (None = resta la precedente)
#                v = testo letto dalla voce (Julian, ElevenLabs); niente simboli, numeri come si dicono
#                soldi = valore del contatore «SOLDI DI C» (si anima fino a qui); tempo = etichetta in alto a sinistra
# Schede: tit(sopra, righe) · num(sopra, val, pre, suf, sotto) · vs(a, b, va, vb, ko) · lista(sopra, voci)
#         scontrino(sopra, righe[[voce, cifra]], tot) · barre(sopra, voci[[nome, valore, colore]]) · regola(n, righe) · lati(a, b)
# Righe: "*parola" = riquadro viola, "!parola" = riquadro rosso (solo perdite).
# hook = (parlato, scritto, visivo) dalla guida 140 hook (theory/rif-hook/SINTESI-140-HOOK.md)

EPISODI = []

def ep(**k):
    EPISODI.append(k)

# 1 ─────────────────────────────────────────────────────────────
ep(id="K1", slug="caffe", titolo_cop=["IL CAFFÈ DA", "*60.000 €"], tema="caffè al bar ogni giorno",
   hook=("Cosa rischi: ogni giorno che rimandi…", "UN CAFFÈ = 60.000 €?", "Oggetto in mano: C con la tazza + cifra enorme a 0 s"),
   didascalia="Un caffè al bar al giorno. 40 anni. Ho fatto i conti con numeri tondi e il risultato non è quello che pensi.\n\nTu lo rinunceresti?",
   seg=[
    dict(p="tazza", s=dict(t="num", sopra="UN CAFFÈ AL GIORNO PER 40 ANNI", val=60341, suf=" €"), soldi=0, tempo="GIORNO 1",
         v="Questo caffè a C costa sessantamila euro. E no, non è un bar di lusso."),
    dict(s=dict(t="scontrino", sopra="IL BAR SOTTO CASA", righe=[["caffè", "1,30 €"]], tot="1,30 €"),
         v="Uno e trenta. Ogni mattina, prima del lavoro, da quando ha venticinque anni."),
    dict(p="gesto", s=dict(t="num", sopra="IN UN ANNO", val=474, suf=" €", sotto="365 caffè"), soldi=-474, tempo="ANNO 1",
         v="In un anno sono quattrocentosettantaquattro euro. Fastidioso, ma niente di grave."),
    dict(s=dict(t="num", sopra="IN 40 ANNI", val=18980, suf=" €", sotto="fino alla pensione"), soldi=-18980, tempo="ANNO 40",
         v="In quarant'anni, fino alla pensione, diciottomilanovecentottanta euro. Una macchina, bevuta in piedi al bancone."),
    dict(p="penna", s=dict(t="tit", sopra="ASPETTA", righe=["NON È", "*FINITA"]),
         v="Ma il numero vero è un altro. Perché quei soldi, se non li spendi, possono lavorare."),
    dict(s=dict(t="vs", a="AL BANCONE", b="MESSI DA PARTE", va="18.980 €", vb="60.341 €", ko="a"),
         v="Stessi trentanove euro e mezzo al mese, messi da parte con un rendimento del cinque per cento l'anno. Dopo quarant'anni sono sessantamila euro."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["È UNA", "*SIMULAZIONE"]),
         v="Onestà: è una simulazione. Il cinque per cento non è garantito e il caffè non è il nemico."),
    dict(p="gesto", s=dict(t="tit", sopra="IL PUNTO", righe=["NON È IL CAFFÈ", "È *L'ABITUDINE"]),
         v="Il punto è un altro. Le spese piccole e fisse sono le più care, perché non le guardi mai."),
    dict(p="largo", s=dict(t="regola", n=1, righe=["UNA SPESA PICCOLA", "OGNI GIORNO", "È UNA SPESA *GRANDE"]),
         v="Regola di C numero uno. Una spesa piccola, ogni giorno, è una spesa grande."),
    dict(p="tazza", s=dict(t="lati", a="IL CAFFÈ AL BAR È SACRO", b="SONO SESSANTAMILA EURO"),
         v="Da una parte chi dice: il caffè al bar è sacro, lasciatemelo. Dall'altra chi dice: sono sessantamila euro. Che ne dite?"),
   ])

# 2 ─────────────────────────────────────────────────────────────
ep(id="K2", slug="pranzo", titolo_cop=["LA PAUSA PRANZO", "*100.000 €"], tema="pranzo fuori contro schiscetta",
   hook=("Confronto: due colleghi, stesso stipendio", "STESSO STIPENDIO, 100.000 € DI DIFFERENZA", "Grafica A contro B a 0 s"),
   didascalia="Due colleghi. Stesso stipendio, stessa scrivania. Uno pranza al bar, uno si porta la schiscetta. Dopo 30 anni la differenza è enorme.\n\nTu da che parte stai?",
   seg=[
    dict(p="gesto", s=dict(t="vs", a="C", b="IL COLLEGA", va="BAR", vb="SCHISCETTA", ko=None), soldi=0, tempo="GIORNO 1",
         v="C e il suo collega prendono lo stesso stipendio. Dopo trent'anni, uno ha centomila euro in più. Indovina chi."),
    dict(p="largo", s=dict(t="scontrino", sopra="PAUSA PRANZO DI C", righe=[["piatto", "7,50 €"], ["acqua", "1,00 €"], ["caffè", "1,50 €"]], tot="10,00 €"),
         v="C a pranzo va al bar. Un piatto, l'acqua, il caffè. Dieci euro."),
    dict(s=dict(t="scontrino", sopra="IL COLLEGA", righe=[["pasta da casa", "2,00 €"], ["frutta", "1,00 €"]], tot="3,00 €"),
         v="Il collega si porta la pasta da casa. Tre euro, a stare larghi."),
    dict(p="penna", s=dict(t="num", sopra="DIFFERENZA AL GIORNO", val=7, suf=" €", sotto="220 giorni di lavoro"), soldi=-7, tempo="GIORNO 1",
         v="Sette euro di differenza. Per duecentoventi giorni di lavoro l'anno."),
    dict(s=dict(t="num", sopra="IN UN ANNO", val=1540, suf=" €", sotto="una vacanza"), soldi=-1540, tempo="ANNO 1",
         v="Sono millecinquecentoquaranta euro l'anno. Una vacanza, ogni anno, lasciata sul bancone."),
    dict(s=dict(t="num", sopra="IN 10 ANNI", val=15400, suf=" €"), soldi=-15400, tempo="ANNO 10",
         v="In dieci anni, quindicimilaquattrocento euro."),
    dict(p="cappello", s=dict(t="tit", sopra="E SE LI METTE DA PARTE?", righe=["IL COLLEGA", "*INVESTE"]),
         v="Ma il collega fa una cosa in più. I centoventotto euro che risparmia ogni mese li mette da parte."),
    dict(s=dict(t="barre", sopra="DOPO 30 ANNI · RENDIMENTO 5% L'ANNO", voci=[["C", 0, "rosso"], ["IL COLLEGA", 106806, "viola"]]), soldi=-106806, tempo="ANNO 30",
         v="Con il cinque per cento l'anno, dopo trent'anni ha centoseimila euro. C ha tanti scontrini."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["IL RENDIMENTO", "*NON È GARANTITO"]),
         v="Onestà: è una simulazione, il rendimento non è garantito, e pranzare con i colleghi ha un valore."),
    dict(p="gesto", s=dict(t="regola", n=2, righe=["NON CONTA QUANTO", "GUADAGNI, MA QUANTO", "*TI RESTA"]),
         v="Regola di C numero due. Non conta quanto guadagni, ma quanto ti resta."),
    dict(p="largo", s=dict(t="lati", a="LA PAUSA PRANZO NON SI TOCCA", b="CENTOMILA EURO SONO CENTOMILA EURO"),
         v="Da una parte chi dice: la pausa pranzo è l'unico momento libero, non si tocca. Dall'altra chi dice: centomila euro sono centomila euro. Che ne dite?"),
   ])

# 3 ─────────────────────────────────────────────────────────────
ep(id="K3", slug="abbonamenti", titolo_cop=["6 ABBONAMENTI", "*6.352 €"], tema="abbonamenti dimenticati",
   hook=("Domanda: sai quanti abbonamenti stai pagando?", "QUANTI NE PAGHI SENZA SAPERLO?", "Tanti oggetti: le icone degli abbonamenti che cadono una sull'altra"),
   didascalia="Sei abbonamenti da pochi euro. Nessuno sembra caro. Messi insieme, in dieci anni, sono più di seimila euro.\n\nQuanti ne paghi tu?",
   seg=[
    dict(p="penna", s=dict(t="num", sopra="ABBONAMENTI DI C IN 10 ANNI", val=6352, suf=" €", sotto="e ne usa due"), soldi=0, tempo="MESE 1",
         v="C paga seimilatrecentocinquanta euro per cose che non guarda. E se ne accorge solo adesso."),
    dict(s=dict(t="lista", sopra="IL SUO ESTRATTO CONTO", voci=["FILM E SERIE · 12,99", "MUSICA · 10,99", "SPORT · 9,99", "CLOUD · 4,99", "APP FITNESS · 7,99", "GIORNALE · 5,99"]),
         v="Film e serie. Musica. Lo sport. Lo spazio per le foto. L'app di allenamento. Il giornale online."),
    dict(p="gesto", s=dict(t="tit", sopra="OGNUNO DA SOLO", righe=["SEMBRA", "*POCO"]),
         v="Ognuno da solo sembra niente. Meno di una pizza."),
    dict(s=dict(t="num", sopra="AL MESE", val=52.94, suf=" €", dec=2), soldi=-53, tempo="MESE 1",
         v="Insieme fanno cinquantadue euro e novantaquattro al mese."),
    dict(s=dict(t="num", sopra="IN UN ANNO", val=635, suf=" €"), soldi=-635, tempo="ANNO 1",
         v="Seicentotrentacinque euro l'anno."),
    dict(p="cappello", s=dict(t="tit", sopra="IL TRUCCO", righe=["IL RINNOVO", "*AUTOMATICO"]),
         v="E il trucco è tutto qui. Il rinnovo è automatico, il prezzo è piccolo, e tu smetti di vederlo."),
    dict(s=dict(t="tit", sopra="C APRE L'APP DELLA BANCA", righe=["NE USA", "!DUE SU SEI"]),
         v="C controlla l'ultimo mese. Ne ha usati due. Due su sei."),
    dict(p="largo", s=dict(t="num", sopra="IN 10 ANNI", val=6352, suf=" €", sotto="4 su 6 inutili"), soldi=-6352, tempo="ANNO 10",
         v="In dieci anni sono seimilatrecentocinquanta euro. Più di quattromila per servizi che non usa."),
    dict(p="penna", s=dict(t="lista", sopra="IL TEST DI C · UNA VOLTA AL MESE", voci=["APRI L'ESTRATTO CONTO", "CERCA OGNI ADDEBITO FISSO", "NON L'HAI USATO? DISDICI"]),
         v="Il test di C, una volta al mese. Apri l'estratto conto. Cerca ogni addebito fisso. Non l'hai usato in trenta giorni? Disdici. Se ti manca, lo riattivi."),
    dict(p="gesto", s=dict(t="regola", n=3, righe=["QUELLO CHE SI RINNOVA", "DA SOLO", "*VA CONTROLLATO"]),
         v="Regola di C numero tre. Quello che si rinnova da solo, va controllato da te."),
    dict(p="tazza", s=dict(t="lati", a="SONO POCHI EURO, CHI SE NE FREGA", b="È UNO STIPENDIO REGALATO"),
         v="Da una parte chi dice: sono pochi euro, chi se ne frega. Dall'altra chi dice: in dieci anni è uno stipendio regalato. Che ne dite?"),
   ])

# 4 ─────────────────────────────────────────────────────────────
ep(id="K4", slug="palestra", titolo_cop=["LA PALESTRA A", "!26 € A INGRESSO"], tema="palestra pagata e non usata",
   hook=("Scenario: gennaio, C si iscrive in palestra", "26 € PER UN ALLENAMENTO", "Disastro annunciato: C col cappello e l'abbonamento annuale in mano"),
   didascalia="Gennaio. C si iscrive in palestra con l'annuale scontato. A dicembre fa i conti di quanto gli è costato ogni allenamento.\n\nMensile o annuale?",
   seg=[
    dict(p="cappello", s=dict(t="num", sopra="UN ALLENAMENTO DI C", val=26, suf=" €", sotto="in una palestra normale"), soldi=0, tempo="1 GENNAIO",
         v="Per C ogni allenamento costa ventisei euro. E la sua palestra costa trentanove euro al mese."),
    dict(p="gesto", s=dict(t="vs", a="MENSILE", b="ANNUALE", va="49 € AL MESE", vb="39 € AL MESE", ko=None),
         v="Primo gennaio. C si iscrive. Al banco gli dicono: il mensile è quarantanove euro, ma con l'annuale paghi trentanove. Risparmi centoventi euro."),
    dict(s=dict(t="num", sopra="ANNUALE, TUTTO SUBITO", val=468, suf=" €"), soldi=-468, tempo="1 GENNAIO",
         v="C firma l'annuale. Quattrocentosessantotto euro. Ha appena risparmiato, pensa."),
    dict(p="penna", s=dict(t="barre", sopra="INGRESSI DI C", voci=[["GENNAIO", 12, "viola"], ["FEBBRAIO", 4, "viola"], ["MARZO", 2, "viola"], ["APRILE → DICEMBRE", 0, "rosso"]]), tempo="DICEMBRE",
         v="Gennaio, dodici allenamenti. Febbraio, quattro. Marzo, due. Da aprile a dicembre, zero."),
    dict(s=dict(t="tit", sopra="TOTALE", righe=["18", "*ALLENAMENTI"]),
         v="Diciotto allenamenti in tutto l'anno."),
    dict(p="largo", s=dict(t="num", sopra="468 € ÷ 18", val=26, suf=" €", sotto="a ingresso"), soldi=-468,
         v="Quattrocentosessantotto diviso diciotto. Ventisei euro a ingresso. Più di un personal trainer in certe città."),
    dict(p="gesto", s=dict(t="vs", a="ANNUALE", b="MENSILE PER 3 MESI", va="468 €", vb="147 €", ko="a"),
         v="Con il mensile, fermandosi a marzo, avrebbe speso centoquarantasette euro. Lo sconto gli è costato trecentoventi euro."),
    dict(p="fermo", s=dict(t="tit", sopra="IL MECCANISMO", righe=["LO SCONTO", "*SCOMMETTE CONTRO DI TE"]),
         v="Non è una truffa. È un meccanismo. L'annuale conviene a chi ci va davvero, e il prezzo è fatto su chi non ci andrà."),
    dict(p="penna", s=dict(t="regola", n=4, righe=["PAGA L'ANNUALE", "SOLO DOPO TRE MESI", "*CHE CI VAI"]),
         v="Regola di C numero quattro. Paga l'annuale solo dopo tre mesi che ci vai davvero."),
    dict(p="cappello", s=dict(t="lati", a="L'ANNUALE MI OBBLIGA AD ANDARE", b="L'ANNUALE È UN REGALO ALLA PALESTRA"),
         v="Da una parte chi dice: l'annuale mi obbliga ad andarci. Dall'altra chi dice: è un regalo alla palestra. Che ne dite?"),
   ])

# 5 ─────────────────────────────────────────────────────────────
ep(id="K5", slug="sigarette", titolo_cop=["UN PACCHETTO AL GIORNO", "!151.000 €"], tema="costo delle sigarette in 30 anni",
   hook=("Rivelazione: il prezzo vero di un pacchetto", "6 € OGGI. 151.000 € DOMANI", "Conto alla rovescia 3-2-1 prima della cifra"),
   didascalia="Niente prediche sulla salute: solo i conti. Un pacchetto al giorno, per trent'anni.\n\nSe fumi, quanto pensavi che fosse?",
   seg=[
    dict(p="fermo", s=dict(t="num", sopra="UN PACCHETTO AL GIORNO", val=151887, suf=" €", sotto="in 30 anni"), soldi=0, tempo="GIORNO 1",
         v="Centocinquantunomila euro. È quello che C brucia, letteralmente, in trent'anni. Niente prediche sulla salute. Solo conti."),
    dict(p="gesto", s=dict(t="scontrino", sopra="IL TABACCAIO", righe=[["un pacchetto", "6,00 €"]], tot="6,00 €"),
         v="C fuma un pacchetto al giorno. Diciamo sei euro, numero tondo."),
    dict(s=dict(t="num", sopra="IN UN ANNO", val=2190, suf=" €"), soldi=-2190, tempo="ANNO 1",
         v="Sono duemilacentonovanta euro l'anno. Più di uno stipendio."),
    dict(p="penna", s=dict(t="num", sopra="IN 30 ANNI", val=65700, suf=" €", sotto="a prezzo fermo"), soldi=-65700, tempo="ANNO 30",
         v="In trent'anni, sessantacinquemilasettecento euro. E stiamo facendo finta che il prezzo non salga mai."),
    dict(s=dict(t="tit", sopra="MA", righe=["SE QUEI SOLDI", "*LAVORASSERO?"]),
         v="Ora immagina che C smetta, e metta da parte gli stessi sei euro al giorno."),
    dict(p="largo", s=dict(t="vs", a="IN FUMO", b="MESSI DA PARTE AL 5%", va="65.700 €", vb="151.887 €", ko="a"),
         v="Con un rendimento del cinque per cento l'anno, dopo trent'anni sono centocinquantunomila euro. Una casa, in tante città italiane."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["SMETTERE", "*NON È FACILE"]),
         v="Onestà: è una simulazione, il rendimento non è garantito, e smettere non è una questione di volontà e basta."),
    dict(p="gesto", s=dict(t="tit", sopra="UN TRUCCO CHE AIUTA", righe=["SPOSTA I 6 €", "*OGNI SERA"]),
         v="Ma c'è un trucco che aiuta tanti. Ogni giorno senza sigarette, sposti sei euro su un conto a parte. E guardi il numero salire."),
    dict(p="penna", s=dict(t="regola", n=5, righe=["UN'ABITUDINE COSTA", "QUELLO CHE COSTA", "PER *30 ANNI"]),
         v="Regola di C numero cinque. Un'abitudine non costa il suo prezzo. Costa il suo prezzo per trent'anni."),
    dict(p="cappello", s=dict(t="lati", a="È UN PIACERE, I CONTI NON C'ENTRANO", b="CENTOCINQUANTAMILA EURO, ALTRO CHE PIACERE"),
         v="Da una parte chi dice: è un piacere mio, i conti non c'entrano. Dall'altra chi dice: centocinquantamila euro, altro che piacere. Che ne dite?"),
   ])

# 6 ─────────────────────────────────────────────────────────────
ep(id="K6", slug="revolving", titolo_cop=["3.000 € DI DEBITO", "!PER 10 ANNI"], tema="carta revolving e rata minima",
   hook=("Negativo: prima di pagare la rata minima, guarda questo", "LA RATA PIÙ COMODA È LA PIÙ CARA", "Disastro annunciato: la rata che scende e il debito che resta"),
   didascalia="C ha 3.000 euro sulla carta revolving e sceglie la rata più bassa possibile. Esempio con un tasso del 16,5% l'anno: guarda quanto paga alla fine.\n\nTu quale rata sceglieresti?",
   seg=[
    dict(p="fermo", s=dict(t="num", sopra="INTERESSI PAGATI DA C", val=3381, suf=" €", sotto="su un debito di 3.000 €"), soldi=0, tempo="MESE 1",
         v="C ha un debito di tremila euro. Ne paga di interessi tremilatrecentottanta. Più del debito stesso."),
    dict(p="gesto", s=dict(t="tit", sopra="LA CARTA REVOLVING", righe=["SPENDI ORA", "*PAGHI A RATE"]),
         v="Tutto parte da una carta revolving. Spendi adesso, e ripaghi un po' alla volta, con gli interessi."),
    dict(s=dict(t="num", sopra="ESEMPIO", val=16.5, suf=" %", dec=1, sotto="di interessi l'anno"),
         v="Nel nostro esempio il tasso è del sedici e mezzo per cento l'anno. Su queste carte non è raro."),
    dict(p="penna", s=dict(t="lista", sopra="LA BANCA GLI CHIEDE: CHE RATA VUOI?", voci=["100 € AL MESE", "60 € AL MESE", "50 € AL MESE"]),
         v="La banca gli chiede: che rata vuoi? Cento, sessanta o cinquanta euro al mese?"),
    dict(s=dict(t="tit", sopra="C SCEGLIE", righe=["LA PIÙ", "*COMODA"]), soldi=-50, tempo="MESE 1",
         v="C sceglie la più comoda. Cinquanta euro. Quasi non se ne accorge."),
    dict(p="largo", s=dict(t="barre", sopra="QUANTO PAGA DI INTERESSI", voci=[["100 € AL MESE · 3 ANNI", 895, "viola"], ["60 € AL MESE · 7 ANNI", 2110, "viola"], ["50 € AL MESE · 11 ANNI", 3381, "rosso"]]), soldi=-3381, tempo="ANNO 11",
         v="Con cento euro al mese finiva in poco più di tre anni, con ottocentonovantacinque euro di interessi. Con cinquanta ci mette quasi undici anni. E di interessi paga tremilatrecentottanta euro."),
    dict(p="fermo", s=dict(t="tit", sopra="IL MOTIVO", righe=["LA RATA PICCOLA", "!PAGA SOLO GLI INTERESSI"]),
         v="Il motivo è semplice. Con una rata piccola, i primi anni paghi soprattutto interessi. Il debito scende piano piano."),
    dict(p="gesto", s=dict(t="vs", a="RATA 50 €", b="RATA 100 €", va="6.381 €", vb="3.895 €", ko="a"),
         v="In totale, con la rata comoda C restituisce seimilatrecentottanta euro. Con quella più alta, tremilaottocentonovantacinque."),
    dict(p="penna", s=dict(t="regola", n=6, righe=["LA RATA PIÙ COMODA", "È QUASI SEMPRE", "LA PIÙ *CARA"]),
         v="Regola di C numero sei. La rata più comoda è quasi sempre la più cara."),
    dict(p="cappello", s=dict(t="lati", a="LA RATA BASSA MI FA VIVERE", b="MEGLIO STRINGERE E CHIUDERE PRESTO"),
         v="Da una parte chi dice: la rata bassa mi fa respirare ogni mese. Dall'altra chi dice: meglio stringere e chiudere presto. Che ne dite?"),
   ])

# 7 ─────────────────────────────────────────────────────────────
ep(id="K7", slug="auto-maxirata", titolo_cop=["L'AUTO DA 317 € AL MESE", "!E POI?"], tema="auto a rate con maxi rata finale",
   hook=("Problema: la rata bassa dell'auto nuova", "317 € AL MESE… E POI 12.000 €", "Freccia e testo sulla rata, poi la maxi rata che cade dall'alto"),
   didascalia="Auto da 25.000 euro, rata da 317 euro al mese. Sembra un affare. Poi arriva il quarto anno.\n\nTu l'avresti firmato?",
   seg=[
    dict(p="gesto", s=dict(t="num", sopra="L'AUTO NUOVA DI C", val=317, suf=" € AL MESE", sotto="per 3 anni"), soldi=0, tempo="GIORNO 1",
         v="C compra un'auto nuova da venticinquemila euro a trecentodiciassette euro al mese. Ma tra tre anni arriva una lettera."),
    dict(p="penna", s=dict(t="scontrino", sopra="IL CONTRATTO", righe=[["prezzo auto", "25.000 €"], ["anticipo", "5.000 €"], ["36 rate da", "317 €"], ["tasso", "6,99 %"]], tot="?"),
         v="Il contratto dice: anticipo cinquemila euro, trentasei rate da trecentodiciassette, tasso del sei e novantanove. Fin qui tutto chiaro."),
    dict(s=dict(t="num", sopra="RATE PAGATE IN 3 ANNI", val=11408, suf=" €"), soldi=-16408, tempo="ANNO 3",
         v="In tre anni C paga undicimilaquattrocento euro di rate. Più l'anticipo, sedicimilaquattrocento."),
    dict(p="fermo", s=dict(t="tit", sopra="MA L'AUTO COSTAVA 25.000 €", righe=["MANCANO", "!12.000 €"]),
         v="Ma l'auto costava venticinquemila. E il debito non è finito. Mancano dodicimila euro."),
    dict(s=dict(t="tit", sopra="SI CHIAMA", righe=["MAXI RATA", "*FINALE"]),
         v="Si chiama maxi rata finale. Era scritta nel contratto, un po' più in basso."),
    dict(p="largo", s=dict(t="lista", sopra="LE TRE STRADE DI C", voci=["PAGARE 12.000 € SUBITO", "FINANZIARE LA MAXI RATA", "RIDARE L'AUTO E RICOMINCIARE"]),
         v="Adesso C ha tre strade. Pagare dodicimila euro subito. Fare un altro finanziamento sulla maxi rata. Oppure ridare l'auto, alle condizioni del contratto, e ricominciare da capo."),
    dict(p="gesto", s=dict(t="num", sopra="TOTALE SE TIENE L'AUTO", val=28408, suf=" €", sotto="3.408 € di interessi"), soldi=-28408, tempo="ANNO 3",
         v="Se se la tiene e paga tutto, l'auto gli costa ventottomilaquattrocento euro. Tremilaquattrocento di interessi."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["NON È UNA TRUFFA", "È *UN AFFITTO"]),
         v="Onestà: non è una truffa. Per chi cambia auto ogni tre anni può avere senso. Ma è più simile a un affitto che a un acquisto."),
    dict(p="penna", s=dict(t="regola", n=7, righe=["NON GUARDARE LA RATA", "GUARDA *IL TOTALE"]),
         v="Regola di C numero sette. Non guardare la rata. Guarda il totale."),
    dict(p="cappello", s=dict(t="lati", a="COSÌ HO SEMPRE L'AUTO NUOVA", b="COSÌ NON È MAI MIA"),
         v="Da una parte chi dice: così ho sempre l'auto nuova. Dall'altra chi dice: così non è mai mia. Che ne dite?"),
   ])

# 8 ─────────────────────────────────────────────────────────────
ep(id="K8", slug="mutuo", titolo_cop=["MUTUO A 30 ANNI", "!+33.700 €"], tema="mutuo 20 contro 30 anni",
   hook=("Confronto: stessa casa, due durate", "STESSA CASA, 33.700 € IN PIÙ", "Grafica A contro B a 0 s"),
   didascalia="Stessa casa, stesso mutuo da 150.000 euro, stesso tasso del 3,5%. Cambia solo la durata. Ecco quanto costano 10 anni in più.\n\n20 o 30 anni?",
   seg=[
    dict(p="gesto", s=dict(t="vs", a="20 ANNI", b="30 ANNI", va="58.785 €", vb="92.484 €", ko="b"), soldi=0, tempo="ANNO 0",
         v="Stessa casa. Stesso mutuo. Ma uno paga trentatremila euro in più di interessi. Solo per aver scelto un numero."),
    dict(p="penna", s=dict(t="scontrino", sopra="IL MUTUO DI C", righe=[["casa", "150.000 €"], ["tasso fisso", "3,5 %"]], tot="?"),
         v="C compra casa. Mutuo da centocinquantamila euro, tasso fisso al tre e mezzo per cento."),
    dict(s=dict(t="vs", a="RATA A 20 ANNI", b="RATA A 30 ANNI", va="870 €", vb="674 €", ko=None),
         v="Venti anni, rata da ottocentosettanta euro. Trenta anni, seicentosettantaquattro. Duecento euro al mese di respiro."),
    dict(p="largo", s=dict(t="tit", sopra="C SCEGLIE", righe=["TRENT'ANNI", "*PIÙ LEGGERO"]), soldi=-674, tempo="ANNO 1",
         v="C sceglie trent'anni. Sembra la scelta prudente."),
    dict(s=dict(t="barre", sopra="INTERESSI TOTALI", voci=[["20 ANNI", 58785, "viola"], ["25 ANNI", 75281, "viola"], ["30 ANNI", 92484, "rosso"]]), soldi=-92484, tempo="ANNO 30",
         v="Ma guarda gli interessi totali. A venti anni, cinquantottomila euro. A trenta, novantaduemila. Trentatremilasettecento euro di differenza."),
    dict(p="fermo", s=dict(t="tit", sopra="IL PREZZO DEL RESPIRO", righe=["200 € AL MESE", "!PER 10 ANNI IN PIÙ"]),
         v="Quei duecento euro di respiro al mese li paga con dieci anni di rate in più."),
    dict(p="gesto", s=dict(t="tit", sopra="LA VIA DI MEZZO", righe=["30 ANNI", "*+ RIMBORSI"]),
         v="Ma c'è una via di mezzo. Prendere trent'anni, e quando può versare qualcosa in più per chiudere prima. Prima controlla nel contratto che si possa fare senza penali."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["LA RATA GIUSTA", "È *QUELLA SOSTENIBILE"]),
         v="Onestà: la rata più alta conviene solo se la reggi anche nei mesi brutti. Sennò il risparmio diventa un problema."),
    dict(p="penna", s=dict(t="regola", n=8, righe=["OGNI ANNO DI MUTUO", "IN PIÙ", "*HA UN PREZZO"]),
         v="Regola di C numero otto. Ogni anno di mutuo in più ha un prezzo. Fatti dire quale."),
    dict(p="cappello", s=dict(t="lati", a="MEGLIO LA RATA BASSA E DORMIRE", b="MEGLIO SOFFRIRE E FINIRE PRIMA"),
         v="Da una parte chi dice: meglio la rata bassa e dormire tranquilli. Dall'altra chi dice: meglio stringere i denti e finire prima. Che ne dite?"),
   ])

# 9 ─────────────────────────────────────────────────────────────
ep(id="K9", slug="conto-fermo", titolo_cop=["10.000 € SUL CONTO", "!VALGONO 8.200"], tema="soldi fermi sul conto e inflazione",
   hook=("Controcorrente: tenere i soldi fermi non è prudenza", "I TUOI SOLDI SUL CONTO SI RESTRINGONO", "Errore voluto: il numero sul conto che si restringe come un glitch"),
   didascalia="C tiene 10.000 euro fermi sul conto «per sicurezza». Dieci anni dopo il numero è uguale. Quello che ci compra, no.\n\nTu quanto tieni fermo?",
   seg=[
    dict(p="fermo", s=dict(t="num", sopra="I 10.000 € DI C, TRA 10 ANNI", val=8203, suf=" €", sotto="di potere d'acquisto"), soldi=10000, tempo="ANNO 0",
         v="C ha diecimila euro sul conto. Non li tocca mai. E tra dieci anni varranno ottomiladuecento euro."),
    dict(p="gesto", s=dict(t="tit", sopra="C PENSA", righe=["SUL CONTO", "*SONO AL SICURO"]),
         v="C pensa che lì siano al sicuro. E in un certo senso è vero: il numero non scende mai."),
    dict(p="penna", s=dict(t="tit", sopra="MA C'È", righe=["L'INFLAZIONE"]),
         v="Ma c'è l'inflazione. I prezzi salgono, piano, ogni anno."),
    dict(s=dict(t="num", sopra="IPOTESI", val=2, suf=" % L'ANNO", sotto="l'obiettivo della BCE"),
         v="Prendiamo il due per cento l'anno. È l'obiettivo della Banca centrale europea, quindi un'ipotesi gentile."),
    dict(p="largo", s=dict(t="barre", sopra="QUANTO COMPRANO 10.000 €", voci=[["OGGI", 10000, "viola"], ["TRA 5 ANNI", 9057, "viola"], ["TRA 10 ANNI", 8203, "rosso"]]), soldi=8203, tempo="ANNO 10",
         v="Oggi diecimila euro comprano diecimila euro di cose. Tra cinque anni, circa novemila. Tra dieci, ottomiladuecento."),
    dict(p="fermo", s=dict(t="scontrino", sopra="E POI C'È LA BANCA", righe=[["bollo sopra 5.000 € di giacenza media", "34,20 € l'anno"], ["in 10 anni", "342 €"]], tot="342 €"), soldi=7861,
         v="E poi c'è il bollo. Se la giacenza media supera i cinquemila euro, sono trentaquattro euro e venti l'anno. In dieci anni, altri trecentoquaranta."),
    dict(p="gesto", s=dict(t="tit", sopra="RISULTATO", righe=["HA PERSO", "!QUASI 2.200 €"]),
         v="Senza fare niente, C ha perso quasi duemiladuecento euro di valore. Fermo non vuol dire sicuro."),
    dict(p="penna", s=dict(t="lista", sopra="COSA FA ADESSO C", voci=["TIENE UN CUSCINETTO PER LE EMERGENZE", "IL RESTO NON LO LASCIA DORMIRE", "PRIMA SI INFORMA, POI SCEGLIE"]),
         v="Cosa fa adesso C? Tiene sul conto un cuscinetto per le emergenze. Il resto non lo lascia dormire. E prima di sceglierci qualcosa, si informa bene. Ogni investimento ha i suoi rischi."),
    dict(p="largo", s=dict(t="regola", n=9, righe=["FERMO", "NON VUOL DIRE", "*SICURO"]),
         v="Regola di C numero nove. Fermo non vuol dire sicuro."),
    dict(p="tazza", s=dict(t="lati", a="SUL CONTO ALMENO DORMO TRANQUILLO", b="SUL CONTO PERDI SOLDI DORMENDO"),
         v="Da una parte chi dice: sul conto almeno dormo tranquillo. Dall'altra chi dice: sul conto perdi soldi mentre dormi. Che ne dite?"),
   ])

# 10 ────────────────────────────────────────────────────────────
ep(id="K10", slug="dieci-anni", titolo_cop=["10 ANNI DI RITARDO", "!-69.000 €"], tema="interesse composto: iniziare a 25 o a 35 anni",
   hook=("Esperienza: C inizia a 35, il fratello a 25", "HA VERSATO MENO E HA DI PIÙ", "Grafica A contro B: due barre che crescono"),
   didascalia="Due fratelli. Cento euro al mese ciascuno. Uno inizia a 25 anni, l'altro a 35. A 65 anni la differenza non è di 12.000 euro.\n\nA che età hai iniziato tu?",
   seg=[
    dict(p="gesto", s=dict(t="vs", a="C · DA 35 ANNI", b="IL FRATELLO · DA 25", va="83.226 €", vb="152.602 €", ko="a"), soldi=0, tempo="ETÀ 25",
         v="C e suo fratello mettono da parte la stessa cifra. Ma a sessantacinque anni il fratello ha quasi il doppio. Per colpa di un compleanno."),
    dict(p="penna", s=dict(t="tit", sopra="IL PATTO", righe=["100 € AL MESE", "*FINO A 65 ANNI"]),
         v="Il patto è semplice. Cento euro al mese, fino a sessantacinque anni, con un rendimento del cinque per cento l'anno."),
    dict(s=dict(t="tit", sopra="IL FRATELLO", righe=["INIZIA A", "*25 ANNI"]),
         v="Il fratello inizia a venticinque anni."),
    dict(p="tazza", s=dict(t="tit", sopra="C", righe=["INIZIA A 35", "!«C'È TEMPO»"]), tempo="ETÀ 35",
         v="C dice: c'è tempo. E inizia a trentacinque."),
    dict(p="largo", s=dict(t="vs", a="VERSATI DA C", b="VERSATI DAL FRATELLO", va="36.000 €", vb="48.000 €", ko=None), soldi=36000, tempo="ETÀ 65",
         v="A sessantacinque anni C ha versato trentaseimila euro. Il fratello quarantottomila. Dodicimila di differenza. Fin qui, tutto normale."),
    dict(s=dict(t="barre", sopra="QUANTO HANNO A 65 ANNI", voci=[["C", 83226, "rosso"], ["IL FRATELLO", 152602, "viola"]]), soldi=83226,
         v="Ma guarda quanto hanno. C, ottantatremila euro. Il fratello, centocinquantaduemila."),
    dict(p="fermo", s=dict(t="num", sopra="DIFFERENZA", val=69376, suf=" €", sotto="per 12.000 € versati in più"),
         v="Sessantanovemila euro di differenza. Per dodicimila versati in più."),
    dict(p="gesto", s=dict(t="tit", sopra="SI CHIAMA", righe=["INTERESSE", "*COMPOSTO"]),
         v="Si chiama interesse composto. I guadagni producono altri guadagni. E gli anni più potenti sono i primi, non gli ultimi."),
    dict(p="fermo", s=dict(t="tit", sopra="ONESTÀ", righe=["IL 5% NON È", "*GARANTITO"]),
         v="Onestà: il cinque per cento non è garantito, ci sono anni buoni e anni brutti. Ma il tempo resta il pezzo più importante."),
    dict(p="penna", s=dict(t="regola", n=10, righe=["IL MOMENTO MIGLIORE", "ERA DIECI ANNI FA.", "IL SECONDO È *OGGI"]),
         v="Regola di C numero dieci. Il momento migliore per iniziare era dieci anni fa. Il secondo migliore è oggi."),
    dict(p="cappello", s=dict(t="lati", a="A VENT'ANNI BISOGNA VIVERE", b="A VENT'ANNI BISOGNA INIZIARE"),
         v="Da una parte chi dice: a vent'anni bisogna vivere, non risparmiare. Dall'altra chi dice: a vent'anni bisogna iniziare. Che ne dite?"),
   ])

if __name__ == "__main__":
    tot = 0
    for e in EPISODI:
        n = sum(len(s["v"]) + 1 for s in e["seg"])
        tot += n
        print(e["id"], e["slug"], n, "caratteri ≈", round(n / 14.5), "s")
    print("TOTALE", tot)
