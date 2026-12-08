/* comum: menu, cookies, faq, entrada suave, preços no topo */
(function () {
  const nav = document.querySelector('.nav');
  const b = document.querySelector('.burger');
  if (b) b.addEventListener('click', () => { nav.classList.toggle('aberto'); b.setAttribute('aria-expanded', nav.classList.contains('aberto')) });

  // preços onde houver data-preco
  // data-preco="completo|individual", data-setor="aberto|climatizado" (padrão: aberto, o "a partir de"), data-fmt="pix|parc|prazo"
  const precos = () => {
    document.querySelectorAll('[data-preco]').forEach(el => {
      const S = EXPO.setores[el.dataset.setor || 'aberto'], p = S[el.dataset.preco], f = formas(p);
      if (el.dataset.fmt === 'pix') el.textContent = brl0(f.pix);
      else if (el.dataset.fmt === 'parc') el.textContent = brl(f.parcela);
      else if (el.dataset.fmt === 'prazo') el.textContent = brl0(f.prazo);
      else el.textContent = brl0(p);
    });
    document.querySelectorAll('[data-lote]').forEach(el => el.textContent = EXPO.lote);
    document.querySelectorAll('[data-parc-ate]').forEach(el => el.textContent = dataBR(EXPO.parceladoAte));
  };
  precos();
  if (window.Reservas && Reservas.pronto) Reservas.pronto.then(precos); // preços oficiais vêm da API

  // faixa de ingressos da home: quando a venda abre, troca o "em breve" pelo preço e pelo link
  const ingHome = document.getElementById('ing-home');
  if (ingHome && window.EXPO && EXPO.api) {
    fetch(EXPO.api + '/ingressos', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(j => {
      if (!j || !j.aberto || !j.tipos.length) return;
      const menor = Math.min(...j.tipos.map(t => t.inteira));
      const reais = v => (v / 100).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: v % 100 ? 2 : 0 });
      ingHome.innerHTML = `<span class="tag">Visitante · ${j.lote}</span><h2>Ingressos da 8ª edição <em>à venda</em></h2><p>26 e 27 de junho de 2027, no Jardineira Park Hotel. A partir de ${reais(menor)}, no Pix ou no cartão, com o ingresso no celular na hora.</p><a class="btn btn-ouro" href="ingressos.html">Comprar ingresso <span aria-hidden="true">→</span></a>`;
    }).catch(() => {});
  }

  // cookies (sem rastreador nenhum: só guarda a escolha)
  const ck = document.querySelector('.cookie');
  if (ck && !localStorage.getItem('cet8-cookie')) {
    setTimeout(() => ck.classList.add('on'), 900);
    ck.querySelectorAll('[data-ck]').forEach(x => x.addEventListener('click', () => { localStorage.setItem('cet8-cookie', x.dataset.ck); ck.classList.remove('on') }));
  }

  // entrada suave
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }), { rootMargin: '0px 0px -8% 0px' }) : null;
  document.querySelectorAll('.rev').forEach(el => io ? io.observe(el) : el.classList.add('in'));
})();
