"""Y1 — video lungo YouTube 16:9: «C compra un'auto da 25.000 €: contanti, rate, maxi rata o noleggio?».
Stessi conti del copione in ../youtube-lungo/Y1-auto-copione.md (ricontrollati il 02/12/2026 con la formula della rata francese).
Composizione Remotion: CC2W-Y1 (1920×1080).
"""
from episodi2 import B

SC = lambda *r: {"k": "scontrino", "titolo": "AUTO 25.000 € · 4 ANNI", "y": 260, "a": 0, "righe": list(r)}

Y1 = {
    "id": "Y1", "slug": "auto-4-modi", "largo": True,
    "cop": {"scena": "concessionario", "posa": "mani_testa", "espr": "shock", "emoji": "🚗", "righe": ["Quale ti costa", "*di più?*"]},
    "fonti": ["Rata francese: 20.000 € al 7,5% in 48 mesi = 483,58 €/mese; 12.000 € all'8% in 12 mesi = 1.043,86 €/mese",
              "Costo opportunità: 25.000 € al 3% netto per 4 anni = 3.138 €", "Valori di noleggio e svalutazione: medie indicative, simulazione"],
    "beats": [
        B("concessionario", "conserte", "dubbio", "Quattro persone comprano la stessa auto da venticinquemila euro. |Una paga in contanti, |una col finanziamento, |una con la maxi rata, |una col noleggio. |Dopo quattro anni, una di loro ha buttato quasi cinquemila euro più di un'altra. |E di solito è quella convinta di aver fatto l'affare.",
          el=[{"k": "titolo", "righe": ["Stessa auto", "*4 prezzi*"], "y": 300, "a": 0}, {"k": "num", "val": 25000, "suf": " €", "y": 560, "a": 0, "size": 150},
              {"k": "etichetta", "testo": "contanti", "col": "verde", "x": 300, "y": 800, "a": 1}, {"k": "etichetta", "testo": "finanziamento", "col": "viola", "x": 780, "y": 800, "a": 2},
              {"k": "etichetta", "testo": "maxi rata", "col": "giallo", "x": 300, "y": 920, "a": 3}, {"k": "etichetta", "testo": "noleggio", "col": "rosso", "x": 780, "y": 920, "a": 4},
              {"k": "timbro", "testo": "≈ 5.000 €", "y": 640, "a": 5}],
          cont={"label": "AUTO", "val": 25000}),
        B("concessionario", "indica", "furbo", "Oggi facciamo i conti veri, voce per voce, senza il sorriso del venditore. |E alla fine c'è la regola che C usa prima di firmare qualsiasi contratto per un'auto. |Spoiler: non è guardare la foto sul volantino.",
          el=[{"k": "num", "val": 4912, "suf": " €", "pre": "≈ ", "y": 330, "a": 0, "size": 170, "col": "rosso", "sotto": "di differenza"}, {"k": "emoji", "e": "🤔", "x": 540, "y": 720, "s": 200, "a": 1}]),
        B("concessionario", "pollice", "felice", cv="Io ho già deciso: la rata più bassa.", c="grande"),
        B("carta", "legge", "sicuro", "Prima le regole, così il confronto è onesto. |C tiene l'auto quattro anni |e fa quindicimila chilometri all'anno. |Dopo quattro anni un'auto così vale circa la metà: dodicimilacinquecento euro. |Assicurazione e bollo li paga C in tutti i casi, tranne nel noleggio, dove sono dentro la rata. |Numeri tondi, è una simulazione: il tuo preventivo sarà diverso, ma il metodo è lo stesso.",
          el=[{"k": "lista", "titolo": "Le *regole*", "y": 260, "a": 0, "voci": [{"s": "4 anni", "a": 1}, {"s": "15.000 km all'anno", "a": 2}, {"s": "vale 12.500 € alla fine", "a": 3}, {"s": "assicurazione e bollo: 1.000 €/anno", "a": 4}]}]),
        # modo 1
        B("strada", "soldi", "sicuro", "Modo uno: contanti. |C paga venticinquemila euro. |Dopo quattro anni rivende l'auto a dodicimilacinquecento.",
          el=[{"k": "cartello", "sopra": "MODO 1", "testo": "Contanti", "y": 300, "a": 0}, {"k": "num", "val": 12500, "da": 25000, "conta": 40, "suf": " €", "y": 560, "a": 2, "size": 150, "sotto": "valore dopo 4 anni"}],
          cont={"label": "COSTO", "val": 12500}),
        B("carta", "indica", "furbo", "Ma c'è un costo che nessuno mette nel conto. |Quei venticinquemila euro non stanno più lavorando. |Investiti al tre per cento netto, in quattro anni avrebbero fatto circa tremilacentoquaranta euro. |Si chiama costo opportunità. Nessuno te lo addebita, ed è per questo che nessuno lo conta.",
          el=[{"k": "titolo", "righe": ["Il costo *invisibile*"], "y": 300, "a": 0}, {"k": "num", "val": 3140, "pre": "+", "suf": " €", "y": 520, "a": 2, "size": 150, "col": "rosso"}, {"k": "etichetta", "testo": "costo opportunità", "col": "giallo", "x": 540, "y": 760, "a": 3}],
          cont={"label": "COSTO", "val": 15640}),
        B("carta", "presenta", "sicuro", "Aggiungiamo assicurazione e bollo: |quattromila euro in quattro anni. |Totale vero del modo uno: diciannovemilaseicentoquaranta euro.",
          c="piccolo", el=[SC({"s": "auto − rivendita", "v": "12.500", "a": 0}, {"s": "guadagno perso", "v": "3.140", "a": 0}, {"s": "assic. e bollo", "v": "4.000", "a": 1}) | {"tot": {"s": "CONTANTI", "v": "19.640 €", "a": 2}}],
          cont={"label": "COSTO", "val": 19640}, chips=[{"t": "contanti 19.640 €", "ok": True}]),
        # modo 2
        B("banca", "legge", "normale", "Modo due: finanziamento classico. |C dà cinquemila euro di anticipo e finanzia ventimila euro in quarantotto rate al sette e mezzo per cento. |La rata è di circa quattrocentottantaquattro euro al mese.",
          el=[{"k": "cartello", "sopra": "MODO 2", "testo": "Finanziamento", "y": 300, "a": 0}, {"k": "num", "val": 484, "suf": " €/mese", "y": 600, "a": 2, "size": 150}], cont={"label": "COSTO", "val": 5000}),
        B("carta", "presenta", "dubbio", "Quarantotto rate fanno ventitremiladuecentododici euro. |Gli interessi sono tremiladuecentododici. |Poi le spese: istruttoria, incasso rata, imposta. Mettiamo quattrocento euro. |A fine percorso C rivende l'auto a dodicimilacinquecento.",
          c="piccolo", el=[SC({"s": "anticipo", "v": "5.000", "a": 0}, {"s": "48 rate da 484", "v": "23.212", "a": 0}, {"s": "di cui interessi", "v": "3.212", "rosso": True, "a": 1}, {"s": "spese", "v": "400", "a": 2}, {"s": "assic. e bollo", "v": "4.000", "a": 2}, {"s": "rivendita", "v": "−12.500", "a": 3})]),
        B("carta", "presenta", "sicuro", "Totale: ventimilacentododici euro. |Più caro dei contanti di circa cinquecento euro. |Il tasso al sette e mezzo batte il tre per cento di rendimento, e la banca vince comunque. Come al casinò, ma con la cravatta.",
          c="piccolo", el=[SC({"s": "anticipo", "v": "5.000", "a": 0}, {"s": "48 rate da 484", "v": "23.212", "a": 0}, {"s": "spese", "v": "400", "a": 0}, {"s": "assic. e bollo", "v": "4.000", "a": 0}, {"s": "rivendita", "v": "−12.500", "a": 0}) | {"tot": {"s": "FINANZIAMENTO", "v": "20.112 €", "a": 0}},
                           {"k": "etichetta", "testo": "+472 € vs contanti", "col": "rosso", "x": 540, "y": 920, "a": 1}],
          cont={"label": "COSTO", "val": 20112}, chips=[{"t": "contanti 19.640 €", "ok": True}, {"t": "finanziamento 20.112 €", "ok": True}]),
        # modo 3
        B("concessionario", "indica", "arrabbiato", "Modo tre: la maxi rata. |È il preferito dei concessionari, quello delle pubblicità con la musica allegra: solo trecento euro al mese.",
          el=[{"k": "cartello", "sopra": "MODO 3", "testo": "Maxi rata", "y": 300, "a": 0}, {"k": "etichetta", "testo": "«solo 299 € al mese»", "col": "giallo", "x": 540, "y": 620, "a": 1, "size": 64}]),
        B("concessionario", "presenta", "normale", "C dà cinquemila di anticipo. |Paga trentasei rate da trecentodiciassette euro, al sei virgola novantanove per cento. |Alla fine c'è la maxi rata: dodicimila euro. |A quel punto ha tre scelte: la paga, la rifinanzia, oppure restituisce l'auto.",
          el=[{"k": "vs", "sx": "36 rate", "dx": "maxi rata", "va": "317 €", "vb": "12.000 €", "brosso": True, "y": 420, "a": 2}, {"k": "etichetta", "testo": "paga · rifinanzia · restituisce", "col": "viola", "x": 540, "y": 760, "a": 3, "size": 50}]),
        B("banca", "fianchi", "arrabbiato", "Il trucco è uno solo. |Per tre anni C paga soprattutto interessi su una cifra che non scende. |Il debito di dodicimila euro resta lì, fermo, fino all'ultimo giorno.",
          el=[{"k": "titolo", "righe": ["Il *trucco*"], "y": 300, "a": 0}, {"k": "num", "val": 12000, "suf": " €", "y": 540, "a": 2, "size": 160, "col": "rosso", "sotto": "fermi fino alla fine"}]),
        B("banca", "tasche", "triste", cv="E io i dodicimila euro dove li trovo?", c="grande"),
        B("carta", "presenta", "dubbio", "Il caso più comune: C non li ha e rifinanzia la maxi rata per altri dodici mesi, all'otto per cento. |Mille e quarantaquattro euro al mese per un anno: dodicimilacinquecentoventisei.",
          c="piccolo", el=[SC({"s": "anticipo", "v": "5.000", "a": 0}, {"s": "36 rate da 317", "v": "11.412", "a": 0}, {"s": "maxi rata rifinanziata", "v": "12.526", "rosso": True, "a": 1})]),
        B("carta", "presenta", "shock", "Con spese, assicurazione e bollo, meno la rivendita: |ventimilanovecentotrentotto euro. |Il più caro finora. |E per tre anni la rata bassa l'ha fatto sentire furbissimo.",
          c="piccolo", el=[SC({"s": "anticipo", "v": "5.000", "a": 0}, {"s": "36 rate da 317", "v": "11.412", "a": 0}, {"s": "maxi rata rifinanziata", "v": "12.526", "rosso": True, "a": 0}, {"s": "spese", "v": "500", "a": 0}, {"s": "assic. e bollo", "v": "4.000", "a": 0}, {"s": "rivendita", "v": "−12.500", "a": 0}) | {"tot": {"s": "MAXI RATA", "v": "20.938 €", "rosso": True, "a": 1}}],
          cont={"label": "COSTO", "val": 20938}, chips=[{"t": "contanti 19.640 €", "ok": True}, {"t": "finanziamento 20.112 €", "ok": True}, {"t": "maxi rata 20.938 €", "no": True}]),
        # modo 4
        B("casa", "conserte", "sicuro", "Modo quattro: noleggio a lungo termine. |C paga tremila euro di canone iniziale. |Poi quarantotto canoni da quattrocentoquarantanove euro al mese. |Dentro c'è tutto: assicurazione, bollo, manutenzione, gomme. Tutto tranne la macchina, alla fine.",
          el=[{"k": "cartello", "sopra": "MODO 4", "testo": "Noleggio", "y": 300, "a": 0}, {"k": "num", "val": 449, "suf": " €/mese", "y": 580, "a": 2, "size": 150},
              {"k": "emoji", "e": "🛡️", "x": 250, "y": 860, "s": 140, "a": 3}, {"k": "emoji", "e": "🔧", "x": 450, "y": 860, "s": 140, "a": 3}, {"k": "emoji", "e": "🛞", "x": 650, "y": 860, "s": 140, "a": 3}, {"k": "emoji", "e": "🧾", "x": 850, "y": 860, "s": 140, "a": 3}]),
        B("carta", "presenta", "dubbio", "Quarantotto canoni fanno ventunmilacinquecentocinquantadue euro. |Più tremila di anticipo: ventiquattromilacinquecentocinquantadue. |E alla fine C restituisce l'auto. Zero rivendita.",
          c="piccolo", el=[SC({"s": "canone iniziale", "v": "3.000", "a": 0}, {"s": "48 canoni da 449", "v": "21.552", "a": 0}, {"s": "rivendita", "v": "0", "rosso": True, "a": 2}) | {"tot": {"s": "NOLEGGIO", "v": "24.552 €", "rosso": True, "a": 1}}],
          cont={"label": "COSTO", "val": 24552}),
        B("strada", "stop", "arrabbiato", "E occhio: se supera i chilometri del contratto paga una penale, di solito intorno ai dieci centesimi al chilometro. |Se riconsegna l'auto con un graffio, paga anche quello. Anche se il graffio l'ha fatto il carrello del supermercato.",
          el=[{"k": "etichetta", "testo": "km in più: ~0,10 €/km", "col": "rosso", "x": 540, "y": 520, "a": 0}, {"k": "emoji", "e": "🚗", "x": 540, "y": 740, "s": 200, "a": 1, "anim": "trema"}, {"k": "etichetta", "testo": "graffi: a carico tuo", "col": "rosso", "x": 540, "y": 900, "a": 1, "rot": 2}]),
        B("casa", "mani_testa", "shock", cv="Ventiquattromila e non mi resta neanche la macchina?", c="grande", el=[{"k": "flash", "a": 0}]),
        # classifica
        B("carta", "presenta", "sicuro", "Mettiamoli in fila. |Contanti: diciannovemilaseicentoquaranta. |Finanziamento classico: ventimilacentododici. |Maxi rata rifinanziata: ventimilanovecentotrentotto. |Noleggio: ventiquattromilacinquecentocinquantadue.",
          c="piccolo", el=[{"k": "barre", "titolo": "Costo vero in *4 anni*", "y": 260, "a": 0, "voci": [{"s": "contanti", "v": 19640, "col": "verde", "a": 1}, {"s": "finanziamento", "v": 20112, "a": 2}, {"s": "maxi rata rifinanziata", "v": 20938, "col": "rosso", "a": 3}, {"s": "noleggio", "v": 24552, "col": "rosso", "a": 4}]}],
          chips=[{"t": "contanti 19.640 €", "ok": True}, {"t": "finanziamento 20.112 €", "ok": True}, {"t": "maxi rata 20.938 €", "no": True}, {"t": "noleggio 24.552 €", "no": True}]),
        B("carta", "indica", "furbo", "Tra il primo e l'ultimo ci sono quattromilanovecentododici euro. |Stessa auto, stessi quattro anni. |E se con la maxi rata C avesse cambiato auto a metà strada, portandosi dietro il debito, la differenza arriverebbe a diecimila.",
          el=[{"k": "num", "val": 4912, "suf": " €", "y": 330, "a": 0, "size": 170, "col": "rosso"}, {"k": "num", "val": 10000, "pre": "fino a ", "suf": " €", "y": 640, "a": 2, "size": 120, "col": "rosso"}]),
        # lato onesto
        B("carta", "spallucce", "dubbio", "Allora il noleggio è una truffa? |No. |Ha un senso preciso: se hai partita IVA e scarichi una parte dei costi, |se non vuoi pensieri di manutenzione, |se ti serve sapere esattamente quanto spendi ogni mese. |Stai pagando un servizio, non comprando un oggetto.",
          el=[{"k": "titolo", "righe": ["Il lato *onesto*"], "y": 300, "a": 0}, {"k": "timbro", "testo": "NO", "y": 440, "a": 1, "size": 120},
              {"k": "etichetta", "testo": "partita IVA", "col": "verde", "ok": True, "x": 540, "y": 640, "a": 2}, {"k": "etichetta", "testo": "zero pensieri", "col": "verde", "ok": True, "x": 540, "y": 760, "a": 3}, {"k": "etichetta", "testo": "spesa fissa", "col": "verde", "ok": True, "x": 540, "y": 880, "a": 4}]),
        B("carta", "mento", "sicuro", "Il problema non è il noleggio. |È sceglierlo perché la rata sembra bassa, senza aver fatto il conto totale. |Stessa cosa per la maxi rata: se alla scadenza hai i dodicimila euro da parte, il conto migliora molto.",
          el=[{"k": "etichetta", "testo": "il problema: guardare solo la rata", "col": "rosso", "x": 540, "y": 520, "a": 1, "size": 50}]),
        # tre numeri
        B("concessionario", "indica", "sicuro", "Quando sei dal concessionario, chiedi solo tre numeri. |Il primo: il TAEG, non il TAN. Il TAEG contiene le spese, il TAN no. |Il secondo: l'importo totale dovuto, la somma di tutto quello che pagherai. |Il terzo: quanto varrà l'auto alla fine, e chi si prende quel rischio.",
          el=[{"k": "lista", "titolo": "3 numeri da *chiedere*", "y": 260, "a": 0, "voci": [{"s": "TAEG, non TAN", "a": 1, "nota": "contiene le spese"}, {"s": "importo totale dovuto", "a": 2}, {"s": "valore finale garantito", "a": 3, "nota": "chi si prende il rischio?"}]}]),
        B("concessionario", "fianchi", "furbo", "Se il venditore ti parla solo della rata mensile, |sta vendendo la rata. |Non l'auto.",
          el=[{"k": "timbro", "testo": "VENDE LA RATA", "size": 100, "y": 560, "a": 1}]),
        # regola
        B("carta", "indica_su", "sicuro", "La regola di C. |Prima di firmare, moltiplica la rata per il numero dei mesi, |aggiungi anticipo e maxi rata, |togli quello che ti resta in mano alla fine. |Se non riesci a fare questo conto da solo, il contratto non è ancora pronto per la tua firma.",
          el=[{"k": "lavagna", "titolo": "La regola di C", "numeri": False, "ultimaGialla": True, "y": 260, "a": 0, "voci": [{"s": "rata × mesi", "a": 1}, {"s": "+ anticipo + maxi rata", "a": 2}, {"s": "− quello che ti resta", "a": 3}, {"s": "non torna? non firmi", "a": 4}]}]),
        # chiusura
        B("carta", "mento", "dubbio", "Da una parte c'è chi dice: l'auto si compra in contanti o non si compra. |Dall'altra chi dice: con l'inflazione conviene pagare a rate e tenersi la liquidità. |Tu da che parte stai? |Scrivilo nei commenti, e se hai un preventivo vero, metti i numeri: li rifacciamo in un prossimo video.",
          el=[{"k": "sondaggio", "domanda": "Contanti o rate?", "sx": "CONTANTI", "dx": "RATE", "a": 0}]),
        B("concessionario", "saluto", "felice", cv="Io intanto prendo la bici. Ciao!", c="centro"),
    ],
    "yt_titolo": "Ho fatto i conti: contanti, rate, maxi rata o noleggio? (auto da 25.000 €)",
    "yt_descr": "Stessa auto da 25.000 €, 4 modi di pagarla, 4 anni: contanti 19.640 €, finanziamento 20.112 €, maxi rata rifinanziata 20.938 €, noleggio 24.552 €. I conti voce per voce e i 3 numeri da chiedere sempre al concessionario.\n\nSimulazione con numeri tondi, non è consulenza finanziaria. Voce generata con AI. C è un personaggio AI, dietro c'è Marco.",
}
