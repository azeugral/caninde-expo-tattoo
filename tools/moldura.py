"""Prepara a moldura do cartaz de divulgação (Presença confirmada) para o gerador do site.
Entrada: _ref/moldura/moldura-original.webp (1122x1402, 4:5).
Saídas em expo/img/divulgacao/:
  moldura.png        janela da foto transparente (a fita fica por cima da foto)
  moldura-fita.png   igual, com a fita SEM texto (o site escreve o tipo: artista, jurado...)
  geo.json           janela, linha de cima da fita e caixas de texto (em px da moldura)
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
SRC = RAIZ / '_ref/moldura/moldura-original.webp'
OUT = RAIZ / 'expo/img/divulgacao'; OUT.mkdir(parents=True, exist_ok=True)

im = np.asarray(Image.open(SRC).convert('RGB')).astype(np.int32)
H, W, _ = im.shape
R, G, B = im[..., 0], im[..., 1], im[..., 2]
lum = im.mean(2)
ouro = (R > 95) & (R > B + 35) & (R >= G - 10)      # dourado/fita; o céu é verde-azulado (G,B > R)

X0, X1, Y0 = 239, 885, 333                           # bordas internas da janela
# para cada coluna, onde começa a fita (primeira faixa dourada contínua abaixo de y=820)
topo = np.zeros(W, int)
for x in range(X0, X1 + 1):
    c = ouro[820:1120, x]
    run = 0
    for i, v in enumerate(c):
        run = run + 1 if v else 0
        if run >= 4: topo[x] = 820 + i - 3; break
    else: topo[x] = 1010
# suaviza a curva (ornamentos soltos não puxam a linha)
t = topo[X0:X1 + 1].astype(float)
t = np.minimum(t, cv2.medianBlur(t.astype(np.uint8 if t.max() < 256 else np.uint16).reshape(-1, 1) if False else t.reshape(-1, 1).astype(np.float32), 1).ravel())
alpha = np.full((H, W), 255, np.uint8)
for x in range(X0, X1 + 1):
    y1 = topo[x]
    alpha[Y0:y1, x] = 0
    # borda anti-serrilhada: 3 px de transição pela "dourice" do próprio pixel
    for k in range(0, 3):
        y = y1 + k
        if y < H:
            g = np.clip((R[y, x] - B[y, x] - 15) / 60.0, 0, 1)
            alpha[y, x] = max(alpha[y, x] * 0 + int(255 * g), 0) if k < 2 else alpha[y, x]

rgba = np.dstack([im.astype(np.uint8), alpha])
Image.fromarray(rgba, 'RGBA').save(OUT / 'moldura.png', optimize=True)

# ---- fita sem texto ----
# a fita é a mancha dourada grande na caixa; fechando os buracos dela sobram as letras (escuras) por dentro
BX0, BY0, BX1, BY1 = 236, 905, 892, 1075            # entre os losangos das pontas
caixa = np.zeros((H, W), np.uint8)
caixa[BY0:BY1, BX0:BX1] = (ouro[BY0:BY1, BX0:BX1]).astype(np.uint8) * 255
n, lab, st, _ = cv2.connectedComponentsWithStats(caixa, 8)
maior = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
fita = (lab == maior).astype(np.uint8) * 255
fechada = cv2.morphologyEx(fita, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45)))
fechada = cv2.erode(fechada, np.ones((7, 7), np.uint8))
mask = ((fechada > 0) & (lum < 125) & (ouro == False)).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), 1)
limpa = cv2.inpaint(im.astype(np.uint8)[..., ::-1], mask, 7, cv2.INPAINT_TELEA)[..., ::-1]
# textura: devolve um pouco de grão do próprio dourado
rng = np.random.default_rng(7)
ruido = rng.normal(0, 5, limpa.shape)
limpa = np.where(mask[..., None] > 0, np.clip(limpa + ruido, 0, 255), limpa).astype(np.uint8)
rgba2 = np.dstack([limpa, alpha])
Image.fromarray(rgba2, 'RGBA').save(OUT / 'moldura-fita.png', optimize=True)

geo = {
    'w': W, 'h': H,
    'janela': {'x': X0, 'y': Y0, 'w': X1 - X0 + 1, 'h': int(topo[X0:X1 + 1].max()) - Y0},
    'fita': {'x0': BX0, 'x1': BX1, 'topo': [[x, int(np.argmax(fita[:, x] > 0))] for x in range(BX0, BX1, 8) if fita[:, x].any()]},
}
(OUT / 'geo.json').write_text(json.dumps(geo), 'utf8')
print(geo['janela'], 'topo fita min/max', topo[X0:X1+1].min(), topo[X0:X1+1].max())
