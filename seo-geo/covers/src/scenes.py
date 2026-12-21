"""One scene per article slug. Each returns the SVG body (background added by svg_doc).

Design rule: one clear idea per cover, 2-4 big shapes, readable as a thumbnail.
"""
import math
from motifs import *  # noqa: F401,F403

SCENES = {}


def scene(slug):
    def deco(fn):
        SCENES[slug] = fn
        return fn
    return deco


def icon_disc(cx, cy, r, fill, icon, shadow="sh2"):
    """Big round icon badge: white disc with coloured inner circle + icon."""
    return (f'<g filter="url(#{shadow})">' + circ(cx, cy, r, WHITE) + "</g>" +
            circ(cx, cy, r * 0.74, fill) + icon(cx, cy, r * 0.8))


def row(x, y, w, h, lead=None, hl=False, bar_w=0.55, fill=None):
    out = rr(x, y, w, h, h * 0.28, fill or (TINT if hl else LIGHT), f'stroke="{CYAN2}" stroke-width="4"' if hl else "")
    lx = x + h * 0.5
    if lead:
        out += lead(lx, y + h / 2)
        lx += h * 0.5 + 20
    out += bar(lx, y + h / 2 - 11, (w - (lx - x) - 40) * bar_w, 22, BLUE2 if hl else GREY)
    return out


# 1 -------------------------------------------------------------------------
@scene("what-is-erp-simple-explanation")
def s1():
    cx, cy = 800, 430
    mods = [(360, 300, icon_cart, MID),
            (1240, 300, lambda x, y, s: icon_boxes(x, y + s * 0.22, s * 0.9, WHITE, CYAN), BLUE2),
            (800, 820, lambda x, y, s: icon_ledger(x, y, s * 0.85, WHITE, CYAN), MID)]
    out = ""
    for mx, my, _, _ in mods:
        out += line(cx, cy, mx, my, CYAN, 6, 'stroke-dasharray="2 18" stroke-opacity="0.85"')
    for mx, my, ic, f in mods:
        out += icon_disc(mx, my, 120, f, ic)
    out += card(cx - 170, cy - 170, 340, 340, 64, WHITE)
    out += rr(cx - 120, cy - 120, 240, 240, 46, D.lin(CYAN2, BLUE, 0, 0, 1, 1))
    for i in range(2):
        for j in range(2):
            out += rr(cx - 76 + j * 82, cy - 76 + i * 82, 70, 70, 18, WHITE if (i + j) % 2 == 0 else CYAN)
    return out


# 2 -------------------------------------------------------------------------
@scene("connect-store-inventory-whatsapp-in-one-system")
def s2():
    out = ""
    srcs = [(250, lambda x, y, s: storefront(x, y + 4, s * 0.95), MID),
            (500, lambda x, y, s: icon_boxes(x, y + s * 0.22, s * 0.85, WHITE, CYAN), BLUE2),
            (750, lambda x, y, s: icon_chat(x, y + 4, s * 0.85, WHITE, CYAN2), CYAN2)]
    for y, _, _ in srcs:
        out += connector(380, y, 840, 500, CYAN, ends=False)
    for y, ic, f in srcs:
        out += icon_disc(290, y, 100, f, ic)
    x, y, w, h = 840, 230, 560, 540
    out += card(x, y, w, h, 40)
    out += top_round(x, y, w, 90, 40, BLUE)
    out += bar(x + 50, y + 34, 180, 22, WHITE, 'fill-opacity="0.85"')
    icons = [lambda cx, cy: storefront(cx, cy + 3, 46), lambda cx, cy: icon_boxes(cx, cy + 10, 40, WHITE, CYAN),
             lambda cx, cy: icon_chat(cx, cy + 3, 40, WHITE, CYAN2)]
    for i, ic in enumerate(icons):
        ry = y + 130 + i * 128
        out += rr(x + 40, ry, w - 80, 104, 26, LIGHT)
        out += circ(x + 100, ry + 52, 36, [MID, BLUE2, CYAN2][i]) + ic(x + 100, ry + 52)
        out += bar(x + 160, ry + 41, 200, 22, GREY) + check_badge(x + w - 96, ry + 52, 26, CYAN2)
    return out


# 3 -------------------------------------------------------------------------
@scene("difference-between-erp-and-crm")
def s3():
    out = ""
    y, w, h = 210, 470, 580
    for x, head, big in ((250, BLUE, "ops"), (880, CYAN2, "crm")):
        out += card(x, y, w, h, 40)
        out += top_round(x, y, w, 100, 40, head) + bar(x + 50, y + 38, 160, 24, WHITE, 'fill-opacity="0.85"')
        cx = x + w / 2
        if big == "ops":
            out += gear(cx - 60, y + 280, 92, 9, MID, WHITE) + gear(cx + 90, y + 220, 56, 8, CYAN2, WHITE, rot=12)
            out += box(cx, y + 470, 170, BLUE2, CYAN, "#063F70")
        else:
            out += avatar(cx, y + 250, 100, CYAN2)
            out += avatar(cx - 120, y + 460, 52, MID) + avatar(cx, y + 460, 52, BLUE2) + avatar(cx + 120, y + 460, 52, MID)
    out += g(circ(800, 500, 74, NAVY2) + circ(800, 500, 74, "none", f'stroke="{CYAN}" stroke-width="5"') +
             line(768, 500, 790, 500, CYAN, 8) + arrowhead(760, 500, math.pi, CYAN, 26) +
             line(810, 500, 832, 500, WHITE, 8) + arrowhead(840, 500, 0, WHITE, 26), extra='filter="url(#sh2)"')
    return out


# 4 -------------------------------------------------------------------------
@scene("whatsapp-customers-getting-lost-follow-up")
def s4():
    out = ""
    bubbles = [(170, 230, 1.0), (240, 450, 0.7), (150, 670, 0.4)]
    for i, (bx, by, op) in enumerate(bubbles):
        out += connector(bx + 290, by + 55, 740, 330 + i * 160, CYAN, ends=False, opacity=op * 0.8)
        out += g(chat_bubble(bx, by, 290, 110, WHITE, "left", 2, GREY, 30, shadow="sh2"), extra=f'opacity="{op}"')
    x, y, w, h = 740, 200, 600, 600
    out += card(x, y, w, h, 40)
    flags = [MID, AMBER, CYAN2]
    for i in range(3):
        ry = y + 70 + i * 160
        hl = i == 1
        out += rr(x + 40, ry, w - 80, 130, 30, TINT if hl else LIGHT, f'stroke="{CYAN2}" stroke-width="4"' if hl else "")
        out += avatar(x + 120, ry + 65, 44, [MID, BLUE2, CYAN2][i])
        out += bar(x + 190, ry + 54, 190, 22, BLUE2 if hl else GREY)
        out += icon_flag(x + w - 120, ry + 65, 70, flags[i])
    out += g(circ(x + w - 10, y + 10, 80, CYAN2) + icon_bell(x + w - 10, y + 16, 84, WHITE) +
             circ(x + w + 40, y - 44, 20, CORAL), extra='filter="url(#sh2)"')
    return out


# 5 -------------------------------------------------------------------------
@scene("crm-for-small-service-company")
def s5():
    x, y, w, h = 260, 200, 1080, 600
    out = card(x, y, w, h, 40)
    colw = (w - 80 - 60) / 3
    heads = [GREY, CYAN2, MID]
    counts = [2, 2, 1]
    for c in range(3):
        cx = x + 40 + c * (colw + 30)
        out += rr(cx, y + 40, colw, h - 80, 28, LIGHT)
        out += rr(cx + 30, y + 72, colw - 60, 14, 7, heads[c])
        for k in range(counts[c]):
            ky = y + 120 + k * 190
            hl = (c == 1 and k == 0)
            out += card(cx + 22, ky, colw - 44, 160, 24, WHITE, "sh3", f'stroke="{CYAN2}" stroke-width="5"' if hl else "")
            out += avatar(cx + 82, ky + 80, 40, [MID, CYAN2, BLUE2][(c + k) % 3])
            out += bar(cx + 140, ky + 69, colw - 210, 22, BLUE2 if hl else GREY)
    out += g(circ(x + w - 20, y + h - 20, 110, CYAN2) + wrench(x + w - 20, y + h - 20, 150, WHITE, -45),
             extra='filter="url(#sh2)"')
    return out


# 6 -------------------------------------------------------------------------
@scene("7-signs-your-store-outgrew-spreadsheets")
def s6():
    x, y, w, h = 330, 180, 900, 640
    out = card(x, y, w, h, 36)
    gx, gy = x + 50, y + 50
    cols, rows = 6, 7
    cw, ch = (w - 100) / cols, (h - 100) / rows
    warn = {(1, 3): CORAL_T, (2, 1): AMBER_T, (3, 4): CORAL_T, (4, 2): AMBER_T, (5, 5): CORAL_T, (5, 0): AMBER_T, (6, 3): AMBER_T}
    for r in range(rows):
        for c in range(cols):
            cxx, cyy = gx + c * cw, gy + r * ch
            f = warn.get((r, c))
            if r == 0:
                out += rr(cxx + 5, cyy + 5, cw - 10, ch - 10, 10, "#BFE0F0")
            elif f:
                out += rr(cxx + 5, cyy + 5, cw - 10, ch - 10, 10, f, f'stroke="{CORAL if f == CORAL_T else AMBER}" stroke-width="4"')
            else:
                out += rr(cxx + 5, cyy + 5, cw - 10, ch - 10, 10, LIGHT)
    out += g(warning(x + w - 10, y + 30, 230, AMBER), extra='filter="url(#sh2)"')
    return out


# 7 -------------------------------------------------------------------------
@scene("student-attendance-and-fee-collection-without-paper")
def s7():
    x, y, w, h = 330, 200, 940, 600
    out = card(x, y, w, h, 40)
    pattern = ["11111", "11011", "10111", "11110"]
    for i in range(4):
        ry = y + 60 + i * 130
        out += rr(x + 40, ry, w - 80, 110, 28, LIGHT if i % 2 == 0 else WHITE)
        out += avatar(x + 110, ry + 55, 38, [MID, CYAN2, BLUE2, MID][i])
        for d in range(5):
            cx = x + 280 + d * 120
            out += check_badge(cx, ry + 55, 34, MID) if pattern[i][d] == "1" else cross_badge(cx, ry + 55, 34, CORAL)
    out += g(grad_cap(x + 30, y + 10, 260), extra='filter="url(#sh2)"')
    out += coin_stack(x + w + 10, y + h + 10, 4, 74, 24, 26)
    return out


# 8 -------------------------------------------------------------------------
@scene("unify-online-and-branch-sales")
def s8():
    out = ""
    out += icon_disc(300, 300, 130, MID, lambda x, y, s: storefront(x, y + 6, s * 0.95))
    out += phone(225, 520, 160, 300, LIGHT, shadow="sh2")
    out += rr(255, 580, 100, 80, 16, CYAN2) + pill(255, 740, 100, 34, MID)
    out += connector(430, 300, 700, 460, CYAN2, ends=False)
    out += connector(385, 670, 700, 540, CYAN, ends=False)
    x, y, w, h = 700, 210, 720, 580
    out += card(x, y, w, h, 40)
    base = y + h - 70
    vals = [(80, 60), (110, 80), (130, 110), (160, 140), (190, 180)]
    for i, (a, b) in enumerate(vals):
        bx = x + 80 + i * 124
        out += rr(bx, base - a - b, 76, a + b, 16, CYAN2) + rr(bx, base - a, 76, a, 0, MID) + rr(bx, base - 16, 76, 16, 0, MID)
    out += circ(x + 80, y + 70, 14, CYAN2) + bar(x + 106, y + 61, 90, 18, GREY) + circ(x + 260, y + 70, 14, MID) + bar(x + 286, y + 61, 90, 18, GREY)
    return out


# 9 -------------------------------------------------------------------------
@scene("academy-schedule-and-classes-management")
def s9():
    x, y, w, h = 320, 190, 960, 620
    out = calendar(x, y, w, h, BLUE)
    cols, rows = 5, 4
    gx, gy = x + 50, y + 150
    cw, ch = (w - 100) / cols, (h - 190) / rows
    for r in range(rows):
        for c in range(cols):
            out += rr(gx + c * cw + 6, gy + r * ch + 6, cw - 12, ch - 12, 16, LIGHT)
    blocks = [(0, 0, 2, MID), (1, 1, 1, CYAN2), (2, 0, 1, BLUE2), (2, 2, 2, CYAN2), (3, 1, 2, MID), (4, 0, 1, CYAN2), (4, 2, 1, BLUE2), (0, 3, 1, CYAN2)]
    for c, r, span, col in blocks:
        out += rr(gx + c * cw + 6, gy + r * ch + 6, cw - 12, ch * span - 12, 16, col)
    out += clock(x + w - 10, y + h - 20, 110)
    return out


# 10 ------------------------------------------------------------------------
@scene("monthly-stocktake-takes-days-how-to-make-it-easier")
def s10():
    x, y, w, h = 360, 170, 860, 660
    out = card(x, y, w, h, 40)
    shelves = [y + 300, y + 580]
    for sy in shelves:
        out += rr(x + 40, sy, w - 80, 20, 10, GREY)
    layout = [[(170, MID), (150, BLUE2), (190, CYAN2)], [(190, CYAN2), (160, MID), (170, BLUE2)]]
    shades = {MID: "#1A7FAD", BLUE2: "#063F70", CYAN2: "#38AFD6"}
    for si, rowb in enumerate(layout):
        bx = x + 90
        for i, (bw, col) in enumerate(rowb):
            hh = bw * 0.82
            out += box(bx + bw / 2, shelves[si] - hh / 2, bw, col, WHITE if col != CYAN2 else BLUE2, shades[col])
            if si == 0:
                out += check_badge(bx + bw - 6, shelves[si] - hh - 4, 26, CYAN2)
            bx += bw + 50
    # handheld scanner aimed at the last box
    out += path("M1150 548 L1060 615 L1060 745 L1150 578 Z", fill=CORAL, extra='fill-opacity="0.28"')
    out += line(1150, 563, 1060, 680, CORAL, 4, 'stroke-opacity="0.8"')
    sc = (rr(1140, 520, 210, 86, 30, NAVY2) + rr(1134, 532, 30, 62, 12, CYAN) +
          g(rr(0, 0, 74, 190, 26, NAVY2), "translate(1262 560) rotate(-14)") + bar(1190, 548, 110, 14, SIDEDOT))
    out += g(sc, extra='filter="url(#sh2)"')
    return out


# 11 ------------------------------------------------------------------------
@scene("whatsapp-order-status-bot-what-it-does-and-its-limits")
def s11():
    x, y, w, h = 600, 100, 400, 800
    out = phone(x, y, w, h, LIGHT)
    out += top_round(x + 16, y + 16, w - 32, 110, 40, BLUE)
    out += circ(x + 74, y + 80, 24, CYAN2) + bar(x + 112, y + 70, 140, 18, WHITE, 'fill-opacity="0.85"')
    bx, by, bw, bh = x + 44, y + 170, w - 88, 520
    out += rr(bx, by, bw, bh, 30, WHITE) + f'<path d="M{bx+18} {by+bh-2} L{bx-6} {by+bh+22} L{bx+50} {by+bh-2} Z" fill="{WHITE}"/>'
    steps = [(lambda cx, cy: package(cx, cy, 60), MID, True), (lambda cx, cy: truck(cx, cy + 2, 70, WHITE, CYAN, NAVY2), MID, True),
             (None, GREY, False)]
    for i, (ic, col, done) in enumerate(steps):
        cy = by + 100 + i * 160
        if i < 2:
            out += line(bx + 86, cy + 50, bx + 86, cy + 110, MID if i == 0 else GREY, 8, 'stroke-dasharray="2 14"' if i == 1 else "")
        out += circ(bx + 86, cy, 50, col if done else PALE)
        out += ic(bx + 86, cy) if done else check(bx + 86, cy, 44, GREY, 8)
        out += bar(bx + 160, cy - 11, 120, 22, BLUE2 if i == 1 else GREY)
    out += robot(x + w + 130, y + 260, 220)
    return out


# 12 ------------------------------------------------------------------------
@scene("order-tracking-and-returns-management-for-online-stores")
def s12():
    x, y, w, h = 280, 230, 1040, 540
    out = card(x, y, w, h, 40)
    ny = y + 200
    nodes = [x + 170, x + 520, x + 870]
    out += line(nodes[0], ny, nodes[1], ny, MID, 10) + line(nodes[1], ny, nodes[2], ny, GREY, 10, 'stroke-dasharray="4 20"')
    out += circ(nodes[0], ny, 74, MID) + package(nodes[0], ny, 84)
    out += circ(nodes[1], ny, 74, MID) + truck(nodes[1], ny + 4, 90, WHITE, CYAN, NAVY2)
    out += circ(nodes[2], ny, 74, PALE) + check(nodes[2], ny, 64, GREY, 11)
    # return loop
    out += path(f"M{nodes[2]} {ny+90} C{nodes[2]} {ny+250} {nodes[0]+40} {ny+250} {nodes[0]} {ny+100}", stroke=CYAN2, sw=12)
    out += arrowhead(nodes[0], ny + 92, -math.pi / 2 - 0.25, CYAN2, 36)
    out += g(circ((nodes[0] + nodes[2]) / 2, ny + 220, 52, CYAN2) + refresh((nodes[0] + nodes[2]) / 2, ny + 220, 26, WHITE, 8), extra='filter="url(#sh3)"')
    return out


# 13 ------------------------------------------------------------------------
@scene("quotations-sales-follow-up-in-one-system")
def s13():
    x, y, w, h = 480, 140, 600, 740
    out = card(x, y, w, h, 34)
    out += rr(x + 50, y + 56, 90, 90, 22, BLUE) + bar(x + 170, y + 78, 200, 24, BLUE2)
    for i in range(3):
        ry = y + 200 + i * 80
        out += bar(x + 60, ry, 260 - i * 40, 20, GREY) + bar(x + w - 180, ry, 120, 20, GREY)
    out += rr(x + 260, y + 430, 290, 70, 20, TINT, f'stroke="{CYAN2}" stroke-width="4"') + bar(x + 290, y + 454, 230, 24, BLUE2)
    py = y + 620
    out += line(x + 100, py, x + w - 100, py, PALE, 10) + line(x + 100, py, x + 100 + (w - 200) * 2 / 3, py, MID, 10)
    for i, c in enumerate((MID, MID, CYAN2, PALE)):
        cx = x + 100 + i * (w - 200) / 3
        out += circ(cx, py, 36, c)
        if i < 2:
            out += check(cx, py, 34, WHITE, 6)
    out += path(f"M{x+w-30} {y+120} C{x+w+60} {y+160} {x+w+60} {y+40} {x+w+120} {y+20}", stroke=WHITE, sw=5,
                extra='stroke-dasharray="2 16" stroke-opacity="0.7"')
    out += paper_plane(x + w + 170, y + 20, 210)
    return out


# 14 ------------------------------------------------------------------------
@scene("what-is-api-and-system-integration-simple-explanation")
def s14():
    out = ""
    for x, accent in ((160, MID), (1000, CYAN2)):
        y, w, h = 280, 440, 440
        out += card(x, y, w, h, 40)
        out += rr(x + 50, y + 50, w - 100, 150, 28, accent)
        out += bar(x + 50, y + 250, w - 140, 24, GREY) + bar(x + 50, y + 300, w - 220, 24, PALE) + bar(x + 50, y + 350, w - 180, 24, PALE)
    out += path("M600 500 C680 500 680 500 740 500", stroke=WHITE, sw=14)
    out += path("M1000 500 C920 500 920 500 860 500", stroke=WHITE, sw=14)
    out += g(plug(770, 500, 150, WHITE) + socket(832, 500, 150, CYAN), extra='filter="url(#sh2)"')
    for i, px in enumerate((690, 800, 910)):
        out += rr(px - 22, 360 - 22, 44, 44, 12, CYAN if i != 1 else WHITE, 'filter="url(#sh3)"')
    return out


# 15 ------------------------------------------------------------------------
@scene("academy-subscription-renewal-and-teacher-accounts")
def s15():
    out = g(refresh(1200, 290, 170, CYAN, 28), extra='opacity="0.95"')
    x, y, w, h = 360, 260, 820, 480
    out += card(x, y, w, h, 40)
    out += rr(x, y, 280, h, 40, D.lin(CYAN2, BLUE, 0, 0, 1, 1)) + rr(x + 240, y, 40, h, 0, D.lin(MID, BLUE, 0, 0, 0, 1))
    out += grad_cap(x + 140, y + 230, 200, WHITE, CYAN, NAVY2)
    cx = x + 340
    out += bar(cx, y + 70, 280, 26, BLUE2)
    out += rr(cx, y + 140, w - 400, 30, 15, LIGHT) + rr(cx, y + 140, (w - 400) * 0.72, 30, 15, CYAN2)
    for i in range(3):
        out += avatar(cx + 70 + i * 140, y + 340, 56, [MID, CYAN2, BLUE2][i])
    return out


# 16 ------------------------------------------------------------------------
@scene("start-with-one-module-instead-of-a-huge-system")
def s16():
    out = ""
    tw, th, gap = 250, 190, 34
    gx = 800 - (3 * tw + 2 * gap) / 2
    gy = 500 - (3 * th + 2 * gap) / 2
    for r in range(3):
        for c in range(3):
            if (r, c) == (1, 1):
                continue
            x, yy = gx + c * (tw + gap), gy + r * (th + gap)
            out += rr(x, yy, tw, th, 28, WHITE, f'fill-opacity="0.04" stroke="{WHITE}" stroke-opacity="0.35" stroke-width="3" stroke-dasharray="12 12"')
    x, y = gx + tw + gap - 30, gy + th + gap - 24
    W2, H2 = tw + 60, th + 48
    out += f'<rect x="{x-16}" y="{y-16}" width="{W2+32}" height="{H2+32}" rx="42" fill="none" stroke="{CYAN}" stroke-width="5" stroke-opacity="0.7"/>'
    out += card(x, y, W2, H2, 34)
    out += rr(x + W2 / 2 - 70, y + 40, 140, 140, 34, MID) + icon_cart(x + W2 / 2, y + 110, 84)
    out += check_badge(x + W2 - 6, y + 6, 38, CYAN2)
    out += cursor(x + W2 - 60, y + H2 - 40, 100)
    return out


# 17 ------------------------------------------------------------------------
@scene("prepare-your-requirements-before-contacting-a-software-company")
def s17():
    x, y, w, h = 490, 140, 620, 740
    out = card(x, y, w, h, 34)
    out += rr(x, y, 80, h, 34, LIGHT) + rr(x + 46, y, 34, h, 0, LIGHT)
    for i in range(8):
        cy = y + 80 + i * 84
        out += circ(x + 40, cy, 13, NAVY2) + rr(x - 16, cy - 7, 58, 14, 7, GREY)
    out += bar(x + 130, y + 70, 280, 30, BLUE2)
    for i, done in enumerate((True, True, True, False, False)):
        ry = y + 180 + i * 108
        out += checkbox(x + 130, ry, 56, done, MID) + bar(x + 214, ry + 17, [300, 240, 270, 220, 260][i], 22, GREY if done else PALE)
    out += pencil(x + w + 50, y + h - 280, 420, 35)
    return out


# 18 ------------------------------------------------------------------------
@scene("automation-for-small-business-how-to-start")
def s18():
    x, y, w, h = 240, 290, 1120, 420
    out = card(x, y, w, h, 40)
    nodes = [x + 210, x + 560, x + 910]
    ny = y + h / 2
    for i in range(2):
        out += arrow(nodes[i] + 110, ny, nodes[i + 1] - 115, ny, MID, 10, 30)
    out += rr(nodes[0] - 90, ny - 90, 180, 180, 40, CYAN2) + icon_bell(nodes[0], ny + 6, 100, WHITE)
    out += rr(nodes[1] - 90, ny - 90, 180, 180, 40, MID) + gear(nodes[1], ny, 66, 8, WHITE, MID)
    out += rr(nodes[2] - 90, ny - 90, 180, 180, 40, BLUE2) + check(nodes[2], ny, 96, WHITE, 16)
    out += lightning(x + 20, y + 10, 230, CYAN, WHITE)
    return out


# 19 ------------------------------------------------------------------------
@scene("move-data-from-spreadsheets-to-new-system")
def s19():
    out = ""
    x, y, w, h = 160, 270, 460, 460
    out += card(x, y, w, h, 36)
    cols, rows = 4, 5
    cw, ch = (w - 80) / cols, (h - 80) / rows
    for r in range(rows):
        for c in range(cols):
            f = "#BFE0F0" if r == 0 else (LIGHT if (r + c) % 3 else PALE)
            out += rr(x + 40 + c * cw + 4, y + 40 + r * ch + 4, cw - 8, ch - 8, 8, f)
    out += g(rr(660, 450, 220, 100, 50, CYAN2) + arrow(700, 500, 845, 500, WHITE, 14, 38), extra='filter="url(#sh2)"')
    x2, y2, w2, h2 = 920, 240, 520, 520
    out += card(x2, y2, w2, h2, 40)
    out += cylinder(x2 + w2 / 2, y2 + h2 / 2 + 10, 260, 270, MID, CYAN2, WHITE, 2)
    out += check_badge(x2 + w2 - 20, y2 + 20, 50, CYAN2)
    return out


# 20 ------------------------------------------------------------------------
@scene("link-expenses-and-accounting-to-sales")
def s20():
    x, y, w, h = 300, 200, 900, 600
    out = card(x, y, w, h, 40)
    base = y + 360
    out += line(x + 60, base, x + w - 60, base, GREY, 4)
    ups = [150, 190, 140, 220, 200, 250]
    downs = [80, 100, 70, 90, 110, 80]
    for i in range(5):
        bx = x + 110 + i * 150
        out += rr(bx, base - ups[i], 50, ups[i] - 6, 14, MID if i % 2 == 0 else CYAN2)
        out += rr(bx, base + 8, 50, downs[i], 14, CORAL, 'fill-opacity="0.85"')
    out += receipt(x + w - 60, y + h - 320, 240, 380)
    return out


# 21 ------------------------------------------------------------------------
@scene("scheduling-visits-and-appointments-for-service-company")
def s21():
    x, y, w, h = 300, 190, 900, 620
    out = calendar(x, y, w, h, MID)
    gx, gy = x + 50, y + 150
    cols, rows = 6, 4
    cw, ch = (w - 100) / cols, (h - 190) / rows
    pins = {(0, 2), (1, 4), (2, 1), (3, 3), (1, 0)}
    for r in range(rows):
        for c in range(cols):
            cx, cy = gx + c * cw + 6, gy + r * ch + 6
            hl = (r, c) == (1, 4)
            out += rr(cx, cy, cw - 12, ch - 12, 16, TINT if hl else LIGHT, f'stroke="{CYAN2}" stroke-width="4"' if hl else "")
            if (r, c) in pins:
                out += circ(cx + (cw - 12) / 2, cy + (ch - 12) / 2, 16, CYAN2 if hl else MID)
    out += map_pin(x + w + 20, y + h - 20, 280, CYAN2)
    return out


# 22 ------------------------------------------------------------------------
@scene("system-permissions-who-sees-what")
def s22():
    x, y, w, h = 320, 200, 900, 600
    out = card(x, y, w, h, 40)
    access = [(3, MID), (2, CYAN2), (1, BLUE2)]
    cols = [x + 470, x + 610, x + 750]
    for i, (n, col) in enumerate(access):
        ry = y + 60 + i * 170
        out += rr(x + 40, ry, w - 80, 140, 32, LIGHT if i != 1 else TINT)
        out += avatar(x + 130, ry + 70, 50, col)
        out += bar(x + 210, ry + 59, 140, 22, GREY)
        for k, cx in enumerate(cols):
            if k < n:
                out += check_badge(cx, ry + 70, 38, MID)
            else:
                out += circ(cx, ry + 70, 38, PALE) + lock(cx, ry + 74, 48, GREY, GREY, PALE)
    out += shield(x + w + 10, y + 70, 260, MID, mark="lock")
    return out


# 23 ------------------------------------------------------------------------
@scene("daily-dashboard-numbers-business-owner-should-see")
def s23():
    x, y, w, h = 330, 200, 940, 600
    out = card(x, y, w, h, 40, LIGHT)
    tw = (w - 80 - 60) / 3
    ty, th = y + 60, h - 120
    # tile 1: progress ring
    tx = x + 40
    out += card(tx, ty, tw, th, 30, D.lin(CYAN2, MID, 0, 0, 1, 1), "sh3")
    out += donut(tx + tw / 2, ty + th / 2 - 20, 90, 0.72, WHITE, "#7CCDE9", 30)
    out += bar(tx + tw / 2 - 70, ty + th - 80, 140, 26, WHITE)
    # tile 2: rising bars
    tx += tw + 30
    out += card(tx, ty, tw, th, 30, WHITE, "sh3")
    for i, v in enumerate((90, 140, 120, 200, 260)):
        out += rr(tx + 40 + i * 46, ty + th - 50 - v, 32, v, 10, CYAN2 if i == 4 else PALE)
    out += arrowhead(tx + tw - 50, ty + 70, -math.pi / 2, MID, 34)
    # tile 3: line
    tx += tw + 30
    out += card(tx, ty, tw, th, 30, WHITE, "sh3")
    pts = [(tx + 40 + i * (tw - 80) / 5, ty + th - 70 - v) for i, v in enumerate((30, 80, 60, 140, 120, 220))]
    out += path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f" V{ty+th-50} H{tx+40} Z", fill=TINT)
    out += path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts), stroke=MID, sw=8)
    out += circ(pts[-1][0], pts[-1][1], 14, WHITE, f'stroke="{MID}" stroke-width="7"')
    out += coffee(x - 10, y + h - 40, 260)
    out += sun(x + w + 10, y + 10, 46, "#FFC861")
    return out


# 24 ------------------------------------------------------------------------
@scene("ai-customer-conversation-summary-inside-crm")
def s24():
    out = ""
    bubbles = [(150, 200, 300, "left", WHITE, GREY, 0.9), (260, 360, 280, "right", CYAN2, WHITE, 0.9),
               (150, 520, 320, "left", WHITE, GREY, 0.9), (260, 680, 260, "right", CYAN2, WHITE, 0.9)]
    for bx, by, bw, side, f, lf, op in bubbles:
        out += path(f"M{bx+bw} {by+50} C{bx+bw+140} {by+50} {700} 500 {840} 500", stroke=CYAN, sw=4, extra='stroke-opacity="0.5"')
        out += chat_bubble(bx, by, bw, 100, f, side, 2, lf, 28, shadow="sh2")
    x2, y2, w2, h2 = 840, 280, 560, 440
    out += card(x2, y2, w2, h2, 40)
    out += avatar(x2 + 100, y2 + 100, 52, MID) + bar(x2 + 180, y2 + 88, 220, 24, BLUE2)
    for i in range(3):
        ry = y2 + 210 + i * 76
        out += check_badge(x2 + 100, ry, 26, CYAN2) + bar(x2 + 150, ry - 11, [280, 220, 250][i], 22, GREY)
    out += sparkle(x2 + w2 - 20, y2 + 10, 100, CYAN) + sparkle(x2 + w2 + 50, y2 + 90, 44, WHITE)
    return out


# 25 ------------------------------------------------------------------------
@scene("ksa-e-invoicing-fatoorah-small-business-guide")
def s25():
    x, y, w, h = 500, 130, 600, 760
    out = card(x, y, w, h, 34)
    out += top_round(x, y, w, 140, 34, D.lin(BLUE, MID, 0, 0, 1, 0))
    out += rr(x + 50, y + 38, 64, 64, 18, WHITE, 'fill-opacity="0.9"') + bar(x + 140, y + 58, 200, 24, WHITE)
    for i in range(3):
        ry = y + 200 + i * 72
        out += bar(x + 60, ry, 250 - i * 40, 20, GREY) + bar(x + w - 180, ry, 120, 20, GREY)
    out += qr(x + 70, y + 470, 220, 11, NAVY2, seed=11)
    out += bar(x + 350, y + 520, 190, 22, GREY) + bar(x + 350, y + 580, 150, 22, PALE) + bar(x + 350, y + 650, 190, 30, BLUE2)
    out += shield(x + w + 30, y + 240, 260, MID, mark="check")
    return out


# 26 ------------------------------------------------------------------------
@scene("how-to-train-your-team-on-a-new-system")
def s26():
    out = ""
    x, y, w, h = 380, 110, 840, 520
    out += rr(x + w / 2 - 14, y + h, 28, 110, 6, "#C3CFE2")
    out += card(x, y, w, h, 36)
    out += rr(x + 50, y + 50, w - 100, h - 100, 26, LIGHT)
    vals = [120, 190, 160, 250, 310]
    for i, v in enumerate(vals):
        out += rr(x + 130 + i * 130, y + h - 90 - v, 70, v, 16, MID if i % 2 else CYAN2)
    for i, cx in enumerate((470, 670, 930, 1130)):
        out += g(person(cx, 860, 190, [WHITE, "#BFE9F7", "#BFE9F7", WHITE][i]), extra='filter="url(#sh2)"')
    out += cursor(x + 640, y + 150, 110, WHITE, NAVY2)
    return out


# 27 ------------------------------------------------------------------------
@scene("ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits")
def s27():
    out = ""
    px, py, pw, ph = 200, 150, 360, 700
    out += phone(px, py, pw, ph, WHITE)
    out += top_round(px + 16, py + 16, pw - 32, 100, 40, CYAN2)
    out += chat_bubble(px + 44, py + 160, 220, 80, LIGHT, "left", 1, GREY, 24)
    out += rr(px + 110, py + 290, 210, 220, 28, CYAN2) + icon_boxes(px + 215, py + 410, 90, WHITE, BLUE2)
    out += chat_bubble(px + 44, py + 560, 220, 80, LIGHT, "left", 1, GREY, 24)
    # flow: phone -> bag -> check
    out += arrow(600, 500, 760, 500, CYAN, 10, 30)
    out += g(circ(930, 500, 150, WHITE), extra='filter="url(#sh)"')
    out += bag(930, 520, 170, CYAN, NAVY2, MID)
    out += arrow(1100, 500, 1220, 500, CYAN, 10, 30)
    out += g(circ(1330, 500, 100, CYAN2) + check(1330, 500, 100, WHITE, 18), extra='filter="url(#sh2)"')
    return out


# 28 ------------------------------------------------------------------------
@scene("how-to-know-your-new-system-succeeded")
def s28():
    x, y, w, h = 280, 230, 980, 580
    out = card(x, y, w, h, 40)
    px, py, pw, ph = x + 40, y + 40, w - 80, h - 80
    out += rr(px, py, pw, ph, 28, LIGHT)
    vals = [0.1, 0.18, 0.15, 0.32, 0.3, 0.5, 0.6, 0.58, 0.78, 0.9]
    pts = [(px + 60 + i * (pw - 120) / (len(vals) - 1), py + ph - 40 - v * (ph - 100)) for i, v in enumerate(vals)]
    out += path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f" V{py+ph-30} H{pts[0][0]:.1f} Z",
                fill=D.lin(CYAN2, LIGHT, 0, 0, 0, 1), extra='fill-opacity="0.75"')
    out += path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts), stroke=MID, sw=10)
    out += circ(pts[-1][0], pts[-1][1], 18, WHITE, f'stroke="{BLUE2}" stroke-width="8"')
    tx, tyy = x + w + 20, y + 20
    out += target(tx, tyy, 140)
    out += dart(tx + 160, tyy - 140, tx + 4, tyy - 4)
    return out


# 29 ------------------------------------------------------------------------
@scene("organize-whatsapp-website-sheet-orders")
def s29():
    out = ""
    fx, fy = 720, 500
    out += connector(400, 250, fx - 70, fy - 40, CYAN, ends=False, opacity=0.7)
    out += connector(470, 500, fx - 70, fy, CYAN, ends=False, opacity=0.7)
    out += connector(400, 760, fx - 70, fy + 40, CYAN, ends=False, opacity=0.7)
    out += g(chat_bubble(150, 190, 250, 120, CYAN2, "left", 2, WHITE, 30, shadow="sh2"), "rotate(-6 275 250)")
    out += g(browser(190, 420, 280, 170, r=22, bar_h=44, url=False, shadow="sh2") + rr(220, 490, 220, 70, 14, LIGHT), "rotate(5 330 505)")
    sx, sy = 150, 680
    sheet = card(sx, sy, 250, 170, 20, WHITE, "sh2")
    for r in range(3):
        for c in range(3):
            sheet += rr(sx + 22 + c * 72, sy + 24 + r * 42, 62, 34, 8, LIGHT if r else "#BFE9F7")
    out += g(sheet, "rotate(-4 275 765)")
    out += g(path(f"M{fx-80} {fy-100} H{fx+80} L{fx+20} {fy+10} V{fy+90} L{fx-20} {fy+110} V{fy+10} Z", fill=WHITE), extra='filter="url(#sh2)"')
    out += rr(fx - 64, fy - 88, 128, 18, 9, CYAN2)
    out += arrow(fx + 50, fy, 870, fy, CYAN, 9, 26)
    x, y, w, h = 900, 200, 520, 600
    out += card(x, y, w, h, 40)
    for i in range(4):
        ry = y + 50 + i * 130
        out += rr(x + 40, ry, w - 80, 106, 26, TINT if i == 0 else LIGHT, f'stroke="{CYAN2}" stroke-width="4"' if i == 0 else "")
        out += package(x + 110, ry + 53, 62, MID if i % 2 else CYAN2, WHITE, "#1A7FAD" if i % 2 else "#38AFD6")
        out += bar(x + 170, ry + 42, 170, 22, BLUE2 if i == 0 else GREY)
        out += circ(x + w - 90, ry + 53, 16, [CYAN2, MID, AMBER, CYAN2][i])
    return out


# 30 ------------------------------------------------------------------------
@scene("store-inventory-not-accurate-causes-and-fix")
def s30():
    x, y, w, h = 300, 210, 1000, 580
    out = card(x, y, w, h, 40)
    pw, ph = 360, h - 100
    lx, rx, py = x + 50, x + w - 50 - pw, y + 50
    shades = {MID: "#1A7FAD", CYAN2: "#38AFD6", BLUE2: "#063F70"}
    out += rr(lx, py, pw, ph, 30, LIGHT)
    out += rr(rx, py, pw, ph, 30, AMBER_T, f'stroke="{AMBER}" stroke-width="5"')
    for px, n in ((lx, 3), (rx, 2)):
        for i, col in enumerate((MID, CYAN2, BLUE2)):
            out += box(px + 80 + i * 100, py + ph - 130, 86, col, WHITE, shades[col])
        for i, col in enumerate((CYAN2, MID)[:n - 1]):
            out += box(px + 130 + i * 100, py + ph - 218, 86, col, WHITE, shades[col])
        if n == 2:
            out += rr(px + 187, py + ph - 255, 86, 72, 12, "none", f'stroke="{AMBER}" stroke-width="5" stroke-dasharray="10 10"')
    out += bar(lx + 40, py + 50, 200, 40, BLUE2)
    out += bar(rx + 40, py + 50, 140, 40, AMBER) + warning(rx + pw - 70, py + 70, 70, AMBER)
    mx, my = x + w / 2, py + ph / 2
    out += g(circ(mx, my, 60, NAVY2) + bar(mx - 28, my - 20, 56, 12, WHITE) + bar(mx - 28, my + 8, 56, 12, WHITE) +
             line(mx + 18, my - 34, mx - 18, my + 34, AMBER, 9), extra='filter="url(#sh2)"')
    out += magnifier(x + w - 40, y + h - 70, 84, 45)
    return out
