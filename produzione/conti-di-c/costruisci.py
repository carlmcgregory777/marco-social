"""I CONTI DI C — costruisce voce, mix audio e dati Remotion.

Uso:
  python costruisci.py bozza            # tempi stimati (14,5 caratteri/s), voce muta: per le anteprime
  python costruisci.py voce K1 K2 ...   # genera la voce ElevenLabs (Julian, eleven_v4) con i tempi per carattere
  python costruisci.py voce tutti
Poi sempre: scrive remotion-c/src/contic-dati.ts e remotion-c/public/contic-<id>/mix.wav

La chiave ElevenLabs è nella variabile utente ELEVENLABS_API_KEY (non stamparla mai).
Prima di generare controlla i caratteri rimasti: se non bastano si ferma.
"""
import base64, json, os, re, subprocess, sys, winreg
from pathlib import Path

import numpy as np
import soundfile as sf

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
from episodi import EPISODI  # noqa: E402

REM = QUI.parent / "remotion-c"
MUSICA = QUI.parent / "youtube/P2-prop-firm/film/musica/misdirection.mp3"
VOCE_ID = "7p1Ofvcwsv7UBPoFNcpI"  # Julian (ElevenLabs diretto), la voce di C
MODELLO = "eleven_v4"
SR = 44100
CPS = 14.5  # caratteri al secondo per la bozza


def chiave():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if k:
        return k
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
        return winreg.QueryValueEx(h, "ELEVENLABS_API_KEY")[0]


def richiesta(url, corpo=None):
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo else None,
                                 headers={"xi-api-key": chiave(), "Content-Type": "application/json"},
                                 method="POST" if corpo else "GET")
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def caratteri_rimasti():
    s = richiesta("https://api.elevenlabs.io/v1/user/subscription")
    return s["character_limit"] - s["character_count"]


def testo(e):
    return " ".join(s["v"].strip() for s in e["seg"])


def cartella(e):
    return REM / "public-contic" / f"contic-{e['id'].lower()}"


def genera_voce(e):
    out = cartella(e)
    out.mkdir(parents=True, exist_ok=True)
    t = testo(e)
    rest = caratteri_rimasti()
    if rest < len(t) + 50:
        print(f"{e['id']}: servono {len(t)} caratteri, ne restano {rest}. Mi fermo.")
        return False
    r = richiesta(f"https://api.elevenlabs.io/v1/text-to-speech/{VOCE_ID}/with-timestamps?output_format=mp3_44100_128",
                  {"text": t, "model_id": MODELLO,
                   "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.0, "use_speaker_boost": True}})
    (out / "voce.mp3").write_bytes(base64.b64decode(r["audio_base64"]))
    al = r.get("normalized_alignment") or r["alignment"]
    if (r.get("alignment") or {}).get("characters") and "".join(r["alignment"]["characters"]) == t:
        al = r["alignment"]
    (out / "allineamento.json").write_text(json.dumps({"testo": t, "al": al}, ensure_ascii=False), encoding="utf-8")
    print(f"{e['id']}: voce ok ({len(t)} caratteri)")
    return True


def tempi(e):
    """Restituisce (inizio di ogni carattere, fine voce, è_bozza)."""
    t = testo(e)
    f = cartella(e) / "allineamento.json"
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        al = d["al"]
        chars = "".join(al["characters"])
        st = al["character_start_times_seconds"]
        en = al["character_end_times_seconds"]
        if chars != t:  # testo normalizzato diverso: mappa proporzionale
            st = [st[min(len(st) - 1, round(i * len(st) / len(t)))] for i in range(len(t))]
        return st, en[-1], False
    return [i / CPS for i in range(len(t))], len(t) / CPS, True


# ---------- numeri in lettere → cifre (solo per i sottotitoli) ----------
_U = {"zero": 0, "un": 1, "uno": 1, "una": 1, "due": 2, "tre": 3, "quattro": 4, "cinque": 5, "sei": 6, "sette": 7, "otto": 8, "nove": 9,
      "dieci": 10, "undici": 11, "dodici": 12, "tredici": 13, "quattordici": 14, "quindici": 15, "sedici": 16, "diciassette": 17,
      "diciotto": 18, "diciannove": 19}
_D = {"venti": 20, "vent": 20, "trenta": 30, "trent": 30, "quaranta": 40, "quarant": 40, "cinquanta": 50, "cinquant": 50,
      "sessanta": 60, "sessant": 60, "settanta": 70, "settant": 70, "ottanta": 80, "ottant": 80, "novanta": 90, "novant": 90}


def _sotto100(s):
    if s == "":
        return 0
    if s in _U:
        return _U[s]
    for k in sorted(_D, key=len, reverse=True):
        if s.startswith(k):
            r = s[len(k):]
            if r == "":
                return _D[k]
            if r in ("tre",):
                return _D[k] + 3
            if r in _U and _U[r] < 10:
                return _D[k] + _U[r]
    return None


def _sotto1000(s):
    if "cento" in s:
        a, b = s.split("cento", 1)
        c = 1 if a == "" else _sotto100(a)
        if c is None or c > 9:
            return None
        if b.startswith("tt"):  # centottanta
            b = "o" + b
        r = _sotto100(b)
        return None if r is None else c * 100 + r
    return _sotto100(s)


def numero(w):
    s = w.lower().replace("'", "")
    if not s.isalpha() or len(s) < 4:
        return None
    for sep, mul in (("mila", 1000), ("mille", 1000)):
        if sep in s:
            a, b = s.split(sep, 1)
            c = 1 if (sep == "mille" and a == "") else _sotto1000(a)
            r = _sotto1000(b)
            if c is None or r is None:
                return None
            return c * mul + r
    return _sotto1000(s)


def mostra(parole):
    out = []
    for w in parole:
        n = numero(w[1])
        if w[1].lower() == "cento" and out and out[-1][1].lower() == "per":
            out[-1][1] = "%"
            continue
        if n is not None and n >= 10:
            w = [w[0], f"{n:,}".replace(",", "."), w[2]]
        elif w[1].lower() == "euro" and out and out[-1][1][:1].isdigit():
            out[-1][1] += " €"
            continue
        out.append(w)
    return out


def costruisci(e, n):
    t = testo(e)
    st, fine, bozza = tempi(e)
    parole, segs = [], []
    pos = 0
    for k, s in enumerate(e["seg"]):
        v = s["v"].strip()
        i0 = t.index(v, pos)
        segs.append({"t": round(st[i0], 3), "p": s.get("p"), "s": s.get("s"), "soldi": s.get("soldi"), "tempo": s.get("tempo")})
        for m in re.finditer(r"\S+", v):
            parole.append([round(st[i0 + m.start()], 3), m.group(0).strip(".,:;!?«»"), k])
        pos = i0 + len(v)
    segs[0]["t"] = 0.0
    for k in range(len(segs)):
        segs[k]["fino"] = segs[k + 1]["t"] if k + 1 < len(segs) else round(fine, 3)
    mix(e, segs, fine, bozza)
    return {"id": e["id"], "n": n, "parole": mostra(parole), "segs": segs, "fine": round(fine + 0.25, 3),
            "cartella": f"contic-{e['id'].lower()}", "titolo_cop": e["titolo_cop"], "bozza": bozza}


def leggi_audio(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def media(x, k):
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)]))
    y = (c[k:] - c[:-k]) / k
    pad = len(x) - len(y)
    return np.concatenate([np.full(pad // 2, y[0]), y, np.full(pad - pad // 2, y[-1])]).astype(np.float32)


def pop(dur=0.09, f0=900):
    x = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * f0 * x * (1 - 0.5 * x / dur)) * np.exp(-x * 45) * 0.25).astype(np.float32)


def mix(e, segs, fine, bozza):
    out = cartella(e)
    out.mkdir(parents=True, exist_ok=True)
    L = int(SR * (fine + 2.0))
    voce = np.zeros(L, np.float32)
    if not bozza:
        v = leggi_audio(out / "voce.mp3")[:L]
        voce[: len(v)] = v
    mus = leggi_audio(MUSICA)
    off = int(SR * 23 * int(e["id"][1:]))  # punto di partenza diverso per episodio
    off = off % max(1, len(mus) - L) if len(mus) > L else 0
    mus = np.resize(mus[off:], L)
    # ducking: musica -26 dB sotto la voce, -18 dB nelle pause
    inv = np.abs(voce)
    k = int(SR * 0.25)
    env = media(inv, k)
    att = np.where(env > 0.01, 10 ** (-26 / 20), 10 ** (-18 / 20)).astype(np.float32)
    att = media(att, k)
    m = mus * att
    # sfondo silenzioso nella bozza: solo musica e pop
    sfx = np.zeros(L, np.float32)
    for s in segs[1:]:
        if s["s"]:
            i = int(s["t"] * SR)
            p = pop(f0=700 if s["s"]["t"] in ("regola", "lati") else 1100)
            sfx[i:i + len(p)] += p[: max(0, L - i)]
    y = voce * 1.0 + m + sfx
    # coda: musica che sfuma
    y[-int(SR * 1.5):] *= np.linspace(1, 0, int(SR * 1.5))
    picco = np.max(np.abs(y)) or 1
    y = y / picco * 0.89
    sf.write(out / "mix.wav", y, SR)


def scrivi_dati(dati):
    p = REM / "src" / "contic-dati.ts"
    p.write_text("// generato da produzione/conti-di-c/costruisci.py — non modificare a mano\n"
                 f"export const DATI_CONTIC: Record<string, any> = {json.dumps(dati, ensure_ascii=False)};\n", encoding="utf-8")
    print("scritto", p)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "bozza"
    if cmd == "voce":
        ids = [e["id"] for e in EPISODI] if sys.argv[2:] == ["tutti"] else sys.argv[2:]
        for e in EPISODI:
            if e["id"] in ids and not (cartella(e) / "allineamento.json").exists():
                if not genera_voce(e):
                    break
    dati = {}
    for n, e in enumerate(EPISODI, 1):
        d = costruisci(e, n)
        dati[e["id"]] = d
        print(e["id"], "bozza" if d["bozza"] else "VOCE", f"{d['fine']:.1f} s")
    scrivi_dati(dati)
