#!/usr/bin/env bash
# Junta música de fundo BAIXA a um vídeo já editado, sem voltar a codificar a imagem.
# A voz é normalizada para ~-16 LUFS (nível normal do Instagram).
# A música desce automaticamente quando alguém fala (sidechain) e entra/sai com fade.
#
# Uso: tools/video/add-music.sh <video.mp4> <musica.wav> <saida.mp4> [ganho_dB] [ratio_ducking]
#   ganho_dB: nível da música antes do ducking (omissão -18; mais negativo = mais baixo)
#   ratio_ducking: quanto a música desce quando há voz (omissão 5; 1.5–2 = desce pouco e ouve-se bem por baixo da voz)
# A música é gerada com tools/video/musica.py (original, sem direitos de terceiros).
set -euo pipefail
in="$1"; mus="$2"; out="$3"; gain="${4:--18}"; ratio="${5:-5}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
fo=$(python3 -c "print(max(0, $dur - 1.5))")
ffmpeg -v error -y -i "$in" -stream_loop -1 -i "$mus" -filter_complex "
[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,asplit=2[voz][sc];
[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$dur,asetpts=PTS-STARTPTS,volume=${gain}dB,afade=t=in:d=1.2,afade=t=out:st=$fo:d=1.5[m];
[m][sc]sidechaincompress=threshold=0.015:ratio=${ratio}:attack=25:release=450:makeup=1[mduck];
[voz][mduck]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$out"
