"""Pictures for za_ep39 "Who Is Hiding in the White, White Snow?" (Arctic week, Dec 7 2026). New props only: no character, place or older prop
is drawn differently (Poppy is art2 "bear", the fox is art_zc_ep18's "arcticfox" rig and its arctic_fox() drawing, the snowdrift is
art_zc_ep30.drift, the places are art_za_ep10's and art2's Arctic places as they are).

Props (each anchored as written; props are drawn IN FRONT of the actors):
  foxlump(p)        the fox curled up in the snow: a white lump almost the colour of the snow (a soft blue shade line only), about 300 wide and
                    130 tall, anchored at the middle of its bottom. Parts: -wig (the whole lump: wiggles), -face (two eyes and the nose of the
                    arcticfox rig's colours, hidden until a tween shows them: a blink), -ears (two small ear tips, hidden).
  foxlump_thumb(p)  the same for the thumbnail: face and ears showing, a stronger outline.
  ftracks(p)        six little paw prints in the snow in a row to the right (-f0 .. -f5), 100 apart, anchored at the first one.
  iceblock(p)       a big block of ice, about 410 wide and 360 tall, anchored at the middle of its bottom.
  snowpanel(p)      a picture card of white snow with a pale blue rim and a few flakes (the fox on it is hard to see); 900 x 520, anchored at its middle.
  summerpanel(p)    a picture card of summer ground: brown soil, grey rocks, green plants; 900 x 520, anchored at its middle.
"""
import art
import art_zc_ep18 as A18

TIP = A18.AFOX["tip"]


def _lump(p, line, shade, face_op, ears_op, lw, open_bottom=False):
    body = "M-150 0 C-164 -74 -92 -132 0 -132 C92 -132 164 -74 150 0Z"
    ear = lambda x, r: (f'<g transform="translate({x} -118) rotate({r})"><path d="M-22 6 C-26 -22 -14 -46 0 -54 C14 -46 24 -22 20 6Z" fill="#ffffff" stroke="{line}" stroke-width="{lw}"/>'
                        f'<path d="M-10 0 C-12 -16 -6 -30 0 -36 C6 -30 12 -16 10 0Z" fill="{A18.AFOX["ear"]}"/></g>')
    ears = f'<g id="{p}-ears" opacity="{ears_op}">{ear(52, -14)}{ear(104, 14)}</g>'
    eye = lambda x, y: f'<circle cx="{x}" cy="{y}" r="14" fill="#2a2a30"/><circle cx="{x + 4}" cy="{y - 5}" r="5" fill="#fff"/>'
    face = (f'<g id="{p}-face" opacity="{face_op}">{eye(58, -78)}{eye(108, -74)}<ellipse cx="134" cy="-44" rx="14" ry="11" fill="{TIP}"/>'
            f'<ellipse cx="130" cy="-48" rx="5" ry="3" fill="#fff" opacity=".5"/></g>')
    return (f'<g id="{p}"><g id="{p}-wig">{ears}' + (f'<path d="{body}" fill="#ffffff"/><path d="{body[:-1]}" fill="none" stroke="{line}" stroke-width="{lw}" stroke-linecap="round"/>' if open_bottom else f'<path d="{body}" fill="#ffffff" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"/>') + f''
            f'<path d="M-118 -30 C-60 -4 40 -2 122 -26" stroke="{shade}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M-96 -84 C-70 -108 -30 -118 6 -116" stroke="{shade}" stroke-width="8" fill="none" stroke-linecap="round"/>{face}</g></g>')


def foxlump(p): return _lump(p, "#e3eefa", "#dcecfb", 0, 0, 5)
def foxlump_thumb(p): return _lump(p, "#6f8fb0", "#b9d3ea", 1, 1, 9, True)      # no line along the snow


def ftracks(p, col="#9fb8d2"):
    def paw(x, y):
        toes = "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="7" ry="9" fill="{col}"/>' for dx, dy in ((-16, -14), (-6, -22), (6, -22), (16, -14)))
        return f'<ellipse cx="{x}" cy="{y}" rx="15" ry="11" fill="{col}"/>{toes}'
    return f'<g id="{p}">' + "".join(f'<g id="{p}-f{k}">{paw(k * 100, -14 if k % 2 else 14)}</g>' for k in range(6)) + '</g>'


def iceblock(p):
    return (f'<g id="{p}"><path d="M-200 0 L-172 -326 L136 -360 L208 0Z" fill="#cfeaff" stroke="#8fbfe6" stroke-width="12" stroke-linejoin="round"/>'
            '<path d="M136 -360 L208 0 L150 0 L96 -350Z" fill="#b4dcf7"/>'
            '<path d="M-130 -270 L40 -290 M-120 -200 L-40 -210" stroke="#ffffff" stroke-width="16" stroke-linecap="round"/>'
            '<path d="M-200 0 L208 0" stroke="#8fbfe6" stroke-width="12" stroke-linecap="round"/></g>')


def _card(p, fill, rim, inner, w=900, h=520):
    return (f'<g id="{p}"><defs><clipPath id="{p}cl"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36"/></clipPath></defs>'
            f'<g clip-path="url(#{p}cl)"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{fill}"/>{inner}</g>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36" fill="none" stroke="{rim}" stroke-width="14"/></g>')


def snowpanel(p):
    flakes = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dcecfb"/>' for x, y, r in ((-380, -200, 9), (-250, -120, 7), (300, -210, 9), (390, -90, 7), (-340, 40, 7), (120, -180, 6), (360, 80, 8)))
    ground = '<path d="M-460 150 C-200 120 200 126 460 150 L460 270 L-460 270Z" fill="#f1f7fd"/>'
    return _card(p, "#ffffff", "#b9d6ef", flakes + ground)


def summerpanel(p):
    sky = '<rect x="-460" y="-270" width="920" height="420" fill="#bfe6ff"/>'
    ground = '<path d="M-460 130 C-200 100 200 108 460 130 L460 270 L-460 270Z" fill="#a98a62"/><path d="M-460 180 C-200 160 200 164 460 180 L460 270 L-460 270Z" fill="#96784f"/>'
    rocks = "".join(f'<path d="M{x - w} {y} C{x - w} {y - h} {x + w} {y - h} {x + w} {y}Z" fill="#8f8f94" stroke="#6b6b72" stroke-width="7"/>' for x, y, w, h in ((-340, 150, 70, 80), (330, 160, 90, 110), (390, 190, 50, 50)))
    grass = "".join(f'<path d="M{x} {y} l-10 -40 M{x + 12} {y} l0 -52 M{x + 24} {y} l12 -38" stroke="#4f9a4a" stroke-width="8" stroke-linecap="round"/>' for x, y in ((-240, 190), (-60, 220), (160, 200), (250, 236), (-400, 232)))
    return _card(p, "#bfe6ff", "#7fb0d6", sky + ground + rocks + grass)
