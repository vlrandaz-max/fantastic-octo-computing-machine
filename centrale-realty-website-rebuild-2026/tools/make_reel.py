"""Builds the Suite 100 / Suite 101 vertical reel (1080x1920, 30 fps, H.264, silent).
Run from the site folder root:  python3 tools/make_reel.py <out.mp4> [work-dir]
Needs numpy, opencv-python-headless, ffmpeg, and headless Chromium (for the text overlays)."""
import sys, os, subprocess, numpy as np, cv2, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]; WORK = sys.argv[2] if len(sys.argv) > 2 else "/tmp/reel_work"
os.makedirs(WORK, exist_ok=True)
import glob
CHROME = os.environ.get("CHROME") or next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))[::-1]), "/opt/pw-browsers/chromium-1194/chrome-linux/chrome")
W, H, FPS, XF = 1080, 1920, 30, 0.35
P = lambda *a: os.path.join(ROOT, *a)
S100 = P("brochures", "suite-100-staged"); S101 = P("brochures", "suite-101-staged")
STG = "Virtually staged · furniture not included"
# (kind, source, seconds, big text, small text, staged note, pan direction)
SCENES = [
 ("img", P("site/assets/images/office-banner.jpg"), 3.0, "Rochester Hills<br><em>office space</em>", "725 OR 956 SQ FT · 2490 WALTON BLVD", False, 1),
 ("img", f"{S100}/suite-100-staged-workspace-original.jpg", 2.6, "Suite <em>100</em>", "725 SQ FT · LOWER LEVEL", True, 1),
 ("img", f"{S100}/suite-100-staged-walnut-original.jpg", 2.3, "Room for the<br><em>whole team</em>", "SUITE 100 · OPEN LAYOUT", True, -1),
 ("img", f"{S101}/suite-101-staged-boucle-original.jpg", 2.6, "Suite <em>101</em>", "956 SQ FT · LOWER LEVEL", True, -1),
 ("img", f"{S101}/suite-101-staged-conference-original.jpg", 2.3, "Space for<br><em>client meetings</em>", "SUITE 101 · CONFERENCE ROOM", True, 1),
 ("img", f"{S101}/suite-101-staged-office-cropped.jpg", 2.3, "Private <em>office</em><br>space", "SUITE 101", True, -1),
 ("vid", P("site/assets/video/suite-101-walkthrough-2-stable.mp4"), 3.2, "Take a <em>walk</em> inside", "SUITE 101 · REAL FOOTAGE", False, 0),
 ("img", f"{S101}/suite-101-staged-whitetable-original.jpg", 2.3, "Natural light.<br><em>Stone accent wall.</em>", "SUITE 101", True, 1),
 ("img", f"{S100}/suite-100-staged-roundtable-original.jpg", 2.3, "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, -1),
 ("end", None, 3.6, "", "", False, 0),
]
if os.environ.get("REEL") == "101":   # Suite 101 only
    SCENES = [
 ("img", P("site/assets/images/office-banner.jpg"), 3.0, "Suite <em>101</em><br>Rochester Hills", "956 SQ FT · 2490 WALTON BLVD", False, 1),
 ("img", f"{S101}/suite-101-staged-boucle-original.jpg", 2.6, "Open, bright<br><em>workspace</em>", "SUITE 101", True, 1),
 ("img", f"{S101}/suite-101-staged-conference-original.jpg", 2.6, "Space for<br><em>client meetings</em>", "SUITE 101 · CONFERENCE ROOM", True, -1),
 ("img", f"{S101}/suite-101-staged-leather-original.jpg", 2.3, "A private<br><em>executive office</em>", "SUITE 101", True, 1),
 ("vid", P("site/assets/video/suite-101-walkthrough-2-stable.mp4"), 3.4, "Take a <em>walk</em> inside", "SUITE 101 · REAL FOOTAGE", False, 0),
 ("img", f"{S101}/suite-101-staged-office-cropped.jpg", 2.3, "Private <em>office</em><br>space", "SUITE 101", True, -1),
 ("img", f"{S101}/suite-101-staged-whitetable-original.jpg", 2.3, "Natural light.<br><em>Stone accent wall.</em>", "SUITE 101", True, 1),
 ("img", f"{S101}/suite-101-staged-tulip-original.jpg", 2.3, "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, -1),
 ("end", None, 3.6, "", "", False, 0),
]
if os.environ.get("REEL") == "100":   # Suite 100 only
    SCENES = [
 ("img", P("site/assets/images/office-banner.jpg"), 3.0, "Suite <em>100</em><br>Rochester Hills", "725 SQ FT · 2490 WALTON BLVD", False, 1),
 ("img", f"{S100}/suite-100-staged-workspace-original.jpg", 2.6, "Open, bright<br><em>workspace</em>", "SUITE 100", True, 1),
 ("img", f"{S100}/suite-100-staged-longtable-original.jpg", 2.4, "Room for the<br><em>whole team</em>", "SUITE 100 · OPEN LAYOUT", True, -1),
 ("img", f"{S100}/suite-100-staged-gray-original.jpg", 2.4, "Flexible<br><em>layout options</em>", "SUITE 100", True, 1),
 ("img", f"{S100}/suite-100-staged-walnut-original.jpg", 2.4, "Space for<br><em>client meetings</em>", "SUITE 100", True, -1),
 ("img", f"{S100}/suite-100-staged-longtable2-original.jpg", 2.4, "Natural<br><em>light</em>", "SUITE 100", True, 1),
 ("img", f"{S100}/suite-100-staged-roundtable-original.jpg", 2.6, "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, -1),
 ("end", None, 3.6, "", "", False, 0),
]
if os.environ.get("REEL") == "new":   # both suites, fresh cut with the new walkthrough footage (REEL_VID = clean clip without logo)
    SCENES = [
 ("img", P("site/assets/images/office-banner.jpg"), 3.0, "Two suites.<br><em>One address.</em>", "725 &amp; 956 SQ FT · ROCHESTER HILLS", False, 1),
 ("img", f"{S100}/suite-100-staged-workspace-original.jpg", 2.6, "Suite <em>100</em>", "725 SQ FT · LOWER LEVEL", True, 1),
 ("img", f"{S100}/suite-100-staged-longtable-original.jpg", 2.4, "Room for the<br><em>whole team</em>", "SUITE 100 · OPEN LAYOUT", True, -1),
 ("img", f"{S101}/suite-101-staged-boucle-original.jpg", 2.6, "Suite <em>101</em>", "956 SQ FT · LOWER LEVEL", True, -1),
 ("vid", os.environ.get("REEL_VID", P("site/assets/video/suite-101-walkthrough-part1.mp4")), 3.2, "Take a <em>walk</em> inside", "SUITE 101 · REAL FOOTAGE", False, 0),
 ("img", f"{S101}/suite-101-staged-conference-original.jpg", 2.4, "Space for<br><em>client meetings</em>", "SUITE 101 · CONFERENCE ROOM", True, 1),
 ("img", f"{S100}/suite-100-staged-roundtable-original.jpg", 2.6, "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, -1),
 ("end", None, 3.6, "", "", False, 0),
]
if os.environ.get("REEL") == "leased":   # "Just leased" reel: Suite 101 leased, Suite 100 still available
    SCENES = [
 ("img", f"{S101}/suite-101-staged-boucle-original.jpg", 3.0, "Suite <em>101</em><br>is leased<span class=\"stampL\">Leased</span>", "2490 WALTON BLVD · ROCHESTER HILLS", True, 1),
 ("img", f"{S101}/suite-101-staged-conference-original.jpg", 2.6, "Leased in<br><em>Rochester Hills</em>", "SUITE 101 · 956 SQ FT", True, -1),
 ("img", f"{S100}/suite-100-staged-workspace-original.jpg", 3.0, "Suite <em>100</em><br>is still available", "725 SQ FT · LOWER LEVEL", True, 1),
 ("img", f"{S100}/suite-100-staged-longtable-original.jpg", 2.4, "Room for the<br><em>whole team</em>", "SUITE 100 · OPEN LAYOUT", True, -1),
 ("img", f"{S100}/suite-100-staged-gray-original.jpg", 2.4, "Flexible<br><em>layout options</em>", "SUITE 100", True, 1),
 ("img", f"{S100}/suite-100-staged-roundtable-original.jpg", 2.6, "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, -1),
 ("end", None, 3.6, "", "", False, 0),
]
if os.environ.get("REEL") == "urgent":   # Suite 101 gets a rubber "LEASED" stamp; Suite 100 is the last suite available
    CHIP = '<span class="urgL">Only 1 suite left</span>'
    SCENES = [
 ("img", f"{S101}/suite-101-staged-boucle-original.jpg", 2.8, "Suite <em>101</em>", "956 SQ FT · 2490 WALTON BLVD", True, 1),
 ("img", f"{S101}/suite-101-staged-conference-original.jpg", 2.0, "Suite 101<br>is <em>leased</em>", "THANK YOU TO EVERYONE WHO TOURED", True, -1),
 ("img", f"{S100}/suite-100-staged-workspace-original.jpg", 2.6, CHIP + "Suite <em>100</em><br>is still open", "725 SQ FT · LOWER LEVEL", True, 1),
 ("img", f"{S100}/suite-100-staged-longtable-original.jpg", 2.2, CHIP + "Room for the<br><em>whole team</em>", "SUITE 100 · OPEN LAYOUT", True, -1),
 ("img", f"{S100}/suite-100-staged-roundtable-original.jpg", 2.4, CHIP + "Free parking.<br>Near<br><em><span style=\"white-space:nowrap\">I-75 &amp; M-59</span></em>", "NEAR HENRY FORD ROCHESTER HOSPITAL", True, 1),
 ("end", None, 4.0, "", "", False, 0),
]
if os.environ.get("REEL") == "annsbury":   # 8424 Annsbury Dr townhouse for lease (photos shown as sharp full-width cards over a soft blurred backdrop)
    AI = P("site/assets/images")
    SCENES = [
 ("fit", f"{AI}/annsbury-exterior.jpg", 3.0, "Townhouse<br>for <em>lease</em>", "8424 ANNSBURY DR · SHELBY TOWNSHIP", False, 1080),
 ("fit", f"{AI}/annsbury-exterior-twilight.jpg", 2.4, "Three <em>bedrooms</em><br>1.5 baths", "ABOUT 1,600 SQ FT · ATTACHED GARAGE", "Photo digitally enhanced", 1080),
 ("fit", f"{AI}/annsbury-kitchen-2.jpg", 2.4, "Granite &amp;<br><em>maple kitchen</em>", "STAINLESS STEEL APPLIANCES", False, 1080),
 ("fit", f"{AI}/annsbury-kitchen-1.jpg", 2.2, "Dinette with<br><em>patio access</em>", "BACK PATIO FOR RELAXING OR ENTERTAINING", False, 1080),
 ("fit", f"{AI}/annsbury-living.jpg", 2.2, "Bright<br><em>living room</em>", "LUXURY VINYL FLOORING", False, 900),
 ("fit", f"{AI}/annsbury-3d-plan-garage-right.jpg", 2.6, "Room to<br><em>spread out</em>", "3D PLAN · LAYOUT APPROXIMATE", False, 640),
 ("fit", f"{AI}/annsbury-closets.jpg", 2.2, "Dual walk-in<br><em>closets</em>", "LARGE PRIMARY BEDROOM CLOSETS", False, 900),
 ("end", None, 4.0, "", "", False, 0),
]
if os.environ.get("REEL") == "annsbury2":   # second cut: "What does $2,000 rent?" countdown, different order and hooks
    AI = P("site/assets/images")
    SCENES = [
 ("fit", f"{AI}/annsbury-exterior-twilight.jpg", 2.8, "What does<br><em>$2,000</em> rent<br>in Shelby Twp?", "8424 ANNSBURY DR · FOR LEASE", "Photo digitally enhanced", 1080),
 ("fit", f"{AI}/annsbury-kitchen-2.jpg", 2.2, "<em>1</em> · Maple &amp;<br>granite", "STAINLESS STEEL APPLIANCES", False, 1080),
 ("fit", f"{AI}/annsbury-living.jpg", 2.0, "<em>2</em> · Space to<br>stretch out", "1,600 SQ FT · 3 BD · 1.5 BA", False, 900),
 ("fit", f"{AI}/annsbury-kitchen-1.jpg", 2.0, "<em>3</em> · Step out<br>to the patio", "DINETTE WITH BACK PATIO ACCESS", False, 1080),
 ("fit", f"{AI}/annsbury-closets.jpg", 2.0, "<em>4</em> · Walk-in<br>closets", "DUAL PRIMARY BEDROOM CLOSETS", False, 900),
 ("fit", f"{AI}/annsbury-exterior.jpg", 2.4, "<em>5</em> · Attached<br>garage", "ATTACHED GARAGE · AVAILABLE NOW", False, 1080),
 ("end", None, 4.0, "", "", False, 0),
]
if os.environ.get("REEL") == "annsbury3":   # staged-photo cut (all staged photos carry the virtual-staging label)
    AI = P("site/assets/images")
    SCENES = [
 ("fit", f"{AI}/annsbury-exterior-twilight.jpg", 2.6, "Move-in<br><em>ready</em>", "8424 ANNSBURY DR · SHELBY TOWNSHIP", "Photo digitally enhanced", 1080),
 ("fit", f"{AI}/annsbury-living-staged.jpg", 2.6, "Bright<br><em>living room</em>", "LUXURY VINYL FLOORING", "Virtually staged · furniture not included", 1080),
 ("fit", f"{AI}/annsbury-kitchen-1-staged.jpg", 2.6, "Dinette with<br><em>patio access</em>", "ROOM FOR A FULL TABLE", "Virtually staged · winter scene added", 1080),
 ("fit", f"{AI}/annsbury-kitchen-2-staged.jpg", 2.6, "Granite &amp;<br><em>maple kitchen</em>", "STAINLESS STEEL APPLIANCES", "Virtually staged · winter scene added", 1080),
 ("fit", f"{AI}/annsbury-closets.jpg", 2.2, "Dual walk-in<br><em>closets</em>", "LARGE PRIMARY BEDROOM CLOSETS", False, 900),
 ("fit", f"{AI}/annsbury-3d-plan-garage-right.jpg", 2.4, "Room to<br><em>spread out</em>", "3D PLAN · LAYOUT APPROXIMATE", False, 640),
 ("end", None, 4.0, "", "", False, 0),
]
FONTS = f"""@font-face{{font-family:CG;font-weight:300 700;src:url(file://{P('site/assets/fonts/cormorant-garamond-normal.woff2')})}}
@font-face{{font-family:CGI;font-style:italic;font-weight:300 700;src:url(file://{P('site/assets/fonts/cormorant-garamond-italic.woff2')})}}
@font-face{{font-family:Jost;font-weight:100 900;src:url(file://{P('site/assets/fonts/jost-normal.woff2')})}}"""
BASE = FONTS + """html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff}
.urgL{position:absolute;left:50%;top:-118px;transform:translateX(-50%);background:#c4161c;color:#fff;font:600 32px/1 Jost,sans-serif;letter-spacing:.26em;text-transform:uppercase;padding:18px 34px 18px 42px;white-space:nowrap;text-shadow:none;box-shadow:0 6px 24px rgba(0,0,0,.45)}
.stampL{position:absolute;left:50%;top:600px;transform:translateX(-50%) rotate(-8deg);background:rgba(138,63,49,.94);color:#fff;border:8px double #fff;font:600 150px/1 CG,serif;letter-spacing:.16em;text-transform:uppercase;padding:14px 56px 14px 70px;text-shadow:none;white-space:nowrap}"""
FOOT = '<div class="t ft">Available now · $2,000 / month<small>DM &ldquo;TOUR&rdquo; to schedule a showing</small></div>'
def overlay(i, big, small, staged):
    hh = f"""<style>{BASE}
.g1{{position:absolute;left:0;right:0;top:0;height:1080px;background:linear-gradient(rgba(0,0,0,.78) 0%,rgba(0,0,0,.66) 55%,rgba(0,0,0,0) 100%)}}
.g2{{position:absolute;left:0;right:0;bottom:0;height:700px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.72))}}
.logo{{position:absolute;top:236px;left:50%;transform:translateX(-50%);width:92px}}
.blk{{top:500px}}
.big{{font:400 118px/1.04 CG,serif;letter-spacing:.03em;text-transform:uppercase;text-shadow:0 2px 6px rgba(0,0,0,.55),0 4px 40px rgba(0,0,0,.7);padding:0 50px}}
.big em{{font:italic 500 132px/1 CGI,serif;text-transform:none;color:#e6cf9f;text-shadow:0 2px 6px rgba(0,0,0,.7),0 4px 36px rgba(0,0,0,.8)}}
.sm{{display:inline-block;background:rgba(0,0,0,.55);border-radius:6px;padding:16px 28px!important;margin-top:36px;font:500 31px/1.3 Jost,sans-serif;letter-spacing:.3em;padding:0 40px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.75),0 2px 22px rgba(0,0,0,.8)}}
.ft{{top:1690px;font:500 40px/1.2 Jost,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#e6cf9f;text-shadow:0 2px 12px rgba(0,0,0,.8)}}
.ft small{{display:block;margin-top:18px;font:500 28px/1 Jost,sans-serif;letter-spacing:.3em;color:#fff}}
.stg{{top:1496px;background:rgba(0,0,0,.55);left:50%;right:auto;transform:translateX(-50%);width:max-content;padding:12px 24px;border-radius:6px;font:500 24px/1 Jost,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.88);text-shadow:0 2px 10px rgba(0,0,0,.7)}}
</style>{"" if SCENES[i][0] == "fit" else '<div class="g1"></div>'}<div class="g2"></div>
<img class="logo" src="file://{P('site/assets/logo-cr-gold.png')}">
<div class="t blk"><div class="big">{big}</div><div class="sm">{small}</div></div>{'<div class="t stg">'+(staged if isinstance(staged, str) else STG)+'</div>' if staged else ''}{FOOT if os.environ.get("REEL") in ("annsbury","annsbury2","annsbury3") else ''}"""
    return hh
DETAIL = "Tour first · then apply · $2,000/mo" if os.environ.get("REEL") == "annsbury2" else "3 bd · 1.5 ba · 1,600 sq ft · $2,000/mo" if os.environ.get("REEL") in ("annsbury","annsbury3") else "Don&rsquo;t wait · Schedule your tour today" if os.environ.get("REEL") == "urgent" else "Free parking · I-75 &amp; M-59 · 2490 Walton Blvd" if os.environ.get("REEL") == "leased" else "Suite 101 · 956 sq ft · Free parking · I-75 &amp; M-59" if os.environ.get("REEL") == "101" else "Suite 100 · 725 sq ft · Free parking · I-75 &amp; M-59" if os.environ.get("REEL") == "100" else "Free parking · I-75 &amp; M-59 · 1,681 sq ft combined"
ANN = os.environ.get("REEL") in ("annsbury","annsbury2","annsbury3")
URGENT = os.environ.get("REEL") == "urgent"
LV = os.environ.get("REEL") in ("leased", "urgent")
TAG = "Available Now" if ANN else "Last Suite Available" if URGENT else "Available Now" if LV else "Now Leasing"
HEAD = "8424 Annsbury<br><em>Shelby Twp</em>" if ANN else "Suite 100<br><em>725 sq ft</em>" if LV else "Office space at<br><em>2490 Walton Blvd</em>"
URL = "centralerealty.com/for-lease" if ANN else "centralerealty.com/suite-100" if LV else "centralerealty.com/2490"
def end_html():
    return f"""<style>{BASE}
body{{background:#0b0b0b}}
.logo{{position:absolute;top:330px;left:50%;transform:translateX(-50%);width:210px}}
.nm{{top:640px;font:400 70px/1 CG,serif;letter-spacing:.24em;text-transform:uppercase;color:#fff}}
.rl{{top:732px;font:300 28px/1 Jost,sans-serif;letter-spacing:.62em;color:#baa383}}
.tag{{position:absolute;top:880px;left:50%;transform:translateX(-50%);background:{'#c4161c' if URGENT else '#baa383'};color:{'#fff' if URGENT else '#0b0b0b'};font:500 34px/1 Jost,sans-serif;letter-spacing:.32em;padding:22px 38px;text-transform:uppercase;white-space:nowrap}}
.h{{top:1010px;font:400 104px/1.04 CG,serif;text-transform:uppercase;letter-spacing:.03em;padding:0 40px}}
.h em{{font:italic 400 112px/1 CGI,serif;text-transform:none;color:#baa383}}
.d{{top:1370px;font:400 36px/1.5 Jost,sans-serif;letter-spacing:.08em;color:rgba(255,255,255,.88)}}
.u{{top:1480px;font:500 44px/1 Jost,sans-serif;letter-spacing:.06em;color:#baa383}}
.c{{top:1560px;font:500 34px/1 Jost,sans-serif;letter-spacing:.2em;color:#fff}}
</style><img class="logo" src="file://{P('site/assets/logo-cr-gold.png')}">
<div class="t nm">Centrale</div><div class="t rl">REALTY</div>
<div class="tag">{TAG}</div>
<div class="t h">{HEAD}</div>
<div class="t d">{DETAIL}</div>
<div class="t u">DM &ldquo;TOUR&rdquo;</div><div class="t c">{URL} · (248) 656-8830</div>"""
def render_png(i, htm, transparent=True):
    hp = os.path.join(WORK, f"ov{i}.html"); op = os.path.join(WORK, f"ov{i}.png")
    open(hp, "w").write("<!doctype html><meta charset=utf-8>" + htm)
    args = [CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
            "--default-background-color=00000000", f"--screenshot={op}", "file://" + hp]
    subprocess.run(args, capture_output=True)
    im = cv2.imread(op, cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    return im
DROP = [d for d in os.environ.get("DROP", "").split(",") if d]   # e.g. DROP=walnut,whitetable
SCENES = [sc for sc in SCENES if not any(d in str(sc[1]) for d in DROP)]
SLOW = os.environ.get("SLOW") == "1"      # gentler pan: shorter sweep, longer holds
if SLOW: SCENES = [(k, a, (sec * 1.3 if k in ("img", "fit") else sec), *r) for (k, a, sec, *r) in SCENES]
overlays = []
for i, (k, src, sec, big, small, st, d) in enumerate(SCENES):
    overlays.append(render_png(i, end_html() if k == "end" else overlay(i, big, small, st)))
imgs = {i: cv2.imread(s[1]) for i, s in enumerate(SCENES) if s[0] in ("img", "fit")}
vids = {i: cv2.VideoCapture(s[1]) for i, s in enumerate(SCENES) if s[0] == "vid"}
starts = []; t = 0.0
for s in SCENES: starts.append(t); t += s[2] - XF
TOTAL = starts[-1] + SCENES[-1][2]
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def img_frame(i, p):
    im = imgs[i]; h, w = im.shape[:2]; d = SCENES[i][6]
    z = 1.0 + (0.05 if SLOW else 0.10) * p
    base = H / h                      # scale so image height fills the frame
    sh = base * z; sw = w * sh
    travel = max(sw - W, 0)
    rng = 0.22 if SLOW else 0.70; lo = 0.5 - rng / 2
    frac = lo + rng * p if d >= 0 else lo + rng - rng * p
    x0 = travel * frac; y0 = (h * sh - H) / 2
    M = np.float32([[sh, 0, -x0], [0, sh, -y0]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def fit_frame(i, p):
    """Sharp full-width photo card over a soft, darkened blur of the same photo (best for smaller photos)."""
    im = imgs[i]; h, w = im.shape[:2]; wd = SCENES[i][6]
    sc = max(W / w, H / h)
    bg = cv2.resize(im, (int(w * sc) + 1, int(h * sc) + 1), interpolation=cv2.INTER_AREA)
    y0 = (bg.shape[0] - H) // 2; x0 = (bg.shape[1] - W) // 2
    bg = bg[y0:y0 + H, x0:x0 + W]
    bg = cv2.GaussianBlur(cv2.resize(bg, (108, 192), interpolation=cv2.INTER_AREA), (0, 0), 3)
    bg = (cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC) * 0.42).astype(np.float32)
    z = 1.0 + 0.05 * p
    fw = int(wd * z); fh = int(h * fw / w)
    fg = cv2.resize(im, (fw, fh), interpolation=cv2.INTER_CUBIC)
    cy = 1290 if h > w else 1190
    x1 = (W - fw) // 2; y1 = cy - fh // 2
    out = bg.copy()
    xs, ys = max(x1, 0), max(y1, 0); xe, ye = min(x1 + fw, W), min(y1 + fh, H)
    out[ys:ye, xs:xe] = fg[ys - y1:ye - y1, xs - x1:xe - x1]
    return out
def vid_frame(i, p):
    cap = vids[i]; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps = cap.get(cv2.CAP_PROP_FPS) or 28
    want = min(int(p * SCENES[i][2] * fps), n - 1)
    cap.set(cv2.CAP_PROP_POS_FRAMES, want); ok, fr = cap.read()
    if not ok: fr = np.zeros((720, 1280, 3), np.uint8)
    h, w = fr.shape[:2]
    bg = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA)
    bg = cv2.resize(cv2.resize(bg, (54, 96), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_CUBIC)
    bg = (bg * 0.55).astype(np.uint8)
    fw = W; fh = int(h * W / w)
    fg = cv2.resize(fr, (fw, fh), interpolation=cv2.INTER_CUBIC)
    y = (H - fh) // 2 + 40
    bg[y:y + fh] = fg
    return bg
def end_frame():
    return np.full((H, W, 3), (11, 11, 11), np.uint8)
def scene_frame(i, tt):
    k, _, sec, *_ = SCENES[i]; p = (tt - starts[i]) / sec
    if k == "img": f = img_frame(i, p)
    elif k == "fit": f = fit_frame(i, p)
    elif k == "vid": f = vid_frame(i, p)
    else: f = end_frame()
    ov = overlays[i].astype(np.float32) / 255.0
    # text overlay fades in 0.25s after the scene starts and out 0.25s before it ends
    ta = min(max((tt - starts[i] - 0.2) / 0.3, 0), 1) * min(max((starts[i] + sec - tt - 0.1) / 0.3, 0), 1) if k != "end" else min(max((tt - starts[i]) / 0.5, 0), 1)
    a = ov[..., 3:4] * ta
    return f.astype(np.float32) * (1 - a) + ov[..., :3] * 255.0 * a

# ---- animated rubber stamp (REEL=urgent) ----
STAMP = os.environ.get("REEL") == "urgent"
T0 = 1.25                      # seconds: the moment the stamp hits Suite 101
if STAMP:
    sh = os.path.join(WORK, "stamp.html")
    open(sh, "w").write("""<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Jost;font-weight:100 900;src:url(file://%s)}
html,body{margin:0;background:transparent;width:1100px;height:520px;overflow:hidden}
.wrap{position:absolute;left:50px;top:40px;width:1000px;height:440px;filter:url(#rough)}
.o{position:absolute;inset:0;border:16px solid #c4161c;border-radius:26px;box-sizing:border-box}
.i{position:absolute;inset:34px;border:5px solid #c4161c;border-radius:14px;box-sizing:border-box}
.t{position:absolute;left:0;right:0;top:50%%;transform:translateY(-52%%);text-align:center;font:800 205px/1 Jost,sans-serif;letter-spacing:.06em;color:#c4161c;text-transform:uppercase}
.s{position:absolute;left:0;right:0;bottom:50px;text-align:center;font:700 30px/1 Jost,sans-serif;letter-spacing:.5em;color:#c4161c}
</style><svg width="0" height="0"><filter id="rough" x="-5%%" y="-5%%" width="110%%" height="110%%">
<feTurbulence type="fractalNoise" baseFrequency="0.035 0.05" numOctaves="3" seed="7" result="blot"/>
<feColorMatrix in="blot" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 5.5 -1.2" result="blotA"/>
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="grain"/>
<feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 8 -1.1" result="grainA"/>
<feComposite in="SourceGraphic" in2="blotA" operator="in" result="inked"/>
<feComposite in="inked" in2="grainA" operator="in" result="grit"/>
<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="11" result="warp"/>
<feDisplacementMap in="grit" in2="warp" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
<div class="wrap"><div class="o"></div><div class="i"></div><div class="t">Leased</div><div class="s">SUITE 101</div></div>""" % P("site/assets/fonts/jost-normal.woff2"))
    sp = os.path.join(WORK, "stamp.png")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1100,520",
                    "--default-background-color=00000000", f"--screenshot={sp}", "file://" + sh], capture_output=True)
    st_img = cv2.imread(sp, cv2.IMREAD_UNCHANGED)
    st_img = cv2.resize(st_img, (int(1100 * 0.95), int(520 * 0.95)), interpolation=cv2.INTER_AREA)
    ST_H, ST_W = st_img.shape[:2]; ST_RGB = st_img[..., :3].astype(np.float32); ST_A = st_img[..., 3].astype(np.float32) / 255.0
    T_STAMP_END = starts[2] + 0.1 if len(starts) > 2 else TOTAL      # fades out as the Suite 100 scene arrives
    CX, CY = W // 2, 1180
def stamp_fx(out, tt):
    """Slam a red rubber stamp onto the frame: scale-down hit, shake, flash, then the Suite 101 photos go grey."""
    dt = tt - T0
    if dt < 0 or tt > T_STAMP_END + 0.5: return out
    # darken + desaturate the Suite 101 photos once stamped, easing back out as Suite 100 arrives
    g = min(max(dt / 0.3, 0), 1) * (1 - min(max((tt - (T_STAMP_END - 0.15)) / 0.45, 0), 1))
    if g > 0:
        gray = out.mean(axis=2, keepdims=True)
        out = (out * (1 - 0.5 * g) + gray * 0.5 * g) * (1 - 0.1 * g)
    # stamp scale / rotation / opacity
    if dt < 0.13:   sc = 2.7 - 1.7 * (dt / 0.13) ** 2; ang = -9 + 5 * (1 - dt / 0.13)
    elif dt < 0.30: sc = 1.0 + 0.07 * np.sin((dt - 0.13) / 0.17 * np.pi); ang = -9
    else:           sc = 1.0; ang = -9
    op = min(dt / 0.04, 1) * (1 - min(max((tt - (T_STAMP_END - 0.1)) / 0.4, 0), 1)) * 1.0
    if op > 0:
        M = cv2.getRotationMatrix2D((ST_W / 2, ST_H / 2), ang, sc)
        M[0, 2] += CX - ST_W / 2; M[1, 2] += CY - ST_H / 2
        rgb = cv2.warpAffine(ST_RGB, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        al = cv2.warpAffine(ST_A, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[..., None] * op
        out = out * (1 - al) + rgb * al
    # impact: white flash + decaying shake
    if dt < 0.25:
        out = out + 38 * (1 - dt / 0.25) ** 2
        amp = 26 * (1 - dt / 0.25) ** 2
        M2 = np.float32([[1, 0, amp * np.sin(dt * 160)], [0, 1, amp * 0.8 * np.cos(dt * 140)]])
        out = cv2.warpAffine(np.clip(out, 0, 255).astype(np.float32), M2, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return out
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for n in range(N):
    tt = n / FPS; acc = None; wsum = 0
    active = [i for i, s in enumerate(SCENES) if starts[i] <= tt < starts[i] + s[2]]
    if len(active) == 1:
        out = scene_frame(active[0], tt)
    else:
        a, b = active[0], active[-1]
        mix = ease((tt - starts[b]) / XF)
        out = scene_frame(a, tt) * (1 - mix) + scene_frame(b, tt) * mix
    if STAMP: out = stamp_fx(out, tt)
    ff.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
if STAMP and os.environ.get("NO_THUD") != "1":      # soft rubber-stamp "thunk" at the moment of impact (mute it in the app if you add music)
    raw = OUT + ".silent.mp4"; os.replace(OUT, raw)
    d = int(T0 * 1000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw,
        "-f", "lavfi", "-i", "sine=f=62:d=0.5", "-f", "lavfi", "-i", "anoisesrc=d=0.3:c=brown:a=0.9",
        "-filter_complex", f"[1]afade=t=out:st=0:d=0.45,volume=1.6[a];[2]lowpass=f=700,afade=t=out:st=0:d=0.18,volume=1.4[b];[a][b]amix=inputs=2:normalize=0,adelay={d}|{d},apad,volume=1.0[aud]",
        "-map", "0:v", "-map", "[aud]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", OUT], check=True)
    os.remove(raw)
print("frames", N, "seconds", round(TOTAL, 1))
