# site-pessoal — instruções para quem mexer aqui

Site de portfólio do Felipe Ferreira dos Reis. HTML + CSS puro, **sem build, sem framework, sem dependência**: `index.html` (PT), `en.html` (EN), `style.css`, a página interna `roadmap-games/` (CSS próprio embutido) e `shots/` com os prints dos projetos.

Publicado em **https://felipefeerreira.github.io/** (branch `main`). Em 30/11/2026 o Felipe autorizou publicar o portfólio novo.

## Estrutura da home (decidida em 30/11/2026)

Pedido dele: "site bonito, com tema de games, tipo o site do guselect mas mais profissional".

Referência medida em guselect.com (30/11/2026), só a **estrutura** — nada de texto, imagem ou marca de terceiro:

| O que a referência faz | O que este site faz |
|---|---|
| Home em grade de cards grandes de projeto, cada um com print, nome, uma linha e botão de ação | `.projgrid` com 8 `.pcard`, print 16:10 (`shots/*.webp`), nome, uma linha, tags e link de demo e/ou repositório |
| Faixa "About" com números verificáveis e lista de papéis | seção `#construo` com quatro `.stat`: 6.964 vendas, 170+ testes, 561 checagens, 192 fps |
| Tom gamer sóbrio, sem hype e sem newsletter inventada | mesmo tom; nenhum número, prêmio ou depoimento sem fonte |

## Escala em números (medida em 30/11/2026 com `tools/measure.mjs`)

| Medida | 320 px | 390 px | 1280 px |
|---|---|---|---|
| h1 | 30 px | 30 px | 48 px |
| h2 | 18 px | 18 px | 18 px |
| corpo | 16 px | 16 px | 16 px |
| largura do conteúdo (`.wrap`, `--wrap: 72rem`) | 320 px | 390 px | 1152 px |
| overflow horizontal | 0 | 0 | 0 |
| menor alvo de toque | 45×44 px (link de idioma) | idem | idem |
| alvos abaixo de 44 px | 0 | 0 | 0 |

Grade: 1 coluna abaixo de 44 rem, 2 colunas de 44 a 64 rem, 3 colunas a partir de 64 rem.

`--wrap` passou de 38 rem para 72 rem em 30/11/2026 porque a home virou grade de projetos com print. A página `roadmap-games/` continua com largura própria.

## Imagens dos projetos

- Um `.webp` por projeto em `shots/`, **800×500 (16:10)**, ≤150 KB, gerado de print real do site ou do repositório: Chrome headless a 1280 px de largura e conversão por `ffmpeg -c:v libwebp`.
- Nunca usar imagem de anúncio, banco de imagem ou print de terceiro. Print de repositório do GitHub é permitido porque é página do próprio projeto.
- Projeto sem print utilizável não entra na grade até ter um.

## Paleta e fontes

Variáveis em `:root`, nunca hex solto no HTML:

| Variável | Claro | Escuro (`prefers-color-scheme: dark`) |
|---|---|---|
| `--bg` | `#ffffff` | `#0e1116` |
| `--ink` | `#12161c` | `#eef2f7` |
| `--muted` | `#55606d` | `#9fb0c3` |
| `--line` | `#e2e8ef` | `#232c38` |
| `--accent` (ação) | `#0b5cad` | `#6bb0ff` |
| `--card` / `--card-line` | `#f7f9fc` / `#cfd8e3` | `#151b24` / `#2b3644` |

Fontes: `system-ui` no corpo e `ui-monospace` nas tags. Sem fonte externa, sem `@font-face`.

## Currículos servidos pelo site

| Arquivo | Fonte | Regra |
|---|---|---|
| `felipe-ferreira-cv.pdf` | `Shared/curriculo/src/cv-pt.html` | 1 página A4; e-mail **fe.ferreiradosreis@gmail.com** |
| `felipe-ferreira-cv-en.pdf` | `Shared/curriculo/src/cv-en.html` | idem |

Gerar com `google-chrome --headless --no-pdf-header-footer --print-to-pdf`. Conferir sempre com `pdfinfo` (1 página) e `pdftotext | grep @` (o `fe.`, zero `777`).

## Build e medição

Não tem build. Abrir `index.html` é o "build".

```bash
node tools/measure.mjs "file://$PWD/index.html" depois
google-chrome --headless=new --hide-scrollbars --window-size=390,844 --screenshot=print-390.png "file://$PWD/index.html"
```

## Regras duras

- E-mail oficial é **fe.ferreiradosreis@gmail.com**. Qualquer outro é erro.
- Não inventar projeto, número, cliente, prêmio ou depoimento. Todo número da home sai de README, CV aprovado ou medição com data.
- Link que não responde 200 sai da página no mesmo dia.
- Não mexer em `retail-pos-*` (privados, contêm dado da loja) nem no repo de peças além do que o dono pedir.
- Data e duração de experiência saem do CV aprovado, nunca de dedução.
- Publicação: `main` é o que está no ar. Depois de publicar, conferir home 200, cada link de projeto 200 e o CV com o e-mail certo.
