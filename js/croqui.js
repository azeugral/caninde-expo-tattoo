/* croqui interativo: planta oficial, filtros por setor, busca, planta/grade, painel do estande */
Reservas.pronto.then(function () {
  const raiz = document.getElementById('croqui');
  if (!raiz) return;
  const NS = 'http://www.w3.org/2000/svg';
  const svgWrap = raiz.querySelector('.mapa-scroll');
  const det = raiz.querySelector('#detalhe');
  const leg = raiz.querySelector('#legenda');
  const chips = document.querySelector('#chips');
  const busca = document.querySelector('#busca');
  const grade = raiz.querySelector('#grade');
  let filtro = 'todos', sel = null, zoom = 1, modo = 'planta';

  const el = (t, a = {}, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e };
  const tx = (p, x, y, s, t, a = {}) => { const e = el('text', Object.assign({ x, y, 'font-size': s, 'text-anchor': 'middle', 'font-family': 'Archivo, Arial', 'font-weight': 800 }, a), p); e.textContent = t; return e };

  function desenha() {
    svgWrap.innerHTML = '';
    const s = el('svg', { viewBox: '0 0 640 840', role: 'img', 'aria-label': 'Planta do salão com os estandes' }, svgWrap);
    const d = el('defs', {}, s);
    const pt = el('pattern', { id: 'gr', width: 14, height: 14, patternUnits: 'userSpaceOnUse' }, d);
    el('path', { d: 'M14 0H0V14', fill: 'none', stroke: '#c9b88a', 'stroke-width': .5, opacity: .35 }, pt);
    const lg = el('linearGradient', { id: 'pap', x1: 0, y1: 0, x2: 0, y2: 1 }, d);
    el('stop', { offset: 0, 'stop-color': '#efe2c2' }, lg); el('stop', { offset: 1, 'stop-color': '#e2cf9f' }, lg);
    el('rect', { width: 640, height: 840, fill: '#0e0d0c' }, s);
    // salão (pergaminho)
    const sala = 'M30 40H605V585H235V820H30Z';
    el('path', { d: sala, fill: 'url(#pap)' }, s);
    el('path', { d: sala, fill: 'url(#gr)' }, s);
    // paredes com a abertura da entrada
    el('path', { d: 'M30 430V40H605V585H235V820H30V552', fill: 'none', stroke: '#0a1a24', 'stroke-width': 5, 'stroke-linejoin': 'round' }, s);
    el('path', { d: 'M30 430V552', stroke: '#d4a441', 'stroke-width': 5, 'stroke-dasharray': '4 6' }, s);
    tx(s, 16, 491, 12, 'ENTRADA', { fill: '#f0cf7a', transform: 'rotate(-90 16 491)', 'letter-spacing': 2 });
    el('path', { d: 'M22 491h24m-8-6 8 6-8 6', fill: 'none', stroke: '#f0cf7a', 'stroke-width': 2 }, s);
    // corredores
    const cor = (x, y, w, h, t, r) => { el('rect', { x, y, width: w, height: h, fill: '#14110c', opacity: .07, rx: 3 }, s); tx(s, x + w / 2, y + h / 2 + 4, 10, t, Object.assign({ fill: '#7a6237', 'letter-spacing': 3, 'font-weight': 700 }, r ? { transform: `rotate(-90 ${x + w / 2} ${y + h / 2})` } : {}) ) };
    cor(120, 100, 480, 82, 'CORREDOR DO FUNDO');
    cor(60, 300, 470, 72, 'CORREDOR CENTRAL');
    cor(60, 486, 545, 92, 'CORREDOR PRINCIPAL');
    cor(96, 556, 75, 262, 'ACESSO', true);
    // estandes
    ESTANDES.forEach(e => {
      const st = Reservas.status(e.id);
      const S = SETORES[e.setor];
      const g = el('g', { class: 'std ' + (st.s === 'vendido' ? 'vendido' : ''), tabindex: 0, role: 'button', 'aria-label': `Estande ${e.id}, ${S.nome}, ${st.s === 'livre' ? 'disponível' : st.s === 'parcial' ? '1 vaga livre' : 'vendido'}`, 'data-id': e.id }, s);
      let fill = S.cor, stroke = '#0a1a24';
      if (st.s === 'parcial') { fill = '#164e63'; stroke = '#5fd4e6' }
      if (st.s === 'vendido') { fill = '#2a2a2e'; stroke = '#ef4444' }
      el('rect', { x: e.x, y: e.y, width: e.w, height: e.h, rx: 3, fill, stroke, 'stroke-width': 1.6 }, g);
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2;
      const cor = st.s === 'livre' ? (e.setor === 'aberto' ? '#1b1207' : '#fff') : '#f3ead2';
      tx(g, cx, cy + (st.s === 'livre' ? 7 : 2), 20, e.id, { fill: cor, 'font-family': 'Anton, Oswald, Impact, sans-serif', 'font-weight': 400, 'letter-spacing': 0.5 });
      if (st.s === 'parcial') tx(g, cx, cy + 15, 8.5, '1 vaga', { fill: '#a5f3fc', 'font-weight': 700 });
      if (st.s === 'vendido') tx(g, cx, cy + 15, 8, e.setor === 'especial' ? 'reservado' : 'vendido', { fill: '#fca5a5', 'font-weight': 700 });
      g.addEventListener('click', () => escolhe(e.id));
      g.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); escolhe(e.id) } });
    });
    aplicaFiltro();
    s.style.transform = `scale(${zoom})`;
  }

  function desenhaGrade() {
    grade.innerHTML = '';
    ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 0) - (parseInt(b.id) || 0)).forEach(e => {
      const st = Reservas.status(e.id), S = SETORES[e.setor];
      const b = document.createElement('button');
      b.className = 'gstd' + (st.s === 'vendido' ? ' vendido' : '') + (sel === e.id ? ' sel' : '');
      b.dataset.id = e.id;
      b.innerHTML = `<b style="color:${S.cor}">#${e.id}</b><small>${S.nome}</small><small class="${st.s === 'livre' ? 'st-livre' : st.s === 'parcial' ? 'st-parcial' : 'st-vendido'}">${st.s === 'livre' ? 'Disponível' : st.s === 'parcial' ? '1 vaga livre' : e.setor === 'especial' ? 'Reservado' : 'Vendido'}</small>`;
      b.addEventListener('click', () => escolhe(e.id));
      grade.appendChild(b);
    });
    aplicaFiltro();
  }

  function aplicaFiltro() {
    const q = (busca && busca.value || '').trim().replace('#', '').toUpperCase();
    raiz.querySelectorAll('[data-id]').forEach(n => {
      const e = ESTANDES.find(x => x.id === n.dataset.id);
      const ok = (filtro === 'todos' || e.setor === filtro) && (!q || e.id.replace(/^0/, '') === q.replace(/^0/, '') || e.id.startsWith(q));
      n.classList.toggle('dim', !ok);
      if (n.classList.contains('gstd')) n.style.display = ok ? '' : 'none';
      n.classList.toggle('sel', n.dataset.id === sel);
    });
  }

  function escolhe(id) {
    sel = id; aplicaFiltro();
    const e = ESTANDES.find(x => x.id === id), S = SETORES[e.setor], st = Reservas.status(id);
    const P = precoDe(id);
    const stTxt = st.s === 'livre' ? '<span class="status st-livre"><i></i>Disponível</span>' : st.s === 'parcial' ? '<span class="status st-parcial"><i></i>1 vaga livre neste estande</span>' : `<span class="status st-vendido"><i></i>${e.setor === 'especial' ? 'Reservado pela organização' : 'Vendido'}</span>`;
    const cond = v => { const f = formas(v); return `Pix ${brl0(f.pix)}${EXPO.parcelado ? ` ou entrada + ${f.n - 1} de ${brl(f.parcela)}` : ''}` };
    const ind = st.s === 'vendido' ? '' : `<a class="opc quente" href="checkout.html?estande=${id}&tipo=individual&vaga=${st.vagas[0]}">
        <span class="l1"><b>VAGA INDIVIDUAL</b><span class="pr">${brl0(P.individual)}</span></span>
        <p>Seu lugar para tatuar, dividindo o estande com outro artista. 1 credencial de tatuador.</p>
        <span class="pix">${cond(P.individual)} · Continuar →</span></a>`;
    const comp = st.s === 'livre' ? `<a class="opc" href="checkout.html?estande=${id}&tipo=completo">
        <span class="l1"><b>ESTANDE COMPLETO</b><span class="pr">${brl0(P.completo)}</span></span>
        <p>O estande inteiro para você ou seu estúdio. 2 credenciais de tatuador.</p>
        <span class="pix">${cond(P.completo)} · Continuar →</span></a>` :
      `<button class="opc" disabled><span class="l1"><b>ESTANDE COMPLETO</b><span class="pr">${P ? brl0(P.completo) : ''}</span></span><p>${st.s === 'parcial' ? 'Já tem uma vaga vendida neste estande.' : 'Este estande já foi vendido.'}</p></button>`;
    det.innerHTML = `<div class="det"><span class="tag">${S.nome}</span><h3>ESTANDE #${id}</h3>${stTxt}
      <p class="med">${EXPO.medida} · estande modular para 2 tatuadores${e.setor === 'climatizado' ? ' · área climatizada' : e.setor === 'aberto' ? ' · área aberta, sem climatização' : ''}</p>
      ${st.s === 'vendido' ? `<p class="med">Escolha outro estande no mapa. Os disponíveis aparecem coloridos.</p><button class="btn btn-ouro btn-sm btn-bloco" id="prox">Ver próximo disponível</button>` : `<h4>Como você quer participar?</h4>${ind}${comp}`}</div>`;
    const px = det.querySelector('#prox'); if (px) px.addEventListener('click', proximo);
    if (window.innerWidth < 1000) det.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function proximo() {
    const l = ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99));
    const i = l.findIndex(e => e.id === sel);
    const n = l.slice(i + 1).concat(l.slice(0, i + 1)).find(e => Reservas.status(e.id).s !== 'vendido' && (filtro === 'todos' || e.setor === filtro));
    if (n) escolhe(n.id);
  }

  function legenda() {
    const c = {}; ESTANDES.forEach(e => c[e.setor] = (c[e.setor] || 0) + 1);
    const st = { livre: 0, parcial: 0, vendido: 0 }; ESTANDES.forEach(e => st[Reservas.status(e.id).s]++);
    leg.innerHTML = `<h5>Legenda dos setores (${ESTANDES.length} estandes)</h5><ul>${Object.entries(SETORES).map(([k, S]) => `<li><i style="background:${S.cor}"></i>${S.nome}<small>${c[k] || 0} un.</small></li>`).join('')}</ul>
      <ul class="sts"><li><i style="background:#d4a441"></i>Disponível (cor do setor)<small>${st.livre}</small></li><li><i style="background:#164e63;outline:1.5px solid #5fd4e6"></i>1 vaga livre<small>${st.parcial}</small></li><li><i style="background:#2a2a2e;outline:1.5px solid #ef4444"></i>Vendido<small>${st.vendido}</small></li></ul>`;
    if (chips) {
      chips.innerHTML = `<button class="chipf on" data-f="todos">TODOS (${ESTANDES.length})</button>` + Object.entries(SETORES).map(([k, S]) => `<button class="chipf" data-f="${k}"><i style="background:${S.cor}"></i>${S.nome} <small>(${c[k] || 0})</small></button>`).join('');
      chips.querySelectorAll('.chipf').forEach(b => b.addEventListener('click', () => { filtro = b.dataset.f; chips.querySelectorAll('.chipf').forEach(x => x.classList.toggle('on', x === b)); aplicaFiltro() }));
    }
  }

  // controles
  if (busca) busca.addEventListener('input', () => { aplicaFiltro(); const q = busca.value.trim().replace('#', ''); const e = ESTANDES.find(x => x.id.replace(/^0/, '') === q.replace(/^0/, '').toUpperCase()); if (e) escolhe(e.id) });
  document.querySelectorAll('.modo button').forEach(b => b.addEventListener('click', () => {
    modo = b.dataset.m; document.querySelectorAll('.modo button').forEach(x => x.classList.toggle('on', x === b));
    svgWrap.style.display = modo === 'planta' ? '' : 'none'; grade.style.display = modo === 'grade' ? '' : 'none';
    raiz.querySelector('.zoom').style.visibility = modo === 'planta' ? '' : 'hidden';
    if (modo === 'grade') desenhaGrade();
  }));
  const zt = raiz.querySelector('.zoom .z');
  const setZoom = z => { zoom = Math.min(2, Math.max(1, z)); const s = svgWrap.querySelector('svg'); s.style.transform = `scale(${zoom})`; s.style.marginBottom = (zoom - 1) * s.getBoundingClientRect().height / zoom + 'px'; zt.textContent = Math.round(zoom * 100) + '%' };
  raiz.querySelector('[data-z="+"]').addEventListener('click', () => setZoom(zoom + .25));
  raiz.querySelector('[data-z="-"]').addEventListener('click', () => setZoom(zoom - .25));
  raiz.querySelector('[data-z="0"]').addEventListener('click', () => { setZoom(1); svgWrap.scrollTo({ left: 0, top: 0, behavior: 'smooth' }) });
  const pd = document.getElementById('primeiro');
  if (pd) pd.addEventListener('click', () => { const e = ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).find(e => Reservas.status(e.id).s !== 'vendido'); if (e) escolhe(e.id) });

  desenha(); legenda();
  const q = new URLSearchParams(location.search).get('estande');
  if (q && ESTANDES.find(e => e.id === q)) escolhe(q);
  else if (pd) { const e = ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).find(e => Reservas.status(e.id).s !== 'vendido'); if (e) pd.textContent = `Ver primeiro estande disponível (#${e.id})` }
});
