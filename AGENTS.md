# site-pessoal — instruções para quem mexer aqui

Site de portfólio do Felipe Ferreira dos Reis. HTML + CSS puro, **sem build, sem framework, sem dependência**: `index.html` (PT), `en.html` (EN), `style.css`, a página interna `roadmap-games/` (CSS próprio embutido) e `shots/` com os prints dos projetos.

Publicado em **https://felipefeerreira.github.io/** (branch `main`). Em 30/11/2026 o Felipe autorizou publicar o portfólio novo.

## Referências atuais (30/11/2026, segunda versão)

Pedido do Felipe: refazer o site combinando dois sites que ele mandou. Copiar **estrutura**, nunca texto, imagem, marca, nome de cliente, cidade, telefone ou identidade de nenhum dos dois.

| Referência | O que veio (estrutura) | Onde está aqui |
|---|---|---|
| mateusferreira.crd.co | Topo centrado com nome grande e cargo em maiúsculas espaçadas; formato de cartão com respiro; "sobre" em primeira pessoa; bloco de contato com cidade, e-mail, LinkedIn e CV; lista de ferramentas de uso real; rodapé simples | `.hero .panel`, `.role`, `#sobre`, `#contato`, `.toolgrid`, `footer` |
| guselect.com/pt/ | Grade de cards com print, uma explicação curta e botão de ação por projeto; faixa de números verificáveis | `.projgrid` / `.pcard`, `.stats` + `.note` |

Não veio: cores, fontes, textos, imagens, vídeos, telefone e a linha de copyright. O tema escuro com destaque verde é próprio deste site.

Ordem da página: barra (seções + PT/EN) → topo → números → projetos → sobre → ferramentas → contato → rodapé. Cada card tem 2 linhas: o que é e o que prova. Projeto de cliente fictício é declarado como fictício no card.

## Escala em números (medida em 30/11/2026 com `tools/check-widths.mjs`)

| Medida | 320 px | 390 px | 768 px | 1280 px | 1440 px |
|---|---|---|---|---|---|
| h1 (maiúsculas) | 28 px | 28 px | 43 px | 48 px | 48 px |
| h2 (maiúsculas) | 20 px | 20 px | 20 px | 20 px | 20 px |
| corpo | 16 px | 16 px | 16 px | 16 px | 16 px |
| largura da grade | 283 px | 353 px | 731 px | 1115 px | 1115 px |
| colunas de projeto | 1 | 1 | 2 | 2 | 2 |
| overflow horizontal | 0 | 0 | 0 | 0 | 0 |
| links abaixo de 44×44 px | 0 | 0 | 0 | 0 | 0 |

Largura máxima `--wrap: 72rem`. Grade de projetos: 1 coluna abaixo de 44 rem, 2 a partir daí (card grande, como na referência). Números: 2×2 no celular, 4 em linha a partir de 44 rem. A página `roadmap-games/` tem CSS próprio.

`index.html` e `en.html` têm a mesma estrutura: toda mudança entra nas duas.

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

Tema escuro único (`color-scheme: dark`). Variáveis em `:root`, nunca hex solto no HTML: `--bg #0d1015`, `--bar #090b0f`, `--card #151a22`, `--line #29313d`, `--ink #edf1f7`, `--muted #a5b0c0`, `--accent #5fe0b0`, `--accent-ink #06150f`.

Fontes: `system-ui` no corpo; `ui-monospace` no cargo, nos números, nos rótulos e nas tags. Sem fonte externa.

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
