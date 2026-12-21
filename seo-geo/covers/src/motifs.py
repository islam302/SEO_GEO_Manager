"""Shared background + reusable flat-vector motifs for Etqan blog covers.

Every function returns an SVG fragment string. Coordinates are in the
1600x1000 cover space. No text is ever emitted (covers are text-free).
"""
import math

W, H = 1600, 1000

# ---- palette -------------------------------------------------------------
NAVY = "#171B49"
NAVY2 = "#1F2340"      # dark sidebar / phone frame
BLUE = "#01519B"
BLUE2 = "#084C87"      # dark placeholder bar
MID = "#1E92C1"
CYAN = "#49DCFB"
CYAN2 = "#4FC3E6"
GREY = "#CDD6E6"
PALE = "#E1E7F0"
LIGHT = "#E8EEF6"
WHITE = "#FFFFFF"
TINT = "#E6F4FA"       # highlighted row fill
AMBER = "#F5A524"
CORAL = "#FF6B6B"
AMBER_T = "#FDEBCB"
CORAL_T = "#FFE0E0"
SIDEDOT = "#3A3F6E"


class Defs:
    """Collects per-scene <defs> (masks, gradients) with unique ids."""

    def __init__(self):
        self.items = []
        self.n = 0

    def uid(self, p="d"):
        self.n += 1
        return f"{p}{self.n}"

    def add(self, s):
        self.items.append(s)

    def lin(self, c1, c2, x1=0, y1=0, x2=1, y2=1):
        i = self.uid("g")
        self.add(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
                 f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
        return f"url(#{i})"


D = Defs()  # reset per scene via new_scene()


def new_scene():
    # reset in place so `from motifs import D` references stay valid
    D.items = []
    D.n = 0
    return D


# ---- background ----------------------------------------------------------
def background():
    return f'''
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#141733"/>
    <stop offset="0.42" stop-color="#0E2A57"/>
    <stop offset="1" stop-color="#034C8A"/>
  </linearGradient>
  <radialGradient id="glow" cx="1340" cy="130" r="620" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#3C9DC6" stop-opacity="0.85"/>
    <stop offset="0.45" stop-color="#2E7FAE" stop-opacity="0.45"/>
    <stop offset="1" stop-color="#2E7FAE" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx="1450" cy="900" r="500" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#0A5AA0" stop-opacity="0.5"/>
    <stop offset="1" stop-color="#0A5AA0" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse" x="0" y="0">
    <circle cx="2" cy="2" r="1.6" fill="#FFFFFF" fill-opacity="0.13"/>
  </pattern>
  <filter id="sh" x="-30%" y="-30%" width="160%" height="170%">
    <feDropShadow dx="0" dy="26" stdDeviation="28" flood-color="#040A26" flood-opacity="0.5"/>
  </filter>
  <filter id="sh2" x="-50%" y="-50%" width="200%" height="200%">
    <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#040A26" flood-opacity="0.38"/>
  </filter>
  <filter id="sh3" x="-50%" y="-50%" width="200%" height="200%">
    <feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#0B2350" flood-opacity="0.22"/>
  </filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#glow2)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
<g fill="none" stroke="#FFFFFF" stroke-width="2">
  <circle cx="1380" cy="120" r="280" stroke-opacity="0.08"/>
  <circle cx="1380" cy="120" r="400" stroke-opacity="0.06"/>
  <circle cx="180" cy="880" r="220" stroke-opacity="0.07"/>
</g>'''


def svg_doc(body):
    defs = "<defs>" + "".join(D.items) + "</defs>" if D.items else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">{background()}{defs}{body}</svg>')


# ---- primitives ----------------------------------------------------------
def rr(x, y, w, h, r, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" fill="{fill}" {extra}/>'


def bar(x, y, w, h=18, fill=GREY, extra=""):
    return rr(x, y, w, h, h / 2, fill, extra)


def circ(cx, cy, r, fill, extra=""):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>'


def card(x, y, w, h, r=32, fill=WHITE, shadow="sh", extra=""):
    return f'<g filter="url(#{shadow})">{rr(x, y, w, h, r, fill, extra)}</g>'


def top_round(x, y, w, h, r, fill):
    return (f'<path d="M{x} {y+h} V{y+r} Q{x} {y} {x+r} {y} H{x+w-r} Q{x+w} {y} {x+w} {y+r} '
            f'V{y+h} Z" fill="{fill}"/>')


def left_bottom_round(x, y, w, h, r, fill):
    return f'<path d="M{x} {y} H{x+w} V{y+h} H{x+r} Q{x} {y+h} {x} {y+h-r} Z" fill="{fill}"/>'


def line(x1, y1, x2, y2, color, sw=4, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" {extra}/>')


def path(d, fill="none", stroke=None, sw=4, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def g(content, t="", extra=""):
    tr = f' transform="{t}"' if t else ""
    return f"<g{tr} {extra}>{content}</g>"


# ---- marks ----------------------------------------------------------------
def check(cx, cy, s, color=WHITE, sw=None):
    sw = sw or s * 0.17
    return path(f"M{cx-0.42*s:.1f} {cy+0.02*s:.1f} L{cx-0.12*s:.1f} {cy+0.32*s:.1f} L{cx+0.45*s:.1f} {cy-0.32*s:.1f}",
                stroke=color, sw=sw)


def cross(cx, cy, s, color=WHITE, sw=None):
    sw = sw or s * 0.17
    a = s * 0.3
    return line(cx - a, cy - a, cx + a, cy + a, color, sw) + line(cx - a, cy + a, cx + a, cy - a, color, sw)


def check_badge(cx, cy, r, fill=MID, mark=WHITE):
    return circ(cx, cy, r, fill) + check(cx, cy, r * 1.15, mark)


def cross_badge(cx, cy, r, fill=CORAL, mark=WHITE):
    return circ(cx, cy, r, fill) + cross(cx, cy, r * 1.1, mark)


def arrow(x1, y1, x2, y2, color=CYAN2, sw=8, head=22):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
    p1 = (x2 - head * math.cos(a) + head * 0.65 * math.sin(a), y2 - head * math.sin(a) - head * 0.65 * math.cos(a))
    p2 = (x2 - head * math.cos(a) - head * 0.65 * math.sin(a), y2 - head * math.sin(a) + head * 0.65 * math.cos(a))
    return (line(x1, y1, bx, by, color, sw) +
            f'<path d="M{x2:.1f} {y2:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{color}" '
            f'stroke="{color}" stroke-width="{sw*0.5}" stroke-linejoin="round"/>')


def arrowhead(x, y, ang, color, size=22):
    a = ang
    p1 = (x - size * math.cos(a) + size * 0.65 * math.sin(a), y - size * math.sin(a) - size * 0.65 * math.cos(a))
    p2 = (x - size * math.cos(a) - size * 0.65 * math.sin(a), y - size * math.sin(a) + size * 0.65 * math.cos(a))
    return (f'<path d="M{x:.1f} {y:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{color}" '
            f'stroke="{color}" stroke-width="5" stroke-linejoin="round"/>')


def connector(x1, y1, x2, y2, color=CYAN, sw=4, dotted=True, ends=True, horizontal=True, opacity=0.85):
    if horizontal:
        mx = (x1 + x2) / 2
        d = f"M{x1:.1f} {y1:.1f} C{mx:.1f} {y1:.1f} {mx:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"
    else:
        my = (y1 + y2) / 2
        d = f"M{x1:.1f} {y1:.1f} C{x1:.1f} {my:.1f} {x2:.1f} {my:.1f} {x2:.1f} {y2:.1f}"
    dash = 'stroke-dasharray="1 14"' if dotted else ""
    out = path(d, stroke=color, sw=sw if not dotted else sw * 1.6, extra=f'{dash} stroke-opacity="{opacity}"')
    if ends:
        out += circ(x1, y1, 8, color) + circ(x2, y2, 8, color)
    return out


def placeholder_rows(x, y, widths, gap=34, h=18, fills=None):
    out = ""
    for i, w in enumerate(widths):
        f = fills[i] if fills else (GREY if i % 2 == 0 else PALE)
        out += bar(x, y + i * gap, w, h, f)
    return out


def pill(x, y, w, h, fill):
    return rr(x, y, w, h, h / 2, fill)


def avatar(cx, cy, r, fill=MID, fig=WHITE, fig_op=1.0):
    op = f'fill-opacity="{fig_op}"'
    return (circ(cx, cy, r, fill) + circ(cx, cy - 0.17 * r, 0.3 * r, fig, op) +
            path(f"M{cx-0.56*r:.1f} {cy+0.64*r:.1f} Q{cx-0.52*r:.1f} {cy+0.2*r:.1f} {cx:.1f} {cy+0.2*r:.1f} "
                 f"Q{cx+0.52*r:.1f} {cy+0.2*r:.1f} {cx+0.56*r:.1f} {cy+0.64*r:.1f} Z", fill=fig, extra=op))


def person(cx, cy, s, fill=WHITE):
    """Standalone silhouette (head + shoulders), s = height."""
    return (circ(cx, cy - 0.28 * s, 0.2 * s, fill) +
            path(f"M{cx-0.42*s:.1f} {cy+0.5*s:.1f} V{cy+0.25*s:.1f} Q{cx-0.42*s:.1f} {cy:.1f} {cx-0.18*s:.1f} {cy:.1f} "
                 f"H{cx+0.18*s:.1f} Q{cx+0.42*s:.1f} {cy:.1f} {cx+0.42*s:.1f} {cy+0.25*s:.1f} V{cy+0.5*s:.1f} Z", fill=fill))


# ---- containers ------------------------------------------------------------
def browser(x, y, w, h, r=30, bar_h=64, url=True, shadow="sh"):
    out = card(x, y, w, h, r, WHITE, shadow)
    out += top_round(x, y, w, bar_h, r, LIGHT)
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        out += circ(x + 34 + i * 28, y + bar_h / 2, 8, c)
    if url:
        out += bar(x + 130, y + bar_h / 2 - 12, min(360, w * 0.4), 24, WHITE)
    return out


def phone(x, y, w, h, screen=WHITE, frame=NAVY2, shadow="sh"):
    out = card(x, y, w, h, 52, frame, shadow)
    out += rr(x + 16, y + 16, w - 32, h - 32, 40, screen)
    out += bar(x + w / 2 - 50, y + 30, 100, 16, frame)
    return out


def chat_bubble(x, y, w, h, fill=WHITE, side="left", lines=2, line_fill=GREY, r=26, shadow=None):
    tail = (f'<path d="M{x+18} {y+h-2} L{x-4} {y+h+18} L{x+46} {y+h-2} Z" fill="{fill}"/>' if side == "left" else
            f'<path d="M{x+w-18} {y+h-2} L{x+w+4} {y+h+18} L{x+w-46} {y+h-2} Z" fill="{fill}"/>')
    body = rr(x, y, w, h, r, fill) + tail
    if shadow:
        body = f'<g filter="url(#{shadow})">{body}</g>'
    pad = 28
    lh = 16
    total = lines * lh + (lines - 1) * 14
    y0 = y + (h - total) / 2
    for i in range(lines):
        lw = (w - 2 * pad) * (1 if i < lines - 1 or lines == 1 else 0.62)
        body += bar(x + pad, y0 + i * (lh + 14), lw, lh, line_fill)
    return body


def tile(x, y, w, h, fill=WHITE, r=26, shadow="sh2"):
    return card(x, y, w, h, r, fill, shadow)


# ---- objects / icons -------------------------------------------------------
def magnifier(cx, cy, r=100, ang=45, lens="#CFE9F3"):
    a = math.radians(ang)
    hx1, hy1 = cx + (r + 4) * math.cos(a), cy + (r + 4) * math.sin(a)
    hx2, hy2 = cx + (r + 90) * math.cos(a), cy + (r + 90) * math.sin(a)
    inner = (circ(cx, cy, r, lens, 'fill-opacity="0.8"') +
             circ(cx, cy, r, "none", f'stroke="{WHITE}" stroke-width="{r*0.2:.1f}"') +
             line(hx1, hy1, hx2, hy2, WHITE, r * 0.2) +
             path(f"M{cx-r*0.55:.1f} {cy-r*0.2:.1f} A{r*0.6:.1f} {r*0.6:.1f} 0 0 1 {cx-r*0.15:.1f} {cy-r*0.58:.1f}",
                  stroke=WHITE, sw=r * 0.08, extra='stroke-opacity="0.8"'))
    return f'<g filter="url(#sh2)">{inner}</g>'


def coin_stack(cx, cy, n=5, rx=70, ry=22, step=26):
    out = ""
    for i in range(n):
        y = cy - i * step
        out += f'<ellipse cx="{cx}" cy="{y+12}" rx="{rx}" ry="{ry}" fill="#1A84B5"/>'
        out += rr(cx - rx, y, 2 * rx, 12, 0, "#1A84B5")
        out += f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{"#3FB8E0" if i == n-1 else "#2AA3D3"}"/>'
        if i < n - 1:
            out += path(f"M{cx-rx*0.7} {y+ry*0.4} Q{cx} {y+ry*1.15} {cx+rx*0.7} {y+ry*0.4}", stroke=WHITE, sw=2.5,
                        extra='stroke-opacity="0.55"')
    top = cy - (n - 1) * step
    out += f'<ellipse cx="{cx}" cy="{top}" rx="{rx*0.68}" ry="{ry*0.6}" fill="none" stroke="{WHITE}" stroke-opacity="0.7" stroke-width="3"/>'
    return f'<g filter="url(#sh2)">{out}</g>'


def gear(cx, cy, R, n=8, fill=MID, hole=WHITE, depth=0.24, rot=0):
    r = R * (1 - depth)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + math.radians(rot)
        w = math.pi / n
        for rad, da in ((r, -0.62), (R, -0.36), (R, 0.36), (r, 0.62)):
            pts.append((cx + rad * math.cos(a + da * w), cy + rad * math.sin(a + da * w)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    return path(d, fill=fill, stroke=fill, sw=R * 0.06) + circ(cx, cy, R * 0.32, hole)


def box(cx, cy, s, fill=MID, tape=CYAN2, shade="#1A7FAD"):
    """Flat front-view carton with lid band and tape; s = width."""
    h = s * 0.82
    x, y = cx - s / 2, cy - h / 2
    return (rr(x, y, s, h, s * 0.08, fill) +
            rr(x, y, s, h * 0.26, s * 0.08, shade) + rr(x, y + h * 0.14, s, h * 0.12, 0, shade) +
            rr(cx - s * 0.09, y, s * 0.18, h * 0.5, 2, tape) +
            bar(x + s * 0.12, y + h * 0.7, s * 0.3, s * 0.08, WHITE, 'fill-opacity="0.55"'))


def package(cx, cy, s, fill="#D9A867", shade="#C8924E", tape="#EFD3A6"):
    return box(cx, cy, s, fill, tape, shade)


def icon_cart(cx, cy, s, c=WHITE, sw=None):
    sw = sw or s * 0.09
    d = (f"M{cx-0.5*s:.1f} {cy-0.38*s:.1f} H{cx-0.34*s:.1f} L{cx-0.2*s:.1f} {cy+0.18*s:.1f} H{cx+0.36*s:.1f} "
         f"L{cx+0.48*s:.1f} {cy-0.22*s:.1f} H{cx-0.28*s:.1f}")
    return path(d, stroke=c, sw=sw) + circ(cx - 0.12 * s, cy + 0.38 * s, s * 0.08, c) + circ(cx + 0.28 * s, cy + 0.38 * s, s * 0.08, c)


def icon_boxes(cx, cy, s, c1=WHITE, c2=CYAN):
    q = s * 0.46
    return (rr(cx - q - 2, cy, q, q, q * 0.14, c1) + rr(cx + 2, cy, q, q, q * 0.14, c2) +
            rr(cx - q / 2, cy - q - 4, q, q, q * 0.14, c1) +
            rr(cx - q / 2 + q * 0.38, cy - q - 4, q * 0.24, q * 0.35, 2, c2 if c1 != c2 else NAVY))


def icon_ledger(cx, cy, s, c=WHITE, accent=CYAN):
    w, h = s * 0.78, s
    x, y = cx - w / 2, cy - h / 2
    out = rr(x, y, w, h, s * 0.1, c) + rr(x, y, w * 0.16, h, s * 0.06, accent)
    for i in range(3):
        out += bar(x + w * 0.3, y + h * (0.22 + i * 0.22), w * 0.55, s * 0.08, MID)
    return out


def icon_chat(cx, cy, s, fill=CYAN2, dots=WHITE):
    w, h = s, s * 0.74
    x, y = cx - w / 2, cy - h / 2 - s * 0.06
    return (rr(x, y, w, h, h * 0.4, fill) +
            f'<path d="M{x+w*0.2:.1f} {y+h-4:.1f} L{x+w*0.08:.1f} {y+h+s*0.2:.1f} L{x+w*0.45:.1f} {y+h-4:.1f} Z" fill="{fill}"/>' +
            "".join(circ(cx + (i - 1) * s * 0.24, y + h / 2, s * 0.07, dots) for i in range(3)))


def icon_bell(cx, cy, s, fill=WHITE):
    d = (f"M{cx-0.38*s:.1f} {cy+0.22*s:.1f} Q{cx-0.3*s:.1f} {cy+0.1*s:.1f} {cx-0.3*s:.1f} {cy-0.08*s:.1f} "
         f"Q{cx-0.3*s:.1f} {cy-0.42*s:.1f} {cx:.1f} {cy-0.42*s:.1f} Q{cx+0.3*s:.1f} {cy-0.42*s:.1f} {cx+0.3*s:.1f} {cy-0.08*s:.1f} "
         f"Q{cx+0.3*s:.1f} {cy+0.1*s:.1f} {cx+0.38*s:.1f} {cy+0.22*s:.1f} Z")
    return (path(d, fill=fill) + circ(cx, cy + 0.32 * s, 0.1 * s, fill) + circ(cx, cy - 0.46 * s, 0.06 * s, fill))


def icon_flag(cx, cy, s, fill=AMBER, pole=BLUE2):
    return (line(cx - 0.3 * s, cy - 0.45 * s, cx - 0.3 * s, cy + 0.45 * s, pole, s * 0.1) +
            path(f"M{cx-0.3*s:.1f} {cy-0.42*s:.1f} H{cx+0.4*s:.1f} L{cx+0.22*s:.1f} {cy-0.2*s:.1f} L{cx+0.4*s:.1f} {cy+0.02*s:.1f} H{cx-0.3*s:.1f} Z",
                 fill=fill))


def wrench(cx, cy, s, fill=WHITE, ang=-45):
    m = D.uid("m")
    D.add(f'<mask id="{m}"><rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff"/>'
          f'<g transform="translate({cx} {cy}) rotate({ang})">'
          f'<rect x="{-0.1*s:.1f}" y="{-0.62*s:.1f}" width="{0.2*s:.1f}" height="{0.3*s:.1f}" rx="4" fill="#000"/></g></mask>')
    body = (f'<g transform="translate({cx} {cy}) rotate({ang})">'
            + circ(0, -0.42 * s, 0.24 * s, fill)
            + rr(-0.09 * s, -0.3 * s, 0.18 * s, 0.78 * s, 0.09 * s, fill)
            + "</g>")
    return f'<g mask="url(#{m})">{body}</g>'


def warning(cx, cy, s, fill=AMBER, mark=WHITE):
    h = s * 0.88
    d = (f"M{cx:.1f} {cy-h/2:.1f} L{cx+s/2:.1f} {cy+h/2:.1f} L{cx-s/2:.1f} {cy+h/2:.1f} Z")
    return (path(d, fill=fill, stroke=fill, sw=s * 0.14) +
            bar(cx - s * 0.055, cy - h * 0.18, s * 0.11, h * 0.42, mark) + circ(cx, cy + h * 0.36, s * 0.065, mark))


def grad_cap(cx, cy, s, top=NAVY2, band=BLUE2, tassel=CYAN):
    return (path(f"M{cx-0.3*s:.1f} {cy+0.02*s:.1f} V{cy+0.26*s:.1f} Q{cx:.1f} {cy+0.42*s:.1f} {cx+0.3*s:.1f} {cy+0.26*s:.1f} V{cy+0.02*s:.1f} Z", fill=band) +
            path(f"M{cx:.1f} {cy-0.3*s:.1f} L{cx+0.56*s:.1f} {cy-0.04*s:.1f} L{cx:.1f} {cy+0.2*s:.1f} L{cx-0.56*s:.1f} {cy-0.04*s:.1f} Z", fill=top) +
            line(cx + 0.42 * s, cy - 0.04 * s, cx + 0.42 * s, cy + 0.3 * s, tassel, s * 0.04) + circ(cx + 0.42 * s, cy + 0.33 * s, s * 0.05, tassel) +
            circ(cx, cy - 0.05 * s, s * 0.05, tassel))


def storefront(cx, cy, s, wall=WHITE, awn1=MID, awn2=CYAN2, door=BLUE2):
    w = s
    x = cx - w / 2
    y = cy - s * 0.5
    out = rr(x + w * 0.05, y + s * 0.3, w * 0.9, s * 0.7, s * 0.04, wall)
    n = 5
    sw = w / n
    for i in range(n):
        c = awn1 if i % 2 == 0 else awn2
        out += rr(x + i * sw, y + s * 0.08, sw, s * 0.2, 0, c)
        out += circ(x + i * sw + sw / 2, y + s * 0.28, sw / 2, c)
    out += rr(x, y, w, s * 0.1, s * 0.04, NAVY2)
    out += rr(x + w * 0.16, y + s * 0.5, w * 0.3, s * 0.24, s * 0.03, LIGHT)
    out += rr(x + w * 0.56, y + s * 0.5, w * 0.26, s * 0.5, s * 0.03, door)
    return out


def calendar(x, y, w, h, head=BLUE, cols=7, rows=5, cell_fill=LIGHT, shadow="sh"):
    out = card(x, y, w, h, 32, WHITE, shadow)
    out += top_round(x, y, w, 110, 32, head)
    for i in (0.25, 0.75):
        out += rr(x + w * i - 10, y - 26, 20, 64, 10, NAVY2)
    return out


def clock(cx, cy, r, face=WHITE, rim=CYAN2, hand=NAVY2):
    return (f'<g filter="url(#sh2)">' + circ(cx, cy, r, rim) + circ(cx, cy, r * 0.82, face) +
            "".join(circ(cx + r * 0.66 * math.cos(math.radians(a)), cy + r * 0.66 * math.sin(math.radians(a)), r * 0.04, GREY)
                    for a in range(0, 360, 30)) +
            line(cx, cy, cx, cy - r * 0.5, hand, r * 0.08) + line(cx, cy, cx + r * 0.36, cy + r * 0.12, MID, r * 0.08) +
            circ(cx, cy, r * 0.08, hand) + "</g>")


def scanner(cx, cy, s, body=NAVY2, beam=CORAL, ang=0):
    inner = (f'<path d="M{-0.1*s:.1f} {-0.05*s:.1f} L{0.95*s:.1f} {-0.5*s:.1f} L{1.0*s:.1f} {0.05*s:.1f} Z" fill="{beam}" fill-opacity="0.28"/>' +
             rr(-0.5 * s, -0.18 * s, 0.72 * s, 0.32 * s, 0.1 * s, body) +
             rr(0.1 * s, -0.16 * s, 0.14 * s, 0.28 * s, 0.05 * s, CYAN) +
             path(f"M{-0.42*s:.1f} {0.08*s:.1f} L{-0.3*s:.1f} {0.6*s:.1f} H{-0.08*s:.1f} L{-0.12*s:.1f} {0.08*s:.1f} Z", fill=body) +
             bar(-0.4 * s, -0.08 * s, 0.32 * s, 0.07 * s, SIDEDOT))
    return f'<g filter="url(#sh2)" transform="translate({cx} {cy}) rotate({ang})">{inner}</g>'


def robot(cx, cy, s, head=WHITE, face=NAVY2, eye=CYAN):
    return (f'<g filter="url(#sh2)">' +
            line(cx, cy - 0.5 * s, cx, cy - 0.34 * s, head, s * 0.05) + circ(cx, cy - 0.54 * s, s * 0.07, eye) +
            rr(cx - 0.56 * s, cy - 0.08 * s, 0.12 * s, 0.26 * s, 0.05 * s, head) +
            rr(cx + 0.44 * s, cy - 0.08 * s, 0.12 * s, 0.26 * s, 0.05 * s, head) +
            rr(cx - 0.46 * s, cy - 0.36 * s, 0.92 * s, 0.76 * s, 0.22 * s, head) +
            rr(cx - 0.34 * s, cy - 0.22 * s, 0.68 * s, 0.4 * s, 0.16 * s, face) +
            circ(cx - 0.15 * s, cy - 0.04 * s, 0.07 * s, eye) + circ(cx + 0.15 * s, cy - 0.04 * s, 0.07 * s, eye) +
            "</g>")


def truck(cx, cy, s, body=MID, cab=BLUE2, wheel=NAVY2):
    x = cx - s / 2
    return (rr(x, cy - 0.32 * s, 0.62 * s, 0.44 * s, 0.05 * s, body) +
            path(f"M{x+0.64*s:.1f} {cy-0.18*s:.1f} H{x+0.84*s:.1f} L{x+s:.1f} {cy-0.02*s:.1f} V{cy+0.12*s:.1f} H{x+0.64*s:.1f} Z", fill=cab) +
            circ(x + 0.2 * s, cy + 0.16 * s, 0.1 * s, wheel) + circ(x + 0.8 * s, cy + 0.16 * s, 0.1 * s, wheel) +
            circ(x + 0.2 * s, cy + 0.16 * s, 0.04 * s, WHITE) + circ(x + 0.8 * s, cy + 0.16 * s, 0.04 * s, WHITE))


def paper_plane(cx, cy, s, c1=WHITE, c2=CYAN2):
    return (f'<g filter="url(#sh2)">' +
            path(f"M{cx-0.5*s:.1f} {cy+0.02*s:.1f} L{cx+0.5*s:.1f} {cy-0.4*s:.1f} L{cx+0.12*s:.1f} {cy+0.42*s:.1f} L{cx-0.04*s:.1f} {cy+0.12*s:.1f} Z", fill=c1) +
            path(f"M{cx-0.04*s:.1f} {cy+0.12*s:.1f} L{cx+0.5*s:.1f} {cy-0.4*s:.1f} L{cx-0.02*s:.1f} {cy+0.38*s:.1f} Z", fill=c2) +
            "</g>")


def lightning(cx, cy, s, fill=CYAN, stroke=WHITE):
    d = (f"M{cx+0.1*s:.1f} {cy-0.5*s:.1f} L{cx-0.32*s:.1f} {cy+0.06*s:.1f} H{cx-0.02*s:.1f} L{cx-0.12*s:.1f} {cy+0.5*s:.1f} "
         f"L{cx+0.32*s:.1f} {cy-0.08*s:.1f} H{cx+0.02*s:.1f} Z")
    return f'<g filter="url(#sh2)">' + path(d, fill=fill, stroke=stroke, sw=s * 0.05) + "</g>"


def cylinder(cx, cy, w, h, fill=MID, top=CYAN2, ring=WHITE, bands=2):
    rx, ry = w / 2, w * 0.16
    out = rr(cx - rx, cy - h / 2, w, h, 0, fill) + f'<ellipse cx="{cx}" cy="{cy+h/2}" rx="{rx}" ry="{ry}" fill="{fill}"/>'
    for i in range(1, bands + 1):
        yy = cy - h / 2 + h * i / (bands + 1)
        out += path(f"M{cx-rx:.1f} {yy:.1f} Q{cx:.1f} {yy+2*ry:.1f} {cx+rx:.1f} {yy:.1f}", stroke=ring, sw=4, extra='stroke-opacity="0.6"')
    out += f'<ellipse cx="{cx}" cy="{cy-h/2}" rx="{rx}" ry="{ry}" fill="{top}"/>'
    return out


def receipt(x, y, w, h, fill=WHITE):
    n = 8
    step = w / n
    zz = " ".join(f"L{x+w-(i+0.5)*step:.1f} {y+h-14:.1f} L{x+w-(i+1)*step:.1f} {y+h:.1f}" for i in range(n))
    d = f"M{x} {y+12} Q{x} {y} {x+12} {y} H{x+w-12} Q{x+w} {y} {x+w} {y+12} V{y+h} {zz} Z"
    out = path(d, fill=fill)
    for i, ww in enumerate((0.5, 0.7, 0.6, 0.7)):
        out += bar(x + w * 0.14, y + 40 + i * 36, w * 0.72 * ww, 14, GREY if i else MID)
    out += bar(x + w * 0.14, y + h - 70, w * 0.72, 18, BLUE2)
    return f'<g filter="url(#sh2)">{out}</g>'


def map_pin(cx, cy, s, fill=CYAN2, dot=WHITE):
    """cy is the pin tip."""
    r = s * 0.36
    top = cy - s
    ccy = top + r
    d = (f"M{cx:.1f} {cy:.1f} C{cx-r*0.4:.1f} {cy-s*0.28:.1f} {cx-r:.1f} {ccy+r*0.6:.1f} {cx-r:.1f} {ccy:.1f} "
         f"A{r:.1f} {r:.1f} 0 0 1 {cx+r:.1f} {ccy:.1f} C{cx+r:.1f} {ccy+r*0.6:.1f} {cx+r*0.4:.1f} {cy-s*0.28:.1f} {cx:.1f} {cy:.1f} Z")
    return f'<g filter="url(#sh2)">' + path(d, fill=fill) + circ(cx, ccy, r * 0.42, dot) + "</g>"


def lock(cx, cy, s, body=AMBER, shackle=WHITE, hole=NAVY2):
    return (path(f"M{cx-0.24*s:.1f} {cy-0.05*s:.1f} V{cy-0.25*s:.1f} A{0.24*s:.1f} {0.24*s:.1f} 0 0 1 {cx+0.24*s:.1f} {cy-0.25*s:.1f} V{cy-0.05*s:.1f}",
                 stroke=shackle, sw=s * 0.1) +
            rr(cx - 0.38 * s, cy - 0.08 * s, 0.76 * s, 0.58 * s, 0.1 * s, body) +
            circ(cx, cy + 0.14 * s, 0.07 * s, hole) + rr(cx - 0.03 * s, cy + 0.16 * s, 0.06 * s, 0.16 * s, 0.03 * s, hole))


def shield(cx, cy, s, fill=MID, inner=None, mark="check"):
    d = (f"M{cx:.1f} {cy-0.5*s:.1f} L{cx+0.42*s:.1f} {cy-0.34*s:.1f} V{cy-0.02*s:.1f} "
         f"Q{cx+0.42*s:.1f} {cy+0.34*s:.1f} {cx:.1f} {cy+0.52*s:.1f} Q{cx-0.42*s:.1f} {cy+0.34*s:.1f} {cx-0.42*s:.1f} {cy-0.02*s:.1f} "
         f"V{cy-0.34*s:.1f} Z")
    out = path(d, fill=fill)
    s2 = 0.8
    d2 = (f"M{cx:.1f} {cy-0.5*s*s2:.1f} L{cx+0.42*s*s2:.1f} {cy-0.34*s*s2:.1f} V{cy-0.02*s*s2:.1f} "
          f"Q{cx+0.42*s*s2:.1f} {cy+0.34*s*s2:.1f} {cx:.1f} {cy+0.52*s*s2:.1f} Z")
    out += path(d2, fill=WHITE, extra='fill-opacity="0.14"')
    if mark == "check":
        out += check(cx, cy + 0.02 * s, s * 0.46, WHITE)
    elif mark == "lock":
        out += lock(cx, cy + 0.04 * s, s * 0.42, body=WHITE, shackle=WHITE, hole=fill)
    return f'<g filter="url(#sh2)">{out}</g>'


def coffee(cx, cy, s, cup=WHITE, sleeve=MID, steam=WHITE):
    out = (path(f"M{cx-0.34*s:.1f} {cy-0.2*s:.1f} H{cx+0.34*s:.1f} L{cx+0.27*s:.1f} {cy+0.42*s:.1f} Q{cx+0.26*s:.1f} {cy+0.5*s:.1f} {cx+0.18*s:.1f} {cy+0.5*s:.1f} "
                f"H{cx-0.18*s:.1f} Q{cx-0.26*s:.1f} {cy+0.5*s:.1f} {cx-0.27*s:.1f} {cy+0.42*s:.1f} Z", fill=cup) +
           path(f"M{cx+0.32*s:.1f} {cy-0.06*s:.1f} Q{cx+0.6*s:.1f} {cy-0.06*s:.1f} {cx+0.52*s:.1f} {cy+0.14*s:.1f} Q{cx+0.46*s:.1f} {cy+0.28*s:.1f} {cx+0.28*s:.1f} {cy+0.26*s:.1f}",
                stroke=cup, sw=s * 0.07) +
           path(f"M{cx-0.31*s:.1f} {cy+0.02*s:.1f} H{cx+0.31*s:.1f} L{cx+0.29*s:.1f} {cy+0.2*s:.1f} H{cx-0.29*s:.1f} Z", fill=sleeve) +
           rr(cx - 0.4 * s, cy - 0.3 * s, 0.8 * s, 0.12 * s, 0.05 * s, "#DCE6F2"))
    for i, dx in enumerate((-0.14, 0.02, 0.18)):
        x0 = cx + dx * s
        out += path(f"M{x0:.1f} {cy-0.4*s:.1f} q{-0.06*s:.1f} {-0.1*s:.1f} 0 {-0.2*s:.1f} q{0.06*s:.1f} {-0.1*s:.1f} 0 {-0.2*s:.1f}",
                    stroke=steam, sw=s * 0.035, extra='stroke-opacity="0.6"')
    return f'<g filter="url(#sh2)">{out}</g>'


def sparkle(cx, cy, s, fill=CYAN):
    q = s * 0.12
    d = (f"M{cx:.1f} {cy-s/2:.1f} Q{cx+q:.1f} {cy-q:.1f} {cx+s/2:.1f} {cy:.1f} Q{cx+q:.1f} {cy+q:.1f} {cx:.1f} {cy+s/2:.1f} "
         f"Q{cx-q:.1f} {cy+q:.1f} {cx-s/2:.1f} {cy:.1f} Q{cx-q:.1f} {cy-q:.1f} {cx:.1f} {cy-s/2:.1f} Z")
    return path(d, fill=fill)


def qr(x, y, s, n=11, fill=NAVY2, seed=7):
    import random
    rnd = random.Random(seed)
    c = s / n
    out = rr(x - c * 0.6, y - c * 0.6, s + c * 1.2, s + c * 1.2, c, WHITE)
    finder = {(0, 0), (0, n - 3), (n - 3, 0)}

    def in_finder(i, j):
        return any(fi <= i < fi + 3 and fj <= j < fj + 3 for fi, fj in finder)
    for i in range(n):
        for j in range(n):
            if in_finder(i, j):
                continue
            if rnd.random() < 0.48:
                out += rr(x + j * c + 1, y + i * c + 1, c - 2, c - 2, c * 0.2, fill)
    for fi, fj in finder:
        out += rr(x + fj * c, y + fi * c, 3 * c, 3 * c, c * 0.5, fill)
        out += rr(x + fj * c + c * 0.5, y + fi * c + c * 0.5, 2 * c, 2 * c, c * 0.35, WHITE)
        out += rr(x + fj * c + c * 0.9, y + fi * c + c * 0.9, 1.2 * c, 1.2 * c, c * 0.25, MID)
    return out


def cursor(x, y, s, fill=WHITE, stroke=NAVY2):
    d = (f"M{x:.1f} {y:.1f} L{x:.1f} {y+s:.1f} L{x+0.28*s:.1f} {y+0.74*s:.1f} L{x+0.46*s:.1f} {y+1.08*s:.1f} "
         f"L{x+0.6*s:.1f} {y+1.0*s:.1f} L{x+0.42*s:.1f} {y+0.68*s:.1f} L{x+0.78*s:.1f} {y+0.66*s:.1f} Z")
    return f'<g filter="url(#sh2)">' + path(d, fill=fill, stroke=stroke, sw=s * 0.06) + "</g>"


def target(cx, cy, r):
    out = ""
    for i, c in enumerate((WHITE, MID, WHITE, CYAN2, WHITE)):
        out += circ(cx, cy, r * (1 - i * 0.19), c)
    out += circ(cx, cy, r * 0.12, BLUE2)
    return f'<g filter="url(#sh2)">{out}</g>'


def dart(x1, y1, x2, y2, shaft=NAVY2, fl=CYAN):
    a = math.atan2(y2 - y1, x2 - x1)
    out = line(x1, y1, x2, y2, shaft, 9)
    for side in (1, -1):
        px = x1 + 40 * math.cos(a)
        py = y1 + 40 * math.sin(a)
        out += path(f"M{x1:.1f} {y1:.1f} L{px:.1f} {py:.1f} L{x1 - 22*math.cos(a+side*1.0):.1f} {y1 - 22*math.sin(a+side*1.0):.1f} Z",
                    fill=fl)
    return out


def bag(cx, cy, s, fill=CYAN2, handle=NAVY2, band=MID):
    x, y = cx - s / 2, cy - s * 0.35
    return (f'<g filter="url(#sh2)">' +
            path(f"M{cx-0.2*s:.1f} {y+0.05*s:.1f} V{y-0.08*s:.1f} A{0.2*s:.1f} {0.2*s:.1f} 0 0 1 {cx+0.2*s:.1f} {y-0.08*s:.1f} V{y+0.05*s:.1f}",
                 stroke=handle, sw=s * 0.07) +
            rr(x, y, s, s * 0.85, s * 0.1, fill) + rr(x, y, s, s * 0.14, s * 0.06, band) +
            circ(cx - 0.2 * s, y + 0.07 * s, s * 0.04, handle) + circ(cx + 0.2 * s, y + 0.07 * s, s * 0.04, handle) +
            "</g>")


def refresh(cx, cy, r, color=CYAN, sw=None):
    sw = sw or r * 0.18
    out = ""
    for start in (200, 20):
        a0, a1 = math.radians(start), math.radians(start + 130)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        out += path(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}", stroke=color, sw=sw)
        out += arrowhead(x1 + 6 * math.cos(a1 + math.pi / 2), y1 + 6 * math.sin(a1 + math.pi / 2), a1 + math.pi / 2, color, r * 0.4)
    return out


def pencil(cx, cy, s, ang=-40):
    inner = (rr(-0.08 * s, -0.5 * s, 0.16 * s, 0.12 * s, 0.03 * s, CORAL) +
             rr(-0.08 * s, -0.4 * s, 0.16 * s, 0.06 * s, 0, GREY) +
             rr(-0.08 * s, -0.34 * s, 0.16 * s, 0.7 * s, 0, AMBER) +
             rr(-0.08 * s, -0.34 * s, 0.05 * s, 0.7 * s, 0, "#E08E10") +
             path(f"M{-0.08*s:.1f} {0.36*s:.1f} L{0.08*s:.1f} {0.36*s:.1f} L0 {0.55*s:.1f} Z", fill="#F3D9B1") +
             path(f"M{-0.03*s:.1f} {0.47*s:.1f} L{0.03*s:.1f} {0.47*s:.1f} L0 {0.55*s:.1f} Z", fill=NAVY2))
    return f'<g filter="url(#sh2)" transform="translate({cx} {cy}) rotate({ang})">{inner}</g>'


def plug(cx, cy, s, fill=WHITE, ang=0):
    inner = (rr(-0.3 * s, -0.25 * s, 0.42 * s, 0.5 * s, 0.1 * s, fill) +
             rr(0.1 * s, -0.17 * s, 0.24 * s, 0.08 * s, 0.03 * s, GREY) + rr(0.1 * s, 0.09 * s, 0.24 * s, 0.08 * s, 0.03 * s, GREY) +
             rr(-0.42 * s, -0.1 * s, 0.14 * s, 0.2 * s, 0.04 * s, fill))
    return f'<g transform="translate({cx} {cy}) rotate({ang})">{inner}</g>'


def socket(cx, cy, s, fill=WHITE, ang=0):
    inner = (rr(-0.12 * s, -0.25 * s, 0.42 * s, 0.5 * s, 0.1 * s, fill) +
             rr(-0.08 * s, -0.17 * s, 0.14 * s, 0.08 * s, 0.03 * s, NAVY2) + rr(-0.08 * s, 0.09 * s, 0.14 * s, 0.08 * s, 0.03 * s, NAVY2) +
             rr(0.28 * s, -0.1 * s, 0.14 * s, 0.2 * s, 0.04 * s, fill))
    return f'<g transform="translate({cx} {cy}) rotate({ang})">{inner}</g>'


def sun(cx, cy, r, fill="#FFC861"):
    out = ""
    for i in range(8):
        a = math.radians(i * 45)
        out += line(cx + r * 1.3 * math.cos(a), cy + r * 1.3 * math.sin(a), cx + r * 1.65 * math.cos(a), cy + r * 1.65 * math.sin(a), fill, r * 0.22)
    return out + circ(cx, cy, r, fill)


def donut(cx, cy, r, frac, c1=CYAN2, c2=PALE, sw=None, start=-90):
    sw = sw or r * 0.36
    circum = 2 * math.pi * r
    return (circ(cx, cy, r, "none", f'stroke="{c2}" stroke-width="{sw}"') +
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c1}" stroke-width="{sw}" '
            f'stroke-dasharray="{circum*frac:.1f} {circum:.1f}" stroke-linecap="round" transform="rotate({start} {cx} {cy})"/>')


def checkbox(x, y, s, checked=True, fill=MID):
    if checked:
        return rr(x, y, s, s, s * 0.24, fill) + check(x + s / 2, y + s / 2, s * 0.7, WHITE)
    return rr(x + 2, y + 2, s - 4, s - 4, s * 0.22, "none", f'stroke="{GREY}" stroke-width="4"')
