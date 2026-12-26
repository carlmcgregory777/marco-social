# SPATE: marchio e linea di integratori, bozza del 26/12/2026

Stato: marchio SPATE, scritta e colori APPROVATI da Marco il 26/12/2026. Formula di Pump (completa o snella) e prezzi ancora da decidere.

## Marchio
- Nome: SPATE. In inglese «a river in spate» è un fiume in piena.
- Segno: la scritta sale lettera dopo lettera, come l'acqua. Nei video parte bassa e sale; da ferma si usa sempre alta. Codice in `sorgenti/logo.js`.
- Colori (fondo / scritta / testi): Pump #ff4a26 / #ffe3dc / #3d0a12. Forza #2438e6 / #d6e6ff. Sali #ffc400 / #0b3a5e. Sonno #5b1fa8 / #ecd9ff.
- Caratteri: Archivo 900 per titoli e numeri, Archivo Narrow 700 per il resto.
- Tono: frasi corte, prima il numero, solo indicazioni che si possono scrivere in etichetta. Mai scherzare su alluvioni vere.

## Confezione (richieste di Marco)
- Barattolo standard, prodotto da terzi. Trasparente, con sleeve termoretraibile stampata e una striscia lasciata scoperta con le tacche delle dosi. Chiedere al terzista: sleeve con finestra, tappo colorato di serie, tenuta della polvere alla luce.
- Lancio: Pump 20 dosi (620 g), Pump 10 dosi (310 g), Forza 90 dosi (306 g), Sali 20 dosi (660 g), Sonno 60 dosi (300 g). Pesi di Sali e Sonno stimati.

## Materie prime a marchio (richiesta di Marco: ben visibili davanti e di fianco)
- Pump: GlycoPump, Kyowa Quality, Creapure, Ajipure, BetaPower, Cognizin. Forza: Creapure. Sonno: TRAACS (magnesio). Sali: nessuna.
- Sono marchi registrati, non tutti brevetti: in etichetta si scrive «materie prime a marchio». Si possono usare solo comprando quella materia prima e con il permesso del produttore. Per il logo Creapure serve un contratto di licenza firmato con Alzchem. Le condizioni degli altri vanno chieste.
- Da confermare con i fornitori: produttore attuale di Kyowa Quality, scheda tecnica di ogni materia prima.
- Di fianco c'è la storia «Perché l'abbiamo fatto così». Solo fatti veri, nessun effetto non autorizzato. Va riletta dal consulente regolatorio.

## Prezzi (STIME, da rifare con i preventivi; conto in `sorgenti/conto.py`)
| Prodotto | Prezzo IVA inclusa | Costo stimato |
|---|---|---|
| Pump 20 dosi, formula completa | 49,90 € | 28,70 € |
| Pump 10 dosi, formula completa | 29,90 € | 15,90 € |
| Pump 20 dosi, formula snella | 44,90 € | 18,70 € |
| Pump 10 dosi, formula snella | 24,90 € | 10,90 € |
| Forza 90 dosi | 29,90 € | 10,40 € |
| Sali 20 dosi | 19,90 € | 7,50 € |
| Sonno 60 dosi | 24,90 € | 10,50 € |

Formula snella: senza citicolina, tirosina e barbabietola. Spedizione a carico del cliente, pubblicità esclusa. IVA 10% solo se la Dogana classifica il prodotto nella voce 2106, altrimenti 22%.

## Formule di tutta la linea
| Prodotto | Formula al giorno |
|---|---|
| Pump | GlycoPump 10 g, citrullina 6 g, creatina 3 g, betaina 1,5 g, citicolina 500 mg, tirosina 2 g, barbabietola 3 g, sali |
| Forza | creatina 3 g (solo nei giorni senza Pump) |
| Sali | carboidrati 30 g, sodio 460 mg, potassio 150 mg in 500 ml |
| Sonno | melatonina 1 mg, glicina 3 g, magnesio 150 mg |
| Focus | caffeina 100 mg, L-teanina 200 mg |
| Cuore | EPA + DHA 1 g |
| Ossa | calcio 400 mg, vitamina D3 25 µg, vitamina K2 75 µg |
| Difese | vitamina C 200 mg, zinco 10 mg, selenio 55 µg |
| Intestino | psillio 12 g in 3 prese con molta acqua |


## Slide per il sito (fatte il 26/12/2026)
27 immagini 2000x2000: Pump 9, Forza 6, Sali 6, Sonno 6. Consegnate a Marco in uno zip, non salvate qui. Per rifarle: `node etichette.js`, `bash run3.sh`, poi `node slide.js` e `node tavole.js`. I barattoli sono immagini 3D: prima di vendere servono foto vere e il controllo dei testi da parte del consulente.

## Raccolta fondi (26/12/2026, IN PAUSA: Marco vuole prima finire il progetto)
Piano in `SPATE-piano-fondi.pdf`, conti in `SPATE-budget.xlsx` (sorgenti: `piano.js`, `budget.py`). Kickstarter sconsigliato per Pump (le copie delle regole vietano le bevande energetiche; la pagina ufficiale non si apre da qui, va letta da Marco), Indiegogo vieta gli integratori. Consiglio: preordini sul sito proprio, dopo una prova da circa 3.200 €. Lancio Pump + Forza stimato 134.000 €, linea completa 220.000 €. Green Theory: ha già integratori propri, quindi partire da una prova in una palestra. Messaggio pronto nel PDF, NON inviato.

## Proposte scartate
«Zero Volt», «Piena», «q.b.», «Ghisa» (troppo vintage, poi in metallo liquido), «Highwater» (linee d'acqua), SPATE con onda in rilievo o stampata. Nomi già usati da altri pre-workout: Flood, Torrent, Swell.

## Da fare prima di vendere
Ricerca marchio (UIBM/EUIPO), consulente regolatorio, officina autorizzata, notifica al Ministero (una per prodotto), misura dell'osmolalità di Sali (serve 200-330 mOsm/kg per le sue indicazioni).

## Rifare le immagini
Copiare `sorgenti/` in una cartella con `a9.ttf` (Archivo 900) e `an.ttf` (Archivo Narrow 700). `pip install bpy pillow numpy`, poi `node etichette.js`, `bash run.sh`, `node tavole.js`, `node video.js`. Per lo scaffale servono anche `g0.png`-`g3.png`, etichette generiche inventate.
