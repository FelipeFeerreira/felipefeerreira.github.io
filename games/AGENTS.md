# games/ — portfólio de games do Felipe

Página de games, separada do portfólio full-stack da raiz. Pedido dele em 01/12/2026:
*"esse site que você fez serve mais para fullstack, guarde e deixe nesse link; quero um site focado em games, bom que nem esse último, com skills e AGENTS.md"*.

Publicado em `https://felipefeerreira.github.io/games/` (mesmo repo, branch `main`).

## Sistema

Mesmo sistema visual do resto (`OpenBot/Shared/design/AGENTS.md`), com identidade própria de games dentro dele:

| Peça | Valor |
|---|---|
| Papel / tinta | `#f3efe6` / `#14120f` |
| Acento | `#cf3f2a` |
| Fontes | Space Grotesk 700 e IBM Plex Mono 400, de `../fonts/` (sem CDN) |
| Objeto-assinatura | **painel de frame debug** no hero, escuro, com razões reais medidas |
| Raio / fio | 0 / 1–2 px |

O painel do hero só mostra número com fonte: 561 `engine_tests`, 208 `engine_gl_tests`, 173 fps (mediana de 5 execuções), 5×0/5049 ticks do Pong. Nada de contador inventado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `index.html` | versão **EN** (principal, para estúdio de fora) |
| `pt.html` | versão PT, mesma estrutura |
| `en.html` | cópia de `index.html` só porque `tools/check-widths.mjs` mede `index.html` e `en.html` |
| `games.css` | estilo próprio da pasta, autossuficiente |
| `shots/` | `engine-demo.webp` (19 KB) e `pong.webp` (5,9 KB), 800×500, quadros reais da engine |

## Medidas (01/12/2026, `node tools/check-widths.mjs "file://$PWD/games/" games`)

| Largura | h1 | h2 | overflow | alvos < 44×44 | imagem quebrada |
|---|---|---|---|---|---|
| 320 | 33,6 | 27,2 | 0 | 0 | 0 |
| 390 | 33,6 | 27,2 | 0 | 0 | 0 |
| 704 | 49,3 | 27,2 | 0 | 0 | 0 |
| 768 | 53,8 | 27,2 | 0 | 0 | 0 |
| 1024 | 71,7 | 34,8 | 0 | 0 | 0 |
| 1280 | 83,2 | 41,6 | 0 | 0 | 0 |
| 1440 | 83,2 | 41,6 | 0 | 0 | 0 |

## Regras duras

- E-mail oficial é **fe.ferreiradosreis@gmail.com**. O `...777` já entrou por engano uma vez e foi corrigido antes de publicar.
- Projeto sem captura utilizável não entra na grade: Unreal C++ e os três protótipos Unity ficam citados em uma linha, com link para o GitHub, até terem print.
- Nenhum número sem medição: se não mediu, não publica.
- Não tocar na raiz do repo (`index.html`, `en.html`, `style.css` são o portfólio full-stack).

## Conferir antes de publicar

```bash
node tools/check-widths.mjs "file://$PWD/games/" games
curl -s -o /dev/null -w '%{http_code}\n' https://felipefeerreira.github.io/games/games.css
```
