/* Venda de ingressos (visitantes). Tabela, pedido, Pix/cartão e ingressos com QR vêm da API de pagamentos
   (pagar.lrgz.com.br/api/expo/caninde-2027/ingressos). Sem a API ou com a venda fechada, a página mostra o aviso. */
document.addEventListener('DOMContentLoaded', () => {
  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const brl = v => (v / 100).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  const dataBR = d => d.split('-').reverse().slice(0, 2).join('/');
  const DIAS = { '2027-06-26': 'Sábado 26/06', '2027-06-27': 'Domingo 27/06' };
  const API = EXPO.api + '/ingressos';
  const esq = $('#ig-esq');
  const ZAP = `https://wa.me/${EXPO.zap}`;
  let T = null; // tabela da API
  const carrinho = {}; // "tipo|meia" -> qtd

  // ---------------- resumo (lateral) ----------------
  function itensCarrinho() {
    if (!T) return [];
    const L = [];
    for (const t of T.tipos) for (const meia of [false, true]) {
      const q = carrinho[`${t.id}|${meia}`] || 0;
      if (q) L.push({ tipo: t.id, nome: t.nome, meia, qtd: q, valor: meia ? t.meia : t.inteira });
    }
    return L;
  }
  function resumo(itens, total) {
    $('#ig-itens').innerHTML = itens.length
      ? itens.map(i => `<li><span>${i.qtd}× ${esc(i.nome)}${i.meia ? ' <small>meia</small>' : ''}</span><b>${brl(i.valor * i.qtd)}</b></li>`).join('')
      : '<li class="vazio">Nenhum ingresso escolhido.</li>';
    $('#ig-tot').textContent = brl(total);
  }
  const totalCarrinho = () => itensCarrinho().reduce((s, i) => s + i.valor * i.qtd, 0);
  const qtdCarrinho = () => itensCarrinho().reduce((s, i) => s + i.qtd, 0);

  // ---------------- venda fechada ----------------
  function fechado(aviso) {
    $('#ig-res').hidden = true; document.querySelector('.ig').classList.add('so');
    esq.innerHTML = `<span class="etapa">Venda de ingressos</span><h2>A venda abre em breve</h2>
      <p class="sub">${esc(aviso || 'Os ingressos da 8ª edição ainda não estão à venda. Chame a organização no WhatsApp para ser avisado quando abrir.')}</p>
      <div class="ig-fech"><div><b>26 e 27 de junho de 2027</b><span>Jardineira Park Hotel · Canindé-CE</span></div></div>
      <a class="btn btn-ouro" href="${ZAP}?text=${encodeURIComponent('Olá! Quero ser avisado quando abrir a venda de ingressos da Canindé Expo Tattoo.')}" target="_blank" rel="noopener">Quero ser avisado <span aria-hidden="true">→</span></a>
      <p class="sub" style="margin-top:16px">Já comprou? <a class="link-seta" href="#meus">Abra os seus ingressos</a></p>`;
  }

  // ---------------- formulário ----------------
  function formulario() {
    const maxCartao = T.max_cartao;
    const acr = T.acrescimo_cartao ? ` Valor com ${Math.round(T.acrescimo_cartao * 100)}% de acréscimo.` : '';
    esq.innerHTML = `<form id="ig-form" novalidate>
      <span class="etapa">Etapa 1 de 2</span><h2>Escolha os ingressos</h2>
      <p class="sub">${T.lote ? `Preços do <b>${esc(T.lote)}</b>${T.lote_ate ? `, válidos até ${dataBR(T.lote_ate)}` : ''}. ` : ''}Até ${T.max_pedido} ingressos por pedido.</p>
      <div class="tps">${T.tipos.map(t => `<div class="tp${t.esgotado ? ' esg' : ''}"><div class="tp-cab"><b>${esc(t.nome)}</b><span>${esc(t.desc)}</span>${t.esgotado ? '<em>Esgotado</em>' : ''}</div>
        ${[false, true].filter(m => !m || t.meia != null).map(m => `<div class="tp-ln"><span>${m ? 'Meia-entrada' : 'Inteira'}<b>${brl(m ? t.meia : t.inteira)}</b></span>
          <div class="qtd" data-k="${t.id}|${m}"><button type="button" data-d="-1" aria-label="Menos">−</button><output>0</output><button type="button" data-d="1" aria-label="Mais"${t.esgotado ? ' disabled' : ''}>+</button></div></div>`).join('')}</div>`).join('')}</div>
      ${T.meia_regra ? `<div class="nota"><span><b>Meia-entrada:</b> ${esc(T.meia_regra)}</span></div>` : ''}
      <div class="sep"></div>
      <span class="etapa">Etapa 2 de 2</span><h2>Quem está comprando</h2><p class="sub">Os ingressos saem no seu nome e ficam neste aparelho e no seu e-mail de compra.</p>
      <div class="campos">
        <div class="campo cheio"><label class="lbl">Nome completo <em>*</em></label><input name="nome" autocomplete="name" placeholder="Como no documento"><div class="msg"></div></div>
        <div class="campo"><label class="lbl">CPF <em>*</em></label><input name="doc" inputmode="numeric" placeholder="000.000.000-00"><div class="msg"></div></div>
        <div class="campo"><label class="lbl">WhatsApp com DDD <em>*</em></label><input name="tel" inputmode="tel" autocomplete="tel" placeholder="(85) 99999-9999"><div class="msg"></div></div>
        <div class="campo cheio"><label class="lbl">E-mail <em>*</em></label><input name="email" type="email" autocomplete="email" placeholder="voce@email.com"><div class="msg"></div></div>
      </div>
      <div class="sep"></div>
      <div class="pag-top"><span class="lbl" style="margin:0">Forma de pagamento <em>*</em></span></div>
      <label class="pag on"><span class="l1"><input type="radio" name="pag" value="pix" checked><span class="t">Pix</span><span class="selo-v sv-verde">Confirmação na hora</span></span><p class="d">QR Code e copia e cola. O sistema reconhece o pagamento sozinho e libera os ingressos em segundos. O pedido fica reservado por 2 horas.</p></label>
      <label class="pag"><span class="l1"><input type="radio" name="pag" value="cartao"><span class="t">Cartão de crédito · até ${maxCartao}x</span></span><p class="d">Pagamento no ambiente seguro do Mercado Pago.${acr} Parcelando, o Mercado Pago pode cobrar juros do cartão.</p></label>
      <div class="sep"></div>
      <label class="aceite"><input type="checkbox" name="aceite"><span>Li e concordo com os <a href="termos.html" target="_blank">Termos de Uso</a> (regras de meia-entrada, uso do QR e desistência) e com a <a href="privacidade.html" target="_blank">Política de Privacidade</a>.</span></label>
      <p class="erro-geral" id="erro-geral"></p>
      <button class="btn-ck" id="ig-btn">Gerar Pix →</button></form>`;

    const f = $('#ig-form');
    f.querySelectorAll('.qtd').forEach(q => q.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const k = q.dataset.k, d = Number(b.dataset.d);
      const novo = Math.max(0, (carrinho[k] || 0) + d);
      if (d > 0 && qtdCarrinho() >= T.max_pedido) return erro(`Máximo de ${T.max_pedido} ingressos por pedido.`);
      carrinho[k] = novo; q.querySelector('output').textContent = novo; q.classList.toggle('tem', novo > 0);
      erro(''); resumo(itensCarrinho(), totalCarrinho());
    }));
    f.querySelectorAll('input[name=pag]').forEach(r => r.addEventListener('change', () => {
      f.querySelectorAll('.pag').forEach(l => l.classList.toggle('on', l.querySelector('input').checked));
      $('#ig-btn').textContent = r.value === 'cartao' && r.checked ? 'Ir para o pagamento →' : 'Gerar Pix →';
    }));
    const mascara = (el, fn) => el.addEventListener('input', () => { el.value = fn(el.value.replace(/\D/g, '')) });
    mascara(f.doc, d => d.slice(0, 11).replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d{1,2})$/, '$1-$2'));
    mascara(f.tel, d => d.slice(0, 11).replace(/^(\d{2})(\d)/, '($1) $2').replace(/(\d)(\d{4})$/, '$1-$2'));
    f.addEventListener('submit', enviar);
  }

  function erro(m) { const e = $('#erro-geral'); if (!e) return; e.textContent = m; e.style.display = m ? 'block' : 'none' }
  function cpfOk(c) {
    if (c.length !== 11 || /^(\d)\1+$/.test(c)) return false;
    for (const n of [9, 10]) { let s = 0; for (let i = 0; i < n; i++) s += +c[i] * (n + 1 - i); if ((s * 10 % 11) % 10 !== +c[n]) return false }
    return true;
  }

  function enviar(e) {
    e.preventDefault();
    const f = e.target;
    const campo = (n, ok, msg) => { const c = f[n].closest('.campo'); c.classList.toggle('erro', !ok); c.querySelector('.msg').textContent = ok ? '' : msg; return ok };
    const nome = f.nome.value.trim(), doc = f.doc.value.replace(/\D/g, ''), tel = f.tel.value.replace(/\D/g, ''), email = f.email.value.trim();
    const v = [campo('nome', nome.length >= 3 && nome.includes(' '), 'Informe nome e sobrenome.'), campo('doc', cpfOk(doc), 'CPF inválido.'),
      campo('tel', tel.length >= 10, 'Informe o WhatsApp com DDD.'), campo('email', /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email), 'E-mail inválido.')];
    if (!qtdCarrinho()) return erro('Escolha pelo menos um ingresso.');
    if (v.includes(false)) return erro('Confira os campos marcados.');
    if (!f.aceite.checked) return erro('É preciso aceitar os Termos de Uso.');
    erro('');
    const btn = $('#ig-btn'); btn.disabled = true; btn.textContent = 'Gerando o pedido…';
    const forma = f.pag.value;
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({
      itens: itensCarrinho().map(i => ({ tipo: i.tipo, meia: i.meia, qtd: i.qtd })), forma,
      comprador: { nome, documento: doc, email, whatsapp: tel }, aceite: true }) })
      .then(r => r.json().then(j => ({ ok: r.ok, j })))
      .then(({ ok, j }) => {
        if (!ok) { btn.disabled = false; btn.textContent = forma === 'cartao' ? 'Ir para o pagamento →' : 'Gerar Pix →'; return erro(j.erro || 'Não foi possível gerar o pedido.') }
        try { localStorage.setItem('cet8-ing', JSON.stringify({ codigo: j.codigo, email })) } catch (x) {}
        history.replaceState(null, '', `?pedido=${j.codigo}`);
        pagamento(Object.assign(j, { email }));
      })
      .catch(() => { btn.disabled = false; btn.textContent = 'Tentar de novo'; erro('Sem conexão com o sistema de pagamento. Confira a internet e tente de novo.') });
  }

  // ---------------- pagamento ----------------
  function pagamento(p) {
    resumo(p.itens, p.total);
    window.scrollTo({ top: esq.getBoundingClientRect().top + scrollY - 110, behavior: 'smooth' });
    const demo = p.simulado ? `<div class="demo"><b>Teste:</b> pagamento de demonstração, nenhum banco aceita. <button type="button" id="simula" style="color:#f0cf7a;text-decoration:underline;font-weight:700">Simular a confirmação</button></div>` : '';
    if (p.forma === 'cartao') {
      esq.innerHTML = `<span class="prazo"><i></i>Pedido reservado por 24 horas</span>
        <h2 style="margin-top:16px">Falta só pagar no cartão</h2>
        <p class="sub">Pedido <b>${esc(p.codigo)}</b> · ${p.qtd} ingresso${p.qtd > 1 ? 's' : ''} · ${brl(p.total)}. Você paga no ambiente seguro do Mercado Pago e volta para esta página com os ingressos.</p>
        <a class="btn-ck" style="display:block;text-align:center;margin-top:22px" href="${esc(p.link)}">Pagar no cartão com Mercado Pago →</a>
        <div class="radar" style="margin-top:18px"><span class="pulso"></span><div><b>Confirmação automática</b><p>Assim que o cartão for aprovado, os ingressos aparecem aqui.</p></div></div>
        <p class="sub" id="radar-msg" style="text-align:center;min-height:20px"></p>${demo}`;
    } else {
      esq.innerHTML = `<span class="prazo"><i></i>Pague em até 2 horas</span>
        <h2 style="margin-top:16px">Pague com Pix para receber os ingressos</h2>
        <p class="sub">Pedido <b>${esc(p.codigo)}</b> · ${p.qtd} ingresso${p.qtd > 1 ? 's' : ''}</p>
        <div class="pix-box"><div class="qr" id="qr"></div><div><span class="lbl">Valor do Pix</span><div class="val">${brl(p.total)}</div>
          <p class="sub">Abra o app do banco, escolha Pix e leia o QR Code ou cole o código.</p>
          <textarea readonly id="cc">${esc(p.pix.copia)}</textarea><button class="btn btn-ouro btn-sm" id="copiar" type="button">Copiar código Pix</button></div></div>
        <div class="radar"><span class="pulso"></span><div><b>Radar ativo · confere o pagamento a cada 3 s</b><p>Pagou, os ingressos aparecem aqui sozinhos. Não precisa mandar comprovante.</p></div></div>
        <button class="btn-ck" id="ja-paguei" type="button">Já paguei! Atualizar</button>
        <p class="sub" id="radar-msg" style="text-align:center;margin-top:10px;min-height:20px"></p>${demo}`;
      Pix.qr($('#qr'), p.pix.copia);
      $('#copiar').addEventListener('click', () => { navigator.clipboard && navigator.clipboard.writeText(p.pix.copia); $('#copiar').textContent = 'Código copiado ✓' });
    }
    const confere = radar(p);
    if ($('#ja-paguei')) $('#ja-paguei').addEventListener('click', () => confere(true));
    if ($('#simula')) $('#simula').addEventListener('click', () => fetch(`${API}/${p.codigo}/simular`, { method: 'POST' }).then(() => confere(false)));
  }

  function radar(p) {
    const msg = $('#radar-msg');
    let t;
    const confere = manual => fetch(`${API}/${p.codigo}${manual ? '?agora=1' : ''}`, { cache: 'no-store' }).then(r => r.json()).then(j => {
      if (j.status === 'pago') { clearInterval(t); bilhetes(Object.assign(j, { email: p.email })) }
      else if (j.status === 'expirado' || j.status === 'cancelado') { clearInterval(t); if (msg) msg.textContent = 'O prazo deste pedido acabou. Faça um novo pedido.' }
      else if (manual && msg) msg.textContent = 'Ainda não identificamos o pagamento. O radar tenta de novo em instantes.';
    }).catch(() => { if (manual && msg) msg.textContent = 'Sem conexão agora. O radar tenta de novo em instantes.' });
    t = setInterval(() => confere(false), 3000);
    return confere;
  }

  // ---------------- ingressos emitidos ----------------
  function bilhetes(p) {
    resumo(p.itens, p.total);
    const n = p.ingressos.length;
    esq.innerHTML = `<div class="ok-box"><div class="sel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
      <span class="etapa">Pagamento confirmado</span><h2 style="margin-top:8px">${n === 1 ? 'Seu ingresso está pronto' : `Seus ${n} ingressos estão prontos`}</h2>
      <p class="sub" style="margin-top:8px">Mostre o QR Code na portaria, no celular ou impresso. Cada QR vale uma entrada.</p></div>
      <div class="bilhetes">${p.ingressos.map((i, k) => `<article class="bilhete"><div class="bl-topo"><span>Canindé Expo Tattoo · 8ª edição</span><small>${k + 1}/${n}</small></div>
        <div class="bl-corpo"><div class="bl-info"><b>${esc(i.nome)}</b>${i.meia ? '<em>Meia-entrada · documento na entrada</em>' : '<em class="int">Inteira</em>'}
        <span>${i.dias.map(d => DIAS[d] || dataBR(d)).join(' e ')}</span><span>Jardineira Park · Canindé-CE</span><span>${esc(p.nome)}</span></div>
        <div class="bl-qr" data-q="${esc(i.codigo)}"></div></div><div class="bl-cod">${esc(i.codigo)}</div></article>`).join('')}</div>
      <div class="ok-codigo"><span>Código do pedido</span><b>${esc(p.codigo)}</b><small>Guarde este código. Com ele e o e-mail da compra você abre os ingressos de novo em “Meus ingressos”, em qualquer aparelho.</small></div>
      <div class="ig-acoes"><button class="btn btn-ouro" type="button" onclick="window.print()">Imprimir ou salvar em PDF</button><a class="btn btn-linha" style="color:#efe6cf" href="${ZAP}?text=${encodeURIComponent(`Olá! Tenho uma dúvida sobre o pedido de ingressos ${p.codigo}.`)}" target="_blank" rel="noopener">Falar com a organização</a></div>`;
    esq.querySelectorAll('.bl-qr').forEach(el => Pix.qr(el, el.dataset.q));
    document.body.classList.add('com-bilhetes');
  }

  // ---------------- meus ingressos ----------------
  const busca = $('#ig-busca');
  try { const s = JSON.parse(localStorage.getItem('cet8-ing') || 'null'); if (s) { busca.email.value = s.email || ''; busca.cod.value = s.codigo || '' } } catch (x) {}
  busca.addEventListener('submit', e => {
    e.preventDefault();
    const out = $('#ig-busca-erro'); out.style.display = 'none';
    fetch(EXPO.api + '/meus-ingressos', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email: busca.email.value.trim(), codigo: busca.cod.value.trim() }) })
      .then(r => r.json().then(j => ({ ok: r.ok, j }))).then(({ ok, j }) => {
        if (!ok) { out.textContent = j.erro || 'Pedido não encontrado.'; out.style.display = 'block'; return }
        if (j.status === 'pago') bilhetes(j);
        else if (j.status === 'pendente') pagamento(Object.assign(j, { email: busca.email.value.trim() }));
        else { out.textContent = j.status === 'expirado' ? 'Este pedido expirou sem pagamento. Faça um novo pedido.' : 'Este pedido foi cancelado.'; out.style.display = 'block'; return }
        window.scrollTo({ top: esq.getBoundingClientRect().top + scrollY - 110, behavior: 'smooth' });
      }).catch(() => { out.textContent = 'Sem conexão agora. Tente de novo.'; out.style.display = 'block' });
  });

  // ---------------- início ----------------
  const qs = new URLSearchParams(location.search);
  fetch(API, { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(j => {
    T = j;
    if (j && j.lote) $('#ig-lote').textContent = j.lote;
    const cod = qs.get('pedido');
    if (cod) {
      return fetch(`${API}/${encodeURIComponent(cod)}`, { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(p => {
        if (p && p.status === 'pago') return bilhetes(p);
        if (p && p.status === 'pendente') { let s = {}; try { s = JSON.parse(localStorage.getItem('cet8-ing') || '{}') } catch (x) {} return pagamento(Object.assign(p, { email: s.email || '' })) }
        j && j.aberto ? formulario() : fechado(j && j.aviso);
      });
    }
    j && j.aberto ? formulario() : fechado(j && j.aviso);
  }).catch(() => fechado());
});
