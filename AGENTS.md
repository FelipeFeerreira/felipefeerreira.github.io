# site-pessoal — instruções para quem mexer aqui

Site de currículo do Felipe Ferreira dos Reis. HTML + CSS puro, **sem build, sem framework, sem dependência**: três arquivos na raiz (`index.html` PT, `en.html` EN, `style.css`) e uma página interna (`roadmap-games/index.html`, com CSS próprio embutido).

## Padrão obrigatório

Seguir [padrao-de-vitrine.md](../../Documents/FelipeBrain/30-Projetos/portfolio/padrao-de-vitrine.md) (`/home/emporio-ferreira/Documents/FelipeBrain/30-Projetos/portfolio/padrao-de-vitrine.md`). Resumo que vale aqui: corpo 16 px, h1 48 px no desktop e 30 px no celular, alvo de toque 44×44 px, contraste ≥ 4,5:1, uma cor de ação só, zero overflow horizontal a 390 e 1280 px.

## Referência visual

**https://brittanychiang.com/** — medida em 23/11/2026 com Chrome headless, não copiada de memória:

| O que copiar | Número medido |
|---|---|
| h1 no desktop (1280) | 48 px |
| h1 no celular (390) | 36 px |
| corpo | 16 px |
| largura da página | 1280 px, com conteúdo útil de 1184 px |
| cor de ação | só em link e CTA; título e tagline neutros |

**Não copiar:** o layout de duas colunas com barra lateral fixa, o tema escuro como padrão, as animações de entrada e o efeito de luz que segue o mouse. Este site é uma coluna, tema claro, sem JavaScript.

## Números reais deste site (medidos em 23/11/2026, pós-correção)

| Medida | 390 px | 1280 px |
|---|---|---|
| h1 | 30 px | 48 px |
| corpo | 16 px | 16 px |
| razão h1 / corpo | 1,88× | 3,0× |
| largura do conteúdo (`.wrap`) | 390 px (full) | 608 px (`--wrap: 38rem`) |
| altura do hero | 505 px | 401 px |
| menor alvo de toque | 44×44 px (link de idioma) | 44×44 px |
| overflow horizontal | 0 | 0 |

Medido com `tools/measure.mjs` em 23/11/2026 depois das correções: overflow horizontal 0 também a 320 px, nas três páginas (PT, EN, roadmap).

O conteúdo é deliberadamente estreito (38 rem): é um currículo de uma coluna, não uma vitrine de portfólio larga. Não alargar sem pedido.

## Paleta e fontes (as reais, de `style.css`)

Variáveis em `:root`, nunca hex solto no HTML:

| Variável | Claro | Escuro (`prefers-color-scheme: dark`) |
|---|---|---|
| `--bg` | `#ffffff` | `#0e1116` |
| `--ink` (texto) | `#12161c` | `#eef2f7` |
| `--muted` (secundário) | `#55606d` | `#9fb0c3` |
| `--line` (borda) | `#e2e8ef` | `#232c38` |
| `--accent` (ação) | `#0b5cad` | `#6bb0ff` |
| `--card` / `--card-line` | `#f7f9fc` / `#cfd8e3` | `#151b24` / `#2b3644` |

Contraste conferido: `--ink` 18,15:1 e `--muted` 6,4:1 sobre `--bg` claro; `--accent` 6,67:1. O `--accent` só vai em botão, link e foco — título e tagline ficam em `--ink`.

Fontes: `system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` (corpo) e `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace` (tags). Nada de fonte externa, nada de `@font-face` — o site abre offline.

A página `roadmap-games` tem paleta própria embutida (`--bg:#0d1117`, `--accent:#57c7ff`), escura por decisão dela. Não unificar com a home.

## Build

Não tem. Abrir `index.html` no navegador é o "build". Não introduzir bundler, npm ou CDN sem pedido.

## Print e medição

Print do antes/depois, sempre nas duas larguras:

```bash
cd ~/orca/site-pessoal
google-chrome --headless=new --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=390,844 --screenshot=/tmp/opencode/print-390.png file://$PWD/index.html
google-chrome --headless=new --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1280,900 --screenshot=/tmp/opencode/print-1280.png file://$PWD/index.html
```

Medição em número (fonte do tamanho real computado, alvo de toque, contraste e overflow):

```bash
node tools/measure.mjs file://$PWD/index.html antes
node tools/measure.mjs file://$PWD/roadmap-games/index.html antes-interna
```

O script imprime JSON com `bodyFont`, `h1Font`, `contentWidth`, `heroHeight`, `smallestTarget`, `targetsBelow44`, `samples` (contraste) e `overflow`, e grava os PNGs em `/tmp/opencode/shots/`.

Prints aprovados ficam em `/home/emporio-ferreira/Documents/FelipeBrain/30-Projetos/portfolio/auditoria-site-2026-11-23/`.

## Regras duras

- **Não publicar, não dar push no `main`.** Publicação é decisão do Felipe (pergunta 134). Trabalhar em branch, entregar print e número.
- Não alterar o CV (`felipe-ferreira-cv.pdf`) nem dados de formação/experiência sem ordem: data e duração saem do CV aprovado, nunca de dedução.
- Não mexer no repo de peças (é do Trabaiador) nem em `retail-pos-*` (privados, contêm dado da loja).
- Relatório sem print e sem número não é entrega.
