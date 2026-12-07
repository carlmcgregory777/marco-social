"""Suoni di transizione «da Instagram» fatti col codice (07/12/2026): niente file altrui, niente diritti.

Uso: python sfx_extra.py <cartella>   → scratch, shutter, kaching, glitch, boing, notifica, bassdrop
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script"))
from musica_regia import SR, t_, filtro, salva, adsr, rng  # noqa: E402


def scratch():
    # «record scratch»: rumore filtrato con il tono che va avanti e indietro
    t = t_(0.42)
    f = 900 + 700 * np.sin(2 * np.pi * 5.5 * t) * np.exp(-t * 2)
    tono = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25
    nz = filtro(rng.standard_normal(len(t)), "bandpass", [600, 4000])
    return filtro(tono + nz * 0.5, "bandpass", [300, 5000]) * adsr(len(t), 0.005, 0.08) * 0.7


def shutter():
    t = t_(0.16)
    x = np.zeros(len(t))
    for o in (0, 0.07):
        s = int(o * SR); n = len(t) - s
        x[s:] += filtro(rng.standard_normal(n), "highpass", 2500) * np.exp(-t[:n] * 90)
    return x * 0.6


def kaching():
    t = t_(0.9)
    camp = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2093, 5), (2637, 6), (3136, 7), (4186, 9)))
    clic = np.zeros(len(t)); k = int(0.05 * SR); clic[:k] = filtro(rng.standard_normal(k), "bandpass", [1500, 6000]) * np.exp(-np.arange(k) / SR * 120)
    s = int(0.06 * SR); x = clic.copy(); x[s:] += camp[: len(t) - s] * 0.12
    return x


def glitch():
    t = t_(0.3)
    x = np.zeros(len(t)); bl = int(0.025 * SR)
    for i in range(0, len(t), bl):
        f = rng.choice([180, 440, 1200, 3000])
        x[i:i + bl] = np.sign(np.sin(2 * np.pi * f * t[: len(x[i:i + bl])])) * (0.5 if rng.random() > 0.3 else 0)
    return filtro(x, "bandpass", [150, 6000]) * 0.35


def boing():
    t = t_(0.5)
    f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 6) + 60 * t
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) * 0.5


def notifica():
    t = t_(0.45)
    a = np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 14)
    s = int(0.09 * SR); b = np.zeros(len(t)); b[s:] = np.sin(2 * np.pi * 1976 * t[: len(t) - s]) * np.exp(-t[: len(t) - s] * 9)
    return (a + b) * 0.3


def bassdrop():
    # colpo di basso profondo con coda, tipo «boom» dei meme
    t = t_(1.4)
    x = np.sin(2 * np.pi * np.cumsum(55 + 110 * np.exp(-t * 9)) / SR) * np.exp(-t * 2.6)
    return np.tanh(x * 2.2) * 0.8 + filtro(rng.standard_normal(len(t)), "lowpass", 900) * np.exp(-t * 25) * 0.3


if __name__ == "__main__":
    d = sys.argv[1]
    for nome, fn in (("scratch", scratch), ("shutter", shutter), ("kaching", kaching), ("glitch", glitch),
                     ("boing", boing), ("notifica", notifica), ("bassdrop", bassdrop)):
        salva(f"{d}/{nome}.wav", fn())
    print("sfx extra in", d)
