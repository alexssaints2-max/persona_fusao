"""Monta o retrato de uma página com dois personagens: python3 ferramentas/retrato_par.py <img1> <img2> <slug>"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
a, b, slug = sys.argv[1], sys.argv[2], sys.argv[3]
# posição horizontal de cada um (opcional): retrato_par.py a b slug 0.40 0.70
x1, x2 = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.40, 0.70)
W, H = 320, 478
bg = Image.new('RGB', (W, H), (14, 20, 51))
glow = Image.new('L', (W, H), 0)
ImageDraw.Draw(glow).ellipse((-60, 40, W + 60, H - 20), fill=150)
glow = glow.filter(ImageFilter.GaussianBlur(60))
bg = Image.composite(Image.new('RGB', (W, H), (43, 58, 143)), bg, glow)
# o primeiro fica atrás, à esquerda e um pouco mais alto; o segundo na frente, à direita
for src, cx, topo in ((a, x1, 0.20), (b, x2, 0.30)):
    im = Image.open(src).convert('RGBA')
    im = im.crop(im.getchannel('A').getbbox())
    s = max((H - H * topo) / im.height, W * 0.55 / im.width)  # chega até a borda de baixo
    w, h = round(im.width * s), round(im.height * s)
    p = im.resize((w, h), Image.LANCZOS)
    bg.paste(p, (round(W * cx - w / 2), round(H * topo)), p)
pasta = os.path.join(os.path.dirname(__file__), '..', 'site', 'img', 'retratos')
bg.save(os.path.join(pasta, f'{slug}.webp'), 'WEBP', quality=85)
bg.save(f'/tmp/retrato-{slug}.png')
print(slug)
