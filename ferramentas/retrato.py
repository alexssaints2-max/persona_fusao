"""Monta o retrato do verso da carta: python3 ferramentas/retrato.py <imagem> <slug>"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
src, slug = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
im = im.crop(im.getchannel('A').getbbox())  # tira a margem transparente
W, H = 320, 478
bg = Image.new('RGB', (W, H), (14, 20, 51))
glow = Image.new('L', (W, H), 0)
ImageDraw.Draw(glow).ellipse((-60, 40, W + 60, H - 20), fill=150)
glow = glow.filter(ImageFilter.GaussianBlur(60))
bg = Image.composite(Image.new('RGB', (W, H), (43, 58, 143)), bg, glow)
# retratos altos ocupam a largura e perdem um pouco do corpo, para o rosto ficar do mesmo tamanho
s = min(max(H * 0.78 / im.height, W * 0.80 / im.width), 1.3)
w, h = round(im.width * s), round(im.height * s)
p = im.resize((w, h), Image.LANCZOS)
topo = round(H * 0.22)
bg.paste(p, ((W - w) // 2, topo), p)
pasta = os.path.join(os.path.dirname(__file__), '..', 'site', 'img', 'retratos')
os.makedirs(pasta, exist_ok=True)
bg.save(os.path.join(pasta, f'{slug}.webp'), 'WEBP', quality=85)
bg.save(f'/tmp/retrato-{slug}.png')
print(slug, im.size)
