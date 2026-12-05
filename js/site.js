/* comum: menu, cookies, faq, entrada suave, preços no topo */
(function () {
  const nav = document.querySelector('.nav');
  const b = document.querySelector('.burger');
  if (b) b.addEventListener('click', () => { nav.classList.toggle('aberto'); b.setAttribute('aria-expanded', nav.classList.contains('aberto')) });

  // preços onde houver data-preco
  const precos = () => document.querySelectorAll('[data-preco]').forEach(el => {
    const t = el.dataset.preco, p = EXPO.precos[t];
    if (el.dataset.fmt === 'pix') el.textContent = brl(Math.round(p * (1 - EXPO.descPix)));
    else if (el.dataset.fmt === 'parc') el.textContent = brl(Math.round(p / 3));
    else if (el.dataset.fmt === 'cartao') el.textContent = brl(Math.round(p / EXPO.maxCartao));
    else el.textContent = brl0(p);
  });
  precos();
  if (window.Reservas && Reservas.pronto) Reservas.pronto.then(precos); // preços oficiais vêm da API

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
