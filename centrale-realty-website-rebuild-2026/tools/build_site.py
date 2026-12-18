"""Regenerates every HTML page, sitemap.xml, robots.txt, 404.html etc. in ../site.
Run: python3 tools/build_site.py   (then python3 tools/audit.py)"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from legal_text import TERMS,LEGAL
SITE=os.path.join(os.path.dirname(HERE),"site")
ORG="Centrale Realty, Inc."
ADDR="2490 Walton Boulevard, Ste 103, Rochester Hills, MI 48309"
NAV=[("for-sale/","For Sale"),("commercial-space/","Commercial"),("properties/","Properties"),("for-lease/","For Lease"),("construction-services/","Construction"),("contact-us/","Contact")]
import hashlib
CSSV=hashlib.md5(open(os.path.join(SITE,"styles.css"),"rb").read()).hexdigest()[:8]
IDX=""
JSONLD='''
  <script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"RealEstateAgent","@id":"https://centralerealty.com/#organization","name":"Centrale Realty, Inc.","url":"https://centralerealty.com/","telephone":"+1-248-656-8830","faxNumber":"+1-248-694-9344","email":"info@centralerealty.com","foundingDate":"1984","hasMap":"https://www.google.com/maps/search/?api=1&query=2490+Walton+Blvd+Ste+103+Rochester+Hills+MI+48309","image":"https://centralerealty.com/assets/images/og-image.jpg","logo":"https://centralerealty.com/assets/logo-cr-gold.png","address":{"@type":"PostalAddress","streetAddress":"2490 Walton Boulevard, Ste 103","addressLocality":"Rochester Hills","addressRegion":"MI","postalCode":"48309","addressCountry":"US"},"areaServed":["Metro Detroit, MI","Oakland County, MI","Macomb County, MI"]},{"@type":"WebSite","@id":"https://centralerealty.com/#website","url":"https://centralerealty.com/","name":"Centrale Realty, Inc.","publisher":{"@id":"https://centralerealty.com/#organization"}}]}</script>'''
SHARED_JS="""<script>(function(){var R=[[".hero-copy .sub","rv-down",0],[".hero-copy h1","rv-down",140],[".hero-copy .btn,.hero-copy .btn-link","rv-fade",420],[".welcome .sub,.services-head .sub,.split-text .sub,.cta .sub","rv-down",0],[".welcome h2,.services-head h2,.split-text h2,.cta h2","rv-down",120],[".welcome p,.split-text p,.cta p,.prose > p,.prose > ul,.prose > h2,.prose > h3,.prose > figure,.prose > address","rv-up",200],[".welcome .kb","rv-right",200],[".acc,.services-head+*","rv-up",150],[".btn-link,.cta .btn,.prose .btn","rv-fade",360]];var seen=new Set();var els=[];R.forEach(function(r){document.querySelectorAll(r[0]).forEach(function(e){if(seen.has(e))return;seen.add(e);e.classList.add("rv",r[1]);e.style.setProperty("--d",r[2]+"ms");els.push(e)})});if(matchMedia("(prefers-reduced-motion: reduce)").matches||!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("is-visible")});}else{var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add("is-visible");io.unobserve(x.target)}})},{threshold:.12});els.forEach(function(e){io.observe(e)})}var t=document.getElementById("menu-toggle");function sync(){if(t)t.setAttribute("aria-expanded",t.checked?"true":"false")}function close(){if(t&&t.checked){t.checked=false}sync()}if(t){t.addEventListener("change",sync);document.querySelectorAll(".primary a").forEach(function(a){a.addEventListener("click",close)});addEventListener("pageshow",close);addEventListener("keydown",function(e){if(e.key==="Escape")close()});matchMedia("(min-width:1101px)").addEventListener("change",close);document.addEventListener("click",function(e){if(t.checked&&!e.target.closest(".site-header"))close()});sync()}var v=document.querySelector("video[autoplay]");if(v&&matchMedia("(prefers-reduced-motion:reduce)").matches){v.removeAttribute("autoplay");v.pause()}})()</script>"""
EXTRA_HEAD={'contact-us/':'\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Where is Centrale Realty located?","acceptedAnswer":{"@type":"Answer","text":"Our office is at 2490 Walton Boulevard, Suite 103, Rochester Hills, Michigan 48309."}},{"@type":"Question","name":"What areas do you serve?","acceptedAnswer":{"@type":"Answer","text":"We have served the Metro Detroit area since 1984, with properties in Rochester Hills, Auburn Hills, Shelby Township, Chesterfield Township, Macomb Township, Troy, Birmingham, Royal Oak and Sterling Heights."}},{"@type":"Question","name":"What services do you offer?","acceptedAnswer":{"@type":"Answer","text":"Residential and commercial sales, leasing, vacant land and construction services, with representation for buyers, sellers and tenants."}},{"@type":"Question","name":"How do I schedule a consultation?","acceptedAnswer":{"@type":"Answer","text":"Call (248) 656-8830 or email info@centralerealty.com and one of our agents will be in touch."}},{"@type":"Question","name":"Do you build homes?","acceptedAnswer":{"@type":"Answer","text":"We build spec homes and list them for sale once they are complete. Our homes are built by our affiliates, L&R Homes Inc and Town Properties LLC."}},{"@type":"Question","name":"Do you handle rentals?","acceptedAnswer":{"@type":"Answer","text":"Yes. We specialize in rentals across Metro Detroit, from corporate housing in Rochester Hills to duplexes and townhomes in Shelby Township and Chesterfield Township."}}]}</script>'}
def shell(path,title,desc,main,home=False,overlay=False,abs_root=False,noindex=False):
    depth=path.count("/"); r="/" if abs_root else "../"*depth
    url="https://centralerealty.com/"+path
    head_extra=f'''
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Centrale Realty, Inc.">
  <meta property="og:image" content="https://centralerealty.com/assets/images/og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0b0b0b">
  <link rel="manifest" href="{r}site.webmanifest">'''
    if noindex: head_extra+='\n  <meta name="robots" content="noindex">'
    crumbs=""
    if not home and not noindex:
        name=title.split(" | ")[0].replace("&amp;","&").replace('"','')
        crumbs='\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://centralerealty.com/"},{"@type":"ListItem","position":2,"name":"'+name+'","item":"'+url+'"}]}</script>'
    lcp='<link rel="preload" as="image" href="'+r+'assets/images/hero-poster.jpg" fetchpriority="high">\n  ' if home else ''
    canon="" if noindex else f'<link rel="canonical" href="{url}">'

    items=[]
    for u,t in NAV:
        cls=' class="nav-contact"' if u=="contact-us/" else ''
        cur=' aria-current="page"' if u==path else ''
        items.append(f'<a{cls} href="{r}{u}"{cur}>{t}</a>')
    nav="".join(items)
    foot_links="".join(f'<li><a href="{r}{u}">{t}</a></li>' for u,t in NAV[:5])
    html=f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script>document.documentElement.className+=" js"</script>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  {canon}
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">{head_extra}
  {lcp}<link rel="preload" as="font" type="font/woff2" crossorigin href="{r}assets/fonts/cormorant-garamond-normal.woff2">
  <link rel="preload" as="font" type="font/woff2" crossorigin href="{r}assets/fonts/jost-normal.woff2">
  <link rel="icon" href="{r}assets/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon.png">
  <link rel="icon" type="image/png" sizes="192x192" href="{r}assets/favicon-192.png">
  <link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{r}styles.css?v={CSSV}">{JSONLD if home else ""}{crumbs}{EXTRA_HEAD.get(path,"")}
</head>
<body class="{'home' if home else ('inner overlay' if overlay else 'inner')}">
  <a class="skip" href="#main">Skip to content</a>
  <aside class="topbar" aria-label="Contact information"><div class="wrap"><span class="addr">{ADDR}</span><a href="tel:+12486568830">(248) 656-8830</a><a href="mailto:info@centralerealty.com">info@centralerealty.com</a></div></aside>
  <header class="site-header">
    <div class="wrap bar">
      <a class="logo" href="{r or './'}" aria-label="Centrale Realty home"><img class="logo-mark" src="{r}assets/logo-cr-gold.png" alt="" width="58" height="64"><span class="logo-text"><b>CENTRALE</b><span>REALTY</span></span></a>
      <input type="checkbox" id="menu-toggle" class="menu-toggle" aria-label="Toggle menu">
      <label for="menu-toggle" class="burger"><span class="sr">Menu</span><i></i><i></i><i></i></label>
      <nav class="primary" aria-label="Primary">{nav}</nav>
      <a class="btn" href="{r}contact-us/">Contact Us</a>
    </div>
  </header>
{main}
  <footer class="site-footer">
    <div class="wrap">
      <div class="foot-grid">
        <div><h2>Address</h2><img class="foot-logo" src="{r}assets/logo-cr-gold.png" alt="Centrale Realty C/R logo" width="58" height="64" loading="lazy"><address>{ORG}<br><a href="https://www.google.com/maps/dir/?api=1&amp;destination=2490+Walton+Blvd+Ste+103+Rochester+Hills+MI+48309" target="_blank" rel="noopener">2490 Walton Boulevard, Ste 103<br>Rochester Hills, MI 48309</a></address></div>
        <div><h2>Contact</h2><a href="mailto:info@centralerealty.com">info@centralerealty.com</a><br>Office <a href="tel:+12486568830">(248) 656-8830</a><br>Fax (248) 694-9344</div>
        <div><h2>Services</h2><ul>{foot_links}</ul></div>
        <div><h2>Legal</h2><ul><li><a href="{r}terms-of-use/">Terms of Use</a></li><li><a href="{r}legal/">Privacy &amp; Legal</a></li><li><a href="{r}contact-us/">Contact Us</a></li><li><a href="{r}sitemap/">Sitemap</a></li></ul></div>
        <div><h2>Equal Housing</h2><img src="{r}assets/equal-housing-white.png" alt="Equal Housing Opportunity" width="64" height="64"></div>
      </div>
      <div class="foot-bottom"><span>&copy; 2026 {ORG} All Rights Reserved</span><span>Serving Metro Detroit since 1984</span></div>
    </div>
  </footer>
  <div class="mobile-cta" role="region" aria-label="Call or schedule a consultation"><a class="mc-call" href="tel:+12486568830">Call (248) 656-8830</a><a class="mc-sched" href="{r}contact-us/">Schedule Consultation</a></div>
  {SHARED_JS}
</body>
</html>
'''
    if path.endswith(".html"):
        open(os.path.join(SITE,path),"w").write(html); return
    d=os.path.join(SITE,path); os.makedirs(d,exist_ok=True) if path else None
    open(os.path.join(d,"index.html") if path else os.path.join(SITE,"index.html"),"w").write(html)

# pages that stay out of search results and the sitemap (still reachable by link)
NOINDEX_PAGES={'for-lease/annsbury-fourplex/brochure/'}
def page(path,title,desc,h1,body,home=False,banner=None):
    depth=path.count("/"); r="../"*depth
    tags=''
    if banner and banner[0]=='slides':
        lz=' loading="lazy"'; fp=' fetchpriority="high"'
        imgs=''.join(f'<img src="{r}assets/images/{f}" alt="{a}" width="1600" height="686"{fp if k==0 else lz}>' for k,(f,a) in enumerate(banner[1]))
        tags=''.join(f'<span class="stg-tag" style="animation-name:stgfade{len(banner[1])};animation-duration:{len(banner[1])*(4 if len(banner[1])>10 else 5)}s;animation-delay:{k*(4 if len(banner[1])>10 else 5)}s">Staged &ndash; Furniture not included</span>' for k,(f,a) in enumerate(banner[1]) if 'virtually staged' in a and not (len(banner)>2 and banner[2]=='nolabel'))
        media=f'<div class="slides" data-n="{len(banner[1])}">{imgs}</div>'
    elif banner:
        media=f'<img src="{r}assets/images/{banner[0]}" alt="{banner[1]}" width="1600" height="686" fetchpriority="high">'
    else:
        media=''
    if banner:
        below=len(banner)>2 and banner[2]=='below'
        pb=tags if (banner[0]=='slides' and not below) else ''
        strip=f'<div class="stg-strip" aria-hidden="true">{tags.replace("stg-tag","stg-tag stg-below")}</div>' if (banner[0]=='slides' and below) else ''
        head=f'<section class="hero page-hero" aria-labelledby="page-title">{media}{pb}<div class="hero-copy"><h1 id="page-title">{h1}</h1></div></section>{strip}'
    else:
        head=f'<section class="page-title"><h1>{h1}</h1></section>'
    main=f'''  <main id="main">
    {head}
    <section class="page-body">
      <div class="wrap"><div class="prose">
      {body}
      </div></div>
    </section>
  </main>'''
    shell(path,title,desc,main,home,overlay=bool(banner),noindex=path in NOINDEX_PAGES)

TODO="<p>TODO: final copy from Centrale.</p>"

def svc(href,img,alt,label):
    return f'<div class="svc-item"><a class="img" href="{href}"><img src="assets/images/{img}" alt="{alt}" width="480" height="720" loading="lazy"></a><a class="btn" href="{href}">{label}</a></div>'
def acc(href,img,alt,label,desc,active=False):
    cls='acc-item is-active' if active else 'acc-item'
    return f'<a class="{cls}" href="{href}"><img src="assets/images/{img}" alt="{alt}" width="900" height="1000" loading="lazy"><span class="acc-text"><span class="acc-label">{label}</span><span class="acc-desc">{desc}</span><span class="acc-view">View &rarr;</span></span></a>'
home_main=f'''  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <video autoplay muted loop playsinline preload="metadata" poster="assets/images/hero-poster.jpg" aria-hidden="true"><source src="assets/video/hero.mp4?v=20261008" type="video/mp4"></video>
      <div class="hero-copy">
        <h1 id="hero-title">Serving Metro Detroit<br><em>since 1984</em></h1>
        <div class="hero-cta"><a class="btn" href="tel:+12486568830">Call (248) 656-8830</a></div>
      </div>
    </section>
    <section class="usp" aria-label="Why Centrale Realty"><ul class="wrap"><li><b>Serving</b><i>Metro Detroit since 1984</i></li><li><b>Specializing in</b><i>Residential &amp; Commercial</i></li><li><b>Services</b><i>Sales &middot; Leasing &middot; Construction</i></li><li><b>Broker License No.</b><i>6505204949</i></li></ul></section>

    <section class="band light">
      <div class="wrap welcome">
        <div>
          <span class="sub">Residential &amp; Commercial Real Estate</span>
          <h2>Welcome<br>to Centrale<br>Realty</h2>
          <p>Centrale Realty, Inc. is a full-service real estate company based in Rochester Hills, proudly serving the Metro Detroit area since 1984. We specialize in residential and commercial representation for buyers, sellers and tenants.</p>
          <p>Whether you are looking to sell, buy or lease a property, let Centrale put its knowledge to work for you. Call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:info@centralerealty.com">info@centralerealty.com</a>.</p>
          <a class="btn-link" href="contact-us/">Contact Us</a>
        </div>
        <div class="kb"><img src="assets/images/welcome-1.jpg" alt="Staged home office with built-in bookshelves and a wooden desk" width="550" height="825" loading="lazy"></div>
        <div class="kb tall-2"><img src="assets/images/welcome-2.jpg" alt="Staged white kitchen with a large island and pendant lighting" width="826" height="1239" loading="lazy"></div>
      </div>
    </section>

    <section class="band light-2" id="services">
      <div class="wrap">
        <div class="services-head">
          <span class="sub">Our Services</span>
          <h2>Real Estate<br>Services</h2>
        </div>
        <div class="acc" id="acc">
          {acc("for-sale/","acc-sale.jpg","Stone and brick home at twilight","For Sale","Residential and commercial properties.",True)}
          {acc("commercial-space/","suite-100-staged-workspace.jpg","Staged open office workspace at 2490 Walton Boulevard","Commercial","Office space in Rochester Hills and Auburn Hills.")}
          {acc("properties/","acc-land.jpg","Aerial view of land next to a neighborhood","Properties","Pine Woods, Falcon Estates and more.")}
          {acc("for-lease/","acc-lease.jpg","Brick duplex with attached two-car garages","For Lease","Metro Detroit rentals, from duplexes to corporate housing.")}
          {acc("construction-services/","acc-construction.jpg","Telehandler lifting masonry to scaffolding at a home under construction","Construction","New and luxury construction across Metro Detroit.")}
        </div>
      </div>
    </section>

    <section class="split dark on-dark">
      <div class="split-media"><img src="assets/images/split-office.jpg" alt="Two-storey brick and stone office building at 2490 Walton Boulevard" width="1000" height="860" loading="lazy"></div>
      <div class="split-text">
        <span class="sub">Commercial Space</span>
        <h2>Office Space<br>Near <em>Automation Alley</em></h2>
        <p>Close to I-75, M-59, Stellantis Headquarters, Henry Ford Rochester Hospital, the Village of Rochester Hills, Downtown Rochester and most major job hubs, with properties in Rochester Hills and Auburn Hills.</p>
        <a class="btn-link" href="commercial-space/">See Commercial Space</a>
      </div>
    </section>

    <section class="split light flip">
      <div class="split-media"><img src="assets/images/split-foundation.jpg" alt="Aerial view of a new home foundation with poured walls before framing" width="1000" height="860" loading="lazy"></div>
      <div class="split-text">
        <span class="sub">Construction Services</span>
        <h2>New &amp; Luxury<br><em>Construction</em></h2>
        <p>Specializing in new and luxury construction across the Metro Detroit area, including spec homes.</p>
        <a class="btn-link" href="construction-services/">Explore Construction</a>
      </div>
    </section>

    <section class="cta on-dark" id="contact-band">
      <div class="wrap">
        <span class="sub gold">Get In Touch</span>
        <h2>Contact Us Today</h2>
        <p>(248) 656-8830 &nbsp;·&nbsp; info@centralerealty.com</p>
        <a class="btn" href="contact-us/">Contact Us</a>
      </div>
    </section>
  </main>
  <script>(function(){{var items=document.querySelectorAll("#acc .acc-item");function on(i){{items.forEach(function(x){{x.classList.toggle("is-active",x===i)}})}}items.forEach(function(i){{i.addEventListener("mouseenter",function(){{on(i)}});i.addEventListener("focus",function(){{on(i)}});i.addEventListener("click",function(e){{if(matchMedia("(hover: none)").matches&&!i.classList.contains("is-active")){{e.preventDefault();on(i)}}}})}})}})();</script>
  <script>if(matchMedia("(prefers-reduced-motion: reduce)").matches){{document.querySelectorAll(".hero video,.banner video").forEach(function(v){{v.removeAttribute("autoplay");v.pause()}})}}</script>'''
shell("","Centrale Realty, Inc | Serving Metro Detroit Since 1984","Full-service real estate company based in Rochester Hills, serving Metro Detroit since 1984. Residential and commercial representation for buyers, sellers and tenants.",home_main,home=True)
CTA='<p>To learn more about any of our services, call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:info@centralerealty.com">info@centralerealty.com</a>.</p>'
page("for-sale/","Homes For Sale in Metro Detroit | Centrale Realty","Looking for a home in Metro Detroit? Centrale Realty agents offer personalized searches in Rochester Hills, Troy, Birmingham, Royal Oak and more.","Homes <em>For Sale</em>",f'''<p>Looking for a home in the Metro Detroit area? Our agents will gladly meet with you and conduct a personalized search based on your needs and preferences.</p>
    <p>Whether you are relocating to the area or simply ready for a new home, let our agents put their knowledge of the market to work for you. From luxury homes in Rochester Hills to properties in Macomb Township, Troy, Birmingham, Royal Oak, Sterling Heights and beyond, we will help you find the home of your dreams.</p>
    <h2>Newly Built <em>Homes</em></h2>
    <p>Looking for a newly built home? Our affiliate, L&amp;R Homes Inc, builds spec homes that Centrale Realty lists for sale. See the homes currently available on the <a href="https://landrhomes.com/homes-available" target="_blank" rel="noopener">L&amp;R Homes website<span class="sr"> (opens in a new tab)</span></a>, or call us at <a href="tel:+12486568830">(248) 656-8830</a> to arrange a showing.</p>
    {CTA}''',banner=('slides',[('slide-stratford.jpg','The Stratford at twilight'),('slide-majestic.jpg','The Majestic at twilight'),('slide-crestwood-front.jpg','The Crestwood at twilight')]))
page("properties/","Properties | Pine Woods &amp; Falcon Estates | Centrale Realty","Properties in Rochester Hills and Bruce Township, including Pine Woods and Falcon Estates, from Centrale Realty.","Our <em>Properties</em>",f'''<h2>New <em>Spec Homes</em></h2>
    <p>Our affiliates, L&amp;R Homes Inc and Town Properties LLC, build spec homes, and Centrale Realty lists each one for sale upon completion. Browse our current <a href="../for-sale/">homes for sale</a>, or <a href="../contact-us/">contact us</a> to learn about upcoming homes.</p>
    <h2>Pine Woods, Rochester Hills</h2>
    <p>Pine Woods is an exclusive enclave of 28 homesites in Rochester Hills, with municipal water and sewer, underground utilities and Avondale Schools. Its close proximity to major thoroughfares, Downtown Rochester and area shopping and entertainment keeps everything you need within easy reach. Call today to schedule a tour.</p>
    <figure class="plan"><a href="https://landrhomes.com/pine-woods" target="_blank" rel="noopener"><img src="../assets/images/pine-woods-site-plan.jpg" alt="Pine Woods site plan, Rochester Hills; select to view Pine Woods on the L&amp;R Homes website" width="1600" height="434" loading="lazy"></a><figcaption>Pine Woods site plan. <a href="https://landrhomes.com/pine-woods" target="_blank" rel="noopener">View Pine Woods on the L&amp;R Homes website<span class="sr"> (opens in a new tab)</span></a>.</figcaption></figure>
    <h2>Falcon Estates, Rochester Hills</h2>
    <p>Looking for a peaceful setting with city conveniences? Falcon Estates, also known as Sherwood Forest Estates, in beautiful Rochester Hills may be just what you are looking for. This luxury community is designed for busy individuals and families who want quiet surroundings close to I-75, M-59, Stellantis Headquarters, Henry Ford Rochester Hospital, Oakland University, Meadowbrook Theatre, the Village of Rochester Hills, Downtown Rochester and major job hubs.</p>
    <figure class="plan"><a href="https://landrhomes.com/falcon-estates-rochester-hills" target="_blank" rel="noopener"><img src="../assets/images/falcon-estates-site-plan.jpg" alt="Falcon Estates site plan showing completed construction and available lots; select to view Falcon Estates on the L&amp;R Homes website" width="1400" height="1082" loading="lazy"></a><figcaption>Falcon Estates site plan. <a href="https://landrhomes.com/falcon-estates-rochester-hills" target="_blank" rel="noopener">View Falcon Estates on the L&amp;R Homes website<span class="sr"> (opens in a new tab)</span></a>.</figcaption></figure>
    <h2>Featured Listing: Grand Blanc Land</h2>
    <p>7.79 acres of residential development land on S. Saginaw Street (M-54) in Grand Blanc Township, with 333 feet of frontage and water and sewer at the street. <a href="grand-blanc-land/">View the listing and download the brochure</a>.</p>
    <figure class="plan"><a href="grand-blanc-land/"><img src="../assets/images/gb-aerial-wide.jpg" alt="Aerial view of the Grand Blanc land with the 7.79 acre parcel outlined in red on S. Saginaw Street; select to view the listing" width="1088" height="590" loading="lazy"></a><figcaption>Subject property outlined in red. <a href="grand-blanc-land/">View the Grand Blanc listing</a>.</figcaption></figure>
    {CTA}''',banner=('slides',[('slide-land-aerial.jpg','Aerial view of land beside a neighborhood'),('slide-falcon-site-plan.jpg','Falcon Estates site plan'),('slide-pine-woods-site-plan.jpg','Pine Woods site plan, Rochester Hills'),('slide-pine-woods.jpg','Heritage home at twilight in Pine Woods'),('slide-falcon-estates.jpg','Brick and stone home with landscaped front steps')]))
page("for-lease/","Rentals in Metro Detroit | Centrale Realty","Metro Detroit rentals: luxury corporate housing in Rochester Hills and duplexes and townhomes in Shelby Twp and Chesterfield Twp.","Properties <em>For Lease</em>",f'''<div class="now-leasing nl-bg"><span class="nl-tag">Now Leasing</span><h2>Townhouses on <em>Annsbury Drive</em></h2><p>Three-bedroom townhouses in Shelby Township with attached garages and full basements. 8424 Annsbury is available now.</p><a class="btn btn-solid" href="annsbury-fourplex/">View the Annsbury Drive Townhouses</a></div>
    <p>We specialize in rental properties throughout Metro Detroit. Whether you are relocating to the area or simply looking for a new place to call home, one of our agents will be glad to help.</p>
    <p>From luxury corporate housing in Rochester Hills to duplexes and townhomes in Shelby Township and Chesterfield Township, every home offers premium features such as 3 to 4 bedrooms, full basements, 1 to 3 car garages and more.</p>
    <p>Looking for additional properties or areas? Contact one of our agents for a customized search.</p>
    {CTA}''',banner=('slides',[('duplex-banner.jpg','Brick duplex with attached two-car garages'),('townhomes-banner.jpg','Brick and stone townhomes with attached garages'),('slide-lease-living.jpg','Staged living room with vaulted ceiling and dining area'),('slide-lease-open-plan.jpg','Open-plan kitchen, dining and living area')]))
page("commercial-space/","Commercial Space in Rochester Hills & Auburn Hills | Centrale Realty","Commercial properties in Metro Detroit, including office space near Automation Alley with close access to I-75 and M-59.","Commercial <em>Space</em>",f'''<a class="nl-photo" href="../2490/" aria-label="View available office space at 2490 Walton Boulevard"><img src="../assets/images/office-banner.jpg" alt="Two-storey brick and stone office building at 2490 Walton Boulevard, Rochester Hills" width="1600" height="686" loading="lazy"><span class="nl-photo-cta">View available office space &rarr;</span></a><div class="now-leasing nl-bg-suite"><span class="nl-tag">Now Leasing</span><h2>Office Space at <em>2490 Walton Boulevard</em></h2><p>Office and medical space available in Rochester Hills.</p><a class="btn btn-solid" href="../2490/">View Available Office Space</a><span class="nl-note">Virtually staged &middot; furniture not included</span></div>
    <p>We offer commercial properties throughout Metro Detroit. If you are looking for office space near Automation Alley with close proximity to I-75, M-59, Stellantis Headquarters, Henry Ford Rochester Hospital, the Village of Rochester Hills, Downtown Rochester and most major job hubs, take a look at what we have to offer in Rochester Hills and Auburn Hills.</p>
    <p>For other properties and areas, contact one of our agents and we will search to meet your needs.</p>
    {CTA}''',banner=('slides',[('suite-100-staged-workspace.jpg','Suite 100 open workspace, virtually staged with desks; furniture not included'),('suite-100-staged-longtable.jpg','Suite 100 open workspace, virtually staged with a work table and desks; furniture not included'),('suite-100-staged-counter.jpg','Suite 100 open workspace seen over the built-in counter, virtually staged; furniture not included'),('suite-100-staged-roundtable.jpg','Suite 100 open workspace, virtually staged with a round table and counter stools; furniture not included'),('suite-100-staged-walnut.jpg','Suite 100 open workspace, virtually staged with a walnut conference table, lounge chairs and desks; furniture not included'),('suite-100-staged-gray.jpg','Suite 100 open workspace, virtually staged with a work table and a row of desks along the windows; furniture not included'),('suite-100-staged-longtable2.jpg','Suite 100 open workspace, virtually staged with a long work table and individual desks; furniture not included'),('office-banner.jpg','Two-storey brick and stone office building at 2490 Walton Boulevard, Rochester Hills')],'nolabel'))
page("construction-services/","Construction Services | Centrale Realty","New home construction and general contracting services in Metro Detroit.","Construction <em>Services</em>",f'''<p>Specializing in new and luxury construction across the Metro Detroit area.</p>
    <ul>
      <li>Project management and site coordination</li>
      <li>Custom trim</li>
      <li>Kitchen rehabs</li>
      <li>Commercial properties</li>
    </ul>
    <p>New home construction: <a href="https://www.landrhomes.com">www.landrhomes.com</a><br>General contracting services: <a href="http://www.lrgeneralcontracting.com">www.lrgeneralcontracting.com</a></p>
    <figure class="plan"><img src="../assets/images/new-construction-banner.jpg" alt="Aerial view of a newly built stone home at dusk" width="1600" height="686" loading="lazy"><figcaption>From foundation to finished home.</figcaption></figure>
    {CTA}''',banner=('slides',[('slide-con-foundation.jpg','Aerial view of a new home foundation with poured walls before framing'),('slide-con-telehandler.jpg','Telehandler lifting masonry to scaffolding at a home under construction'),('slide-con-new.jpg','Aerial view of a finished home')]))
page("contact-us/","Contact Us | Centrale Realty","Contact Centrale Realty, Inc. in Rochester Hills, Michigan.","Contact <em>Us</em>",
 f'<address>{ORG}<br>{ADDR}<br>Office: <a href="tel:+12486568830">248.656.8830</a><br>Fax: 248.694.9344<br>Email: <a href="mailto:info@centralerealty.com">info@centralerealty.com</a></address>\n    <p><a class="btn" href="mailto:info@centralerealty.com">Email us</a> <a class="btn" href="https://www.google.com/maps/dir/?api=1&amp;destination=2490+Walton+Blvd+Ste+103+Rochester+Hills+MI+48309" target="_blank" rel="noopener">Get Directions<span class="sr"> (opens in a new tab)</span></a></p>\n    <h2>Frequently Asked <em>Questions</em></h2><div class="faq"><details><summary>Where is Centrale Realty located?</summary><p>Our office is at 2490 Walton Boulevard, Suite 103, Rochester Hills, Michigan 48309.</p></details><details><summary>What areas do you serve?</summary><p>We have served the Metro Detroit area since 1984, with properties in Rochester Hills, Auburn Hills, Shelby Township, Chesterfield Township, Macomb Township, Troy, Birmingham, Royal Oak and Sterling Heights.</p></details><details><summary>What services do you offer?</summary><p>Residential and commercial sales, leasing, vacant land and construction services, with representation for buyers, sellers and tenants.</p></details><details><summary>How do I schedule a consultation?</summary><p>Call (248) 656-8830 or email info@centralerealty.com and one of our agents will be in touch.</p></details><details><summary>Do you build homes?</summary><p>We build spec homes and list them for sale once they are complete. Our homes are built by our affiliates, L&amp;R Homes Inc and Town Properties LLC.</p></details><details><summary>Do you handle rentals?</summary><p>Yes. We specialize in rentals across Metro Detroit, from corporate housing in Rochester Hills to duplexes and townhomes in Shelby Township and Chesterfield Township.</p></details></div>',banner=('office-banner.jpg','Two-storey brick and stone office building at 2490 Walton Boulevard, Rochester Hills'))
page("terms-of-use/","Terms of Use | Centrale Realty","Terms of use for centralerealty.com, the website of Centrale Realty, Inc. in Rochester Hills, Michigan.","Terms <em>of Use</em>",TERMS,banner=('slide-crestwood-aerial.jpg','Twilight aerial view of The Crestwood'))
page("legal/","Legal | Centrale Realty","Legal notices, fair housing and privacy for Centrale Realty, Inc.","<em>Legal</em>",LEGAL,banner=('slide-majestic.jpg','The Majestic at twilight'))


# ---- Annsbury Dr townhouses (Shelby Twp) ----
_ANN_ALT='Brick and stone townhouses with attached garages on Annsbury Drive, Shelby Township'
ANN_BANNER=(('slides',[('annsbury-banner.jpg',_ANN_ALT+' by day'),('annsbury-banner-twilight.jpg',_ANN_ALT+' at twilight')],'nolabel')
  if os.path.exists(os.path.join(SITE,'assets','images','annsbury-banner-twilight.jpg')) else ('annsbury-banner.jpg',_ANN_ALT))
ANN_ADDR="Annsbury Drive, Shelby Township, MI 48316"
EXTRA_HEAD['for-lease/annsbury-fourplex/']='\n  <style>.prose{max-width:1100px}</style>\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"RealEstateListing","name":"8424 Annsbury Drive, Shelby Township: three-bedroom townhouse for lease","url":"https://centralerealty.com/for-lease/annsbury-fourplex/","description":"Updated three-bedroom, 1.5-bath townhouse of approximately 1,600 sq ft with a one-car attached garage and full unfinished basement on Annsbury Drive, Shelby Township, Michigan.","image":"https://centralerealty.com/assets/images/annsbury-exterior.jpg"}</script>'
EXTRA_HEAD['for-lease/annsbury-fourplex/floor-plans/']='\n  <style>.prose{max-width:1100px}</style>'
def ann_fig(f,alt,cap): return f'<figure><img src="../../assets/images/annsbury-{f}.jpg" alt="{alt}" width="960" height="540" loading="lazy"><figcaption>{cap}</figcaption></figure>'
ANN_ROWS=[("Unit","8424 Annsbury Drive (townhouse)"),("Bedrooms / Baths","3 bedrooms, 1.5 baths"),("Size","Approximately 1,600 sq ft"),("Garage","1-car attached garage"),("Basement","Full unfinished basement"),("Pets","No pets allowed"),("Rent","$2,000 per month"),("Minimum Term","1 year"),("Water / Sewer","Municipal water, septic sewer"),("Tenant Pays","Municipal water, electric, gas, cable/internet, shrub trimming &amp; snow removal"),("Schools","Utica Community Schools"),("Remodeled","2002&ndash;2026"),("Screening","Income and employment will be verified")]
ann_body=('<div class="lst-top lst-center"><div><span class="lst-tag">Available Now &middot; For Lease</span><p class="lst-price">$2,000 / month</p><p class="lst-sub">8424 Annsbury Drive &middot; Three-Bedroom Townhouse &middot; Shelby Township, MI 48316</p></div>'
 '<div class="lst-actions"><a class="btn btn-solid" href="tel:+12486568830">Call (248) 656-8830</a><a class="btn" href="mailto:vlrandaz@centralerealty.com?subject=8424%20Annsbury%20Drive%20-%20Shelby%20Twp">Email About 8424 Annsbury</a><a class="btn" href="../../assets/brochures/8424-annsbury-brochure-and-application.pdf" download>Brochure &amp; Application (PDF)</a></div></div>'
 '<p class="lst-back"><a class="btn" href="../">&larr; View All Rentals</a> <a class="btn btn-solid" href="floor-plans/">View Floor Plans &rarr;</a> <a class="btn" href="brochure/">Printable Brochure</a></p>'
 '<p>This updated townhouse is a blend of function and comfort. The kitchen has plenty of cabinets and room to prepare every meal, with granite counters, maple cabinets and stainless steel appliances. The bathrooms also feature granite counters and maple cabinets, and the first floor has luxury vinyl tile flooring throughout. The home offers a full unfinished basement, a back patio for relaxing or entertaining, and an attached one-car garage for your vehicle or storage.</p>'
 '<p>The townhouses on Annsbury Drive are four units, 8420, 8424, 8428 and 8432, in two mirror-image layouts. <a href="floor-plans/">See the floor plans.</a></p>'
 '<ul class="lst-facts"><li><b>3</b><span>Bedrooms</span></li><li><b>1.5</b><span>Baths</span></li><li><b>~1,600</b><span>Square Feet</span></li><li><b>1-Car</b><span>Attached Garage</span></li><li><b>Full</b><span>Unfinished Basement</span></li><li><b>$2,000</b><span>Per Month</span></li></ul>'
 '<h2>Take a Look <em>Inside</em></h2><div class="lst-figs lst-uniform">'
 +ann_fig("exterior","Brick and stone townhouses with attached garages on Annsbury Drive, Shelby Township","The townhouses on Annsbury Drive.")
 +ann_fig("exterior-twilight","The Annsbury Drive townhouses at twilight with lit windows","The townhouses at twilight. Photo digitally enhanced.")
 +ann_fig("kitchen-1-staged","Virtually staged dinette with a wood table and chairs beside the kitchen","Kitchen and dinette. Virtually staged with a winter scene &middot; furniture not included.")
 +ann_fig("kitchen-1","Kitchen and dinette with a patio door and stainless steel appliances","Kitchen and dinette with a patio door, unfurnished.")
 +ann_fig("kitchen-2-staged","Kitchen with maple cabinets and granite counters, virtually staged with a fruit bowl and plant","Kitchen. Virtually staged with a winter scene &middot; decor not included.")
 +ann_fig("kitchen-2","Kitchen with maple cabinets, granite counters and stainless steel appliances","Maple cabinets, granite counters and stainless steel appliances.")
 +ann_fig("living-staged","Virtually staged living room with a sofa, rug and media console on luxury vinyl flooring","Living room. Virtually staged with seasonal decor &middot; furniture not included.")
 +ann_fig("living","Bright living room with luxury vinyl flooring","Living room, unfurnished.")
 +ann_fig("closets","Walk-in closet and storage closet with shelving","Closet and storage space.")+'</div>'
 '<h2>Approximate <em>Room Sizes</em></h2><table class="lst-dt"><tr><th scope="row">Primary Bedroom</th><td>16&prime;2&Prime; x 14&prime;3&Prime;</td></tr><tr><th scope="row">Bedroom 2</th><td>10&prime;8&Prime; x 12&prime;0&Prime;</td></tr><tr><th scope="row">Bedroom 3 / Den</th><td>11&prime;5&Prime; x 11&prime;4&Prime;</td></tr><tr><th scope="row">Living Room</th><td>16&prime;2&Prime; x 11&prime;4&Prime;</td></tr><tr><th scope="row">Dinette</th><td>12&prime;3&Prime; x 11&prime;0&Prime;</td></tr><tr><th scope="row">Kitchen</th><td>10&prime;8&Prime; x 11&prime;0&Prime;</td></tr></table>'
 '<h2>Lease <em>Details</em></h2><table class="lst-dt">'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in ANN_ROWS)+'</table>'
 '<h2><em>Pricing</em> &amp; Move-In</h2><p>Rent is <b>$2,000 per month</b>. To schedule a showing, call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>.</p>'
 '<p>Move-in costs are the first month&rsquo;s rent ($2,000), a security deposit of one and a half months&rsquo; rent ($3,000) and a $350 cleaning fee, for a total of $5,350. The cleaning fee may be waived if the home is taken as-is (total $5,000).</p>'
 '<h2>Directions</h2><p>8424 Annsbury Drive, Shelby Township, MI 48316. <a class="btn btn-solid" href="https://www.google.com/maps/dir/?api=1&amp;destination=8424+Annsbury+Dr+Shelby+Township+MI+48316" target="_blank" rel="noopener">Get Directions<span class="sr"> (opens in a new tab)</span></a></p>'
 '<h2>Rental <em>Application</em></h2><p>Ready to apply? Download the brochure with the rental application packet: the landlord verification, applicant&rsquo;s financial statement and employment verification forms. Income and employment will be verified.</p><p><a class="btn btn-solid" href="../../assets/brochures/8424-annsbury-brochure-and-application.pdf" download>Download Brochure &amp; Rental Application (PDF)</a></p>'
 '<h2>Arrange a <em>Private Viewing</em></h2><p>Contact Vito L. Randazzo, Associate Broker: office <a href="tel:+12486568830">(248) 656-8830</a> or <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>. The agent is the owner.</p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed and subject to change without notice. Room sizes are approximate. Equal Housing Opportunity.</p>')
page("for-lease/annsbury-fourplex/","8424 Annsbury Dr For Lease | Shelby Twp | Centrale Realty","Three-bedroom, 1.5-bath townhouse of about 1,600 sq ft with a one-car garage and full basement on Annsbury Drive, Shelby Township. Photos and floor plans.","Townhouses on <em>Annsbury Drive</em>",ann_body,banner=ANN_BANNER)
def ann_plan(side,title,units,garage,cap):
    dims=(722,781) if side=='right' else (681,722)
    return (f'<figure class="plan plan-wide"><h3>{title}</h3><p class="lst-sub">{units}</p>'
     f'<a class="cover-none" href="../../../assets/images/annsbury-3d-plan-garage-{side}.jpg"><img src="../../../assets/images/annsbury-3d-plan-garage-{side}.jpg" alt="3D floor plan of the Annsbury Drive townhouse with the garage on the {garage}" width="{dims[0]}" height="{dims[1]}" loading="lazy"></a>'
     f'<figcaption>{cap}</figcaption></figure>')
ann_fp_body=('<p class="lst-back"><a class="btn" href="../">&larr; Back to Annsbury Drive Townhouses</a> <a class="btn" href="../brochure/">Printable Brochure</a></p>'
 '<p>The Annsbury Drive townhouses have two mirror-image layouts. Both are three-bedroom, 1.5-bath townhouses of approximately 1,600 sq ft with a one-car attached garage and a full unfinished basement. The garage is on the left in 8420 and 8428, and on the right in 8424 and 8432.</p>'
 '<h2>Garage on the <em>Left</em></h2>'+ann_plan("left","8420 &amp; 8428 Annsbury Drive","Garage on the left","left","3D plan for 8420 and 8428 (tap to enlarge). Second floor at left, first floor at right. Layout approximate and not to scale; furniture shown for illustration only.")
 +'<h2>Garage on the <em>Right</em></h2>'+ann_plan("right","8424 &amp; 8432 Annsbury Drive","Garage on the right","right","3D plan for 8424 and 8432 (tap to enlarge). First floor at left, second floor at right. Layout approximate and not to scale; furniture shown for illustration only.")
 +'<h2>Approximate <em>Room Sizes</em></h2><table class="lst-dt"><tr><th scope="row">Primary Bedroom</th><td>16&prime;2&Prime; x 14&prime;3&Prime;</td></tr><tr><th scope="row">Bedroom 2</th><td>10&prime;8&Prime; x 12&prime;0&Prime;</td></tr><tr><th scope="row">Bedroom 3 / Den</th><td>11&prime;5&Prime; x 11&prime;4&Prime;</td></tr><tr><th scope="row">Living Room</th><td>16&prime;2&Prime; x 11&prime;4&Prime;</td></tr><tr><th scope="row">Dinette</th><td>12&prime;3&Prime; x 11&prime;0&Prime;</td></tr><tr><th scope="row">Kitchen</th><td>10&prime;8&Prime; x 11&prime;0&Prime;</td></tr></table>'
 '<h2><em>Available Now</em> for Lease</h2><p>8424 Annsbury Drive is available now for lease. <a href="../">See the details and photos.</a> Rent $2,000 per month. Call <a href="tel:+12486568830">(248) 656-8830</a>. <a href="https://www.google.com/maps/dir/?api=1&amp;destination=8424+Annsbury+Dr+Shelby+Township+MI+48316" target="_blank" rel="noopener">Get directions<span class="sr"> (opens in a new tab)</span></a></p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed and subject to change without notice. Room sizes are approximate. Equal Housing Opportunity.</p>')
page("for-lease/annsbury-fourplex/floor-plans/","Annsbury Dr Townhouse Floor Plans | Shelby Township | Centrale Realty","Floor plans for the Annsbury Drive townhouses in Shelby Township: 8420 and 8428 with the garage on the left, 8424 and 8432 with the garage on the right.","Annsbury Drive <em>Floor Plans</em>",ann_fp_body,banner=ANN_BANNER)

# printable web brochure for 8424 (rent shown as "Call for Pricing"); built by tools/make_web_brochure.py
EXTRA_HEAD['for-lease/annsbury-fourplex/brochure/']='\n  <style>.prose{max-width:none}</style>'
page("for-lease/annsbury-fourplex/brochure/","Printable Brochure | 8424 Annsbury Dr | Centrale Realty","Printable brochure for 8424 Annsbury Drive, a three-bedroom townhouse available now for lease in Shelby Township. $2,000 per month.","Printable <em>Brochure</em>",open(os.path.join(HERE,"annsbury_brochure_web.html"),encoding="utf-8").read(),banner=ANN_BANNER)
# ---- sitemap page, 404, and crawler/support files ----
PAGES=[("","Home","Centrale Realty, Inc. serving Metro Detroit since 1984."),
("for-sale/","For Sale","Homes for sale in Metro Detroit."),
("properties/","Properties","Pine Woods and Falcon Estates, plus spec homes."),
("for-lease/","For Lease","Rentals, corporate housing, duplexes and townhomes."),
("commercial-space/","Commercial","Commercial and office space in Rochester Hills and Auburn Hills."),
("construction-services/","Construction","New home construction and general contracting."),
("contact-us/","Contact Us","Address, phone, fax and email."),
("terms-of-use/","Terms of Use","Terms for using centralerealty.com."),
("legal/","Legal","Legal notices, fair housing and privacy."),
("properties/grand-blanc-land/","Grand Blanc Land","7.79 acres for sale on S. Saginaw Street, Grand Blanc Township."),
("2490/","Office Space For Lease","Available office and medical space at 2490 Walton Blvd, Rochester Hills."),
("suite-100/","Suite 100 For Lease","725 sq ft lower-level office/medical suite at 2490 Walton Blvd."),
("suite-101/","Suite 101 (Leased)","956 sq ft lower-level suite at 2490 Walton Blvd, now leased."),
("for-lease/annsbury-fourplex/","Annsbury Drive Townhouses For Lease","8424 Annsbury Dr, a three-bedroom townhouse in Shelby Twp, available now."),
("for-lease/annsbury-fourplex/floor-plans/","Annsbury Drive Floor Plans","Floor plans for 8420, 8424, 8428 and 8432 Annsbury Dr, Shelby Twp."),
("sitemap/","Sitemap","Every page on this site.")]
lis="".join(f'<li><a href="../{u}">{t}</a> &mdash; {d}</li>' if u else f'<li><a href="../">{t}</a> &mdash; {d}</li>' for u,t,d in PAGES[:-1])
page("sitemap/","Sitemap | Centrale Realty","Every page on the Centrale Realty, Inc. website.","<em>Sitemap</em>",f'''<ul class="sitemap-list">{lis}</ul>
    <p>Can't find what you need? Call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:info@centralerealty.com">info@centralerealty.com</a>.</p>''',banner=('slide-madison-aerial.jpg','Twilight aerial view of The Madison'))
# 404 (served from any URL, so root-absolute links; not indexed)
nf410=lambda s:s.replace('>404<','>410<').replace('This page <em>can&rsquo;t be found</em>','This page is <em>no longer available</em>').replace('may have moved or no longer exists.','has been permanently removed from our website.')
nf=('<section class="nf"><p class="nf-code" aria-hidden="true">404</p><h1>This page <em>can&rsquo;t be found</em></h1>'
 '<p>The page you were looking for may have moved or no longer exists. Head back to our homepage, or choose one of the pages below.</p>'
 '<div class="nf-actions"><a class="btn btn-solid" href="/">Back to Home</a><button type="button" class="btn nf-back" id="nf-back">Go Back</button><a class="btn" href="tel:+12486568830">Call (248) 656-8830</a></div></section>'
 '<section class="nf-links"><h2>Where would you <em>like to go?</em></h2><ul class="nf-grid">'
 +"".join(f'<li><a href="/{u}"><b>{t}</b><span>{d}</span></a></li>' for u,t,d in PAGES[1:7])+
 '</ul></section><script>if(document.referrer&&history.length>1){var b=document.getElementById("nf-back");b.style.display="inline-block";b.onclick=function(){history.back()}}</script>')
shell("404.html","Page Not Found | Centrale Realty","The page you were looking for could not be found.","  <main id=\"main\">\n    "+nf+"\n  </main>",abs_root=True,noindex=True)
shell("410.html","Page Removed | Centrale Realty","This page has been permanently removed from the Centrale Realty, Inc. website. Use the links to find what you need.","  <main id=\"main\">\n    "+nf410(nf)+"\n  </main>",abs_root=True,noindex=True)
import datetime
today=datetime.date.today().isoformat()
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'  <url><loc>https://centralerealty.com/{u}</loc><lastmod>{today}</lastmod></url>\n' for u,t,d in PAGES)+'</urlset>\n'
open(os.path.join(SITE,"sitemap.xml"),"w").write(sm)
open(os.path.join(SITE,"robots.txt"),"w").write("User-agent: *\nAllow: /\n\nSitemap: https://centralerealty.com/sitemap.xml\n")
import json
open(os.path.join(SITE,"site.webmanifest"),"w").write(json.dumps({"name":"Centrale Realty, Inc.","short_name":"Centrale","start_url":"/","display":"browser","background_color":"#0b0b0b","theme_color":"#0b0b0b","icons":[{"src":"/assets/favicon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/favicon-512.png","sizes":"512x512","type":"image/png"}]},indent=2)+"\n")
os.makedirs(os.path.join(SITE,".well-known"),exist_ok=True)
open(os.path.join(SITE,".well-known","security.txt"),"w").write("Contact: mailto:info@centralerealty.com\nExpires: 2027-10-01T00:00:00.000Z\nPreferred-Languages: en\nCanonical: https://centralerealty.com/.well-known/security.txt\n")


EXTRA_HEAD['properties/grand-blanc-land/']='\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"RealEstateListing","name":"7.79 Acres of Prime Development Land, Grand Blanc Township","url":"https://centralerealty.com/properties/grand-blanc-land/","description":"7.79 acres of residential and site condo development land on S. Saginaw Street (M-54), Grand Blanc Township, Genesee County, Michigan, with water and sewer available at the street.","image":"https://centralerealty.com/assets/images/gb-aerial.jpg","offers":{"@type":"Offer","price":"699000","priceCurrency":"USD","availability":"https://schema.org/InStock"}}</script>'
GB_ROWS=[("Parcel ID","1226100017"),("Township","Grand Blanc Twp, Genesee Co."),("School District","Grand Blanc"),("Acreage","7.79 acres"),("Dimensions","333.39 &times; 1,041 &times; 330 &times; 996.19"),("Road Frontage","333 feet on S. Saginaw"),("Zoning","Residential / Site Plan Condo"),("Water","Available at street"),("Sewer","Available at street"),("Survey","Yes &mdash; on file"),("Summer Tax","$1,998"),("Winter Tax","$652"),("SEV","$61,700"),("Taxable Value","$45,968"),("Terms Offered","Cash, Warranty Deed"),("Possession","At close"),("MLS #","20261018665")]
GB_HI=["<b>Directly across from Warwick Hills Golf &amp; Country Club</b> &mdash; prestigious address, recognized community","<b>Minutes from Genesys Regional Medical Center</b> and immediate I-75 interchange access","<b>Water &amp; sewer available at the street</b> &mdash; dramatically reduces infrastructure costs","<b>Township support for parcel division</b> &mdash; Residential / Site Plan Condo zoning","<b>Survey already completed</b> &mdash; due diligence head start for buyers","<b>Cash or Warranty Deed terms</b> &mdash; straightforward, clean transaction","<b>Grand Blanc School District</b> &mdash; consistently top-rated in Genesee County"]
gb_body=('<div class="lst-top"><div><span class="lst-tag">For Sale &middot; Vacant Land</span><p class="lst-price">$699,000</p><p class="lst-sub">$89,730 per acre &middot; MLS# 20261018665</p></div>'
 '<div class="lst-actions"><a class="btn btn-solid" href="tel:+12486568830">Call (248) 656-8830</a><a class="btn" href="../../assets/brochures/grand-blanc-land-brochure.pdf">Download Brochure (PDF)</a></div></div>'
 '<p>A rare opportunity to acquire nearly 8 acres of prime residential development land in one of Genesee County&rsquo;s most active growth corridors. Positioned along high-traffic S. Saginaw Street with exceptional visibility and 333 feet of frontage, this parcel is primed for a boutique single-family or site condo development.</p>'
 '<ul class="lst-facts"><li><b>7.79</b><span>Total Acres</span></li><li><b>333&prime;</b><span>Road Frontage</span></li><li><b>Res / SPC</b><span>Zoning</span></li><li><b>W &amp; S</b><span>At Street</span></li><li><b>Yes</b><span>Survey on File</span></li><li><b>Grand Blanc</b><span>School District</span></li></ul>'
 '<h2>Key <em>Highlights</em></h2><ul class="lst-hi">'+"".join(f'<li>{x}</li>' for x in GB_HI)+'</ul>'
 '<div class="lst-figs"><figure><img src="../../assets/images/gb-aerial.jpg" alt="Aerial view of the Grand Blanc property with the parcel outlined in red" width="1088" height="1058" loading="lazy"><figcaption>Subject property outlined in red.</figcaption></figure>'
 '<figure><img src="../../assets/images/gb-survey-3d.jpg" alt="Survey rendering of the 7.79 acre parcel with dimensions" width="1600" height="1185" loading="lazy"><figcaption>Survey rendering, 7.79 acres.</figcaption></figure></div>'
 '<h2>Property <em>Details</em></h2><table class="lst-dt">'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in GB_ROWS)+'</table>'
 '<h2><em>Directions</em></h2><p>North of Baldwin Road on the west side of S. Saginaw Street (M-54), Grand Blanc Township, Genesee County, Michigan. <a href="https://www.google.com/maps/search/?api=1&amp;query=S+Saginaw+St+Grand+Blanc+MI" target="_blank" rel="noopener">Open in Maps<span class="sr"> (opens in a new tab)</span></a></p>'
 '<h2>Survey &amp; <em>Legal Description</em></h2><figure class="plan"><a href="../../assets/images/gb-survey.jpg"><img src="../../assets/images/gb-survey.jpg" alt="Topographic survey of the property with legal description" width="3000" height="2005" loading="lazy"></a><figcaption>Topographic survey by CHMP Inc., drawn 4-9-99, provided for reference (tap to enlarge). The legal description on the survey states 7.72 acres more or less. Buyers should verify all details, including acreage and wetlands, independently.</figcaption></figure>'
 '<h2>Schedule a <em>Showing</em></h2><p>To see the property or request more information, contact Vito L. Randazzo, Associate Broker: office <a href="tel:+12486568830">(248) 656-8830</a>, direct <a href="tel:+12483883473">(248) 388-3473</a>, or <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>. <a href="../../assets/brochures/grand-blanc-land-brochure.pdf">Download the brochure (PDF)</a>.</p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed. All measurements approximate. Buyers and agents are encouraged to independently verify all information. Equal Housing Opportunity.</p>')
page("properties/grand-blanc-land/","7.79 Acres for Sale in Grand Blanc Township | Centrale Realty","7.79 acres of residential development land on S. Saginaw Street (M-54) in Grand Blanc Township, with water and sewer at the street. Listed for $699,000.","Grand Blanc <em>Land For Sale</em>",gb_body,banner=('slide-land-aerial.jpg','Aerial view of land beside a neighborhood'))

# ---- Suite 101 office lease listing (QR code on the road sign points here) ----
EXTRA_HEAD['suite-101/']='\n  <style>.prose{max-width:1100px}.s101-vids{margin:1rem 0 2rem}.s101-vids figure{margin:0 0 2rem}.s101-vids video{display:block;width:100%;height:auto;aspect-ratio:1152/488;background:#000}.s101-vids figcaption{text-align:center;color:var(--muted);font-size:.85rem;margin-top:.6rem}</style>\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"RealEstateListing","name":"Suite 101 Office Space For Lease, 2490 Walton Boulevard, Rochester Hills","url":"https://centralerealty.com/suite-101/","description":"956 sq ft lower-level office/medical suite for lease at 2490 Walton Boulevard, Rochester Hills, Michigan. Modified gross lease.","image":"https://centralerealty.com/assets/images/suite-101-building-wide.jpg"}</script>'
S101_HI=["<b>Prime exposure</b> at the northeast corner of Walton Boulevard and Brewster Road","<b>Easy access to I-75 and M-59</b> freeways","<b>Minutes from the Village of Rochester Hills</b> and Downtown Rochester","<b>Close proximity to Oakland University</b>","<b>Ample free on-site parking</b>","<b>Near Henry Ford (Crittenton) Hospital</b>","<b>Suitable for medical, engineering, professional or administrative use</b>"]
S101_ROWS=[("Suite","101 (lower level)"),("Size","956 rentable sq ft"),("Use","Office / Medical"),("Lease Type","Modified gross lease"),("Minimum Term","2 years"),("Tenant Pays","Gas &amp; electric, cable/internet, quarterly maintenance fee (CAM)"),("Remodeled","2002&ndash;2026"),("Parking","Ample free on-site parking")]
def s101_fig(f,alt,cap): return f'<figure><img src="../assets/images/suite-101-{f}.jpg" alt="{alt}" width="960" height="540" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def s101_vid(v,poster,cap): return f'<figure><video controls preload="metadata" playsinline poster="../assets/images/suite-101-{poster}.jpg"><source src="../assets/video/suite-101-{v}.mp4" type="video/mp4">Your browser does not support video.</video><figcaption>{cap}</figcaption></figure>'
s101_body=('<div class="leased-banner" role="note"><span class="lb-tag">Leased</span><p><b>Suite 101 has been leased.</b> This suite is no longer available. <a href="../suite-100/">See Suite 100</a> or <a href="../2490/">all available office space</a>, or call <a href="tel:+12486568830">(248) 656-8830</a>.</p></div>'
 '<div class="lst-top lst-center"><div><span class="lst-tag">Leased &middot; Office / Medical</span><p class="lst-price">Leased</p><p class="lst-sub">Suite 101 &middot; 956 sq ft &middot; Lower level &middot; 2490 Walton Boulevard, Rochester Hills</p></div>'
 '<div class="lst-actions"><a class="btn btn-solid" href="tel:+12486568830">Call (248) 656-8830</a><a class="btn" href="mailto:vlrandaz@centralerealty.com?subject=Suite%20101%20-%202490%20Walton%20Blvd">Email About Suite 101</a></div></div>'
 '<p class="lst-back"><a class="btn" href="../2490/">&larr; View All Available Office Space</a></p>'
 '<p>Prime lower-level office space now leasing in a two-storey brick and stone building on the northeast corner of Walton Boulevard and Brewster Road. Suite 101 offers an office, a conference room and an open workspace area, with ample free parking and quick access to I-75 and M-59.</p>'
 '<h2>Floor <em>Plans</em></h2><figure class="plan plan-wide"><h3>Staged 3D Plan</h3><a class="cover-none" href="../assets/images/suite-101-3d-plan.jpg"><img src="../assets/images/suite-101-3d-plan.jpg" alt="Staged 3D plan of Suite 101 showing a furnished office layout" width="1600" height="836" loading="lazy"></a><figcaption>Staged 3D plan (tap to enlarge). Virtual staging; furniture shown for illustration only, layout approximate and not to scale.</figcaption></figure><figure class="plan plan-wide"><h3>Floor Plan</h3><a href="../assets/images/suite-101-floor-plan.jpg"><img src="../assets/images/suite-101-floor-plan.jpg" alt="Suite 101 floor plan, 956 square feet: office, conference room and workspace area" width="955" height="738" loading="lazy"></a><figcaption>Suite 101, 956 sq ft: office, conference room and open workspace area (tap to enlarge).</figcaption></figure>'
 '<ul class="lst-facts"><li><b>956</b><span>Square Feet</span></li><li><b>Call</b><span>For Pricing</span></li><li><b>2 Years</b><span>Minimum Term</span></li><li><b>Office</b><span>Or Medical Use</span></li><li><b>Free</b><span>On-Site Parking</span></li><li><b>I-75 &amp; M-59</b><span>Easy Access</span></li></ul>'
 '<h2>Property <em>Highlights</em></h2><ul class="lst-hi">'+"".join(f'<li>{x}</li>' for x in S101_HI)+'</ul>'
 '<div class="lst-figs lst-uniform">'+s101_fig("building","Two-storey brick and stone office building at 2490 Walton Boulevard","The building at 2490 Walton Boulevard.")+s101_fig("photo-1","Suite 101 open workspace with stone feature wall and built-in counter","Open workspace area.")+'</div>'
 '<h2>Take a Look <em>Inside</em></h2><div class="lst-figs lst-uniform">'
 +s101_fig("photo-3","Suite 101 main room with stone accent wall and closet","Main room.")+s101_fig("photo-4","Suite 101 back wall with built-in shelving and an exterior door","Built-in shelving and exterior door.")+s101_fig("photo-5","French doors opening to a carpeted conference room in Suite 101","French doors to the conference room.")+s101_fig("photo-6","Suite 101 hallway with French doors to a conference room","Hallway and French doors.")+s101_fig("photo-7","Suite 101 built-in counter with a view toward the hallway","Built-in counter.")+s101_fig("photo-8","Carpeted private office in Suite 101 with an exit door","Private office.")+'</div>'
 '<h2>Walkthrough <em>Videos</em></h2><div class="s101-vids">'+s101_vid("walkthrough-part1","video-1-poster","Walkthrough, part 1.")+s101_vid("walkthrough-part2","video-2-poster","Walkthrough, part 2.")+'</div>'
 '<h2>Lease <em>Details</em></h2><table class="lst-dt">'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in S101_ROWS)+'</table>'
 '<h2><em>Pricing</em></h2><p>Rates and move-in costs are available on request. Call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>.</p>'
 '<h2>Directions</h2><p>2490 Walton Boulevard, Rochester Hills, MI 48309, at the northeast corner of Walton Boulevard and Brewster Road. <a href="https://www.google.com/maps/dir/?api=1&amp;destination=2490+Walton+Blvd+Rochester+Hills+MI+48309" target="_blank" rel="noopener">Get directions<span class="sr"> (opens in a new tab)</span></a></p>'
 '<h2>Arrange a <em>Private Viewing</em></h2><p>Contact Vito L. Randazzo, Associate Broker: office <a href="tel:+12486568830">(248) 656-8830</a>, direct <a href="tel:+12483883473">(248) 388-3473</a>, or <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>.</p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed and subject to change without notice. Equal Housing Opportunity.</p>')
page("suite-101/","Suite 101 Leased | 2490 Walton Blvd | Centrale Realty","Suite 101, a 956 sq ft lower-level office suite at 2490 Walton Boulevard, Rochester Hills, has been leased. See Suite 100 and other available office space.","Suite 101 <em>Leased</em>",s101_body,banner=('slides',[('suite-101-building-wide.jpg','Two-storey brick and stone office building at 2490 Walton Boulevard'),('suite-101-staged-boucle.jpg','Suite 101 open workspace, virtually staged as a meeting area; furniture not included'),('suite-101-staged-conference.jpg','Suite 101 conference room, virtually staged with a table and chairs; furniture not included'),('suite-101-staged-leather.jpg','Suite 101 open workspace, virtually staged with a conference table; furniture not included'),('suite-101-staged-office.jpg','Suite 101 private office, virtually staged with a desk and chairs; furniture not included'),('suite-101-staged-shell.jpg','Suite 101 open workspace, virtually staged with a round table; furniture not included'),('suite-101-staged-exitdoor.jpg','Suite 101 open workspace by the exterior door, virtually staged with a round table and counter seating; furniture not included'),('suite-101-staged-whitetable.jpg','Suite 101 main room by the stone accent wall, virtually staged with a round table; furniture not included')],'below'))

# ---- Suite 100 office lease listing ----
EXTRA_HEAD['suite-100/']='\n  <style>.prose{max-width:1100px}</style>\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"RealEstateListing","name":"Suite 100 Office Space For Lease, 2490 Walton Boulevard, Rochester Hills","url":"https://centralerealty.com/suite-100/","description":"725 sq ft lower-level office/medical suite for lease at 2490 Walton Boulevard, Rochester Hills, Michigan. Modified gross lease.","image":"https://centralerealty.com/assets/images/suite-101-building-wide.jpg"}</script>'
S100_ROWS=[("Suite","100 (lower level)"),("Size","725 rentable sq ft"),("Use","Office / Medical"),("Lease Type","Modified gross lease"),("Minimum Term","2 years"),("Tenant Pays","Pro-rated gas &amp; electric, internet/cable, quarterly maintenance fee (CAM)"),("Remodeled","2002&ndash;2026"),("Parking","Ample free on-site parking")]
def s100_fig(f,alt,cap): return f'<figure><img src="../assets/images/suite-100-{f}.jpg" alt="{alt}" width="960" height="540" loading="lazy"><figcaption>{cap}</figcaption></figure>'
s100_body=('<div class="lst-top lst-center"><div><span class="lst-tag">For Lease &middot; Office / Medical</span><p class="lst-price">Call for Pricing</p><p class="lst-sub">Suite 100 &middot; 725 sq ft &middot; Lower level &middot; 2490 Walton Boulevard, Rochester Hills</p></div>'
 '<div class="lst-actions"><a class="btn btn-solid" href="tel:+12486568830">Call (248) 656-8830</a><a class="btn" href="mailto:vlrandaz@centralerealty.com?subject=Suite%20100%20-%202490%20Walton%20Blvd">Email About Suite 100</a></div></div>'
 '<p class="lst-back"><a class="btn" href="../2490/">&larr; View All Available Office Space</a></p>'
 '<p>A 725 sq ft lower-level office suite with an open, bright layout, vinyl plank flooring, a built-in counter and windows, in the two-storey brick and stone building on the northeast corner of Walton Boulevard and Brewster Road. Ample free parking and quick access to I-75 and M-59.</p>'
 '<h2>Floor <em>Plans</em></h2><div class="plan-pair"><figure class="plan"><h3>Staged 3D Plan</h3><a class="cover" href="../assets/images/suite-100-3d-plan.jpg"><img src="../assets/images/suite-100-3d-plan.jpg" alt="Staged 3D plan of Suite 100 showing a furnished office layout" width="1244" height="846" loading="lazy"></a><figcaption>Staged 3D plan (tap to enlarge). Virtual staging; furniture shown for illustration only, layout approximate and not to scale.</figcaption></figure><figure class="plan"><h3>Floor Plan</h3><a href="../assets/images/suite-100-floor-plan.jpg"><img src="../assets/images/suite-100-floor-plan.jpg" alt="Suite 100 floor plan" width="726" height="565" loading="lazy"></a><figcaption>Suite 100 floor plan (tap to enlarge).</figcaption></figure></div>'
 '<ul class="lst-facts"><li><b>725</b><span>Square Feet</span></li><li><b>Call</b><span>For Pricing</span></li><li><b>2 Years</b><span>Minimum Term</span></li><li><b>Office</b><span>Or Medical Use</span></li><li><b>Free</b><span>On-Site Parking</span></li><li><b>I-75 &amp; M-59</b><span>Easy Access</span></li></ul>'
 '<h2>Property <em>Highlights</em></h2><ul class="lst-hi">'+"".join(f'<li>{x}</li>' for x in S101_HI)+'</ul>'
 '<h2>Take a Look <em>Inside</em></h2><div class="lst-figs lst-uniform">'
 +s101_fig("building","Two-storey brick and stone office building at 2490 Walton Boulevard","The building at 2490 Walton Boulevard.")+s100_fig("interior-5","Suite 100 open office space with vinyl plank flooring, built-in counter, closet and windows","Flexible layout options.")
 +s100_fig("interior-4","Suite 100 open office with vinyl plank flooring, built-in counter and a row of windows","Open layout with built-in counter.")+s100_fig("interior-3","Suite 100 open area with counter and window wall","Bright, open office space with abundant natural light.")+'</div>'
 '<h2>Lease <em>Details</em></h2><table class="lst-dt">'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in S100_ROWS)+'</table>'
 '<h2><em>Pricing</em></h2><p>Rates and move-in costs are available on request. Call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>.</p>'
 '<h2>Directions</h2><p>2490 Walton Boulevard, Rochester Hills, MI 48309, at the northeast corner of Walton Boulevard and Brewster Road. <a href="https://www.google.com/maps/dir/?api=1&amp;destination=2490+Walton+Blvd+Rochester+Hills+MI+48309" target="_blank" rel="noopener">Get directions<span class="sr"> (opens in a new tab)</span></a></p>'
 '<h2>Arrange a <em>Private Viewing</em></h2><p>Contact Vito L. Randazzo, Associate Broker: office <a href="tel:+12486568830">(248) 656-8830</a>, direct <a href="tel:+12483883473">(248) 388-3473</a>, or <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a>.</p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed and subject to change without notice. Equal Housing Opportunity.</p>')
page("suite-100/","Suite 100 Office Space For Lease | Rochester Hills | Centrale Realty","725 sq ft lower-level office/medical space for lease at 2490 Walton Boulevard, Rochester Hills. Modified gross lease. Photos and floor plan.","Suite 100 <em>For Lease</em>",s100_body,banner=('slides',[('suite-101-building-wide.jpg','Two-storey brick and stone office building at 2490 Walton Boulevard'),('suite-100-staged-workspace.jpg','Suite 100 open workspace, virtually staged with desks; furniture not included'),('suite-100-staged-walnut.jpg','Suite 100 open workspace, virtually staged with a walnut conference table, lounge chairs and desks; furniture not included'),('suite-100-staged-longtable.jpg','Suite 100 open workspace, virtually staged with a work table and desks; furniture not included'),('suite-100-staged-gray.jpg','Suite 100 open workspace, virtually staged with a work table and a row of desks along the windows; furniture not included'),('suite-100-staged-counter.jpg','Suite 100 open workspace seen over the built-in counter, virtually staged with a conference table and workstations; furniture not included'),('suite-100-staged-longtable2.jpg','Suite 100 open workspace, virtually staged with a long work table and individual desks; furniture not included'),('suite-100-staged-roundtable.jpg','Suite 100 open workspace, virtually staged with a round table and counter stools; furniture not included')],'below'))

# ---- Office space for lease hub (the road sign QR code points here) ----
# To list a new space or remove a leased one, edit SPACES and rebuild: every card links to that space's own page.
SPACES=[
 dict(href="suite-100/",name="Suite 100",meta="725 sq ft &middot; Lower level &middot; Office / Medical",rent="Call for pricing",img="suite-100-staged-workspace.jpg",alt="Suite 100 open workspace, virtually staged; furniture not included",staged=True,
      blurb="725 sq ft of open, bright lower-level space with vinyl plank flooring, a built-in counter and windows. Modified gross lease, two-year minimum."),
 dict(href="suite-101/",name="Suite 101",meta="956 sq ft &middot; Lower level &middot; Office / Medical",rent="Leased",leased=True,img="suite-101-staged-boucle.jpg",alt="Suite 101 open workspace, virtually staged; furniture not included",staged=True,
      blurb="An office, a conference room and an open workspace area with recessed lighting and a wood feature wall. Modified gross lease, two-year minimum."),
]
EXTRA_HEAD['2490/']='\n  <style>.prose{max-width:1100px}.sp-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:24px;margin:2rem 0}.sp-card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-top:2px solid var(--gold);text-decoration:none;color:inherit;transition:box-shadow .25s}.sp-card:hover{box-shadow:0 10px 30px rgba(0,0,0,.12)}.sp-card img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}.sp-body{padding:1.4rem 1.5rem 1.6rem;display:flex;flex-direction:column;gap:.35rem;flex:1}.sp-body h2{margin:0;font-size:1.7rem}.sp-meta{font:500 .72rem/1.4 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:var(--gold-deep)}.sp-rent{font:400 1.9rem/1.1 var(--serif);color:var(--gold-deep);margin:.3rem 0}.sp-body p{margin:0 0 .8rem;font-size:.97rem;line-height:1.6}.sp-more{margin-top:auto;font:500 .78rem/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;border-bottom:1px solid var(--gold);align-self:flex-start;padding-bottom:.45rem}</style>'
def sp_flag(x): return '<span class="sp-flag">Staged &ndash; Furniture not included</span>' if x.get("staged") else ''
def _card(x):
    lv=bool(x.get("leased")); cls="sp-card is-leased" if lv else "sp-card"
    badge='<span class="sp-leased">Leased</span>' if lv else ''
    return ('<a class="'+cls+'" href="../'+x["href"]+'"><span class="sp-img">'+badge+'<img src="../assets/images/'+x["img"]+'" alt="'+x["alt"]+'" width="960" height="540" loading="lazy">'+sp_flag(x)+'</span><div class="sp-body"><span class="sp-meta">'+x["meta"]+'</span><h2>'+x["name"]+'</h2><p class="sp-rent">'+x["rent"]+'</p><p>'+x["blurb"]+'</p><span class="sp-more">View details</span></div></a>')
sp_cards_avail="".join(_card(x) for x in SPACES if not x.get("leased"))
sp_cards_leased="".join(_card(x) for x in SPACES if x.get("leased"))
sp_cards_OLD="".join(f'<a class="sp-card" href="../{x["href"]}"><span class="sp-img"><img src="../assets/images/{x["img"]}" alt="{x["alt"]}" width="960" height="540" loading="lazy">{sp_flag(x)}</span><div class="sp-body"><span class="sp-meta">{x["meta"]}</span><h2>{x["name"]}</h2><p class="sp-rent">{x["rent"]}</p><p>{x["blurb"]}</p><span class="sp-more">View details</span></div></a>' for x in SPACES)
hub_body=('<p>Prime office and medical space at <b>2490 Walton Boulevard</b> in Rochester Hills, at the northeast corner of Walton Boulevard and Brewster Road. Easy access to I-75 and M-59, minutes from the Village of Rochester Hills, Downtown Rochester and Oakland University, with ample free on-site parking and Henry Ford (Crittenton) Hospital nearby.</p>'
 '<h2>Available <em>Now</em></h2>'
 f'<div class="sp-grid sp-one">{sp_cards_avail}</div>'
 '<h2>Recently <em>Leased</em></h2>'
 f'<div class="sp-grid sp-one">{sp_cards_leased}</div>'
 '<p>Not sure which space fits? Call <a href="tel:+12486568830">(248) 656-8830</a> or email <a href="mailto:vlrandaz@centralerealty.com">vlrandaz@centralerealty.com</a> and we will help you find the right size, or arrange a private viewing.</p>'
 '<p><a href="https://www.google.com/maps/dir/?api=1&amp;destination=2490+Walton+Blvd+Rochester+Hills+MI+48309" target="_blank" rel="noopener">Get directions to 2490 Walton Boulevard<span class="sr"> (opens in a new tab)</span></a></p>'
 '<p class="lst-disc">Information deemed reliable but not guaranteed and subject to change without notice. Equal Housing Opportunity.</p>')
page("2490/","Office Space For Lease | Rochester Hills | Centrale Realty","Office and medical space for lease at 2490 Walton Boulevard, Rochester Hills. See the available suite with photos and floor plan.","Office Space <em>For Lease</em>",hub_body,banner=('slides',[('suite-101-building-wide.jpg','Two-storey brick and stone office building at 2490 Walton Boulevard'),('suite-100-staged-workspace.jpg','Suite 100 open workspace, virtually staged with desks; furniture not included'),('suite-100-staged-walnut.jpg','Suite 100 open workspace, virtually staged with a walnut conference table and lounge chairs; furniture not included'),('suite-100-staged-longtable.jpg','Suite 100 open workspace, virtually staged with a work table and desks; furniture not included'),('suite-100-staged-gray.jpg','Suite 100 open workspace, virtually staged with a work table and desks along the windows; furniture not included'),('suite-100-staged-counter.jpg','Suite 100 open workspace seen over the built-in counter, virtually staged; furniture not included'),('suite-100-staged-longtable2.jpg','Suite 100 open workspace, virtually staged with a long work table and desks; furniture not included'),('suite-100-staged-roundtable.jpg','Suite 100 open workspace, virtually staged with a round table and counter stools; furniture not included')],'below'))

# The hub's earlier addresses (/office-space-for-lease/, /2490lease/) keep a tiny redirect so any shared link still works.
for _old in ("office-space-for-lease", "2490lease"):
    os.makedirs(os.path.join(SITE, _old), exist_ok=True)
    open(os.path.join(SITE, _old, "index.html"), "w", encoding="utf-8").write(
        '<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>Redirecting to 2490 Walton Blvd Office Space For Lease | Centrale Realty</title>\n'
        '  <meta name="robots" content="noindex">\n'
        '  <link rel="canonical" href="https://centralerealty.com/2490/">\n'
        '  <meta http-equiv="refresh" content="0; url=/2490/">\n</head>\n'
        '<body><p>This page has moved to <a href="/2490/">centralerealty.com/2490</a>.</p></body>\n</html>\n')
# Google Search Console ownership file (keep it: Google re-checks it)
open(os.path.join(SITE,"google82522a2cd00e9dc3.html"),"w").write("google-site-verification: google82522a2cd00e9dc3.html")

# browsers and crawlers request /favicon.ico from the site root first
import shutil
shutil.copyfile(os.path.join(SITE,"assets","favicon.ico"),os.path.join(SITE,"favicon.ico"))
