#!/usr/bin/env python3
"""Gera uma faixa instrumental original (lo-fi chill) para fundo de vídeos da Destaca.

Uso: python3 -I tools/video/musica.py <saida.wav> [duracao_s] [semente]

Composta aqui (sem amostras de terceiros, sem direitos de autor de outros):
piano elétrico com acordes de sétima, baixo, bateria leve com swing e um pouco de
"vinil". Feita para ficar BAIXA por baixo da voz (ver add-music.sh).
"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
BPM = 86
BEAT = 60 / BPM
BAR = 4 * BEAT


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def env(n, a=0.005, d=1.5):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    ai = int(a * SR)
    if ai > 0:
        e[:ai] *= np.linspace(0, 1, ai)
    return e


def ep_note(freq, dur, vel=0.5):
    """Piano elétrico: parciais + trémulo suave."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * freq * t)
         + 0.35 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / 0.4)
         + 0.12 * np.sin(2 * np.pi * 3 * freq * t + 0.3) * np.exp(-t / 0.25)
         + 0.05 * np.sin(2 * np.pi * 7.01 * freq * t) * np.exp(-t / 0.05))  # "tine"
    x *= env(n, 0.006, 1.8) * (1 + 0.12 * np.sin(2 * np.pi * 4.5 * t))
    rel = min(n, int(0.08 * SR))
    x[-rel:] *= np.linspace(1, 0, rel)
    return vel * x


def bass_note(freq, dur, vel=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.15 * np.sin(2 * np.pi * 2 * freq * t)
    x = np.tanh(1.6 * x) * env(n, 0.01, 0.9)
    rel = min(n, int(0.05 * SR))
    x[-rel:] *= np.linspace(1, 0, rel)
    return vel * x


def kick():
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 45 + 75 * np.exp(-t / 0.04)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return 0.9 * np.sin(ph) * np.exp(-t / 0.18)


def snare(rng):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    noise = sosfilt(butter(2, [900, 6000], 'bandpass', fs=SR, output='sos'), rng.standard_normal(n))
    return 0.35 * noise * np.exp(-t / 0.07) + 0.25 * np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)


def hat(rng, open_=False):
    n = int((0.12 if open_ else 0.05) * SR)
    t = np.arange(n) / SR
    noise = sosfilt(butter(2, 7000, 'highpass', fs=SR, output='sos'), rng.standard_normal(n))
    return 0.12 * noise * np.exp(-t / (0.05 if open_ else 0.012))


def add(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[:j - i]


def main(out, dur=80.0, seed=7):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    keys, bass, drums = np.zeros(n), np.zeros(n), np.zeros(n)
    # Progressão (Lá menor, sétimas): Fmaj7 – Em7 – Dm9 – Cmaj7/E
    prog = [
        (41, [57, 60, 64, 69]),   # F  | A C E A
        (40, [55, 59, 62, 67]),   # Em | G B D G
        (38, [57, 60, 64, 65]),   # Dm9| A C E F
        (36, [55, 59, 64, 67]),   # C  | G B E G
    ]
    swing = 0.58
    bars = int(np.ceil(dur / BAR))
    for b in range(bars):
        t0 = b * BAR
        root, chord = prog[b % 4]
        # piano: acorde no 1, repetição suave no "e" do 3 (arpejo leve com humanização)
        for k, note in enumerate(chord):
            jitter = rng.uniform(0, 0.012)
            add(keys, ep_note(midi(note), BAR * 0.95, 0.22 + rng.uniform(-0.03, 0.03)), t0 + k * 0.018 + jitter)
        for k, note in enumerate(chord[1:]):
            add(keys, ep_note(midi(note + 12 if k == 2 else note), BEAT * 1.4, 0.10), t0 + 2.5 * BEAT + k * 0.025)
        # baixo
        add(bass, bass_note(midi(root), BEAT * 2.2, 0.55), t0)
        add(bass, bass_note(midi(root), BEAT * 0.9, 0.35), t0 + 2.5 * BEAT)
        add(bass, bass_note(midi(root + 7), BEAT * 0.9, 0.3), t0 + 3.5 * BEAT)
        # bateria (entra a partir do 2.º compasso; pausa curta a cada 8 compassos)
        if b == 0 or b % 8 == 7:
            continue
        add(drums, kick(), t0)
        add(drums, kick() * 0.7, t0 + 2.5 * BEAT)
        add(drums, snare(rng), t0 + BEAT)
        add(drums, snare(rng), t0 + 3 * BEAT)
        for e in range(8):
            off = (e // 2) * BEAT + (swing * BEAT if e % 2 else 0)
            add(drums, hat(rng, open_=(e == 7 and b % 2 == 1)) * (0.8 if e % 2 else 1.0), t0 + off + rng.uniform(0, 0.006))

    # som "lo-fi": filtrar o piano e a mistura, um pouco de vinil
    keys = sosfilt(butter(2, 3200, 'lowpass', fs=SR, output='sos'), keys)
    bass = sosfilt(butter(2, 220, 'lowpass', fs=SR, output='sos'), bass)
    mix = 0.9 * keys + 0.8 * bass + 0.55 * drums
    vinyl = 0.004 * sosfilt(butter(2, [300, 4000], 'bandpass', fs=SR, output='sos'), rng.standard_normal(n))
    clicks = np.zeros(n)
    idx = rng.choice(n, size=int(dur * 6), replace=False)
    clicks[idx] = rng.uniform(-0.05, 0.05, len(idx))
    mix += vinyl + sosfilt(butter(1, 2500, 'lowpass', fs=SR, output='sos'), clicks)
    mix = sosfilt(butter(1, 7000, 'lowpass', fs=SR, output='sos'), mix)
    mix = np.tanh(1.2 * mix / (np.max(np.abs(mix)) + 1e-9))
    # estéreo: pequena diferença de atraso para dar largura
    d = int(0.012 * SR)
    left = mix
    right = np.concatenate([np.zeros(d), mix[:-d]]) * 0.95 + 0.05 * mix
    st = np.stack([left, right], 1)
    fade = int(1.5 * SR)
    st[:fade] *= np.linspace(0, 1, fade)[:, None]
    st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    st = st / np.max(np.abs(st)) * 0.89
    wavfile.write(out, SR, (st * 32767).astype(np.int16))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 80.0, int(sys.argv[3]) if len(sys.argv) > 3 else 7)
