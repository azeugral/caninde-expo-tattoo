"""Logos do carrossel de patrocinadores: recorta, limpa ruído do recorte e aplica contorno creme
para a marca ficar evidente sobre o fundo escuro do site."""
import sys
from PIL import Image, ImageFilter, ImageChops

def contorno(src, dst, larg_final=640, raio=None, cor=(239, 230, 207)):
    im = Image.open(src).convert('RGBA')
    a = im.getchannel('A').point(lambda v: 0 if v < 60 else v)   # tira o ruído do recorte
    a = a.filter(ImageFilter.MedianFilter(3)) if True else a
    # descarta pedaços soltos (restos do recorte): fica só o que tem pelo menos 0,5% da maior peça
    import numpy as np
    from scipy import ndimage
    arr = np.array(a); lab, n = ndimage.label(arr > 90)
    if n > 1:
        tam = ndimage.sum(np.ones_like(arr), lab, range(1, n + 1)); lim = tam.max() * 0.005
        fora = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t < lim])
        # pedaço pequeno só some se estiver longe da peça principal (não apaga pingos de letra)
        prin = ndimage.binary_dilation(np.isin(lab, [int(tam.argmax()) + 1]), iterations=max(6, arr.shape[1] // 60))
        arr[fora & ~prin] = 0
        a = Image.fromarray(arr)
    im.putalpha(a)
    im = im.crop(im.getbbox())
    esc = larg_final / im.width
    im = im.resize((larg_final, round(im.height * esc)), Image.LANCZOS)
    r = raio or max(4, round(larg_final * 0.009))
    pad = r * 3
    base = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    base.paste(im, (pad, pad), im)
    m = base.getchannel('A').point(lambda v: 255 if v > 90 else 0)
    for _ in range(r):
        m = m.filter(ImageFilter.MaxFilter(3))
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    fundo = Image.new('RGBA', base.size, cor + (0,))
    fundo.putalpha(m)
    out = Image.alpha_composite(fundo, base)
    out = out.crop(out.getbbox())
    out.save(dst, 'WEBP', quality=90, method=6)
    print(dst, out.size)

if __name__ == '__main__':
    contorno(sys.argv[1], sys.argv[2])
