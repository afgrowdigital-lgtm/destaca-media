#!/usr/bin/env python3
"""Deteta áudio duplicado num vídeo (fala repetida), para silenciar a parte repetida.

Uso: python3 -I tools/video/duplicados.py <video> <transcricao.json> [--json saida.json]

Faz duas verificações:
1. Texto: a mesma sequência de palavras dita duas vezes seguidas na transcrição
   (ex.: "Responder. Responder a um…").
2. Áudio: o mesmo troço de som a repetir-se (o Whisper às vezes "engole" a
   repetição e escreve-a uma só vez). Compara o espectro do áudio consigo próprio
   com atrasos entre 0,3 s e 6 s.

Imprime os candidatos e sugere o campo "mudo" para o config do edit-video.js:
  "mudo": [[inicio, fim], ...]  → nesses intervalos o áudio fica sem som e não há legenda.
A parte a silenciar é SEMPRE a segunda ocorrência (a cópia). Confirma cada candidato
(ouvir/ver as palavras) antes de o usar: uma repetição intencional ("muito, muito")
não é duplicado.
"""
import json, re, subprocess, sys
import numpy as np

SR = 16000
HOP = 160      # 10 ms
WIN = 400      # 25 ms


def norm(w):
    return re.sub(r"[^\wáàâãéêíóôõúç-]", "", w.lower())


def texto(words, max_gap=1.5):
    """Sequências de 1..10 palavras repetidas logo a seguir."""
    toks = [norm(w["w"]) for w in words]
    out, i = [], 0
    while i < len(words):
        found = None
        for n in range(min(10, (len(words) - i) // 2), 0, -1):
            a, b = toks[i:i + n], toks[i + n:i + 2 * n]
            if a == b and all(a) and words[i + n]["s"] - words[i + n - 1]["e"] <= max_gap:
                # n=1 só conta se a palavra não for curtinha/comum
                if n == 1 and len(a[0]) <= 3:
                    continue
                found = n
                break
        if found:
            n = found
            out.append({
                "tipo": "texto",
                "palavras": " ".join(w["w"] for w in words[i:i + n]),
                "original": [words[i]["s"], words[i + n - 1]["e"]],
                "duplicado": [words[i + n]["s"], words[i + 2 * n - 1]["e"]],
            })
            i += 2 * n
        else:
            i += 1
    return out


def features(video):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    n = 1 + (len(x) - WIN) // HOP
    idx = np.arange(WIN)[None, :] + HOP * np.arange(n)[:, None]
    fr = x[idx] * np.hanning(WIN)
    spec = np.abs(np.fft.rfft(fr, 512)) ** 2            # 257 bins, 31.25 Hz
    edges = np.geomspace(3, 160, 41).astype(int)        # ~90 Hz .. 5 kHz, 40 bandas
    bands = np.stack([spec[:, edges[k]:max(edges[k] + 1, edges[k + 1])].sum(1) for k in range(40)], 1)
    logb = np.log(bands + 1e-9)
    energy = logb.mean(1)
    voiced = energy > np.percentile(energy, 35)
    f = logb - logb.mean(0)
    f /= np.linalg.norm(f, axis=1, keepdims=True) + 1e-9
    return f, voiced


def audio(video, min_dur=0.3, thr=0.88):
    f, voiced = features(video)
    T = len(f)
    found = []
    for lag in range(30, min(600, T // 2)):
        sim = (f[:-lag] * f[lag:]).sum(1)
        ok = (sim > thr) & voiced[:-lag] & voiced[lag:]
        # runs
        d = np.diff(np.concatenate([[0], ok.astype(int), [0]]))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
        for s, e in zip(starts, ends):
            if (e - s) * HOP / SR >= min_dur:
                found.append((s, e, lag, float(sim[s:e].mean())))
    # juntar candidatos sobrepostos (mesma cópia vista com lags vizinhos)
    found.sort(key=lambda r: -(r[1] - r[0]))
    out = []
    for s, e, lag, m in found:
        a0, a1 = (s + lag) * HOP / SR, (e + lag) * HOP / SR
        if any(not (a1 < o["duplicado"][0] or a0 > o["duplicado"][1]) for o in out):
            continue
        out.append({"tipo": "audio (confirmar)", "original": [round(float(s * HOP / SR), 2), round(float(e * HOP / SR), 2)],
                    "duplicado": [round(float(a0), 2), round(float(a1), 2)], "atraso_s": round(lag * HOP / SR, 2),
                    "semelhanca": round(m, 3)})
    return sorted(out, key=lambda o: o["duplicado"][0])


def palavras_em(words, a, b):
    return " ".join(w["w"] for w in words if w["e"] > a and w["s"] < b)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, tj = sys.argv[1], sys.argv[2]
    words = json.load(open(tj))["words"]
    cands = texto(words) + audio(video)
    for c in cands:
        if c["tipo"].startswith("audio"):
            c["palavras_original"] = palavras_em(words, *c["original"])
            c["palavras_duplicado"] = palavras_em(words, *c["duplicado"])
    if not cands:
        print("sem duplicados detetados")
    for c in cands:
        print(json.dumps(c, ensure_ascii=False))
    if "--json" in sys.argv:
        json.dump(cands, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
