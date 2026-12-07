"""I CONTI DI C v2 (cartone) — voce, mix e dati Remotion.

Uso:  python costruisci2.py R1 R2 ...   (oppure: tutti)
- Narratore: Julian anche lui (Marco 03/12), account a pagamento, impostazioni più espressive (IMPOSTAZIONI["n"]).
- Battute di C: voce Julian sull'account a pagamento (ELEVENLABS_API_KEY). Se i caratteri non bastano,
  la battuta usa per ora la voce di riserva e si rifà dopo (basta cancellare il file in cache).
- Le chiavi non vanno mai stampate. Prima di ogni richiesta controlla i caratteri rimasti.
Scrive: remotion-c/public-cc2/cc2-<id>/mix.wav e remotion-c/src/cartone/cc2-dati.ts
"""
import base64, hashlib, json, os, subprocess, sys, winreg
from pathlib import Path

import numpy as np
import soundfile as sf

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(QUI.parent))
from copioni import REEL  # noqa: E402
from costruisci import mostra, leggi_audio, media, pop, SR  # noqa: E402

PROD = QUI.parent.parent
REM = PROD / "remotion-c"
PUB = REM / "public-cc2"
BASE = QUI / "base_allegra.py"          # 03/12: base allegra al posto del valzer (Marco: «manca la musica»)
SFX_DIR = PUB / "_sfx"

NARRATORE = ("7p1Ofvcwsv7UBPoFNcpI", "ELEVENLABS_API_KEY")       # 03/12 Marco: anche il narratore è Julian (prima Liam)
VOCE_C = ("7p1Ofvcwsv7UBPoFNcpI", "ELEVENLABS_API_KEY")           # Julian, la voce di C (account a pagamento)
RISERVA_C = ("N2lVS1w4EtoT3dr4eOWO", "ELEVENLABS_API_KEY_FREE")   # Callum, solo se Julian non ha crediti
MODELLO = "eleven_v4"
PROVVISORI = []


def chiave(nome):
    k = os.environ.get(nome)
    if k:
        return k
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
        return winreg.QueryValueEx(h, nome)[0]


def richiesta(url, nome_chiave, corpo=None):
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo else None,
                                 headers={"xi-api-key": chiave(nome_chiave), "Content-Type": "application/json"},
                                 method="POST" if corpo else "GET")
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def rimasti(nome_chiave):
    s = richiesta("https://api.elevenlabs.io/v1/user/subscription", nome_chiave)
    return s["character_limit"] - s["character_count"]


IMPOSTAZIONI = {
    # 03/12 Marco: «tono piatto» → narratore più espressivo (stability bassa, style alto)
    "n": {"stability": 0.3, "similarity_boost": 0.8, "style": 0.55, "use_speaker_boost": True},
    "c": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True},
}


def tts(testo, voce, cart, velocita=1.16, chi="n"):  # 02/12: ritmo più veloce (Marco: troppo lenti)
    """Genera (o prende dalla cache) l'audio di un gruppo. Ritorna (wav float32, inizi dei caratteri)."""
    vid, nk = voce
    imp = IMPOSTAZIONI[chi]
    extra = "" if chi == "c" else f"|{json.dumps(imp, sort_keys=True)}"  # la cache di Julian resta valida
    h = hashlib.sha1(f"{vid}|{MODELLO}|{velocita}|{testo}{extra}".encode()).hexdigest()[:12]
    mp3, js = cart / f"v-{h}.mp3", cart / f"v-{h}.json"
    if not js.exists():
        if rimasti(nk) < len(testo) + 20:
            raise RuntimeError(f"crediti finiti su {nk}")
        r = richiesta(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128", nk,
                      {"text": testo, "model_id": MODELLO,
                       "voice_settings": {**imp, "speed": velocita}})
        mp3.write_bytes(base64.b64decode(r["audio_base64"]))
        al = r["alignment"] if "".join(r["alignment"]["characters"]) == testo else (r.get("normalized_alignment") or r["alignment"])
        js.write_text(json.dumps({"testo": testo, "al": al}, ensure_ascii=False), encoding="utf-8")
        print(f"  voce nuova ({len(testo)} car.)")
    d = json.loads(js.read_text(encoding="utf-8"))
    st = d["al"]["character_start_times_seconds"]
    en = d["al"]["character_end_times_seconds"]
    if len(st) != len(testo):
        st = [st[min(len(st) - 1, round(i * len(st) / len(testo)))] for i in range(len(testo))]
        en = [en[min(len(en) - 1, round(i * len(en) / len(testo)))] for i in range(len(testo))]
    a = leggi_audio(mp3)
    return a, st, en


def costruisci(R, n):
    cart = PUB / f"cc2-{R['id'].lower()}"
    cart.mkdir(parents=True, exist_ok=True)
    beats = R["beats"]
    # gruppi di beat consecutivi con la stessa voce
    gruppi = []
    for i, b in enumerate(beats):
        chi = "c" if b.get("cv") else "n"
        if gruppi and gruppi[-1]["chi"] == chi:
            gruppi[-1]["beat"].append(i)
        else:
            gruppi.append({"chi": chi, "beat": [i]})
    voce_tot = np.zeros(0, np.float32)
    parole, inizio_beat, marcatori = [], {}, {}
    cursore = 0.15
    for g in gruppi:
        pezzi, pos = [], []
        for i in g["beat"]:
            raw = (beats[i]["cv"] or beats[i]["v"]).strip()
            # posizioni dei «|» nel testo pulito
            pulito, mk = "", []
            for ch in raw:
                if ch == "|":
                    mk.append(len(pulito))
                else:
                    pulito += ch
            pulito = " ".join(pulito.split())
            pos.append((i, sum(len(p) + 1 for p in pezzi), pulito, mk))
            pezzi.append(pulito)
        testo = " ".join(pezzi)
        if g["chi"] == "c":
            try:
                a, st, en = tts(testo, VOCE_C, cart, velocita=1.06, chi="c")
            except Exception as ex:
                # niente voce sostitutiva per C (Marco: la voce di C non cambia mai): silenzio provvisorio, da rifare
                print("  Julian non disponibile:", ex, "→ battuta PROVVISORIA muta:", testo)
                dur = len(testo) / 14.0
                a = np.zeros(int(SR * dur), np.float32)
                st = [i / 14.0 for i in range(len(testo))]
                en = [(i + 1) / 14.0 for i in range(len(testo))]
                PROVVISORI.append(R["id"])
        else:
            a, st, en = tts(testo, NARRATORE, cart)
        voce_tot = np.concatenate([voce_tot, np.zeros(int(SR * cursore) - len(voce_tot) if int(SR * cursore) > len(voce_tot) else 0, np.float32)])
        base = len(voce_tot) / SR
        voce_tot = np.concatenate([voce_tot, a])
        for i, off, pulito, mk in pos:
            inizio_beat[i] = base + st[off]
            marcatori[i] = [base + st[min(len(st) - 1, off + m)] for m in mk]
            import re
            for m in re.finditer(r"\S+", pulito):
                k0, k1 = off + m.start(), off + m.end() - 1
                parole.append([round(base + st[k0], 3), round(base + en[min(len(en) - 1, k1)], 3), m.group(0).strip(".,:;!?«»\"'"), 1 if g["chi"] == "c" else 0])
        cursore = len(voce_tot) / SR + (0.15 if g["chi"] == "c" else 0.07)
    # sottotitoli: numeri in cifre
    tmp = [[p[0], p[2], p[3]] for p in parole]
    vis = mostra([[x[0], x[1], x[2]] for x in tmp])
    fine_map = {p[0]: p[1] for p in parole}
    parole_vis = [[w[0], fine_map.get(w[0], w[0] + 0.3), w[1], w[2]] for w in vis]
    fine = len(voce_tot) / SR + 0.4
    out_beats = []
    for i, b in enumerate(beats):
        t0 = 0.0 if i == 0 else round(inizio_beat[i] - 0.05, 3)
        mk = marcatori[i]
        def tempo(a):
            return round(t0 if a == 0 else mk[min(a, len(mk)) - 1], 3)
        el = []
        for e in b["el"]:
            e2 = {k: v for k, v in e.items() if k != "a"}
            e2["t"] = tempo(e.get("a", 0))
            for key in ("voci", "righe"):
                if key in e2 and isinstance(e2[key], list) and e2[key] and isinstance(e2[key][0], dict):
                    e2[key] = [{**{k: v for k, v in x.items() if k != "a"}, "t": tempo(x.get("a", e.get("a", 0)))} for x in e2[key]]
            if isinstance(e2.get("tot"), dict):
                e2["tot"] = {**{k: v for k, v in e2["tot"].items() if k != "a"}, "t": tempo(e2["tot"].get("a", e.get("a", 0)))}
            el.append(e2)
        out_beats.append({"t": t0, "scena": b["scena"], "posa": b["posa"], "espr": b["espr"], "c": b["c"], "parla": bool(b.get("cv")),
                          "guarda": b.get("guarda", 0), "el": el, "cont": b.get("cont"), "chips": b.get("chips")})
    for i in range(len(out_beats)):
        out_beats[i]["fino"] = out_beats[i + 1]["t"] if i + 1 < len(out_beats) else round(fine, 3)
    mix(R, n, voce_tot, out_beats, fine, cart)
    return {"id": R["id"], "n": n, "titolo": R["slug"], "parole": parole_vis, "beats": out_beats, "fine": round(fine, 3),
            "cartella": f"cc2-{R['id'].lower()}", "cop": R["cop"]}


def whoosh(dur=0.22):
    x = np.random.default_rng(3).standard_normal(int(SR * dur)).astype(np.float32)
    env = np.sin(np.linspace(0, np.pi, len(x))) ** 2
    y = media(x, 40) * env * 0.5
    return y.astype(np.float32)


def suono(nome):
    if not (SFX_DIR / "ding.wav").exists():
        subprocess.run([sys.executable, str(PROD / "script" / "musica_regia.py"), "sfx", str(SFX_DIR)], check=True, capture_output=True)
    x = leggi_audio(SFX_DIR / f"{nome}.wav")
    return x.mean(1).astype(np.float32) if x.ndim > 1 else x


def metti_sfx(buf, x, t, g):
    i = int(t * SR)
    if 0 <= i < len(buf):
        buf[i:i + len(x)] += x[: len(buf) - i] * g


def mix(R, n, voce, beats, fine, cart):
    L = int(SR * (fine + 2.2))
    v = np.zeros(L, np.float32)
    v[: min(L, len(voce))] = voce[:L]
    mus_wav = cart / "base.wav"
    if not mus_wav.exists():
        subprocess.run([sys.executable, str(BASE), f"{fine + 2.5:.2f}", str(mus_wav), str(n % 3)], check=True, capture_output=True)
    mus = leggi_audio(mus_wav)
    if mus.ndim > 1:
        mus = mus.mean(1)
    mus = np.resize(mus, L) if len(mus) < L else mus[:L]
    # 03/12: musica ben udibile (-17 dB sotto la voce, -10 dB nelle pause), prima era -25 e non si sentiva
    env = media(np.abs(v), int(SR * 0.25))
    att = media(np.where(env > 0.01, 10 ** (-17 / 20), 10 ** (-10 / 20)).astype(np.float32), int(SR * 0.2))
    # 07/12 Marco: «suoni di transizione e montaggio che si usano di più su Instagram», video dinamico
    if not (SFX_DIR / "scratch.wav").exists():
        subprocess.run([sys.executable, str(QUI / "sfx_extra.py"), str(SFX_DIR)], check=True, capture_output=True)
    sfx = np.zeros(L, np.float32)
    stop = np.ones(L, np.float32)          # «music stop»: la base si ferma sotto le battute di C
    metti_sfx(sfx, suono("bassdrop"), 0.0, 0.55)   # colpo sul gancio
    prec = None
    cambi = 0
    for j, b in enumerate(beats):
        if prec is not None:
            if b["scena"] != prec["scena"]:
                metti_sfx(sfx, suono(["whoosh", "shutter", "glitch"][cambi % 3]), b["t"] - 0.12, 0.5)
                cambi += 1
            elif not b.get("parla"):
                metti_sfx(sfx, suono("swish"), b["t"] - 0.08, 0.4)
        if b.get("parla") and not (prec or {}).get("parla"):
            metti_sfx(sfx, suono("scratch"), b["t"] - 0.35, 0.45)
            i0, i1 = int((b["t"] - 0.1) * SR), int(b["fino"] * SR)
            stop[max(0, i0):i1] = 0.12
        if b.get("cont") and (prec is None or b["cont"] != prec.get("cont")):
            metti_sfx(sfx, suono("kaching"), b["t"] + 0.1, 0.5)
        for e in b["el"]:
            nome, g = {"timbro": ("bassdrop", 0.6), "flash": ("impact", 0.6), "emoji": (["pop", "boing"][j % 2], 0.55),
                       "cartello": ("pop", 0.5), "raggi": ("riser", 0.0)}.get(e["k"], ("pop", 0.45))
            if e["k"] in ("timbro", "flash"):
                metti_sfx(sfx, suono("riser"), e["t"] - 1.9, 0.25)
            if g:
                metti_sfx(sfx, suono(nome), e["t"], g)
            for x in (e.get("voci") or e.get("righe") or []):
                if isinstance(x, dict) and "t" in x:
                    metti_sfx(sfx, suono("notifica" if e["k"] in ("chat", "messaggi") else "tick"), x["t"], 0.45)
        prec = b
    att = att * media(stop, int(SR * 0.05))
    y = v + mus * att + sfx
    y[-int(SR * 1.2):] *= np.linspace(1, 0, int(SR * 1.2))
    # 03/12: volume da reel (~-15 dB medi) con limitatore morbido, così i colpi forti non abbassano tutto
    rms = np.sqrt(np.mean(y[: int(SR * fine)] ** 2)) or 1
    y = np.tanh(y * (10 ** (-14 / 20) / rms) * 1.1) * 0.92
    sf.write(cart / "mix.wav", y, SR)


if __name__ == "__main__":
    ids = sys.argv[1:] or ["tutti"]
    p = REM / "src" / "cartone" / "cc2-dati.ts"
    dati = {}
    if p.exists():
        try:
            dati = json.loads(p.read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))
        except Exception:
            dati = {}
    for n, R in enumerate(REEL, 1):
        if ids == ["tutti"] or R["id"] in ids:
            print(R["id"])
            try:
                dati[R["id"]] = costruisci(R, n)
                print(f"  {dati[R['id']]['fine']:.1f} s")
            except Exception as ex:
                print("  SALTATO:", ex)
    p.write_text("// generato da produzione/conti-di-c/v2/costruisci2.py — non modificare a mano\n"
                 f"export const DATI_CC2: Record<string, any> = {json.dumps(dati, ensure_ascii=False)};\n", encoding="utf-8")
    print("scritto", p)
    if PROVVISORI:
        print("ATTENZIONE: battute di C mute (rifare dopo il reset di ElevenLabs):", sorted(set(PROVVISORI)))
