#!/usr/bin/env python3
"""L&R Homes reel builder: 1080x1920, 30 fps, 0.4 s crossfades.

Structure: hook card (full strength from frame 1, so it works as the cover),
captioned rooms with a slow pan/zoom, then a logo end card.

    python3 reel_builder.py <name> [preview]

Paths in REELS are relative to the repo root (REPO). Output: OUT/<name>.mp4

Fonts (FONTS dir) come from github.com/google/fonts, saved as:
  cg.ttf   = ofl/cormorantgaramond/CormorantGaramond[wght].ttf
  cgi.ttf  = ofl/cormorantgaramond/CormorantGaramond-Italic[wght].ttf
  jost.ttf = ofl/jost/Jost[wght].ttf
"""
import os, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("REPO", "/home/user/fantastic-octo-computing-machine")
OUT = os.environ.get("OUT", os.path.join(HERE, "out"))
FONTS = os.environ.get("FONTS", os.path.join(HERE, "fonts"))
W, H, FPS, XF = 1080, 1920, 30, 0.4

GOLD = (212, 175, 106)
WHITE = (248, 244, 238)


def font(name, size, style):
    f = ImageFont.truetype(os.path.join(FONTS, name), size)
    f.set_variation_by_name(style)
    return f


F_EYEBROW = lambda s=26: font("jost.ttf", s, "Medium")
F_BODY = lambda s=34: font("jost.ttf", s, "Regular")
F_HEAD = lambda s=96: font("cg.ttf", s, "Light")
F_ITAL = lambda s=62: font("cgi.ttf", s, "Light Italic")


def tracked(draw, xy, text, fnt, fill, track, anchor="l"):
    """Letter-spaced text. anchor 'l' = left edge at x, 'm' = centred on x."""
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x, y = xy
    if anchor == "m":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=fnt, fill=fill, anchor="ls")
        x += w + track


def cover(img, zoom):
    """Scale so the image covers the frame at the given zoom."""
    s = max(W / img.width, H / img.height) * zoom
    return s


def kenburns(img, t, x0, x1, z0=1.0, z1=1.06):
    """Frame at progress t (0..1): pan horizontally from x0 to x1 (0 = left
    edge of the photo, 1 = right edge) while zooming slowly in."""
    e = t * t * (3 - 2 * t)
    z = z0 + (z1 - z0) * t
    s = cover(img, z)
    cw, ch = W / s, H / s
    cx = cw / 2 + (img.width - cw) * (x0 + (x1 - x0) * e)
    cy = img.height / 2
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return img.transform((W, H), Image.Transform.EXTENT, box, Image.Resampling.BICUBIC)


def gradient(top_a, bot_a, top_h=760, bot_h=900):
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        a = 0
        if y < top_h:
            a = top_a * (1 - y / top_h) ** 1.6
        if y > H - bot_h:
            a = max(a, bot_a * ((y - (H - bot_h)) / bot_h) ** 1.4)
        g.putpixel((0, y), int(a))
    return g.resize((W, H))


SHADE_HOOK = None
SHADE_ROOM = None


def shade(frame, mask):
    dark = Image.new("RGB", (W, H), (10, 14, 24))
    return Image.composite(dark, frame, mask)


def with_shadow(o, blur=9, strength=0.8):
    """Soft dark halo under the text so it reads on bright photos."""
    a = o.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v * strength * 1.6)))
    sh = Image.new("RGBA", (W, H), (8, 10, 16, 0))
    sh.putalpha(a)
    return Image.alpha_composite(sh, o)


def fit(d, text, mk, size, maxw):
    f = mk(size)
    while d.textlength(text, font=f) > maxw and size > 60:
        size -= 4
        f = mk(size)
    return f


def hook_overlay(cfg):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    tracked(d, (W / 2, 165), cfg["hook_eyebrow"].upper(), F_EYEBROW(28), GOLD, 5.5, "m")
    y = 290
    for line in cfg["hook_lines"]:
        d.text((W / 2, y), line, font=fit(d, line, F_HEAD, 106, 960), fill=WHITE, anchor="ms")
        y += 108
    if cfg.get("hook_facts"):
        facts = cfg["hook_facts"].upper()
        fs = 31
        while fs > 20 and sum(d.textlength(c, font=F_EYEBROW(fs)) for c in facts) + 4 * len(facts) > 860:
            fs -= 1
        tw = sum(d.textlength(c, font=F_EYEBROW(fs)) for c in facts) + 4 * (len(facts) - 1)
        pill = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pill).rounded_rectangle((W / 2 - tw / 2 - 34, y - 38, W / 2 + tw / 2 + 34, y + 22),
                                               radius=30, fill=(12, 16, 28, 170))
        o.alpha_composite(pill)
        d = ImageDraw.Draw(o)
        tracked(d, (W / 2, y + 2), facts, F_EYEBROW(fs), WHITE, 4, "m")
        y += 60
    if cfg.get("hook_sub"):
        d.line((W / 2 - 40, y - 52, W / 2 + 40, y - 52), fill=GOLD, width=2)
        d.text((W / 2, y + 22), cfg["hook_sub"], font=F_ITAL(64), fill=GOLD, anchor="ms")
    return with_shadow(o)


def room_overlay(eyebrow, title):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    tracked(d, (92, 1300), eyebrow.upper(), F_EYEBROW(28), GOLD, 5.5)
    d.text((88, 1415), title, font=fit(d, title, F_HEAD, 106, 920), fill=WHITE, anchor="ls")
    d.line((92, 1478, 192, 1478), fill=GOLD, width=2)
    return with_shadow(o)


def end_card(cfg):
    bg = Image.open(os.path.join(REPO, cfg["end_bg"])).convert("RGB")
    bg = kenburns(bg, 0.5, cfg.get("end_bg_x", 0.5), cfg.get("end_bg_x", 0.5), 1.0, 1.0)
    bg = bg.filter(ImageFilter.GaussianBlur(18))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (14, 19, 32)), 0.8)
    d = ImageDraw.Draw(bg)
    logo = Image.open(os.path.join(REPO, cfg["logo"])).convert("RGBA")
    lw = cfg.get("logo_w", 172)
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.Resampling.LANCZOS)
    if cfg.get("logo_circle"):
        m = Image.new("L", (lw * 4, logo.height * 4), 0)
        ImageDraw.Draw(m).ellipse((6, 6, lw * 4 - 6, logo.height * 4 - 6), fill=255)
        m = m.resize(logo.size, Image.Resampling.LANCZOS)
        logo.putalpha(ImageChops.multiply(logo.getchannel("A"), m))
    bg.paste(logo, ((W - lw) // 2, 380), logo)
    ly = 380 + logo.height
    tracked(d, (W / 2, 680), cfg["cta_brand"].upper(), F_EYEBROW(29), GOLD, 5, "m")
    g = cfg["greeting"]
    d.text((W / 2, 865), g[0], font=F_HEAD(112), fill=WHITE, anchor="ms")
    d.text((W / 2, 990), g[1], font=F_ITAL(74), fill=GOLD, anchor="ms")
    d.line((W / 2 - 50, 1062, W / 2 + 50, 1062), fill=GOLD, width=2)
    y = 1140
    for line in g[2:]:
        d.text((W / 2, y), line, font=F_BODY(37), fill=WHITE, anchor="ms")
        y += 58
    if cfg.get("cta_line"):
        label = cfg["cta_line"].upper()
        lf = F_EYEBROW(30)
        tw = sum(d.textlength(c, font=lf) for c in label) + 4 * (len(label) - 1)
        bx0, bx1, by0, by1 = W / 2 - tw / 2 - 48, W / 2 + tw / 2 + 48, 1305, 1395
        d.rounded_rectangle((bx0, by0, bx1, by1), radius=45, fill=GOLD)
        tracked(d, (W / 2, by0 + 56), label, lf, (20, 22, 30), 4, "m")
        if cfg.get("cta_url"):
            d.text((W / 2, by1 + 78), cfg["cta_url"], font=F_BODY(38), fill=GOLD, anchor="ms")
    return bg


def build(name, preview=False):
    cfg = REELS[name]
    top = gradient(235, 40, top_h=900, bot_h=500)
    box = Image.new("L", (W, H), 0)
    ImageDraw.Draw(box).rectangle((-200, 1200, 1060, 1530), fill=125)
    box = box.filter(ImageFilter.GaussianBlur(90))
    bottom = ImageChops.lighter(gradient(60, 215, top_h=420, bot_h=1000), box)
    segs = []  # (duration, frame_fn)

    hook = cfg["hook"]
    himg = Image.open(os.path.join(REPO, hook[0])).convert("RGB")
    hov = hook_overlay(cfg)

    def hook_fn(t, himg=himg, hov=hov):
        f = shade(kenburns(himg, t, hook[1], hook[2]), top)
        f.paste(hov, (0, 0), hov)
        return f

    segs.append((cfg.get("hook_dur", 2.8), hook_fn))

    for path, x0, x1, eyebrow, title in cfg["rooms"]:
        img = Image.open(os.path.join(REPO, path)).convert("RGB")
        ov = room_overlay(eyebrow, title)

        def fn(t, img=img, ov=ov, x0=x0, x1=x1):
            f = shade(kenburns(img, t, x0, x1), bottom)
            a = min(1.0, max(0.0, (t - 0.12) / 0.18))
            if a > 0:
                o = ov.copy()
                o.putalpha(o.getchannel("A").point(lambda v: int(v * a)))
                f.paste(o, (0, 0), o)
            return f

        segs.append((cfg.get("room_dur", 2.4), fn))

    card = end_card(cfg)
    segs.append((cfg.get("end_dur", 4.0 if cfg.get("cta_line") else 3.2), lambda t: card))

    if preview:
        os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
        for i, (dur, fn) in enumerate(segs):
            for t in (0.0, 0.6):
                fn(t).resize((360, 640)).save(os.path.join(OUT, "preview", f"{name}_{i}_{t}.png"))
        return

    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, name + ".mp4")
    total = sum(d for d, _ in segs) - XF * (len(segs) - 1)
    n = round(total * FPS)
    starts, s = [], 0.0
    for d, _ in segs:
        starts.append(s)
        s += d - XF
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    for k in range(n):
        tt = k / FPS
        active = [(i, (tt - starts[i]) / segs[i][0]) for i in range(len(segs))
                  if starts[i] <= tt < starts[i] + segs[i][0]]
        i, p = active[-1]
        frame = segs[i][1](min(p, 1.0))
        if len(active) > 1 and i > 0:
            j, q = active[0]
            a = (tt - starts[i]) / XF
            frame = Image.blend(segs[j][1](min(q, 1.0)), frame, min(1.0, a))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print("done", out, f"{total:.2f}s", n, "frames")


HS = "holiday-staging/grandeur/"
REELS = {
    "grandeur_holiday_aerial": dict(
        hook=(HS + "Holiday Exterior 12-13-26.jpeg", 0.28, 0.40),
        hook_eyebrow="The Grandeur  ·  Rochester Hills, MI",
        hook_lines=["Imagine pulling", "in to this."],
        hook_sub=None,
        hook_facts="4 Bed  ·  4.5 Bath  ·  4,170 Sq Ft",
        rooms=[
            (HS + "Holiday Exterior 12-13-26.jpeg", 0.50, 0.72, "Falcon Estates · Rochester Hills", "Lit for the Season"),
            (HS + "Foyer Staged.jpg", 0.55, 0.62, "The Foyer", "Come On In"),
            (HS + "Family Room Holiday.jpg", 0.04, 0.18, "The Family Room", "Fire's Going"),
            (HS + "Kitchen Holiday 2.jpg", 0.50, 0.60, "The Kitchen", "Save Room for Dessert"),
            (HS + "Dining Room Holiday.jpg", 0.58, 0.48, "The Dining Room", "Room for Everyone"),
            (HS + "Primary Suite 1.jpg", 0.52, 0.62, "The Primary Suite", "Sleep In Tomorrow"),
        ],
        logo="public/assets/lr-logo-badge.png",
        cta_brand="L&R Homes, Inc.  ·  Rochester Hills",
        greeting=["Happy Holidays", "from our family to yours.",
                  "Wishing you a warm and", "happy new year."],
        end_bg=HS + "Holiday Exterior 12-13-26.jpeg", end_bg_x=0.35,
        cta_line="DM \u201cTOUR\u201d for a private showing",
        cta_url="landrhomes.com/grandeur",
    ),
}

# Hook variants of the aerial reel, for testing as Instagram Trial Reels.
_A = REELS["grandeur_holiday_aerial"]
REELS["grandeur_holiday_aerial_b_specs"] = dict(
    _A, hook_eyebrow="New Construction  ·  Rochester Hills",
    hook_lines=["4 bed. 4.5 bath.", "4,170 sq ft."],
    hook_facts="Falcon Estates  ·  Move-In Ready")
REELS["grandeur_holiday_aerial_c_preserve"] = dict(
    _A, hook_lines=["A neighborhood nestled", "in a 10-acre preserve."])

# Grandeur round 2 (Dec 2026) -- photos in holiday-staging/grandeur/, checked
# against their originals for drift. Preserve wording: see README listing facts.
_GR = dict(
    logo=_A["logo"], cta_brand=_A["cta_brand"], greeting=_A["greeting"],
    cta_line=_A["cta_line"], cta_url=_A["cta_url"],
    hook_eyebrow="The Grandeur  \u00b7  Rochester Hills, MI",
    hook_facts="4 Bed  \u00b7  4.5 Bath  \u00b7  4,170 Sq Ft",
)
REELS["grandeur_holiday_hosting"] = dict(
    _GR,
    hook=(HS + "Holiday Exterior 12-16-26.jpeg", 0.64, 0.52),
    hook_lines=["Built for hosting", "the holidays."],
    rooms=[
        (HS + "Kitchen Holiday Prep.jpeg", 0.30, 0.48, "The Prep Kitchen", "Cookies by the Tray"),
        (HS + "Butlers Pantry.jpeg", 0.00, 0.06, "The Butler's Pantry", "Bubbly on Standby"),
        (HS + "Flex room.jpeg", 0.35, 0.65, "The Flex Room", "Holiday Mission Control"),
        (HS + "Holiday Exterior Rear 12-16-26.jpeg", 0.70, 0.56, "Out Back  \u00b7  Falcon Estates", "The Whole Yard Glows"),
    ],
    end_bg=HS + "Holiday Exterior Rear 12-16-26.jpeg", end_bg_x=0.5,
)
REELS["grandeur_upstairs_retreat"] = dict(
    _GR,
    hook=(HS + "Holiday Exterior Twilight 12-17-26.jpeg", 0.50, 0.62),
    hook_lines=["When the guests", "finally go home."],
    rooms=[
        (HS + "Upper Sitting Room.jpeg", 0.50, 0.50, "Overlooking the Foyer", "Up to the Primary Suite"),
        (HS + "Primary Sitting Area.jpeg", 0.62, 0.80, "The Primary Sitting Area", "Curl Up by the Window"),
        (HS + "Coffee Station.jpeg", 0.50, 0.50, "Primary Closet Coffee Nook", "Cocoa, No Stairs Needed"),
        (HS + "Primary Suite -2nd angle.jpeg", 0.52, 0.66, "The Primary Suite", "Coffered & Cozy"),
        (HS + "Primary Bath.jpeg", 0.80, 0.96, "The Spa Bath", "A Long, Warm Soak"),
    ],
    end_bg=HS + "Holiday Exterior Twilight 12-17-26.jpeg", end_bg_x=0.55,
)

MS = "holiday-staging/majestic/"
_TOWN = dict(
    logo="public/assets/town-properties-logo.png", logo_w=210, logo_circle=True,
    cta_brand="Town Properties  ·  Pine Woods",
    greeting=["Happy Holidays", "from our family to yours.",
              "Warm wishes for the season", "and the new year."],
    end_bg=MS + "Holiday Exterior.jpg", end_bg_x=0.42,
    cta_line="DM \u201cTOUR\u201d for a private showing",
    cta_url="landrhomes.com/majestic",
)
REELS["majestic_holiday_hosting"] = dict(
    _TOWN,
    hook=(MS + "Holiday Exterior.jpg", 0.30, 0.42),
    hook_eyebrow="The Majestic  ·  Pine Woods, Rochester Hills",
    hook_lines=["Room for everyone", "this season."],
    hook_facts="3 Bed  ·  3.1 Bath  ·  2,662 Sq Ft",
    rooms=[
        (MS + "Kitchen Holiday.jpg", 0.20, 0.36, "The Kitchen", "Cook for a Crowd"),
        (MS + "Dining Room Holiday.jpg", 0.62, 0.48, "The Dining Room", "A Seat for Everyone"),
        (MS + "Breakfast Nook Holiday2.jpg", 0.08, 0.24, "The Breakfast Nook", "Coffee the Morning After"),
        (MS + "Primary Bedroom Holiday.jpg", 1.0, 0.95, "First-Floor Primary Suite", "Your Own Retreat"),
    ],
)
REELS["majestic_first_snow"] = dict(
    _TOWN,
    hook=(MS + "Holiday Exterior.jpg", 0.52, 0.40),
    hook_eyebrow="The Majestic  ·  Pine Woods, Rochester Hills",
    hook_lines=["First snow at", "The Majestic."],
    hook_facts="3 Bed  ·  3.1 Bath  ·  Immediate Occupancy",
    rooms=[
        (MS + "Breakfast Nook Holiday.jpg", 0.10, 0.24, "The Breakfast Nook", "Nowhere to Be"),
        (MS + "Kitchen Holiday.jpg", 0.86, 0.70, "The Kitchen", "Fresh Bread & Cocoa"),
        (MS + "Primary Bedroom Holiday.jpg", 0.95, 1.0, "First-Floor Primary Suite", "Early Night In"),
        (MS + "Holiday Exterior.jpg", 0.62, 0.50, "Pine Woods  ·  Rochester Hills", "Porch Light's On"),
    ],
)

HE = "holiday-staging/heritage/"
_HER = dict(
    _TOWN,
    end_bg=HE + "Front Straight.jpeg", end_bg_x=0.25,
    cta_url="landrhomes.com/heritage",
)
# "Primary Bedroom.jpeg" has a small ornamented evergreen left of the bed —
# keep that photo framed at x=1.0 (bed side only) so it never shows.
REELS["heritage_come_in"] = dict(
    _HER,
    hook=(HE + "Front Straight.jpeg", 0.12, 0.28),
    hook_eyebrow="The Heritage  ·  Pine Woods, Rochester Hills",
    hook_lines=["Come in", "from the cold."],
    hook_facts="4 Bed  ·  3 Bath  ·  3,143 Sq Ft",
    rooms=[
        (HE + "Drop Zone.jpeg", 0.00, 0.14, "The Drop Zone", "Boots Off, Coats Up"),
        (HE + "Family Room.jpeg", 0.62, 0.78, "The Family Room", "Fire's Going"),
        (HE + "Kitchen.jpeg", 0.68, 0.80, "The Kitchen", "Cookies Are Out"),
        (HE + "Dinette+Family room.jpeg", 0.28, 0.42, "The Dinette", "Dinner's On"),
        (HE + "Primary Bedroom.jpeg", 1.0, 1.0, "The Primary Suite", "Lights Down Low"),
    ],
)
REELS["heritage_whole_family"] = dict(
    _HER,
    hook=(HE + "Front Angled.jpeg", 0.30, 0.46),
    hook_eyebrow="The Heritage  ·  Pine Woods, Rochester Hills",
    hook_lines=["Room for the whole", "family this year."],
    hook_facts="4 Bed  ·  3 Bath  ·  Immediate Occupancy",
    rooms=[
        (HE + "Front Straight.jpeg", 0.62, 0.40, "Pine Woods  ·  Rochester Hills", "Lit for the Season"),
        (HE + "Dinette+Family room.jpeg", 0.46, 0.30, "The Dinette", "Everyone at One Table"),
        (HE + "Kitchen.jpeg", 0.30, 0.50, "The Kitchen", "Room to Cook Together"),
        (HE + "Family Room.jpeg", 0.80, 0.64, "The Family Room", "Gather by the Fire"),
        (HE + "Drop Zone.jpeg", 0.16, 0.02, "The Drop Zone", "A Hook for Every Coat"),
    ],
)

# Reel 23 (Dec 23, 2026): new holiday front (no added trees, checked against
# grandeur-exterior-twilight.jpg) into the kitchen shots not used before.
REELS["grandeur_lights_are_up"] = dict(
    _GR,
    hook=(HS + "Front Exterior Holiday 12-23-26.jpeg", 0.40, 0.52),
    hook_lines=["The lights are up.", "Come on in."],
    rooms=[
        (HS + "Front Exterior Holiday 12-23-26.jpeg", 0.72, 0.58, "Falcon Estates  \u00b7  Rochester Hills", "Every Gable Glowing"),
        (HS + "Holiday Kitchen-Nook-Family2.jpg", 0.30, 0.44, "The Kitchen", "Open to Everyone"),
        (HS + "Holiday Kitchen1.jpg", 0.40, 0.56, "The Kitchen", "Something's Simmering"),
        (HS + "Kitchen Holiday 3.jpg", 0.62, 0.46, "The Island", "Cookies Are Cooling"),
        (HS + "Holiday Kitchen-Nook-Family.jpg", 0.12, 0.28, "Kitchen to Family Room", "One Big Gathering Space"),
    ],
    end_bg=HS + "Front Exterior Holiday 12-23-26.jpeg", end_bg_x=0.5,
)

# Reel 24 (Dec 23, 2026): both Pine Woods homes in one reel. Non-denominational
# (mosque next door): only photos/framings already cleared for reels 19-22.
REELS["pine_woods_two_homes"] = dict(
    _TOWN,
    hook=(MS + "Holiday Exterior.jpg", 0.30, 0.42),
    hook_eyebrow="Pine Woods  \u00b7  Rochester Hills, MI",
    hook_lines=["Two new homes.", "One street."],
    hook_facts="Both Ready for Immediate Occupancy",
    rooms=[
        (HE + "Front Straight.jpeg", 0.10, 0.24, "The Heritage  \u00b7  4 Bed  \u00b7  3 Bath", "Wreath Up, Lanterns Lit"),
        (MS + "Kitchen Holiday.jpg", 0.30, 0.46, "The Majestic  \u00b7  The Kitchen", "Dinner for a Crowd"),
        (HE + "Kitchen.jpeg", 0.50, 0.66, "The Heritage  \u00b7  The Kitchen", "Room to Bake Together"),
        (MS + "Primary Bedroom Holiday.jpg", 1.0, 0.95, "The Majestic  \u00b7  3 Bed  \u00b7  3.1 Bath", "First-Floor Primary Suite"),
        (HE + "Family Room.jpeg", 0.72, 0.58, "The Heritage  \u00b7  The Family Room", "Gather by the Fire"),
    ],
    cta_url="landrhomes.com/pine-woods",
)

# Reel 25 (post Dec 31, 2026 / Jan 1, 2027): Happy New Year. Evening shots
# plus the butler's pantry champagne; same photos as reels 14-16 and 23.
REELS["grandeur_new_year"] = dict(
    _GR,
    hook=(HS + "Front Exterior Holiday 12-23-26.jpeg", 0.46, 0.56),
    hook_lines=["New year.", "New address."],
    rooms=[
        (HS + "Holiday Exterior Twilight 12-17-26.jpeg", 0.50, 0.62, "Falcon Estates  \u00b7  Rochester Hills", "Ring It In at Home"),
        (HS + "Butlers Pantry.jpeg", 0.00, 0.08, "The Butler's Pantry", "Champagne Is Chilled"),
        (HS + "Family Room Holiday.jpg", 0.04, 0.18, "The Family Room", "Countdown by the Fire"),
        (HS + "Dining Room Holiday.jpg", 0.58, 0.46, "The Dining Room", "Raise a Glass"),
        (HS + "Primary Suite -2nd angle.jpeg", 0.52, 0.66, "The Primary Suite", "Sleep In on New Year's Day"),
    ],
    greeting=["Happy New Year", "from our family to yours.",
              "Wishing you a bright", "and happy 2027."],
    end_bg=HS + "Holiday Exterior Rear 12-16-26.jpeg", end_bg_x=0.6,
)

# Reel 26 (post Dec 27-30, 2026): the week between Christmas and New Year.
# Opener: Gemini twilight/snow version of the summer front drone photo, yard
# signs removed, checked against the original (Dec 27).
REELS["grandeur_week_between"] = dict(
    _GR,
    hook=(HS + "Front Exterior Holiday 12-27-26.jpeg", 0.40, 0.54),
    hook_lines=["Nobody knows", "what day it is."],
    rooms=[
        (HS + "Primary Suite 1.jpg", 0.56, 0.66, "The Primary Suite", "Pajamas Till Noon"),
        (HS + "Coffee Station.jpeg", 0.50, 0.50, "Primary Closet Coffee Nook", "Cocoa, Round Three"),
        (HS + "Kitchen Holiday 2.jpg", 0.66, 0.54, "The Kitchen Island", "Cookies Count as Breakfast"),
        (HS + "Family Room Holiday.jpg", 0.06, 0.20, "The Family Room", "Movie Marathon, Day Three"),
        (HS + "Flex room.jpeg", 0.30, 0.55, "The Flex Room", "Thank-You Notes Can Wait"),
    ],
    greeting=["Happy Holidays", "from our family to yours.",
              "Enjoy the week in between \u2014", "a happy new year is almost here."],
    end_bg=HS + "Holiday Exterior 12-16-26.jpeg", end_bg_x=0.5,
)

# Reel 27 (post Dec 28-30, 2026): one snow day, morning to night. Openers are
# Gemini versions of the wide summer drone photo (signs removed, checked).
REELS["grandeur_snow_day"] = dict(
    _GR,
    hook=(HS + "Holiday Exterior Daylight 12-27-26.jpeg", 0.44, 0.54),
    hook_lines=["No alarms. No plans.", "Just snow."],
    rooms=[
        (HS + "Primary Sitting Area.jpeg", 0.60, 0.76, "Morning  \u00b7  Primary Sitting Area", "Watch It Come Down"),
        (HS + "Kitchen Holiday Prep.jpeg", 0.30, 0.46, "Afternoon  \u00b7  The Prep Kitchen", "Something in the Oven"),
        (HS + "Holiday Exterior GH 12-27-26.jpeg", 0.44, 0.54, "Golden Hour  \u00b7  Falcon Estates", "The Snow Turns Gold"),
        (HS + "Dining Room Holiday.jpg", 0.56, 0.44, "Evening  \u00b7  The Dining Room", "Dinner by Candlelight"),
        (HS + "Holiday Exterior Twilight 12-27-26.jpeg", 0.54, 0.44, "Nightfall  \u00b7  Rochester Hills", "Lights On, Snow Day Done"),
    ],
    greeting=["Happy Holidays", "from our family to yours.",
              "Enjoy every snow day \u2014", "a happy new year is almost here."],
    end_bg=HS + "Holiday Exterior Twilight 12-27-26.jpeg", end_bg_x=0.5,
)

# Reel 28 (post Dec 31, 2026 / Jan 1, 2027): Pine Woods Happy New Year.
# Non-denominational (mosque next door) and no alcohol shown or mentioned;
# only photos/framings already cleared for reels 19-22 and 24.
REELS["pine_woods_new_year"] = dict(
    _TOWN,
    hook=(HE + "Front Angled.jpeg", 0.30, 0.42),
    hook_eyebrow="Pine Woods  \u00b7  Rochester Hills, MI",
    hook_lines=["A fresh start", "for the new year."],
    hook_facts="Two Homes  \u00b7  Immediate Occupancy",
    rooms=[
        (MS + "Holiday Exterior.jpg", 0.52, 0.40, "The Majestic  \u00b7  3 Bed  \u00b7  3.1 Bath", "Ready When You Are"),
        (MS + "Breakfast Nook Holiday.jpg", 0.10, 0.24, "The Majestic  \u00b7  Breakfast Nook", "New Year's Day Brunch"),
        (HE + "Dinette+Family room.jpeg", 0.30, 0.44, "The Heritage  \u00b7  4 Bed  \u00b7  3 Bath", "Room for New Traditions"),
        (HE + "Family Room.jpeg", 0.64, 0.78, "The Heritage  \u00b7  Family Room", "Countdown by the Fire"),
        (HE + "Front Straight.jpeg", 0.12, 0.26, "Pine Woods  \u00b7  Rochester Hills", "Your New Address"),
    ],
    greeting=["Happy New Year", "from our family to yours.",
              "Wishing you a bright", "and happy 2027."],
    end_bg=MS + "Holiday Exterior.jpg", end_bg_x=0.42,
    cta_url="landrhomes.com/pine-woods",
)

# Reel 29 (post Dec 28-30, 2026): Pine Woods, the week between the holidays.
# Same rules as reel 28.
REELS["pine_woods_week_between"] = dict(
    _TOWN,
    hook=(HE + "Front Straight.jpeg", 0.18, 0.30),
    hook_eyebrow="Pine Woods  \u00b7  Rochester Hills, MI",
    hook_lines=["The slowest week", "of the year."],
    hook_facts="Two Homes  \u00b7  Immediate Occupancy",
    rooms=[
        (MS + "Primary Bedroom Holiday.jpg", 1.0, 0.95, "The Majestic  \u00b7  First-Floor Primary", "Sleep In, Again"),
        (MS + "Breakfast Nook Holiday2.jpg", 0.08, 0.24, "The Majestic  \u00b7  Breakfast Nook", "Coffee, Refilled"),
        (HE + "Kitchen.jpeg", 0.68, 0.80, "The Heritage  \u00b7  The Kitchen", "Cookies for Lunch"),
        (MS + "Kitchen Holiday.jpg", 0.86, 0.70, "The Majestic  \u00b7  The Kitchen", "Something Simmering"),
        (HE + "Drop Zone.jpeg", 0.00, 0.14, "The Heritage  \u00b7  Drop Zone", "Boots Off, Staying In"),
    ],
    greeting=["Happy Holidays", "from our family to yours.",
              "Enjoy the week in between \u2014", "a happy new year is almost here."],
    end_bg=HE + "Front Angled.jpeg", end_bg_x=0.4,
    cta_url="landrhomes.com/pine-woods",
)

if __name__ == "__main__":
    build(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == "preview")
