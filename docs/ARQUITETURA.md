# Arquitetura

```mermaid
flowchart LR
  E[API Epic] --> F
  G[API GamerPower] --> F
  F[scripts/fetch.py<br>GitHub Actions, semanal] -->|commit| J[games.json]
  J --> P[GitHub Pages]
  P --> A[PWA no Android]
  A -->|abre| L[Página da loja]
```

- **Recolha:** `.github/workflows/update.yml` corre o `scripts/fetch.py` (só biblioteca padrão do Python)
  à quinta-feira às 16:23 UTC (logo depois de a Epic trocar os jogos), à mão (*Run workflow*) e quando o script muda. Só faz commit se a lista mudou.
- **App:** `index.html` lê o `games.json` da mesma origem. Estado no `localStorage` (chave `jg-v1`):
  `claimed`, `hidden`, `sel`, `seen`, `tab`, `stores`. Última lista guardada em `jg-v1-data` para uso offline.
- **Service worker (`sw.js`):** guarda a app para abrir offline; o `games.json` vai sempre à rede.
  Com o 🔔 ativo e a app instalada, o Chrome pode correr `periodicsync` (mínimo 6 h) e mostrar uma
  notificação com os jogos novos. Os ids conhecidos ficam na Cache Storage (`jg-state`), porque o
  service worker não lê o `localStorage`.
- **Fila de resgate:** abrir vários separadores de uma vez é bloqueado pelo browser, por isso abre-se
  um jogo de cada vez.
