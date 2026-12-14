# Jogos Grátis — Regras do projeto

| Estado | Onde corre | Repo | Ligações |
|---|---|---|---|
| v0.1 · criado 2026-12-14 · PR em rascunho, ainda não publicado | Telemóvel Android (PWA no Chrome), alojada no GitHub Pages | `jex276/Jogos-Gratis` (público, ver Particularidades) | Nenhuma (autónomo) |

Estas regras aplicam-se a quem trabalhar neste repositório, pessoa ou assistente (incluindo o Claude),
em qualquer computador. Prioridade: o que o Luís diz > este ficheiro > regras gerais.

## Regras gerais
Este projeto segue as **regras comuns dos projetos do Luís**, na memória modular do Raspberry Pi
(repo `jex276/MyHA`): índice `.claude/projects/-homeassistant/memory/regras-projetos.md`, módulos
`regras-projetos-*.md` por assunto, normas em `docs/GESTAO_PROJETOS.md`, modelo em
`regras-projetos/modelo/`. É um projeto de **software** (template adaptativo, `docs/TEMPLATE_PROJETO_GITHUB.md`
→ 1A): as regras de ESPHome, hardware, caixas 3D e Home Assistant não se aplicam.

## Regra 1 — Memória (obrigatória)
[`MEMORY.md`](MEMORY.md) é o índice (estado atual + módulos) e [`memoria/`](memoria/) tem um ficheiro por assunto.
1. **Ler sempre** o `MEMORY.md` por inteiro e só os módulos do assunto do trabalho.
2. **Atualizar ao longo do trabalho** (a cada decisão ou ficheiro novo), no mesmo commit/PR.
3. Decisões **nunca se apagam**: riscam-se (~~assim~~) com o porquê. O índice fica curto (≤ 4 KB).
4. Datas sempre absolutas (AAAA-MM-DD). Separar **testado** de **escrito**.

## Regra 2 — Poupar contexto
- Não abrir `games.json` inteiro (gerado, pode ter centenas de jogos): usar `python -c` ou `jq` para contar/filtrar.
- Não abrir os PNG de `icons/` (gerados).

## Regra 3 — Idioma
Interface, documentação, comentários e commits em **português de Portugal**. Nomes técnicos
(campos das APIs, nomes de funções) ficam como estão.

## Regra 4 — Fluxo de trabalho
- Ramos + Pull Request; **merge só com o OK do Luís**. O `main` é o que está publicado no GitHub Pages.
- Antes de dar como pronto: sem erros de sintaxe (`node --check` no script da página,
  `python -c "import ast…"` no `scripts/fetch.py`) e visto num ecrã de 390 px.
- Segredos: o projeto não usa nenhum (APIs públicas, sem login). Se algum dia precisar, vai para os
  *Secrets* do GitHub Actions, nunca para o repositório.

## Particularidades deste projeto
- **Repositório público** (exceção à regra "privado por omissão"): o GitHub Pages grátis só publica
  repositórios públicos. Não há nada privado no repo. Decisão de 2026-12-14 em [`memoria/decisoes.md`](memoria/decisoes.md).
- **Não depende do Pi nem do HA**: sem clone em `/homeassistant/projetos/`, nada em `/config`.
- **O bot do Actions faz commit direto no `main`** (só o `games.json`, uma vez por semana). É a única
  exceção a "nunca trabalhar no main"; código e memória vão sempre por PR.
- **Sem resgate automático:** a app abre a página de cada jogo e o Luís resgata. Bots de resgate
  violam as regras da Epic/Steam e partem com captchas (decisão de 2026-12-14).

## Estrutura
```
CLAUDE.md                     Regras (este ficheiro)
MEMORY.md                     Índice da memória: ler sempre por inteiro
memoria/                      Decisões, problemas, próximos passos, versões, registo, ligações, fontes de dados
README.md                     O que é e como instalar
docs/PREMISSAS.md             Pedido do Luís e âmbito
docs/ARQUITETURA.md           Como funciona (Actions → games.json → PWA)
docs/INSTALACAO.md            Publicar no GitHub Pages e instalar no telemóvel
index.html                    A app (HTML + CSS + JS num só ficheiro)
sw.js                         Service worker (offline e avisos de jogos novos)
manifest.webmanifest, icons/  Instalação como app
games.json                    Gerado pelo Actions (não editar à mão)
scripts/fetch.py              Vai buscar os jogos (Epic + GamerPower)
.github/workflows/update.yml  Corre o fetch.py à quinta-feira (semanal)
```
