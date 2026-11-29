"""Turns brochures/8424-annsbury-brochure.html (the print brochure) into the web version
tools/annsbury_brochure_web.html (all CSS scoped under .bro).
Run: python3 tools/make_web_brochure.py   (then python3 tools/build_site.py)"""
import re,os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
src=open(os.path.join(ROOT,'brochures','8424-annsbury-brochure.html'),encoding='utf-8').read()
css=re.search(r'<style>(.*?)</style>',src,re.S).group(1)
body=re.search(r'<body>(.*)</body>',src,re.S).group(1)
CLS="sheet top brand rule pricebox tag sub photos a stats soon body lbl hi move tot foot row agent contact qrbox qr disc hd plans gal note col mls mlsbtn".split()
# ---- body: no prices, scoped class names ----
# rent, deposit and MLS link are shown on the web brochure too (requested for 8424 at $2,000/mo)
body=body.replace('<h1>','<div class="b-h1">').replace('</h1>','</div>').replace('<h2>','<div class="b-h2">').replace('</h2>','</div>')
body=body.replace('../branding-kit/logos/logo-cr-black.png','../../../assets/images/logo-cr-black.png').replace('src="logo-cr-black-hires.png"','src="../../../assets/images/logo-cr-black.png"')
body=body.replace('../site/assets/images/','../../../assets/images/').replace('../site/assets/equal-housing.png','../../../assets/equal-housing.png')
body=body.replace('src="qr-annsbury.png"','src="../../../assets/images/qr-annsbury.png"')
def cls(m):
    return 'class="'+' '.join('b-'+t if t in CLS else t for t in m.group(1).split())+'"'
body=re.sub(r'class="([^"]*)"',cls,body)
css=css.replace('CGI,serif','"Cormorant Garamond",serif').replace('CG,serif','"Cormorant Garamond",serif')
body=body.replace('class="b-sheet"','class="b-sheet"')
# image sizes + alt text (layout shift, accessibility)
from PIL import Image
ALT={'logo-cr-black.png':'Centrale Realty','annsbury-exterior.jpg':'Brick and stone townhouses on Annsbury Drive','annsbury-kitchen-2.jpg':'Kitchen with maple cabinets, granite counters and stainless steel appliances','annsbury-kitchen-1.jpg':'Kitchen and dinette with a patio door','annsbury-3d-plan-garage-right.jpg':'3D floor plan of 8424 Annsbury Drive','annsbury-exterior-twilight.jpg':'The townhouses at twilight','annsbury-living.jpg':'Living room','annsbury-closets.jpg':'Closet and storage space','qr-annsbury.png':'QR code for the Annsbury Drive page','equal-housing.png':'Equal Housing Opportunity'}
def fiximg(m):
    tag=m.group(0); f=re.search(r'src="([^"]+)"',tag).group(1); name=os.path.basename(f)
    path=os.path.join(ROOT,'site','assets','images',name) if os.path.exists(os.path.join(ROOT,'site','assets','images',name)) else os.path.join(ROOT,'site','assets',name)
    w,h=Image.open(path).size
    tag=tag.replace('alt=""','alt="'+ALT.get(name,'')+'"')
    return tag.replace('<img ','<img width="%d" height="%d" '%(w,h),1)
body=re.sub(r'<img [^>]*>',fiximg,body)
# ---- css: scope under .bro ----
css=re.sub(r'@font-face\{[^}]*\}','',css)
css=re.sub(r'@page\{[^}]*\}','',css)
css=re.sub(r':root\{[^}]*\}','',css)
css=re.sub(r'\*\{[^}]*\}','',css)
css=re.sub(r'html,body\{[^}]*\}','',css)
css=re.sub(r'(?<![.\w-])body\{[^}]*\}','',css)
css=re.sub(r'@media print\{[^}]*\}\}?','',css)
out=[]
for sel,decl in re.findall(r'([^{}]+)\{([^{}]*)\}',css):
    sels=[]
    for s in sel.split(','):
        s=s.strip()
        if not s: continue
        s=re.sub(r'\.(\w+)',lambda m:'.b-'+m.group(1) if m.group(1) in CLS else m.group(0),s)
        s=re.sub(r'(^|\s)h1\b',r'\1.b-h1',s); s=re.sub(r'(^|\s)h2\b',r'\1.b-h2',s)
        sels.append('.bro '+s)
    out.append(','.join(sels)+'{'+decl+'}')
scoped='\n'.join(out)
extra='''
.bro{--ink:#1a1a1a;--gold:#baa383;--gold-deep:#7d6849;--tint:#f6f1e8;--line:#d9d2c5;--mute:#5b5750;font-family:Jost,Arial,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.bro *{box-sizing:border-box}
.bro .b-sheet{box-shadow:0 2px 14px rgba(0,0,0,.22);margin:0 auto 24px}
.bro .b-actions{text-align:center;margin:0 0 22px}
.bro .b-sheet p,.bro .b-sheet ul,.bro .b-sheet li,.bro .b-sheet table{max-width:none}
.bro .b-sheet .b-top{margin:0}
.bro figure{margin:0;max-width:none;width:auto}
.bro img{max-width:none;display:block}
.bro .b-photos figure,.bro .b-gal figure{width:auto}
.bro .b-plans img{display:inline-block;max-width:100%}
.bro .b-sheet table{margin-top:0}
@media (max-width:880px){.bro .b-sheet{zoom:.42;margin-bottom:10px}}
@media (max-width:520px){.bro .b-sheet{zoom:.36}}
@page{size:8.5in 11in;margin:0}
@media print{
 .skip,.topbar,.site-header,.site-footer,.page-title,.hero,.stg-strip,.mobile-cta,.noprint,.b-actions{display:none!important}
 html,body{background:#fff!important}
 .page-body{padding:0!important;margin:0!important}
 .wrap,.prose{max-width:none!important;padding:0!important;margin:0!important;width:auto!important}
 .bro .b-sheet{zoom:1!important;margin:0!important;box-shadow:none!important;height:10.9in!important;page-break-after:auto;break-after:auto}
 .bro .b-sheet+.b-sheet{page-break-before:always;break-before:page}
 .bro .b-sheet:last-child{page-break-after:avoid;break-after:avoid;height:10.9in!important}
 html,body{height:auto!important;min-height:0!important;margin:0!important}
 body>*:not(main):not(script):not(style){display:none!important}
 .bro{overflow:hidden;page-break-after:avoid;break-after:avoid}
 .page-body .wrap{display:block}
}
'''
open(os.path.join(HERE,'annsbury_brochure_web.html'),'w',encoding='utf-8').write('<style>'+scoped+extra+'</style>\n<div class="bro">\n<p class="b-actions noprint"><button type="button" class="btn btn-solid" onclick="window.print()">Print / Save as PDF</button> <a class="btn" href="../">&larr; Back to 8424 Annsbury Drive</a> <a class="btn" href="../../../assets/brochures/8424-annsbury-brochure-and-application.pdf" download>Download Brochure &amp; Application (PDF)</a></p>\n'+body+'\n</div>')
print('wrote',len(scoped),'chars css')
