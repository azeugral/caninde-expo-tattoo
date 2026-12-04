/* checkout do expositor em 2 etapas (formato da referência): identificação + pagamento → Pix / entrada / cartão por link */
(function () {
  const F = document.getElementById('ck-form');
  if (!F) return;
  const qs = new URLSearchParams(location.search);
  const P = EXPO.precos;
  let est = ESTANDES.find(e => e.id === qs.get('estande')) ? qs.get('estande') : null;
  if (!est) { const e = ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).find(e => Reservas.status(e.id).s === 'livre'); est = e ? e.id : '01' }
  let tipo = qs.get('tipo') === 'individual' ? 'individual' : 'completo';
  let vaga = parseInt(qs.get('vaga')) || 1;
  let pag = 'pix';
  const $ = s => document.querySelector(s);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // trocar estande
  const sel = $('#troca');
  ESTANDES.slice().sort((a, b) => (parseInt(a.id) || 99) - (parseInt(b.id) || 99)).forEach(e => {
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

  function valor() { return P[tipo] }
  function ajusta() {
    const st = Reservas.status(est);
    if (st.s === 'parcial' && tipo === 'completo') tipo = 'individual';
    if (tipo === 'individual' && !st.vagas.includes(vaga)) vaga = st.vagas[0] || 1;
    sel.value = est;
    const v = valor(), pix = Math.round(v * (1 - EXPO.descPix)), e = ESTANDES.find(x => x.id === est), S = SETORES[e.setor];
    document.querySelectorAll('.mod').forEach(b => { b.classList.toggle('on', b.dataset.t === tipo); if (b.dataset.t === 'completo') b.disabled = st.s !== 'livre' });
    $('.mod[data-t=completo] .l1 span').textContent = brl0(Math.round(P.completo * (1 - EXPO.descPix)));
    $('.mod[data-t=individual] .l1 span').textContent = brl0(Math.round(P.individual * (1 - EXPO.descPix)));
    $('#bloco-vagas').style.display = tipo === 'individual' ? '' : 'none';
    $('#bloco-vagas .lbl b').textContent = est;
    document.querySelectorAll('.vagas button').forEach(b => { b.disabled = !st.vagas.includes(+b.dataset.v); b.classList.toggle('on', +b.dataset.v === vaga) });
    $('#nota-esp').textContent = tipo === 'individual' ? `a Vaga ${vaga} do Estande #${est}` : `o Estande #${est}`;
    // pagamento
    document.querySelectorAll('.pag').forEach(l => l.classList.toggle('on', l.querySelector('input').value === pag));
    $('#t-pix').textContent = brl(pix); $('#t-pix-de').textContent = brl(v);
    const p3 = Math.round(v / 3);
    document.querySelectorAll('.p3').forEach(x => x.textContent = brl(p3));
    $('#selo-3x').textContent = `3 parcelas iguais de ${brl(p3)} · sem juros`;
    $('#selo-cartao').textContent = `Mercado Pago · até ${EXPO.maxCartao}x de ${brl(Math.round(v / EXPO.maxCartao))} sem juros`;
    $('#t-cartao').textContent = `Até ${EXPO.maxCartao}x de ${brl(Math.round(v / EXPO.maxCartao))} sem juros`;
    $('#t-cartao-tot').textContent = `(Total: ${brl(v)})`;
    // resumo
    $('#r-tit').textContent = tipo === 'individual' ? `Vaga ${vaga} · #${est}` : `Estande #${est}`;
    $('#r-tag').textContent = S.nome;
    $('#r-of').textContent = brl(v); $('#r-sub').textContent = brl(v);
    $('#r-lote').textContent = `Valor oficial (${EXPO.lote}):`;
    const d = $('#r-desc'), tot = $('#r-tot'), tl = $('#r-tot-l');
    if (pag === 'pix') { d.style.display = ''; d.querySelector('b').textContent = '-' + brl(v - pix); tot.textContent = brl(pix); tl.textContent = 'Total à vista:' }
    else if (pag === 'parcelado') { d.style.display = 'none'; tot.textContent = brl(p3); tl.textContent = 'Entrada hoje (Pix):' }
    else { d.style.display = 'none'; tot.textContent = brl(v); tl.textContent = 'Total no cartão:' }
    $('#r-inclui').innerHTML = (tipo === 'individual' ? ['Vaga para 1 tatuador no estande ' + EXPO.medida.split(' (')[0], '1 credencial oficial de tatuador (pulseira)', 'Bancada e ponto de energia compartilhados', 'Pode se inscrever no concurso (24 categorias)'] : ['Estande inteiro de ' + EXPO.medida, '2 credenciais oficiais de tatuador (pulseiras)', 'Bancada e ponto de energia', 'Você escolhe a posição na planta']).map(t => `<li>${t}</li>`).join('');
    const btn = $('#ck-btn');
    btn.innerHTML = (pag === 'pix' ? `Gerar Pix à vista ${tipo === 'individual' ? 'da vaga' : 'do estande'} #${est}` : pag === 'parcelado' ? `Gerar Pix da entrada · #${est}` : `Pré-reservar #${est} e pedir o link`) + ' →';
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
    const ini = nome.split(/\s+/).filter(w => w.length > 2).slice(0, 2).map(w => w[0].toUpperCase() + '.').join('');
    const r = Reservas.add({
      codigo: 'CET8-' + Math.random().toString(36).slice(2, 7).toUpperCase(), estande: est, tipo, vaga: tipo === 'individual' ? vaga : null,
      setor: SETORES[ESTANDES.find(x => x.id === est).setor].nome, nome, artistico: F.artistico.value.trim(), email: F.email.value.trim().toLowerCase(), tel: F.tel.value.trim(),
      cidade: F.cidade.value.trim(), uf: fx.checked ? 'EX' : F.uf.value, ini, pag, valor: v, total: pag === 'pix' ? Math.round(v * (1 - EXPO.descPix)) : v,
      entrada: pag === 'parcelado' ? Math.round(v / 3) : null, status: 'aguardando', criado: Date.now(),
    });
    setTimeout(() => etapa2(r), 700);
  });

  function etapa2(r) {
    const box = $('#ck-esq');
    const esp = r.tipo === 'individual' ? `a Vaga ${r.vaga} do Estande #${r.estande}` : `o Estande #${r.estande}`;
    window.scrollTo({ top: box.getBoundingClientRect().top + scrollY - 110, behavior: 'smooth' });
    if (r.pag === 'cartao') {
      const msg = `Olá! Fiz a pré-reserva ${r.codigo} ${r.tipo === 'individual' ? 'da Vaga ' + r.vaga + ' do' : 'do'} Estande #${r.estande} na Canindé Expo Tattoo e quero o link do cartão (até ${EXPO.maxCartao}x).`;
      box.innerHTML = `<span class="prazo"><i></i>Pré-reserva de 48 horas garantida no croqui</span>
        <h2 style="margin-top:16px">${r.tipo === 'individual' ? `Vaga ${r.vaga} (Estande #${r.estande}) pré-reservada!` : `Estande #${r.estande} pré-reservado no seu nome!`}</h2>
        <p class="sub">Pedido <b>${r.codigo}</b> gerado. Seu espaço fica protegido por 48 horas para o envio do link oficial de pagamento no cartão.</p>
        <div class="ok-dados"><div class="ln"><span>Expositor:</span><b>${esc(r.nome)}</b></div><div class="ln"><span>Espaço selecionado:</span><b>${r.tipo === 'individual' ? `Estande #${r.estande} · Vaga ${r.vaga}` : `Estande #${r.estande}`} (${r.setor})</b></div>
        <div class="ln"><span>Condição:</span><b>Até ${EXPO.maxCartao}x de ${brl(Math.round(r.valor / EXPO.maxCartao))} sem juros</b></div><div class="ln"><span>Prazo da vaga:</span><b>48 horas no croqui</b></div><div class="ln"><span>Ambiente de pagamento:</span><b>Link seguro Mercado Pago</b></div></div>
        <p class="lbl" style="margin-bottom:10px">Próximo passo: pedir o link no WhatsApp da organização</p>
        <a class="btn-ck" style="display:block;text-align:center" target="_blank" rel="noopener" href="https://wa.me/${EXPO.zap}?text=${encodeURIComponent(msg)}">Receber link no WhatsApp ${EXPO.zapTxt}</a>
        <p style="text-align:center;margin-top:16px"><a class="link-seta" href="croqui.html">Voltar ao croqui</a></p>`;
      return;
    }
    const cobrar = r.pag === 'parcelado' ? r.entrada : r.total;
    const payload = Pix.payload({ chave: 'pix-demonstracao@exemplo.com', nome: 'CANINDE EXPO TATTOO', cidade: 'CANINDE', valor: cobrar, txid: r.codigo.replace(/-/g, '') });
    box.innerHTML = `<span class="prazo"><i></i>Prazo de pagamento: 24 horas para o Pix</span>
      <h2 style="margin-top:16px">Pague com Pix para confirmar ${esp}</h2>
      <p class="sub">Código do pedido: <b>${r.codigo}</b> · espaço reservado por 24h aguardando a confirmação do banco</p>
      <div class="pix-box"><div class="qr" id="qr"></div><div>
        <span class="lbl">${r.pag === 'parcelado' ? 'Opção 2 · 1ª parcela / entrada no Pix (até 24h)' : 'Opção 1 · valor total com 5% de desconto no Pix'}</span>
        <div class="val">${brl(cobrar)}</div>
        <p class="sub">${r.pag === 'parcelado' ? `Pagando esta entrada em até 24h, seu espaço fica travado no mapa. As 2 parcelas de ${brl(Math.round(r.valor / 3))} vencem em 30 e 60 dias, também no Pix.` : 'Pagamento único à vista, com o desconto do Pix já aplicado.'}</p>
        <textarea readonly id="cc">${payload}</textarea>
        <button class="btn btn-ouro btn-sm" id="copiar" type="button">Copiar código Pix</button></div></div>
      <div class="radar"><span class="pulso"></span><div><b>Radar bancário ativo · verificação automática a cada 4s</b><p>Assim que você fizer o Pix no seu banco, o sistema reconhece o crédito e libera o seu espaço. Não precisa mandar comprovante.</p></div></div>
      <button class="btn-ck" id="ja-paguei" type="button">Já realizei o Pix! Atualizar status</button>
      <p class="sub" id="radar-msg" style="text-align:center;margin-top:10px;min-height:20px"></p>
      <div class="demo"><b>Prévia:</b> este Pix é de demonstração e nenhum banco aceita a chave. No site final, a cobrança sai da conta da organização (Mercado Pago) e a confirmação é automática. <button type="button" id="simula" style="color:#f0cf7a;text-decoration:underline;font-weight:700">Simular a confirmação do banco</button></div>`;
    Pix.qr($('#qr'), payload);
    $('#copiar').addEventListener('click', () => { navigator.clipboard && navigator.clipboard.writeText(payload); $('#copiar').textContent = 'Código copiado ✓' });
    const confere = manual => {
      const a = Reservas.todas().find(x => x.codigo === r.codigo);
      if (a && (a.status === 'pago' || a.status === 'sinal')) { clearInterval(t); sucesso(a); return }
      if (manual) $('#radar-msg').textContent = 'Ainda não identificamos o crédito. O radar tenta de novo em instantes.';
    };
    const t = setInterval(() => confere(false), 4000);
    $('#ja-paguei').addEventListener('click', () => { $('#ja-paguei').textContent = 'Consultando o banco…'; setTimeout(() => { $('#ja-paguei').textContent = 'Já realizei o Pix! Atualizar status'; confere(true) }, 900) });
    $('#simula').addEventListener('click', () => { Reservas.atualizar(r.codigo, { status: r.pag === 'parcelado' ? 'sinal' : 'pago', pagoEm: Date.now() }); confere(false) });
  }

  function sucesso(r) {
    const box = $('#ck-esq');
    const quit = r.status === 'pago';
    box.innerHTML = `<div class="ok-box"><div class="sel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
      <span class="etapa">${quit ? 'Reserva definitiva quitada' : 'Sinal confirmado · espaço garantido'}</span>
      <h2 style="margin-top:8px">${r.tipo === 'individual' ? `Vaga ${r.vaga} (Estande #${r.estande}) garantida!` : `Estande #${r.estande} garantido!`}</h2>
      <p class="sub" style="margin-top:8px">${quit ? `Pedido ${r.codigo} quitado com sucesso.` : `1ª parcela do pedido ${r.codigo} confirmada. As próximas parcelas chegam no seu WhatsApp.`}</p></div>
      <div class="ok-dados"><div class="ln"><span>Expositor titular:</span><b>${esc(r.nome)}</b></div><div class="ln"><span>Espaço escolhido:</span><b>${r.tipo === 'individual' ? `Estande #${r.estande} · Vaga ${r.vaga}` : `Estande #${r.estande}`} (${r.setor})</b></div>
      <div class="ln"><span>${quit ? 'Valor pago:' : '1ª parcela paga (entrada):'}</span><b>${brl(quit ? r.total : r.entrada)}</b></div>${quit ? '' : `<div class="ln"><span>Saldo restante (30 e 60 dias):</span><b>${brl(r.valor - r.entrada)}</b></div>`}
      <div class="ln"><span>Evento:</span><b>${EXPO.local} · ${EXPO.datas}</b></div></div>
      <p class="sub">O comprovante e as orientações de credenciamento vão para <b>${esc(r.email)}</b>. Você acompanha tudo no Portal do Expositor.</p>
      <div style="display:flex;gap:12px;margin-top:22px;flex-wrap:wrap"><a class="btn btn-ouro" href="croqui.html?estande=${r.estande}">Ver no croqui</a><a class="btn btn-linha" style="color:#efe6cf" href="portal.html">Portal do Expositor</a></div>`;
  }

  ajusta();
})();
