# Premissas

## Pedido do Luís (2026-12-14)
A partir de um post sobre a extensão *Free Game Claimer* (Chrome/Firefox, resgata jogos grátis da
Epic, Steam, GOG, IndieGala e Prime Gaming):

> «Podemos fazer algo deste género para mim. Mas queria que fosse tipo APP para android. Me desse uma
> lista de jogos e podesse selecionar quais queria»

Escolhas na mesma conversa: **lista + abrir para resgatar** (sem resgate automático) e **app web
instalável no telemóvel** (em vez de projeto Android para compilar).

## Funções
1. Lista dos jogos grátis atuais, com imagem, loja, valor e quando acaba.
2. Separadores «Grátis agora», «Brevemente» (próximos da Epic) e «Resgatados».
3. Filtro por loja.
4. Selecionar vários jogos e resgatá-los numa fila: abre a página de cada um, «Já resgatei» ou «Saltar».
5. Marca «NOVO» nos jogos que ainda não foram vistos; avisos de jogos novos (🔔).
6. Esconder jogos que não interessam. Funciona offline com a última lista.

## Fora do âmbito
- Resgate automático (precisa das contas das lojas, viola as regras delas).
- Contas, servidores ou palavras-passe.

## Princípios
- Tudo no telemóvel: as marcações ficam no browser do Android (localStorage).
- Zero custos: GitHub Pages + GitHub Actions grátis.
