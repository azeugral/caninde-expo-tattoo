/* Dados da 8ª Canindé Expo Tattoo. Planta = "Mapa do Evento" oficial (post de 21/07/2026): 30 estandes de 3 x 2 m.
   Tabela combinada com o Ralado (08/12/2026): área aberta 01–21 R$ 1.400, climatizada 22–31 (corrigido pelo Ralado 08/12) R$ 1.800, vaga = metade.
   Os valores oficiais (lote atual) vêm da API; estes são a cópia do 1º lote para quando ela não responde. */
window.EXPO = {
  nome: 'Canindé Expo Tattoo',
  edicao: '8ª edição',
  datas: '26 e 27 de junho de 2027',
  dias: [{ d: 'Sábado', dt: '26/06' }, { d: 'Domingo', dt: '27/06' }],
  local: 'Jardineira Park Hotel',
  endereco: 'BR-020, Km 305, Jubaia · Canindé-CE',
  zap: '5585998346964',
  zapTxt: '(85) 99834-6964',
  ig: 'https://www.instagram.com/caninde_expotattoo2026/',
  lote: '1º lote',
  // centavos, por setor
  setores: {
    aberto: { nome: 'Área aberta', completo: 140000, individual: 70000 },
    climatizado: { nome: 'Área climatizada', completo: 180000, individual: 90000 },
  },
  lotes: [{ nome: '1º lote', ate: '2027-01-31', fator: 1 }, { nome: '2º lote', ate: '2027-03-31', fator: 1.1 }, { nome: '3º lote', ate: '2027-06-27', fator: 1.2 }],
  descPix: 0.05,
  acrescimo: 0.10,
  parcelasPix: 4,
  parcelado: true,
  parceladoAte: '2027-03-09',
  maxCartao: 4,
  medida: '3 × 2 m (6 m²)',
};

// setores do salão (cores do mapa)
window.SETORES = {
  aberto:      { nome: 'Área aberta',      cor: '#d4a441' },
  climatizado: { nome: 'Área climatizada', cor: '#3d6fa8' },
  especial:    { nome: 'Estande 1B',       cor: '#c8442f' },
};

// coordenadas no viewBox 0 0 640 840 (tiradas da planta oficial, 1 px da arte = 1 unidade, deslocada)
(function () {
  const ox = 380, oy = 500;
  const R = (id, x0, y0, x1, y1, setor) => ({ id, x: x0 - ox, y: y0 - oy, w: x1 - x0, h: y1 - y0, setor });
  const L = [];
  L.push(R('1B', 455, 615, 497, 735, 'especial'));
  [['26', 499], ['27', 583], ['28', 668], ['29', 754], ['30', 840]].forEach(([n, x]) => L.push(R(n, x, 548, x + 82, 598, 'fundo')));
  L.push(R('31', 930, 602, 985, 672, 'fundo'));
  [['25', 555], ['24', 640], ['23', 725], ['22', 811]].forEach(([n, x]) => L.push(R(n, x, 685, x + 82, 735, 'central')));
  [['17', 468], ['18', 553], ['19', 639], ['20', 725], ['21', 811]].forEach(([n, x]) => L.push(R(n, x, 748, x + 82, 798, 'central')));
  [['16', 468], ['15', 553], ['13', 639], ['12', 725], ['11', 811]].forEach(([n, x]) => L.push(R(n, x, 875, x + 82, 925, 'principal')));
  [['08', 639], ['09', 725], ['10', 811]].forEach(([n, x]) => L.push(R(n, x, 932, x + 82, 982, 'principal')));
  [['03', 1058], ['02', 1143], ['01', 1228]].forEach(([n, y]) => L.push(R(n, 418, y, 474, y + 80, 'entrada')));
  [['07', 1058], ['06', 1143], ['05', 1228]].forEach(([n, y]) => L.push(R(n, 553, y, 609, y + 80, 'entrada')));
  // setor de venda pelo número: 01–21 área aberta, 22–31 climatizada; o 1B fica reservado pela organização
  L.forEach(e => { e.setor = e.id === '1B' ? 'especial' : (parseInt(e.id, 10) <= 21 ? 'aberto' : 'climatizado') });
  // estande de teste do Mercado Pago (R$ 5): só existe no link checkout.html?estande=TESTE, nunca no croqui
  if (/[?&]estande=TESTE(&|$)/.test(location.search)) {
    L.push({ id: 'TESTE', x: 0, y: 0, w: 0, h: 0, setor: 'teste' });
    SETORES.teste = { nome: 'Teste interno', cor: '#8a8a8a' };
    EXPO.setores.teste = { nome: 'Teste interno', completo: 500, individual: 300 };
  }
  window.ESTANDES = L;
})();

// ---- API de reservas (LRGZ Pagamentos). Vazio = modo demonstração, com as reservas só no navegador.
EXPO.api = (/^(localhost|127\.)/.test(location.hostname) ? 'http://localhost:8787' : 'https://pagar.lrgz.com.br') + '/api/expo/caninde-2027';

// ---- estado: mapa vem da API; a cópia local guarda só as reservas feitas neste aparelho (portal) ----
window.Reservas = {
  k: 'cet8-reservas',
  remoto: null,
  offline: false,
  carregar() {
    if (!EXPO.api) return Promise.resolve();
    return fetch(EXPO.api, { cache: 'no-store' }).then(r => { if (!r.ok) throw new Error(r.status); return r.json() }).then(j => {
      this.remoto = j.reservas || []; this.aberto = j.aberto !== false;
      if (j.setores) Object.keys(j.setores).forEach(k => { EXPO.setores[k] = { nome: j.setores[k].nome, completo: j.setores[k].completo, individual: j.setores[k].individual } });
      if (j.lotes) EXPO.lotes = j.lotes;
      if (j.desc_pix != null) EXPO.descPix = j.desc_pix;
      if (j.acrescimo != null) EXPO.acrescimo = j.acrescimo;
      if (j.parcelas_pix) EXPO.parcelasPix = j.parcelas_pix;
      if (j.parcelado != null) EXPO.parcelado = j.parcelado;
      if (j.parcelado_ate) EXPO.parceladoAte = j.parcelado_ate;
      if (j.max_cartao) EXPO.maxCartao = j.max_cartao;
      if (j.lote) EXPO.lote = j.lote;
    }).catch(() => { this.offline = true; this.remoto = [] });
  },
  todas() { try { return JSON.parse(localStorage.getItem(this.k)) || [] } catch (e) { return [] } },
  salvar(l) { localStorage.setItem(this.k, JSON.stringify(l)) },
  add(r) { const l = this.todas(); l.push(r); this.salvar(l); return r },
  atualizar(cod, p) { const l = this.todas(); const r = l.find(x => x.codigo === cod); if (r) Object.assign(r, p); this.salvar(l); return r },
  doEstande(id) { return (this.remoto || this.todas()).filter(r => r.estande === id && r.status !== 'expirado' && r.status !== 'cancelado') },
  status(id) {
    const rs = this.doEstande(id);
    if (rs.some(r => r.tipo === 'completo')) return { s: 'vendido', vagas: [], r: rs };
    const ocup = rs.filter(r => r.tipo === 'individual').map(r => r.vaga);
    if (ocup.length >= 2) return { s: 'vendido', vagas: [], r: rs };
    if (ocup.length === 1) return { s: 'parcial', vagas: [1, 2].filter(v => !ocup.includes(v)), r: rs };
    return { s: 'livre', vagas: [1, 2], r: rs };
  },
};

// preço de um estande (null = não está à venda) e valores de cada forma de pagamento (mesma conta do servidor)
window.precoDe = id => { const e = ESTANDES.find(x => x.id === id); return e && EXPO.setores[e.setor] || null };
window.formas = v => {
  const r = c => Math.round(c / 100) * 100, prazo = r(v * (1 + EXPO.acrescimo));
  return { pix: r(v * (1 - EXPO.descPix)), prazo, parcela: Math.round(prazo / EXPO.parcelasPix), n: EXPO.parcelasPix, cartao: prazo };
};
window.dataBR = d => d ? d.split('-').reverse().join('/') : '';
window.brl = c => (c / 100).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
window.brl0 = c => 'R$ ' + Math.round(c / 100).toLocaleString('pt-BR');
Reservas.pronto = Reservas.carregar();
