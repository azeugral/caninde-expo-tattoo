/* checkout do expositor em 2 etapas (formato da referência): identificação + pagamento → Pix / entrada / cartão por link */
Reservas.pronto.then(function () {
  const F = document.getElementById('ck-form');
  if (!F) return;
  const qs = new URLSearchParams(location.search);
  let est = precoDe(qs.get('estande')) ? qs.get('estande') : null;
  if (!est) { const e = ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).find(e => Reservas.status(e.id).s === 'livre'); est = e ? e.id : '01' }
  let tipo = qs.get('tipo') === 'individual' ? 'individual' : 'completo';
  let vaga = parseInt(qs.get('vaga')) || 1;
  let pag = 'pix';
  const $ = s => document.querySelector(s);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // trocar estande
  const sel = $('#troca');
  ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).forEach(e => {
    if (!precoDe(e.id)) return; // 1B: reservado pela organização
    const st = Reservas.status(e.id); const o = document.createElement('option');
    o.value = e.id; o.textContent = `Estande #${e.id} — ${SETORES[e.setor].nome} (${EXPO.medida.split(' (')[0]})${st.s === 'vendido' ? ' · vendido' : st.s === 'parcial' ? ' · 1 vaga' : ''}`;
    if (st.s === 'vendido') o.disabled = true;
    sel.appendChild(o);
  });
  sel.addEventListener('change', () => { est = sel.value; ajusta(); history.replaceState(null, '', `?estande=${est}&tipo=${tipo}`) });

  document.querySelectorAll('.mod').forEach(b => b.addEventListener('click', () => { if (b.disabled) return; tipo = b.dataset.t; ajusta() }));
  document.querySelectorAll('.vagas button').forEach(b => b.addEventListener('click', () => { vaga = +b.dataset.v; ajusta() }));
  document.querySelectorAll('input[name=pag]').forEach(r => r.addEventListener('change', () => { pag = r.value; ajusta() }));

  // estrangeiro
  const fx = $('#estrangeiro');
  fx.addEventListener('change', () => {
    $('#l-doc').innerHTML = fx.checked ? 'Passaporte <em>*</em>' : 'CPF ou CNPJ <em>*</em>';
    F.doc.placeholder = fx.checked ? 'Nº do passaporte' : '000.000.000-00';
    F.uf.closest('.campo').style.display = fx.checked ? 'none' : '';
    F.tel.placeholder = fx.checked ? '+351 912 345 678' : '(85) 99999-9999';
  });

  // máscaras
  F.doc.addEventListener('input', () => { if (fx.checked) return; let v = F.doc.value.replace(/\D/g, '').slice(0, 14); F.doc.value = v.length <= 11 ? v.replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d{1,2})$/, '$1-$2') : v.replace(/^(\d{2})(\d)/, '$1.$2').replace(/^(\d{2})\.(\d{3})(\d)/, '$1.$2.$3').replace(/\.(\d{3})(\d)/, '.$1/$2').replace(/(\d{4})(\d)/, '$1-$2') });
  F.tel.addEventListener('input', () => { if (fx.checked) return; let v = F.tel.value.replace(/\D/g, '').slice(0, 11); F.tel.value = v.length > 10 ? v.replace(/^(\d{2})(\d{5})(\d{0,4}).*/, '($1) $2-$3') : v.replace(/^(\d{2})(\d{4})(\d{0,4}).*/, '($1) $2-$3').replace(/-$/, '') });
  F.uf.addEventListener('input', () => F.uf.value = F.uf.value.replace(/[^a-z]/gi, '').toUpperCase().slice(0, 2));

  function valor() { return precoDe(est)[tipo] }
  if (!EXPO.parcelado) { const op = document.querySelector('input[name=pag][value=parcelado]'); if (op) op.closest('.pag').style.display = 'none' }
  function ajusta() {
    const st = Reservas.status(est);
    if (st.s === 'parcial' && tipo === 'completo') tipo = 'individual';
    if (tipo === 'individual' && !st.vagas.includes(vaga)) vaga = st.vagas[0] || 1;
    sel.value = est;
    const P = precoDe(est), v = valor(), f = formas(v), pix = f.pix, e = ESTANDES.find(x => x.id === est), S = SETORES[e.setor];
    document.querySelectorAll('.mod').forEach(b => { b.classList.toggle('on', b.dataset.t === tipo); if (b.dataset.t === 'completo') b.disabled = st.s !== 'livre' });
    $('.mod[data-t=completo] .l1 span').textContent = brl0(P.completo);
    $('.mod[data-t=individual] .l1 span').textContent = brl0(P.individual);
    $('#bloco-vagas').style.display = tipo === 'individual' ? '' : 'none';
    $('#bloco-vagas .lbl b').textContent = est;
    document.querySelectorAll('.vagas button').forEach(b => { b.disabled = !st.vagas.includes(+b.dataset.v); b.classList.toggle('on', +b.dataset.v === vaga) });
    $('#nota-esp').textContent = tipo === 'individual' ? `a Vaga ${vaga} do Estande #${est}` : `o Estande #${est}`;
    // pagamento
    document.querySelectorAll('.pag').forEach(l => l.classList.toggle('on', l.querySelector('input').value === pag));
    $('#t-pix').textContent = brl(pix); $('#t-pix-de').textContent = brl(v);
    document.querySelectorAll('.p3').forEach(x => x.textContent = brl(f.parcela));
    $('#selo-3x').textContent = `${f.n}x de ${brl(f.parcela)} · total ${brl(f.prazo)}`;
    $('#selo-cartao').textContent = `Mercado Pago · à vista ou até ${EXPO.maxCartao}x`;
    $('#t-cartao').textContent = brl(f.cartao);
    $('#t-cartao-tot').textContent = `(à vista ou até ${EXPO.maxCartao}x de ${brl(Math.round(f.cartao / EXPO.maxCartao))})`;
    // resumo
    $('#r-tit').textContent = tipo === 'individual' ? `Vaga ${vaga} · #${est}` : `Estande #${est}`;
    $('#r-tag').textContent = S.nome;
    $('#r-of').textContent = brl(v); $('#r-sub').textContent = brl(v);
    $('#r-lote').textContent = `Valor oficial (${EXPO.lote}):`;
    const d = $('#r-desc'), tot = $('#r-tot'), tl = $('#r-tot-l');
    const dl = $('#r-desc-l'), pct = x => Math.round(x * 100) + '%';
    d.style.color = pag === 'pix' ? '' : '#e8dcb8';
    if (pag === 'pix') { d.style.display = ''; dl.textContent = `Desconto Pix à vista (${pct(EXPO.descPix)}):`; d.classList.remove('mais'); d.querySelector('b').textContent = '− ' + brl(v - pix); tot.textContent = brl(pix); tl.textContent = 'Total à vista:' }
    else if (pag === 'parcelado') { d.style.display = ''; dl.textContent = `Acréscimo do parcelamento (${pct(EXPO.acrescimo)}):`; d.classList.add('mais'); d.querySelector('b').textContent = '+ ' + brl(f.prazo - v); tot.textContent = brl(f.parcela); tl.textContent = 'Entrada hoje (Pix):' }
    else { d.style.display = ''; dl.textContent = `Acréscimo do cartão (${pct(EXPO.acrescimo)}):`; d.classList.add('mais'); d.querySelector('b').textContent = '+ ' + brl(f.cartao - v); tot.textContent = brl(f.cartao); tl.textContent = 'Total no cartão:' }
    $('#r-inclui').innerHTML = (tipo === 'individual' ? ['Vaga para 1 tatuador no estande ' + EXPO.medida.split(' (')[0], '1 credencial oficial de tatuador (pulseira)', 'Bancada e ponto de energia compartilhados', 'Pode se inscrever no concurso (24 categorias)'] : ['Estande inteiro de ' + EXPO.medida, '2 credenciais oficiais de tatuador (pulseiras)', 'Bancada e ponto de energia', 'Você escolhe a posição na planta']).map(t => `<li>${t}</li>`).join('');
    const btn = $('#ck-btn');
    btn.innerHTML = (pag === 'pix' ? `Gerar Pix à vista ${tipo === 'individual' ? 'da vaga' : 'do estande'} #${est}` : pag === 'parcelado' ? `Gerar Pix da entrada · #${est}` : `Pré-reservar #${est} e pagar no cartão`) + ' →';
  }

  function valida() {
    let ok = true; const req = ['nome', 'doc', 'email', 'tel', 'cidade'].concat(fx.checked ? [] : ['uf']);
    F.querySelectorAll('.campo').forEach(c => c.classList.remove('erro'));
    req.forEach(n => {
      const i = F[n], v = i.value.trim(); let m = '';
      if (!v) m = 'Campo obrigatório.';
      else if (n === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) m = 'E-mail inválido.';
      else if (n === 'doc' && !fx.checked && ![11, 14].includes(v.replace(/\D/g, '').length)) m = 'CPF (11) ou CNPJ (14 dígitos).';
      else if (n === 'tel' && v.replace(/\D/g, '').length < 10) m = 'WhatsApp com DDD.';
      else if (n === 'uf' && v.length !== 2) m = 'UF com 2 letras.';
      const c = i.closest('.campo'); c.querySelector('.msg').textContent = m; if (m) { c.classList.add('erro'); ok = false }
    });
    const eg = $('#erro-geral');
    if (!F.aceite.checked) { eg.textContent = 'É necessário aceitar os termos do Contrato do Expositor para prosseguir.'; eg.style.display = 'block'; ok = false }
    else if (!ok) { eg.textContent = 'Confira os campos marcados.'; eg.style.display = 'block' }
    else eg.style.display = 'none';
    if (!ok) { const e = F.querySelector('.campo.erro input') || F.aceite; e.focus({ preventScroll: true }); e.scrollIntoView({ behavior: 'smooth', block: 'center' }) }
    return ok;
  }

  F.addEventListener('submit', ev => {
    ev.preventDefault();
    if (!valida()) return;
    const st = Reservas.status(est);
    if (st.s === 'vendido' || (tipo === 'completo' && st.s !== 'livre') || (tipo === 'individual' && !st.vagas.includes(vaga))) { alert('Esse espaço acabou de ser reservado. Escolha outro no croqui.'); location.href = 'croqui.html'; return }
    const btn = $('#ck-btn'); btn.disabled = true; btn.textContent = 'Reservando no croqui…';
    const v = valor(); const nome = F.nome.value.trim();
    if (EXPO.api) { reservarApi(btn, nome); return }
    const ini = nome.split(/\s+/).filter(w => w.length > 2).slice(0, 2).map(w => w[0].toUpperCase() + '.').join('');
    const r = Reservas.add({
      codigo: 'CET8-' + Math.random().toString(36).slice(2, 7).toUpperCase(), estande: est, tipo, vaga: tipo === 'individual' ? vaga : null,
      setor: SETORES[ESTANDES.find(x => x.id === est).setor].nome, nome, artistico: F.artistico.value.trim(), email: F.email.value.trim().toLowerCase(), tel: F.tel.value.trim(),
      cidade: F.cidade.value.trim(), uf: fx.checked ? 'EX' : F.uf.value, ini, pag, valor: v, total: pag === 'pix' ? formas(v).pix : formas(v).prazo,
      entrada: pag === 'parcelado' ? formas(v).parcela : null, status: 'aguardando', criado: Date.now(),
    });
    setTimeout(() => etapa2(r), 700);
  });

  // reserva de verdade: segura o espaço no servidor e devolve o Pix (ou o link do cartão)
  function reservarApi(btn, nome) {
    const eg = $('#erro-geral');
    const falha = m => { eg.textContent = m; eg.style.display = 'block'; btn.disabled = false; ajusta(); eg.scrollIntoView({ behavior: 'smooth', block: 'center' }) };
    if (Reservas.offline) return falha('Não conseguimos falar com o sistema de reservas agora. Atualize a página e tente de novo, ou chame a organização no WhatsApp.');
    fetch(EXPO.api + '/reservas', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        estande: est, tipo, vaga: tipo === 'individual' ? vaga : null, forma: pag, aceite: F.aceite.checked,
        comprador: { nome, artistico: F.artistico.value.trim(), documento: F.doc.value.trim(), email: F.email.value.trim().toLowerCase(), whatsapp: F.tel.value.trim(), cidade: F.cidade.value.trim(), uf: fx.checked ? '' : F.uf.value, estrangeiro: fx.checked },
      }),
    }).then(async res => {
      const j = await res.json().catch(() => ({}));
      if (!res.ok) { if (res.status === 409) { alert(j.erro || 'Esse espaço acabou de ser reservado.'); location.href = 'croqui.html'; return } return falha(j.erro || 'Não foi possível reservar agora. Tente de novo.') }
      const r = Reservas.add({
        codigo: j.codigo, estande: j.estande, tipo: j.tipo, vaga: j.vaga, setor: SETORES[ESTANDES.find(x => x.id === j.estande).setor].nome,
        nome, artistico: F.artistico.value.trim(), email: F.email.value.trim().toLowerCase(), tel: F.tel.value.trim(), cidade: F.cidade.value.trim(), uf: fx.checked ? 'EX' : F.uf.value,
        pag: j.forma, valor: j.valor, total: j.total, entrada: j.entrada, status: 'aguardando', criado: Date.now(),
        pixCopia: j.pix && j.pix.copia, link: j.link, simulado: j.simulado, expira: j.expira_em, api: true,
      });
      etapa2(r);
    }).catch(() => falha('Sem conexão com o sistema de reservas. Confira a internet e tente de novo.'));
  }

  function etapa2(r) {
    const box = $('#ck-esq');
    const esp = r.tipo === 'individual' ? `a Vaga ${r.vaga} do Estande #${r.estande}` : `o Estande #${r.estande}`;
    box.parentElement.classList.add('etapa2');   // no celular o pagamento sobe e o resumo vai para baixo
    window.scrollTo({ top: box.getBoundingClientRect().top + scrollY - 110, behavior: 'smooth' });
    if (r.pag === 'cartao' && r.api) {
      box.innerHTML = `<span class="prazo"><i></i>Pré-reserva de 48 horas garantida no croqui</span>
        <h2 style="margin-top:16px">${r.tipo === 'individual' ? `Vaga ${r.vaga} (Estande #${r.estande}) pré-reservada!` : `Estande #${r.estande} pré-reservado no seu nome!`}</h2>
        <p class="sub">Pedido <b>${r.codigo}</b>. Seu espaço fica protegido por 48 horas enquanto você paga no cartão, à vista ou em até ${EXPO.maxCartao}x, no ambiente seguro do Mercado Pago.</p>
        <div class="ok-dados"><div class="ln"><span>Expositor:</span><b>${esc(r.nome)}</b></div><div class="ln"><span>Espaço selecionado:</span><b>${r.tipo === 'individual' ? `Estande #${r.estande} · Vaga ${r.vaga}` : `Estande #${r.estande}`} (${r.setor})</b></div>
        <div class="ln"><span>Condição:</span><b>À vista ou até ${EXPO.maxCartao}x no cartão</b></div><div class="ln"><span>Total:</span><b>${brl(r.total)}</b></div></div>
        <a class="btn-ck" style="display:block;text-align:center" href="${esc(r.link)}">Pagar no cartão com Mercado Pago →</a>
        <div class="radar" style="margin-top:18px"><span class="pulso"></span><div><b>Confirmação automática</b><p>Assim que o Mercado Pago aprovar o cartão, o espaço fica garantido no seu nome e você volta para esta página.</p></div></div>
        <p style="text-align:center;margin-top:16px"><a class="link-seta" href="croqui.html">Voltar ao croqui</a></p>`;
      radar(r, null);
      return;
    }
    if (r.pag === 'cartao') {
      const msg = `Olá! Fiz a pré-reserva ${r.codigo} ${r.tipo === 'individual' ? 'da Vaga ' + r.vaga + ' do' : 'do'} Estande #${r.estande} na Canindé Expo Tattoo e quero o link do cartão (até ${EXPO.maxCartao}x).`;
      box.innerHTML = `<span class="prazo"><i></i>Pré-reserva de 48 horas garantida no croqui</span>
        <h2 style="margin-top:16px">${r.tipo === 'individual' ? `Vaga ${r.vaga} (Estande #${r.estande}) pré-reservada!` : `Estande #${r.estande} pré-reservado no seu nome!`}</h2>
        <p class="sub">Pedido <b>${r.codigo}</b> gerado. Seu espaço fica protegido por 48 horas para o envio do link oficial de pagamento no cartão.</p>
        <div class="ok-dados"><div class="ln"><span>Expositor:</span><b>${esc(r.nome)}</b></div><div class="ln"><span>Espaço selecionado:</span><b>${r.tipo === 'individual' ? `Estande #${r.estande} · Vaga ${r.vaga}` : `Estande #${r.estande}`} (${r.setor})</b></div>
        <div class="ln"><span>Condição:</span><b>À vista ou até ${EXPO.maxCartao}x · total ${brl(r.total)}</b></div><div class="ln"><span>Prazo da vaga:</span><b>48 horas no croqui</b></div><div class="ln"><span>Ambiente de pagamento:</span><b>Link seguro Mercado Pago</b></div></div>
        <p class="lbl" style="margin-bottom:10px">Próximo passo: pedir o link no WhatsApp da organização</p>
        <a class="btn-ck" style="display:block;text-align:center" target="_blank" rel="noopener" href="https://wa.me/${EXPO.zap}?text=${encodeURIComponent(msg)}">Receber link no WhatsApp ${EXPO.zapTxt}</a>
        <p style="text-align:center;margin-top:16px"><a class="link-seta" href="croqui.html">Voltar ao croqui</a></p>`;
      return;
    }
    const cobrar = r.pag === 'parcelado' ? r.entrada : r.total;
    const payload = r.pixCopia || Pix.payload({ chave: 'pix-demonstracao@exemplo.com', nome: 'CANINDE EXPO TATTOO', cidade: 'CANINDE', valor: cobrar, txid: r.codigo.replace(/-/g, '') });
    const demo = !r.api || r.simulado;
    box.innerHTML = `<span class="prazo"><i></i>Prazo do Pix: 24 horas</span>
      <h2 style="margin-top:16px">Pague com Pix para confirmar ${esp}</h2>
      <p class="sub">Código do pedido: <b>${r.codigo}</b> · espaço reservado por 24h aguardando a confirmação do banco</p>
      <div class="pix-box"><div class="pix-qr"><div class="qr" id="qr"></div><small>Abra o app do banco e escaneie</small></div><div class="pix-info">
        <span class="lbl">${r.pag === 'parcelado' ? 'Opção 2 · 1ª parcela / entrada no Pix (até 24h)' : `Opção 1 · valor total com ${Math.round(EXPO.descPix * 100)}% de desconto no Pix`}</span>
        <div class="val">${brl(cobrar)}</div>
        <p class="sub">${r.pag === 'parcelado' ? `Pagando esta entrada em até 24h, seu espaço fica travado no mapa. As outras ${EXPO.parcelasPix - 1} parcelas de ${brl(r.entrada)} vencem uma por mês, também no Pix, e ficam no Portal do Expositor.` : 'Pagamento único à vista, com o desconto do Pix já aplicado.'}</p>
        <textarea readonly id="cc">${payload}</textarea>
        <button class="btn btn-ouro btn-sm" id="copiar" type="button">Copiar código Pix</button></div></div>
      <div class="radar"><span class="pulso"></span><div><b>Radar bancário ativo · verificação automática a cada 3s</b><p>Assim que você fizer o Pix no seu banco, o sistema reconhece o crédito e libera o seu espaço. Não precisa mandar comprovante.</p></div></div>
      <button class="btn-ck" id="ja-paguei" type="button">Já realizei o Pix! Atualizar status</button>
      <p class="sub" id="radar-msg" style="text-align:center;margin-top:10px;min-height:20px"></p>
      ${demo ? `<div class="demo"><b>Prévia:</b> este Pix é de demonstração e nenhum banco aceita a chave. No site final, a cobrança sai da conta da organização (Mercado Pago) e a confirmação é automática. <button type="button" id="simula" style="color:#f0cf7a;text-decoration:underline;font-weight:700">Simular a confirmação do banco</button></div>` : ''}`;
    Pix.qr($('#qr'), payload);
    $('#copiar').addEventListener('click', () => { navigator.clipboard && navigator.clipboard.writeText(payload); $('#copiar').textContent = 'Código copiado ✓' });
    const confere = radar(r, $('#radar-msg'));
    $('#ja-paguei').addEventListener('click', () => { $('#ja-paguei').textContent = 'Consultando o banco…'; setTimeout(() => { $('#ja-paguei').textContent = 'Já realizei o Pix! Atualizar status'; confere(true) }, 900) });
    if ($('#simula')) $('#simula').addEventListener('click', () => {
      if (r.api) fetch(`${EXPO.api}/reservas/${r.codigo}/simular`, { method: 'POST' }).then(() => confere(false));
      else { Reservas.atualizar(r.codigo, { status: r.pag === 'parcelado' ? 'sinal' : 'pago', pagoEm: Date.now() }); confere(false) }
    });
  }

  // radar: pergunta o status a cada 3 s (na API ou, na demonstração, no navegador)
  function radar(r, msgEl) {
    let t;
    const ok = a => { clearInterval(t); sucesso(Object.assign({}, r, a)) };
    const confere = manual => {
      if (r.api) {
        fetch(`${EXPO.api}/reservas/${r.codigo}${manual ? '?agora=1' : ''}`, { cache: 'no-store' }).then(x => x.json()).then(j => {
          if (j.status === 'pago' || j.status === 'sinal') { const a = Reservas.atualizar(r.codigo, { status: j.status, pagoEm: Date.now() }); ok(Object.assign({}, a || { status: j.status }, { divulgacao: j.divulgacao })) }
          else if (j.status === 'expirado' || j.status === 'cancelado') { clearInterval(t); if (msgEl) msgEl.textContent = 'O prazo desta reserva acabou e o espaço foi liberado. Faça uma nova reserva no croqui.' }
          else if (manual && msgEl) msgEl.textContent = 'Ainda não identificamos o crédito. O radar tenta de novo em instantes.';
        }).catch(() => { if (manual && msgEl) msgEl.textContent = 'Sem conexão agora. O radar tenta de novo em instantes.' });
        return;
      }
      const a = Reservas.todas().find(x => x.codigo === r.codigo);
      if (a && (a.status === 'pago' || a.status === 'sinal')) { ok(a); return }
      if (manual && msgEl) msgEl.textContent = 'Ainda não identificamos o crédito. O radar tenta de novo em instantes.';
    };
    t = setInterval(() => confere(false), 3000);
    confere(false);
    return confere;
  }

  function sucesso(r) {
    const box = $('#ck-esq');
    const quit = r.status === 'pago';
    box.innerHTML = `<div class="ok-box"><div class="sel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
      <span class="etapa">${quit ? 'Reserva definitiva quitada' : 'Sinal confirmado · espaço garantido'}</span>
      <h2 style="margin-top:8px">${r.tipo === 'individual' ? `Vaga ${r.vaga} (Estande #${r.estande}) garantida!` : `Estande #${r.estande} garantido!`}</h2>
      <p class="sub" style="margin-top:8px">${quit ? `Pedido ${r.codigo} quitado com sucesso.` : `1ª parcela do pedido ${r.codigo} confirmada. As próximas parcelas ficam no Portal do Expositor, com o Pix de cada uma.`}</p></div>
      <div class="ok-dados"><div class="ln"><span>Expositor titular:</span><b>${esc(r.nome)}</b></div><div class="ln"><span>Espaço escolhido:</span><b>${r.tipo === 'individual' ? `Estande #${r.estande} · Vaga ${r.vaga}` : `Estande #${r.estande}`} (${r.setor})</b></div>
      <div class="ln"><span>${quit ? 'Valor pago:' : '1ª parcela paga (entrada):'}</span><b>${brl(quit ? r.total : r.entrada)}</b></div>${quit ? '' : `<div class="ln"><span>Saldo restante (${EXPO.parcelasPix - 1} parcelas mensais no Pix):</span><b>${brl(r.total - r.entrada)}</b></div>`}
      <div class="ln"><span>Evento:</span><b>${EXPO.local} · ${EXPO.datas}</b></div></div>
      <div class="ok-codigo"><span>Código do pedido</span><b>${esc(r.codigo)}</b><small>Guarde este código (tire um print). Com ele e o e-mail <b>${esc(r.email)}</b> você acompanha a reserva no Portal do Expositor, de qualquer aparelho.</small></div>
      ${r.divulgacao ? `<div class="ok-divulga"><span class="rot">Próximo passo · divulgação</span><h3>Monte o seu cartaz de artista confirmado</h3><p>Mande a sua foto e os seus melhores trabalhos: o cartaz sai na hora, na moldura oficial, e vai direto para a organização postar no Instagram da expo em collab com você. Leva 2 minutos. O link também foi para o seu e-mail.</p><a class="btn btn-ouro btn-bloco" href="${esc(r.divulgacao)}">Montar meu cartaz agora</a></div>` : ''}
      <div style="display:flex;gap:12px;margin-top:22px;flex-wrap:wrap"><a class="btn ${r.divulgacao ? 'btn-linha' : 'btn-ouro'}" ${r.divulgacao ? 'style="color:#efe6cf" ' : ''}href="croqui.html?estande=${r.estande}">Ver no croqui</a><a class="btn btn-linha" style="color:#efe6cf" href="portal.html" id="ir-portal">Portal do Expositor</a></div>`;
    const ir = $('#ir-portal');
    if (ir) ir.addEventListener('click', () => { try { sessionStorage.setItem('portal-dados', JSON.stringify({ email: r.email, codigo: r.codigo })) } catch (e) {} });
  }

  ajusta();

  // volta do Mercado Pago (cartão) ou página recarregada no meio do pagamento
  const cod = qs.get('reserva');
  if (cod && EXPO.api) {
    fetch(`${EXPO.api}/reservas/${encodeURIComponent(cod)}`, { cache: 'no-store' }).then(x => x.ok ? x.json() : null).then(j => {
      if (!j) return;
      const local = Reservas.todas().find(x => x.codigo === j.codigo) || {};
      const r = Object.assign({ nome: local.nome || 'Expositor', email: local.email || 'o seu e-mail', setor: SETORES[ESTANDES.find(x => x.id === j.estande).setor].nome }, local,
        { codigo: j.codigo, estande: j.estande, tipo: j.tipo, vaga: j.vaga, pag: j.forma, valor: j.valor, total: j.total, entrada: j.forma === 'parcelado' ? j.cobrar_agora : null, pixCopia: j.pix && j.pix.copia, link: j.link, api: true });
      est = j.estande; tipo = j.tipo; if (j.vaga) vaga = j.vaga; pag = j.forma; ajusta();
      if (j.status === 'pago' || j.status === 'sinal') { Reservas.atualizar(j.codigo, { status: j.status }); sucesso(Object.assign(r, { status: j.status, divulgacao: j.divulgacao })) }
      else if (j.status === 'pendente') etapa2(r);
    });
  }
});
