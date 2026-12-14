---
name: decisoes
description: Decisões do projeto Jogos Grátis e porquê (a mais recente em cima; substituídas riscadas)
metadata:
  type: project
---
| Data | Decisão | Porquê |
|---|---|---|
| 2026-12-14 | Repositório **público** | O GitHub Pages grátis só publica repositórios públicos; o repo não tem nada privado. Aprovado pelo Luís na conversa de criação |
| 2026-12-14 | Recolha **uma vez por semana**, à quinta-feira às 16:23 UTC | Pedido do Luís: «só precisa de fazer a procura 1 vez por semana». Quinta porque é quando a Epic troca os jogos. Custo: ofertas curtas do GamerPower (1–3 dias) podem escapar; o botão ⟳ não força recolha |
| 2026-12-14 | Dados recolhidos pelo **GitHub Actions** (~~de 3 em 3 horas~~, **substituído em 2026-12-14** pela recolha semanal) para `games.json` no próprio repo | A página não depende de CORS das APIs externas, fica tudo na mesma origem e funciona offline com a última lista |
| 2026-12-14 | **PWA** (web app instalável) em vez de APK | Escolha do Luís: fica pronta sem Android Studio; instala-se pelo Chrome com «Adicionar ao ecrã inicial» |
| 2026-12-14 | **Sem resgate automático**: lista → seleção → fila que abre cada página na loja | Escolha do Luís. Resgate automático no Android precisaria das sessões das lojas, parte com captchas e viola as regras da Epic/Steam |
| 2026-12-14 | Projeto criado segundo as regras gerais (template adaptativo de software) | Pedido do Luís: «seguir a memória do raspberry para a criação de projectos» ([[regras-projetos]]) |

**Porquê:** registo das escolhas que moldam a app. **Como aplicar:** mudar alguma destas só com o Luís, riscando a antiga.
