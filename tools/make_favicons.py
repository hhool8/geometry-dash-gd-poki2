from PIL import Image
import os

root = os.path.dirname(__file__)
png = os.path.join(root, '..', 'assets', 'icon', 'favicon-512x512.png')
ico = os.path.join(root, '..', 'assets', 'icon', 'favicon.ico')
if not os.path.exists(png):
    raise SystemExit('Source PNG not found: ' + png)
img = Image.open(png).convert('RGBA')
# ensure a square base
img = img.resize((512,512), Image.LANCZOS)
# Save multi-size ICO
sizes = [(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)]
img.save(ico, format='ICO', sizes=sizes)
print('Wrote', ico)
