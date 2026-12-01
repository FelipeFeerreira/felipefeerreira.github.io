# site-pessoal — instruções para quem mexer aqui

Site de portfólio do Felipe Ferreira dos Reis. HTML + CSS puro, **sem build, sem framework, sem dependência**: `index.html` (PT), `en.html` (EN), `style.css`, a página interna `roadmap-games/` (CSS próprio embutido) e `shots/` com os prints dos projetos.

Publicado em **https://felipefeerreira.github.io/** (branch `main`). Em 30/11/2026 o Felipe autorizou publicar o portfólio novo.

## Referências (01/12/2026, terceira versão)

Pedido do Felipe em 01/12/2026: *"design único, principalmente o site pessoal de portfólio, e que todos sigam um mesmo caminho"*, mandando `https://ctrl-zia.com/#top` como referência. O sistema visual que vale para este site e para os outros fica em `OpenBot/Shared/design/` (`AGENTS.md`, `tokens.css` e `referencia-ctrl-zia.md`, com o que foi medido lá).

| Referência | O que veio (estrutura) | Onde está aqui |
|---|---|---|
| ctrl-zia.com | Leitura da gramática, nunca cópia: hero de tela cheia, título grande com tracking negativo, **um** objeto-assinatura no hero, seção numerada com numeral gigante, fio de 1–2px, raio zero, mono em todo dado | `.hero`, `h1`, `.recibo`, `.sec-head`/`.num`, `.proj` |
| mateusferreira.crd.co | Nome grande no topo, sobre em primeira pessoa, bloco de contato, rodapé simples | `.hero`, `#sobre`, `#contato`, `footer` |
| guselect.com/pt/ | Projeto com print, uma explicação curta e o que ele prova, mais a faixa de números verificáveis | `.proj`, `.recibo` |

Nada de cor, fonte, texto, imagem, telefone ou marca de qualquer uma delas. A identidade é própria: **ficha técnica / cupom fiscal** (papel quente, tinta preta, carimbo vermelho, recibo como prova do trabalho).

## A temperatura do site vem do assunto (regra do Felipe, 01/12/2026)

*"O estilo do site de veterinária combina com veterinária, agora o de games não combina com games."* Clínica acolhedora para clínica (creme `#fbf7f0`, sálvia `#2f6b52`, serifa, cantos suaves); **sala escura e HUD para games** (base `#0d0f12`/`#14181d`, um acento `#8ef0a8`, título e número em condensada caixa alta, mono no dado, raio 0, fio de 1 px, placar e fases). O que se compartilha é a disciplina (um acento, dado em mono, contraste 4,5:1, alvo 44×44, número só com fonte), não a farda. Detalhe de games: `games/AGENTS.md`.

## Escala em números (medida em 01/12/2026 com `tools/check-widths.mjs`)

| Medida | 320 px | 390 px | 768 px | 1280 px | 1440 px |
|---|---|---|---|---|---|
| h1 | 33,6 px | 33,6 px | 66 px | 110 px | 123,8 px |
| h2 | 25,6 px | 25,6 px | 26,1 px | 40 px | 40 px |
| corpo | 17 px | 17 px | 17 px | 17 px | 17 px |
| largura da coluna | 280 px | 350 px | 707 px | 1146 px | 1136 px |
| colunas de projeto | 1 | 1 | 1 | 1 | 1 |
| overflow horizontal | 0 | 0 | 0 | 0 | 0 |
| links abaixo de 44×44 | 0 | 0 | 0 | 0 | 0 |
| imagens quebradas | 0 | 0 | 0 | 0 | 0 |

Projeto é **linha**, não cartão: print de um lado e ficha mono do outro, alternando o lado; abaixo de 820 px empilha. Medido também em 390, 704 e 1024 px: 0 de overflow nas duas páginas.

## Números da home e a fonte de cada um

| Número | Fonte |
|---|---|
| 7.190 vendas concluídas | `select status, count(*) from sales group by status` (somente leitura) no banco de produção em 30/11/2026 17:32: 7.190 `COMPLETED`, 9 canceladas fora da conta |
| 171 testes de backend | GitHub Actions do `retail-pos-java`, run 45032683155 de 22/11/2026: 171, 0 falhas. Execuções de 25 a 27/11 falharam: conferir antes de atualizar o número |
| 1.472.467 registros (Rastro) | tela `/gastos` no ar em 30/11/2026 |
| 561 lógica / 208 OpenGL | `engine_tests` e `engine_gl_tests` rodados em 30/11/2026, 0 falhas |
| 173 fps | `engine demo --headless 20000 --to-end --size 1920x1080`, build Release com GL, 5 execuções em 30/11/2026: 174,0 · 180,0 · 173,1 · 171,3 · 173,1 (mediana 173,1). Intel UHD 630, fora da tela. O `PORTFOLIO.md` da engine ainda cita 192 fps de uma medição antiga |
| 20 produtos, 9 obras | contados nos sites no ar em 30/11/2026 |

## Imagens dos projetos

- Um `.webp` por projeto em `shots/`, **800×500 (16:10)**, ≤150 KB, sempre do próprio projeto: print do site no ar ou captura publicada no repositório dele (engine: `docs/img/demo-jogando.png`; Retail POS: `docs/screenshots/01-caixa.png`, demo com dados fictícios; AgentDesk: `docs/screenshots/dashboard-overview-desktop.png`; Rastro: tela `/gastos`, a parte da demo que respondia com dados em 30/11/2026).
- Nunca usar imagem de anúncio, banco de imagem ou print de terceiro. Preferir a tela do produto à página do repositório no GitHub.
- Projeto sem print utilizável não entra na grade até ter um.

## Paleta e fontes

Tema claro único (`color-scheme: light`). Variáveis em `:root` do `style.css`, nunca hex solto no HTML (conferido: 0 ocorrência): `--paper #f3efe6`, `--paper-2 #e9e3d5`, `--ink #14120f`, `--ink-70/55` como rgba da tinta (`--ink-55` vale .62 desde 01/12 para dar 4,5:1 em texto pequeno; `--ink-dim` .55 fica só no título grande), `--line rgba(20,18,15,.16)`, `--line-strong .34`, `--accent #cf3f2a`, `--accent-ink #ffffff` (letra sobre o carimbo: 4,78:1; o papel dava 4,16:1). `--accent-text #b43623` é o carimbo **só em texto pequeno** (5,24:1 no papel, 4,70:1 no papel 2): frase do hero, `.proj-id`, `.facts dt` e total do recibo. Botão, numerais e detalhes continuam em `--accent #cf3f2a` (decisão do Ditador, 01/12/2026). **Nenhum texto abaixo de 12 px** (`.75rem`; a frase do hero usa `max(.75rem, .155em)`).

Fontes self-hosted em `fonts/`: **Space Grotesk** 500 e 700 (texto e título) e **IBM Plex Mono** 400 (número, rótulo, tag, rodapé). Nenhum CDN, nenhuma requisição de fonte externa; as duas de peso entram com `preload`. Trocar a cor de acento é mexer só em `--accent`.

## Currículos servidos pelo site

| Arquivo | Fonte | Regra |
|---|---|---|
| `felipe-ferreira-cv.pdf` | `Shared/curriculo/src/cv-pt-site.html`; este PDF mediu 88/100 no jobstep em 30/11/2026 | 1 página A4; e-mail **fe.ferreiradosreis@gmail.com**; título sem nome de empresa-alvo |
| `felipe-ferreira-cv-en.pdf` | cópia byte a byte de `FelipeBrain/10-Negocios/carreira/CV-Felipe-Ferreira-EN.pdf` (85/100 em 30/11/2026) | idem |

Gerar com `google-chrome --headless --no-pdf-header-footer --print-to-pdf`. Conferir sempre com `pdfinfo` (1 página, título) e `pdftotext | grep @`.

## Build e medição

Não tem build. Abrir `index.html` é o "build".

```bash
node tools/check-widths.mjs "file://$PWD/" depois
google-chrome --headless=new --hide-scrollbars --window-size=390,844 --screenshot=print-390.png "file://$PWD/index.html"
```

## Regras duras

- E-mail oficial é **fe.ferreiradosreis@gmail.com**. Qualquer outro é erro.
- Não inventar projeto, número, cliente, prêmio ou depoimento. Todo número da home sai de README, CV aprovado ou medição com data.
- Link que não responde 200 sai da página no mesmo dia.
- Não mexer em `retail-pos-*` (privados, contêm dado da loja) nem no repo de peças além do que o dono pedir.
- Data e duração de experiência saem do CV aprovado, nunca de dedução.
- Publicação: `main` é o que está no ar. Depois de publicar, conferir home 200, cada link de projeto 200 e o CV com o e-mail certo.
