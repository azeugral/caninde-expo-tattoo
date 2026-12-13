// Portal do Expositor: e-mail + código da reserva → consulta no servidor (funciona em qualquer aparelho).
// Depois de entrar, a página inteira vira o painel do expositor: estande na planta, etapas, pagamento,
// credenciais, divulgação e o evento. A sessão fica só nesta aba (sessionStorage), nada vai na URL.
(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const main = $('main.portal');
  const f = $('#pt-form'), o = $('#pt-res');
  if (!f || !main) return;
  const loginHTML = main.innerHTML;
  const esc = s => String(s ?? '').replace(/[&<>"']/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));
  const data = iso => iso ? new Date(iso.length === 10 ? iso + 'T12:00:00' : iso).toLocaleDateString('pt-BR') : '';
  const dataHora = iso => iso ? new Date(iso).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '';
  const SELO = { pago: ['Quitado', 'ok'], sinal: ['Entrada paga', 'meio'], pendente: ['Aguardando pagamento', 'espera'], expirado: ['Prazo encerrado', 'fora'] };
  const FORMA = { pix: 'Pix à vista', parcelado: 'Entrada + parcelas no Pix', cartao: 'Cartão de crédito' };
  const DIA1 = new Date('2027-06-26T09:00:00-03:00');
  const MAPS = 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent('Jardineira Park Hotel, Canindé - CE');
  let SESSAO = null, atual = 0;

  // ---------- login ----------
  function ligarLogin() {
    const f = $('#pt-form'), o = $('#pt-res');
    try {
      const p = JSON.parse(sessionStorage.getItem('portal-dados') || 'null');
      if (p) { f.email.value = p.email || ''; f.cod.value = p.codigo || ''; sessionStorage.removeItem('portal-dados'); }
    } catch (e) { /* sem sessionStorage */ }
    f.addEventListener('submit', e => {
      e.preventDefault();
      const email = f.email.value.trim().toLowerCase(), codigo = f.cod.value.trim().toUpperCase();
      if (!email || !codigo) { o.innerHTML = '<p class="erro-geral" style="display:block;margin-top:14px">Preencha o e-mail e o código do pedido.</p>'; return; }
      const b = f.querySelector('button'); b.disabled = true; b.textContent = 'Consultando…';
      entrar(email, codigo)
        .catch(err => { o.innerHTML = `<p class="erro-geral" style="display:block;margin-top:14px">${esc(err.message)}</p>`; })
        .finally(() => { b.disabled = false; b.textContent = 'Acessar meu painel'; });
    });
  }

  function entrar(email, codigo) {
    return fetch(`${EXPO.api}/portal`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, codigo }) })
      .then(r => r.json().then(j => ({ ok: r.ok, j })))
      .then(({ ok, j }) => {
        if (!ok) throw new Error(j.erro || 'Não foi possível consultar agora.');
        SESSAO = { email, codigo, ...j };
        try { sessionStorage.setItem('pt-sessao', JSON.stringify({ email, codigo })); } catch (e) {}
        atual = Math.max(0, j.reservas.findIndex(r => r.codigo === codigo));
        painel();
      });
  }

  function sair() {
    try { sessionStorage.removeItem('pt-sessao'); } catch (e) {}
    SESSAO = null;
    main.className = 'portal';
    main.innerHTML = loginHTML;
    ligarLogin();
    window.scrollTo({ top: 0 });
  }

  // ---------- peças do painel ----------
  const setorDe = id => { const e = (window.ESTANDES || []).find(x => x.id === id); return e ? (SETORES[e.setor]?.nome || '') : ''; };
  const espaco = r => r.tipo === 'individual' ? `Vaga ${r.vaga} do estande` : 'Estande completo';
  const nCred = r => r.tipo === 'individual' ? 1 : 2;
  const confirmado = r => r.status === 'pago' || r.status === 'sinal';

  function planta(r) {
    const L = window.ESTANDES || [];
    const meu = L.find(e => e.id === r.estande);
    const blocos = L.map(e => {
      const eu = e.id === r.estande;
      return `<g class="${eu ? 'eu' : ''}"><rect x="${e.x}" y="${e.y}" width="${e.w}" height="${e.h}" rx="3"/>${eu ? `<text x="${e.x + e.w / 2}" y="${e.y + e.h / 2 + 7}">${esc(e.id)}</text>` : ''}</g>`;
    }).join('');
    const alvo = meu ? `<circle class="pulso" cx="${meu.x + meu.w / 2}" cy="${meu.y + meu.h / 2}" r="${Math.max(meu.w, meu.h) * .75}"/>` : '';
    return `<svg class="pt-planta" viewBox="0 0 640 840" role="img" aria-label="Posição do estande ${esc(r.estande)} na planta do salão">
      <path class="sala" d="M30 40H605V585H235V820H30Z"/><path class="parede" d="M30 430V40H605V585H235V820H30V552"/>
      <path class="porta" d="M30 430V552"/><text class="ent" x="16" y="491" transform="rotate(-90 16 491)">ENTRADA</text>
      ${alvo}${blocos}</svg>`;
  }

  function etapas(r) {
    const dv = r.divulgacao;
    const pg = confirmado(r);
    const passos = [
      { t: 'Reserva', d: `Feita em ${data(r.criado_em)}`, s: 'feito' },
      { t: 'Pagamento', d: r.status === 'pago' ? `Quitado${r.pago_em ? ' em ' + data(r.pago_em) : ''}` : r.status === 'sinal' ? 'Entrada paga, parcelas em dia' : r.status === 'pendente' ? 'Aguardando o Pix' : 'Prazo encerrado', s: r.status === 'pago' ? 'feito' : pg ? 'agora' : r.status === 'pendente' ? 'agora' : 'parado' },
      { t: 'Divulgação', d: !dv ? (pg ? 'Link chega por e-mail' : 'Depois do pagamento') : dv.status === 'postado' ? 'Post no ar' : dv.status === 'recebido' ? 'Material recebido' : 'Envie foto e trabalhos', s: !pg ? 'depois' : dv && (dv.status === 'postado' || dv.status === 'recebido') ? 'feito' : 'agora' },
      { t: 'Credenciamento', d: 'Credencial e pulseira', s: 'depois' },
      { t: 'Evento', d: '26 e 27 de junho', s: 'depois' },
    ];
    return `<ol class="pt-passos">${passos.map((p, i) => `<li class="${p.s}"><span class="n">${p.s === 'feito' ? '✓' : i + 1}</span><b>${p.t}</b><small>${esc(p.d)}</small></li>`).join('')}</ol>`;
  }

  function pagamento(r) {
    const pagas = (r.parcelas || []).filter(p => p.status === 'pago').length;
    const totalP = (r.parcelas || []).length;
    const pago = r.status === 'pago' ? r.total : (r.parcelas || []).filter(p => p.status === 'pago').reduce((s, p) => s + p.valor, 0);
    const pct = r.total ? Math.min(100, Math.round(pago / r.total * 100)) : 0;
    let h = `<div class="pt-cab"><span class="rot">Pagamento</span><span class="pt-selo ${(SELO[r.status] || [])[1] || 'fora'}">${(SELO[r.status] || [r.status])[0]}</span></div>
      <div class="pt-valor">${brl(r.total)}</div><p class="pt-sub">${FORMA[r.forma] || esc(r.forma)}</p>`;
    if (r.status !== 'pendente' && r.status !== 'expirado') h += `<div class="pt-barra" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100"><i style="width:${pct}%"></i></div><p class="pt-sub">${brl(pago)} pagos${r.total > pago ? ` · faltam ${brl(r.total - pago)}` : ''}</p>`;
    if (r.status === 'pendente') {
      h += `<p class="pt-aviso">O espaço fica segurado até <b>${dataHora(r.expira_em)}</b>. Pague o Pix para confirmar.</p>`;
      if (r.pix) h += `<button type="button" class="btn-ck pt-copiar" data-pix="${esc(r.pix)}">Copiar o Pix copia e cola</button>`;
    }
    if (r.status === 'expirado') h += `<p class="pt-aviso">O prazo do Pix acabou e o espaço voltou para o croqui. Se ele ainda estiver livre, você pode reservar de novo.</p><a class="btn btn-ouro btn-bloco" href="/croqui?estande=${esc(r.estande)}">Ver no croqui</a>`;
    if (totalP) {
      h += `<div class="pt-parcelas"><div class="pt-cab"><span class="rot">Parcelas</span><span class="pt-sub">${pagas} de ${totalP} pagas</span></div>` + r.parcelas.map(p => {
        const st = { pago: ['Paga', 'ok'], vencido: ['Vencida', 'espera'], aberto: ['Em aberto', 'meio'] }[p.status] || ['—', 'fora'];
        return `<div class="pt-parc ${st[1]}"><span class="n">${p.n}ª</span><span class="v">vence ${data(p.vencimento)}</span><b>${brl(p.valor)}</b>${p.link ? `<a class="btn btn-ouro btn-sm" href="${esc(p.link)}" target="_blank" rel="noopener">Pagar</a>` : `<span class="pt-selo ${st[1]}">${st[0]}</span>`}</div>`;
      }).join('') + '</div>';
    }
    return h;
  }

  function credenciais(r) {
    const n = nCred(r);
    return `<div class="pt-cab"><span class="rot">Credenciais</span></div>
      <div class="pt-cred"><b>${n}</b><span>${n > 1 ? 'credenciais oficiais de tatuador' : 'credencial oficial de tatuador'}</span></div>
      <p class="pt-sub">${confirmado(r) ? 'Garantidas para o seu espaço.' : 'Liberadas quando o pagamento for confirmado.'} A credencial e a pulseira são obrigatórias para tatuar e para concorrer no concurso.</p>
      <p class="pt-sub">As orientações de montagem e o horário do credenciamento chegam por e-mail e WhatsApp antes do evento.</p>`;
  }

  function divulgacao(r) {
    const dv = r.divulgacao;
    let corpo;
    if (!confirmado(r)) corpo = '<p class="pt-sub">Assim que o pagamento for confirmado, você recebe o link para mandar foto e trabalhos. A organização monta o post oficial de confirmado no Instagram, em collab com você.</p>';
    else if (!dv) corpo = '<p class="pt-sub">O link de divulgação chega no seu e-mail. Se não encontrar, fale com a organização no WhatsApp.</p>';
    else if (dv.status === 'postado') corpo = `<p class="pt-sub">O seu post de confirmado já está no ar no Instagram oficial.</p><a class="btn btn-linha btn-bloco" href="${esc(EXPO.ig)}" target="_blank" rel="noopener">Ver no Instagram</a>`;
    else if (dv.status === 'recebido') corpo = `<p class="pt-sub">Recebemos o seu material. O post sai em breve, em collab com você.</p><a class="btn btn-linha btn-bloco" href="${esc(dv.link)}">Trocar fotos ou texto</a>`;
    else corpo = `<p class="pt-sub">Mande a sua foto e os seus melhores trabalhos: o cartaz sai na hora, na moldura oficial, e vira post em collab no Instagram da expo.</p><a class="btn btn-ouro btn-bloco" href="${esc(dv.link)}">Enviar meu material</a>`;
    return `<div class="pt-cab"><span class="rot">Divulgação</span>${dv ? `<span class="pt-selo ${dv.status === 'postado' ? 'ok' : dv.status === 'recebido' ? 'meio' : 'espera'}">${{ postado: 'No ar', recebido: 'Recebido', aguardando: 'Falta enviar' }[dv.status] || ''}</span>` : ''}</div>${corpo}`;
  }

  function evento() {
    const dias = Math.max(0, Math.ceil((DIA1 - new Date()) / 86400000));
    return `<div class="pt-cab"><span class="rot">O evento</span></div>
      <div class="pt-conta"><b>${dias}</b><span>${dias === 1 ? 'dia' : 'dias'} para a 8ª edição</span></div>
      <dl class="pt-info"><dt>Quando</dt><dd>${esc(EXPO.datas)}</dd><dt>Onde</dt><dd>${esc(EXPO.local)}<br><small>${esc(EXPO.endereco)}</small></dd></dl>
      <div class="pt-acoes"><a class="btn btn-linha" href="${MAPS}" target="_blank" rel="noopener">Como chegar</a><button type="button" class="btn btn-linha" id="pt-ics">Salvar na agenda</button></div>`;
  }

  function ics() {
    const t = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Caninde Expo Tattoo//PT', 'BEGIN:VEVENT', 'UID:caninde-expo-2027@canindeexpotattoo.com.br',
      'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z', 'DTSTART;VALUE=DATE:20270626', 'DTEND;VALUE=DATE:20270628',
      'SUMMARY:Canindé Expo Tattoo 2027 (expositor)', 'LOCATION:Jardineira Park Hotel\\, BR-020\\, Km 305\\, Jubaia\\, Canindé-CE', 'URL:https://canindeexpotattoo.com.br/portal', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([t], { type: 'text/calendar' }));
    a.download = 'caninde-expo-tattoo-2027.ics';
    a.click();
  }

  function painel() {
    const j = SESSAO, r = j.reservas[atual];
    const ola = r.artistico || j.artistico || (j.nome || '').split(' ')[0];
    const setor = setorDe(r.estande);
    const zap = `https://wa.me/${EXPO.zap}?text=${encodeURIComponent(`Olá! Sou ${j.nome}, expositor do estande #${r.estande} (pedido ${r.codigo}).`)}`;
    main.className = 'portal pt-on';
    main.innerHTML = `
    <section class="pt-topo"><div class="wrap">
      <div><span class="rot">Portal do expositor · 8ª edição</span><h1>Olá, <em>${esc(ola)}</em>.</h1>
      <p class="pt-sub">Pedido <b>${esc(r.codigo)}</b> · ${esc(j.email)}</p></div>
      <div class="pt-topo-acoes"><a class="btn btn-linha" href="${zap}" target="_blank" rel="noopener">Falar com a organização</a><button type="button" class="btn btn-linha" id="pt-sair">Sair</button></div>
      ${j.reservas.length > 1 ? `<div class="pt-abas" role="tablist">${j.reservas.map((x, i) => `<button type="button" role="tab" aria-selected="${i === atual}" data-i="${i}">Estande #${esc(x.estande)}${x.tipo === 'individual' ? ' · vaga ' + x.vaga : ''}</button>`).join('')}</div>` : ''}
    </div></section>
    <section class="wrap pt-corpo">
      <article class="pt-hero painel-ouro">
        <div class="pt-hero-txt">
          <span class="rot">Seu espaço</span>
          <h2>Estande <em>#${esc(r.estande)}</em></h2>
          <p class="pt-tipo">${espaco(r)}${setor ? ' · ' + esc(setor) : ''} · ${esc(EXPO.medida)}</p>
          <span class="pt-selo ${(SELO[r.status] || [])[1] || 'fora'}">${(SELO[r.status] || [r.status])[0]}</span>
          ${etapas(r)}
          <div class="pt-acoes"><a class="btn btn-ouro" href="/croqui?estande=${esc(r.estande)}">Ver no croqui</a><a class="btn btn-linha" href="/contrato">Contrato do expositor</a></div>
        </div>
        <div class="pt-hero-mapa">${planta(r)}<small>Seu estande pulsa na planta. Entrada pela lateral esquerda.</small></div>
      </article>
      <div class="pt-grade">
        <article class="pt-card pt-pag">${pagamento(r)}</article>
        <article class="pt-card">${credenciais(r)}</article>
        <article class="pt-card">${divulgacao(r)}</article>
        <article class="pt-card">${evento()}</article>
      </div>
    </section>`;
    $('#pt-sair').addEventListener('click', sair);
    $('#pt-ics').addEventListener('click', ics);
    main.querySelectorAll('.pt-abas button').forEach(b => b.addEventListener('click', () => { atual = +b.dataset.i; painel(); }));
    main.querySelectorAll('.pt-copiar').forEach(x => x.addEventListener('click', () => {
      navigator.clipboard.writeText(x.dataset.pix).then(() => { x.textContent = 'Copiado! Cole no app do seu banco'; });
    }));
    window.scrollTo({ top: 0 });
  }

  // ---------- início ----------
  ligarLogin();
  try {
    const s = JSON.parse(sessionStorage.getItem('pt-sessao') || 'null');
    if (s && s.email && s.codigo) entrar(s.email, s.codigo).catch(() => sessionStorage.removeItem('pt-sessao'));
  } catch (e) {}
})();
