# -*- coding: utf-8 -*-
"""Gera as páginas da Canindé Expo Tattoo (formato idêntico ao da referência cabradapesteexpo.com.br).
Rodar da pasta expo/:  python tools/build.py"""
import os, io

V = '10'  # versão dos assets (cache)
IG = 'https://www.instagram.com/caninde_expotattoo2026/'
ZAP = 'https://wa.me/5585998346964'
I = {
 'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'zap': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.1.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'lock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'mais': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg>',
}
NAV = [('expositores.html', 'Expositores'), ('croqui.html', 'Croqui'), ('concurso.html', 'Concurso'), ('historia.html', 'História'), ('loja.html', 'Loja'), ('contato.html', 'Contato')]


def head(titulo, desc, pag):
    links = ''.join(f'<li><a href="{h}"{" class=on" if h == pag else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#07131b">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/og.jpg">
<link rel="icon" href="favicon-64.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&family=Cinzel:wght@700;900&family=Great+Vibes&family=Oswald:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={V}">
</head>
<body>
<div class="topo"><div class="wrap"><span><b>1º lote aberto</b> · Vaga individual <span data-preco="individual"></span> · Estande completo <span data-preco="completo"></span></span>
<span class="redes"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I['ig']}</a><a href="{ZAP}" target="_blank" rel="noopener" aria-label="WhatsApp">{I['zap']}</a></span></div></div>
<header class="nav"><div class="wrap">
<a class="marca" href="index.html" aria-label="Canindé Expo Tattoo, início"><img class="selo" src="img/selo.webp" alt="" width="52" height="52"><img class="lg" src="img/logo-expo-sm.webp" alt="Expo Tattoo Canindé" width="635" height="233"></a>
<ul>{links}<li class="m-cta"><a class="btn btn-ouro btn-bloco" href="croqui.html">Garantir meu estande</a></li></ul>
<a class="btn-portal" href="portal.html">{I['lock']}Portal</a>
<a class="btn btn-ouro cta" href="croqui.html">Garantir meu estande</a>
<button class="burger" aria-label="Abrir menu" aria-expanded="false"><span></span></button>
</div></header>
'''


def foot(scripts=''):
    return f'''<footer class="rodape"><div class="wrap grade">
<div><a class="marca" href="index.html"><img class="selo" src="img/selo.webp" alt="" width="52" height="52"><img class="lg" src="img/logo-expo-sm.webp" alt="Expo Tattoo Canindé" width="635" height="233"></a>
<p>8ª edição · 26 e 27 de junho de 2027<br>Jardineira Park Hotel · BR-020, Km 305, Jubaia · Canindé-CE</p>
<p>Realização: <a class="realiz" href="https://azeugral.github.io/ralado-tattoo/" target="_blank" rel="noopener">Ralado Tattoo Studio</a> · Av. Presidente Geisel, 1953 · Canindé-CE</p></div>
<div><h5>Navegação</h5><ul><li><a href="expositores.html">Expositores e croqui</a></li><li><a href="concurso.html">Concurso de tatuagem</a></li><li><a href="historia.html">História (desde 2017)</a></li><li><a href="loja.html">Loja oficial e ingressos</a></li><li><a href="contato.html">Contato e imprensa</a></li><li><a href="portal.html">Portal do Expositor</a></li></ul></div>
<div><h5>Fale com a gente</h5><ul><li><a href="{ZAP}" target="_blank" rel="noopener">{I['zap']}WhatsApp (85) 99834-6964</a></li><li><a href="{IG}" target="_blank" rel="noopener">{I['ig']}@caninde_expotattoo2026</a></li><li><a href="https://www.instagram.com/ralado_tattoo/" target="_blank" rel="noopener">{I['ig']}@ralado_tattoo</a></li><li><a href="https://azeugral.github.io/ralado-tattoo/" target="_blank" rel="noopener">{I['pin']}Ralado Tattoo Studio</a></li><li><a href="contato.html">{I['pin']}Como chegar</a></li></ul></div>
<div><h5>Legal</h5><ul><li><a href="contrato.html">Contrato do Expositor</a></li><li><a href="privacidade.html">Política de Privacidade</a></li><li><a href="termos.html">Termos de Uso</a></li><li><a href="#" onclick="localStorage.removeItem('cet8-cookie');location.reload();return false">Preferências de cookies</a></li></ul></div>
</div><div class="base"><div class="wrap"><span>© 2027 Canindé Expo Tattoo · 8ª edição</span><span>Feito na terra de São Francisco · Canindé, CE</span></div></div></footer>
<a class="zap" href="{ZAP}?text=Ol%C3%A1!%20Quero%20saber%20sobre%20a%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{I['zap']}</a>
<div class="cookie" role="dialog" aria-label="Cookies"><p>Este site guarda no seu navegador apenas o necessário para a reserva funcionar (o estande escolhido e o seu pedido). Não usamos rastreadores de anúncio. Saiba mais na <a href="privacidade.html">Política de Privacidade</a>.</p><div class="acoes"><button class="btn btn-linha btn-sm" data-ck="recusou">Recusar</button><button class="btn btn-ouro btn-sm" data-ck="aceitou">Aceitar</button></div></div>
<script src="js/dados.js?v={V}"></script><script src="js/site.js?v={V}"></script>{scripts}
</body></html>
'''


def faq(itens):
    return '<div class="faq">' + ''.join(f'<details><summary><span class="n">{i+1:02d}</span>{p}<span class="mais">{I["mais"]}</span></summary><div class="r">{r}</div></details>' for i, (p, r) in enumerate(itens)) + '</div>'


CAT_SAB = [('Melhor de Sábado', 'Tema livre. Trabalho iniciado e finalizado no dia.', 1), ('Série de Desenhos', 'Desenhos autorais, de 8 a 12 folhas, de um único artista.', 0), ('Old School', 'Cultura tradicional americana e europeia, paleta clássica.', 0), ('Fechamento', 'Braço, perna, costas ou peito. Só tatuagens cicatrizadas e nunca premiadas.', 0), ('Revelação', 'Artistas com no máximo 3 anos de experiência.', 0), ('Cultura Brasileira', 'Personalidades, folclore ou história do Brasil.', 0), ('Regional', 'Tema ligado à cultura religiosa da cidade: São Francisco.', 1), ('Aquarela', 'Manchas leves, respingos e fusão de cores.', 0), ('New School', 'Tema livre, com ou sem bold line.', 0), ('Fine Line', 'Predomínio de linhas finas (1RL a 7RL).', 0), ('Cover Up', 'Cobertura total de tatuagem antiga. Foto da anterior obrigatória.', 0)]
CAT_DOM = [('Melhor de Domingo', 'Tema livre. Trabalho iniciado e finalizado no dia.', 1), ('Neo Tradicional', 'Traços definidos, cores ilimitadas.', 0), ('Oriental', 'Japonês, chinês, tibetano ou indiano.', 0), ('Black Work', 'Só preto: hachura, ponto, traço simétrico.', 0), ('Pontilhismo', 'Desenho 100% feito em pontos.', 0), ('Tribal | Maori', 'Anatomia, aplicação do pigmento e simetria.', 0), ('Art Fusion', 'Fusão de estilos. Collab entre 2 artistas permitida.', 0), ('Preto e Cinza', 'Preto, cinza, sumi ou sombra tonalizada.', 0), ('Comics | Anime', 'Cultura pop: filmes, séries, mangás, jogos.', 0), ('Lettering', 'Caligrafia criada pelo artista, sem desenhos.', 0), ('Realismo', 'Reprodução fiel de imagens reais (exceto retrato).', 0), ('Colorido', 'Aplicação, harmonia e tonalidades de cores.', 0), ('Melhor do Evento', 'O grande prêmio da 8ª edição.', 1)]

PAGES = {}

# ---------------- HOME ----------------
dia_li = lambda L: ''.join(f'<li{" class=g" if g else ""}>{n}</li>' for n, _, g in L)
PAGES['index.html'] = head('Canindé Expo Tattoo 2027 · 8ª edição · 26 e 27 de junho', 'A expo de tatuagem da terra de São Francisco: 8ª edição em 26 e 27 de junho de 2027 no Jardineira Park Hotel, Canindé-CE. 30 estandes, 24 categorias julgadas ao vivo.', 'index.html') + f'''
<main>
<section class="papel raios hero grao"><div class="wrap">
<div>
<span class="pill-data"><i></i>26 e 27 de junho de 2027 · Canindé · CE</span>
<h1 class="h-hero">A expo de tatuagem da terra de <span class="ouro-txt">São Francisco</span> está de volta.</h1>
<p class="script">8ª edição, desde 2017.</p>
<p class="lead">Dois dias no Jardineira Park Hotel, em Canindé-CE: 30 estandes, concurso com 24 categorias julgadas ao vivo e troféus para 1º, 2º e 3º lugar.</p>
<div class="hero-acoes"><a class="btn btn-ouro" href="croqui.html">Escolher no croqui →</a>
<span class="caixa-preco"><small>Vaga individual</small><b data-preco="individual"></b></span>
<span class="caixa-preco"><small>Estande completo</small><b data-preco="completo"></b></span></div>
</div>
<div class="hero-cartaz rev"><span class="fita">1º lote aberto</span><div class="quadro"><img src="img/cartaz.webp" alt="Cartaz oficial da Expo Tattoo Canindé: São Francisco com a águia, o leão e o lobo" width="1160" height="1440" fetchpriority="high"><div class="placa"><b>26 E 27 DE JUNHO · 2027</b><span>JARDINEIRA PARK · CANINDÉ-CE</span></div></div></div>
</div></section>

<div class="faixa"><div class="wrap"><span><b>24</b> categorias ao vivo</span><span><b>2</b> dias de evento</span><span><b>30</b> estandes</span><span><b>8ª</b> edição</span><span><b>Jardineira Park</b> Hotel</span><span class="dup" aria-hidden="true"><b>24</b> categorias ao vivo</span><span class="dup" aria-hidden="true"><b>2</b> dias de evento</span><span class="dup" aria-hidden="true"><b>30</b> estandes</span><span class="dup" aria-hidden="true"><b>8ª</b> edição</span><span class="dup" aria-hidden="true"><b>Jardineira Park</b> Hotel</span></div></div>

<section class="noite sec"><div class="wrap">
<div class="conc-top"><div><span class="rot">Concurso oficial · premiação</span><h2 class="h2" style="margin-top:12px">Troféus em 24 categorias julgadas ao vivo</h2>
<p class="muted" style="max-width:560px;margin-top:12px">Cada trabalho é avaliado por profissionais experientes: técnica, criatividade, composição e originalidade. 1º, 2º e 3º lugar em cada categoria, mais os brindes dos patrocinadores.</p></div>
<div class="trofeus"><span class="trofeu um"><b>1º</b><small>Troféu</small></span><span class="trofeu"><b>2º</b><small>Troféu</small></span><span class="trofeu"><b>3º</b><small>Troféu</small></span></div></div>
<div class="dias">
<article class="dia rev"><header><h3>Sábado · 26/06</h3><small>11 categorias</small></header><ul>{dia_li(CAT_SAB)}</ul></article>
<article class="dia rev"><header><h3>Domingo · 27/06</h3><small>13 categorias</small></header><ul>{dia_li(CAT_DOM)}</ul></article>
<article class="dia destaque rev"><header><h3>Como funciona</h3><small>regras gerais</small></header><ul>
<li>Inscrições das <b>13h às 17h</b> de cada dia</li><li>Julgamento a partir das <b>19h</b> (tolerância até 20h)</li><li>Credencial e pulseira obrigatórias para concorrer</li><li>Um trabalho por categoria, e o mesmo trabalho não concorre em duas</li><li>Revelação, Melhor de Sábado e Melhor de Domingo premiam só o 1º lugar</li><li>Série de Desenhos premia 1º e 2º lugar</li><li class="g">Melhor do Evento: o grande troféu da edição</li></ul></article>
</div>
<p style="margin-top:30px"><a class="link-seta" href="concurso.html">Ver regulamento e categorias completas</a></p>
</div></section>

<section class="papel sec grao"><div class="wrap">
<div class="cab c"><span class="rot">Quem julga</span><h2 class="h2" style="margin-top:12px">O corpo de jurados</h2><p>Na 8ª edição, o primeiro nome confirmado é o de Felipe Freitas. Os próximos saem no Instagram da expo.</p></div>
<div class="jurados">
<div class="jurado rev"><figure><img src="img/jurados/felipe-freitas.webp" alt="Felipe Freitas, jurado da 8ª edição" loading="lazy" width="800" height="1000"></figure><h3>Felipe Freitas</h3><p>Japonês · Taubaté, SP</p><span class="ed">8ª edição</span></div>
<div class="jurado rev"><figure><img src="img/jurados/atila.webp" alt="Átila da Costa, jurado da 7ª edição" loading="lazy" width="800" height="800"></figure><h3>Átila da Costa</h3><p>Custom lettering · Fortaleza, CE</p><span class="ed">7ª edição</span></div>
<div class="jurado rev"><figure><img src="img/jurados/bruno-moraes.webp" alt="Bruno Moraes, jurado da 7ª edição" loading="lazy" width="800" height="800"></figure><h3>Bruno Moraes</h3><p>Realismo preto e cinza · Fortaleza, CE</p><span class="ed">7ª edição</span></div>
<div class="jurado rev"><figure><img src="img/jurados/carlos-maciel.webp" alt="Carlos Maciel, jurado da 7ª edição" loading="lazy" width="800" height="800"></figure><h3>Carlos Maciel</h3><p>Maori, preto e cinza, oriental · Teresina, PI</p><span class="ed">7ª edição</span></div>
</div></div></section>

<section class="papel raios sec grao" style="border-top:2px solid #2a1d0a"><div class="wrap">
<div class="cab"><span class="rot">1º lote</span><h2 class="h2" style="margin-top:12px">Escolha como você quer tatuar em Canindé</h2><p>O estande tem 3 × 2 m e foi pensado para 2 tatuadores trabalharem com conforto nos dois dias. Você fica com ele inteiro ou com uma das vagas.</p></div>
<div class="planos">
<article class="plano rev"><span class="rot">Vaga individual · tatuador solo</span><div class="valor" data-preco="individual"></div>
<p class="cond">Pix <span data-preco="individual" data-fmt="pix"></span> · ou 3x <span data-preco="individual" data-fmt="parc"></span> sem juros · ou até 5x no cartão</p>
<ul><li>1 credencial oficial de tatuador</li><li>Metade do estande 3 × 2 m, dividido com outro artista</li><li>Bancada e ponto de energia compartilhados</li><li>Inscrição no concurso liberada</li></ul>
<a class="btn btn-ouro btn-bloco" href="croqui.html">Escolher minha vaga</a></article>
<article class="plano escuro rev"><span class="rot">Estande completo · 3 × 2 m</span><div class="valor" data-preco="completo"></div>
<p class="cond">Pix <span data-preco="completo" data-fmt="pix"></span> · ou 3x <span data-preco="completo" data-fmt="parc"></span> sem juros · ou até 5x no cartão</p>
<ul><li>2 credenciais oficiais de tatuador</li><li>O estande inteiro para você ou seu estúdio</li><li>Bancada e ponto de energia</li><li>Você escolhe a posição na planta</li></ul>
<a class="btn btn-papel btn-bloco" href="croqui.html">Escolher meu estande</a></article>
</div></div></section>

<section class="papel sec grao" style="border-top:2px solid #2a1d0a"><div class="wrap">
<div class="cab"><span class="rot">Manifesto</span><h2 class="h2" style="margin-top:12px">Mais que tinta, um legado</h2><p class="script" style="margin-top:6px">Quem viveu, sabe.</p></div>
<div class="mv">
<article class="rev"><span class="rot">Nossa missão</span><h3>Fazer de Canindé um ponto de encontro da tatuagem do Ceará</h3><p>Reunir artistas do interior e da capital, de outros estados e de fora, numa experiência organizada, com estrutura de qualidade e respeito a quem tatua e a quem visita.</p></article>
<article class="escuro rev"><span class="rot">Desde 2017</span><h3>Oito edições escritas na pele</h3><p>A expo nasceu no estúdio do Ralado, passou pelo Jardineira Park e chega à 8ª edição adiada por escolha: melhor fazer no momento certo do que abrir mão do padrão.</p></article>
</div>
<h3 class="h3" style="margin-bottom:18px">Por que participar</h3>
<div class="pilares">
<article class="pilar rev"><header><span class="n">01</span><small>Premiação</small></header><h4>Troféu de verdade</h4><p>Troféus esculpidos para 1º, 2º e 3º lugar, mais os brindes dos patrocinadores.</p></article>
<article class="pilar rev"><header><span class="n">02</span><small>Networking</small></header><h4>Gente da tatuagem</h4><p>Conexões com outros tatuadores, marcas e parceiros. Troca de experiência e porta aberta para novos trabalhos.</p></article>
<article class="pilar rev"><header><span class="n">03</span><small>Visibilidade</small></header><h4>Seu trabalho na vitrine</h4><p>Mostrar o que você faz para novos clientes, outros artistas e grandes marcas do mercado.</p></article>
<article class="pilar rev"><header><span class="n">04</span><small>Experiência</small></header><h4>Imersão de dois dias</h4><p>Competição, troca de conhecimento, lançamentos e contato com grandes profissionais do setor.</p></article>
<article class="pilar rev"><header><span class="n">05</span><small>Hospedagem</small></header><h4>O evento dentro do hotel</h4><p>Jardineira Park Hotel: suítes, chalés, parque aquático e restaurante no mesmo lugar do evento.</p></article>
<article class="pilar rev"><header><span class="n">06</span><small>Regional</small></header><h4>A terra de São Francisco</h4><p>Canindé tem uma das maiores festas de São Francisco do país, e a fé da cidade tem categoria própria no concurso.</p></article>
</div>
<a class="btn btn-ouro" href="croqui.html">Garantir meu estande na Canindé →</a>
</div></section>

<section class="noite sec viveu"><div class="wrap">
<div><span class="rot">Desde 2017</span><h2 class="h2" style="margin:12px 0 16px">Quem viveu, lembra.</h2><p class="muted">A primeira em 2017. Depois o Jardineira Park, o concurso Diva Tattoo CE em 2023 e a 7ª edição em julho de 2025, com entrada solidária. Em 2027, a 8ª.</p><p style="margin-top:22px"><a class="link-seta" href="historia.html">Conhecer a história</a></p></div>
<div class="polas"><figure class="pola rev"><img src="img/historia/2023-premiados.webp" alt="Premiados da edição de 2023 no palco" loading="lazy"><figcaption>2023</figcaption></figure><figure class="pola rev"><img src="img/historia/2024-painel.webp" alt="Painel da edição de 2024" loading="lazy"><figcaption>2024</figcaption></figure><figure class="pola rev"><img src="img/historia/2025-trofeu-1.webp" alt="Troféu de 1º lugar em Realismo, 2025" loading="lazy"><figcaption>2025</figcaption></figure></div>
</div></section>

<section class="papel raios sec final grao"><div class="wrap">
<div class="cartaz-largo rev"><img src="img/mapa-oficial.webp" alt="Mapa oficial do evento com os estandes numerados" loading="lazy" width="1200" height="1500"></div>
<h2 class="h2">Seu estande na Canindé começa no croqui.</h2>
<div class="acoes"><a class="btn btn-ouro" href="croqui.html">Escolher no croqui</a><a class="btn btn-linha" href="{IG}" target="_blank" rel="noopener">Seguir @caninde_expotattoo2026</a></div>
</div></section>
</main>
''' + foot()

# ---------------- CROQUI (componente) ----------------
def croqui_bloco(primeiro=True):
    return f'''<div class="painel filtros"><div class="chips" id="chips"></div><input class="busca" id="busca" placeholder="Buscar estande nº…" inputmode="numeric" aria-label="Buscar estande"><div class="modo"><button class="on" data-m="planta">Planta</button><button data-m="grade">Grade</button></div></div>
<div class="croqui" id="croqui">
<div class="painel mapa-box"><div class="topo-mapa"><span class="rot"><i></i>Jardineira Park · {30} estandes <span class="muted" style="letter-spacing:0;text-transform:none">| 3 × 2 m cada</span></span><div class="zoom"><button data-z="0">Ver planta toda</button><button data-z="-">−</button><span class="z">100%</span><button data-z="+">+</button></div></div>
<p class="dica">Toque em qualquer estande para ver os detalhes e reservar.</p>
<div class="mapa-scroll"></div><div class="grade-std" id="grade" style="display:none"></div></div>
<aside class="lado"><div class="painel" id="detalhe"><div class="det-vazio"><h3>SELECIONE UM ESTANDE</h3><p>Toque em qualquer estande do mapa ou escolha um número na grade para ver o setor, a medida e reservar no 1º lote.</p>{'<button class="btn btn-linha btn-sm" style="color:#efe6cf" id="primeiro">Ver primeiro estande disponível</button>' if primeiro else ''}</div></div>
<div class="painel legenda" id="legenda"></div></aside>
</div>'''

FAQ_EXP = [
 ('Qual o tamanho e a estrutura de cada estande?', 'Cada estande tem 3 × 2 m e foi planejado para 2 tatuadores trabalharem com conforto durante os dois dias. A montagem final (bancada, ponto de energia e identificação) é passada no manual do expositor depois da reserva.'),
 ('Quantas credenciais vêm com o estande?', 'O estande completo dá 2 credenciais oficiais de tatuador. A vaga individual dá 1 credencial. A credencial e a pulseira são obrigatórias para concorrer no concurso.'),
 ('Posso dividir o estande com outro tatuador?', 'Sim. É exatamente a vaga individual: você compra a Vaga 1 ou a Vaga 2 de um estande e o mapa mostra quando ainda sobra uma vaga.'),
 ('Como funciona o pagamento?', 'Três jeitos: Pix à vista com 5% de desconto; entrada no Pix + 2 parcelas (30 e 60 dias) sem juros; ou cartão em até 5x sem juros pelo link seguro do Mercado Pago, enviado no WhatsApp.'),
 ('Por quanto tempo o estande fica reservado?', 'Ao gerar o Pix, o espaço fica travado no croqui por 24 horas. No cartão, a pré-reserva vale 48 horas enquanto a organização envia o link.'),
 ('Preciso mandar comprovante do Pix?', 'Não. A confirmação do banco é automática e o estande passa para vendido no mapa assim que o crédito cai.'),
 ('O evento mudou de data?', 'Sim. A 8ª edição foi transferida para 26 e 27 de junho de 2027. Quem já tinha confirmado presença continua confirmado.'),
 ('Onde fica e onde me hospedo?', 'No Jardineira Park Hotel, BR-020, Km 305, Jubaia, Canindé-CE. O próprio hotel tem suítes, chalés, parque aquático e restaurante.'),
]

PAGES['croqui.html'] = head('Croqui oficial dos 30 estandes · Canindé Expo Tattoo 2027', 'Escolha seu estande na planta do Jardineira Park e reserve no 1º lote da 8ª Canindé Expo Tattoo.', 'croqui.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Jardineira Park Hotel · Canindé-CE</span>
<h1>Croqui oficial dos <em>30 estandes</em></h1>
<p>Explore a planta do salão, toque no estande para ver o setor e a medida e avance para a reserva no 1º lote (estande completo <span data-preco="completo"></span> ou vaga individual <span data-preco="individual"></span>). Estandes sujeitos à disponibilidade no croqui.</p>
<div class="acoes"><a class="btn btn-ouro" href="#mapa">Escolher estande no croqui</a><a class="btn btn-linha" href="#faq">Ver condições do 1º lote</a></div></div></section>
<section class="wrap" id="mapa" style="scroll-margin-top:100px">{croqui_bloco()}</section>
<section class="wrap" style="padding-top:40px"><div class="painel"><h3 class="h3 ouro-txt" style="margin-bottom:18px">Estrutura e medidas do salão</h3><div class="estrutura">
<article><h4>30 estandes de 3 × 2 m</h4><p>Módulos pensados para 2 tatuadores. Configuração final de montagem, energia e identificação no manual do expositor.</p></article>
<article><h4>Corredores livres</h4><p>Corredor principal junto à entrada, corredor central entre as alas e corredor do fundo, para o público circular por todos os estandes.</p></article>
<article><h4>Evento dentro do hotel</h4><p>Jardineira Park Hotel: suítes, chalés, parque aquático e restaurante no mesmo endereço do evento.</p></article></div></div></section>
<section class="wrap tour" style="padding-top:40px"><div class="painel">
<div style="display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:flex-end"><div><span class="chip" style="display:inline-block;border:1px solid rgba(212,164,65,.5);border-radius:999px;padding:4px 12px;font-family:var(--f-cond);font-size:12px;letter-spacing:.1em;color:var(--ouro)">TOUR VISUAL</span><h2 class="h3" style="font-size:26px;margin-top:12px;color:#f3ead2">Conheça o Jardineira Park por dentro</h2><p class="muted" style="font-size:14px;max-width:460px;margin-top:6px">O lugar da 8ª edição, do alto até o palco do concurso.</p></div>
<div class="abas" id="abas"><button class="on" data-t="0">01. Mapa oficial</button><button data-t="1">02. Hotel visto do alto</button><button data-t="2">03. Palco e premiação</button><button data-t="3">04. Troféus</button></div></div>
<div class="corpo"><figure><img id="tour-img" src="img/mapa-oficial.webp" alt="" loading="lazy"><figcaption id="tour-cap">Mapa do evento</figcaption></figure>
<div><span class="rot" id="tour-rot">Planta oficial</span><h3 id="tour-h">Os 30 estandes numerados</h3><p class="muted" id="tour-p">A mesma planta publicada pela organização: estandes de 01 a 31 e o 1B, com a entrada pela lateral.</p><ul class="esp" id="tour-l"></ul></div></div>
</div></section>
<section class="wrap" id="faq" style="padding:56px 24px 96px;scroll-margin-top:100px"><div class="painel" style="padding:34px"><span class="rot">Tire suas dúvidas</span><h2 class="h3" style="font-size:26px;margin:10px 0 6px;color:#f3ead2">Perguntas frequentes do expositor</h2><p class="muted" style="font-size:14px;margin-bottom:18px">Estande, credenciais, pagamento e o novo calendário.</p>{faq(FAQ_EXP)}</div></section>
</main>
<script>
(function(){{const T=[
{{i:'img/mapa-oficial.webp',c:'Mapa do evento',r:'Planta oficial',h:'Os 30 estandes numerados',p:'A mesma planta publicada pela organização: estandes de 01 a 31 e o 1B, com a entrada pela lateral.',l:['Estandes de 3 × 2 m','2 tatuadores por estande','Entrada lateral com acesso direto']}},
{{i:'img/historia/jardineira-aerea.webp',c:'Jardineira Park Hotel',r:'O lugar',h:'Hotel visto do alto',p:'O Jardineira Park fica na BR-020, Km 305, Jubaia, em Canindé. Parceiro oficial da 8ª edição.',l:['Suítes e chalés','Parque aquático','Restaurante no local']}},
{{i:'img/historia/2023-premiados.webp',c:'Premiação 2023',r:'Palco',h:'Palco e premiação',p:'O julgamento começa às 19h e os premiados sobem ao palco com os troféus da edição.',l:['Julgamento ao vivo','1º, 2º e 3º lugar','Melhor do Evento']}},
{{i:'img/historia/trofeu-sf.webp',c:'Troféu',r:'Premiação',h:'Os troféus da Canindé',p:'Esculturas com a imagem de São Francisco e os animais que viraram símbolo da expo.',l:['Troféus esculpidos','Brindes dos patrocinadores','24 categorias']}}];
const b=document.querySelectorAll('#abas button');b.forEach(x=>x.addEventListener('click',()=>{{const t=T[+x.dataset.t];b.forEach(y=>y.classList.toggle('on',y===x));document.getElementById('tour-img').src=t.i;document.getElementById('tour-cap').textContent=t.c;document.getElementById('tour-rot').textContent=t.r;document.getElementById('tour-h').textContent=t.h;document.getElementById('tour-p').textContent=t.p;document.getElementById('tour-l').innerHTML=t.l.map(s=>'<li>'+s+'</li>').join('')}}));b[0].click()}})();
</script>
''' + foot(f'<script src="js/croqui.js?v={V}"></script>')

# ---------------- EXPOSITORES ----------------
ART = [('carlos-amorim', 'Carlos Amorim', 'Mombaça, CE'), ('marciano', '@marcianotatuagem', 'Acopiara, CE'), ('alliens', '@alliens_tattoo_studio', 'Acopiara, CE'), ('rafhael', '@rafhael_tattoo', 'Fortaleza, CE'), ('guerrero', '@tattoo_guerrero_shop', 'Santa Quitéria, CE'), ('tite-macedo', '@titemacedo', 'Fortaleza, CE'), ('naldinho', '@naldinho__tattoo', 'Quixadá, CE'), ('flavio-jonh', '@flaviojonh', 'Parnaíba, PI')]
PAGES['expositores.html'] = head('Expositores · escolha seu lugar no croqui · Canindé Expo Tattoo 2027', 'Toque no estande, escolha vaga individual ou estande completo e pague no Pix. 8ª Canindé Expo Tattoo.', 'expositores.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><h1>Escolha seu lugar <em>no croqui</em></h1>
<p>Toque num estande livre, escolha a <b>vaga individual</b> (<span data-preco="individual"></span>) ou o <b>estande completo</b> (<span data-preco="completo"></span>) e finalize em poucos minutos.</p>
<div class="passos"><span class="passo"><b>1</b>Toque no estande livre</span><span class="passo"><b>2</b>Escolha vaga ou estande</span><span class="passo"><b>3</b>Pague com Pix (5% off) ou cartão</span></div></div></section>
<section class="wrap">{croqui_bloco()}</section>
<section class="wrap" style="padding-top:28px"><div class="aviso-zap"><div><b>Dúvida sobre estande, localização ou pagamento?</b><p>Fale direto com a organização no WhatsApp.</p></div><a class="btn-verde" href="{ZAP}?text=Ol%C3%A1!%20Tenho%20uma%20d%C3%BAvida%20sobre%20os%20estandes%20da%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener">{I['zap'].replace('<svg', '<svg width=18 height=18')}Atendimento comercial</a></div></section>
<section class="wrap" style="padding-top:64px"><div class="cab"><span class="rot">8ª edição</span><h2 class="h2" style="margin-top:10px;color:#f3ead2">Artistas confirmados</h2><p class="muted">Anunciados pela organização no Instagram. A lista cresce até junho.</p></div>
<div class="artistas">{''.join(f'<div class="artista rev"><figure><img src="img/artistas/{f}.webp" alt="Cartaz de artista confirmado: {n}" loading="lazy" width="720" height="900"></figure><b>{n}</b><small>{c}</small></div>' for f, n, c in ART)}</div></section>
<section class="wrap" style="padding:64px 24px 96px"><div class="painel" style="padding:34px"><span class="rot">Informações para o expositor</span><h2 class="h3" style="font-size:26px;margin:10px 0 18px;color:#f3ead2">Lotes, passo a passo e garantias</h2>{faq([
 ('Tabela do 1º lote', 'Vaga individual: <b data-preco="individual"></b>. Estande completo: <b data-preco="completo"></b>. No Pix à vista, 5% de desconto. Os próximos lotes sobem de valor.'),
 ('Passo a passo da reserva e garantia contratual', 'Você escolhe o estande no croqui, preenche os dados do expositor titular e aceita o Contrato do Expositor. No Pix, o espaço fica travado por 24h até a confirmação do banco; depois disso, ele aparece como vendido no mapa e o comprovante vai para o seu e-mail.'),
 ('Estrutura do estande e credenciamento', 'Estande de 3 × 2 m, com bancada e ponto de energia. O credenciamento é feito no evento com documento e pulseira.'),
 ('Perguntas frequentes', 'Veja todas na página do <a class="link-seta" href="croqui.html#faq">croqui</a>.'),
])}</div></section>
</main>
''' + foot(f'<script src="js/croqui.js?v={V}"></script>')

# ---------------- CONCURSO ----------------
def catlist(L): return ''.join(f'<div class="cat{" g" if g else ""}"><b>{n}</b><p>{d}</p></div>' for n, d, g in L)
PAGES['concurso.html'] = head('Concurso de tatuagem · 24 categorias · Canindé Expo Tattoo 2027', 'Regulamento, categorias por dia, critérios e troféus do concurso da 8ª Canindé Expo Tattoo.', 'concurso.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Concurso oficial · 26 e 27 de junho</span><h1>Troféus em <em>24 categorias</em></h1>
<p>Concurso técnico julgado ao vivo no evento. Só concorre quem tem credencial e pulseira de tatuador: garanta a sua com o estande ou a vaga.</p>
<div class="acoes"><a class="btn btn-ouro" href="croqui.html">Garantir estande para competir</a><a class="btn btn-linha" href="#categorias">Ver categorias</a></div></div></section>
<section class="wrap"><div class="painel painel-ouro" style="padding:30px"><span class="rot">Premiação oficial</span><h2 class="h3" style="font-size:26px;margin:10px 0 6px;color:#f3ead2">O troféu é a peça da edição</h2><p class="muted" style="margin-bottom:22px">1º, 2º e 3º lugar em cada categoria, mais os brindes dos patrocinadores. Revelação, Melhor de Sábado, Melhor de Domingo e Melhor do Evento premiam só o 1º lugar.</p>
<div class="premio-grade"><div class="premio rev"><img src="img/historia/2025-trofeu-1.webp" alt="Troféu de 1º lugar" loading="lazy"><div><b>1º lugar</b><small>Troféu dourado · Realismo, 2025</small></div></div><div class="premio rev"><img src="img/historia/2025-trofeu-2.webp" alt="Troféu de 2º lugar" loading="lazy"><div><b>2º lugar</b><small>Troféu prateado · Realismo, 2025</small></div></div><div class="premio rev"><img src="img/historia/2025-trofeu-3.webp" alt="Troféu de 3º lugar" loading="lazy"><div><b>3º lugar</b><small>Troféu bronze · Realismo, 2025</small></div></div></div></div></section>
<section class="wrap" id="categorias" style="padding-top:56px;scroll-margin-top:100px"><div class="cab"><span class="rot">24 categorias técnicas</span><h2 class="h2" style="margin-top:10px;color:#f3ead2">Categorias e dias de julgamento</h2><p class="muted">Inscrições das 13h às 17h. Julgamento a partir das 19h, com tolerância até as 20h.</p></div>
<div class="cat-grade"><div class="painel cat-dia"><span class="rot">Sábado · 26/06/2027</span><h3>11 categorias</h3>{catlist(CAT_SAB)}</div><div class="painel cat-dia"><span class="rot">Domingo · 27/06/2027</span><h3>13 categorias</h3>{catlist(CAT_DOM)}</div></div></section>
<section class="wrap" style="padding-top:56px"><div class="painel" style="padding:30px"><span class="rot">Regras do julgamento</span><h2 class="h3" style="font-size:26px;margin:10px 0 20px;color:#f3ead2">Critérios oficiais e transparência</h2>
<div class="criterios"><article><small>Critério A</small><h4>Técnica</h4><p>Traço, sombra, aplicação de cor e acabamento.</p></article><article><small>Critério B</small><h4>Criatividade</h4><p>Ideia, autoria e solução do tema.</p></article><article><small>Critério C</small><h4>Composição</h4><p>Encaixe no corpo, leitura e equilíbrio.</p></article><article><small>Critério D</small><h4>Originalidade</h4><p>O que o trabalho traz de próprio.</p></article></div>
<h3 class="h3" style="margin:30px 0 8px;color:#f3ead2">Regras gerais</h3><ul class="regras"><li>Para concorrer, credencial e pulseira são obrigatórias e são apresentadas na hora da inscrição.</li><li>Inscrições das 13h às 17h de cada dia.</li><li>O julgamento começa às 19h, com tolerância até as 20h.</li><li>Premiação de 1º, 2º e 3º lugar em todas as categorias, exceto Revelação, Melhor de Sábado e Melhor de Domingo (só 1º lugar).</li><li>Em Melhor de Sábado e Melhor de Domingo, o trabalho é iniciado e finalizado no dia da categoria.</li><li>O artista não concorre na mesma categoria com mais de um trabalho.</li><li>Série de Desenhos premia 1º e 2º lugar.</li><li>O mesmo trabalho não concorre em mais de uma categoria.</li></ul></div></section>
<section class="wrap" style="padding:40px 24px 96px"><div class="regra-mae"><b>Regra de ouro do concurso</b><p class="muted" style="margin-top:6px">Concorre quem é expositor credenciado. A vaga individual já libera a sua inscrição.</p><a class="btn btn-ouro btn-sm" style="margin-top:14px" href="croqui.html">Garantir minha vaga</a></div></section>
</main>
''' + foot()

# ---------------- HISTÓRIA ----------------
PAGES['historia.html'] = head('História da Canindé Expo Tattoo · desde 2017', 'Da primeira edição em 2017 à 8ª, em junho de 2027: a história da expo de tatuagem de Canindé.', 'historia.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Tradição e respeito à tatuagem</span><h1>A história da <em>Canindé Expo Tattoo</em></h1><p>Feita para celebrar a tatuagem no interior do Ceará, na terra de São Francisco. Cada edição deixou uma marca, e a 8ª vem para fazer ainda melhor.</p></div></section>
<section class="wrap" style="padding-bottom:96px"><div class="linha">
<article class="painel marco rev"><div><span class="data">2017</span><h3>Onde tudo começou</h3><p>A primeira Canindé Expo Tattoo sai do estúdio do Ralado e reúne tatuadores da cidade e da região. Daí em diante, a expo passa a ser o encontro anual da tatuagem em Canindé.</p></div><figure><img src="img/historia/bandeira.webp" alt="Bandeira da Expo Tattoo Canindé hasteada" loading="lazy"></figure></article>
<article class="painel marco rev"><div><span class="data">Novembro de 2023</span><h3>Diva Tattoo CE e o palco cheio</h3><p>Na edição de 2023, o concurso Diva Tattoo CE coroou suas rainhas e os premiados lotaram o palco com os troféus.</p></div><figure><img src="img/historia/2023-premiados.webp" alt="Premiados da edição de 2023" loading="lazy"></figure></article>
<div class="fotos"><img src="img/historia/2023-diva.webp" alt="Concurso Diva Tattoo CE, 2023" loading="lazy"><img src="img/historia/2023-palco.webp" alt="Palco da edição de 2023" loading="lazy"><img src="img/historia/2023-trofeus-mesa.webp" alt="Troféus na mesa, 2023" loading="lazy"><img src="img/historia/2023-painel.webp" alt="Painel da expo, 2023" loading="lazy"></div>
<article class="painel marco rev"><div><span class="data">19 e 20 de outubro de 2024</span><h3>Jardineira Park</h3><p>A expo se firma no Jardineira Park, na BR-020, com artistas de Fortaleza, do interior e de outros estados. Trabalhos de quase 20 horas e troféus com São Francisco.</p></div><figure><img src="img/historia/2024-painel.webp" alt="Painel da edição de 2024" loading="lazy"></figure></article>
<div class="fotos"><img src="img/historia/2024-tattoo.webp" alt="Tatuagem feita na edição de 2024" loading="lazy"><img src="img/historia/2024-trabalho.webp" alt="Tatuador trabalhando em 2024" loading="lazy"><img src="img/historia/2024-trofeu.webp" alt="Troféu da edição de 2024" loading="lazy"><img src="img/historia/trofeu-bronze.webp" alt="Troféu em bronze com São Francisco" loading="lazy"></div>
<article class="painel marco rev"><div><span class="data">19 e 20 de julho de 2025</span><h3>7ª edição, com entrada solidária</h3><p>A 7ª convenção teve entrada solidária (ingresso + 1 kg de alimento) e jurados como Átila da Costa, Bruno Moraes e Carlos Maciel.</p></div><figure><img src="img/historia/trofeu-sf.webp" alt="Troféu com São Francisco" loading="lazy"></figure></article>
<article class="painel painel-ouro marco rev"><div><span class="data">26 e 27 de junho de 2027</span><h3>8ª edição</h3><p>Planejada para novembro de 2026, a 8ª edição foi transferida para junho de 2027 por escolha da organização: o momento certo para entregar a estrutura que os artistas merecem. Quem já confirmou continua confirmado.</p><div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:20px"><a class="btn btn-ouro" href="croqui.html">Escolher estande no croqui</a><a class="btn btn-linha" style="color:#efe6cf" href="concurso.html">Ver o concurso</a></div></div><figure><img src="img/cartaz.webp" alt="Cartaz oficial da 8ª edição" loading="lazy" style="aspect-ratio:4/5;object-position:top"></figure></article>
</div></section>
</main>
''' + foot()

# ---------------- LOJA ----------------
PROD = [
 ('inscricao', 'Inscrição no concurso', 'Por categoria', 'img/historia/2025-trofeu-1.webp', 'Inscreva um trabalho em uma das 24 categorias. Credencial de tatuador obrigatória no dia.', 5000),
 ('ingresso-1', 'Ingresso · 1 dia', 'Sábado ou domingo', 'img/historia/2023-palco.webp', 'Entrada para um dia de evento no Jardineira Park.', 2000),
 ('ingresso-2', 'Passaporte · 2 dias', 'Sábado + domingo', 'img/cartaz.webp', 'Entrada para os dois dias, com acesso ao concurso e à premiação.', 3500),
]
PAGES['loja.html'] = head('Loja oficial · ingressos e inscrições · Canindé Expo Tattoo 2027', 'Ingressos e inscrições no concurso da 8ª Canindé Expo Tattoo, com pagamento no Pix.', 'loja.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Loja oficial · pagamento no Pix</span><h1>Canindé Expo Tattoo <em>2027</em></h1><p>Ingressos, passaporte dos dois dias e inscrição no concurso. Compra rápida, com Pix e confirmação automática.</p></div></section>
<section class="wrap" style="padding-bottom:96px"><div class="produtos">{''.join(f"""<article class="prod rev"><figure><img src="{img}" alt="{n}" loading="lazy"><span class="etq">{t}</span></figure><div class="corpo"><h3>{n}</h3><p>{d}</p><div class="pr"><small>Pix</small><b>{'R$ ' + f'{v/100:.2f}'.replace('.', ',')}</b></div><a class="btn btn-ouro btn-bloco" href="loja-checkout.html?sku={s}">Garantir o meu →</a></div></article>""" for s, n, t, img, d, v in PROD)}</div></section>
</main>
''' + foot()

PAGES['loja-checkout.html'] = head('Finalizar compra · Loja Canindé Expo Tattoo', 'Finalize a compra na loja oficial.', 'loja.html') + f'''
<main class="noite">
<section class="pg-cab" style="padding-bottom:28px"><div class="wrap"><a class="link-seta" href="loja.html">← Voltar para a loja</a></div></section>
<section class="wrap lj"><div><div class="foto"><img id="lj-img" src="" alt=""></div><span class="rot" style="display:block;margin-top:18px" id="lj-tag"></span><h2 class="h3" style="font-size:26px;margin:6px 0;color:#f3ead2" id="lj-nome"></h2><p class="muted" id="lj-desc"></p></div>
<div class="painel" id="lj-box" style="padding:30px"><form id="lj-form" novalidate><span class="etapa">Dados do comprador</span><h2 style="font-size:24px;color:#f3ead2;margin:8px 0 18px">Quem vai usar?</h2>
<div class="campos"><div class="campo cheio"><label class="lbl">Nome completo <em>*</em></label><input name="nome" autocomplete="name"><div class="msg"></div></div>
<div class="campo"><label class="lbl">CPF <em>*</em></label><input name="doc" inputmode="numeric" placeholder="000.000.000-00"><div class="msg"></div></div>
<div class="campo"><label class="lbl">WhatsApp <em>*</em></label><input name="tel" inputmode="tel" placeholder="(85) 99999-9999"><div class="msg"></div></div>
<div class="campo cheio"><label class="lbl">E-mail <em>*</em></label><input name="email" type="email" placeholder="voce@email.com"><div class="msg"></div></div>
<div class="campo cheio" id="lj-cat" style="display:none"><label class="lbl">Categoria <em>*</em></label><select name="cat"></select></div></div>
<div class="sep"></div><div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><span class="lbl" style="margin:0">Quantidade</span><div class="qtd"><button type="button" data-q="-1">−</button><span id="lj-q">1</span><button type="button" data-q="1">+</button></div></div>
<div class="contas"><div class="ln"><span>Total no Pix:</span><b id="lj-tot"></b></div></div>
<button class="btn-ck" id="lj-btn">Gerar Pix →</button></form></div></section>
</main>
<script>
document.addEventListener('DOMContentLoaded',function(){{const P={{{','.join(f"'{s}':{{n:'{n}',t:'{t}',img:'{img}',d:'{d}',v:{v}}}" for s, n, t, img, d, v in PROD)}}};
const CATS={[n for n, _, _ in CAT_SAB + CAT_DOM]!r};
const s=new URLSearchParams(location.search).get('sku');const p=P[s]||P['ingresso-2'];let q=1;const $=x=>document.querySelector(x);
$('#lj-img').src=p.img;$('#lj-img').alt=p.n;$('#lj-tag').textContent=p.t;$('#lj-nome').textContent=p.n;$('#lj-desc').textContent=p.d;
if(s==='inscricao'){{$('#lj-cat').style.display='';$('[name=cat]').innerHTML=CATS.map(c=>'<option>'+c+'</option>').join('')}}
const at=()=>{{$('#lj-q').textContent=q;$('#lj-tot').textContent=brl(p.v*q);$('#lj-btn').textContent='Gerar Pix de '+brl(p.v*q)+' →'}};at();
document.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{{q=Math.max(1,Math.min(10,q+ +b.dataset.q));at()}}));
const F=$('#lj-form');F.doc.addEventListener('input',()=>{{let v=F.doc.value.replace(/\\D/g,'').slice(0,11);F.doc.value=v.replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d{{1,2}})$/,'$1-$2')}});
F.tel.addEventListener('input',()=>{{let v=F.tel.value.replace(/\\D/g,'').slice(0,11);F.tel.value=v.length>10?v.replace(/^(\\d{{2}})(\\d{{5}})(\\d{{0,4}}).*/,'($1) $2-$3'):v.replace(/^(\\d{{2}})(\\d{{4}})(\\d{{0,4}}).*/,'($1) $2-$3').replace(/-$/,'')}});
F.addEventListener('submit',e=>{{e.preventDefault();let ok=true;['nome','doc','tel','email'].forEach(n=>{{const c=F[n].closest('.campo');let m='';const v=F[n].value.trim();if(!v)m='Campo obrigatório.';else if(n==='email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v))m='E-mail inválido.';else if(n==='doc'&&v.replace(/\\D/g,'').length!==11)m='CPF com 11 dígitos.';c.classList.toggle('erro',!!m);c.querySelector('.msg').textContent=m;if(m)ok=false}});if(!ok)return;
const cod='LJ8-'+Math.random().toString(36).slice(2,7).toUpperCase();const v=p.v*q;const pay=Pix.payload({{chave:'pix-demonstracao@exemplo.com',nome:'CANINDE EXPO TATTOO',cidade:'CANINDE',valor:v,txid:cod.replace('-','')}});
$('#lj-box').innerHTML='<span class="prazo"><i></i>Pague em até 30 minutos</span><h2 style="margin-top:14px;font-size:24px;color:#f3ead2">'+q+'× '+p.n+'</h2><p class="sub">Pedido <b>'+cod+'</b></p><div class="pix-box"><div class="qr" id="qr"></div><div><div class="val">'+brl(v)+'</div><textarea readonly>'+pay+'</textarea><button class="btn btn-ouro btn-sm" id="cp" type="button">Copiar código Pix</button></div></div><div class="radar"><span class="pulso"></span><div><b>Confirmação automática</b><p>O ingresso chega no seu WhatsApp e e-mail assim que o Pix cair.</p></div></div><div class="demo"><b>Prévia:</b> Pix de demonstração, nenhum banco aceita a chave.</div>';
Pix.qr(document.getElementById('qr'),pay);document.getElementById('cp').onclick=()=>{{navigator.clipboard&&navigator.clipboard.writeText(pay);document.getElementById('cp').textContent='Copiado ✓'}}}});}});
</script>
''' + foot(f'<script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"></script><script src="js/pix.js?v={V}"></script>')

# ---------------- CONTATO ----------------
PAGES['contato.html'] = head('Contato · Canindé Expo Tattoo 2027', 'Fale com a organização da Canindé Expo Tattoo: estandes, parcerias e imprensa.', 'contato.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Canal oficial</span><h1>Fale com a <em>organização</em></h1><p>Estandes, parcerias, imprensa ou dúvida de credenciamento: a resposta sai pelo WhatsApp oficial.</p></div></section>
<section class="wrap contato-grade">
<div class="painel"><span class="rot">Expositores e vendas</span><h3>WhatsApp oficial</h3><p>Reserva de estande, link do cartão, lotes e credenciamento.</p><a class="btn-verde" href="{ZAP}?text=Ol%C3%A1!%20Quero%20falar%20sobre%20estande%20na%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener">{I['zap'].replace('<svg', '<svg width=18 height=18')}(85) 99834-6964</a></div>
<div class="painel"><span class="rot">Parcerias e imprensa</span><h3>Instagram da expo</h3><p>Marcas, patrocínio, cobertura e novidades da 8ª edição.</p><a class="btn btn-ouro btn-sm" href="{IG}" target="_blank" rel="noopener">@caninde_expotattoo2026</a></div>
<div class="painel"><span class="rot">Local do evento</span><h3>Jardineira Park Hotel</h3><p>BR-020, Km 305, Jubaia · Canindé-CE</p><iframe loading="lazy" title="Mapa do Jardineira Park" src="https://www.google.com/maps?q=Jardineira+Park+Hotel+Caninde+CE&output=embed"></iframe></div>
</section>
</main>
''' + foot()

# ---------------- CHECKOUT ----------------
PAGES['checkout.html'] = head('Checkout do expositor · Canindé Expo Tattoo 2027', 'Reserve seu estande na 8ª Canindé Expo Tattoo.', 'croqui.html') + f'''
<main class="noite">
<section class="pg-cab" style="padding-bottom:40px"><div class="wrap"><span class="chip"><i></i>Reserva oficial de estande</span><h1>Checkout do <em>expositor</em></h1><p>Garanta o seu espaço na 8ª Canindé Expo Tattoo, no Jardineira Park.</p></div></section>
<section class="wrap ck">
<div class="painel" id="ck-esq"><form id="ck-form" novalidate>
<span class="etapa">Etapa 1 de 2</span><h2>Identificação do expositor titular</h2><p class="sub">Os dados são usados no contrato e na credencial principal.</p>
<div class="nota"><span><b>Garantia de reserva:</b> preencha os dados para reservar <span id="nota-esp"></span>. A reserva fica garantida por 24h no croqui ao avançar para o pagamento (ou 48h no cartão). Estandes sujeitos à disponibilidade no envio.</span></div>
<label class="lbl">Modalidade escolhida <em>*</em></label>
<div class="modal2"><button type="button" class="mod" data-t="completo"><span class="l1">Estande completo<span></span></span><p>2 credenciais de tatuador. O estande inteiro para você ou seu estúdio.</p></button>
<button type="button" class="mod" data-t="individual"><span class="l1">Vaga individual<span></span></span><p>1 credencial de tatuador. Ideal para tatuador solo.</p></button></div>
<div id="bloco-vagas"><span class="lbl">Escolha a vaga no Estande #<b></b></span><div class="vagas"><button type="button" data-v="1">Vaga 1</button><button type="button" data-v="2">Vaga 2</button></div></div>
<label class="chk"><input type="checkbox" id="estrangeiro"><span><b>Expositor estrangeiro</b> (sem CPF/CNPJ brasileiro: usar passaporte e telefone internacional com DDI)</span></label>
<div class="campos">
<div class="campo"><label class="lbl">Nome completo ou razão social <em>*</em></label><input name="nome" autocomplete="name" placeholder="Ex.: Francisco Lima Tattoo Studio"><div class="msg"></div></div>
<div class="campo"><label class="lbl">Nome artístico</label><input name="artistico" placeholder="Como aparece no seu estande"><div class="msg"></div></div>
<div class="campo"><label class="lbl" id="l-doc">CPF ou CNPJ <em>*</em></label><input name="doc" inputmode="numeric" placeholder="000.000.000-00"><div class="msg"></div></div>
<div class="campo"><label class="lbl">E-mail <em>*</em></label><input name="email" type="email" autocomplete="email" placeholder="contato@estudio.com.br"><div class="msg"></div></div>
<div class="campo"><label class="lbl">WhatsApp com DDD <em>*</em></label><input name="tel" inputmode="tel" autocomplete="tel" placeholder="(85) 99999-9999"><div class="msg"></div></div>
<div class="campo"><label class="lbl">Cidade <em>*</em></label><input name="cidade" autocomplete="address-level2" placeholder="Canindé"><div class="msg"></div></div>
<div class="campo"><label class="lbl">UF <em>*</em></label><input name="uf" value="CE" autocomplete="address-level1"><div class="msg"></div></div>
</div>
<div class="sep"></div>
<div class="pag-top"><span class="lbl" style="margin:0">Forma de pagamento <em>*</em></span><small>Escolha uma das 3 opções</small></div>
<label class="pag on"><span class="l1"><input type="radio" name="pag" value="pix" checked><span class="t">Opção 1 · À vista no Pix</span><span class="selo-v sv-verde">5% de desconto no Pix</span></span><p class="d">Pix com QR Code e copia e cola, confirmação automática e 5% de desconto.</p><p class="tot">Total à vista no Pix:<b id="t-pix"></b><s id="t-pix-de"></s></p></label>
<label class="pag"><span class="l1"><input type="radio" name="pag" value="parcelado"><span class="t">Opção 2 · Entrada + 2 parcelas (3x sem juros)</span><span class="selo-v sv-ouro" id="selo-3x"></span></span><p class="d">Entrada (1/3) no Pix em até 24h para garantir o espaço, e mais 2 parcelas de 1/3 no Pix, em 30 e 60 dias, sem juros.</p>
<div class="parcelas"><div><small>1ª entrada (Pix 24h)</small><b class="p3"></b></div><div><small>2ª parcela (30 dias)</small><b class="p3"></b></div><div><small>3ª parcela (60 dias)</small><b class="p3"></b></div></div></label>
<label class="pag"><span class="l1"><input type="radio" name="pag" value="cartao"><span class="t">Opção 3 · Cartão de crédito (até 5x sem juros)</span></span><p class="d"><span class="selo-v sv-azul" id="selo-cartao" style="margin:0 0 8px;display:inline-block"></span><br>Pré-reserva garantida por <b>48 horas</b> no croqui. A organização gera o seu link oficial do Mercado Pago e manda no seu WhatsApp.</p><p class="tot">Parcelamento:<b id="t-cartao" style="color:#9dcdf3;font-size:16px"></b><span id="t-cartao-tot" style="font-size:12.5px"></span></p>
<div class="bandeiras"><span>Link seguro Mercado Pago · 48h de reserva</span><span>Visa · Mastercard · Elo · Amex · Hipercard</span></div></label>
<div class="sep"></div>
<div class="clausulas"><b>Resumo das cláusulas do Contrato do Expositor</b><p>1. Estande modular de 3 × 2 m para até 2 tatuadores. Montagem, energia e identificação seguem o manual do expositor.</p><p>2. O estande completo inclui 2 credenciais oficiais de tatuador; a vaga individual inclui 1. Só concorre no concurso quem tem credencial e pulseira.</p><p>3. A reserva fica travada por 24h no Pix e 48h no cartão. Sem pagamento no prazo, o espaço volta para o croqui.</p><p>4. Evento em 26 e 27 de junho de 2027, no Jardineira Park Hotel, Canindé-CE.</p></div>
<label class="aceite"><input type="checkbox" name="aceite"><span>Li e concordo com o <a href="contrato.html" target="_blank">Contrato do Expositor</a> e com a <a href="privacidade.html" target="_blank">Política de Privacidade</a>.</span></label>
<p class="erro-geral" id="erro-geral"></p>
<button class="btn-ck" id="ck-btn">Gerar Pix →</button>
</form></div>
<aside class="painel resumo"><span class="rot">Resumo do pedido</span><div class="tit"><h3 id="r-tit">Estande</h3><span class="tag" id="r-tag"></span></div><p class="loc">Jardineira Park · 3 × 2 m · Canindé-CE</p>
<label class="lbl" for="troca">Trocar estande:</label><select id="troca"></select>
<div class="contas"><div class="ln"><span id="r-lote">Valor oficial:</span><b id="r-of"></b></div><div class="ln"><span>Subtotal:</span><b id="r-sub"></b></div><div class="ln desc" id="r-desc"><span>Desconto Pix à vista (5%):</span><b></b></div><div class="ln total"><span id="r-tot-l">Total à vista:</span><b id="r-tot"></b></div></div>
<ul class="inclui" id="r-inclui"></ul><a class="btn-mapa" href="croqui.html">Ver mapa completo do salão</a></aside>
</section>
</main>
''' + foot(f'<script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"></script><script src="js/pix.js?v={V}"></script><script src="js/checkout.js?v={V}"></script>')

# ---------------- PORTAL ----------------
PAGES['portal.html'] = head('Portal do Expositor · Canindé Expo Tattoo 2027', 'Acompanhe a sua reserva de estande.', 'portal.html') + f'''
<main class="portal">
<div class="lado-a"><span class="rot">Portal exclusivo · expositores</span><h1 style="margin-top:14px">Seu estande,<br><em>na palma da mão.</em></h1><p class="muted" style="max-width:420px;margin-top:14px">Veja o estande reservado, o status do pagamento, as parcelas e as orientações de credenciamento.</p>
<ul><li><b>Status da reserva</b>Pago, sinal ou aguardando, em tempo real.</li><li><b>Credenciamento</b>Pulseiras e credenciais da sua equipe.</li><li><b>Parcelas</b>Próximos vencimentos no Pix.</li></ul></div>
<div class="lado-b"><form id="pt-form" novalidate><span class="etapa">Entrar no portal</span><h2 style="font-size:26px;color:#f3ead2;margin:8px 0 18px">Acesse com o e-mail da reserva</h2>
<div class="campo" style="margin-bottom:14px"><label class="lbl">E-mail</label><input name="email" type="email" placeholder="contato@estudio.com.br" autocomplete="email"></div>
<div class="campo" style="margin-bottom:18px"><label class="lbl">Código do pedido</label><input name="cod" placeholder="CET8-XXXXX"></div>
<button class="btn-ck">Acessar meu painel</button><p class="sub" style="margin-top:14px;font-size:13px">O código está no e-mail de confirmação. Perdeu? <a class="link-seta" href="{ZAP}?text=Perdi%20o%20c%C3%B3digo%20da%20minha%20reserva" target="_blank" rel="noopener">Fale no WhatsApp</a></p><div id="pt-res"></div></form></div>
</main>
<script>
document.getElementById('pt-form').addEventListener('submit',e=>{{e.preventDefault();const f=e.target,m=f.email.value.trim().toLowerCase(),c=f.cod.value.trim().toUpperCase();
const l=Reservas.todas().filter(r=>r.email===m&&(!c||r.codigo===c));const o=document.getElementById('pt-res');
const esc=s=>String(s).replace(/[&<>"']/g,x=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[x]));
o.innerHTML=l.length?l.map(r=>'<div class="reserva"><b>'+(r.tipo==='individual'?'Vaga '+r.vaga+' · ':'')+'Estande #'+r.estande+'</b> · '+esc(r.setor)+'<br><span class="sub">'+r.codigo+' · '+({{pago:'Quitado',sinal:'Sinal pago',aguardando:'Aguardando pagamento'}}[r.status]||r.status)+' · '+brl(r.valor)+'</span></div>').join(''):'<p class="erro-geral" style="display:block;margin-top:14px">Nenhuma reserva com esse e-mail neste aparelho. Na prévia, as reservas ficam salvas no navegador em que foram feitas.</p>'}});
</script>
''' + foot()

# ---------------- LEGAIS ----------------
def legal(arq, tit, desc, corpo):
    PAGES[arq] = head(f'{tit} · Canindé Expo Tattoo', desc, '') + f'<main class="noite"><section class="pg-cab"><div class="wrap"><h1>{tit}</h1></div></section><section class="wrap legal"><div class="painel"><p class="minuta">Minuta para revisão da organização antes de ir ao ar.</p>{corpo}</div></section></main>' + foot()

legal('contrato.html', 'Contrato do Expositor', 'Condições de cessão de espaço para expositor.', '''
<h2>1. Partes</h2><p>De um lado, a organização da Canindé Expo Tattoo (Ralado Tattoo Studio, Av. Presidente Geisel, 1953, Canindé-CE). De outro, o expositor titular identificado no checkout.</p>
<h2>2. Objeto</h2><p>Cessão de um estande modular de 3 × 2 m (estande completo) ou de uma das 2 vagas de um estande (vaga individual) na 8ª Canindé Expo Tattoo, em 26 e 27 de junho de 2027, no Jardineira Park Hotel, BR-020, Km 305, Jubaia, Canindé-CE.</p>
<h2>3. Credenciais</h2><ul><li>Estande completo: 2 credenciais oficiais de tatuador.</li><li>Vaga individual: 1 credencial oficial de tatuador.</li><li>A credencial e a pulseira são obrigatórias para tatuar e para concorrer no concurso.</li></ul>
<h2>4. Valores e pagamento</h2><ul><li>Pix à vista com 5% de desconto.</li><li>Entrada de 1/3 no Pix em até 24h e 2 parcelas de 1/3, em 30 e 60 dias.</li><li>Cartão de crédito em até 5x sem juros, por link oficial do Mercado Pago.</li></ul>
<h2>5. Prazos de reserva</h2><p>A reserva fica travada no croqui por 24h (Pix) ou 48h (cartão). Sem pagamento no prazo, o espaço volta a ficar disponível.</p>
<h2>6. Cancelamento e transferência</h2><p>Política de cancelamento, reembolso e transferência de titularidade a definir pela organização.</p>
<h2>7. Biossegurança</h2><p>O expositor segue as normas sanitárias vigentes, com material descartável e descarte correto de resíduos.</p>
<h2>8. Mudança de data</h2><p>Se o evento mudar de data, as reservas pagas continuam válidas para a nova data.</p>''')
legal('privacidade.html', 'Política de Privacidade', 'Como tratamos os seus dados.', '''
<h2>Quais dados pedimos</h2><p>Nome, documento (CPF, CNPJ ou passaporte), e-mail, WhatsApp, cidade e UF do expositor titular, só para o contrato, a credencial e o contato sobre a reserva.</p>
<h2>Com quem compartilhamos</h2><p>Com o meio de pagamento (Mercado Pago e o banco do Pix), apenas para processar a cobrança.</p>
<h2>Cookies</h2><p>O site não usa rastreadores de anúncio. Guardamos no seu navegador só o estande escolhido, o pedido e a sua escolha sobre cookies.</p>
<h2>Seus direitos (LGPD)</h2><p>Você pode pedir acesso, correção ou exclusão dos seus dados pelo WhatsApp (85) 99834-6964.</p>''')
legal('termos.html', 'Termos de Uso', 'Termos de uso do site.', '''
<h2>Uso do site</h2><p>O site serve para informar sobre a Canindé Expo Tattoo e para reservar estandes, inscrições e ingressos.</p>
<h2>Disponibilidade</h2><p>Os estandes estão sujeitos à disponibilidade no croqui no momento do envio. Se dois pedidos chegarem ao mesmo tempo, vale o primeiro confirmado.</p>
<h2>Imagens</h2><p>As artes e fotos são da Canindé Expo Tattoo e dos artistas participantes.</p>''')

os.makedirs('.', exist_ok=True)
for k, v in PAGES.items():
    io.open(k, 'w', encoding='utf-8', newline='\n').write(v)
print('ok', len(PAGES), 'páginas')
