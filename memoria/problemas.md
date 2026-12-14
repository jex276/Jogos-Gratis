---
name: problemas
description: Problemas encontrados no projeto Jogos Grátis, causa, solução e a regra que deixaram
metadata:
  type: project
---
- **2026-12-14** — 1.ª recolha real: 10 de 22 jogos na loja "Outros" (o GamerPower usa `DRM-Free`, `VR` e "(Stove)" no título); títulos com "Steam Key", "(itchio)", "(Mobile)"; o jogo mistério da Epic vem com slug `[]` e dava link partido. Solução (PR #2): mais lojas, `clean_title()` e slug validado (senão página dos jogos grátis da Epic). **Regra:** validar sempre campos de APIs externas antes de construir links.
- **2026-12-14** — As páginas de artifact do Claude e o ambiente do Claude não chegam a sites externos (Epic, GamerPower). Solução: recolha no GitHub Actions e app no GitHub Pages. **Regra:** apps que precisam de dados da internet não se publicam como artifact; vão para o GitHub Pages com um workflow de recolha.
