"""Scrive PUBBLICAZIONE.md: calendario e testi per Instagram, TikTok e YouTube Shorts dei Conti di C."""
from datetime import date, timedelta
from episodi import EPISODI

TAG = {"K1": "#risparmio #finanzapersonale #caffè", "K2": "#risparmio #finanzapersonale #pausapranzo",
       "K3": "#abbonamenti #risparmio #finanzapersonale", "K4": "#palestra #risparmio #finanzapersonale",
       "K5": "#sigarette #risparmio #finanzapersonale", "K6": "#cartadicredito #debiti #finanzapersonale",
       "K7": "#auto #finanziamento #finanzapersonale", "K8": "#mutuo #casa #finanzapersonale",
       "K9": "#inflazione #contocorrente #risparmio", "K10": "#interessecomposto #risparmio #finanzapersonale"}
SHORT = {"K1": "Un caffè al giorno costa 60.000 €?", "K2": "Pausa pranzo: 100.000 € di differenza",
         "K3": "6 abbonamenti = 6.352 € buttati", "K4": "La palestra annuale: 26 € a ingresso",
         "K5": "Un pacchetto al giorno = 151.000 €", "K6": "La rata comoda che costa il doppio",
         "K7": "Auto a 317 € al mese… e poi 12.000 €", "K8": "Mutuo 20 o 30 anni? 33.700 € di differenza",
         "K9": "10.000 € sul conto valgono 8.200", "K10": "Iniziare a 25 o a 35 anni: 69.000 € di differenza"}
inizio = date(2026, 12, 5)
r = ["# I Conti di C — pubblicazione (12:30 ora italiana, un reel al giorno)\n",
     "Instagram: instagram.com/scheduled_content (formato Originale, copertina dedicata, etichetta IA).",
     "TikTok: Publora `tiktok--000YVjky55LLS-NwHTZf3GYQbft1k8j2q6u` con il file `<id>-ttc.mp4` (copertina nei primi fotogrammi). Coda max 3, 7 giorni avanti.",
     "YouTube Shorts: Studio, programmato 12:30, titolo sotto, descrizione = didascalia IG + link al canale.\n"]
for k, e in enumerate(EPISODI):
    g = inizio + timedelta(days=k)
    ig = e["didascalia"].replace("\n\n", "\n\n", 1)
    r += [f"## {e['id']} · {g.strftime('%a %d/%m')} · {e['tema']}",
          f"- File: `finale/{e['id']}.mp4`, copertina `finale/{e['id']}-copertina.jpg`",
          f"- Gancio: parlato «{e['hook'][0]}» · scritto «{e['hook'][1]}» · visivo: {e['hook'][2]}",
          "- **Instagram / Shorts (descrizione)**:", "", "```",
          f"{ig.split(chr(10))[0]}\n\n{TAG[e['id']]}\n\n{ig.split(chr(10))[-1]}\n\nI conti sono una simulazione con numeri tondi, non sono consigli di investimento.\n🎙️ Voce generata con AI · C è un personaggio AI, dietro c'è Marco", "```",
          f"- **TikTok**: `{SHORT[e['id']]} {ig.split(chr(10))[-1]}`",
          f"- **Titolo Short**: `{SHORT[e['id']]} #shorts`", ""]
open("PUBBLICAZIONE.md", "w", encoding="utf-8").write("\n".join(r))
print("ok")
