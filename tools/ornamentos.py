# -*- coding: utf-8 -*-
"""Adornos da Canindé Expo (09/12/2026): volutas douradas no estilo da moldura do cartaz.
Traço cheio e com pressão (grosso no meio, fino nas pontas), estrela de 4 pontas do logo.
Gera img/orn/divisor.svg, img/orn/canto.svg e img/orn/estrela.svg.
Rodar da pasta expo/:  python -I tools/ornamentos.py"""
import math, os

OURO = ('<linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#f7dc8e"/><stop offset=".45" stop-color="#d9a83e"/>'
        '<stop offset="1" stop-color="#9a6d27"/></linearGradient>')


def bez(p0, p1, p2, p3, n):
    out = []
    for i in range(n):
        t = i / (n - 1); u = 1 - t
        out.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out


def espiral(c, r0, a0, voltas, k, sentido, n=90):
    """Espiral log a partir do ângulo a0 (rad), raio r0, fechando para dentro."""
    pts = []
    for i in range(n):
        t = i / (n - 1)
        a = a0 + sentido * voltas * 2 * math.pi * t
        r = r0 * math.exp(-k * t)
        pts.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
    return pts


def voluta(s, c, r0, a0, voltas, sentido, k=1.45, ctrl=None):
    """Caule de s até a espiral (centro c), seguindo a tangente de entrada."""
    esp = espiral(c, r0, a0, voltas, k, sentido)
    e0 = esp[0]
    # tangente da espiral no início
    tx, ty = esp[1][0] - esp[0][0], esp[1][1] - esp[0][1]
    L = math.hypot(tx, ty); tx, ty = tx / L, ty / L
    d = math.dist(s, e0)
    p2 = (e0[0] - tx * d * .45, e0[1] - ty * d * .45)
    p1 = ctrl or (s[0] + (p2[0] - s[0]) * .35, s[1] + (p2[1] - s[1]) * .35)
    return bez(s, p1, p2, e0, 50) + esp[1:]


def fita(pts, w0, wm, w1, pico=.42):
    """Polígono de largura variável em volta da linha central (pena de pressão)."""
    n = len(pts)
    # comprimento acumulado
    acc = [0]
    for i in range(1, n):
        acc.append(acc[-1] + math.dist(pts[i - 1], pts[i]))
    T = acc[-1]
    esq, dir_ = [], []
    for i, p in enumerate(pts):
        t = acc[i] / T
        if t < pico:
            w = w0 + (wm - w0) * math.sin(t / pico * math.pi / 2)
        else:
            w = w1 + (wm - w1) * math.cos((t - pico) / (1 - pico) * math.pi / 2)
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * w / 2, dx / L * w / 2
        esq.append((p[0] + nx, p[1] + ny)); dir_.append((p[0] - nx, p[1] - ny))
    poly = esq + dir_[::-1]
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in poly) + 'Z'


def espelho_x(d, cx):
    """Espelha um path M/L/Z no eixo vertical x=cx."""
    out = []
    for tok in d.replace('M', ' M').replace('L', ' L').replace('Z', ' Z').split():
        if tok in ('Z',):
            out.append('Z'); continue
        cmd, xy = tok[0], tok[1:]
        x, y = map(float, xy.split(','))
        out.append(f'{cmd}{2 * cx - x:.2f},{y:.2f}')
    return ''.join(o if o == 'Z' else o for o in out)


def estrela(cx, cy, R, r):
    """Estrela de 4 pontas com lados côncavos (a do logo)."""
    pts = []
    for i in range(8):
        a = -math.pi / 2 + i * math.pi / 4
        rr = R if i % 2 == 0 else r
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = f'M{pts[0][0]:.2f},{pts[0][1]:.2f}'
    for i in range(1, 9):
        p = pts[i % 8]
        d += f' Q{cx:.2f},{cy:.2f} {p[0]:.2f},{p[1]:.2f}' if i % 2 == 1 else f' L{p[0]:.2f},{p[1]:.2f}'
    # pontas côncavas: curva passando perto do centro
    d2 = f'M{pts[0][0]:.2f},{pts[0][1]:.2f}'
    for i in range(1, 5):
        p = pts[(i * 2) % 8]
        d2 += f' Q{cx:.2f},{cy:.2f} {p[0]:.2f},{p[1]:.2f}'
    return d2 + 'Z'


def svg(vb, corpo, nome):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><defs>{OURO}</defs>'
         f'<g fill="url(#g)">{corpo}</g></svg>')
    os.makedirs('img/orn', exist_ok=True)
    open(f'img/orn/{nome}.svg', 'w', encoding='utf-8').write(s)
    print(nome, len(s), 'bytes')


# ---------- divisor: volutas em C abraçando a estrela + haste longa com voluta na ponta (480 x 80) ----------
W, H, CX, CY = 480, 80, 240, 40
lado = []
# C de cima: sai do flanco da estrela, sobe e enrola para dentro
lado.append(fita(voluta((CX - 20, CY - 3), (CX - 66, CY - 16), 12, math.pi * .5, 1.25, 1, k=1.3, ctrl=(CX - 40, CY - 4)), 1.4, 5.6, 1.1))
# C de baixo (menor), espelho vertical aproximado
lado.append(fita(voluta((CX - 20, CY + 3), (CX - 56, CY + 15), 9.5, -math.pi * .5, 1.2, -1, k=1.3, ctrl=(CX - 36, CY + 4)), 1.2, 4.6, 1))
# haste longa, do C para fora, terminando em voluta que enrola para cima
lado.append(fita(voluta((CX - 74, CY + 2), (CX - 206, CY - 8), 10, math.pi * .5, 1.3, 1, k=1.35, ctrl=(CX - 140, CY + 8)), 1.2, 4.8, 1))
# folha sob a haste
lado.append(fita(bez((CX - 120, CY + 6), (CX - 136, CY + 16), (CX - 156, CY + 15), (CX - 170, CY + 10), 30), .6, 3.2, .4, pico=.45))
# folha sobre a haste
lado.append(fita(bez((CX - 160, CY + 1), (CX - 172, CY - 10), (CX - 186, CY - 12), (CX - 196, CY - 9), 30), .6, 2.6, .4, pico=.45))
perolas = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{2 * CX - x}" cy="{y}" r="{r}"/>' for x, y, r in [(CX - 96, CY - 6, 2.6), (CX - 232, CY + 1, 2)])
corpo = ''.join(f'<path d="{d}"/><path d="{espelho_x(d, CX)}"/>' for d in lado)
corpo += f'<path d="{estrela(CX, CY, 21, 4.5)}"/>' + perolas
svg(f'0 0 {W} {H}', corpo, 'divisor')
dir_ = ''.join(f'<path d="{espelho_x(d, CX)}"/>' for d in lado) + f'<path d="{estrela(CX, CY, 21, 4.5)}"/>' + ''.join(f'<circle cx="{2 * CX - x}" cy="{y}" r="{r}"/>' for x, y, r in [(CX - 96, CY - 6, 2.6), (CX - 232, CY + 1, 2)])
svg(f'{CX - 22} 0 {W - CX + 22} {H}', dir_, 'linha')

# ---------- canto: L duplo com volutas nas pontas (150 x 150), virado por CSS ----------
def diag(d):
    out = []
    for tok in d.replace('M', ' M').replace('L', ' L').replace('Z', ' Z').split():
        if tok == 'Z': out.append('Z'); continue
        x, y = map(float, tok[1:].split(','))
        out.append(f'{tok[0]}{y:.2f},{x:.2f}')
    return ''.join(out)
partes = []
# braço externo grosso, enrola para dentro na ponta
partes.append(fita(voluta((6, 7), (124, 24), 12, -math.pi / 2, 1.3, 1, k=1.35, ctrl=(60, 3)), 3, 6.6, 1.3))
# linha interna fina, paralela e mais curta, com voluta pequena
partes.append(fita(voluta((18, 17), (78, 27), 6.5, -math.pi / 2, 1.2, 1, k=1.3, ctrl=(44, 15)), 1.3, 3.2, .8))
partes += [diag(d) for d in partes]
corpo = ''.join(f'<path d="{d}"/>' for d in partes) + '<circle cx="36" cy="36" r="3"/>'
corpo += f'<path d="{estrela(11, 11, 11, 2.6)}"/>'
for nome, tr in [('tl', ''), ('tr', 'translate(150 0) scale(-1 1)'), ('bl', 'translate(0 150) scale(1 -1)'), ('br', 'translate(150 150) scale(-1 -1)')]:
    svg('0 0 150 150', f'<g transform="{tr}">{corpo}</g>', 'canto-' + nome)

# ---------- estrela solta (brilho) ----------
svg('0 0 40 40', f'<path d="{estrela(20, 20, 19, 3.2)}"/>', 'estrela')
