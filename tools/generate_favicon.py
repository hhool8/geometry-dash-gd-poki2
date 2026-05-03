from PIL import Image, ImageDraw
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'icon', 'favicon-512x512.png')
W = H = 512
im = Image.new('RGBA', (W, H), '#ff9f00')
d = ImageDraw.Draw(im)
# draw inner rounded rect (blue)
margin = 32
d.rounded_rectangle([margin, margin, W-margin, H-margin], radius=40, fill='#00a3ff')
# draw yellow cube-like rect
g_margin = 64
cube = [g_margin+48, g_margin+56, g_margin+368, g_margin+256]
d.rounded_rectangle(cube, radius=16, fill='#ffd400', outline='#111111', width=8)
# eyes
d.rectangle([g_margin+80, g_margin+96, g_margin+120, g_margin+136], fill='#17d1ff', outline='#111111', width=6)
d.rectangle([g_margin+200, g_margin+96, g_margin+240, g_margin+136], fill='#17d1ff', outline='#111111', width=6)
# mouth
d.rounded_rectangle([g_margin+120, g_margin+168, g_margin+260, g_margin+196], radius=8, fill='#17d1ff', outline='#111111', width=6)

# ensure output dir exists
os.makedirs(os.path.dirname(OUT), exist_ok=True)
im.save(OUT)
print('Wrote', OUT)
