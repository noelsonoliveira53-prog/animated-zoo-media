"""Pictures for za_ep25 "Can Poppy Catch a Snowflake?" (Dec 1 2026). New places and props only: no character, place or older prop is drawn
differently (Poppy is art2.bear, Milo is art.py's; the snowy ground, hills and sky are art2.bg_arctic's and art_za_ep10's, only re-coloured for a
snowy day and with falling snow added in front of the ground, behind the characters).

Places (falling snow: the group #<shot>_snow, two identical tiles 1100 px apart; a shot moves it down with SNOW_FALL in the episode):
  "arctic_snow"   art2's Arctic shore on a snowy day: soft grey-blue sky, no sun, snow falling.
  "field_snow"    art_za_ep10's "snowbottom" (flat snow, y 935 on the right) on a snowy day.
  "hilltop_snow"  art_za_ep10's "hilltop" (flat top, y 880) on a snowy day.
  "hillmid_snow"  art_za_ep10's "hillmid" (the ledge, y 920) on a snowy day.
  "stones_snow"   the Arctic shore on a snowy day with dark stones poking out of the snow on the left and right (the middle stays free).
Props:
  bigflake(p)    one big snowflake, six arms with little side branches, white with a blue line and a dark outline (it shows on white and on
                 dark). Anchored at its middle; about 220 wide at scale 1.
  drop(p)        a little drop of water (a melted snowflake). Anchored at its bottom; about 60 tall.
  stone(p)       a flat dark grey stone lying in the snow, its top about 70 above the anchor (#p-top is the top face). About 420 wide.
  frost(p)       a few cold sparkles on a stone (the stone is cold now): #p-0..#p-3.
  iceboard(p)    board drawing: a big snowflake on the left, a magnifier on the right with little six-sided ice crystals (#p-zoom). 1300 wide.
  sixboard(p)    board drawing: one huge snowflake; a number at the tip of each arm (#p-n0..#p-n5). About 900 wide.
  paperboard(p)  board drawing: a sheet of black paper held at its edges by two mittens, white snowflakes on it, a magnifying glass (#p-mag). 1300 wide.
"""
import math, random, re
import art
from art import INK
import art2
import art_za_ep10 as A10

SKY_TOP, SKY_BOT = "#9fb6d6", "#e6eef8"
FLAKE_LN = "#8fb3da"


def _greysky(far, p):
    """A snowy-day sky: the sky gradient made soft grey-blue, the sun taken out, a few grey clouds."""
    far = re.sub(r'(<linearGradient id="sky%s"[^>]*><stop offset="0" stop-color=")[^"]*("/><stop offset="1" stop-color=")[^"]*' % re.escape(p),
                 r'\g<1>%s\g<2>%s' % (SKY_TOP, SKY_BOT), far, count=1)
    far = re.sub(r'<g id="%ssun">.*?</g>' % re.escape(p), "", far, count=1)
    far = re.sub(r'<g id="%sc1" opacity="[^"]*"' % re.escape(p), '<g id="%sc1" opacity=".55"' % p, far, count=1)
    clouds = art._cloud(p + "g1", 360, 120, 1.3, "#f4f7fb", .7) + art._cloud(p + "g2", 1500, 90, 1.5, "#f4f7fb", .7) + art._cloud(p + "g3", 950, 200, 1.0, "#f4f7fb", .55)
    return far + clouds


def _tiny(x, y, r, op):
    if r > 11:
        arms = "".join('<path d="M0 0 L%.1f %.1f" stroke="#fff" stroke-width="4" stroke-linecap="round"/>' % (r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for k in range(6))
        return '<g transform="translate(%d %d)" opacity="%.2f"><circle r="%d" fill="%s" opacity=".35"/>%s</g>' % (x, y, op, r + 3, FLAKE_LN, arms)
    return '<circle cx="%d" cy="%d" r="%d" fill="#fff" stroke="%s" stroke-width="2.5" opacity="%.2f"/>' % (x, y, r, FLAKE_LN, op)


def snowfall(p, seed=25, n=80, keep_out=None):
    """Falling snow, behind the characters: two identical tiles (y -1100..0 and 0..1100); the episode moves #p_snow down by 1100 again and again.
    No flake inside the top-left corner box (x < 420, y < 260 in the first tile's place): the channel mark sits there."""
    r = random.Random(seed); pts = []
    while len(pts) < n:
        x, y = r.uniform(-480, 2400), r.uniform(0, 1100)
        pts.append((x, y, r.choice((5, 6, 7, 8, 9, 13, 15)), r.uniform(.7, 1.0)))
    tile = "".join(_tiny(x, y, rr, op) for x, y, rr, op in pts)
    return '<g id="%s_snow"><g transform="translate(0 -1100)">%s</g>%s</g>' % (p, tile, tile)


def _snowy(fn, seed):
    def bg(p):
        far, mid, near = fn(p)
        return _greysky(far, p), mid, near + snowfall(p, seed)
    return bg


def _stone_shape(x, y, s=1.0, col="#4a5468", top="#5d687e"):
    return ('<g transform="translate(%d %d) scale(%.2f)"><path d="M-170 0 C-180 -60 -110 -96 -10 -98 C110 -100 186 -60 176 0 C150 24 -140 24 -170 0Z" fill="%s" stroke="%s" stroke-width="10"/>'
            '<path d="M-130 -40 C-100 -76 60 -84 130 -48" stroke="%s" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/>'
            '<path d="M-150 -6 C-90 -30 90 -30 160 -8 L170 8 C80 30 -100 30 -160 10Z" fill="#fff"/></g>' % (x, y, s, col, INK, top))


def bg_stones(p):
    far, mid, near = art2.bg_arctic(p)
    stones = _stone_shape(120, 980, .9) + _stone_shape(380, 1060, .7, "#525b70") + _stone_shape(1720, 1000, 1.0, "#454e62") + _stone_shape(1500, 1080, .6, "#525b70")
    return _greysky(far, p), mid, near + stones + snowfall(p, 31)


art.BG.update({"arctic_snow": _snowy(art2.bg_arctic, 25), "field_snow": _snowy(A10.bg_snowbottom, 26), "hilltop_snow": _snowy(A10.bg_hilltop, 27),
               "hillmid_snow": _snowy(A10.bg_hillmid, 28), "stones_snow": bg_stones})
art.PLACE.update({"arctic_snow": "the Arctic shore on a snowy day", "field_snow": "the flat snow at the bottom of the hill, snowing",
                  "hilltop_snow": "the top of the snowy hill, snowing", "hillmid_snow": "the ledge on the snowy hill, snowing",
                  "stones_snow": "the snowy shore with dark stones"})


# ------------------------------------------------------------------ props
def _arm(L, w_main=12):
    """One arm of the big snowflake, pointing up from the middle (0, 0) to (0, -L), with two pairs of side branches and a little tip."""
    d = "M0 0 L0 %d" % -L
    for f, b in ((.45, .32), (.72, .22)):
        y = -L * f; bl = L * b
        d += " M0 %.0f l%.0f %.0f M0 %.0f l%.0f %.0f" % (y, -bl * .7, -bl * .7, y, bl * .7, -bl * .7)
    return d


def bigflake(p, L=100):
    d = _arm(L)
    out = ""
    for k in range(6):
        out += '<g transform="rotate(%d)"><path d="%s" stroke="%s" stroke-width="26" stroke-linecap="round" fill="none"/></g>' % (k * 60, d, INK)
    for k in range(6):
        out += '<g transform="rotate(%d)"><path d="%s" stroke="%s" stroke-width="17" stroke-linecap="round" fill="none"/></g>' % (k * 60, d, FLAKE_LN)
    for k in range(6):
        out += '<g transform="rotate(%d)"><path d="%s" stroke="#ffffff" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M0 %d l-9 -14 l9 -12 l9 12Z" fill="#fff" stroke="%s" stroke-width="4"/></g>' % (k * 60, d, -L + 4, FLAKE_LN)
    hexa = " ".join("%.0f,%.0f" % (24 * math.cos(math.pi / 6 + k * math.pi / 3), 24 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6))
    out += '<polygon points="%s" fill="#fff" stroke="%s" stroke-width="6"/><circle r="8" fill="#dff0ff"/>' % (hexa, FLAKE_LN)
    shine = '<circle cx="-30" cy="-60" r="7" fill="#fff"/><circle cx="52" cy="-22" r="5" fill="#fff"/>'
    return '<g id="%s"><g id="%s-f">%s%s</g></g>' % (p, p, out, shine)


def drop(p):
    return ('<g id="%s"><path d="M0 -64 C-10 -40 -32 -22 -32 0 C-32 18 -16 30 0 30 C16 30 32 18 32 0 C32 -22 10 -40 0 -64Z" transform="translate(0 -30)" '
            'fill="#9fd8ff" stroke="%s" stroke-width="7"/><ellipse cx="-10" cy="-36" rx="6" ry="10" fill="#fff" opacity=".8"/></g>' % (p, INK))


def stone(p):
    return ('<g id="%s"><ellipse cx="0" cy="8" rx="220" ry="22" fill="#000" opacity=".12"/><g id="%s-top">%s</g></g>'
            % (p, p, '<path d="M-210 0 C-220 -50 -150 -78 -10 -80 C140 -82 222 -52 214 0 C190 22 -180 22 -210 0Z" fill="#3e475a" stroke="%s" stroke-width="10"/>'
                     '<path d="M-170 -34 C-120 -62 90 -66 170 -36" stroke="#56617a" stroke-width="18" fill="none" stroke-linecap="round"/>'
                     '<path d="M-190 6 C-120 -10 120 -10 196 4 L200 14 C120 30 -120 30 -194 16Z" fill="#fff"/>' % INK))


def frost(p):
    s = ""
    for k, (x, y) in enumerate(((-120, -50), (-30, -66), (70, -60), (150, -40))):
        s += ('<g id="%s-%d" transform="translate(%d %d)"><path d="M0 -18 L0 18 M-18 0 L18 0 M-12 -12 L12 12 M-12 12 L12 -12" stroke="#dff4ff" stroke-width="5" stroke-linecap="round"/></g>' % (p, k, x, y))
    return '<g id="%s">%s</g>' % (p, s)


def _mag(x, y, r, inner, pid):
    return ('<g id="%s"><circle cx="%d" cy="%d" r="%d" fill="#eaf6ff" stroke="%s" stroke-width="14"/>%s'
            '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>'
            '<path d="M%d %d L%d %d" stroke="#8a5a2a" stroke-width="40" stroke-linecap="round"/></g>'
            % (pid, x, y, r, INK, inner, x, y, r - 12, x + r * .7, y + r * .7, x + r * 1.1, y + r * 1.1))


def _crystal(x, y, r, rot=0):
    pts = " ".join("%.0f,%.0f" % (x + r * math.cos(math.radians(rot) + k * math.pi / 3), y + r * math.sin(math.radians(rot) + k * math.pi / 3)) for k in range(6))
    inner = " ".join("%.0f,%.0f" % (x + r * .55 * math.cos(math.radians(rot) + k * math.pi / 3), y + r * .55 * math.sin(math.radians(rot) + k * math.pi / 3)) for k in range(6))
    return ('<polygon points="%s" fill="#cfeaff" stroke="%s" stroke-width="6" stroke-linejoin="round"/><polygon points="%s" fill="none" stroke="#fff" stroke-width="5"/>' % (pts, FLAKE_LN, inner))


def iceboard(p):
    flake = '<g transform="translate(-380 0) scale(2.2)">%s</g>' % bigflake(p + "-bf")
    crystals = _crystal(260, -80, 70, 10) + _crystal(420, -20, 56, 25) + _crystal(320, 90, 62, 0) + _crystal(470, 120, 44, 15) + _crystal(200, 60, 40, 30)
    zoom = ('<g id="%s-zoom"><path d="M-260 -60 L130 -250 M-260 60 L130 250" stroke="%s" stroke-width="6" stroke-dasharray="20 16" opacity=".5"/>%s</g>'
            % (p, INK, _mag(340, 20, 270, crystals, p + "-m")))
    return '<g id="%s">%s%s</g>' % (p, flake, zoom)


def sixboard(p):
    flake = '<g transform="scale(3.2)">%s</g>' % bigflake(p + "-bf")
    nums = ""
    for k in range(6):
        a = math.radians(-90 + k * 60); x, y = 395 * math.cos(a), 395 * math.sin(a)
        nums += ('<g id="%s-n%d" transform="translate(%.0f %.0f)"><circle r="54" fill="#ffd23f" stroke="%s" stroke-width="9"/>'
                 '<text x="0" y="22" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="66" fill="%s">%d</text></g>' % (p, k, x, y, INK, INK, k + 1))
    return '<g id="%s">%s%s</g>' % (p, flake, nums)


def paperboard(p):
    paper = '<rect x="-430" y="-250" width="860" height="500" rx="18" fill="#1d2230" stroke="%s" stroke-width="12"/>' % INK
    flakes = ""
    for k, (x, y, s) in enumerate(((-280, -120, .5), (-120, 60, .42), (40, -140, .36), (200, 40, .5), (-300, 140, .32), (330, -150, .3), (60, 150, .3))):
        flakes += '<g transform="translate(%d %d) scale(%.2f)">%s</g>' % (x, y, s, bigflake("%s-f%d" % (p, k)))
    mitten = lambda x, f: ('<g transform="translate(%d 30) scale(%d 1)"><path d="M0 -110 C60 -120 90 -60 80 0 L80 100 C80 130 -40 130 -40 100 L-40 -60 C-40 -90 -20 -108 0 -110Z" fill="#ff6b6b" stroke="%s" stroke-width="10"/>'
                           '<path d="M-40 -10 C-90 -20 -100 -70 -60 -80 C-40 -84 -36 -60 -40 -40" fill="#ff6b6b" stroke="%s" stroke-width="10"/><rect x="-46" y="88" width="132" height="40" rx="14" fill="#fff" stroke="%s" stroke-width="8"/></g>'
                           % (x, f, INK, INK, INK))
    mag = '<g id="%s-mag" transform="translate(200 -10)"><circle r="120" fill="#eaf6ff" fill-opacity=".25" stroke="%s" stroke-width="14"/><path d="M85 85 L180 180" stroke="#8a5a2a" stroke-width="36" stroke-linecap="round"/></g>' % (p, INK)
    return '<g id="%s">%s%s%s%s%s</g>' % (p, paper, flakes, mitten(-470, 1), mitten(470, -1), mag)
