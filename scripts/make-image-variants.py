#!/usr/bin/env python3
"""
Make phone-sized copies of every photo under public/assets so pages can
offer them through srcset, plus WebP versions .htaccess serves to browsers
that accept WebP. Re-run after adding photos:

    python3 scripts/make-image-variants.py

For public/assets/home/foo.jpg (if wider than each size) it writes
foo-480w.jpg, foo-800w.jpg, foo-1200w.jpg, a .webp next to each (and next
to the original), and records the widths in src/data/imageVariants.json,
which src/lib/responsive.ts reads. Existing outputs are reused.
"""
import glob, json, os, re
from PIL import Image, ImageOps

WIDTHS = [480, 800, 1200]
ROOT = 'public'
MANIFEST = 'src/data/imageVariants.json'
VARIANT = re.compile(r'-\d+w\.jpe?g$', re.I)


def save_webp(jpg_path, im):
    webp = jpg_path + '.webp'
    if os.path.exists(webp):
        return
    im.save(webp, 'WEBP', quality=78, method=6)
    if os.path.getsize(webp) >= os.path.getsize(jpg_path) * 0.95:
        os.remove(webp)  # not worth it; .htaccess falls back to the JPEG


manifest = {}
for path in sorted(glob.glob(f'{ROOT}/assets/**/*', recursive=True)):
    if not re.search(r'\.jpe?g$', path, re.I) or VARIANT.search(path):
        continue
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    w, h = im.size
    if w < 600:
        continue
    if os.path.getsize(path) > 40_000:
        save_webp(path, im)
    stem, ext = os.path.splitext(path)
    made = []
    for target in WIDTHS:
        if target >= w * 0.9:
            continue
        out = f'{stem}-{target}w{ext}'
        if not os.path.exists(out):
            small = im.resize((target, round(h * target / w)), Image.LANCZOS)
            small.save(out, 'JPEG', quality=80, optimize=True, progressive=True)
        save_webp(out, Image.open(out).convert('RGB'))
        made.append(target)
    if made:
        manifest['/' + os.path.relpath(path, ROOT).replace(os.sep, '/')] = {'w': w, 'v': made}

with open(MANIFEST, 'w') as f:
    json.dump(manifest, f, indent=0, sort_keys=True)
print(f'{len(manifest)} photos have smaller versions; manifest -> {MANIFEST}')
