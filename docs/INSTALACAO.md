# Instalação

## 1. Publicar (uma vez)
1. Merge do PR para o `main`.
2. GitHub → repositório → **Settings → Pages** → *Source*: «Deploy from a branch», ramo `main`, pasta `/ (root)` → *Save*.
3. **Actions → Atualizar jogos grátis → Run workflow** para gerar o primeiro `games.json`.
4. Ao fim de 1–2 minutos a app fica em `https://jex276.github.io/Jogos-Gratis/`.

## 2. Instalar no Android
1. Abrir o link no **Chrome**.
2. Menu ⋮ → **Adicionar ao ecrã inicial** → **Instalar**.
3. Abrir a app pelo ícone e tocar em 🔔 para autorizar os avisos.

## 3. Usar
- Tocar em **Selecionar** nos jogos que interessam → **Resgatar N jogos**.
- Em cada jogo: **Abrir na loja** (abre a app da Steam/Epic se estiver instalada, senão o browser),
  resgatar lá e voltar → **Já resgatei ✓**.
- **✕** esconde um jogo que não interessa.

## Se algo falhar
- Lista vazia ou antiga: ver em **Actions** se a última execução falhou; o `errors[]` do `games.json` diz que fonte falhou.
- As marcações ficam no Chrome do telemóvel: limpar os dados do site apaga-as.
