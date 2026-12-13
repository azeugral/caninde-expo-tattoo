// Divulgação oficial: link pessoal (divulgacao.html?c=TOKEN) enviado pela organização.
// O cartaz é montado aqui mesmo, num canvas, na moldura oficial (img/divulgacao). As lâminas saem em 1080x1350 (4:5, feed e stories)
// e vão para o servidor da LRGZ, que entrega o carrossel pronto no painel do Ralado.
(function () {
  const $ = s => document.querySelector(s);
  const API = (/^(localhost|127\.)/.test(location.hostname) ? 'http://localhost:8787' : 'https://pagar.lrgz.com.br') + '/api/expo/caninde-2027';
  const QS = new URLSearchParams(location.search);
  const token = QS.get('c') || '';
  // ?exemplo=artista|especial|jurado|colaborador: demonstração para a organização mostrar (não envia nada)
  const EXEMPLO = QS.has('exemplo') ? (['artista', 'especial', 'jurado', 'colaborador'].includes(QS.get('exemplo')) ? QS.get('exemplo') : 'artista') : '';
  const app = $('#dv-app'), aviso = $('#dv-aviso');
  const F = $('#dv-form');
  const cv = $('#dv-cartaz'), cx = cv.getContext('2d');
  const W = 1080, H = 1350, OUT_W = 1080, OUT_H = 1350;
  let JAN = { x: 229, y: 351, w: 626, h: 956 };                    // janela da foto (vem do geo; a fita cobre a borda de baixo)
  const DATA = '26 E 27 DE JUNHO · CANINDÉ-CE · 2027';      // na barra de pergaminho
  const FITA = { especial: 'PRESENÇA ESPECIAL', jurado: ['JURADO CONFIRMADO', 'JURADA CONFIRMADA'], colaborador: 'COLABORADOR' };
  const TOPO_LEG = { artista: '🔥 ARTISTA CONFIRMADO', especial: '⭐ PRESENÇA ESPECIAL', jurado: '⚖️ JURADO CONFIRMADO', colaborador: '🤝 COLABORADOR CONFIRMADO' };
  const GEN = { ELE: { o: 'o', dele: 'dele', bem: 'bem-vindo', ju: 'jurado', conf: 'confirmado' }, ELA: { o: 'a', dele: 'dela', bem: 'bem-vinda', ju: 'jurada', conf: 'confirmada' }, ESTUDIO: { o: 'o', dele: 'do estúdio', bem: 'bem-vindos', ju: 'jurado', conf: 'confirmado' } };

  let info = null, geo = null, molduras = {}, bandeiras = {};
  const foto = { img: null, z: 1, ox: 0, oy: 0 };           // ox/oy: deslocamento em fração da janela
  let obras = [];                                          // {img, z, ox, oy, cv}
  let legendaEditada = false;

  const carregar = src => new Promise((ok, erro) => { const i = new Image(); i.onload = () => ok(i); i.onerror = erro; i.src = src; });
  const esc = s => String(s ?? '').replace(/[&<>"']/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));

  function msg(tit, txt, html) {
    app.hidden = true; aviso.hidden = false;
    aviso.querySelector('h2').textContent = tit;
    aviso.querySelector('p').innerHTML = txt;
    if (html) aviso.querySelector('.dv-msg').insertAdjacentHTML('beforeend', html);
  }

  // ---------------- leitura das imagens (respeita a rotação da câmera) ----------------
  async function lerImagem(file) {
    try { return await createImageBitmap(file, { imageOrientation: 'from-image' }) } catch (e) { /* sem suporte: tenta como <img> */ }
    const url = URL.createObjectURL(file);
    try { return await carregar(url) } finally { setTimeout(() => URL.revokeObjectURL(url), 5000) }
  }

  // ---------------- enquadramento (cobre a área, arrasta e dá zoom) ----------------
  function caixa(img, z, ox, oy, w, h) {
    const iw = img.width, ih = img.height;
    const s = Math.max(w / iw, h / ih) * z;
    const dw = iw * s, dh = ih * s;
    const mx = (dw - w) / 2, my = (dh - h) / 2;
    const x = (w - dw) / 2 + Math.max(-mx, Math.min(mx, ox * w));
    const y = (h - dh) / 2 + Math.max(-my, Math.min(my, oy * h));
    return { x, y, dw, dh, mx: mx / w, my: my / h };
  }
  function prender(o, w, h) { const c = caixa(o.img, o.z, o.ox, o.oy, w, h); o.ox = Math.max(-c.mx, Math.min(c.mx, o.ox)); o.oy = Math.max(-c.my, Math.min(c.my, o.oy)) }
  function arrastavel(el, o, w, h, depois) {
    let ini = null;
    el.addEventListener('pointerdown', e => { if (!o.img) return; ini = { x: e.clientX, y: e.clientY, ox: o.ox, oy: o.oy }; el.setPointerCapture(e.pointerId); el.classList.add('arrasta') });
    el.addEventListener('pointermove', e => {
      if (!ini) return;
      const r = el.getBoundingClientRect(), k = el.width / r.width;
      o.ox = ini.ox + (e.clientX - ini.x) * k / w; o.oy = ini.oy + (e.clientY - ini.y) * k / h;
      prender(o, w, h); depois();
    });
    const fim = () => { ini = null; el.classList.remove('arrasta') };
    el.addEventListener('pointerup', fim); el.addEventListener('pointercancel', fim);
  }

  // ---------------- cartaz ----------------
  const poli = (k, x) => k[0] * x * x + k[1] * x + k[2];
  // mesmo desenho da faixa original "PRESENÇA CONFIRMADA": Bitter Black condensada, letra a letra sobre a curva
  // da linha de base da faixa (medida na arte), centrada no meio das letras originais
  function textoNaFita(c, txt) {
    const f = geo.fita, cx = (f.x0 + f.x1) / 2, max = (f.x1 - f.x0) + 4;
    let tam = Math.round(f.altura / 0.6), sx = 0.64;
    const esp = ch => ch === ' ' ? tam * 0.16 : tam * 0.045;
    const larg = () => { c.font = `900 ${tam}px Fita`; return [...txt].reduce((s, ch) => s + c.measureText(ch).width * sx + esp(ch), 0) - esp('x') };
    while (larg() > max && sx > 0.5) sx -= 0.01;
    while (larg() > max && tam > 30) tam -= 2;
    let x = cx - larg() / 2;
    c.fillStyle = '#1f0c02'; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    for (const ch of txt) {
      const wch = c.measureText(ch).width * sx, mx = x + wch / 2;
      const ang = Math.atan(2 * f.base[0] * mx + f.base[1]);
      c.save(); c.translate(mx, poli(f.base, mx) + 2); c.rotate(ang); c.scale(sx, 1); c.fillText(ch, 0, 0); c.restore();
      x += wch + esp(ch);
    }
  }
  function ajustar(c, txt, fonte, max, tam) { do { c.font = fonte.replace('#', tam) } while (c.measureText(txt).width > max && (tam -= 2) > 20); return tam }
  function espacado(c, txt, esp) { return [...txt].reduce((s, ch) => s + c.measureText(ch).width + esp, -esp) }
  function escreverEspacado(c, txt, x, y, esp) { for (const ch of txt) { c.fillText(ch, x, y); x += c.measureText(ch).width + esp } }

  function desenhar(c, escala) {
    c.setTransform(escala, 0, 0, escala, 0, 0);
    c.fillStyle = '#05080a'; c.fillRect(0, 0, W, H);
    if (foto.img) {
      const b = caixa(foto.img, foto.z, foto.ox, foto.oy, JAN.w, JAN.h);
      c.save(); c.beginPath(); c.rect(JAN.x, JAN.y, JAN.w, JAN.h); c.clip();
      c.drawImage(foto.img, JAN.x + b.x, JAN.y + b.y, b.dw, b.dh); c.restore();
    } else {
      c.fillStyle = '#0d1a1d'; c.fillRect(JAN.x, JAN.y, JAN.w, JAN.h);
      c.fillStyle = 'rgba(233,220,181,.55)'; c.font = '600 30px Oswald'; c.textAlign = 'center'; c.fillText('SUA FOTO AQUI', JAN.x + JAN.w / 2, JAN.y + JAN.h / 2 - 20);
    }
    const tipo = info?.tipo || 'artista';
    c.drawImage(tipo === 'artista' ? molduras.cheia : molduras.fita, 0, 0, W, H);
    if (tipo !== 'artista') { const t = FITA[tipo]; textoNaFita(c, Array.isArray(t) ? t[F.genero.value === 'ELA' ? 1 : 0] : t) }

    // painel escuro: nome (dourado), @ do Instagram (collab) e cidade • UF com a bandeira
    const P = geo.painel, B = geo.barra, mx = (P.x0 + P.x1) / 2, k = geo.escala || 1;
    const nome = (F.nome.value.trim() || info?.nome || 'SEU NOME').toUpperCase();
    c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    const yN = P.y0 + 64 * k;
    const tam = ajustar(c, nome, '#px Sancreek', P.x1 - P.x0 - 80 * k, Math.round(56 * k));
    const g = c.createLinearGradient(0, yN - tam, 0, yN);
    g.addColorStop(0, '#fff1b8'); g.addColorStop(.45, '#e9b94a'); g.addColorStop(1, '#a8701f');
    c.lineJoin = 'round'; c.lineWidth = 5 * k; c.strokeStyle = 'rgba(0,0,0,.75)'; c.strokeText(nome, mx, yN);
    c.fillStyle = g; c.fillText(nome, mx, yN);

    const arroba = '@' + (F.instagram.value.trim().replace(/^@+/, '').replace(/\s+/g, '').toLowerCase() || 'seuinstagram');
    const yA = P.y0 + 101 * k;
    ajustar(c, arroba, '600 #px Oswald', P.x1 - P.x0 - 160 * k, Math.round(31 * k));
    c.fillStyle = '#f2cd73'; c.fillText(arroba, mx, yA);

    const cid = `${(F.cidade.value.trim() || 'CIDADE').toUpperCase()} • ${F.uf.value}`;
    const esp = 2 * k, yC = P.y1 - 17 * k;
    ajustar(c, cid, '500 #px Oswald', P.x1 - P.x0 - 220 * k, Math.round(25 * k));
    const band = bandeiras[F.uf.value];
    const bh = 26 * k, bw = band ? bh * 1.5 : 0, gap = band ? 10 * k : 0;
    const tw = espacado(c, cid, esp), x0 = mx - (bw + gap + tw) / 2;
    if (band) { c.fillStyle = '#c9a24a'; c.fillRect(x0 - 1, yC - bh - 1 + 2 * k, bw + 2, bh + 2); c.drawImage(band, x0, yC - bh + 2 * k, bw, bh) }
    c.fillStyle = '#d9cfb3'; c.textAlign = 'left'; escreverEspacado(c, cid, x0 + bw + gap, yC, esp);

    // data na barra de pergaminho
    c.textAlign = 'center'; c.fillStyle = '#2a1906';
    const td = ajustar(c, DATA, '#px Sancreek', B.x1 - B.x0 - 90 * k, Math.round(40 * k));
    c.font = `${td}px Sancreek`;
    c.fillText(DATA, (B.x0 + B.x1) / 2, (B.y0 + B.y1) / 2 + td * 0.36);
    c.setTransform(1, 0, 0, 1, 0, 0);
  }
  const redesenhar = () => { desenhar(cx, 1) };

  // ---------------- trabalhos ----------------
  function desenharObra(o, c, w, h) {
    const b = caixa(o.img, o.z, o.ox, o.oy, w, h);
    c.fillStyle = '#000'; c.fillRect(0, 0, w, h);
    c.drawImage(o.img, b.x, b.y, b.dw, b.dh);
  }
  function listarObras() {
    const L = $('#dv-lista'); L.innerHTML = '';
    $('#dv-n').textContent = obras.length;
    obras.forEach((o, i) => {
      const d = document.createElement('div'); d.className = 'dv-obra';
      d.innerHTML = `<div class="ln"><span>LÂMINA ${String(i + 2).padStart(2, '0')}</span><div><button type="button" data-a="esq" aria-label="Mover para antes">‹</button><button type="button" data-a="dir" aria-label="Mover para depois">›</button><button type="button" data-a="tira" aria-label="Remover">×</button></div></div>`;
      const c = document.createElement('canvas'); c.width = 432; c.height = 540; d.insertBefore(c, d.firstChild);
      const z = document.createElement('input'); z.type = 'range'; z.min = 1; z.max = 3; z.step = .01; z.value = o.z; z.setAttribute('aria-label', 'Zoom');
      d.appendChild(z);
      const pinta = () => desenharObra(o, c.getContext('2d'), 432, 540);
      arrastavel(c, o, 432, 540, pinta);
      z.addEventListener('input', () => { o.z = +z.value; prender(o, 432, 540); pinta() });
      d.querySelector('[data-a=esq]').onclick = () => { if (i) { [obras[i - 1], obras[i]] = [obras[i], obras[i - 1]]; listarObras(); legenda() } };
      d.querySelector('[data-a=dir]').onclick = () => { if (i < obras.length - 1) { [obras[i + 1], obras[i]] = [obras[i], obras[i + 1]]; listarObras(); legenda() } };
      d.querySelector('[data-a=tira]').onclick = () => { obras.splice(i, 1); listarObras(); legenda() };
      L.appendChild(d); pinta();
    });
  }

  // ---------------- legenda ----------------
  function montarLegenda() {
    const g = GEN[F.genero.value] || GEN.ELE;
    const ig = '@' + (F.instagram.value.trim().replace(/^@+/, '') || 'seuinstagram');
    const cidade = F.cidade.value.trim() || 'sua cidade', uf = F.uf.value;
    const tipo = info?.tipo || 'artista';
    let topo = TOPO_LEG[tipo];
    if (tipo === 'jurado' && F.genero.value === 'ELA') topo = '⚖️ JURADA CONFIRMADA';
    const L = [topo, ''];
    if (tipo === 'jurado') L.push(`Diretamente de ${cidade} • ${uf}, ${ig} é ${g.ju} da 8ª Expo Tattoo Canindé e vai avaliar as 24 categorias do concurso.`);
    else if (tipo === 'colaborador') L.push(`Diretamente de ${cidade} • ${uf}, ${ig} está com a gente na 8ª Expo Tattoo Canindé.`);
    else L.push(`Diretamente de ${cidade} • ${uf}, ${ig} estará na Expo Tattoo Canindé 2027${tipo === 'especial' ? ' como presença especial' : ''}.`);
    const est = F.estudio.value.trim(), estilos = F.estilos.value.trim(), apres = F.apresentacao.value.trim();
    if (apres) L.push('', apres);
    if (estilos || est) L.push('', [estilos && `Estilos: ${estilos}`, est && `Estúdio: ${est}`].filter(Boolean).join(' · '));
    L.push('', 'Nos dias 26 e 27 de junho, no Jardineira Park, Canindé será o ponto de encontro dos maiores talentos da tatuagem.');
    if (obras.length) L.push('', `Arrasta pro lado e confere o trabalho ${g.dele} 👉`);
    L.push('', `Seja ${g.bem}! ⚡`, '', '📍 Jardineira Park Hotel · Canindé-CE', '🎟️ Estandes e ingressos: link na bio', '', '#ExpoTattooCaninde #ExpoTattooCeara #TattooBrasil #CanindeCE');
    return L.join('\n');
  }
  function legenda() { if (!legendaEditada) $('#dv-leg').value = montarLegenda() }

  // ---------------- envio ----------------
  function erro(t) { const e = $('#dv-erro'); e.textContent = t; e.style.display = t ? 'block' : 'none'; if (t) e.scrollIntoView({ block: 'center', behavior: 'smooth' }) }
  function exportar(pinta) {
    const c = document.createElement('canvas'); c.width = OUT_W; c.height = OUT_H;
    pinta(c.getContext('2d')); return c.toDataURL('image/jpeg', .9);
  }
  async function enviar(e) {
    if (info && info.exemplo) { e.preventDefault(); return }
    e.preventDefault(); erro('');
    const ig = F.instagram.value.trim().replace(/^@+/, '');
    if (!F.nome.value.trim()) return erro('Escreva o seu nome artístico.');
    if (!/^[A-Za-z0-9._]{1,30}$/.test(ig)) return erro('Escreva o seu @ do Instagram (só letras, números, ponto e _).');
    if (!F.cidade.value.trim()) return erro('Escreva a sua cidade.');
    if (!foto.img) return erro('Escolha o seu retrato para a capa.');
    if (!obras.length) return erro('Adicione pelo menos uma foto de trabalho.');
    if (!$('#dv-ok').checked) return erro('Marque a autorização de uso das imagens.');
    const btn = $('#dv-btn'); btn.disabled = true; btn.textContent = 'Montando as lâminas…';
    try {
      const arquivos = [exportar(c => desenhar(c, OUT_W / W))];
      for (const o of obras) arquivos.push(exportar(c => desenharObra(o, c, OUT_W, OUT_H)));
      btn.textContent = 'Enviando…';
      const dados = { nome: F.nome.value.trim(), instagram: ig, cidade: F.cidade.value.trim(), uf: F.uf.value, genero: F.genero.value, estudio: F.estudio.value.trim(), estilos: F.estilos.value.trim(), apresentacao: F.apresentacao.value.trim() };
      const r = await fetch(`${API}/divulgacao/${encodeURIComponent(token)}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ dados, legenda: $('#dv-leg').value, arquivos, autorizo: true }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.erro || 'Não foi possível enviar agora. Tente de novo.');
      msg('Material enviado!', `Obrigado, ${esc(dados.nome)}. A organização recebeu o seu carrossel e vai postar no Instagram <b>@caninde_expotattoo2026</b> com convite de collab para <b>@${esc(ig)}</b>. É só aceitar quando chegar.<br><br>Se quiser trocar alguma foto antes da postagem, abra este mesmo link e envie de novo.`,
        `<div class="dv-ok-grade">${arquivos.map(a => `<img src="${a}" alt="">`).join('')}</div>`);
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (x) { erro(x.message) } finally { btn.disabled = false; btn.textContent = 'Enviar material →' }
  }

  // ---------------- início ----------------
  async function iniciar() {
    if (!EXEMPLO && !/^[A-Za-z0-9_-]{20,40}$/.test(token)) return msg('Link incompleto', 'Abra o link exatamente como a organização mandou. Se não funcionar, peça um novo no WhatsApp.');
    msg('Carregando', 'Preparando a moldura oficial…');
    try {
      const [r, g, cheia, fita] = await Promise.all([
        EXEMPLO ? { tipo: EXEMPLO, nome: '', dados: {}, status: 'aguardando', exemplo: true } : fetch(`${API}/divulgacao/${encodeURIComponent(token)}`, { cache: 'no-store' }).then(async x => { const j = await x.json().catch(() => ({})); if (!x.ok) throw new Error(j.erro || 'Link inválido.'); return j }),
        fetch('img/divulgacao/geo-feed.json').then(x => x.json()),
        carregar('img/divulgacao/moldura-feed.webp'), carregar('img/divulgacao/moldura-feed-fita.webp'),
        document.fonts.load('60px Sancreek'), document.fonts.load('900 60px Fita'), document.fonts.load('600 28px Oswald'),
      ]);
      info = r; geo = g; JAN = g.janela; molduras = { cheia, fita };
    } catch (x) { return msg('Link indisponível', esc(x.message)) }
    if (info.status === 'postado') return msg('Já está no ar!', 'O seu material já foi postado no Instagram oficial. Obrigado por fazer parte da 8ª Canindé Expo Tattoo! Para trocar alguma coisa, fale com a organização.');

    aviso.hidden = true; app.hidden = false;
    const rot = { artista: 'artista confirmado', especial: 'presença especial', jurado: 'jurado confirmado', colaborador: 'colaborador' }[info.tipo] || 'confirmado';
    $('#dv-tit').innerHTML = `Seu cartaz de <em>${esc(rot)}</em>`;
    if (info.exemplo) {
      const nomes = { artista: 'Artista', especial: 'Presença especial', jurado: 'Jurado', colaborador: 'Colaborador' };
      $('#dv-tit').insertAdjacentHTML('beforebegin', `<div class="dv-exemplo"><b>Exemplo</b> · cada convidado recebe um link pessoal; aqui é só para ver. Tipo de cartaz:<div class="dv-tipos">${Object.entries(nomes).map(([k, v]) => `<a href="?exemplo=${k}"${k === info.tipo ? ' class="on" aria-current="true"' : ''}>${v}</a>`).join('')}</div></div>`);
      F.nome.value = 'Seu nome artístico'; F.cidade.value = 'Canindé'; F.uf.value = 'CE';
      const b = F.querySelector('button[type=submit],.btn-ck'); if (b) { b.disabled = true; b.textContent = 'Exemplo: o envio fica no link pessoal'; }
    }
    const d = info.dados || {};
    F.nome.value = d.nome || info.nome || '';
    F.instagram.value = d.instagram ? '@' + d.instagram : '';
    F.cidade.value = d.cidade || ''; if (d.uf) F.uf.value = d.uf;
    if (d.genero) F.genero.value = d.genero;
    F.estudio.value = d.estudio || ''; F.estilos.value = d.estilos || ''; F.apresentacao.value = d.apresentacao || '';
    if (info.enviado) $('#dv-sub').insertAdjacentHTML('beforeend', ' <b>Você já enviou o seu material.</b> Se enviar de novo, ele substitui o anterior.');

    // bandeiras carregam aos poucos (só a escolhida pesa na hora)
    const bandeira = uf => { if (bandeiras[uf] !== undefined) return; bandeiras[uf] = null; carregar(`img/divulgacao/uf/${uf.toLowerCase()}.webp`).then(i => { bandeiras[uf] = i; redesenhar() }).catch(() => {}) };
    bandeira(F.uf.value);

    // no celular a prévia fica logo depois do retrato
    const prev = $('.dv-prev'), mq = matchMedia('(max-width:980px)');
    const posiciona = () => { if (mq.matches) F.children[1].after(prev); else app.appendChild(prev) };
    mq.addEventListener('change', posiciona); posiciona();

    F.addEventListener('input', e => {
      if (e.target.id === 'dv-leg') { legendaEditada = true; return }
      if (e.target.id === 'dv-uf') bandeira(F.uf.value);
      redesenhar(); legenda();
    });
    F.uf.addEventListener('change', () => { bandeira(F.uf.value); redesenhar(); legenda() });
    F.genero.addEventListener('change', () => { redesenhar(); legenda() });
    document.querySelectorAll('[data-estilo]').forEach(b => b.addEventListener('click', () => {
      const atual = F.estilos.value.split('·').map(s => s.trim()).filter(Boolean);
      const e = b.dataset.estilo, i = atual.indexOf(e);
      if (i >= 0) atual.splice(i, 1); else atual.push(e);
      F.estilos.value = atual.join(' · '); b.classList.toggle('on', i < 0); legenda();
    }));
    F.estilos.value.split('·').map(s => s.trim()).forEach(e => { const b = document.querySelector(`[data-estilo="${CSS.escape(e)}"]`); if (b) b.classList.add('on') });

    $('#dv-foto').addEventListener('change', async e => {
      const f = e.target.files[0]; if (!f) return;
      try { foto.img = await lerImagem(f) } catch (x) { return erro('Não consegui abrir essa foto. Envie em JPG ou PNG (no iPhone: Ajustes > Câmera > Formatos > Mais Compatível).') }
      erro(''); foto.z = 1; foto.ox = 0; foto.oy = 0; $('#dv-zoom').value = 1;
      $('#dv-foto-nome').textContent = f.name; $('#dv-zoom-box').hidden = false; $('#dv-dica').textContent = 'Arraste a foto no cartaz para enquadrar.';
      redesenhar();
    });
    $('#dv-zoom').addEventListener('input', e => { foto.z = +e.target.value; prender(foto, JAN.w, JAN.h); redesenhar() });
    $('#dv-centro').addEventListener('click', () => { foto.ox = 0; foto.oy = 0; redesenhar() });
    // arrastar no cartaz: só conta o movimento dentro da janela, em escala do canvas
    arrastavel(cv, foto, JAN.w, JAN.h, redesenhar);

    $('#dv-obras').addEventListener('change', async e => {
      const fs = [...e.target.files].slice(0, 6 - obras.length);
      for (const f of fs) { try { obras.push({ img: await lerImagem(f), z: 1, ox: 0, oy: 0 }) } catch (x) { erro(`Não consegui abrir ${f.name}. Envie em JPG ou PNG.`) } }
      if (e.target.files.length > fs.length) erro('No máximo 6 fotos de trabalho.');
      e.target.value = ''; listarObras(); legenda();
    });
    $('#dv-leg-refaz').addEventListener('click', () => { legendaEditada = false; legenda() });
    F.addEventListener('submit', enviar);

    redesenhar(); legenda();
  }
  iniciar();
})();
