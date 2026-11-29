"""Makes the PDF brochures crisp: swaps the variable woff2 fonts for static TrueType files (Chrome embeds variable
fonts as Type 3 glyphs, which many PDF viewers and phone previewers draw pixelated) and uses high-resolution logo and QR images.
Run from the repo folder:  python3 tools/harden_brochures.py   (idempotent; then run make_print_brochures.py and print each html to PDF)"""
import re, os, qrcode
from PIL import Image
B = 'brochures/'
FACES = []
for w in (300, 400, 500, 600, 700): FACES.append(f"@font-face{{font-family:CG;font-weight:{w};src:url(fonts/CG-{w}.ttf) format('truetype')}}")
for w in (300, 400, 500, 600):      FACES.append(f"@font-face{{font-family:CGI;font-style:italic;font-weight:{w};src:url(fonts/CGI-{w}.ttf) format('truetype')}}")
for w in (300, 400, 500, 600):      FACES.append(f"@font-face{{font-family:Jost;font-weight:{w};src:url(fonts/Jost-{w}.ttf) format('truetype')}}")
STATIC = "\n".join(FACES)
FILES = ['suite-100-brochure.html', 'suite-101-brochure.html', 'suite-100-mls-brochure.html', 'suite-101-mls-brochure.html', '8424-annsbury-brochure.html']
# high-resolution assets
logo = Image.open('site/assets/logo-cr-gold.png').convert('RGBA')          # 539x600 with alpha
r, g, b, a = logo.split(); black = Image.merge('RGBA', (r.point(lambda v: 11), g.point(lambda v: 11), b.point(lambda v: 11), a))
black.save(B + 'logo-cr-black-hires.png')
for name, url in (('qr-suite-100.png', 'https://centralerealty.com/suite-100/'), ('qr-suite-101.png', 'https://centralerealty.com/suite-101/'),
                  ('qr-annsbury.png', 'https://centralerealty.com/for-lease/annsbury-fourplex/'), ('qr-grand-blanc.png', 'https://centralerealty.com/properties/grand-blanc-land/')):
    q = qrcode.QRCode(border=1, box_size=40); q.add_data(url); q.make(fit=True)
    q.make_image(fill_color='black', back_color='white').convert('RGB').save(B + name)
for f in FILES:
    s = open(B + f, encoding='utf-8').read()
    s = re.sub(r"@font-face\{font-family:CG;font-weight:300 700;src:url\([^)]*\)\}\n@font-face\{font-family:CGI;[^\n]*\n@font-face\{font-family:Jost;[^\n]*", STATIC, s, count=1)
    s = s.replace('../branding-kit/logos/logo-cr-black.png', 'logo-cr-black-hires.png')
    open(B + f, 'w', encoding='utf-8').write(s)
    print('hardened', f, s.count('fonts/CG-300.ttf'))
