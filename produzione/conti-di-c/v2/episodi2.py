"""I CONTI DI C — v2 cartone (02/12/2026).

Ogni reel è una lista di «beat». Un beat ha:
  scena   sfondo: carta, aeroporto, cucina, negozio, banca, bar, casa, strada, concessionario, ufficio
  posa    neutro conserte indica indica_su mani_testa spallucce pollice fianchi mento tasche soldi telefono saluto legge presenta stop
  espr    normale felice shock arrabbiato dubbio triste furbo sicuro
  c       dove sta C: centro sinistra destra piccolo grande via
  v       testo del narratore   (oppure)   cv  battuta di C (voce di C)
          dentro il testo «|» segna i momenti in cui entrano gli elementi: a=1 è il primo «|», a=0 l'inizio del beat
  el      elementi grafici (vedi ContiC2.tsx): titolo num cartello emoji etichetta timbro lista lavagna scontrino barre vs sondaggio raggi flash
  cont    contatore in alto {label, val}
  chips   etichette fisse sotto il contatore

Fatti: ogni reel ha la sua lista di fonti in FONTI.
"""


def B(scena, posa, espr, testo=None, c="centro", cv=None, el=(), cont=None, chips=None, guarda=0):
    return {"scena": scena, "posa": posa, "espr": espr, "c": c, "v": testo, "cv": cv, "el": list(el), "cont": cont, "chips": chips, "guarda": guarda}


R1 = {
    "id": "R1", "slug": "volo-ritardo",
    "cop": {"scena": "aeroporto", "posa": "mani_testa", "espr": "shock", "emoji": "✈️", "righe": ["Volo in ritardo?", "Ti devono *600 €*"]},
    "fonti": ["Regolamento (CE) n. 261/2004, art. 7", "Corte di giustizia UE, Sturgeon C-402/07 (ritardo di 3 ore = cancellazione)",
              "Corte di giustizia UE, C-28/20 del 23/03/2021 (sciopero del personale della compagnia non è circostanza eccezionale)", "ENAC, Carta dei diritti del passeggero"],
    "beats": [
        B("aeroporto", "conserte", "dubbio", "La compagnia aerea ti deve seicento euro. |E spera con tutto il cuore che tu non lo scopra mai. |Basta un ritardo di tre ore all'arrivo.",
          el=[{"k": "titolo", "righe": ["Ti devono *600 €*"], "y": 300, "a": 0}, {"k": "emoji", "e": "✈️", "x": 540, "y": 600, "s": 230, "a": 0, "anim": "trema"},
              {"k": "emoji", "e": "🙏", "x": 840, "y": 780, "s": 150, "a": 1}, {"k": "etichetta", "testo": "ritardo ≥ 3 ore", "col": "giallo", "x": 400, "y": 840, "a": 2}], cont={"label": "RIMBORSO", "val": 0}),
        B("aeroporto", "mani_testa", "shock", cv="Seicento euro? Per un ritardo?", c="grande", el=[{"k": "flash", "a": 0}]),
        B("carta", "indica", "furbo", "Ecco come funziona, in quattro passi. |Il quarto è quello che le compagnie sperano tu non sappia.",
          el=[{"k": "titolo", "righe": ["*4 passi*", "per farti pagare"], "y": 330, "a": 0}, {"k": "emoji", "e": "🤫", "x": 830, "y": 760, "s": 200, "a": 1}]),
        B("aeroporto", "indica", "sicuro", "Passo uno: conta le ore all'arrivo, non alla partenza. |Se atterri con tre ore o più di ritardo, scatta il risarcimento. |Vale per tutti i voli che partono dall'Europa, con qualsiasi compagnia. Anche quella che ti fa pagare il trolley.",
          el=[{"k": "cartello", "sopra": "PASSO 1", "testo": "Conta le ore", "y": 300, "a": 0}, {"k": "emoji", "e": "⏰", "x": 540, "y": 640, "s": 210, "a": 0, "anim": "trema"},
              {"k": "etichetta", "testo": "3 ore o più", "col": "verde", "ok": True, "x": 540, "y": 780, "a": 1}, {"k": "etichetta", "testo": "partenza dall'UE", "col": "viola", "x": 540, "y": 900, "a": 2, "rot": 2}],
          chips=[{"t": "3 ore all'arrivo", "ok": True}]),
        B("carta", "presenta", "normale", "Passo due: la cifra dipende dalla distanza. |Fino a millecinquecento chilometri, duecentocinquanta euro. |Fino a tremilacinquecento, quattrocento. |Oltre, seicento.",
          c="piccolo",
          el=[{"k": "cartello", "sopra": "PASSO 2", "testo": "Conta i km", "y": 250, "a": 0},
              {"k": "barre", "y": 420, "a": 1, "voci": [{"s": "fino a 1.500 km", "v": 250, "a": 1}, {"s": "fino a 3.500 km", "v": 400, "a": 2}, {"s": "oltre 3.500 km", "v": 600, "col": "verde", "a": 3}]}],
          cont={"label": "RIMBORSO", "val": 600}, chips=[{"t": "3 ore all'arrivo", "ok": True}, {"t": "250-600 €", "ok": True}]),
        B("casa", "tasche", "triste", cv="E io che ho preso un panino da nove euro e sono tornato a casa."),
        B("casa", "telefono", "sicuro", "Passo tre: il risarcimento non arriva da solo. |Lo chiedi tu, con il modulo sul sito della compagnia. |Se non ti rispondono, lo segnali all'ENAC.",
          el=[{"k": "cartello", "sopra": "PASSO 3", "testo": "Chiedilo tu", "y": 300, "a": 0}, {"k": "emoji", "e": "📩", "x": 820, "y": 700, "s": 200, "a": 1, "anim": "cade"},
              {"k": "etichetta", "testo": "ENAC", "col": "giallo", "x": 300, "y": 720, "a": 2}],
          chips=[{"t": "3 ore all'arrivo", "ok": True}, {"t": "250-600 €", "ok": True}, {"t": "modulo", "ok": True}]),
        B("aeroporto", "fianchi", "arrabbiato", "Passo quattro, quello che non ti dicono. |La compagnia risponderà con la sua frase preferita: circostanze eccezionali. |Col maltempo ha ragione. |Ma se scioperano i suoi dipendenti, non è un fulmine dal cielo: per la Corte di giustizia europea |il risarcimento te lo deve lo stesso.",
          el=[{"k": "cartello", "sopra": "PASSO 4", "testo": "La scusa", "y": 280, "a": 0}, {"k": "etichetta", "testo": "«circostanze eccezionali»", "col": "rosso", "x": 540, "y": 520, "a": 1, "size": 52},
              {"k": "emoji", "e": "⛈️", "x": 250, "y": 750, "s": 170, "a": 2}, {"k": "emoji", "e": "🪧", "x": 830, "y": 750, "s": 170, "a": 3},
              {"k": "timbro", "testo": "TI SPETTA", "col": "verde", "y": 640, "a": 4}]),
        B("aeroporto", "soldi", "felice", cv="Allora seicento euro li voglio!", c="grande", el=[{"k": "raggi", "a": 0}]),
        B("carta", "spallucce", "dubbio", "Il lato onesto. |Se ti danno un volo alternativo e arrivi con poco ritardo, la cifra può essere dimezzata. |E le agenzie che lo chiedono per te, gentilissime, si tengono spesso tra il venticinque e il trentacinque per cento.",
          el=[{"k": "titolo", "righe": ["Il lato *onesto*"], "y": 300, "a": 0}, {"k": "etichetta", "testo": "volo alternativo: −50%", "col": "rosso", "x": 540, "y": 500, "a": 1, "size": 54},
              {"k": "etichetta", "testo": "agenzie: −25/35%", "col": "rosso", "x": 540, "y": 640, "a": 2, "size": 54, "rot": 2}]),
        B("carta", "indica", "sicuro", "Ricapitolando. |Tre ore all'arrivo. |Conta i chilometri. |Chiedilo tu. |E lo sciopero del personale non è una scusa. |Salva il video, così la formula non la perdi.",
          c="destra",
          el=[{"k": "lavagna", "titolo": "Il volo in ritardo", "y": 280, "a": 0, "voci": [{"s": "3 ore all'arrivo", "a": 1}, {"s": "250 / 400 / 600 €", "a": 2}, {"s": "modulo alla compagnia", "a": 3}, {"s": "sciopero = ti spetta", "a": 4}]},
              {"k": "etichetta", "testo": "SALVA", "col": "viola", "ok": True, "x": 760, "y": 900, "a": 5}]),
        B("carta", "mento", "dubbio", "Da una parte c'è chi dice: per qualche centinaio di euro non perdo tempo. |Dall'altra chi li chiede ogni volta. |Tu da che parte stai?",
          el=[{"k": "sondaggio", "domanda": "Li chiederesti?", "a": 0}], c="centro"),
        B("aeroporto", "telefono", "furbo", cv="Io intanto controllo il volo di Natale. Col modulo già aperto.", c="centro"),
    ],
    "ig": "Volo arrivato con 3 ore di ritardo? La compagnia ti può dovere fino a 600 €. Quasi nessuno li chiede.\n\n#voliinritardo #rimborso #dirittideiconsumatori\n\nTu li hai mai chiesti?",
    "tt": "Volo in ritardo? Ti devono fino a 600 €",
}

REEL = [R1]  # la lista completa è in copioni.py
