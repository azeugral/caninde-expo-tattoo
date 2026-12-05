// Portal do Expositor: e-mail + código da reserva → consulta no servidor (funciona em qualquer aparelho).
(function () {
  const $ = s => document.querySelector(s);
  const f = $('#pt-form'), o = $('#pt-res');
  if (!f) return;
  const esc = s => String(s ?? '').replace(/[&<>"']/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));
  const data = iso => iso ? new Date(iso.length === 10 ? iso + 'T12:00:00' : iso).toLocaleDateString('pt-BR') : '';
  const espaco = r => r.tipo === 'individual' ? `Vaga ${r.vaga} · Estande #${r.estande}` : `Estande #${r.estande} (completo)`;
  const selo = {
    pago: ['Quitado', 'ok'], sinal: ['Entrada paga', 'meio'], pendente: ['Aguardando pagamento', 'espera'], expirado: ['Prazo encerrado', 'fora'],
  };
  const forma = { pix: 'Pix à vista', parcelado: 'Entrada + 2 parcelas no Pix', cartao: 'Cartão de crédito' };

  // preenche com o que veio do checkout (fica só nesta aba, nada vai na URL)
  try {
    const p = JSON.parse(sessionStorage.getItem('portal-dados') || 'null');
    if (p) { f.email.value = p.email || ''; f.cod.value = p.codigo || ''; sessionStorage.removeItem('portal-dados'); }
  } catch (e) { /* sem sessionStorage */ }

  function credencial(r) {
    const n = r.tipo === 'individual' ? 1 : 2;
    return n > 1 ? `${n} credenciais oficiais de tatuador` : '1 credencial oficial de tatuador';
  }

  function cartao(r) {
    const [rot, cls] = selo[r.status] || [r.status, 'fora'];
    let corpo = `<div class="pt-linha"><span>Pagamento</span><b>${forma[r.forma] || r.forma}</b></div>
      <div class="pt-linha"><span>Valor</span><b>${brl(r.total)}</b></div>`;
    if (r.status === 'pago' || r.status === 'sinal') corpo += `<div class="pt-linha"><span>Credenciamento</span><b>${credencial(r)}</b></div>`;
    if (r.status === 'pendente') {
      corpo += `<p class="sub" style="margin-top:10px">O espaço fica segurado até ${new Date(r.expira_em).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })}.</p>`;
      if (r.pix) corpo += `<button type="button" class="btn-ck pt-copiar" data-pix="${esc(r.pix)}" style="margin-top:10px">Copiar o Pix copia e cola</button>`;
    }
    if (r.parcelas && r.parcelas.length) {
      corpo += '<div class="pt-parcelas"><span class="etapa" style="display:block;margin:14px 0 6px">Parcelas</span>' + r.parcelas.map(p => {
        const st = { pago: 'Paga', vencido: 'Vencida', aberto: 'Em aberto' }[p.status] || '—';
        const btn = p.link ? ` · <a class="link-seta" href="${esc(p.link)}" target="_blank" rel="noopener">Pagar no Pix</a>` : '';
        return `<div class="pt-linha"><span>${p.n}ª · vence ${data(p.vencimento)}</span><b>${brl(p.valor)} · ${st}${btn}</b></div>`;
      }).join('') + '</div>';
    }
    return `<div class="reserva"><div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap"><b>${espaco(r)}</b><span class="pt-selo ${cls}">${rot}</span></div>
      <span class="sub">Pedido ${esc(r.codigo)} · feito em ${data(r.criado_em)}</span>${corpo}</div>`;
  }

  f.addEventListener('submit', e => {
    e.preventDefault();
    const email = f.email.value.trim().toLowerCase(), codigo = f.cod.value.trim().toUpperCase();
    if (!email || !codigo) { o.innerHTML = '<p class="erro-geral" style="display:block;margin-top:14px">Preencha o e-mail e o código do pedido.</p>'; return; }
    const b = f.querySelector('button'); b.disabled = true; b.textContent = 'Consultando…';
    fetch(`${EXPO.api}/portal`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, codigo }) })
      .then(r => r.json().then(j => ({ ok: r.ok, j })))
      .then(({ ok, j }) => {
        if (!ok) throw new Error(j.erro || 'Não foi possível consultar agora.');
        const ola = j.artistico || (j.nome || '').split(' ')[0];
        o.innerHTML = `<p class="sub" style="margin-top:16px">Olá, <b>${esc(ola)}</b>. ${j.reservas.length > 1 ? 'Estas são as suas reservas' : 'Esta é a sua reserva'}:</p>` + j.reservas.map(cartao).join('');
        o.querySelectorAll('.pt-copiar').forEach(x => x.addEventListener('click', () => {
          navigator.clipboard.writeText(x.dataset.pix).then(() => { x.textContent = 'Copiado! Cole no app do seu banco'; });
        }));
      })
      .catch(err => { o.innerHTML = `<p class="erro-geral" style="display:block;margin-top:14px">${esc(err.message)}</p>`; })
      .finally(() => { b.disabled = false; b.textContent = 'Acessar meu painel'; });
  });
})();
