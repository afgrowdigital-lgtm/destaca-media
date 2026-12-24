# Fila de vídeos da Destaca

Os vídeos chegam do Afonso pelo chat; a edição (legendas + final da marca + logo por cima da marca do Gemini)
é feita com `tools/video/` e o resultado fica em `videos/<slug>/` (`video.mp4`, `capa.jpg`, `legenda.txt` nos Reels).

Regra de destino (pela duração do vídeo final):
- **mais de 15 s → reel**: sai num horário de carrossel (ter 20:30, qua 13:00, qui 8:30), alternando com os carrosséis (ver `feed.md`).
- **15 s ou menos → story**: às 12:37, alternando com os stories de imagem — se o último story em `stories/registo.md` foi `vídeo`, hoje é imagem; se foi imagem e há story de vídeo por publicar, hoje é vídeo.
**Ordem de publicação (do tipo certo):**
1. Primeiro, os itens com estado `por publicar · prioridade até AAAA-MM-DD` cuja data ainda não passou (o mais antigo primeiro).
2. Depois, o mais antigo `por publicar` normal.
3. Item com `até AAAA-MM-DD` já passada → não publicar; trocar o estado para `expirado`.
Ao publicar, troca o estado para `publicado AAAA-MM-DD` (apagando o resto).

Formato: `slug | tipo | duração | adicionado | estado`

- aparece-primeiro-google | story | 9.9 s | 2026-10-29 | publicado 2026-10-30
- teste-do-mapa-google | reel | 22.0 s | 2026-10-30 | publicado 2026-11-03
- porque-escolheu-o-concorrente | reel | 21.8 s | 2026-10-30 | publicado 2026-11-04
- site-lento-perde-clientes | reel | 21.7 s | 2026-10-30 | publicado 2026-11-18
- mito-so-instagram | reel | 21.9 s | 2026-10-30 | publicado 2026-11-24
- antes-depois-botao-contacto | reel | 21.0 s | 2026-10-30 | publicado 2026-11-26
- dica-telefone-no-topo | story | 11.3 s | 2026-10-30 | publicado 2026-11-01
- mito-mais-paginas | story | 11.1 s | 2026-10-30 | publicado 2026-11-03
- pergunta-chamadas-google | story | 11.9 s | 2026-10-30 | publicado 2026-11-09
- erro-fotos-de-banco | story | 11.5 s | 2026-10-30 | publicado 2026-11-11
- site-que-diz-o-essencial | story | 9.8 s | 2026-10-30 | publicado 2026-11-13
- pede-avaliacoes | reel | 21.1 s | 2026-11-01 | publicado 2026-12-02
- formulario-tres-campos | reel | 21.9 s | 2026-11-01 | publicado 2026-12-08
- google-nao-e-so-para-grandes | reel | 22.1 s | 2026-11-01 | publicado 2026-12-10
- preco-a-partir-de | reel | 20.5 s | 2026-11-01 | por publicar
- antes-depois-diz-o-que-fazes | reel | 21.7 s | 2026-11-01 | por publicar
- dica-categoria-principal | story | 11.3 s | 2026-11-01 | publicado 2026-11-15
- mito-site-chega | story | 11.4 s | 2026-11-01 | publicado 2026-11-17
- pergunta-horario-feriados | story | 11.4 s | 2026-11-01 | publicado 2026-11-19
- erro-responder-tarde | story | 12.1 s | 2026-11-01 | publicado 2026-11-21
- site-trabalha-24h | story | 10.5 s | 2026-11-01 | publicado 2026-11-23
- bf-promocao-que-ninguem-ve | reel | 22.0 s | 2026-11-04 | publicado 2026-11-10
- bf-prepara-agora | reel | 20.7 s | 2026-11-04 | publicado 2026-11-12
- bf-faltam-poucas-semanas | story | 11.8 s | 2026-11-04 | publicado 2026-11-05
- bf-oferta-no-perfil-google | story | 11.7 s | 2026-11-04 | publicado 2026-11-07
- pin-no-sitio-certo | reel | 21.9 s | 2026-11-14 | por publicar
- site-parado-no-tempo | reel | 22.1 s | 2026-11-14 | por publicar
- montra-arrumada | reel | 22.1 s | 2026-11-14 | por publicar
- mito-site-caro-e-demorado | reel | 21.7 s | 2026-11-14 | por publicar
- antes-depois-resposta-fora-de-horas | reel | 21.2 s | 2026-11-14 | por publicar
- dica-link-whatsapp | story | 11.0 s | 2026-11-14 | publicado 2026-11-25
- mito-so-cinco-estrelas | story | 11.1 s | 2026-11-14 | publicado 2026-11-28
- pergunta-pesquisaste-o-teu-negocio | story | 12.0 s | 2026-11-14 | publicado 2026-11-30
- erro-dois-perfis-google | story | 11.6 s | 2026-11-14 | publicado 2026-12-02
- ganha-quem-explica-melhor | story | 11.5 s | 2026-11-14 | publicado 2026-12-04
- ia-vs-experiencia | reel | 22.1 s | 2026-11-25 | por publicar
- o-que-e-seo | reel | 14.5 s | 2026-12-01 | por publicar
- anuncios-vs-seo | reel | 16.1 s | 2026-12-01 | por publicar
- como-o-google-le-o-site | reel | 16.8 s | 2026-12-01 | por publicar
- seo-vs-geo | reel | 16.5 s | 2026-12-01 | por publicar
- o-que-e-geo | reel | 16.2 s | 2026-12-01 | por publicar
- dica-perguntas-frequentes | story | 12.1 s | 2026-12-01 | publicado 2026-12-06
- pergunta-chatgpt-recomenda | story | 11.0 s | 2026-12-01 | publicado 2026-12-08
- mito-seo-so-lojas-online | story | 12.0 s | 2026-12-01 | publicado 2026-12-10
- erro-site-sem-texto | story | 11.8 s | 2026-12-01 | publicado 2026-12-12
- clientes-nao-caem-do-ceu | story | 11.1 s | 2026-12-01 | publicado 2026-12-14
- parceria-videira-conheces-a-destaca | reel | 42.9 s | 2026-12-12 | publicado 2026-12-16
- parceria-videira-a-minha-escolha | reel | 57.9 s | 2026-12-12 | publicado 2026-12-22 · republicado 2026-12-24 (música mais alta)
- parceria-videira-resultado | reel | 68.5 s | 2026-12-12 | publicado 2026-12-24 · republicado 2026-12-24 (música mais alta)
- parceria-videira-venha-para-a-destaca | reel | 50.2 s | 2026-12-12 | por publicar · prioridade até 2027-02-28
