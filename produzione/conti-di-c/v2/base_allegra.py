"""Base musicale allegra e leggera per «I Conti di C» (03/12/2026, Marco: «manca la musica»).

Stile «spiegone ironico»: marimba e pizzicato saltellanti, basso morbido, cassa leggera, clap, hi-hat.
Gratis, generata col codice. Varianti 0/1/2 = tonalità e melodie diverse, da ruotare tra i reel.

Uso:  python base_allegra.py <durata_s> <out.wav> <variante>
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script"))
from musica_regia import SR, t_, hz, adsr, metti, cassa, clap, hat, basso, pluck, pad, filtro, salva  # noqa: E402


def marimba(m, d=0.35):
    t = t_(d)
    f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)
    return x * np.exp(-t * 9) * adsr(len(t), 0.002, 0.03) * 0.22


VARIANTI = [
    # (tonica midi, bpm, giro di accordi in gradi, melodia: (passo in ottavi, grado della scala))
    (60, 108, [0, 4, 5, 3], [(0, 4), (2, 2), (3, 4), (4, 5), (6, 4), (8, 2), (10, 1), (12, 0)]),
    (62, 112, [0, 5, 3, 4], [(0, 0), (1, 2), (2, 4), (4, 7), (6, 5), (8, 4), (11, 2), (13, 4)]),
    (65, 104, [0, 3, 4, 0], [(0, 2), (2, 4), (4, 2), (5, 1), (6, 0), (8, 4), (10, 5), (12, 4)]),
]
SCALA = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21]


def triade(ton, grado):
    # 07/12: accordi con la settima (suono meno banale, più «lo-fi/funk»)
    return [ton + SCALA[grado], ton + SCALA[grado + 2], ton + SCALA[grado + 4], ton + SCALA[grado + 6]]


def base(dur, var=0):
    ton, bpm, giro, mel = VARIANTI[var % 3]
    ott = 60 / bpm / 2                      # durata di un ottavo
    battuta = ott * 8
    buf = np.zeros(int(SR * (dur + 2)))
    nb = int(dur / battuta) + 1
    for b in range(nb):
        t0 = b * battuta
        acc = triade(ton, giro[b % 4])
        sez = 0 if b < 2 else (1 if b % 8 < 6 else 2)   # intro leggera, poi pieno, ogni 8 battute un respiro
        # batteria
        for k in range(8):
            tk = t0 + k * ott + (0.09 * ott if k % 2 else 0)   # swing
            if sez and k in (0, 4):
                metti(buf, cassa(0.3, 0.55), tk)
            if sez and k in (2, 6):
                metti(buf, clap(), tk, 0.45)
            metti(buf, hat(k % 2 == 1 and sez == 1), tk + (0.012 if k % 2 else 0), 0.55)
        # basso saltellante (tonica e quinta)
        for k, nota in ((0, acc[0] - 24), (1.5, acc[0] - 12), (3, acc[0] - 24), (4.5, acc[2] - 24), (6, acc[3] - 24), (7, acc[0] - 12)):  # basso funky sincopato
            metti(buf, basso(nota, ott * 0.9), t0 + k * ott, 0.55 if sez else 0.3)
        # pizzicato sugli accordi in levare
        for k in (1, 3, 5, 7):
            for nota in acc:
                metti(buf, pluck(nota + 12, 0.12), t0 + k * ott + 0.09 * ott, 0.5)
        metti(buf, pad(acc, battuta), t0, 0.8)
        # melodia di marimba (non in tutte le battute: lascia spazio alla voce)
        if b % 2 == 0 or sez == 2:
            for passo, grado in mel:
                if passo < 8 or b % 4 == 0:
                    metti(buf, marimba(ton + 12 + SCALA[grado]), t0 + (passo % 8) * ott, 0.9)
    buf = buf[: int(SR * dur)]
    buf = filtro(buf, "highpass", 45)
    buf[-int(SR * 1.5):] *= np.linspace(1, 0, int(SR * 1.5))
    return buf / (np.max(np.abs(buf)) or 1) * 0.8


if __name__ == "__main__":
    salva(sys.argv[2], base(float(sys.argv[1]), int(sys.argv[3]) if len(sys.argv) > 3 else 0), stereo=False)
