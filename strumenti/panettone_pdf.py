#!/usr/bin/env python3
"""Genera il manuale «Il Panettone Artigianale Perfetto» in PDF (A4, WeasyPrint).

Uso:  pip install weasyprint
      python3 strumenti/panettone_pdf.py [uscita.pdf]
"""
import re
import sys
from pathlib import Path
from weasyprint import HTML

QUI = Path(__file__).resolve().parent
USCITA = Path(sys.argv[1] if len(sys.argv) > 1 else "Manuale_Panettone_Artigianale.pdf")
FONT = (QUI / "font-cormorant").as_uri()

CSS = """
@font-face{font-family:Corm;font-weight:600;src:url(%(F)s/cormorant-garamond-latin-600-normal.woff2)}
@font-face{font-family:Corm;font-weight:700;src:url(%(F)s/cormorant-garamond-latin-700-normal.woff2)}
@font-face{font-family:Corm;font-weight:500;font-style:italic;src:url(%(F)s/cormorant-garamond-latin-500-italic.woff2)}
@page{size:A4;margin:19mm 17mm 19mm 17mm;background:#FDFAF3;
  @top-left{content:"Il Panettone Artigianale Perfetto";font:italic 500 10pt Corm,serif;color:#8A5A12;vertical-align:bottom;padding-bottom:3mm}
  @top-right{content:string(sez);font:500 7pt Inter,sans-serif;color:#6b655c;letter-spacing:.06em;vertical-align:bottom;padding-bottom:3.6mm}
  @bottom-left{content:"Protocollo tecnico · Milanese & Mandorlato";font:7pt Inter,sans-serif;color:#6b655c}
  @bottom-right{content:"Pagina " counter(page) " di " counter(pages);font:600 8pt Inter,sans-serif;color:#8A5A12}}
@page cover{margin:16mm 17mm 17mm;@top-left{content:none}@top-right{content:none}}
@page diario{size:A4 landscape;margin:17mm 12mm 15mm}
*{box-sizing:border-box}
body{margin:0;font:9.3pt/1.45 Inter,"DejaVu Sans",sans-serif;color:#33302C;hyphens:manual}
b{font-weight:600;color:#1f1d1a}
h1,h2,h3{font-family:Corm,"Liberation Serif",serif;margin:0;color:#2B2825;break-after:avoid}
section{break-before:page}
h2{font-size:25pt;line-height:1.05;font-weight:700;padding-bottom:2.5mm;border-bottom:.5mm solid #B07D2B;margin-bottom:4mm;string-set:sez attr(data-s)}
h2 i{font-style:normal;color:#B07D2B;margin-right:2mm}
h3{font-size:15.5pt;font-weight:700;color:#8A5A12;margin:5mm 0 1.8mm}
p{margin:0 0 2.2mm}
.lead{font:italic 500 13pt/1.3 Corm,serif;color:#5a5249;margin-bottom:4mm}
table{width:100%%;border-collapse:collapse;font-size:8.5pt;line-height:1.35}
thead{display:table-header-group}
th{background:#8A5A12;color:#fff;font-weight:600;font-size:7.8pt;text-align:left;padding:2mm 2.2mm;vertical-align:bottom}
td{padding:1.75mm 2.2mm;border-bottom:.25mm solid #DCCDAE;vertical-align:top}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:#F8F0DF}
.n{text-align:right;white-space:nowrap;font-weight:600;font-variant-numeric:tabular-nums}
th.n{font-weight:600}
tr.g td{background:#EBD9B4!important;font-weight:600;color:#5c3b08;padding:1.3mm 2.2mm}
tr.t td{border-top:.4mm solid #8A5A12;font-weight:600}
.box{border:.3mm solid #CDB27C;background:#F8F0DF;padding:3.2mm 4.2mm;margin:4mm 0;break-inside:avoid}
.box h3{margin-top:0}
.box p:last-child,.box ol:last-child,.box ul:last-child{margin-bottom:0}
.alert{border:.7mm solid #7A1F2E;background:#FBEDE3}
.alert h3{color:#7A1F2E}
.alert b{color:#7A1F2E}
.nota{font-size:8.3pt}
.bord{color:#7A1F2E;font-weight:600}
ul,ol{margin:0 0 2.2mm;padding-left:5mm}li{margin-bottom:1mm}
.ck{list-style:none;padding:0;margin:0}
.ck>li{position:relative;padding-left:7mm;margin-bottom:1.8mm;break-inside:avoid}
.ck>li:before{content:"";position:absolute;left:0;top:.5mm;width:3.4mm;height:3.4mm;border:.35mm solid #8A5A12;background:#fff}
.passi{counter-reset:p;list-style:none;padding:0;margin:0}
.passi>li{counter-increment:p;position:relative;padding:0 0 2.1mm 10mm;margin:0;break-inside:avoid}
.passi>li:before{content:counter(p);position:absolute;left:0;top:-1mm;font:700 17pt/1 Corm,serif;color:#B07D2B;width:7mm;text-align:right}
.due{display:flex;gap:6mm}.due>*{flex:1}
.ing{flex:0 0 58mm!important}
.kpi{display:flex;border-top:.3mm solid #CDB27C;border-bottom:.3mm solid #CDB27C;margin:4mm 0}
.kpi div{flex:1;padding:2.2mm 3mm;border-left:.25mm solid #DCCDAE;font-size:7.8pt;line-height:1.3}
.kpi div:first-child{border-left:0}
.kpi b{display:block;font:700 16pt/1.1 Corm,serif;color:#8A5A12}
.cover{page:cover;break-before:auto;text-align:center}
.cover h1{font-size:50pt;line-height:.98;font-weight:700;margin:5mm 0 4mm}
.cover .sub{font:italic 500 17pt/1.25 Corm,serif;color:#8A5A12;margin-bottom:1.5mm}
.cover .var{font-size:10pt;font-weight:600;color:#7A1F2E;margin-bottom:5mm}
.cover table{text-align:left;font-size:10.2pt;border-top:.5mm solid #B07D2B}
.cover td{background:none!important;padding:2.6mm 2mm}
.cover td:first-child{width:39mm;font-weight:600;color:#8A5A12}
.idx{text-align:left;margin-top:8mm;columns:2;column-gap:8mm;font-size:9.8pt}
.idx a{display:block;color:inherit;text-decoration:none;padding:.8mm 0}
.idx a:after{content:leader(dotted) target-counter(attr(href),page);color:#8A5A12}
.pagd{page:diario}
.diario{table-layout:fixed;font-size:8pt}
.diario th{text-align:center;border:.25mm solid #CDB27C;font-size:7.2pt;padding:1.4mm .8mm;vertical-align:middle;line-height:1.25}
.diario td{border:.25mm solid #B99C62;height:13mm;background:#FFFEFB!important;padding:0 1mm;vertical-align:middle;font-size:7.5pt;color:#6b655c}
.diario td.r{padding:0 2mm;vertical-align:top}
.riga{border-bottom:.25mm solid #CBBB98;height:8mm}
svg{display:block;width:100%%}
h1,h2,h3,.kpi b,.passi>li:before{font-variant-numeric:lining-nums}
.gr{font-size:10.5pt}.gr table{font-size:9.6pt}.gr th{font-size:8.6pt}.gr td{padding:2.1mm 2.2mm}.gr .kpi{font-size:8.8pt}.gr .nota{font-size:9.5pt}
.gr h3{font-size:17pt}.gr .passi>li{padding-bottom:2.9mm}.gr .kpi b{font-size:18pt}
.larga td{padding-top:2.15mm;padding-bottom:2.15mm}.larga table{font-size:8.9pt}
.fitta td{padding:1.3mm 2.2mm}.fitta .box{margin:3mm 0}.fitta h3{margin-top:3.5mm}.fitta .box h3{margin-top:0}
""" % {"F": FONT}


def tab(head, rows, num=(), widths=None):
    """Tabella: ogni riga è una tupla, oppure una stringa per le righe di gruppo."""
    col = "".join(f'<col style="width:{w}%">' for w in widths) if widths else ""
    c = lambda i: ' class="n"' if i in num else ""
    out = f"<table><colgroup>{col}</colgroup><thead><tr>"
    out += "".join(f"<th{c(i)}>{h}</th>" for i, h in enumerate(head)) + "</tr></thead><tbody>"
    for r in rows:
        if isinstance(r, str):
            out += f'<tr class="g"><td colspan="{len(head)}">{r}</td></tr>'
        else:
            out += "<tr>" + "".join(f"<td{c(i)}>{x}</td>" for i, x in enumerate(r)) + "</tr>"
    return out + "</tbody></table>"


def passi(*p):
    return '<ol class="passi">' + "".join(f"<li>{x}</li>" for x in p) + "</ol>"


def check(*p):
    return '<ul class="ck">' + "".join(f"<li>{x}</li>" for x in p) + "</ul>"


def ore(t):
    h, m = t.split(":")
    return int(h) + int(m) / 60


COL = {"pm": "#B07D2B", "lav": "#5A5249", "lie": "#E3C98F", "for": "#7A1F2E", "cap": "#B98A8F"}


def gantt(h0, h1, corsie):
    """Timeline visiva: corsie = [(nome, [(inizio, fine, tipo, etichetta)])]."""
    X0, W, R = 108, 892, 34
    x = lambda t: X0 + (t - h0) / (h1 - h0) * W
    H = 24 + R * len(corsie)
    s = f'<svg viewBox="0 0 1004 {H+2}" font-family="Inter">'
    for h in range(h0, h1 + 1):
        anc = "end" if h == h1 else "middle"
        s += f'<line x1="{x(h):.1f}" x2="{x(h):.1f}" y1="20" y2="{H}" stroke="#DCCDAE" stroke-width="1"/>'
        s += f'<text x="{x(h):.1f}" y="13" font-size="12" fill="#6b655c" text-anchor="{anc}">{h%24:02d}</text>'
    for i, (nome, barre) in enumerate(corsie):
        y = 24 + i * R
        s += f'<text x="0" y="{y+20}" font-size="13" font-weight="600" fill="#33302C">{nome}</text>'
        for a, b, tipo, et in barre:
            xa, xb = x(ore(a)), x(ore(b))
            s += f'<rect x="{xa:.1f}" y="{y+3}" width="{max(xb-xa-1.5,2):.1f}" height="{R-8}" fill="{COL[tipo]}"/>'
            if et:
                f = "#33302C" if tipo == "lie" else "#fff"
                s += f'<text x="{(xa+xb)/2:.1f}" y="{y+20}" font-size="12" font-weight="600" fill="{f}" text-anchor="middle">{et}</text>'
    return s + "</svg>"


def legenda(*voci):
    return '<p class="nota" style="margin:1.5mm 0 3mm">' + " &nbsp; ".join(
        f'<span style="display:inline-block;width:3.2mm;height:3.2mm;background:{COL[k]};vertical-align:-.4mm"></span> {v}'
        for k, v in voci) + "</p>"


DISEGNO = """
<svg viewBox="0 0 300 150" style="width:106mm;margin:0 auto">
 <g stroke="#8A5A12" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M30 76C14 40 42 14 78 14s64 26 48 62z" fill="#D9A550"/>
  <path d="M30 76h96l-5 62H35z" fill="#F3E3C0"/>
  <path d="M48 76l3 62M66 76l1 62M90 76l-1 62M108 76l-3 62" fill="none" stroke-width=".8"/>
  <path d="M49 32C62 44 94 44 107 32M78 14c-7 16-7 38 0 52" fill="none" stroke="#FDFAF3" stroke-width="4"/>
  <path d="M49 32C62 44 94 44 107 32M78 14c-7 16-7 38 0 52" fill="none" stroke-width=".9"/>
  <path d="M174 80c-14-34 12-58 48-58s62 24 48 58z" fill="#B98238"/>
  <path d="M174 80h96l-5 58h-86z" fill="#F3E3C0"/>
  <path d="M192 80l3 58M210 80l1 58M234 80l-1 58M252 80l-3 58" fill="none" stroke-width=".8"/>
  <path d="M182 62c-4-22 14-35 40-35s44 13 40 35c-7 8-13 1-20 5s-13 4-20 0-13 4-20 0-13 3-20-5z" fill="#EBD3A0" stroke-width=".9"/>
  <g fill="#7B4A1C" stroke="none">
   <ellipse cx="200" cy="48" rx="7" ry="3.8" transform="rotate(-35 200 48)"/><ellipse cx="222" cy="38" rx="7" ry="3.8"/>
   <ellipse cx="244" cy="48" rx="7" ry="3.8" transform="rotate(35 244 48)"/><ellipse cx="222" cy="56" rx="7" ry="3.8" transform="rotate(12 222 56)"/></g>
  <g fill="#fff" stroke="none"><circle cx="210" cy="45" r="2"/><circle cx="233" cy="45" r="2"/><circle cx="192" cy="58" r="2"/><circle cx="252" cy="58" r="2"/><circle cx="208" cy="61" r="1.8"/><circle cx="237" cy="60" r="1.8"/><circle cx="211" cy="33" r="1.8"/><circle cx="236" cy="34" r="1.8"/></g>
 </g></svg>"""

INDICE = [("s1", "1 · Lista della spesa"), ("s2", "2 · Pasta madre e planetaria"), ("s3", "3 · Ricetta passo-passo"),
          ("s4", "4 · Cottura e anti-crollo"), ("s5", "5 · Conservazione e rigenerazione"),
          ("s6", "6 · Cronoprogramma"), ("s7", "7 · Diario di produzione")]

copertina = f"""
<section class="cover">{DISEGNO}
<h1>Il Panettone Artigianale Perfetto</h1>
<div class="sub">Protocollo Tecnico, Diario di Produzione e Guida alla Cottura</div>
<div class="var">Milanese &amp; Mandorlato</div>
<table>
<tr><td>Resa</td><td><b>2 panettoni da ~1 kg</b>: 1 Milanese Classico + 1 Mandorlato</td></tr>
<tr><td>Target struttura</td><td>Mollica filante, umidità estrema, alveolatura bilanciata (non estrema)</td></tr>
<tr><td>Attrezzatura</td><td>Planetaria domestica G3 Ferrari con gancio · pirottini bassi 17×11 cm · sonda al cuore · 4 spilloni in acciaio · spruzzino con alcol puro alimentare 95°</td></tr>
<tr><td>Metodo</td><td>Pasta madre solida, doppio impasto, 2 impasti separati (A e B)</td></tr>
<tr><td>Durata</td><td>5-7 giorni di allenamento + 2 giorni di produzione + una notte capovolti</td></tr>
<tr><td>Allergeni</td><td>Glutine, uova, latte, frutta a guscio. Controllare i solfiti su uvetta e canditi.</td></tr>
</table>
<div class="idx">{"".join(f'<a href="#{a}">{t}</a>' for a, t in INDICE)}</div>
</section>"""

tab_a = tab(
    ["Ingrediente", "Selezione consigliata", "1 impasto", "2 panettoni"],
    ["Impasto",
     ("Farina tecnica panettone", "W 380-400: Petra 6384 o Dallagiovanna Panettone Z", "280 g", "560 g"),
     ("Pasta madre solida viva", "Da pasticceria, al 3° rinfresco", "65 g", "130 g"),
     ("Acqua", "A 24 °C", "105 g", "210 g"),
     ("Zucchero semolato fine", "Grana fine, si scioglie prima", "115 g", "230 g"),
     ("Tuorli freddi", "Uova freschissime, km zero", "160 g", "320 g"),
     ("Burro di centrifuga", "Beurre d’Isigny AOP o Échiré", "160 g", "320 g"),
     ("Malto d’orzo diastasico", "In polvere", "2 g", "4 g"),
     ("Sale fino", "", "4,5 g", "9 g"),
     "Emulsione aromatica (il suo burro, 20 g per impasto, è già nel totale sopra)",
     ("Miele monoflora", "Sulla o Acacia", "15 g", "30 g"),
     ("Pasta d’arancia candita", "Agrimontana o Pariani", "25 g", "50 g"),
     ("Vaniglia Bourbon Madagascar", "Grado Gourmet", "1 bacca", "2 bacche"),
     "Sospensioni",
     ("Uvetta", "Australiana 5 Corone o Cilena Jumbo", "200 g", "400 g"),
     ("Arancia candita a cubetti", "Navel/Washington, Agrimontana o Pariani", "150 g", "300 g"),
     "Glassa mandorlata e finiture (solo per 1 panettone)",
     ("Mandorle pelate", "", "60 g", "60 g"),
     ("Nocciole pelate", "Tostate", "15 g", "15 g"),
     ("Zucchero semolato fine", "", "120 g", "120 g"),
     ("Amido di mais", "", "15 g", "15 g"),
     ("Albume", "Circa 2 uova", "65 g", "65 g"),
     ("Mandorle intere con la pelle", "Decorazione", "~25 g", "~25 g"),
     ("Granella e zucchero a velo", "Decorazione", "q.b.", "q.b."),
     ("Burro freddo per scarpatura", "Solo Milanese", "10 g", "10 g")],
    num=(2, 3), widths=(31, 41, 14, 14))

tab_b = tab(
    ["", "Cosa comprare", "Quantità", "Note"],
    ["Pasticceria locale / Molino online (es. Molino Quaglia, Dallagiovanna, Tibiona)",
     ("☐", "Pasta madre solida viva", "~300 g", "130 g per gli impasti + margine per i rinfreschi"),
     ("☐", "Farina tecnica Panettone W 380-400", "almeno 2 kg", "Petra 6384 o Dallagiovanna Panettone Z. 560 g per gli impasti, il resto per i rinfreschi"),
     ("☐", "Malto d’orzo diastasico in polvere", "4 g", "Deve essere «diastasico», cioè attivo"),
     ("☐", "Pirottini bassi 17×11 cm", "2", "Prenderne 1-2 di scorta"),
     ("☐", "Sacchetti in polipropilene da 1 kg", "2", "Per alimenti, con clip ermetiche"),
     "Fornitore dolciario / Gastronomia gourmet / Online",
     ("☐", "Burro francese di centrifuga", "320 g", "Beurre d’Isigny AOP o Échiré, dolce. Con i 10 g della scarpatura servono 330 g: prendere 2 panetti da 250 g"),
     ("☐", "Arancia candita Navel/Washington a cubetti", "300 g", "Agrimontana o Pariani"),
     ("☐", "Pasta d’arancia candita", "50 g", "Agrimontana o Pariani"),
     ("☐", "Uvetta Australiana 5 Corone o Cilena Jumbo", "400 g", "Peso da asciutta"),
     ("☐", "Vaniglia Bourbon del Madagascar, Gourmet", "2 bacche", "Morbide e lucide"),
     "Apicoltore / Bottega bio",
     ("☐", "Miele monoflora delicato di Sulla o Acacia", "30 g", "Profumo neutro: non copre il burro"),
     "Contadino a km zero",
     ("☐", "Uova freschissime", "almeno 20", "320 g di tuorli + 65 g di albume per la glassa"),
     "Supermercato / Casalinghi",
     ("☐", "Zucchero semolato fine", "350 g", "230 g impasti + 120 g glassa"),
     ("☐", "Zucchero a velo e granella di zucchero", "1 conf. l’uno", "Finitura del Mandorlato"),
     ("☐", "Mandorle pelate · Nocciole pelate", "60 g · 15 g", "Per la glassa"),
     ("☐", "Mandorle intere con la pelle", "~25 g", "Decorazione"),
     ("☐", "Amido di mais · Sale fino", "15 g · 9 g", ""),
     ("☐", "Alcol etilico puro alimentare 95°", "1 bottiglia", "Solo alimentare, mai denaturato"),
     ("☐", "Spilloni in acciaio da panettone", "4", "2 per panettone")],
    num=(2,), widths=(4, 39, 16, 41))

spesa = f"""
<section id="s1" class="larga"><h2 data-s="LISTA DELLA SPESA"><i>1</i>Lista della spesa e materie prime</h2>
<h3 style="margin-top:0">Tabella A — Grammature e specifiche</h3>{tab_a}
</section>
<section class="larga"><h3 style="margin-top:0">Tabella B — Guida agli acquisti per fornitore</h3>{tab_b}
<p class="nota" style="margin-top:3mm"><b>Ordine consigliato.</b> Online 2-3 settimane prima. Pasta madre 5-7 giorni prima. Uova 1-2 giorni prima.</p>
</section>"""

madre = f"""
<section id="s2" class="gr"><h2 data-s="PASTA MADRE"><i>2</i>Pasta madre e planetaria</h2>
<h3 style="margin-top:0">Allenamento della pasta madre</h3>
<p>Ritirare la pasta madre <b>5-7 giorni prima</b>. Usare per i rinfreschi la stessa farina tecnica del panettone. Rapporto <b>1:1:0,45</b> (pasta madre : farina : acqua).</p>
{tab(["Fase", "Frequenza", "Temperatura", "Pasta madre", "Farina", "Acqua"],
 [("Allenamento (5-7 giorni)", "1 al giorno", "18-20 °C", "100 g", "100 g", "45 g"),
  ("Giorno dell’impasto", "3 consecutivi, ogni 3,5-4 ore", "28 °C", "120 g", "120 g", "54 g")],
 num=(3, 4, 5), widths=(25, 29, 14, 12, 10, 10))}
<p style="margin-top:3mm">Il 3° rinfresco dà <b>circa 290 g</b>: 130 g vanno nei due impasti. Il resto si rinfresca e si conserva. L’esubero dei giorni prima si elimina o si usa per altri impasti.</p>
<div class="box"><h3>Check-list: La Pasta Madre è pronta per il 1° Impasto?</h3>
<p>Servono <b>tutti e 4</b> gli indicatori prima di iniziare.</p>
{check("<b>Volume e tempo.</b> Ha triplicato il volume iniziale in <b>3 ore e 30 minuti</b> (massimo 4 ore) a 28 °C.",
 "<b>Profumo.</b> Aroma lattico dolce, di yogurt fresco o panificazione pulita. <b>Zero odore acido/acetico</b> pungente e zero sentore alcolico.",
 "<b>Aspetto interno (alveolatura).</b> Al taglio mostra alveoli regolari, allungati verso l’alto e asciutti. Non collassati, non appiccicosi, non umidi.",
 "<b>Sapore.</b> Una punta assaggiata è dolce, con una nota acidula appena percettibile. Non è amara.")}
</div>
<div class="box alert"><h3>Manca anche un solo indicatore? Non impastare</h3>
<ul><li><b>Non triplica in 4 ore:</b> è debole. Fare un altro rinfresco a 28 °C e ripetere il test.</li>
<li><b>Odore acetico o sapore acido:</b> fare un rinfresco con meno pasta madre (1:1,5:0,7) e ripetere il test.</li>
<li><b>Ancora non pronta:</b> rimandare di un giorno. Un panettone partito con pasta madre debole non si recupera dopo.</li></ul></div>
<p class="nota"><b>Come misurare la triplicazione.</b> Mettere un pezzetto di pasta madre in un barattolo dritto e stretto. Segnare il livello iniziale e il livello triplo con un elastico.</p>
</section>
<section class="gr"><h3 style="margin-top:0">Regole salvavita per la planetaria G3 Ferrari</h3>
<p>Una planetaria domestica scalda l’impasto in fretta. Sopra 27 °C il burro si separa e la maglia glutinica cede.</p>
{check("<b>Freddo preventivo.</b> Ciotola, gancio e farina in frigo per <b>1 ora</b> prima di ogni sessione (ore 19:00 e ore 07:30).",
 "<b>Temperatura sotto controllo.</b> Sonda nell’impasto dopo ogni aggiunta. Deve restare <b>sotto 26-27 °C</b>.",
 "<b>Due impasti separati.</b> Distanza minima 30 minuti. <b class='bord'>Mai raddoppiare le dosi nella stessa ciotola.</b>",
 "<b>Velocità bassa.</b> Lavorare a 1-2. Fermare e ribaltare l’impasto ogni 4-5 minuti. Seguire i tempi massimi del libretto.",
 "<b>Tra A e B.</b> Sciacquare ciotola e gancio con acqua ghiacciata, asciugare bene e ripartire.")}
<div class="box alert"><h3>L’impasto arriva a 26 °C?</h3>
<p>Fermare la macchina. Mettere ciotola, gancio e impasto in frigo <b>10-15 minuti</b>. Riprendere a velocità bassa solo sotto 24 °C. Non aggiungere farina per asciugarlo.</p></div>
<h3>Preparazioni della sera precedente (giorno 1, dalle 17:00)</h3>
<div class="due"><div>
<p><b>Emulsione aromatica</b> — una ciotolina per impasto</p>
<ul><li>20 g burro morbido, 15 g miele, 25 g pasta d’arancia, semi di 1 bacca di vaniglia.</li>
<li>Mescolare fino a una crema liscia. Coprire a contatto.</li>
<li>Frigo per la notte. Riportare a 18-20 °C prima dell’uso.</li></ul>
<p><b>Uvetta</b> — 200 g per impasto</p>
<ul><li>Sciacquare in acqua tiepida, scolare bene.</li>
<li>Stendere su un telo pulito in un solo strato.</li>
<li>Asciugare <b>tutta la notte</b>. L’uvetta umida rovina il 2° impasto.</li></ul>
</div><div>
<p><b>Glassa mandorlata</b> — solo per il Mandorlato</p>
<ul><li>Frullare finissimi 60 g mandorle pelate, 15 g nocciole, 120 g zucchero e 15 g amido. Usare impulsi brevi: le mandorle non devono scaldarsi.</li>
<li>Unire 65 g di albume poco per volta, senza montare.</li>
<li>Consistenza giusta: crema densa che cade lenta dal cucchiaio.</li>
<li>Coprire a contatto. Frigo fino all’uso, massimo 24 ore.</li>
<li>Toglierla 30 minuti prima. Ne servono circa 130-150 g: la dose ne dà circa 275 g.</li></ul>
<p><b>Pesate.</b> Dividere già tutte le dosi del 2° impasto in contenitori «A» e «B». Tuorli in frigo.</p>
</div></div></section>"""

ricetta = f"""
<section id="s3" class="gr"><h2 data-s="RICETTA TECNICA"><i>3</i>Ricetta tecnica passo-passo</h2>
<p class="lead">Dosi per 1 panettone. Ripetere tutto due volte: impasto A, poi impasto B.</p>
<h3 style="margin-top:0">1° Impasto — ore 20:00</h3>
<div class="due"><div class="ing">
{tab(["Ingrediente", "Dose"], [("Farina", "220 g"), ("Pasta madre pronta", "65 g"), ("Acqua a 24 °C", "105 g"), ("Zucchero", "65 g"),
 ("Tuorli freddi", "75 g<br>(25+25+25)"), ("Burro a pomata, 18 °C", "75 g<br>(25+25+25)"), ("<b>Totale</b>", "605 g")], num=(1,), widths=(60, 40))}
</div>{passi(
 "Sciogliere lo zucchero nell’acqua. Unire la pasta madre a pezzetti e la farina fredda.",
 "Impastare a velocità 1-2 per <b>8-10 minuti</b>, fino a un impasto liscio che si stacca dalla ciotola.",
 "Unire i tuorli in <b>3 volte</b>. Aggiungere il successivo solo quando il precedente è assorbito.",
 "Unire il burro a pomata in <b>3 volte</b>, con la stessa regola.",
 "Fare la <b>prova del velo</b>: un pezzetto tirato con le dita diventa sottile e non si strappa.")}</div>
<div class="kpi"><div><b>24-26 °C</b>impasto a fine lavorazione</div><div><b>26-28 °C</b>camera di lievitazione</div><div><b>~12 ore</b>fino a triplicazione</div><div><b>×3</b>volume finale, non oltre</div></div>
<p>Mettere l’impasto in un contenitore alto e dritto. Segnare il livello iniziale e quello triplo. Coprire. Forno spento con luce accesa: controllare la temperatura con un termometro.</p>
<div class="box"><h3>Controllo del mattino (ore 08:00-08:30)</h3>
<ul><li><b>Triplicato, cupola leggermente tesa:</b> partire subito con il 2° impasto.</li>
<li><b>Non ancora triplicato:</b> aspettare. Comanda il volume, non l’orologio.</li>
<li><b>Impasto sopra 25 °C:</b> 20-30 minuti in frigo prima di lavorarlo, così il 2° impasto non si scalda.</li>
<li><b class="bord">Crollato al centro e con odore acido:</b> è andato oltre. Non usarlo per il panettone.</li></ul></div>
</section>
<section class="gr"><h3 style="margin-top:0">2° Impasto — ore 08:30</h3>
<div class="due"><div class="ing">
{tab(["Ingrediente", "Dose"], [("1° impasto", "tutto (605 g)"), ("Farina", "60 g"), ("Malto diastasico", "2 g"), ("Zucchero", "50 g<br>(25+25)"),
 ("Tuorli freddi", "85 g<br>(28+28+29)"), ("Sale fino", "4,5 g"), ("Burro a pomata", "65 g<br>(22+22+21)"),
 "Emulsione aromatica", ("Burro", "20 g"), ("Miele", "15 g"), ("Pasta d’arancia", "25 g"), ("Vaniglia", "1 bacca"),
 "Sospensioni", ("Uvetta asciutta", "200 g"), ("Arancia candita", "150 g"), ("<b>Totale</b>", "~1.280 g")], num=(1,), widths=(56, 44))}
</div>{passi(
 "Nella ciotola fredda: 1° impasto, farina e malto. Velocità 1-2 per <b>10-12 minuti</b>, fino a <b>incordatura completa</b>: l’impasto è liscio, avvolto al gancio, la ciotola è pulita.",
 "Aggiungere metà zucchero (25 g) e <b>1/3 dei tuorli</b> (28 g). Aspettare che l’impasto torni in corda.",
 "Aggiungere il resto dello zucchero (25 g) e altri 28 g di tuorli. Far assorbire.",
 "Aggiungere il <b>sale</b> con gli ultimi 29 g di tuorli. Far assorbire.",
 "Unire il <b>burro a pomata in 3 volte</b>. Controllare la sonda: sotto 26-27 °C.",
 "Unire l’<b>emulsione aromatica completa</b>, a cucchiaiate.",
 "Ripetere la <b>prova del velo</b>. Se non regge, lavorare ancora 2-3 minuti e riprovare.",
 "Unire uvetta asciutta e arancia candita alla velocità minima. Massimo <b>1-2 minuti</b>, solo per distribuirle.")}</div>
<div class="box alert"><h3>Regola d’oro del 2° impasto</h3>
<p>Nessun ingrediente nuovo se il precedente non è assorbito. Se l’impasto diventa lucido, molle o «a zuppa», fermarsi subito: 10-15 minuti di frigo, poi riprendere a velocità bassa.</p></div>
</section>
<section class="gr"><h3 style="margin-top:0">Formatura e lievitazione finale</h3>
{passi(
 "<b>Puntatura a campana, 45 minuti.</b> Impasto sul banco appena imburrato, coperto con una ciotola capovolta.",
 "<b>Pezzatura.</b> Pesare l’impasto e portarlo alla dose per pirottino (vedi riquadro).",
 "<b>Prima pirlatura.</b> Mani appena imburrate. Ruotare l’impasto trascinandolo sul banco, fino a una sfera tesa.",
 "<b>Puntatura all’aria, 15 minuti.</b> Scoperto: la superficie asciuga leggermente e prende forza.",
 "<b>Seconda pirlatura.</b> Più stretta della prima, senza strappare la pelle. Togliere l’uvetta che affiora: brucerebbe.",
 "<b>Nel pirottino 17×11 cm.</b> Chiusura sotto, ben centrato. Appoggiare il pirottino su una teglia fredda.",
 "<b>Lievitazione finale, 5-7 ore a 28-30 °C.</b> Coprire con pellicola senza toccare l’impasto. Una tazza di acqua calda nella camera evita la crosta.")}
<div class="box"><h3>Pezzatura: quanto impasto nel pirottino?</h3>
<p>Una dose completa pesa <b>circa 1.280 g</b>. Un pirottino 17×11 cm ha un volume di circa 2,5 litri ed è pensato per panettoni da 1 kg. Con la dose intera l’impasto può traboccare.</p>
{tab(["Panettone", "Impasto nel pirottino", "Impasto che avanza"],
 [("Mandorlato (+ ~140 g di glassa)", "~1.050 g", "~230 g"), ("Milanese Classico", "~1.100 g", "~180 g")], num=(1, 2), widths=(46, 27, 27))}
<p style="margin-top:2.5mm">L’impasto che avanza va in pirottini piccoli da 100 g. Cuociono prima: 160-165 °C per circa 20-25 minuti, sempre fino a 94 °C al cuore. In alternativa, usare la dose intera in un pirottino da 1,25 kg.</p></div>
<h3>Quando infornare: misurare dal bordo del pirottino</h3>
<div class="kpi"><div><b>2-2,5 cm</b>Mandorlato: distanza della cupola dal bordo</div><div><b>1,5-2 cm</b>Milanese: distanza della cupola dal bordo</div><div><b>Prova dito</b>una pressione leggera torna su lentamente</div></div>
<p>La distanza dal bordo vale più delle ore. Con la cucina fredda possono servire 7 ore o più. Sopra 30 °C il burro si scioglie e la struttura si indebolisce.</p>
</section>"""

cottura = f"""
<section id="s4" class="fitta"><h2 data-s="COTTURA E FINITURA"><i>4</i>Cottura, finitura e anti-crollo</h2>
{tab(["Parametro", "Milanese Classico", "Mandorlato"],
 [("<b>Altezza per infornare</b>", "1,5-2 cm dal bordo", "2-2,5 cm dal bordo"),
  ("<b>Prima del forno</b>", "15 minuti all’aria per formare la pelle", "Nessuna attesa: glassare e infornare"),
  ("<b>Finitura</b>", "Scarpatura a croce con lama affilata. Sollevare i lembi e mettere <b>10 g di burro freddo</b> al centro", "Glassa a spirale con sac à poche, dal centro, fermandosi a <b>1,5 cm dal bordo</b>. Poi mandorle intere con la pelle, granella, zucchero a velo"),
  ("<b>Forno</b>", "Statico <b>165-170 °C</b>", "Statico <b>160 °C</b>"),
  ("<b>Tempo</b>", "50-55 minuti", "55-60 minuti"),
  ("<b>Target al cuore</b>", "<b class='bord'>94 °C</b>", "<b class='bord'>93-94 °C</b>")],
 widths=(20, 40, 40))}
<ul style="margin-top:4mm"><li><b>Comanda la sonda.</b> Il tempo è indicativo. Inserire la sonda negli ultimi 15 minuti, al centro, senza toccare il fondo.</li>
<li><b>Ripiano basso</b>, con la cupola a metà forno. <b>Non aprire</b> nei primi 35-40 minuti.</li>
<li><b>Cupola troppo scura?</b> Appoggiare un foglio di alluminio negli ultimi 15-20 minuti.</li>
<li><b>Prima di sfornare</b> preparare tutto: spilloni, guanti e due appoggi stabili alla stessa altezza (pentole o sedie).</li></ul>
<div class="box alert" style="background:#FBE3C4;padding:4.5mm 5mm"><h3 style="font-size:20pt">Protocollo Anti-Crollo Post-Forno</h3>
<p style="font-size:11pt"><b>Finestra critica: massimo 60-90 secondi dall’apertura del forno.</b></p>
{passi("Sfornare e appoggiare il panettone sul piano, vicino agli appoggi già pronti.",
 "Infilzare <b>2 spilloni</b> a <b>1,5-2 cm dalla base</b>, diritti e paralleli, da parte a parte.",
 "Capovolgere subito, <b>a testa in giù</b>, appeso agli spilloni tra i due appoggi. La cupola non tocca nulla.",
 "Lasciare appeso per <b>8-10 ore</b>, lontano da correnti d’aria. Non spostarlo.")}
<p><b>Perché.</b> Appena sfornata la mollica è ancora morbida e non regge il peso di burro e canditi. Se resta dritta, la cupola cede in pochi minuti.</p></div>
<h3>Diagnosi rapida</h3>
{tab(["Difetto", "Causa probabile", "La prossima volta"],
 [("Crollo al centro", "Cuore sotto 93 °C, o capovolto tardi", "Verificare la sonda. Spilloni pronti prima di sfornare"),
  ("Mollica compatta", "Pasta madre debole o lievitazione corta", "Rifare il test dei 4 indicatori. Rispettare la distanza dal bordo"),
  ("Burro che cola sul fondo", "Impasto oltre 27 °C o lievitazione oltre 30 °C", "Raffreddare prima. Misurare la camera"),
  ("Glassa che scivola via", "Glassa troppo liquida o troppo vicina al bordo", "Meno albume. Fermarsi a 1,5 cm")],
 widths=(24, 38, 38))}
</section>"""

conserva = f"""
<section id="s5" class="gr"><h2 data-s="CONSERVAZIONE"><i>5</i>Conservazione, imbustamento e rigenerazione</h2>
<div class="kpi" style="margin-top:0"><div><b>8-10 ore</b>capovolto prima di togliere gli spilloni</div><div><b>3-4</b>spruzzate di alcol 95° nel sacchetto</div><div><b>30-40 giorni</b>conservazione massima, senza conservanti</div><div><b>35-40 °C</b>per 15 minuti prima di servire</div></div>
<h3>Rimozione degli spilloni</h3>
<p>Solo a <b>completo raffreddamento</b>, dopo 8-10 ore. Girare il panettone dritto e sfilare gli spilloni con una rotazione lenta. Un panettone ancora tiepido crea condensa nel sacchetto, e la condensa porta muffa.</p>
<h3>Imbustamento professionale</h3>
{passi("Lavare e asciugare le mani. Lavorare su un piano pulito.",
 "Aprire il sacchetto in <b>polipropilene per alimenti</b>.",
 "Vaporizzare all’interno <b>3-4 spruzzate</b> di alcol puro alimentare a 95°. Distribuire muovendo il sacchetto.",
 "Inserire subito il panettone.",
 "Chiudere con <b>clip ermetica</b>. Scrivere sul sacchetto la data e la versione.",
 "Conservare al buio, a 18-20 °C. Mai in frigo: il freddo indurisce la mollica.")}
<p style="margin-top:2mm">L’alcol aiuta a proteggere dalle muffe ed evapora all’apertura. Il panettone resta morbido fino a 30-40 giorni. Il sapore migliora dopo 2-3 giorni di riposo.</p>
<div class="box alert"><h3>Sicurezza</h3>
<ul><li><b>L’alcol a 95° è infiammabile.</b> Spruzzare lontano da fornelli, forno caldo, candele e sigarette.</li>
<li><b>Usare solo alcol alimentare.</b> L’alcol denaturato (rosa) è tossico.</li>
<li><b>Controllare il panettone prima di servirlo.</b> Con muffa o odore anomalo si butta intero.</li></ul></div>
<h3>Rigenerazione prima del taglio</h3>
{passi("Intiepidire il forno a <b>35-40 °C</b>, poi spegnerlo.",
 "Mettere il panettone, intero o a fette, nel forno spento per <b>15 minuti</b>.",
 "Servire subito. Il burro francese torna morbido e libera gli aromi di vaniglia e arancia.")}
<p style="margin-top:2mm"><b>Dopo il taglio:</b> richiudere nel sacchetto con la clip e consumare entro 3-4 giorni.</p>
</section>"""

g1 = gantt(8, 24, [
    ("Pasta madre", [("8:00", "11:45", "pm", "1° rinfresco"), ("11:45", "15:30", "pm", "2° rinfresco"), ("15:30", "19:15", "pm", "3° rinfresco")]),
    ("Preparazioni", [("17:00", "18:30", "lav", "Aromi"), ("19:00", "20:00", "lav", "Freddo")]),
    ("Impasto A", [("20:00", "20:25", "lav", ""), ("20:25", "24:00", "lie", "Lievitazione")]),
    ("Impasto B", [("20:30", "20:55", "lav", ""), ("20:55", "24:00", "lie", "Lievitazione")])])
g2 = gantt(8, 20, [
    ("A Mandorlato", [("8:30", "9:10", "lav", "2° imp."), ("9:10", "10:20", "pm", "Formatura"), ("10:20", "16:00", "lie", "Lievitazione nel pirottino"), ("16:10", "17:10", "for", "Forno"), ("17:10", "20:00", "cap", "Capovolto")]),
    ("B Milanese", [("9:15", "9:55", "lav", "2° imp."), ("9:55", "11:05", "pm", "Formatura"), ("11:05", "17:05", "lie", "Lievitazione nel pirottino"), ("17:25", "18:20", "for", "Forno"), ("18:20", "20:00", "cap", "Capovolto")])])

crono = f"""
<section id="s6"><h2 data-s="CRONOPROGRAMMA"><i>6</i>Cronoprogramma ora per ora</h2>
<h3 style="margin-top:0">Giorno 1 — Rinfreschi e 1° impasto</h3>{g1}
{legenda(("pm", "Rinfreschi"), ("lav", "Lavoro"), ("lie", "Lievitazione"))}
{tab(["Ora", "Impasto A", "Impasto B", "Fatto"],
 ["Mattina e pomeriggio",
  ("08:00", "1° rinfresco a 28 °C", "comune ad A e B", "☐"), ("11:45", "2° rinfresco a 28 °C", "comune ad A e B", "☐"), ("15:30", "3° rinfresco a 28 °C", "comune ad A e B", "☐"),
  ("17:00", "Emulsione aromatica, uvetta lavata e stesa", "stessa cosa, seconda dose", "☐"), ("18:00", "Glassa in frigo. Pesate del 2° impasto", "Pesate del 2° impasto", "☐"),
  ("19:00", "Ciotola, gancio e farina in frigo", "Farina in frigo", "☐"), ("19:15", "<b>Check-list pasta madre: 4 su 4</b>", "comune ad A e B", "☐"),
  "Sera",
  ("19:45", "Burro a pomata a 18 °C, acqua a 24 °C", "stessa cosa", "☐"), ("20:00", "<b>1° impasto</b> (~25 minuti)", "—", "☐"),
  ("20:25", "In lievitazione a 26-28 °C. Segnare il livello", "Raffreddare ciotola e gancio", "☐"), ("20:30", "—", "<b>1° impasto</b> (~25 minuti)", "☐"),
  ("20:55", "—", "In lievitazione a 26-28 °C. Segnare il livello", "☐"), ("21:00", "Rinfrescare e riporre la pasta madre avanzata. Ora e temperature nel diario", "stessa cosa", "☐")],
 widths=(10, 43, 38, 9))}
<div class="box"><h3>Prima A Mandorlato, poi B Milanese: perché</h3>
<ul><li>Con <b>un solo forno</b> i due panettoni cuociono uno dopo l’altro. Il Mandorlato si inforna più basso (2-2,5 cm dal bordo), quindi è pronto prima. Il Milanese deve salire di più e vuole 15 minuti all’aria: il tempo del primo in forno lavora per lui.</li>
<li><b>Sfasamento: 30 minuti la sera, 45 la mattina.</b> Il 2° impasto occupa la ciotola per circa 40 minuti, quindi B parte appena si libera.</li>
<li><b>B pronto e forno ancora occupato?</b> Spostarlo a 18-20 °C: rallenta per 20-30 minuti.</li></ul></div>
</section>
<section><h3 style="margin-top:0">Giorno 2 — 2° impasto, formatura e cottura</h3>{g2}
{legenda(("lav", "2° impasto"), ("pm", "Puntatura e pirlatura"), ("lie", "Lievitazione"), ("for", "Forno"), ("cap", "Capovolto"))}
{tab(["Ora", "Impasto A · Mandorlato", "Impasto B · Milanese", "Fatto"],
 ["Mattina",
  ("07:30", "Ciotola, gancio e farina in frigo. Burro ed emulsione fuori dal frigo", "Burro ed emulsione fuori dal frigo", "☐"),
  ("08:15", "Verificare la triplicazione", "Verificare la triplicazione", "☐"),
  ("08:30", "<b>2° impasto</b> (~40 minuti)", "—", "☐"), ("09:10", "Puntatura a campana, 45 minuti", "Raffreddare ciotola e gancio", "☐"),
  ("09:15", "—", "<b>2° impasto</b> (~40 minuti)", "☐"), ("09:55", "1ª pirlatura, poi 15 minuti all’aria", "Puntatura a campana, 45 minuti", "☐"),
  ("10:15", "2ª pirlatura e pirottino. Lievitazione a 28-30 °C", "—", "☐"), ("10:40", "—", "1ª pirlatura, poi 15 minuti all’aria", "☐"),
  ("11:00", "—", "2ª pirlatura e pirottino. Lievitazione a 28-30 °C", "☐"),
  "Pomeriggio (orari indicativi: decide la distanza dal bordo)",
  ("15:30", "Glassa fuori dal frigo. Forno a 160 °C", "Lievitazione", "☐"), ("16:00", "A 2-2,5 cm dal bordo: glassare e decorare", "Lievitazione", "☐"),
  ("16:10", "<b>In forno</b>, 160 °C, 55-60 minuti", "Lievitazione", "☐"), ("17:05", "Controllo sonda: 93-94 °C", "A 1,5-2 cm dal bordo: 15 minuti all’aria", "☐"),
  ("17:10", "<b class='bord'>Spilloni e capovolgere entro 60-90 s</b>", "Forno a 165-170 °C", "☐"), ("17:20", "Capovolto", "Scarpatura a croce + 10 g di burro freddo", "☐"),
  ("17:25", "Capovolto", "<b>In forno</b>, 165-170 °C, 50-55 minuti", "☐"), ("18:20", "Capovolto", "94 °C. <b class='bord'>Spilloni e capovolgere entro 60-90 s</b>", "☐"),
  "Notte e mattina del giorno 3",
  ("dopo 8-10 h", "Dalle 01:10 alle 03:10. Oppure al risveglio", "Dalle 02:20 alle 04:20. Oppure al risveglio", "☐"),
  ("mattina", "Togliere gli spilloni, imbustare, compilare il diario", "stessa cosa", "☐")],
 widths=(13, 41, 37, 9))}
</section>"""

righe = ""
for _ in range(5):
    righe += ('<tr><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2"></td><td style="text-align:center"><b>A</b> Mand.</td>' + "<td></td>" * 8 +
              '<td class="r" rowspan="2">' + '<div class="riga"></div>' * 3 + "</td></tr>"
              '<tr><td style="text-align:center"><b>B</b> Mil.</td>' + "<td></td>" * 8 + "</tr>")
diario = f"""
<section id="s7" class="pagd"><h2 data-s="DIARIO DI PRODUZIONE" style="font-size:21pt;padding-bottom:1.5mm;margin-bottom:2.5mm"><i>7</i>Diario di produzione</h2>
<p class="nota">Una riga per panettone, compilata a penna durante il lavoro. Finiti i 5 anni, ristampare solo questa pagina.</p>
<table class="diario"><colgroup><col style="width:5.5%"><col style="width:7%"><col style="width:6%"><col style="width:6%">
<col style="width:5.5%"><col style="width:5.5%"><col style="width:7.5%"><col style="width:5.5%"><col style="width:5.5%"><col style="width:7.5%"><col style="width:6%"><col style="width:6%"><col></colgroup>
<thead><tr><th rowspan="2">Anno</th><th rowspan="2">Data</th><th rowspan="2">Temp. ambiente °C</th><th rowspan="2">Impasto</th><th colspan="2">Chiusura 1° impasto</th><th rowspan="2">Ore effettive triplica&shy;zione</th><th colspan="2">Chiusura 2° impasto</th><th rowspan="2">Tempo lievitaz. in pirottino</th><th colspan="2">Cottura</th><th rowspan="2">Note e miglioramenti per l’anno successivo</th></tr>
<tr><th>Ora</th><th>°C</th><th>Ora</th><th>°C</th><th>Minuti</th><th>°C cuore</th></tr></thead><tbody>{righe}</tbody></table></section>"""

html = f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<title>Il Panettone Artigianale Perfetto: Protocollo Tecnico, Diario di Produzione e Guida alla Cottura (Milanese &amp; Mandorlato)</title>
<style>{CSS}</style></head><body>{copertina}{spesa}{madre}{ricetta}{cottura}{conserva}{crono}{diario}</body></html>"""
html = html.replace("<td>☐</td>", '<td style="text-align:center"><span style="display:inline-block;width:3.2mm;height:3.2mm;border:.35mm solid #8A5A12;background:#fff;vertical-align:-.5mm"></span></td>')
# unità di misura mai separate dal numero a fine riga
html = re.sub(r"(\d) (°C|g\b|cm\b|s\b|kg\b|minuti)", "\\1\u00a0\\2", html)
HTML(string=html, base_url=str(QUI)).write_pdf(USCITA)
print(f"Creato: {USCITA.resolve()}")
