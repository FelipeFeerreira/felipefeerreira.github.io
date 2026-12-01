# site-pessoal / games — instruções para quem mexer aqui

Site de **jogos** do Felipe, separado do portfólio full stack. HTML + CSS puro, sem framework e sem dependência: `index.html` (EN, principal), `en.html` (cópia EN que o `tools/check-widths.mjs` mede), `pt.html` (PT), `games.css`, `fonts/`, `shots/`.

**Não editar os HTML à mão:** os três saem de `python3 -I tools/gerar-games.py`, para PT e EN terem sempre a mesma estrutura.

Publicado em **https://felipefeerreira.github.io/games/** (pasta `games/` do repo `site-pessoal`, branch `main`). A raiz do repo (portfólio full stack) não é tocada por este trabalho.

## Regra do Felipe (01/12/2026): a temperatura do site vem do assunto

*"O estilo do site de veterinária combina com veterinária, agora o de games não combina com games."* **Clínica acolhedora para clínica; sala escura e HUD para games.** Não basta trocar a cor da mesma farda: mudam a estrutura, a letra do título e o jeito de mostrar o trabalho. Antes de reaproveitar o esqueleto de outro site, perguntar se ele serve ao assunto.

| Item | Games (aqui) | Contraexemplo: clínica |
|---|---|---|
| Base | `#0d0f12` e `#14181d` em faixas alternadas | creme `#fbf7f0` |
| Acento único | `#8ef0a8` fósforo | verde-sálvia `#2f6b52` |
| Título e número | Barlow Condensed 700, CAIXA ALTA; nome até 8,5rem, placar até 6,5rem | Fraunces |
| Texto corrido | fonte do sistema 17 px | — |
| Dado (versão, fps, teste, tag, rótulo) | IBM Plex Mono, mínimo 13 px | Plex Mono só no dado |
| Raio / sombra | 0 / nenhuma; fio de 1 px | 12 px permitido |
| Linguagem | placar, fases numeradas, painel de frame debug com cantos de HUD, grade e varredura | ficha de atendimento |

O `OpenBot/Shared/design/AGENTS.md` ainda lista Space Grotesk para games; a direção de 01/12 à tarde (condensada) é a que está aqui.

## Estrutura

Barra → tela inicial (nome, botões e painel de frame debug) → **Placar** (4 números) → **Fases** (grade de fichas: número, nome, motor, o que se joga, prova ou situação, tags, link) → Como trabalho → Arsenal → Contato. Fases com prova medida têm borda no acento; protótipos têm borda neutra e rótulo "Situação".

## Imagens

- `shots/engine-demo.webp` e `shots/pong.webp`: quadros renderizados pela própria engine.
- Sem captura: grade e linhas de varredura em CSS com o texto **"captura a caminho"**. Nunca inventar quadro de jogo.
- `stylish-combat-unity` tem GIF real no README (17/11), **não usado**: o inimigo aparece em magenta chapado, aparência típica de material faltando no Unity. Corrigir no jogo e gravar de novo antes de usar.

## Números e afirmações, com fonte

| O que está na página | Fonte |
|---|---|
| 561 lógica / 208 OpenGL | `engine_tests` e `engine_gl_tests`, 30/11/2026, 0 falhas; README e PORTFOLIO.md da engine |
| 173 fps, 16 draw calls, 5,8 ms em 1080p | demo headless, mediana de 5 execuções em 30/11/2026 (171–180 fps), Intel UHD 630, fora da tela |
| 400 draw calls, 2 com instancing | `engine bench 200` (PORTFOLIO.md, 30/11). O fps do bench não está na página |
| 5×0 em 5049 ticks, 1 draw call, 237 sprites | `docs/RELEASE-v0.1.md` e log de quadro da engine |
| 6/6 em 499 ticks | demo headless, 30/11/2026 |
| O que se joga nos protótipos Unity e Unreal | seção "What it demonstrates"/"Systems to explore" de cada README, lida em 01/12/2026 |
| "Não verificado" nas fases 04–06 | seção de status/verificação de cada README |

`flappy-plane-unreal` é privado: não entra.

## Medidas (01/12/2026, build local, Chrome headless, `index.html` e `pt.html`)

| Largura | 320 | 390 | 768 | 1280 | 1440 |
|---|---|---|---|---|---|
| overflow horizontal | 0 | 0 | 0 | 0 | 0 |
| alvos abaixo de 44×44 | 0 | 0 | 0 | 0 | 0 |
| falhas de contraste | 0 | 0 | 0 | 0 | 0 |
| texto abaixo de 12 px | 0 | 0 | 0 | 0 | 0 |

Menor contraste de texto medido: 8,04:1. Texto `#eef2f0`: 16,99 / 15,78 / 14,50:1 sobre `#0d0f12` / `#14181d` / `#1b2027`; secundário `#aeb8b3`: 9,42 / 8,75 / 8,04:1; fósforo: 13,87 / 12,88 / 11,84:1. Fichas em 1 coluna até 860 px e 2 acima. Movimento: entrada única e cursor do console; com movimento reduzido, 0 animações.

## Antes de publicar

1. `python3 -I tools/gerar-games.py`
2. `node tools/check-widths.mjs "file://$PWD/games/" games` → 0 overflow, 0 alvo < 44×44, 0 imagem quebrada. Link escondido (como o botão do repositório na barra até 560 px) não conta como alvo. A ferramenta exige a classe `.projgrid` na grade de fases.
3. Depois de publicar, conferir o CSS no ar (`games.css?v=2`) e as fontes em `games/fonts/` com 200.

## Histórico

01/12 10:09 (`da8b366`): mesmo visual do portfólio. 10:38 (`9db1745`): sala escura, mas com o esqueleto do portfólio (39 de 50 classes em comum, Space Grotesk em minúsculas, mono 11 px em 15 trechos). Tarde: estrutura própria de jogo (este documento; 20 de 53 nomes de classe em comum, todos genéricos). A versão com estrutura própria foi ao ar em 01/12 13:19 (`d99bc97`) e foi medida no ar: `index.html` e `pt.html` nas 5 larguras, mais 390 com movimento reduzido, 0 falhas. Esse commit saiu de outra sessão usando este mesmo clone, durante o trabalho; a mensagem dele troca os rótulos (são 208 testes de OpenGL, não "quadros"; 173 é fps, não "shaders"). O texto das páginas está certo.
