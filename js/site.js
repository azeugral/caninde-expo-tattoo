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

/* v3 (09/12/2026): contagem, números, carrossel, títulos com adorno, barra de leitura e cartões inclinados */
(function () {
  document.documentElement.classList.add('js');
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // contagem regressiva até 26/06/2027 (horário de Brasília)
  const cg = document.getElementById('contagem');
  if (cg) {
    const alvo = Date.parse('2027-06-26T00:00:00-03:00');
    const C = {}; cg.querySelectorAll('[data-cg]').forEach(b => C[b.dataset.cg] = b);
    const dois = n => String(n).padStart(2, '0');
    const tic = () => {
      let r = Math.max(0, alvo - Date.now()) / 1000;
      const d = Math.floor(r / 86400); r -= d * 86400;
      const h = Math.floor(r / 3600); r -= h * 3600;
      const m = Math.floor(r / 60), s = Math.floor(r - m * 60);
      C.d.textContent = d; C.h.textContent = dois(h); C.m.textContent = dois(m); C.s.textContent = dois(s);
      if (d + h + m + s === 0) cg.querySelector('.cg-rot').textContent = 'É hoje: Canindé Expo Tattoo';
    };
    tic(); setInterval(tic, 1000);
  }

  // números que sobem quando aparecem
  const conta = el => {
    const fim = +el.dataset.conta, t0 = performance.now(), dur = 1400;
    if (calmo) { el.textContent = fim; return }
    const passo = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4); el.textContent = Math.round(fim * e); if (k < 1) requestAnimationFrame(passo) };
    el.textContent = 0; requestAnimationFrame(passo);
  };

  // títulos: o adorno se desenha quando o título entra na tela
  if ('IntersectionObserver' in window) {
    const vis = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('vis');
      e.target.querySelectorAll('[data-conta]').forEach(conta);
      vis.unobserve(e.target);
    }), { rootMargin: '0px 0px -10% 0px' });
    document.querySelectorAll('.cab,.cab-linha,.pg-cab,.nums').forEach(el => vis.observe(el));
  } else document.querySelectorAll('.cab,.cab-linha,.pg-cab').forEach(el => el.classList.add('vis'));

  // carrossel: botão de pausa
  const car = document.getElementById('carrossel'), cp = document.querySelector('.car-pausa');
  if (car && cp) cp.addEventListener('click', () => {
    const p = car.classList.toggle('parado'); cp.classList.toggle('parado', p);
    cp.setAttribute('aria-label', p ? 'Continuar o carrossel' : 'Pausar o carrossel');
  });

  // barra de leitura na nav
  const nav = document.querySelector('.nav');
  if (nav) {
    let pend = false;
    const mede = () => { pend = false; const h = document.documentElement.scrollHeight - innerHeight; nav.style.setProperty('--prog', h > 0 ? Math.min(1, scrollY / h) : 0) };
    addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(mede) } }, { passive: true });
    mede();
  }

  // cartões inclinados com brilho dourado (só com mouse)
  if (!calmo && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.conf,.exp,.ano,.premio,.artista figure').forEach(el => {
      el.classList.add('inclina');
      const br = document.createElement('span'); br.className = 'brilho'; br.setAttribute('aria-hidden', 'true'); el.appendChild(br);
      const max = el.classList.contains('exp') ? 5 : 7;
      el.addEventListener('pointermove', e => {
        const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        el.classList.add('ativo');
        el.style.setProperty('--ry', ((x - .5) * max).toFixed(2) + 'deg');
        el.style.setProperty('--rx', ((.5 - y) * max).toFixed(2) + 'deg');
        el.style.setProperty('--gx', (x * 100).toFixed(1) + '%');
        el.style.setProperty('--gy', (y * 100).toFixed(1) + '%');
      });
      el.addEventListener('pointerleave', () => { el.classList.remove('ativo'); el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg') });
    });
  }
})();

/* v4 (12/12/2026): parallax leve nas faixas de foto (só onde há movimento permitido) */
(function () {
  const imgs = [...document.querySelectorAll('[data-px]')];
  if (!imgs.length || matchMedia('(prefers-reduced-motion: reduce), (max-width: 980px), (hover: none)').matches) return;
  let pend = false;
  const mede = () => {
    pend = false;
    const vh = innerHeight;
    imgs.forEach(im => {
      const r = im.parentNode.parentNode.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      const p = (r.top + r.height / 2 - vh / 2) / (vh + r.height); // -0,5 a 0,5
      im.style.transform = `translate3d(0,${(p * -12).toFixed(2)}%,0)`;
    });
  };
  addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(mede) } }, { passive: true });
  addEventListener('resize', mede); mede();
})();
