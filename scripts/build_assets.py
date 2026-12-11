"""staynoveel profile v3 — Liquid Chrome / Neo-Futurism / editorial.
Dark cards (read as deliberate objects on both light and dark GitHub).
Display type outlined to paths; motion is SMIL so it plays inside <img>.
Usage: python3 build3.py <out_dir>
"""
import sys, os, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FD = "/usr/share/fonts/opentype/inter/"
BLACK, XB, LIGHT, THIN = FD + "InterDisplay-Black.otf", FD + "InterDisplay-ExtraBold.otf", FD + "InterDisplay-Light.otf", FD + "InterDisplay-ExtraLight.otf"

BG = "#07070B"
INK = "#EEF0F7"
MUTE = "#7D8196"
DIM = "#3A3D4C"
VIO, CYA, PNK, LIM = "#8E6BFF", "#3FE3FF", "#FF5FCF", "#D4FF4A"
SANS = "'Inter', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Consolas, monospace"
CJK = "'Noto Sans CJK JP', 'Hiragino Sans', 'Yu Gothic', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
EO = 'calcMode="spline" keySplines="0.16 1 0.3 1" keyTimes="0;1"'
EIO = 'calcMode="spline" keySplines="0.65 0 0.35 1" keyTimes="0;1"'
SINE = 'calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" keyTimes="0;0.5;1"'

_f = {}


def outline(font, s, size, x, y, track=0.0):
    if font not in _f:
        _f[font] = TTFont(font)
    f = _f[font]
    gs, cmap, hm = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    k = size / f["head"].unitsPerEm
    d, cx, bb = [], x, [1e9, 1e9, -1e9, -1e9]
    for ch in s:
        g = cmap[ord(ch)]
        if ch != " ":
            p = SVGPathPen(gs); gs[g].draw(TransformPen(p, (k, 0, 0, -k, cx, y))); d.append(p.getCommands())
            b = BoundsPen(gs); gs[g].draw(TransformPen(b, (k, 0, 0, -k, cx, y)))
            if b.bounds:
                bb = [min(bb[0], b.bounds[0]), min(bb[1], b.bounds[1]), max(bb[2], b.bounds[2]), max(bb[3], b.bounds[3])]
        cx += hm[g][0] * k + track * size
    return "".join(d), bb, cx - track * size


def fit(font, s, target_w, track=0.0):
    _, _, w = outline(font, s, 100, 0, 0, track)
    return 100 * target_w / w


def fade(b, dur=0.8, dy=16):
    return (f'<animate attributeName="opacity" from="0" to="1" begin="{b}s" dur="{dur}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" begin="{b}s" dur="{dur}s" fill="freeze" {EO}/>')


def defs(u, W, H):
    return f'''<defs>
<clipPath id="card{u}"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<filter id="blur{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>
<filter id="soft{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="liquid{u}" x="-5%" y="-10%" width="110%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.0035 0.011" numOctaves="1" seed="7" result="n">
    <animate attributeName="baseFrequency" values="0.0035 0.011;0.005 0.016;0.0035 0.011" dur="14s" repeatCount="indefinite"/></feTurbulence>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>
<linearGradient id="chrome{u}" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset="0.30" stop-color="#D5D9E6"/><stop offset="0.47" stop-color="#6B7083"/>
  <stop offset="0.53" stop-color="#15161D"/><stop offset="0.64" stop-color="#7E859C"/><stop offset="0.82" stop-color="#EEF1FA"/><stop offset="1" stop-color="#8E95AD"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="0 0;0 -0.07;0 0.05;0 0" keyTimes="0;0.35;0.7;1" dur="9s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="irid{u}" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
  <stop offset="0" stop-color="{VIO}"/><stop offset="0.5" stop-color="{CYA}"/><stop offset="1" stop-color="{PNK}"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="-0.3 0;0.3 0;-0.3 0" dur="10s" repeatCount="indefinite" {SINE}/></linearGradient>
<linearGradient id="shine{u}" x1="0" y1="0" x2="1" y2="0.35">
  <stop offset="0.40" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.95"/><stop offset="0.6" stop-color="#fff" stop-opacity="0"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;1 0" keyTimes="0;0.35;1" dur="6s" begin="2.4s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="glassStroke{u}" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#fff" stop-opacity="0.32"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.06"/><stop offset="1" stop-color="#fff" stop-opacity="0.18"/></linearGradient>
<linearGradient id="iridStroke{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VIO}"/><stop offset="0.5" stop-color="{CYA}"/><stop offset="1" stop-color="{PNK}"/></linearGradient>
<radialGradient id="orb{u}" cx="0.36" cy="0.30" r="0.75">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset="0.18" stop-color="#DDE1EE"/><stop offset="0.45" stop-color="#5D6276"/>
  <stop offset="0.62" stop-color="#14151C"/><stop offset="0.80" stop-color="#6E7590"/><stop offset="1" stop-color="#C9CEE0"/></radialGradient>
<radialGradient id="orbIrid{u}" cx="0.7" cy="0.8" r="0.6"><stop offset="0" stop-color="{CYA}" stop-opacity="0.75"/><stop offset="0.5" stop-color="{VIO}" stop-opacity="0.35"/><stop offset="1" stop-color="{PNK}" stop-opacity="0"/></radialGradient>
<pattern id="dots{u}" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.8" fill="#fff" opacity="0.07"/></pattern>
</defs>'''


def open_svg(W, H, title, u):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
            + defs(u, W, H) + f'<g clip-path="url(#card{u})"><rect width="{W}" height="{H}" fill="{BG}"/>')


def close_svg(W, H, u):
    return (f'<rect width="{W}" height="{H}" fill="url(#dots{u})"/></g>'
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="27.5" fill="none" stroke="url(#glassStroke{u})"/></svg>')


def aurora(u, blobs):
    out = []
    for (cx, cy, rx, ry, col, op, dx, dy, dur) in blobs:
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#blur{u})">'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy};0 0" dur="{dur}s" repeatCount="indefinite" {SINE}/></ellipse>')
    return "".join(out)


def glass(x, y, w, h, u, r=20, op=0.045):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff" fill-opacity="{op}" stroke="url(#glassStroke{u})"/>'
            f'<line x1="{x + r}" y1="{y + 0.5}" x2="{x + w - r}" y2="{y + 0.5}" stroke="#fff" stroke-opacity="0.35"/>')


def chrome_word(d, bb, u, begin, glitch=True, liquid=False):
    """Chrome-filled path with iridescent overlay, travelling shine and periodic chromatic glitch."""
    x0, y0, x1, y1 = bb
    h = y1 - y0
    g = []
    # rise-in reveal via clip
    g.append(f'<clipPath id="rv{u}"><rect x="{x0 - 20}" y="{y1 + 10}" width="{x1 - x0 + 40}" height="{h + 30}">'
             f'<animate attributeName="y" from="{y1 + 10}" to="{y0 - 12}" begin="{begin}s" dur="1.4s" fill="freeze" calcMode="spline" keySplines="0.19 1 0.22 1" keyTimes="0;1"/></rect></clipPath>')
    if glitch:
        cyc, k = 7, 1 / 7
        kt = f"0;{3 * k:.4f};{3.05 * k:.4f};{3.12 * k:.4f};{3.2 * k:.4f};{3.3 * k:.4f};1"
        g.append(f'<g opacity="0" style="mix-blend-mode:screen"><animate attributeName="opacity" values="0;0;0.9;0.6;0.9;0;0" keyTimes="{kt}" dur="{cyc}s" begin="{begin + 2}s" repeatCount="indefinite"/>'
                 f'<path d="{d}" fill="{CYA}" transform="translate(-7 0)"/><path d="{d}" fill="{PNK}" transform="translate(7 2)"/></g>')
    filt = f' filter="url(#liquid{u})"' if liquid else ""
    gy0 = y0 - 4
    g.append(f'<g clip-path="url(#rv{u})"><g{filt}>'
             f'<path d="{d}" fill="url(#chrome{u})"/>'
             f'<path d="{d}" fill="url(#irid{u})" opacity="0.38" style="mix-blend-mode:overlay"/>'
             f'<path d="{d}" fill="url(#shine{u})" opacity="0.8"/></g>')
    if glitch:
        # horizontal slice shift
        sy = y0 + h * 0.42
        cyc, k = 7, 1 / 7
        kt = f"0;{3 * k:.4f};{3.06 * k:.4f};{3.18 * k:.4f};{3.3 * k:.4f};1"
        g.append(f'<clipPath id="sl{u}"><rect x="{x0 - 30}" y="{sy}" width="{x1 - x0 + 60}" height="{h * 0.13}"/></clipPath>'
                 f'<g clip-path="url(#sl{u})" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" dur="{cyc}s" begin="{begin + 2}s" repeatCount="indefinite"/>'
                 f'<rect x="{x0 - 30}" y="{sy}" width="{x1 - x0 + 60}" height="{h * 0.13}" fill="{BG}"/>'
                 f'<path d="{d}" fill="url(#chrome{u})" transform="translate(22 0)"/></g>')
    g.append('</g>')
    return "".join(g)


def orb(u, cx, cy, r, begin, ring=True):
    rx, ry, tilt = r * 1.75, r * 0.38, -16
    ring_el = lambda half: (f'<clipPath id="rh{half}{u}"><rect x="{cx - rx - 20}" y="{cy - 200 if half == "b" else cy}" width="{2 * rx + 40}" height="200" '
                            f'transform="rotate({tilt} {cx} {cy})"/></clipPath>'
                            f'<g clip-path="url(#rh{half}{u})"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="url(#iridStroke{u})" stroke-width="7" transform="rotate({tilt} {cx} {cy})"/>'
                            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-opacity="0.55" stroke-width="1.2" transform="rotate({tilt} {cx} {cy})"/>'
                            f'<g transform="rotate({tilt} {cx} {cy})"><circle r="5" fill="#fff"><animateMotion dur="5s" repeatCount="indefinite" path="M{cx + rx},{cy} A{rx},{ry} 0 1 1 {cx - rx},{cy} A{rx},{ry} 0 1 1 {cx + rx},{cy}" '
                            f'/></circle></g></g>') if ring else ""
    # moving satellite must be rotated with ring: wrap
    body = (f'<circle cx="{cx}" cy="{cy}" r="{r * 1.25}" fill="{VIO}" opacity="0.35" filter="url(#soft{u})"/>'
            + (f'<g transform="rotate(0)">{ring_el("b")}</g>' if ring else "")
            + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#orb{u})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#orbIrid{u})" style="mix-blend-mode:screen"/>'
            f'<ellipse cx="{cx - r * 0.32}" cy="{cy - r * 0.42}" rx="{r * 0.28}" ry="{r * 0.14}" fill="#fff" opacity="0.85" transform="rotate(-30 {cx - r * 0.32} {cy - r * 0.42})"/>'
            + (ring_el("f") if ring else ""))
    return (f'<g opacity="0">{fade(begin, 1.2, 30)}<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -12;0 0" dur="6s" repeatCount="indefinite" {SINE}/>'
            f'{body}</g></g>')


def medal(u, cx, top, my, begin, r=42):
    """Cute gold medal on a two-tone ribbon, hanging from y=top and swinging gently."""
    # gradients
    g = [f'<defs><radialGradient id="gold{u}" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#FFF6D6"/>'
         f'<stop offset="0.35" stop-color="#FFD873"/><stop offset="0.75" stop-color="#E9A93A"/><stop offset="1" stop-color="#B87418"/></radialGradient>'
         f'<linearGradient id="goldRim{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B8"/><stop offset="1" stop-color="#C98A1B"/></linearGradient></defs>']
    sw = 15  # ribbon strip width
    rb = my - r + 6
    # ribbon: two strips crossing into a V
    g.append(f'<polygon points="{cx - 30},{top} {cx - 30 + sw},{top} {cx + 7},{rb} {cx - 8},{rb}" fill="{VIO}"/>'
             f'<polygon points="{cx + 30 - sw},{top} {cx + 30},{top} {cx + 8},{rb} {cx - 7},{rb}" fill="{PNK}"/>'
             f'<polygon points="{cx - 30 + 5},{top} {cx - 30 + 9},{top} {cx + 1},{rb} {cx - 3},{rb}" fill="#fff" fill-opacity="0.35"/>'
             f'<polygon points="{cx + 30 - 9},{top} {cx + 30 - 5},{top} {cx + 3},{rb} {cx - 1},{rb}" fill="#fff" fill-opacity="0.35"/>')
    # little loop
    g.append(f'<circle cx="{cx}" cy="{rb}" r="6" fill="none" stroke="url(#goldRim{u})" stroke-width="3"/>')
    # scalloped rim
    n, rr = 16, r + 4
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        rad = rr if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.sin(a):.1f},{my - rad * math.cos(a):.1f}")
    g.append(f'<polygon points="{" ".join(pts)}" fill="url(#goldRim{u})" stroke-linejoin="round"/>')
    g.append(f'<circle cx="{cx}" cy="{my}" r="{r - 3}" fill="url(#gold{u})"/>'
             f'<circle cx="{cx}" cy="{my}" r="{r - 9}" fill="none" stroke="#9A5E0E" stroke-opacity="0.45" stroke-dasharray="2 3"/>'
             f'<ellipse cx="{cx - 13}" cy="{my - 20}" rx="11" ry="5" fill="#fff" opacity="0.7" transform="rotate(-30 {cx - 13} {my - 20})"/>')
    # info on the medal
    tc = "#6B3F06"
    g.append(f'<text x="{cx}" y="{my - 12}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="{tc}">✦</text>'
             f'<text x="{cx}" y="{my + 5}" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="17" letter-spacing="0.5" fill="{tc}">GOLD</text>'
             f'<text x="{cx}" y="{my + 18}" text-anchor="middle" font-family="{MONO}" font-size="7.5" letter-spacing="1" fill="{tc}">INNOVERSE</text>'
             f'<text x="{cx}" y="{my + 28}" text-anchor="middle" font-family="{MONO}" font-size="7.5" letter-spacing="1" fill="{tc}">2026</text>')
    # sparkles
    for (sx, sy, d) in [(cx + r + 8, my - 22, 0), (cx - r - 6, my + 14, 0.9), (cx + r - 2, my + 30, 1.7)]:
        g.append(f'<path d="M{sx},{sy - 5} L{sx + 1.3},{sy - 1.3} L{sx + 5},{sy} L{sx + 1.3},{sy + 1.3} L{sx},{sy + 5} L{sx - 1.3},{sy + 1.3} L{sx - 5},{sy} L{sx - 1.3},{sy - 1.3} Z" fill="#FFE9A8" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1;0" dur="2.4s" begin="{begin + d}s" repeatCount="indefinite"/></path>')
    # drop in from above, then swing about the hanging point
    return (f'<g><animateTransform attributeName="transform" type="translate" from="0 -{my - top + r + 20}" to="0 0" begin="{begin}s" dur="1.1s" fill="freeze" calcMode="spline" keySplines="0.34 1.56 0.64 1" keyTimes="0;1"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" values="-4 {cx} {top};4 {cx} {top};-4 {cx} {top}" dur="3.2s" repeatCount="indefinite" {SINE}/>'
            + "".join(g) + '</g></g>')


def ticker(y, W, text, dur, col=MUTE, size=12.5):
    t = "".join(f'<text x="{x}" y="{y}" textLength="{W}" lengthAdjust="spacing" xml:space="preserve" font-family="{MONO}" font-size="{size}" letter-spacing="2" fill="{col}">{text}</text>' for x in (0, W))
    return f'<g>{t}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="{dur}s" repeatCount="indefinite"/></g>'


def label(x, y, s, col=MUTE, anchor="start", size=11.5):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{MONO}" font-size="{size}" letter-spacing="1.6" fill="{col}">{s}</text>'


# ======================================================== HERO
def hero(u="h"):
    W, H = 1200, 720
    s = [open_svg(W, H, "Elena Alimirzade Kargar — AI engineer and interface designer", u)]
    s.append(aurora(u, [(260, 160, 340, 180, VIO, 0.55, 90, 40, 22), (900, 520, 360, 200, CYA, 0.28, -120, -30, 26),
                        (620, 700, 420, 160, PNK, 0.30, 60, -60, 30), (1100, 80, 200, 140, VIO, 0.35, -40, 60, 18)]))
    # thin editorial rules
    s.append(f'<g opacity="0">{fade(0.2, 0.8, 0)}<line x1="48" y1="86" x2="1152" y2="86" stroke="#fff" stroke-opacity="0.14"/>'
             + label(48, 62, "STAYNOVEEL — PORTFOLIO", INK) + label(600, 62, "VOL. 01 / 2026", MUTE, "middle")
             + f'<circle cx="1034" cy="58" r="4" fill="{LIM}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>'
             + label(1152, 62, "BUILDING NOW", INK, "end") + '</g>')

    # chrome name
    size = fit(BLACK, "ELENA", 720, -0.02)
    d, bb, _ = outline(BLACK, "ELENA", size, 44, 352, -0.02)
    s.append(chrome_word(d, bb, u, 0.5))
    # editorial index numerals on the name
    s.append(f'<g opacity="0">{fade(1.6, 0.8, 0)}' + label(bb[0], bb[1] - 14, "N°01 — NAME", MUTE) + label(bb[2], bb[1] - 14, "[ e · l · e · n · a ]", MUTE, "end") + '</g>')

    sd, sbb, _ = outline(LIGHT, "ALIMIRZADE KARGAR", 46, 48, 428, 0.16)
    s.append(f'<clipPath id="sur{u}"><rect x="40" y="380" width="0" height="64"><animate attributeName="width" from="0" to="760" begin="1.4s" dur="1.6s" fill="freeze" {EIO}/></rect></clipPath>'
             f'<g clip-path="url(#sur{u})"><path d="{sd}" fill="{INK}" opacity="0.82"/></g>')

    # multi-script signature, vertical
    s.append(f'<g opacity="0">{fade(2.2, 1, 0)}<text x="830" y="140" font-family="{CJK}" font-size="15" letter-spacing="6" fill="{MUTE}" writing-mode="tb" glyph-orientation-vertical="0">エレナ・엘레나</text>'
             f'<line x1="836" y1="112" x2="836" y2="128" stroke="{MUTE}"/></g>')

    s.append(orb(u, 1000, 268, 96, 1.0))
    s.append(f'<g opacity="0">{fade(2.4, 0.8, 0)}' + label(1152, 444, "OBJ.01 — CHROME / IRIDESCENT", MUTE, "end") + '</g>')

    # glass panels
    py, ph = 488, 170
    cols = [(48, 352), (424, 352), (800, 352)]
    s.append(f'<g opacity="0">{fade(2.0, 0.9, 24)}{glass(48, py, 352, ph, u)}'
             + label(72, py + 34, "01 — ROLE", CYA)
             + f'<text x="72" y="{py + 76}" font-family="{SANS}" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{INK}">AI engineer in the making</text>'
             f'<text x="72" y="{py + 106}" font-family="{SANS}" font-size="16" fill="{MUTE}">Computer vision, intelligent systems</text>'
             f'<text x="72" y="{py + 128}" font-family="{SANS}" font-size="16" fill="{MUTE}">and interfaces with a point of view.</text></g>')

    words = [("Computer vision", CYA), ("Trajectory forecasting", VIO), ("Interaction design", PNK)]
    n, per = 3, 3.0
    tot = n * per
    rot = []
    for i, (w, c) in enumerate(words):
        a, b = i / n, (i + 1) / n
        e = 0.3 / tot
        if i == 0:
            kt, v = [0, e, b - e, b, 1], "0;1;1;0;0"
        elif i == n - 1:
            kt, v = [0, a, a + e, 1 - e, 1], "0;0;1;1;0"
        else:
            kt, v = [0, a, a + e, b - e, b, 1], "0;0;1;1;0;0"
        rot.append(f'<g opacity="0"><animate attributeName="opacity" values="{v}" keyTimes="{";".join(f"{k:.4f}" for k in kt)}" dur="{tot}s" begin="3s" repeatCount="indefinite"/>'
                   f'<animateTransform attributeName="transform" type="translate" values="0 10;0 0;0 0;0 -10" keyTimes="0;{e * 2 if i == 0 else a + e:.4f};{b - e:.4f};{b if i < n - 1 else 1:.4f}" dur="{tot}s" begin="3s" repeatCount="indefinite"/>'
                   f'<circle cx="455" cy="{py + 69}" r="6" fill="{c}"/>'
                   f'<text x="472" y="{py + 77}" font-family="{SANS}" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{INK}">{w}</text></g>')
    s.append(f'<g opacity="0">{fade(2.2, 0.9, 24)}{glass(424, py, 352, ph, u)}' + label(448, py + 34, "02 — FOCUS", VIO) + "".join(rot)
             + f'<rect x="448" y="{py + 112}" width="304" height="2" rx="1" fill="#fff" fill-opacity="0.1"/>'
             f'<rect x="448" y="{py + 112}" width="0" height="2" rx="1" fill="url(#iridStroke{u})"><animate attributeName="width" values="0;304" dur="{per}s" begin="3s" repeatCount="indefinite"/></rect>'
             + label(448, py + 140, "CYCLING — 3 TRACKS", MUTE, size=10.5) + '</g>')

    # recently panel — text left, a little medal hanging from the panel's top edge
    s.append(f'<g opacity="0">{fade(2.4, 0.9, 24)}{glass(800, py, 352, ph, u)}' + label(824, py + 34, "03 — RECENTLY", PNK)
             + f'<text x="824" y="{py + 76}" font-family="{SANS}" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{INK}">Innoverse 2026</text>'
             f'<text x="824" y="{py + 102}" font-family="{SANS}" font-size="15" fill="{MUTE}">International</text>'
             f'<text x="824" y="{py + 122}" font-family="{SANS}" font-size="15" fill="{MUTE}">innovation competition</text>'
             + medal(u, 1076, py, py + 104, 2.9) + '</g>')

    s.append(f'<line x1="0" y1="684" x2="{W}" y2="684" stroke="#fff" stroke-opacity="0.08"/>')
    s.append(ticker(707, W, "COMPUTER VISION  ◆  INTELLIGENT SYSTEMS  ◆  MACHINE LEARNING  ◆  INTERFACE DESIGN  ◆  ENGINEERING  ◆  ", 34))
    s.append(close_svg(W, H, u))
    return "".join(s)


# ======================================================== WORK
def work(u="w"):
    W, H = 1200, 560
    s = [open_svg(W, H, "Selected work — NEXUS and RoadSense X", u)]
    s.append(aurora(u, [(200, 480, 320, 160, CYA, 0.22, 80, -30, 24), (1000, 120, 320, 160, PNK, 0.24, -80, 40, 28), (620, 300, 260, 140, VIO, 0.25, 40, 30, 20)]))
    td, tbb, _ = outline(XB, "Selected work", 54, 46, 112, -0.02)
    s.append(f'<g opacity="0">{fade(0.2)}' + label(48, 56, "SECTION 02 — WORK", CYA) + f'<path d="{td}" fill="{INK}"/>' + label(1152, 112, "02 PROJECTS", MUTE, "end") + '</g>')

    cards = [(48, "NEXUS", "Crisis-management command centre", ["A smart city's central AI is hit by a cyberattack.",
              "NEXUS gives operators ten screens to regain control,", "with live OpenStreetMap and Open-Meteo data."],
              "INNOVERSE 2026 · TEAM SMA-W1", ["HTML", "CSS", "JavaScript", "Leaflet"], CYA, "map"),
             (612, "RoadSense X", "AI road-scene analysis", ["Road-scene understanding and 3D city visualisation.",
              "My workstream: predictive intelligence —", "trajectory forecasting and Future Replay."],
              "TEAM PROJECT · IN PROGRESS", ["Computer vision", "Forecasting", "3D"], PNK, "road")]
    for i, (x, name, sub, body, meta, tags, col, viz) in enumerate(cards):
        y, w, h = 150, 540, 370
        b = 0.6 + i * 0.25
        g = [glass(x, y, w, h, u, 24, 0.05)]
        # viz strip
        vx, vy, vw, vh = x + 20, y + 20, w - 40, 128
        g.append(f'<clipPath id="vz{i}{u}"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="14"/></clipPath><g clip-path="url(#vz{i}{u})">'
                 f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#000" fill-opacity="0.45"/>')
        if viz == "map":
            for k in range(1, 12):
                g.append(f'<line x1="{vx + k * vw / 12:.0f}" y1="{vy}" x2="{vx + k * vw / 12 - 30:.0f}" y2="{vy + vh}" stroke="#fff" stroke-opacity="0.06"/>')
            for k in range(1, 5):
                g.append(f'<line x1="{vx}" y1="{vy + k * vh / 5:.0f}" x2="{vx + vw}" y2="{vy + k * vh / 5 + 10:.0f}" stroke="#fff" stroke-opacity="0.06"/>')
            route = f"M{vx + 20},{vy + 100} C{vx + 120},{vy + 30} {vx + 210},{vy + 120} {vx + 300},{vy + 60} S{vx + 430},{vy + 20} {vx + 480},{vy + 70}"
            g.append(f'<path d="{route}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 6"><animate attributeName="stroke-dashoffset" from="0" to="-48" dur="2s" repeatCount="indefinite"/></path>')
            for (px, py_, c, dl) in [(vx + 120, vy + 52, CYA, 0), (vx + 300, vy + 60, PNK, 0.6), (vx + 430, vy + 34, LIM, 1.2), (vx + 210, vy + 98, CYA, 1.8), (vx + 60, vy + 30, VIO, 0.9)]:
                g.append(f'<circle cx="{px}" cy="{py_}" r="4" fill="{c}"/><circle cx="{px}" cy="{py_}" r="4" fill="none" stroke="{c}" stroke-width="1.5">'
                         f'<animate attributeName="r" values="4;22" dur="2.4s" begin="{dl}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="2.4s" begin="{dl}s" repeatCount="indefinite"/></circle>')
            g.append(label(vx + 14, vy + 22, "LIVE MAP LAYER · OSM + OPEN-METEO", col, size=10))
        else:
            hx = vx + vw / 2
            for k in range(-4, 5):
                g.append(f'<line x1="{hx + k * 14}" y1="{vy + 18}" x2="{hx + k * 110}" y2="{vy + vh}" stroke="#fff" stroke-opacity="{0.22 if abs(k) in (1, 3) else 0.06}"/>')
            for k in range(6):
                yy = vy + 24 + (k * 22)
                g.append(f'<line x1="{hx - 12}" y1="{yy}" x2="{hx + 12}" y2="{yy}" stroke="#fff" stroke-opacity="0.35" stroke-width="2">'
                         f'<animateTransform attributeName="transform" type="translate" values="0 0;0 22" dur="0.6s" repeatCount="indefinite"/></line>')
            # tracked object + forecast fan
            ox, oy = hx - 90, vy + 96
            g.append(f'<rect x="{ox - 16}" y="{oy - 14}" width="32" height="24" fill="none" stroke="{CYA}" stroke-width="1.6"/>')
            for j, (ex, ey, c) in enumerate([(hx - 40, vy + 30, PNK), (hx - 10, vy + 34, VIO), (hx - 110, vy + 26, LIM)]):
                p = f"M{ox},{oy - 14} Q{ox + 10},{vy + 50} {ex},{ey}"
                g.append(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="4 5" opacity="{0.9 - j * 0.2}">'
                         f'<animate attributeName="stroke-dashoffset" from="0" to="-36" dur="1.4s" repeatCount="indefinite"/></path>'
                         f'<circle cx="{ex}" cy="{ey}" r="3" fill="{c}"/>')
            g.append(label(vx + 14, vy + 22, "FUTURE REPLAY · TRAJECTORY FORECAST", col, size=10))
        g.append('</g>')
        g.append(label(x + 28, y + 180, meta, col, size=10.5))
        nd, nbb, _ = outline(XB, name, 38, x + 26, y + 226, -0.02)
        g.append(f'<path d="{nd}" fill="{INK}"/>')
        g.append(f'<text x="{nbb[2] + 14:.0f}" y="{y + 226}" font-family="{SANS}" font-size="16" fill="{MUTE}">— {sub}</text>')
        for j, line in enumerate(body):
            g.append(f'<text x="{x + 28}" y="{y + 262 + j * 23}" font-family="{SANS}" font-size="16" fill="{INK}" fill-opacity="0.82">{line}</text>')
        tx = x + 28
        for tg in tags:
            tw = len(tg) * 7.6 + 22
            g.append(f'<rect x="{tx}" y="{y + 326}" width="{tw:.0f}" height="26" rx="13" fill="none" stroke="#fff" stroke-opacity="0.22"/>'
                     f'<text x="{tx + tw / 2:.0f}" y="{y + 343}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{INK}">{tg}</text>')
            tx += tw + 8
        s.append(f'<g opacity="0">{fade(b, 0.9, 30)}{"".join(g)}</g>')
    s.append(close_svg(W, H, u))
    return "".join(s)


# ======================================================== STACK
STACK = [("LANGUAGES", CYA, ["Python", "TypeScript", "JavaScript", "C++", "Java", "Kotlin", "SQL"]),
         ("AI / ML", VIO, ["PyTorch", "TensorFlow", "OpenCV", "Ultralytics", "Hugging Face", "scikit-learn"]),
         ("FRONTEND", PNK, ["React", "Next.js", "Three.js", "GSAP", "Tailwind"]),
         ("BACKEND", LIM, ["FastAPI", "Django", "Node.js", "PostgreSQL", "MongoDB"]),
         ("TOOLING", "#FFFFFF", ["Git", "Docker", "Jupyter", "Figma", "Vercel"])]


def stack(u="s"):
    W, H = 1200, 520
    s = [open_svg(W, H, "Toolkit", u)]
    s.append(aurora(u, [(150, 90, 300, 140, VIO, 0.3, 60, 30, 24), (1050, 470, 320, 150, CYA, 0.2, -70, -20, 28)]))
    td, _, _ = outline(XB, "Toolkit", 54, 46, 112, -0.02)
    s.append(f'<g opacity="0">{fade(0.2)}' + label(48, 56, "SECTION 03 — STACK", VIO) + f'<path d="{td}" fill="{INK}"/>' + label(1152, 112, "5 DOMAINS · 28 TOOLS", MUTE, "end") + '</g>')
    cw, gap, top = 208, 15, 150
    for i, (cat, col, items) in enumerate(STACK):
        x = 48 + i * (cw + gap)
        b = 0.5 + i * 0.15
        focus = cat == "AI / ML"
        g = [glass(x, top, cw, 330, u, 20, 0.07 if focus else 0.04)]
        if focus:
            g.append(f'<rect x="{x}" y="{top}" width="{cw}" height="330" rx="20" fill="none" stroke="url(#iridStroke{u})" stroke-width="1.5">'
                     f'<animate attributeName="stroke-opacity" values="1;0.35;1" dur="3s" repeatCount="indefinite"/></rect>')
        g.append(f'<circle cx="{x + 24}" cy="{top + 30}" r="5" fill="{col}"/>' + label(x + 38, top + 34, cat, INK, size=11))
        g.append(label(x + cw - 18, top + 34, f"{i + 1:02d}", MUTE, "end", 11))
        g.append(f'<line x1="{x + 18}" y1="{top + 52}" x2="{x + cw - 18}" y2="{top + 52}" stroke="#fff" stroke-opacity="0.1"/>')
        for j, it in enumerate(items):
            yy = top + 70 + j * 36
            g.append(f'<g opacity="0">{fade(b + 0.5 + j * 0.07, 0.6, 8)}<rect x="{x + 16}" y="{yy}" width="{cw - 32}" height="28" rx="14" fill="#fff" fill-opacity="0.04" stroke="#fff" stroke-opacity="0.12"/>'
                     f'<text x="{x + 30}" y="{yy + 19}" font-family="{SANS}" font-size="14.5" font-weight="500" fill="{INK}">{it}</text></g>')
        if focus:
            g.append(label(x + cw / 2, top + 314, "◆ PRIMARY FOCUS", VIO, "middle", 10))
        # each column drifts at its own depth
        s.append(f'<g opacity="0">{fade(b, 0.9, 30)}<g><animateTransform attributeName="transform" type="translate" values="0 0;0 {-4 - i % 3 * 2};0 0" dur="{5 + i}s" repeatCount="indefinite" {SINE}/>{"".join(g)}</g></g>')
    s.append(close_svg(W, H, u))
    return "".join(s)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "assets"
    os.makedirs(out, exist_ok=True)
    for name, fn in (("hero", hero), ("work", work), ("stack", stack)):
        open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8").write(fn())
    print("ok")
