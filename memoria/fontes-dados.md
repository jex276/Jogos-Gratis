---
name: fontes-dados
description: De onde vêm os jogos (Epic, GamerPower), campos usados, formato do games.json e deduplicação
metadata:
  type: reference
---
# Fontes de dados

## Epic Games Store
- `https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions?locale=pt-PT&country=PT`
- Conta só ofertas com `discountSetting.discountPercentage == 0`.
- `promotionalOffers` → `status: "agora"`; `upcomingPromotionalOffers` → `status: "brevemente"`.
- Link: `https://store.epicgames.com/pt/p/<slug>` (slug de `productSlug`, senão `catalogNs.mappings[].pageSlug`, senão `offerMappings[].pageSlug`).

## GamerPower
- `https://www.gamerpower.com/api/giveaways?type=game` (sem chave). Cobre Steam, GOG, Prime Gaming, itch.io, Ubisoft, Android, etc.
- Loja deduzida do campo `platforms` (e do título/instruções para Prime Gaming). Link = `open_giveaway_url` (redireciona para a loja).
- Jogos da Epic que já vêm da API da Epic são ignorados (título normalizado igual).

## Formato do `games.json`
`{updated, errors[], games[{id, title, store, status, image, url, start, end, worth, desc}]}`.
`id` com prefixo da fonte (`epic-…`, `gp-…`): a app usa-o para lembrar "resgatado", "escondido" e "visto".
**Não mudar o formato dos `id`**, senão o telemóvel perde o que já foi marcado.

**Estado:** testado no Actions a 2026-12-14 (22 jogos, sem erros). Lojas do GamerPower reconhecidas: Epic, Steam, GOG, Prime, itch.io, Ubisoft, Battle.net, EA, Android, iOS, VR, Sem DRM (`DRM-Free`), STOVE (pelo título).
**Como aplicar:** se uma fonte mudar de formato, corrigir o `scripts/fetch.py`; o `errors[]` do `games.json` mostra qual falhou.
