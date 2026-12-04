/* Pix "copia e cola" (BR Code EMV) + QR. Na prévia a chave é de demonstração: nenhum banco aceita. */
window.Pix = {
  f(id, v) { return id + String(v.length).padStart(2, '0') + v },
  crc(s) { let c = 0xFFFF; for (let i = 0; i < s.length; i++) { c ^= s.charCodeAt(i) << 8; for (let j = 0; j < 8; j++) c = c & 0x8000 ? (c << 1) ^ 0x1021 : c << 1; c &= 0xFFFF } return c.toString(16).toUpperCase().padStart(4, '0') },
  payload({ chave, nome, cidade, valor, txid }) {
    const ma = this.f('00', 'br.gov.bcb.pix') + this.f('01', chave);
    let p = this.f('00', '01') + this.f('26', ma) + this.f('52', '0000') + this.f('53', '986') + this.f('54', (valor / 100).toFixed(2)) + this.f('58', 'BR') +
      this.f('59', nome.slice(0, 25)) + this.f('60', cidade.slice(0, 15)) + this.f('62', this.f('05', txid.slice(0, 25)));
    p += '6304'; return p + this.crc(p);
  },
  qr(el, txt) {
    if (!window.qrcode) { el.textContent = 'QR'; return }
    const q = qrcode(0, 'M'); q.addData(txt); q.make();
    el.innerHTML = q.createSvgTag({ cellSize: 4, margin: 0, scalable: true });
  },
};
