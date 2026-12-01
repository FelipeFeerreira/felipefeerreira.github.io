# site-pessoal / games — instruções para quem mexer aqui

Site de **jogos** do Felipe, separado do portfólio full stack. HTML + CSS puro, sem build, sem framework, sem dependência: `index.html` (EN, principal), `en.html` (cópia EN exigida pelo `tools/check-widths.mjs`, que mede `index.html` e `en.html`), `pt.html` (PT), `games.css`, `shots/`.

Publicado em **https://felipefeerreira.github.io/games/** — pasta `games/` do repo `site-pessoal`, branch `main`. A raiz do repo (`index.html`, `en.html`, `style.css`) é o portfólio full stack e **não é tocada por este trabalho**.

## Temperatura: frame debug, sala escura (correção de 01/12/2026)

O Felipe corrigiu a primeira versão: *"o site de games ficou com a mesma cara do portfólio dev"*. A temperatura de cada site está em `OpenBot/Shared/design/AGENTS.md`, seção **"Temperatura por ramo"**.

| Item | Valor | Por quê |
|---|---|---|
| Base | `#0b0b0c` (`--bg`), faixas `#101012` e `#15161a` | sala escura; o oposto do papel quente `#f3efe6` do portfólio |
| Acento único | `#8ef0a8` fósforo | verde de instrumento, não decoração; nenhum vestígio do carimbo `#cf3f2a` |
| Display | Space Grotesk 700/500 | mesma família do sistema, só título e nome |
| Corpo | **IBM Plex Mono 400** | mono domina: lede, fichas, rótulos, links, rodapé |
| Raio | 0 | igual em todos os sites |
| Motivo | painel de frame debug | cabeçalho de painel, linhas com pontilhado, medidor em fio, `$ ./engine …` no hero |
| Grade | fio de 1px a 72 px, `rgba(236,238,233,.045)` | referência de terminal; traço sólido, sem gradiente de cor |

Proibido aqui: papel creme, `#cf3f2a`, sombra, gradiente de cor, segundo acento, ícone de emoji.

## Contraste medido (WCAG 2.1, texto sobre `#0b0b0c`)

| Cor | Sobre `--bg` | Sobre `--bg-2` | Sobre `--bg-3` | Uso |
|---|---|---|---|---|
| `--ink` `#eceee9` | **16,84:1** | 16,27:1 | 15,47:1 | corpo e título |
| `--ink-70` `#b8bdb6` | **10,30:1** | 9,95:1 | 9,46:1 | texto secundário |
| `--accent` `#8ef0a8` | **14,22:1** | 13,74:1 | 13,07:1 | números, links, CTA |
| `#0b0b0c` sobre `--accent` | **14,22:1** | — | — | texto do botão preenchido |

Mínimo exigido: 4,5:1 no corpo e 3:1 em título grande. Nenhuma cor de texto do site fica abaixo de 9:1.

## Medidas de layout (01/12/2026, `node tools/check-widths.mjs "file://$PWD/games/" games`)

| Largura | Overflow | Alvos < 44×44 | Imagens quebradas | h1 | h2 | Largura da coluna |
|---|---|---|---|---|---|---|
| 320 | 0 | 0 | 0 | 32 px | 24,8 px | 288 px |
| 390 | 0 | 0 | 0 | 32 px | 24,8 px | 358 px |
| 704 | 0 | 0 | 0 | 45,1 px | 24,8 px | 648 px |
| 768 | 0 | 0 | 0 | 49,2 px | 24,8 px | 707 px |
| 1024 | 0 | 0 | 0 | 65,5 px | 31,7 px | 942 px |
| 1280 | 0 | 0 | 0 | 73,6 px | 39,7 px | 1098 px |
| 1440 | 0 | 0 | 0 | 73,6 px | 39,7 px | 1088 px |

PT (`pt.html`) medido em cópia temporária com os mesmos sete tamanhos: mesmos zeros. Abaixo de 760 px o menu **continua visível** (barra quebra em duas linhas) — esconder com `display:none` criava alvos de 0×0 que a medição conta.

## Referências (o que veio de onde)

| Referência | O que foi usado | Onde está |
|---|---|---|
| `Shared/design/AGENTS.md` | temperatura do ramo games, regras comuns (um acento, mono no dado, fio, 44×44) | `:root`, `.perf`, `.proj-prova` |
| `Shared/design/tokens.css` | apenas as duas famílias e a escala; a cor é a do ramo games | `@font-face`, `--fs-*` |
| Portfólio dev (`/`) | estrutura de barra, seção numerada e projeto em linha **sem** herdar a cor | `.top`, `.sec-head`, `.proj` |

## Números da página e a fonte de cada um

Nenhum número entra sem medição. Fonte única: `AGENTS.md` da raiz do `site-pessoal` e o repo `engine`.

| Número | Fonte |
|---|---|
| 561 lógica / 208 OpenGL | `engine_tests` e `engine_gl_tests`, execução de 30/11/2026, 0 falhas |
| 173 fps em 1080p | `engine demo --headless 20000 --to-end --size 1920x1080`, Release com GL, mediana de 5 execuções em 30/11/2026 (174,0 · 180,0 · 173,1 · 171,3 · 173,1), Intel UHD 630, fora da tela |
| 1 draw call / 237 sprites | log de quadro do `engine game --headless 20000 --to-end` |
| 5×0 em 5049 ticks | mesma execução |
| 400 draw calls instanciado 2 | `engine bench 200 --frames 40` e `--instanced` |

## Imagens

- `shots/engine-demo.webp` (800×500, 19 KB): quadro de `engine/docs/img/demo-jogando.png`.
- `shots/pong.webp` (800×500, 5,9 KB): quadro gravado pela própria engine (`game --screenshot-seq`), 1280×720 reduzido.
- Nunca print de terceiro, banco de imagem ou mockup. Projeto sem captura utilizável **não entra na grade** — por isso Unreal e os protótipos Unity aparecem só como linha de texto com link, até terem captura.

## Antes de publicar

1. `node tools/check-widths.mjs "file://$PWD/games/" games` → 0 overflow, 0 alvo < 44×44, 0 imagem quebrada, nas duas páginas medidas.
2. PT e EN com a mesma estrutura (mesmas seções, mesmas fichas, mesmas ordens).
3. Conferir o CSS no ar (`curl -s https://felipefeerreira.github.io/games/games.css | head`), não só o arquivo local.
4. Atualizar a tabela de medidas acima com a data nova.
