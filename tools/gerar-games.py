#!/usr/bin/env python3
"""Gera games/index.html (EN, principal), games/en.html (cópia EN) e games/pt.html.
PT e EN saem da mesma estrutura. Todo número e todo "provado/não provado" tem fonte
em games/AGENTS.md. Uso: python3 tools/gerar-games.py"""
import os

G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "games")
GH = "https://github.com/FelipeFeerreira"
MAIL = "fe.ferreiradosreis@gmail.com"

# (num, imagem|None, motor, tags, [(url, en, pt)], {en: (nome, id, joga, prova, alt)}, {pt: ...})
STAGES = [
 ("01", "engine-demo.webp", "C++20 · OpenGL 4.6", ["SDL3", "ImGui", "glTF", "CMake"],
  [(GH + "/engine", "Repository", "Repositório"), (GH + "/engine/blob/master/PORTFOLIO.md", "Numbers and limits", "Números e limites")],
  ("A 3D engine written from scratch", "My own engine",
   "Move with WASD and collect the six cubes in the 3D demo. The same engine has a 2D sprite batch, shadows, a glTF loader and a scene editor with gizmo and undo.",
   "561 logic + 208 OpenGL tests, 0 failures. Demo at 1080p: 16 draw calls, 5.8 ms per frame (173 fps). 400 draw calls in the bench, 2 when instanced.",
   "3D demo of the engine: coloured cubes on a tiled floor with shadows, HUD at the top left."),
  ("Engine 3D escrita do zero", "Engine própria",
   "Mova com WASD e colete os seis cubos na demo 3D. A mesma engine tem sprite batch 2D, sombra, carregador glTF e editor de cena com gizmo e undo.",
   "561 testes de lógica + 208 de OpenGL, 0 falhas. Demo em 1080p: 16 draw calls, 5,8 ms por quadro (173 fps). 400 draw calls no bench, 2 com instancing.",
   "Demo 3D da engine: cubos coloridos num piso, com sombra e HUD no alto à esquerda.")),
 ("02", "pong.webp", "C++20 · my engine", ["gameplay", "fixed step", "sprite batch", "headless"],
  [(GH + "/engine/tree/master/src/game", "Source", "Código"), (GH + "/engine/releases", "Release", "Release")],
  ("Pong, built only with it", "First game on the engine",
   "A match to five points against an AI with reaction delay, with seven-segment score and title and end screens.",
   "Deterministic headless run: 5×0 in 5049 ticks. 1 draw call and 237 sprites per frame. The image is a frame the engine wrote itself.",
   "Pong running in the engine: two paddles, the ball and the seven-segment score."),
  ("Pong, feito só com ela", "Primeiro jogo da engine",
   "Partida até cinco pontos contra uma IA com atraso de reação, com placar em sete segmentos e telas de início e fim.",
   "Execução headless determinística: 5×0 em 5049 ticks. 1 draw call e 237 sprites por quadro. A imagem é um quadro gravado pela própria engine.",
   "Pong rodando na engine: duas raquetes, a bola e o placar em sete segmentos.")),
 ("03", None, "Unity · C#", ["combat", "combos", "lock-on", "procedural audio"],
  [(GH + "/stylish-combat-unity", "Repository", "Repositório")],
  ("Stylish Combat", "Action combat prototype",
   "Third-person fighting: three-hit combos, launchers, air juggling, a ranged shot, dodge and lock-on, with waves, a boss and a style meter.",
   "Study prototype with public source, not a released game. No performance number measured.", ""),
  ("Stylish Combat", "Protótipo de combate",
   "Luta em terceira pessoa: combo de três golpes, lançamento e combo aéreo, ataque à distância, esquiva e trava de alvo, com ondas, chefe e medidor de estilo.",
   "Protótipo de estudo com código público, não é jogo lançado. Sem número de desempenho medido.", "")),
 ("04", None, "Unity · C#", ["FPS", "procedural", "synth audio", "editor tools"],
  [(GH + "/justiceiro-unity", "Repository", "Repositório")],
  ("Justiceiro", "Arena shooter prototype",
   "First-person arena: double jump, sprint and dashes, four weapon types, enemy waves, keys that open the way and a boss. Level, art and sound come from code.",
   "Study prototype. Per its README, a fresh import, a playthrough and a build were not verified at publication. Nothing measured.", ""),
  ("Justiceiro", "Protótipo de tiro em arena",
   "Arena em primeira pessoa: pulo duplo, corrida e dash, quatro tipos de arma, ondas de inimigos, chaves que abrem o caminho e chefe. Fase, arte e som saem do código.",
   "Protótipo de estudo. Segundo o README, importação limpa, partida e build não foram verificados na publicação. Nada medido.", "")),
 ("05", None, "Unity · C#", ["educational", "circuits", "calculus", "UI in Portuguese"],
  [(GH + "/electrocooked-unity", "Repository", "Repositório")],
  ("ElectroCooked", "Educational game prototype",
   "Take circuit orders, carry components between workstations against the clock, put out fires and answer calculus questions in the classroom.",
   "Study prototype. Per its README, a fresh import, a playthrough and a build were not verified at publication. Nothing measured.", ""),
  ("ElectroCooked", "Protótipo de jogo educativo",
   "Receba pedidos de circuito, leve componentes entre as bancadas contra o relógio, apague incêndios e responda questões de cálculo na sala.",
   "Protótipo de estudo. Segundo o README, importação limpa, partida e build não foram verificados na publicação. Nada medido.", "")),
 ("06", None, "Unreal Engine 5.8 · C++", ["source study", "interaction", "circuits", "calculus"],
  [(GH + "/campus-clash-unreal", "Source", "Código")],
  ("Campus Clash", "C++ source study",
   "Systems of an educational campus: circuit exercises at workstations, calculus lessons, and picking up, carrying and interacting with objects.",
   "Source only: it does not run by itself and has no playable build. This extracted code was not compiled or play-tested.", ""),
  ("Campus Clash", "Estudo de código em C++",
   "Sistemas de um campus educativo: exercícios de circuito em bancadas, aulas de cálculo e pegar, carregar e interagir com objetos.",
   "Só código-fonte: não roda sozinho e não tem build jogável. Esta extração não foi compilada nem testada em jogo.", "")),
]

T = {
 "en": dict(lang="en", me="EN", other=("pt.html", "pt-BR", "PT"), title="Felipe Ferreira — Game programmer",
  desc="Game programming portfolio: a from-scratch C++20 / OpenGL 4.6 engine with its own editor, a playable Pong built only with it, and Unity and Unreal study prototypes, each labelled with what is and is not proven.",
  navl="Sections", langl="Language", ids=["score", "stages", "player", "loadout", "contact"], menu=["Score", "Stages", "Player", "Loadout", "Contact"],
  repo="Engine repo", tag="P1 · Salto/SP · remote", role="Game programmer", stack="C++ / OpenGL / Unity / Unreal",
  lede="I build the engine my games run on: C++20 and OpenGL 4.6 written from scratch, with a glTF loader, a scene editor and a playable Pong on top of it.",
  b1="See the stages", b2="Source and numbers", b3="Study roadmap",
  hud_label="Frame log of the engine, measured", hud=("frame debug", "engine"),
  rows=[("Pong · draw calls", "1"), ("Pong · sprites per frame", "237"), ("Pong · match, ticks", "5049"), ("3D demo · draw calls", "16"), ("3D demo · frame, 1080p", "5.8 ms"), ("3D demo · items", "6/6")],
  console="./engine demo --headless --to-end", result="6/6 collected, 499 ticks", foot="Intel UHD 630 · Mesa 26.0.8 · offscreen",
  scoreh="Scoreboard", score=[("561", "logic tests passing"), ("208", "OpenGL tests passing"), ("173", "fps, 3D demo at 1080p"), ("5×0", "Pong, headless match")],
  fonte="Tests: engine_tests 561/561 and engine_gl_tests 208/208, run on 30 Nov 2026 with 0 failures. 1080p: median of 5 runs on 30 Nov 2026 (171–180 fps), off-screen with no vsync cap, Intel UHD 630. Pong: from the engine's own run and frame log.",
  stagesh="Stages", stage="Stage", labels=("Engine", "You play", "You explore", "Proof", "Status"), soon="capture on the way",
  intro="Two stages run on my own engine and have measured proof. Four are study prototypes: the card says what each one does not prove.",
  playerh="How I work",
  about=["I learn by building the thing twice: first the smallest version that runs, then the version that can be measured. The engine started as a window that cleared the screen; it now has a shadow map, a glTF loader and gamma correction, and each step has a test that fails if the feature silently disappears.",
         "When a number looks good I try to break it — the PBR test compares the pixel against the light equation by hand, and the shadow test isolates the penumbra from the object's silhouette. If the measurement can't discriminate, I say so instead of shipping the number."],
  facts=[("Language of the engine", "C++20, no exceptions in the hot path, fixed-step loop with catch-up."), ("What I refuse to fake", "Resolution, frame time and screenshots. The images here are frames the engine rendered; where there is no capture yet, the card says so."), ("Where the numbers live", "In the repository, one command per row, so anyone can rerun them.")],
  loadh="Loadout", groups=[("Engine work", ["C++20", "OpenGL 4.6", "GLSL", "SDL3", "glm", "Dear ImGui", "CMake", "glTF 2.0"]), ("Engines", ["Unity · C#", "Unreal · C++"]), ("Verification", ["glReadPixels", "headless runs", "GitHub Actions", "frame.csv"])],
  contacth="Contact", place="Salto, São Paulo · Brazil · remote", cl=("Email", "GitHub", "Full-stack work"), c1="Engine repository", c2="Latest release",
  footer="Felipe Ferreira dos Reis · 2026 · games portfolio", full="Full-stack portfolio", otherlong="Português"),
 "pt": dict(lang="pt-BR", me="PT", other=("index.html", "en", "EN"), title="Felipe Ferreira — Programador de jogos",
  desc="Portfólio de programação de jogos: engine própria em C++20 / OpenGL 4.6 com editor, um Pong jogável feito só com ela e protótipos de estudo em Unity e Unreal, cada um com o que está e o que não está provado.",
  navl="Seções", langl="Idioma", ids=["placar", "fases", "jogador", "arsenal", "contato"], menu=["Placar", "Fases", "Jogador", "Arsenal", "Contato"],
  repo="Repo da engine", tag="P1 · Salto/SP · remoto", role="Programador de jogos", stack="C++ / OpenGL / Unity / Unreal",
  lede="Escrevo a engine em que meus jogos rodam: C++20 e OpenGL 4.6 do zero, com carregador glTF, editor de cena e um Pong jogável em cima dela.",
  b1="Ver as fases", b2="Código e números", b3="Roteiro de estudos",
  hud_label="Log de quadro da engine, medido", hud=("frame debug", "engine"),
  rows=[("Pong · draw calls", "1"), ("Pong · sprites por quadro", "237"), ("Pong · partida, ticks", "5049"), ("demo 3D · draw calls", "16"), ("demo 3D · quadro, 1080p", "5,8 ms"), ("demo 3D · itens", "6/6")],
  console="./engine demo --headless --to-end", result="6 de 6 coletados, 499 ticks", foot="Intel UHD 630 · Mesa 26.0.8 · fora da tela",
  scoreh="Placar", score=[("561", "testes de lógica passando"), ("208", "testes de OpenGL passando"), ("173", "fps, demo 3D em 1080p"), ("5×0", "Pong, partida headless")],
  fonte="Testes: engine_tests 561/561 e engine_gl_tests 208/208, rodados em 30/11/2026 com 0 falhas. 1080p: mediana de 5 execuções em 30/11/2026 (171–180 fps), fora da tela e sem limite de vsync, Intel UHD 630. Pong: da execução e do log de quadro da própria engine.",
  stagesh="Fases", stage="Fase", labels=("Motor", "O que se joga", "O que se explora", "Prova", "Situação"), soon="captura a caminho",
  intro="Duas fases rodam na minha engine e têm prova medida. Quatro são protótipos de estudo: a ficha diz o que cada um não prova.",
  playerh="Como trabalho",
  about=["Aprendo construindo a coisa duas vezes: primeiro a menor versão que roda, depois a versão que dá para medir. A engine começou como uma janela que limpava a tela; hoje tem shadow map, carregador glTF e correção de gama, e cada passo tem um teste que falha se o recurso sumir sem aviso.",
         "Quando um número parece bom, tento quebrá-lo — o teste de PBR compara o pixel com a equação de luz feita à mão, e o teste de sombra separa a penumbra da silhueta do objeto. Se a medida não consegue distinguir, eu digo isso em vez de publicar o número."],
  facts=[("Linguagem da engine", "C++20, sem exceções no caminho quente, laço de passo fixo com recuperação."), ("O que não falsifico", "Resolução, tempo de quadro e captura. As imagens daqui são quadros que a engine renderizou; onde ainda não há captura, a ficha diz."), ("Onde ficam os números", "No repositório, um comando por linha, para qualquer pessoa rodar de novo.")],
  loadh="Arsenal", groups=[("Engine", ["C++20", "OpenGL 4.6", "GLSL", "SDL3", "glm", "Dear ImGui", "CMake", "glTF 2.0"]), ("Motores", ["Unity · C#", "Unreal · C++"]), ("Verificação", ["glReadPixels", "execução headless", "GitHub Actions", "frame.csv"])],
  contacth="Contato", place="Salto, São Paulo · Brasil · remoto", cl=("E-mail", "GitHub", "Trabalho full stack"), c1="Repositório da engine", c2="Última release",
  footer="Felipe Ferreira dos Reis · 2026 · portfólio de jogos", full="Portfólio full stack", otherlong="English"),
}


def li(items):
    return "".join(f"<li>{i}</li>" for i in items)


def render(k):
    t = T[k]
    i = 5 if k == "en" else 6
    ids = t["ids"]
    cards = []
    for st in STAGES:
        num, img, motor, tags, links = st[:5]
        name, kind, play, proof, alt = st[i]
        motor_t = motor.replace("my engine", "minha engine") if k == "pt" else motor
        if img:
            media = f'<img src="shots/{img}" width="800" height="500" alt="{alt}" loading="lazy">'
        else:
            media = f'<div class="soon"><span class="soon-num" aria-hidden="true">{num}</span><span class="soon-txt">{t["soon"]}</span></div>'
        play_label = t["labels"][2] if num == "06" else t["labels"][1]
        proof_label = t["labels"][3] if img else t["labels"][4]
        btns = "".join(f'<a class="btn{" primary" if n == 0 else ""}" href="{u}" aria-label="{name}: {en if k == "en" else pt}">{en if k == "en" else pt}</a>' for n, (u, en, pt) in enumerate(links))
        cards.append(f'''      <article class="stage{" proven" if img else ""}">
        <header class="stage-head"><span class="stage-num">{num}</span><div><p class="stage-kind">{t["stage"]} {num} · {kind}</p><h3>{name}</h3></div></header>
        <figure class="stage-media">{media}</figure>
        <dl class="sheet">
          <div><dt>{t["labels"][0]}</dt><dd class="mono">{motor_t}</dd></div>
          <div><dt>{play_label}</dt><dd>{play}</dd></div>
          <div class="proof"><dt>{proof_label}</dt><dd>{proof}</dd></div>
        </dl>
        <ul class="tags">{li(tags)}</ul>
        <div class="links">{btns}</div>
      </article>''')
    o = t["other"]
    menu = "".join(f'<a href="#{a}">{b}</a>' for a, b in zip(ids, t["menu"]))
    rows = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["rows"])
    score = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["score"])
    about = "".join(f"\n      <p>{p}</p>" for p in t["about"])
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["facts"])
    groups = "".join(f'<div class="slot"><h3>{a}</h3><ul class="chips">{li(b)}</ul></div>' for a, b in t["groups"])
    canonical = "https://felipefeerreira.github.io/games/" + ("pt.html" if k == "pt" else "")
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0d0f12">
<link rel="preload" href="fonts/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="games.css?v=2">
<link rel="alternate" hreflang="{o[1]}" href="{o[0]}">
<link rel="canonical" href="{canonical}">
</head>
<body>

<div class="top">
  <div class="wrap bar">
    <a class="brand" href="#top">Felipe Ferreira<i>// games</i></a>
    <nav class="menu" aria-label="{t["navl"]}">{menu}</nav>
    <nav class="lang" aria-label="{t["langl"]}"><span aria-current="true">{t["me"]}</span><a href="{o[0]}" hreflang="{o[1]}">{o[2]}</a></nav>
    <a class="btn primary repo" href="{GH}/engine">{t["repo"]}</a>
  </div>
</div>

<main>

<header class="band hero" id="top">
  <div class="wrap hero-in">
    <div>
      <p class="player-tag">{t["tag"]}</p>
      <h1><span>Felipe Ferreira</span><span class="role">{t["role"]}</span></h1>
      <p class="stack">{t["stack"]}</p>
      <p class="lede">{t["lede"]}</p>
      <div class="actions">
        <a class="btn primary big" href="#{ids[1]}">▶ {t["b1"]}</a>
        <a class="btn big" href="{GH}/engine">{t["b2"]}</a>
        <a class="btn big" href="../roadmap-games/">{t["b3"]}</a>
      </div>
    </div>
    <aside class="hud" aria-label="{t["hud_label"]}">
      <p class="hud-head"><span>{t["hud"][0]}</span><span>{t["hud"][1]}</span></p>
      <dl class="hud-rows">{rows}</dl>
      <p class="console"><b>$</b> {t["console"]}<br><span>&gt; {t["result"]}</span><i class="cursor" aria-hidden="true"></i></p>
      <p class="hud-foot">{t["foot"]}</p>
    </aside>
  </div>
</header>

<section class="band alt score" id="{ids[0]}">
  <div class="wrap">
    <h2 class="score-title">{t["scoreh"]}</h2>
    <ul class="board">{score}</ul>
    <p class="source">{t["fonte"]}</p>
  </div>
</section>

<section class="band sec" id="{ids[1]}">
  <div class="wrap">
    <h2>{t["stagesh"]}</h2>
    <p class="intro">{t["intro"]}</p>
    <div class="stages projgrid">
{chr(10).join(cards)}
    </div>
  </div>
</section>

<section class="band alt sec" id="{ids[2]}">
  <div class="wrap">
    <h2>{t["playerh"]}</h2>
    <div class="about">{about}
    </div>
    <dl class="facts">{facts}</dl>
  </div>
</section>

<section class="band sec" id="{ids[3]}">
  <div class="wrap">
    <h2>{t["loadh"]}</h2>
    <div class="loadout">{groups}</div>
  </div>
</section>

<section class="band alt sec" id="{ids[4]}">
  <div class="wrap">
    <h2>{t["contacth"]}</h2>
    <p class="place">{t["place"]}</p>
    <ul class="contact">
      <li><span>{t["cl"][0]}</span><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li><span>{t["cl"][1]}</span><a href="{GH}">github.com/FelipeFeerreira</a></li>
      <li><span>{t["cl"][2]}</span><a href="https://felipefeerreira.github.io/">felipefeerreira.github.io</a></li>
    </ul>
    <div class="actions">
      <a class="btn primary big" href="{GH}/engine">{t["c1"]}</a>
      <a class="btn big" href="{GH}/engine/releases">{t["c2"]}</a>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <p>{t["footer"]}</p>
    <p><a href="../">{t["full"]}</a> <a href="{o[0]}" hreflang="{o[1]}">{t["otherlong"]}</a></p>
  </div>
</footer>

</body>
</html>
'''


for k, files in (("en", ("index.html", "en.html")), ("pt", ("pt.html",))):
    html = render(k)
    for f in files:
        open(os.path.join(G, f), "w", encoding="utf-8").write(html)
        print("ok", f)
