# -*- coding: utf-8 -*-
"""Gera as páginas da Canindé Expo Tattoo (formato idêntico ao da referência cabradapesteexpo.com.br).
Rodar da pasta expo/:  python tools/build.py"""
import os, io

V = '29'  # versão dos assets (cache)
DOMINIO = 'https://canindeexpotattoo.com.br'  # site no Cloudflare Pages: URLs curtas (/croqui), canonical e sitemap
FECHADAS = {'checkout.html', 'portal.html', 'divulgacao.html'}  # fora do Google
IG = 'https://www.instagram.com/caninde_expotattoo2026/'
ZAP = 'https://wa.me/5585998346964'
I = {
 'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'zap': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.1.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'lock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'mais': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg>',
}
NAV = [('expositores.html', 'Expositores'), ('croqui.html', 'Croqui'), ('concurso.html', 'Concurso'), ('historia.html', 'História'), ('ingressos.html', 'Ingressos'), ('contato.html', 'Contato')]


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
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600;700;800&family=Oswald:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<div class="barra-ouro" aria-hidden="true"></div>
<header class="nav"><div class="wrap">
<a class="marca" href="index.html" aria-label="Canindé Expo Tattoo, início"><img class="lg" src="img/logo-expo-sm.webp?v={V}" alt="Expo Tattoo Canindé" width="640" height="291"></a>
<ul><li><a href="index.html"{" class=on" if pag == "index.html" else ""}>Início</a></li>{links}<li class="m-cta"><a class="btn btn-ouro btn-bloco" href="croqui.html">Garantir meu estande</a></li><li class="m-cta"><a class="btn btn-linha btn-bloco" href="portal.html">Portal do Expositor</a></li></ul>
<div class="nav-dir"><a class="ico" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram da expo">{I['ig']}</a><a class="ico" href="portal.html" aria-label="Portal do Expositor" title="Portal do Expositor">{I['lock']}</a>
<a class="btn btn-ouro cta" href="croqui.html">Garantir estande <span aria-hidden="true">→</span></a></div>
<button class="burger" aria-label="Abrir menu" aria-expanded="false"><span></span></button>
</div></header>
'''


def foot(scripts=''):
    return f'''<footer class="rodape tem-ff">{fundo('fone', 'meio')}<div class="wrap">
<div class="rod-orn" aria-hidden="true"><i></i><img src="img/selo.webp" alt="" width="64" height="64"><i></i></div>
<div class="grade">
<div><a class="marca" href="index.html"><img class="lg" src="img/logo-expo-sm.webp?v={V}" alt="Expo Tattoo Canindé" width="640" height="291"></a>
<p class="rod-sub">8ª edição · 26 e 27 de junho de 2027</p>
<p class="rod-loc">{I['pin']}Jardineira Park Hotel · BR-020, Km 305, Jubaia · Canindé-CE</p>
<p class="rod-loc">Realização: <a class="realiz" href="https://azeugral.github.io/ralado-tattoo/" target="_blank" rel="noopener">Ralado Tattoo Studio</a></p></div>
<div><h5>Explore</h5><ul><li><a href="index.html">Início</a></li><li><a href="expositores.html">Expositores</a></li><li><a href="croqui.html">Croqui dos estandes</a></li><li><a href="concurso.html">Concurso</a></li><li><a href="historia.html">História</a></li><li><a href="ingressos.html">Ingressos</a></li><li><a href="contato.html">Contato</a></li></ul></div>
<div><h5>Acesso rápido</h5><ul><li><a href="ingressos.html#meus">Meus ingressos</a></li><li><a href="portal.html">Portal do Expositor</a></li><li><a href="contrato.html">Contrato do Expositor</a></li><li><a href="privacidade.html">Política de Privacidade</a></li><li><a href="termos.html">Termos de Uso</a></li><li><a href="#" onclick="localStorage.removeItem('cet8-cookie');location.reload();return false">Preferências de cookies</a></li></ul></div>
<div><h5>Seu estande</h5><p class="rod-cta-t">Escolha o lugar na planta e garanta o seu no <span data-lote>1º lote</span>.</p><a class="btn btn-ouro btn-bloco" href="croqui.html">Garantir meu estande <span aria-hidden="true">→</span></a></div>
</div>
<div class="rod-redes"><div><b>Siga a Canindé Expo Tattoo</b><span>Artistas, novidades e bastidores da 8ª edição.</span></div><div class="icos"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram da expo">{I['ig']}</a><a href="https://www.instagram.com/ralado_tattoo/" target="_blank" rel="noopener" aria-label="Instagram do Ralado Tattoo">{I['ig']}</a><a href="{ZAP}" target="_blank" rel="noopener" aria-label="WhatsApp">{I['zap']}</a></div></div>
</div><div class="base"><div class="wrap"><span>© 2027 Canindé Expo Tattoo · 8ª edição</span><span>Canindé · Ceará · desde 2017</span></div></div></footer>
<a class="zap" href="{ZAP}?text=Ol%C3%A1!%20Quero%20saber%20sobre%20a%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{I['zap']}</a>
<div class="cookie" role="dialog" aria-label="Cookies"><p>Este site guarda no seu navegador apenas o necessário para a reserva funcionar (o estande escolhido e o seu pedido). Não usamos rastreadores de anúncio. Saiba mais na <a href="privacidade.html">Política de Privacidade</a>.</p><div class="acoes"><button class="btn btn-linha btn-sm" data-ck="recusou">Recusar</button><button class="btn btn-ouro btn-sm" data-ck="aceitou">Aceitar</button></div></div>
<script src="js/dados.js?v={V}"></script><script src="js/site.js?v={V}"></script>{scripts}
</body></html>
'''


def faq(itens):
    return '<div class="faq">' + ''.join(f'<details><summary><span class="n">{i+1:02d}</span>{p}<span class="mais">{I["mais"]}</span></summary><div class="r">{r}</div></details>' for i, (p, r) in enumerate(itens)) + '</div>'


def faixa(img, rot, tit, txt, cta='', pos='50% 45%'):
    """faixa larga de foto (bastidores das edições anteriores), com leve parallax"""
    return f'<section class="faixa-foto"><div class="ff-img" aria-hidden="true"><img src="img/fotos/{img}.webp" srcset="img/fotos/{img}-sm.webp 760w, img/fotos/{img}.webp 1440w" sizes="100vw" alt="" loading="lazy" style="object-position:{pos}" data-px></div><div class="wrap"><div class="ff-txt rev"><span class="rot">{rot}</span><h2>{tit}</h2><p>{txt}</p>{cta}</div></div></section>'


def fundo(img, lado='dir'):
    """foto sutil de fundo numa seção (a seção precisa de .tem-ff)"""
    return f'<div class="ff-bg ff-{lado}" aria-hidden="true" style="background-image:url(img/fotos/{img}-sm.webp)"></div>'


GAL = [('ringlight', 'Retrato ao vivo', '30% 40%'), ('bone', 'Cor no estande', '45% 40%'), ('lettering', 'Lettering', '60% 40%'), ('foco', 'Concentração', '70% 40%'), ('oculos', 'Detalhe', '55% 40%')]

# versões menores (-m) para o celular: cartazes, jurados e cards pequenos
import re as _re
_LEVE = {'img/artistas/': ('580w', '(max-width:900px) 46vw, 300px'), 'img/jurados/': ('680w', '(max-width:1000px) 46vw, 300px'),
         'img/historia/2024-tattoo.webp': ('680w', '(max-width:1000px) 46vw, 300px'), 'img/historia/trofeu-sf.webp': ('680w', '(max-width:1000px) 46vw, 300px'),
         'img/mapa-oficial.webp': ('680w', '(max-width:1000px) 46vw, 300px')}
def leve(h):
    def troca(m):
        tag, src = m.group(0), m.group(1)
        if 'srcset' in tag: return tag
        for chave, (w, sz) in _LEVE.items():
            if src.startswith(chave) and (chave.endswith('/') or 'width="220"' in tag):
                import os
                from PIL import Image as _I
                if not os.path.exists(src[:-5] + '-m.webp'): return tag
                W = _I.open(src).size[0]
                return tag.replace(f'src="{src}"', f'src="{src}" srcset="{src[:-5]}-m.webp {w}, {src} {W}w" sizes="{sz}"', 1)
        return tag
    h = _re.sub(r'<img src="(img/[^"?]+\.webp)"[^>]*>', troca, h)
    return _re.sub(r'<b>(@[\w.]+)</b>', lambda m: '<b>' + m.group(1).replace('_', '_<wbr>') + '</b>', h)  # @ longos quebram depois do _

PG_FOTO = {'croqui.html': 'mesa', 'expositores.html': 'estande29', 'concurso.html': 'lettering', 'contato.html': 'oculos', 'ingressos.html': 'ringlight', 'checkout.html': 'bone', 'portal.html': 'foco', 'divulgacao.html': 'foco'}

CAT_SAB = [('Melhor de Sábado', 'Tema livre. Trabalho iniciado e finalizado no dia.', 1), ('Série de Desenhos', 'Desenhos autorais, de 8 a 12 folhas, de um único artista.', 0), ('Old School', 'Cultura tradicional americana e europeia, paleta clássica.', 0), ('Fechamento', 'Braço, perna, costas ou peito. Só tatuagens cicatrizadas e nunca premiadas.', 0), ('Revelação', 'Artistas com no máximo 3 anos de experiência.', 0), ('Cultura Brasileira', 'Personalidades, folclore ou história do Brasil.', 0), ('Regional', 'Tema ligado à cultura religiosa da cidade: São Francisco.', 1), ('Aquarela', 'Manchas leves, respingos e fusão de cores.', 0), ('New School', 'Tema livre, com ou sem bold line.', 0), ('Fine Line', 'Predomínio de linhas finas (1RL a 7RL).', 0), ('Cover Up', 'Cobertura total de tatuagem antiga. Foto da anterior obrigatória.', 0)]
CAT_DOM = [('Melhor de Domingo', 'Tema livre. Trabalho iniciado e finalizado no dia.', 1), ('Neo Tradicional', 'Traços definidos, cores ilimitadas.', 0), ('Oriental', 'Japonês, chinês, tibetano ou indiano.', 0), ('Black Work', 'Só preto: hachura, ponto, traço simétrico.', 0), ('Pontilhismo', 'Desenho 100% feito em pontos.', 0), ('Tribal | Maori', 'Anatomia, aplicação do pigmento e simetria.', 0), ('Art Fusion', 'Fusão de estilos. Collab entre 2 artistas permitida.', 0), ('Preto e Cinza', 'Preto, cinza, sumi ou sombra tonalizada.', 0), ('Comics | Anime', 'Cultura pop: filmes, séries, mangás, jogos.', 0), ('Lettering', 'Caligrafia criada pelo artista, sem desenhos.', 0), ('Realismo', 'Reprodução fiel de imagens reais (exceto retrato).', 0), ('Colorido', 'Aplicação, harmonia e tonalidades de cores.', 0), ('Melhor do Evento', 'O grande prêmio da 8ª edição.', 1)]

PAGES = {}

# ---------------- HOME ----------------
ART = [('carlos-amorim', 'Carlos Amorim', 'Mombaça, CE'), ('marciano', '@marcianotatuagem', 'Acopiara, CE'), ('alliens', '@alliens_tattoo_studio', 'Acopiara, CE'), ('rafhael', '@rafhael_tattoo', 'Fortaleza, CE'), ('guerrero', '@tattoo_guerrero_shop', 'Santa Quitéria, CE'), ('tite-macedo', '@titemacedo', 'Fortaleza, CE'), ('naldinho', '@naldinho__tattoo', 'Quixadá, CE'), ('flavio-jonh', '@flaviojonh', 'Parnaíba, PI')]
ZAP_PAT = ZAP + '?text=Ol%C3%A1!%20Quero%20saber%20como%20patrocinar%20a%20Canind%C3%A9%20Expo%20Tattoo.'
ZAP_ING = ZAP + '?text=Ol%C3%A1!%20Quero%20ser%20avisado%20quando%20abrir%20a%20venda%20de%20ingressos%20da%20Canind%C3%A9%20Expo%20Tattoo.'
SLIDES = [('img/historia/2023-premiados.webp', 'Premiados no palco · 2023'), ('img/historia/2024-painel.webp', 'Painel da expo · 2024'), ('img/historia/2024-tattoo.webp', 'Trabalho feito na expo · 2024')]
EXP = [('concurso.html', 'img/historia/2024-tattoo.webp', 'Concurso', '24 categorias julgadas ao vivo, no sábado e no domingo.'),
       ('concurso.html', 'img/historia/trofeu-sf.webp', 'Troféus', 'Esculturas com São Francisco para 1º, 2º e 3º lugar.'),
       ('concurso.html', 'img/historia/2023-palco.webp', 'Palco', 'Julgamento a partir das 19h e premiação no palco.'),
       ('contato.html', 'img/historia/jardineira-aerea.webp', 'Jardineira Park', 'O evento dentro do hotel: suítes, chalés e parque aquático.'),
       ('expositores.html', 'img/historia/2023-premiados.webp', 'Expositores', 'Tatuadores do Ceará e de outros estados.')]
PATS = [('logo-ralado.webp', 'Ralado Tattoo Studio', 'Realização', ''), ('logo-jardineira-c.webp', 'Jardineira Park Hotel', 'Empresa parceira', ''), ('logo-inkdraw.webp', 'InkDraw Tecnologia e Arte', 'Empresa parceira', ''), ('logo-sistelbras.webp', 'Sistelbras Provedor de Internet', 'Empresa parceira', '')]
def pats_set(k):
    """Um conjunto do carrossel; o 2º é cópia para o loop e fica fora do leitor de tela e do Tab."""
    esc = ' aria-hidden="true"' if k else ''
    tab = ' tabindex="-1"' if k else ''
    itens = []
    for f, n, r, c in PATS:
        itens.append(f'<figure class="pat{c}"><img src="img/parceiros/{f}" alt="{n if not k else ''}" loading="lazy" width="200" height="120"><figcaption>{r}</figcaption></figure>')
        itens.append(f'<a class="pat vago" href="{ZAP_PAT}" target="_blank" rel="noopener"{tab}><b>Sua marca aqui</b><small>Seja patrocinador</small></a>')
    return f'<div class="car-set"{esc}>' + ''.join(itens) + '</div>'
ANOS = [('img/historia/bandeira.webp', '2017', 'A primeira edição'), ('img/historia/2023-diva.webp', '2023', 'Diva Tattoo CE'), ('img/historia/2024-painel.webp', '2024', 'Jardineira Park'), ('img/historia/2025-trofeu-1.webp', '2025', '7ª edição'), ('img/cartaz-sm.webp', '2027', '8ª edição')]

PAGES['index.html'] = head('Canindé Expo Tattoo 2027 · 8ª edição · 26 e 27 de junho', 'Canindé Expo Tattoo, 8ª edição: 26 e 27 de junho de 2027 no Jardineira Park Hotel, Canindé-CE. 30 estandes e concurso com 24 categorias julgadas ao vivo.', 'index.html') + f'''
<main class="home">
<section class="hero" id="hero" aria-label="Destaque">
<div class="hero-fundos" aria-hidden="true">{''.join(f'<div class="hf{" on" if i == 0 else ""}" data-cap="{c}" style="background-image:url({s})"></div>' for i, (s, c) in enumerate(SLIDES))}</div>
<div class="brilhos" aria-hidden="true">{''.join(f'<i style="left:{x}%;top:{y}%;--t:{t}px;--d:{d}s"></i>' for x, y, t, d in [(58, 14, 22, 0), (71, 9, 14, 1.4), (86, 18, 28, .7), (93, 40, 16, 2.1), (64, 30, 12, 2.8), (79, 34, 18, 1.1), (52, 6, 15, 3.3)])}</div>
<div class="wrap hero-in">
<div class="hero-txt">
<span class="tag">Canindé Expo Tattoo · 8ª edição</span>
<h1 class="h-hero">Dois dias de <em>tatuagem</em> em Canindé</h1>
<p class="lead">26 e 27 de junho de 2027, no Jardineira Park Hotel. 30 estandes, concurso com 24 categorias julgadas ao vivo e troféus do 1º ao 3º lugar.</p>
<div class="hero-acoes"><a class="btn btn-ouro" href="croqui.html">Garantir meu estande <span aria-hidden="true">→</span></a><a class="btn-txt" href="expositores.html">Ver expositores <span aria-hidden="true">→</span></a></div>
<p class="hero-preco"><b><span data-lote>1º lote</span> aberto</b><span>Estande a partir de <b data-preco="completo"></b></span><span>Vaga a partir de <b data-preco="individual"></b></span></p>
</div>
<div class="hero-lado">
<div class="contagem" id="contagem" role="timer" aria-label="Contagem regressiva para 26 de junho de 2027"><span class="cg-rot">Faltam para a 8ª edição</span><div class="cg"><div><b data-cg="d">000</b><small>dias</small></div><div><b data-cg="h">00</b><small>horas</small></div><div><b data-cg="m">00</b><small>min</small></div><div><b data-cg="s">00</b><small>seg</small></div></div></div>
<div class="hero-dias">
<a class="hd" href="concurso.html#categorias"><img src="img/historia/2024-tattoo.webp" alt="" width="220" height="390"><span><b>26 Sábado</b><small>11 categorias</small></span><i aria-hidden="true">→</i></a>
<a class="hd" href="concurso.html#categorias"><img src="img/historia/trofeu-sf.webp" alt="" width="220" height="390"><span><b>27 Domingo</b><small>13 categorias</small></span><i aria-hidden="true">→</i></a>
<a class="hd" href="croqui.html"><img src="img/mapa-oficial.webp" alt="" width="220" height="275"><span><b>Croqui</b><small>30 estandes</small></span><i aria-hidden="true">→</i></a>
</div>
</div>
</div>
<div class="wrap hero-ctrl"><span class="cont"><b>01</b> / 0{len(SLIDES)}</span><div class="barras">{''.join('<i><b></b></i>' for _ in SLIDES)}</div><span class="leg"></span><div class="setas"><button data-h="-1" aria-label="Foto anterior">←</button><button data-h="p" aria-label="Pausar as fotos" class="pausa"><span></span></button><button data-h="1" aria-label="Próxima foto">→</button></div></div>
</section>

<div class="letreiro" aria-label="8ª edição, 26 e 27 de junho de 2027, Jardineira Park Hotel, 30 estandes, 24 categorias"><div class="let-trilho" aria-hidden="true">{''.join('<div class="let-set">' + ''.join(f'<span>{t}</span><i></i>' for t in ['8ª edição', '26 e 27 de junho de 2027', 'Jardineira Park Hotel', '30 estandes', '24 categorias', 'Julgamento ao vivo', 'Canindé · Ceará']) + '</div>' for _ in range(2))}</div></div>

<section class="sec-pat"><div class="wrap">
<div class="cab c"><span class="rot">Quem faz acontecer</span><h2 class="h2">Patrocinadores e apoiadores</h2></div>
</div>
<div class="carrossel" id="carrossel" aria-label="Patrocinadores e apoiadores"><div class="car-trilho">{''.join(pats_set(k) for k in range(2))}</div></div>
<div class="wrap">
<div class="pat-cta"><p><b>Sua marca na 8ª edição.</b> Estande, palco, troféus e divulgação para tatuadores e visitantes de todo o Ceará.</p><div class="pat-acoes"><button class="car-pausa" type="button" aria-controls="carrossel" aria-label="Pausar o carrossel"><span></span></button><a class="btn btn-linha" href="{ZAP_PAT}" target="_blank" rel="noopener">Quero patrocinar <span aria-hidden="true">→</span></a></div></div>
</div></section>

<section class="sec-num tem-ff" aria-label="A 8ª edição em números">{fundo('mesa', 'meio')}<div class="wrap nums">
<div class="num"><b><span data-conta="8">8</span>ª</b><small>edição da expo</small></div>
<div class="num"><b data-conta="30">30</b><small>estandes no croqui</small></div>
<div class="num"><b data-conta="24">24</b><small>categorias no concurso</small></div>
<div class="num"><b data-conta="2">2</b><small>dias de evento</small></div>
</div></section>

<section class="sec-exp"><div class="wrap">
<div class="cab"><span class="rot">Viva a experiência</span><h2 class="h2">Muito além da tatuagem</h2></div>
<div class="exps">{''.join(f'<a class="exp rev" href="{h}"><img src="{s}" alt="" loading="lazy"><span class="exp-tag">Canindé Expo</span><div><h3>{t}</h3><p>{d}</p><i></i></div></a>' for h, s, t, d in EXP)}</div>
</div></section>

{faixa('estande29', 'Bastidores da Canindé', 'Agulha ligada <em>o fim de semana inteiro</em>', 'Sábado e domingo de tatuagem ao vivo no Jardineira Park, com concurso, julgamento e premiação no palco.', '<a class="btn btn-ouro" href="croqui.html">Garantir meu estande <span aria-hidden="true">→</span></a>', '62% 40%')}

<section class="sec-est tem-ff">{fundo('dupla', 'dir')}<div class="wrap est-grade">
<div class="est-txt"><span class="rot"><span data-lote>1º lote</span> · Pix à vista com 5% de desconto</span><h2 class="h2">Escolha seu estande</h2><p>Estande de 3 × 2 m para 2 tatuadores. Fique com ele inteiro ou com uma das vagas. Pague no Pix à vista, com entrada + 3 parcelas no Pix ou no cartão em até 4x.</p><a class="btn btn-ouro" href="croqui.html">Abrir o croqui <span aria-hidden="true">→</span></a></div>
<article class="setor rev"><span class="setor-tag"><i style="background:#d4a441"></i>Área aberta · estandes 01 a 21</span><div class="setor-pr"><div><small>Estande completo</small><b data-preco="completo"></b><span>Pix <em data-preco="completo" data-fmt="pix"></em></span></div><div><small>Vaga individual</small><b data-preco="individual"></b><span>Pix <em data-preco="individual" data-fmt="pix"></em></span></div></div><a class="btn-txt" href="croqui.html">Ver na planta <span aria-hidden="true">→</span></a></article>
<article class="setor cl rev"><span class="setor-tag"><i style="background:#4f86c6"></i>Área climatizada · estandes 22 a 31</span><div class="setor-pr"><div><small>Estande completo</small><b data-preco="completo" data-setor="climatizado"></b><span>Pix <em data-preco="completo" data-setor="climatizado" data-fmt="pix"></em></span></div><div><small>Vaga individual</small><b data-preco="individual" data-setor="climatizado"></b><span>Pix <em data-preco="individual" data-setor="climatizado" data-fmt="pix"></em></span></div></div><a class="btn-txt" href="croqui.html">Ver na planta <span aria-hidden="true">→</span></a></article>
</div></section>

<section class="sec-conf"><div class="wrap">
<div class="cab-linha"><div><span class="rot">8ª edição</span><h2 class="h2">Já confirmados</h2></div><a class="btn-txt" href="expositores.html">Ver expositores <span aria-hidden="true">→</span></a></div>
<div class="confs"><figure class="conf jur"><img src="img/jurados/felipe-freitas.webp" alt="Felipe Freitas" loading="lazy"><figcaption><small>Jurado da 8ª edição</small><b>Felipe Freitas</b><span>Japonês · Taubaté, SP</span><p class="jur-txt">Avalia técnica, criatividade, composição e originalidade nas 24 categorias.</p><a class="btn-txt" href="concurso.html">Ver o concurso <span aria-hidden="true">→</span></a></figcaption></figure>{''.join(f'<figure class="conf"><img src="img/artistas/{f}.webp" alt="Cartaz de artista confirmado: {n}" loading="lazy"><figcaption><small>Artista</small><b>{n}</b><span>{c}</span></figcaption></figure>' for f, n, c in ART)}</div>
</div></section>

<section class="sec-bast" aria-label="Bastidores das edições anteriores"><div class="wrap"><div class="cab-linha"><div><span class="rot">Edições anteriores</span><h2 class="h2">Bastidores</h2></div><a class="btn-txt" href="{IG}" target="_blank" rel="noopener">Mais no Instagram <span aria-hidden="true">→</span></a></div></div>
<div class="bast">{''.join(f'<figure class="bf rev"><img src="img/fotos/{f}-sm.webp" srcset="img/fotos/{f}-sm.webp 760w, img/fotos/{f}.webp 1440w" sizes="(max-width:760px) 80vw, 34vw" alt="{c}, em edição anterior da Canindé Expo Tattoo" loading="lazy" style="object-position:{pos}"><figcaption>{c}</figcaption></figure>' for f, c, pos in GAL)}</div></section>

<section class="sec-ing"><div class="wrap"><div class="ing"><div class="brilhos" aria-hidden="true"><i style="left:58%;top:12%;--t:14px;--d:.3s"></i><i style="left:93%;top:20%;--t:18px;--d:1.8s"></i><i style="left:62%;top:82%;--t:11px;--d:2.9s"></i><i style="left:95%;top:76%;--t:13px;--d:1s"></i></div>
<div class="ing-txt" id="ing-home"><span class="tag">Visitante</span><h2>Ingressos da 8ª edição <em>em breve</em></h2><p>26 e 27 de junho de 2027, no Jardineira Park Hotel. Quer ser avisado quando abrir a venda? Chame a organização no WhatsApp.</p><a class="btn btn-ouro" href="{ZAP_ING}" target="_blank" rel="noopener">Quero ser avisado <span aria-hidden="true">→</span></a></div>
<div class="ing-img"><img src="img/cartaz.webp" alt="Cartaz oficial da 8ª Canindé Expo Tattoo: São Francisco com a águia, o leão e o lobo" loading="lazy" width="1160" height="1440"></div>
</div></div></section>

<section class="sec-hist"><div class="wrap">
<div class="cab-linha"><div><span class="rot">Desde 2017</span><h2 class="h2">Oito edições de história</h2></div><a class="btn-txt" href="historia.html">Conhecer a história <span aria-hidden="true">→</span></a></div>
<div class="anos">{''.join(f'<a class="ano rev" href="historia.html"><img src="{s}" alt="" loading="lazy"><b>{a}</b><small>{t}</small></a>' for s, a, t in ANOS)}</div>
</div></section>
</main>
<script>
(function(){{const h=document.getElementById('hero');if(!h)return;const F=[...h.querySelectorAll('.hf')],B=[...h.querySelectorAll('.barras i')],c=h.querySelector('.cont b'),lg=h.querySelector('.leg'),pb=h.querySelector('.pausa');
let i=0,t=null,pausa=matchMedia('(prefers-reduced-motion: reduce)').matches;
const vai=n=>{{i=(n+F.length)%F.length;F.forEach((f,k)=>f.classList.toggle('on',k===i));B.forEach((b,k)=>{{b.className=k<i?'feito':(k===i?'on':'');}});c.textContent=String(i+1).padStart(2,'0');lg.textContent=F[i].dataset.cap;agenda()}};
const agenda=()=>{{clearTimeout(t);h.classList.toggle('parado',pausa);if(!pausa)t=setTimeout(()=>vai(i+1),5200)}};
h.querySelectorAll('[data-h]').forEach(b=>b.addEventListener('click',()=>{{const d=b.dataset.h;if(d==='p'){{pausa=!pausa;pb.setAttribute('aria-label',pausa?'Continuar as fotos':'Pausar as fotos');B.forEach((x,k)=>{{if(k===i){{x.className='';void x.offsetWidth;x.className='on'}}}});agenda()}}else vai(i+(+d))}}));
vai(0)}})();
</script>
''' + foot()

# ---------------- CROQUI (componente) ----------------
def croqui_bloco(primeiro=True):
    return f'''<div class="painel filtros"><div class="chips" id="chips"></div><input class="busca" id="busca" placeholder="Buscar estande nº…" inputmode="numeric" aria-label="Buscar estande"><div class="modo"><button class="on" data-m="planta">Planta</button><button data-m="grade">Grade</button></div></div>
<div class="croqui" id="croqui">
<div class="painel mapa-box"><div class="topo-mapa"><span class="rot"><i></i>Jardineira Park · {30} estandes <span class="muted" style="letter-spacing:0;text-transform:none">| 3 × 2 m cada</span></span><div class="zoom"><button data-z="0">Ver planta toda</button><button data-z="-">−</button><span class="z">100%</span><button data-z="+">+</button></div></div>
<p class="dica">Toque em qualquer estande para ver os detalhes e reservar.</p>
<div class="mapa-scroll"></div><div class="grade-std" id="grade" style="display:none"></div></div>
<aside class="lado"><div class="painel" id="detalhe"><div class="det-vazio"><h3>SELECIONE UM ESTANDE</h3><p>Toque em qualquer estande do mapa ou escolha um número na grade para ver o setor, a medida e reservar.</p>{'<button class="btn btn-linha btn-sm" style="color:#efe6cf" id="primeiro">Ver primeiro estande disponível</button>' if primeiro else ''}</div></div>
<div class="painel legenda" id="legenda"></div></aside>
</div>'''

FAQ_EXP = [
 ('Qual o tamanho e a estrutura de cada estande?', 'Cada estande tem 3 × 2 m e foi planejado para 2 tatuadores trabalharem com conforto durante os dois dias. A montagem final (bancada, ponto de energia e identificação) é passada no manual do expositor depois da reserva.'),
 ('Quantas credenciais vêm com o estande?', 'O estande completo dá 2 credenciais oficiais de tatuador. A vaga individual dá 1 credencial. A credencial e a pulseira são obrigatórias para concorrer no concurso.'),
 ('Posso dividir o estande com outro tatuador?', 'Sim. É exatamente a vaga individual: você compra a Vaga 1 ou a Vaga 2 de um estande e o mapa mostra quando ainda sobra uma vaga.'),
 ('Qual a diferença entre área aberta e climatizada?', 'Os estandes 01 a 21 ficam na área aberta, sem climatização: estande completo R$ 1.400 e vaga R$ 700 no 1º lote. Os estandes 22 a 31 ficam na área climatizada: estande completo R$ 1.800 e vaga R$ 900 no 1º lote.'),
 ('Como funciona o pagamento?', 'Três jeitos: Pix à vista com 5% de desconto; entrada no Pix + 3 parcelas mensais no Pix (valor com 10% de acréscimo, disponível até <span data-parc-ate>09/03/2027</span>, para tudo estar quitado antes do evento); ou cartão de crédito à vista ou em até 4x no Mercado Pago (valor com 10% de acréscimo).'),
 ('Como funcionam os lotes?', 'São 3 lotes: o 1º vai até 31/01/2027, o 2º (10% a mais) até 31/03/2027 e o 3º (20% a mais) até o evento. O valor é o do lote no dia da reserva.'),
 ('Por quanto tempo o estande fica reservado?', 'Ao gerar o Pix, o espaço fica travado no croqui por 24 horas. No cartão, a pré-reserva vale 48 horas para você concluir o pagamento no Mercado Pago.'),
 ('Preciso mandar comprovante do Pix?', 'Não. A confirmação do banco é automática e o estande passa para vendido no mapa assim que o crédito cai.'),
 ('O evento mudou de data?', 'Sim. A 8ª edição foi transferida para 26 e 27 de junho de 2027. Quem já tinha confirmado presença continua confirmado.'),
 ('Onde fica e onde me hospedo?', 'No Jardineira Park Hotel, BR-020, Km 305, Jubaia, Canindé-CE. O próprio hotel tem suítes, chalés, parque aquático e restaurante.'),
]

PAGES['croqui.html'] = head('Croqui oficial dos 30 estandes · Canindé Expo Tattoo 2027', 'Escolha seu estande na planta do Jardineira Park e reserve no 1º lote da 8ª Canindé Expo Tattoo.', 'croqui.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Jardineira Park Hotel · Canindé-CE</span>
<h1>Croqui oficial dos <em>30 estandes</em></h1>
<p>Explore a planta do salão, toque no estande para ver o setor e a medida e avance para a reserva no <span data-lote>1º lote</span> (estande completo a partir de <span data-preco="completo"></span>, vaga individual a partir de <span data-preco="individual"></span>). Estandes sujeitos à disponibilidade no croqui.</p>
<div class="acoes"><a class="btn btn-ouro" href="#mapa">Escolher estande no croqui</a><a class="btn btn-linha" href="#faq">Ver condições e lotes</a></div></div></section>
<section class="wrap" id="mapa" style="scroll-margin-top:100px">{croqui_bloco()}</section>
<section class="wrap" style="padding-top:40px"><div class="painel"><h3 class="h3 ouro-txt" style="margin-bottom:18px">Estrutura e medidas do salão</h3><div class="estrutura">
<article><h4>30 estandes de 3 × 2 m</h4><p>Módulos pensados para 2 tatuadores. Configuração final de montagem, energia e identificação no manual do expositor.</p></article>
<article><h4>Área aberta e climatizada</h4><p>Estandes 01 a 21 na área aberta, sem climatização. Estandes 22 a 31 na área climatizada. O 1B é da organização.</p></article>
<article><h4>Evento dentro do hotel</h4><p>Jardineira Park Hotel: suítes, chalés, parque aquático e restaurante no mesmo endereço do evento.</p></article></div></div></section>
<section class="wrap tour" style="padding-top:40px"><div class="painel">
<div style="display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:flex-end"><div><span class="chip" style="display:inline-block;border:1px solid rgba(212,164,65,.5);border-radius:999px;padding:4px 12px;font-family:var(--f-cond);font-size:12px;letter-spacing:.1em;color:var(--ouro)">TOUR VISUAL</span><h2 class="h3" style="font-size:26px;margin-top:12px;color:#f3ead2">Conheça o Jardineira Park por dentro</h2><p class="muted" style="font-size:14px;max-width:460px;margin-top:6px">O lugar da 8ª edição, do alto até o palco do concurso.</p></div>
<div class="abas" id="abas"><button class="on" data-t="0">01. Mapa oficial</button><button data-t="1">02. Hotel visto do alto</button><button data-t="2">03. Palco e premiação</button><button data-t="3">04. Troféus</button></div></div>
<div class="corpo"><figure><img id="tour-img" src="img/mapa-oficial.webp" alt="" loading="lazy"><figcaption id="tour-cap">Mapa do evento</figcaption></figure>
<div><span class="rot" id="tour-rot">Planta oficial</span><h3 id="tour-h">Os 30 estandes numerados</h3><p class="muted" id="tour-p">A mesma planta publicada pela organização: estandes de 01 a 31 e o 1B, com a entrada pela lateral.</p><ul class="esp" id="tour-l"></ul></div></div>
</div></section>
<div class="tem-ff ff-sec">{fundo('concentra', 'esq')}<div class="tem-ff">{fundo('concentra', 'esq')}<section class="wrap" id="faq" style="padding:56px 24px 96px;scroll-margin-top:100px"><div class="painel" style="padding:34px"><span class="rot">Tire suas dúvidas</span><h2 class="h3" style="font-size:26px;margin:10px 0 6px;color:#f3ead2">Perguntas frequentes do expositor</h2><p class="muted" style="font-size:14px;margin-bottom:18px">Estande, credenciais, pagamento e o novo calendário.</p>{faq(FAQ_EXP)}</div></section></div>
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
PAGES['expositores.html'] = head('Expositores · escolha seu lugar no croqui · Canindé Expo Tattoo 2027', 'Toque no estande, escolha vaga individual ou estande completo e pague no Pix. 8ª Canindé Expo Tattoo.', 'expositores.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><h1>Escolha seu lugar <em>no croqui</em></h1>
<p>Toque num estande livre, escolha a <b>vaga individual</b> (<span data-preco="individual"></span>) ou o <b>estande completo</b> (<span data-preco="completo"></span>) e finalize em poucos minutos.</p>
<div class="passos"><span class="passo"><b>1</b>Toque no estande livre</span><span class="passo"><b>2</b>Escolha vaga ou estande</span><span class="passo"><b>3</b>Pague com Pix (5% off) ou cartão</span></div></div></section>
<section class="wrap" id="mapa" style="scroll-margin-top:100px">{croqui_bloco()}</section>
<section class="wrap" style="padding-top:28px"><div class="aviso-zap"><div><b>Dúvida sobre estande, localização ou pagamento?</b><p>Fale direto com a organização no WhatsApp.</p></div><a class="btn-verde" href="{ZAP}?text=Ol%C3%A1!%20Tenho%20uma%20d%C3%BAvida%20sobre%20os%20estandes%20da%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener">{I['zap'].replace('<svg', '<svg width=18 height=18')}Atendimento comercial</a></div></section>
<section class="wrap" style="padding-top:64px"><div class="cab"><span class="rot">8ª edição</span><h2 class="h2" style="margin-top:10px;color:#f3ead2">Artistas confirmados</h2><p class="muted">Anunciados pela organização no Instagram. A lista cresce até junho.</p></div>
<div class="artistas">{''.join(f'<div class="artista rev"><figure><img src="img/artistas/{f}.webp" alt="Cartaz de artista confirmado: {n}" loading="lazy" width="720" height="900"></figure><b>{n}</b><small>{c}</small></div>' for f, n, c in ART)}</div></section>
{faixa('fone', 'Seu trabalho em exposição', 'Dois dias de <em>vitrine</em> para a sua arte', 'Tatuadores do Ceará e de outros estados, visitantes circulando entre os estandes e o concurso acontecendo no mesmo salão.', '<a class="btn btn-ouro" href="#mapa">Escolher meu estande <span aria-hidden="true">→</span></a>', '58% 35%')}
<section class="wrap" style="padding:64px 24px 96px"><div class="painel" style="padding:34px"><span class="rot">Informações para o expositor</span><h2 class="h3" style="font-size:26px;margin:10px 0 18px;color:#f3ead2">Lotes, passo a passo e garantias</h2>{faq([
 ('Tabela de valores e lotes', '<b>1º lote (até 31/01/2027):</b> área aberta, estande R$ 1.400 e vaga R$ 700; área climatizada, estande R$ 1.800 e vaga R$ 900.<br><b>2º lote (até 31/03/2027):</b> área aberta R$ 1.540 / R$ 770; climatizada R$ 1.980 / R$ 990.<br><b>3º lote (até o evento):</b> área aberta R$ 1.680 / R$ 840; climatizada R$ 2.160 / R$ 1.080.<br>Pix à vista com 5% de desconto. Entrada + 3 no Pix e cartão em até 4x com 10% de acréscimo.'),
 ('Passo a passo da reserva e garantia contratual', 'Você escolhe o estande no croqui, preenche os dados do expositor titular e aceita o Contrato do Expositor. No Pix, o espaço fica travado por 24h até a confirmação do banco; depois disso, ele aparece como vendido no mapa e você recebe o código do pedido para acompanhar tudo no Portal do Expositor.'),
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
<div class="tem-ff">{fundo('dupla', 'dir')}<section class="wrap" id="categorias" style="padding:56px 24px 72px;scroll-margin-top:100px"><div class="cab"><span class="rot">24 categorias técnicas</span><h2 class="h2" style="margin-top:10px;color:#f3ead2">Categorias e dias de julgamento</h2><p class="muted">Inscrições das 13h às 17h. Julgamento a partir das 19h, com tolerância até as 20h.</p></div>
<div class="cat-grade"><div class="painel cat-dia"><span class="rot">Sábado · 26/06/2027</span><h3>11 categorias</h3>{catlist(CAT_SAB)}</div><div class="painel cat-dia"><span class="rot">Domingo · 27/06/2027</span><h3>13 categorias</h3>{catlist(CAT_DOM)}</div></div></section></div>
{faixa('desenho', 'Julgamento ao vivo', 'Cada traço <em>conta ponto</em>', 'Técnica, criatividade, composição e originalidade avaliadas no salão, com resultado no palco a partir das 19h.', '<a class="btn btn-ouro" href="croqui.html">Garantir estande para competir <span aria-hidden="true">→</span></a>', '55% 40%')}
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

# ---------------- CONTATO ----------------
PAGES['contato.html'] = head('Contato · Canindé Expo Tattoo 2027', 'Fale com a organização da Canindé Expo Tattoo: estandes, parcerias e imprensa.', 'contato.html') + f'''
<main class="noite">
<section class="pg-cab"><div class="wrap"><span class="chip"><i></i>Canal oficial</span><h1>Fale com a <em>organização</em></h1><p>Estandes, parcerias, imprensa ou dúvida de credenciamento: a resposta sai pelo WhatsApp oficial.</p></div></section>
<section class="wrap contato-grade">
<div class="painel"><span class="rot">Expositores e vendas</span><h3>WhatsApp oficial</h3><p>Reserva de estande, pagamento, lotes e credenciamento.</p><a class="btn-verde" href="{ZAP}?text=Ol%C3%A1!%20Quero%20falar%20sobre%20estande%20na%20Canind%C3%A9%20Expo%20Tattoo." target="_blank" rel="noopener">{I['zap'].replace('<svg', '<svg width=18 height=18')}(85) 99834-6964</a></div>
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
<label class="pag"><span class="l1"><input type="radio" name="pag" value="parcelado"><span class="t">Opção 2 · Entrada + 3 parcelas no Pix</span><span class="selo-v sv-ouro" id="selo-3x"></span></span><p class="d">Entrada no Pix em até 24h para garantir o espaço e mais 3 parcelas mensais no Pix (30, 60 e 90 dias). Valor com 10% de acréscimo. Disponível até <span data-parc-ate>09/03/2027</span>.</p>
<div class="parcelas"><div><small>Entrada (Pix 24h)</small><b class="p3"></b></div><div><small>2ª (30 dias)</small><b class="p3"></b></div><div><small>3ª (60 dias)</small><b class="p3"></b></div><div><small>4ª (90 dias)</small><b class="p3"></b></div></div></label>
<label class="pag"><span class="l1"><input type="radio" name="pag" value="cartao"><span class="t">Opção 3 · Cartão de crédito (à vista ou até 4x)</span></span><p class="d"><span class="selo-v sv-azul" id="selo-cartao" style="margin:0 0 8px;display:inline-block"></span><br>Pré-reserva garantida por <b>48 horas</b> no croqui. Você paga na hora, no ambiente seguro do Mercado Pago. Valor com 10% de acréscimo; parcelando, o Mercado Pago pode cobrar juros do cartão.</p><p class="tot">Total no cartão:<b id="t-cartao" style="color:#9dcdf3;font-size:16px"></b><span id="t-cartao-tot" style="font-size:12.5px"></span></p>
<div class="bandeiras"><span>Mercado Pago · 48h de reserva</span><span>Visa · Mastercard · Elo · Amex</span></div></label>
<div class="sep"></div>
<div class="clausulas"><b>Resumo das cláusulas do Contrato do Expositor</b><p>1. Estande modular de 3 × 2 m para até 2 tatuadores. Montagem, energia e identificação seguem o manual do expositor.</p><p>2. O estande completo inclui 2 credenciais oficiais de tatuador; a vaga individual inclui 1. Só concorre no concurso quem tem credencial e pulseira.</p><p>3. A reserva fica travada por 24h no Pix e 48h no cartão. Sem pagamento no prazo, o espaço volta para o croqui.</p><p>4. Evento em 26 e 27 de junho de 2027, no Jardineira Park Hotel, Canindé-CE.</p></div>
<label class="aceite"><input type="checkbox" name="aceite"><span>Li e concordo com o <a href="contrato.html" target="_blank">Contrato do Expositor</a> e com a <a href="privacidade.html" target="_blank">Política de Privacidade</a>.</span></label>
<p class="erro-geral" id="erro-geral"></p>
<button class="btn-ck" id="ck-btn">Gerar Pix →</button>
</form></div>
<aside class="painel resumo"><span class="rot">Resumo do pedido</span><div class="tit"><h3 id="r-tit">Estande</h3><span class="tag" id="r-tag"></span></div><p class="loc">Jardineira Park · 3 × 2 m · Canindé-CE</p>
<label class="lbl" for="troca">Trocar estande:</label><select id="troca"></select>
<div class="contas"><div class="ln"><span id="r-lote">Valor oficial:</span><b id="r-of"></b></div><div class="ln"><span>Subtotal:</span><b id="r-sub"></b></div><div class="ln desc" id="r-desc"><span id="r-desc-l">Desconto Pix à vista (5%):</span><b></b></div><div class="ln total"><span id="r-tot-l">Total à vista:</span><b id="r-tot"></b></div></div>
<ul class="inclui" id="r-inclui"></ul><a class="btn-mapa" href="croqui.html">Ver mapa completo do salão</a></aside>
</section>
</main>
''' + foot(f'<script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"></script><script src="js/pix.js?v={V}"></script><script src="js/checkout.js?v={V}"></script>')

# ---------------- INGRESSOS ----------------
PAGES['ingressos.html'] = head('Ingressos · Canindé Expo Tattoo 2027 · 26 e 27 de junho', 'Ingressos da 8ª Canindé Expo Tattoo: sábado, domingo ou passaporte, com meia-entrada. Pague no Pix ou no cartão e receba o ingresso com QR Code na hora.', 'ingressos.html') + f"""
<main class="noite">
<section class="pg-cab" style="padding-bottom:40px"><div class="wrap"><span class="chip"><i></i>Visitante · 26 e 27 de junho</span><h1>Ingressos da <em>8ª edição</em></h1><p>Dois dias de tatuagem, concurso ao vivo e premiação no palco do Jardineira Park. Pague no Pix ou no cartão e receba o ingresso com QR Code na hora.</p></div></section>
<section class="wrap ck ig">
<div class="painel" id="ig-esq"><div class="ig-carrega"><span class="prazo"><i></i>Carregando a venda de ingressos</span></div></div>
<aside class="painel resumo" id="ig-res"><span class="rot">Seu pedido</span><div class="tit"><h3>Ingressos</h3><span class="tag" id="ig-lote">8ª edição</span></div><p class="loc">Jardineira Park Hotel · Canindé-CE</p>
<ul class="ig-itens" id="ig-itens"><li class="vazio">Nenhum ingresso escolhido.</li></ul>
<div class="contas"><div class="ln total"><span>Total:</span><b id="ig-tot">R$ 0,00</b></div></div>
<ul class="inclui"><li>Ingresso digital com QR Code, um por pessoa</li><li>Entrada pelo QR na portaria, no celular ou impresso</li><li>Meia-entrada com documento na entrada</li></ul></aside>
</section>
<section class="wrap ig-meus" id="meus"><div class="painel"><div><span class="etapa">Já comprou?</span><h2>Meus ingressos</h2><p class="sub">Digite o e-mail da compra e o código do pedido para abrir os ingressos de novo, em qualquer aparelho.</p></div>
<form id="ig-busca" novalidate><div class="campo"><label class="lbl">E-mail</label><input name="email" type="email" autocomplete="email" placeholder="voce@email.com"></div><div class="campo"><label class="lbl">Código do pedido</label><input name="cod" placeholder="ING8-XXXXXXXX" autocapitalize="characters" autocomplete="off"></div><button class="btn btn-ouro">Abrir ingressos <span aria-hidden="true">→</span></button><p class="erro-geral" id="ig-busca-erro"></p></form></div></section>
</main>
""" + foot(f'<script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"></script><script src="js/pix.js?v={V}"></script><script src="js/ingressos.js?v={V}"></script>')

# ---------------- PORTAL ----------------
PAGES['portal.html'] = head('Portal do Expositor · Canindé Expo Tattoo 2027', 'Acompanhe a sua reserva de estande.', 'portal.html') + f'''
<main class="portal">
<div class="lado-a"><span class="rot">Portal exclusivo · expositores</span><h1 style="margin-top:14px">Seu estande,<br><em>na palma da mão.</em></h1><p class="muted" style="max-width:420px;margin-top:14px">Veja o estande reservado, o status do pagamento, as parcelas e as orientações de credenciamento.</p>
<ul><li><b>Status da reserva</b>Pago, sinal ou aguardando, em tempo real.</li><li><b>Credenciamento</b>Quantas credenciais o seu espaço dá direito.</li><li><b>Parcelas</b>Vencimentos e o Pix de cada parcela.</li></ul></div>
<div class="lado-b"><form id="pt-form" novalidate><span class="etapa">Entrar no portal</span><h2 style="font-size:26px;color:#f3ead2;margin:8px 0 18px">Acesse com o e-mail da reserva</h2>
<div class="campo" style="margin-bottom:14px"><label class="lbl">E-mail</label><input name="email" type="email" placeholder="contato@estudio.com.br" autocomplete="email"></div>
<div class="campo" style="margin-bottom:18px"><label class="lbl">Código do pedido</label><input name="cod" placeholder="CET8-XXXXXXXX" autocapitalize="characters" autocomplete="off"></div>
<button class="btn-ck">Acessar meu painel</button><p class="sub" style="margin-top:14px;font-size:13px">O código aparece na tela de confirmação do pagamento. Perdeu? <a class="link-seta" href="{ZAP}?text=Perdi%20o%20c%C3%B3digo%20da%20minha%20reserva" target="_blank" rel="noopener">Fale no WhatsApp</a></p><div id="pt-res"></div></form></div>
</main>
''' + foot(f'<script src="js/portal.js?v={V}"></script>')

# ---------------- DIVULGAÇÃO (link pessoal enviado pela organização) ----------------
UFS = 'AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO'.split()
ESTILOS = ['Realismo preto e cinza', 'Realismo colorido', 'Blackwork', 'Old school', 'Neotradicional', 'Oriental', 'Fine line', 'Geek / anime', 'Pontilhismo', 'Lettering', 'Aquarela', 'Autoral']
PAGES['divulgacao.html'] = head('Divulgação oficial · Canindé Expo Tattoo 2027', 'Envie sua foto e seus trabalhos para o post oficial de confirmados da 8ª Canindé Expo Tattoo.', 'divulgacao.html').replace('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex, nofollow">') + f"""
<main class="noite dv">
<section class="pg-cab" style="padding-bottom:40px"><div class="wrap"><span class="chip"><i></i>Divulgação oficial · 8ª edição</span><h1 id="dv-tit">Seu cartaz de <em>confirmado</em></h1><p id="dv-sub">Envie seu retrato e os seus melhores trabalhos, enquadre na moldura oficial e confira a legenda do carrossel que vai ao ar no Instagram <b>@caninde_expotattoo2026</b>, em collab com você.</p></div></section>
<section class="wrap" id="dv-aviso" hidden><div class="painel dv-msg"><h2>Carregando</h2><p></p></div></section>
<section class="wrap dv-grade" id="dv-app" hidden>
<form class="dv-form" id="dv-form" novalidate>
<div class="painel"><span class="etapa">1 · Seus dados</span>
<div class="campos">
<div class="campo"><label class="lbl" for="dv-nome">Nome artístico <em>*</em></label><input id="dv-nome" name="nome" maxlength="40" placeholder="Como vai no cartaz"></div>
<div class="campo"><label class="lbl" for="dv-ig">Instagram (para o collab) <em>*</em></label><input id="dv-ig" name="instagram" maxlength="40" placeholder="@seuinstagram" autocapitalize="none" autocomplete="off"></div>
<div class="campo"><label class="lbl" for="dv-cidade">Cidade <em>*</em></label><input id="dv-cidade" name="cidade" maxlength="40" placeholder="Ex.: Fortaleza"></div>
<div class="campo"><label class="lbl" for="dv-uf">UF <em>*</em></label><select id="dv-uf" name="uf">{''.join(f'<option{" selected" if u == "CE" else ""}>{u}</option>' for u in UFS)}</select></div>
<div class="campo"><label class="lbl" for="dv-gen">Como referir na legenda</label><select id="dv-gen" name="genero"><option value="ELE">Ele · tatuador</option><option value="ELA">Ela · tatuadora</option><option value="ESTUDIO">Estúdio · coletivo</option></select></div>
<div class="campo"><label class="lbl" for="dv-est">Estúdio (opcional)</label><input id="dv-est" name="estudio" maxlength="60" placeholder="Nome do estúdio"></div>
<div class="campo cheio"><label class="lbl" for="dv-estilos">Estilos principais</label><input id="dv-estilos" name="estilos" maxlength="160" placeholder="Ex.: Realismo preto e cinza · Oriental"><div class="dv-chips">{''.join(f'<button type="button" data-estilo="{e}">+ {e}</button>' for e in ESTILOS)}</div></div>
<div class="campo cheio"><label class="lbl" for="dv-apres">Breve apresentação ou prêmios (opcional)</label><textarea id="dv-apres" name="apresentacao" maxlength="400" rows="3" placeholder="Ex.: Tatuador há 8 anos, premiado em convenções do Nordeste."></textarea></div>
</div></div>

<div class="painel"><span class="etapa">2 · Retrato (lâmina 1, a capa)</span><p class="sub">Uma foto sua nítida, com o rosto visível. Arraste a foto no cartaz para enquadrar e use o zoom.</p>
<label class="dv-arq"><input type="file" id="dv-foto" accept="image/jpeg,image/png,image/webp,image/heic,image/*"><span>Escolher foto</span><small id="dv-foto-nome">Nenhuma foto escolhida</small></label>
<div class="dv-zoom" id="dv-zoom-box" hidden><span>Zoom</span><input type="range" id="dv-zoom" min="1" max="3" step="0.01" value="1"><button type="button" class="btn-txt" id="dv-centro">Centralizar</button></div>
</div>

<div class="painel"><span class="etapa">3 · Seus melhores trabalhos (<b id="dv-n">0</b>/6)</span><p class="sub">De 2 a 5 fotos limpas, uma tatuagem por foto (máximo 6). Cada uma vira uma lâmina vertical 9:16: arraste para enquadrar e mude a ordem nas setas.</p>
<label class="dv-arq"><input type="file" id="dv-obras" accept="image/jpeg,image/png,image/webp,image/heic,image/*" multiple><span>Adicionar fotos</span><small>JPG, PNG ou WebP</small></label>
<div class="dv-obras" id="dv-lista"></div>
</div>

<div class="painel"><span class="etapa">4 · Legenda do post</span><p class="sub">Montada com os seus dados. Pode ajustar o texto antes de enviar.</p>
<textarea id="dv-leg" rows="14" maxlength="2200"></textarea><button type="button" class="btn-txt" id="dv-leg-refaz">Refazer a legenda com os dados</button></div>

<div class="painel"><label class="aceite"><input type="checkbox" id="dv-ok"><span>Autorizo o uso destas imagens na divulgação oficial da Canindé Expo Tattoo 2027 e o convite de collab no Instagram pelo perfil @caninde_expotattoo2026.</span></label>
<p class="erro-geral" id="dv-erro"></p><button class="btn-ck" id="dv-btn">Enviar material →</button>
<p class="sub" style="margin-top:12px;font-size:13px">Dúvidas? <a class="link-seta" href="{ZAP}" target="_blank" rel="noopener">Fale com a organização no WhatsApp</a></p></div>
</form>
<aside class="dv-prev"><div class="dv-cola"><span class="rot">Prévia ao vivo · cartaz 9:16</span><canvas id="dv-cartaz" width="1080" height="1920" aria-label="Prévia do cartaz"></canvas><p class="dv-dica" id="dv-dica">Escolha a sua foto para ver o cartaz.</p></div></aside>
</section>
</main>
""" + foot(f'<script src="js/divulgacao.js?v={V}"></script>')

# ---------------- LEGAIS ----------------
def legal(arq, tit, desc, corpo):
    PAGES[arq] = head(f'{tit} · Canindé Expo Tattoo', desc, '') + f'<main class="noite"><section class="pg-cab"><div class="wrap"><h1>{tit}</h1></div></section><section class="wrap legal"><div class="painel"><p class="minuta">Minuta para revisão da organização antes de ir ao ar.</p>{corpo}</div></section></main>' + foot()

legal('contrato.html', 'Contrato do Expositor', 'Condições de cessão de espaço para expositor.', '''
<h2>1. Partes</h2><p>De um lado, a organização da Canindé Expo Tattoo: Francisco Erivane Uchoa Rodrigues (Ralado Tattoo Studio), CNPJ 70.340.914/0001-87, Av. Presidente Geisel, 1953, Canindé-CE. De outro, o expositor titular identificado no checkout.</p>
<h2>2. Objeto</h2><p>Cessão de um estande modular de 3 × 2 m (estande completo) ou de uma das 2 vagas de um estande (vaga individual) na 8ª Canindé Expo Tattoo, em 26 e 27 de junho de 2027, no Jardineira Park Hotel, BR-020, Km 305, Jubaia, Canindé-CE.</p>
<h2>3. Credenciais</h2><ul><li>Estande completo: 2 credenciais oficiais de tatuador.</li><li>Vaga individual: 1 credencial oficial de tatuador.</li><li>A credencial e a pulseira são obrigatórias para tatuar e para concorrer no concurso.</li></ul>
<h2>4. Valores e pagamento</h2><ul><li>Valores por setor e por lote, conforme a tabela publicada no site no dia da reserva. Estandes 01 a 21: área aberta. Estandes 22 a 31: área climatizada.</li><li>Pix à vista com 5% de desconto.</li><li>Entrada no Pix em até 24h e mais 3 parcelas mensais no Pix, com 10% de acréscimo, disponível para reservas até 09/03/2027.</li><li>Cartão de crédito à vista ou em até 4x pelo Mercado Pago, com 10% de acréscimo. Juros do parcelamento no cartão, quando houver, são cobrados pelo Mercado Pago.</li><li>No parcelado, todas as parcelas devem estar quitadas até 10/06/2027.</li></ul>
<h2>5. Prazos de reserva</h2><p>A reserva fica travada no croqui por 24h (Pix) ou 48h (cartão). Sem pagamento no prazo, o espaço volta a ficar disponível.</p>
<h2>6. Cancelamento e transferência</h2><p>Política de cancelamento, reembolso e transferência de titularidade a definir pela organização.</p>
<h2>7. Biossegurança</h2><p>O expositor segue as normas sanitárias vigentes, com material descartável e descarte correto de resíduos.</p>
<h2>8. Mudança de data</h2><p>Se o evento mudar de data, as reservas pagas continuam válidas para a nova data.</p>''')
legal('privacidade.html', 'Política de Privacidade', 'Como tratamos os seus dados.', '''
<h2>Quem trata os dados</h2><p>A organização da Canindé Expo Tattoo: Francisco Erivane Uchoa Rodrigues (Ralado Tattoo Studio), CNPJ 70.340.914/0001-87, Av. Presidente Geisel, 1953, Canindé-CE.</p>
<h2>Quais dados pedimos</h2><p>Nome, documento (CPF, CNPJ ou passaporte), e-mail, WhatsApp, cidade e UF do expositor titular, só para o contrato, a credencial e o contato sobre a reserva.</p><p>Na compra de ingressos: nome, CPF, e-mail e WhatsApp de quem compra, só para emitir os ingressos, processar o pagamento e falar sobre o pedido.</p>
<h2>Com quem compartilhamos</h2><p>Com o meio de pagamento (Mercado Pago e o banco do Pix), apenas para processar a cobrança.</p>
<h2>Cookies</h2><p>O site não usa rastreadores de anúncio. Guardamos no seu navegador só o estande escolhido, o pedido e a sua escolha sobre cookies.</p>
<h2>Seus direitos (LGPD)</h2><p>Você pode pedir acesso, correção ou exclusão dos seus dados pelo WhatsApp (85) 99834-6964.</p>''')
legal('termos.html', 'Termos de Uso', 'Termos de uso do site.', '''
<h2>Uso do site</h2><p>O site serve para informar sobre a Canindé Expo Tattoo, reservar estandes e vender ingressos. Organização: Francisco Erivane Uchoa Rodrigues (Ralado Tattoo Studio), CNPJ 70.340.914/0001-87.</p>
<h2>Disponibilidade</h2><p>Os estandes estão sujeitos à disponibilidade no croqui no momento do envio. Se dois pedidos chegarem ao mesmo tempo, vale o primeiro confirmado.</p>
<h2>Ingressos de visitante</h2><p>Cada ingresso dá direito a uma entrada nos dias indicados nele e vale uma única vez: o QR Code é lido na portaria. Guarde o seu ingresso e não divulgue o QR, porque quem apresentar primeiro entra.</p><p>A meia-entrada vale para quem tem o direito previsto em lei (estudantes, pessoas com deficiência e acompanhante, jovens de baixa renda com ID Jovem e pessoas com 60 anos ou mais). O documento que comprova o direito é pedido na entrada; sem ele, é preciso completar o valor da inteira.</p><p>Compra pela internet: você pode desistir em até 7 dias depois da compra, desde que antes do evento, e recebe o valor de volta pelo mesmo meio de pagamento. Peça pelo WhatsApp da organização com o código do pedido.</p><p>Os preços seguem o lote vigente no momento da compra. O pedido no Pix fica reservado por 2 horas e no cartão por 24 horas; sem pagamento no prazo, é cancelado.</p>
<h2>Imagens</h2><p>As artes e fotos são da Canindé Expo Tattoo e dos artistas participantes.</p>''')

import re
def curta(k): return '/' if k == 'index.html' else '/' + k[:-5]
def dominio(k, v):
    # links internos sem .html (o Cloudflare Pages manda 308 de /x.html para /x; o Google acusa "página com redirecionamento")
    v = re.sub(r'href="([a-z]+)\.html', lambda m: 'href="' + curta(m.group(1) + '.html'), v)
    url = DOMINIO + curta(k)
    rob = '<meta name="robots" content="noindex, nofollow">' if k in FECHADAS else f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">'
    v = re.sub(r'<meta name="robots" content="[^"]*">', rob, v, count=1)
    v = v.replace('content="img/og.jpg"', f'content="{DOMINIO}/img/og.jpg"', 1)
    # o Cloudflare troca e-mails por /cdn-cgi/l/email-protection (404 no Google): desligado na página toda
    v = v.replace('<body>', '<body>\n<!--email_off-->', 1).replace('</body>', '<!--/email_off-->\n</body>', 1)
    return v

os.makedirs('.', exist_ok=True)
for k, v in PAGES.items():
    if k in PG_FOTO: v = v.replace('class="pg-cab"', f'class="pg-cab f-{PG_FOTO[k]}"', 1)
    v = dominio(k, leve(v))
    io.open(k, 'w', encoding='utf-8', newline='\n').write(v)
abertas = [k for k in PAGES if k not in FECHADAS]
ordem = ['index.html', 'croqui.html', 'expositores.html', 'ingressos.html', 'concurso.html', 'historia.html', 'contato.html']
abertas.sort(key=lambda k: ordem.index(k) if k in ordem else 99)
io.open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMINIO}{curta(k)}</loc></url>\n' for k in abertas) + '</urlset>\n')
io.open('robots.txt', 'w', encoding='utf-8', newline='\n').write(f'User-agent: *\nAllow: /\nDisallow: /checkout\nDisallow: /portal\nDisallow: /divulgacao\n\nSitemap: {DOMINIO}/sitemap.xml\n')
print('ok', len(PAGES), 'páginas')
