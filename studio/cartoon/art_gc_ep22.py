"""Art for gc_ep22 "How Do Fish Breathe Underwater?" (Gizmo Explains, daily run Dec 14 2026, session_014CFVfXUjKPE9tkEw62S4Sj):
one new place (gpond: a park pond seen from its grassy bank, cut away so the water and its fish show under the surface) and the props: a big
friendly fish in a panel of water (mouth that opens, gill flap that opens, the water's way in / over / out drawn as arrows, oxygen dots); a fish
tank with tiny oxygen dots mixed into the water; lungs (air) beside a fish's gills (water); a round close-up of the red, feathery gills where
oxygen dots go from the water into the blood and carbon dioxide dots go out; a shark with five gill slits and counting dots (or a nurse shark
resting on the sand); a dolphin at the top of the water breathing through its blowhole; a tarpon gulping air at the surface.
Registered from here the way art_gc_ep03.py does: nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no
transform of its own (its place and size are on a group inside it)."""
import math
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER, B2, _grad, _flower

WATER = "#7fd0f5"; WATERD = "#3d8de0"; WDEEP = "#2a6fc4"; WLINE = "#2f80c0"; FOAM = "#e8f7ff"
ORA = "#ff9a3c"; ORAD = "#e0701c"; ORAL = "#ffc27a"; RED = "#e8405a"; REDD = "#b0243e"; PINK = "#ffb3c1"; BONE = "#fff0e0"
GREY = "#8fa3bf"; GREYD = "#5f7392"; GREYL = "#dbe4f0"; TAN = "#c9a26e"; TAND = "#8a6a3e"; SAND = "#f3dca0"; SANDD = "#d9b874"
WEED = "#3fae5a"; WEEDD = "#2a7d40"; O2 = "#5ff3ff"; CO2 = "#c5ccd8"; WHT = "#ffffff"; LUNG = "#ff9fb2"; LUNGD = "#d2607a"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def at(x, y, inner, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


def dots(pts, col=O2, r=16, sw=5):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{NAVY}" stroke-width="{sw}"/>' for x, y in pts)


def weed(x, y, h=260, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-40 {-h * .3:.0f} 40 {-h * .6:.0f} 0 {-h}" stroke="{WEEDD}" stroke-width="34" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 0 C-40 {-h * .3:.0f} 40 {-h * .6:.0f} 0 {-h}" stroke="{WEED}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="M40 0 C80 {-h * .25:.0f} 10 {-h * .5:.0f} 50 {-h * .75:.0f}" stroke="{WEEDD}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            f'<path d="M40 0 C80 {-h * .25:.0f} 10 {-h * .5:.0f} 50 {-h * .75:.0f}" stroke="{WEED}" stroke-width="15" fill="none" stroke-linecap="round"/></g>')


def bubbles(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{FOAM}" fill-opacity=".55" stroke="{WHT}" stroke-width="5"/>' for x, y, r in pts)


# ------------------------------------------------------------------ the fish (side view, facing LEFT)
def fish(fid, col=ORA, dark=ORAD, light=ORAL, gills=False, parts=True):
    """A friendly round fish facing left, body centre (0, 0), about 900 x 470 with the tail (nose at x -330, tail tip at x 470).
    Groups (when parts): fid-m the mouth (the engine scales it: it opens and closes), fid-gc the gill flap (the engine turns it about its front
    edge at (-120, -100): it opens). gills=True draws the red gills under the flap (they show when the flap opens)."""
    body = "M-330 10 C-320 -150 -120 -210 60 -190 C220 -170 300 -80 320 0 C300 80 220 170 60 185 C-120 205 -320 160 -330 10Z"
    tail = f'<path d="M290 0 L470 -170 C440 -60 440 60 470 170Z" fill="{dark}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
    fins = (f'<path d="M-20 -185 C40 -300 170 -290 200 -170Z" fill="{dark}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M20 180 C70 270 160 260 180 165Z" fill="{dark}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>')
    stripes = (f'<path d="M100 -180 C140 -60 140 60 100 175" stroke="{light}" stroke-width="40" fill="none" opacity=".8"/>'
               f'<path d="M210 -130 C240 -40 240 40 210 130" stroke="{light}" stroke-width="30" fill="none" opacity=".8"/>')
    redg = "".join(f'<path d="M{-112 + k * 22} {-90 + k * 6} C{-70 + k * 22} -40 {-70 + k * 22} 40 {-112 + k * 22} {90 - k * 6}" stroke="{RED}" stroke-width="18" fill="none" stroke-linecap="round"/>'
                   for k in range(4)) if gills else ""
    under = f'<path d="M-130 -100 C-60 -50 -60 50 -130 100 L-130 -100Z" fill="{REDD}" opacity=".35"/>' + redg if gills else ""
    flap = (f'<path d="M-120 -100 C-50 -60 -40 60 -120 105 C-100 40 -100 -40 -120 -100Z" fill="{dark}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>')
    eye = (f'<circle cx="-215" cy="-55" r="44" fill="{WHT}" stroke="{NAVY}" stroke-width="10"/><circle cx="-225" cy="-55" r="24" fill="{INK}"/>'
           f'<circle cx="-232" cy="-64" r="8" fill="{WHT}"/><ellipse cx="-170" cy="25" rx="26" ry="16" fill="{PINK}" opacity=".8"/>')
    mouth = f'<ellipse cx="-318" cy="30" rx="22" ry="26" fill="{REDD}" stroke="{NAVY}" stroke-width="9"/>'
    side = f'<path d="M-60 120 C10 70 80 80 120 120" stroke="{dark}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    m = f'<g id="{fid}-m">{mouth}</g>' if parts else mouth
    gc = f'<g id="{fid}-gc">{flap}</g>' if parts else flap
    return (tail + fins + f'<path d="{body}" fill="{col}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>' + stripes + under + gc + side + eye + m)


def panel(w, h, r=60):
    """A rounded panel of water (w x h around (0, 0)) with a wavy top, sand and weeds at the bottom."""
    x0, y0 = -w / 2, -h / 2
    return (f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" fill="{WATER}" stroke="{NAVY}" stroke-width="16"/>'
            f'<path d="M{x0 + 30:.0f} {y0 + 60:.0f} q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" stroke="{WHT}" stroke-width="10" fill="none" opacity=".7"/>'
            f'<path d="M{x0 + 8:.0f} {h / 2 - 90:.0f} C{-w * .2:.0f} {h / 2 - 130:.0f} {w * .2:.0f} {h / 2 - 70:.0f} {w / 2 - 8:.0f} {h / 2 - 110:.0f} V{h / 2 - 30:.0f} Q{w / 2 - 8:.0f} {h / 2 - 8:.0f} {w / 2 - 40:.0f} {h / 2 - 8:.0f} H{x0 + 40:.0f} Q{x0 + 8:.0f} {h / 2 - 8:.0f} {x0 + 8:.0f} {h / 2 - 40:.0f}Z" fill="{SAND}"/>'
            + weed(x0 + 90, h / 2 - 70, 240) + weed(w / 2 - 140, h / 2 - 80, 300))


# ================================================================== the hook / the board: a big fish in the water
def bigfish(pid, arrows=0, gills=False):
    """A water panel 1400 x 760 with the big fish in the middle (body at (0, 0), facing left), bubbles; -f the fish (the engine may drift it),
    -f-m its mouth, -f-gc its gill flap; arrows (opacity `arrows`): -in water into the mouth, -ov water over the gills, -out water out under the
    flap; -o oxygen dots in the water (opacity 0); rings -g0 (the gills, behind the head), -g1 (the mouth)."""
    arr_in = f'<g id="{pid}-in" opacity="{arrows}">{art.arrow(pid + "ai", -640, 30, -390, 30, ACC)}</g>'
    arr_ov = f'<g id="{pid}-ov" opacity="{arrows}">{art.arrow(pid + "ao", -300, -10, -150, -10, "#ffffff")}</g>'
    arr_out = f'<g id="{pid}-out" opacity="{arrows}">{art.arrow(pid + "ax", -110, 120, 40, 290, ACC)}</g>'
    o = f'<g id="{pid}-o" opacity="0">{dots(((-560, -200), (-470, -270), (-600, 150), (-500, 240), (430, -280), (560, -200), (520, 250)))}</g>'
    return (f'<g id="{pid}">{panel(1400, 760)}{bubbles(((-420, -220, 22), (-380, -290, 16), (-350, -340, 11)))}'
            f'<g id="{pid}-f">{at(60, -10, fish(pid + "-f", gills=gills))}</g>{o}{arr_in}{arr_ov}{arr_out}'
            f'{at(-80, -10, ring(pid + "-g0", 150))}{at(-270, 20, ring(pid + "-g1", 110))}</g>')


# ================================================================== a fish tank: oxygen from the air mixed into the water
def tank(pid, o2=0):
    """A fish tank 1000 x 720: air above the water line (y -260), water below with a small fish, weeds, gravel; -o tiny oxygen dots mixed into the
    water (opacity o2); -a air dots above the water (opacity 1); ring -g0 around a few dots (opacity 0)."""
    glass = (f'<rect x="-500" y="-360" width="1000" height="720" rx="40" fill="#eaf6ff" stroke="{NAVY}" stroke-width="18"/>'
             f'<path d="M-490 -260 H490 V320 Q490 350 460 350 H-460 Q-490 350 -490 320Z" fill="{WATER}"/>'
             f'<path d="M-490 -260 q50 -22 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t90 0" stroke="{WLINE}" stroke-width="10" fill="none"/>'
             f'<path d="M-490 280 H490 V320 Q490 350 460 350 H-460 Q-490 350 -490 320Z" fill="{SAND}"/>'
             + "".join(f'<circle cx="{x}" cy="{300 + (x % 3) * 8}" r="20" fill="{c}"/>' for x, c in zip(range(-450, 470, 60), ("#c9a26e", "#e8c98a", "#a8835a") * 6))
             + weed(-380, 290, 300) + weed(360, 290, 260)
             + f'<rect x="-500" y="-360" width="1000" height="720" rx="40" fill="none" stroke="{NAVY}" stroke-width="18"/>'
             f'<path d="M-450 -320 L-380 -320" stroke="{WHT}" stroke-width="14" stroke-linecap="round"/>')
    a = f'<g id="{pid}-a">' + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{WHT}" stroke="{NAVY}" stroke-width="4"/>' for x, y in ((-300, -310), (-120, -320), (80, -305), (260, -318), (400, -300))) + '</g>'
    pts = ((-330, -150), (-200, -60), (-90, -190), (60, -120), (210, -200), (320, -80), (-280, 110), (-130, 180), (250, 140), (380, 200), (-30, 230), (130, -20))
    o = f'<g id="{pid}-o" opacity="{o2}">{dots(pts, r=14, sw=4)}</g>'
    return (f'<g id="{pid}">{glass}{a}<g id="{pid}-f">{at(30, 60, fish(pid + "-f"), .5)}</g>{o}{at(-145, -110, ring(pid + "-g0", 120))}</g>')


# ================================================================== lungs (air) and gills (water)
def lungs():
    return (f'<path d="M0 -230 V-90" stroke="{LUNGD}" stroke-width="40" stroke-linecap="round"/><path d="M0 -230 V-90" stroke="{PINK}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M-20 -100 C-200 -150 -260 0 -240 120 C-225 210 -120 230 -40 190 C-20 120 -20 0 -20 -100Z" fill="{LUNG}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
            f'<path d="M20 -100 C200 -150 260 0 240 120 C225 210 120 230 40 190 C20 120 20 0 20 -100Z" fill="{LUNG}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
            f'<path d="M-30 -60 C-90 -20 -120 40 -130 100 M30 -60 C90 -20 120 40 130 100" stroke="{LUNGD}" stroke-width="12" fill="none" stroke-linecap="round"/>')


def compare(pid):
    """Left (x -330): pink lungs on a sky card with air arrows going in (-la, opacity 0); right (x 360): a fish head on a water card with the red
    gills showing and water arrows going over them (-wa, opacity 0). Rings -g0 (lungs), -g1 (gills) (opacity 0). About 1350 x 700."""
    left = (f'<rect x="-640" y="-320" width="600" height="640" rx="50" fill="#dff2ff" stroke="{NAVY}" stroke-width="14"/>'
            + at(-340, 20, lungs(), .95)
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="30" fill="{WHT}"/>' for x, y in ((-540, -250), (-160, -260))))
    la = f'<g id="{pid}-la" opacity="0">{art.arrow(pid + "l1", -340, -300, -340, -200, WHT)}</g>'
    right = (f'<g><rect x="40" y="-320" width="620" height="640" rx="50" fill="{WATER}" stroke="{NAVY}" stroke-width="14"/>'
             + at(470, 40, fish(pid + "-fh", gills=True, parts=False), 1.05) + '</g>')
    right = (f'<defs><clipPath id="{pid}-cl"><rect x="40" y="-320" width="620" height="640" rx="50"/></clipPath></defs>'
             f'<g clip-path="url(#{pid}-cl)">{right}</g><rect x="40" y="-320" width="620" height="640" rx="50" fill="none" stroke="{NAVY}" stroke-width="14"/>')
    wa = f'<g id="{pid}-wa" opacity="0">{art.arrow(pid + "w1", 70, 80, 200, 80, ACC)}{art.arrow(pid + "w2", 380, 160, 470, 280, ACC)}</g>'
    return (f'<g id="{pid}">{left}{right}{la}{wa}{at(-340, 30, ring(pid + "-g0", 270))}{at(390, 40, ring(pid + "-g1", 180))}</g>')


# ================================================================== a close-up of the gills
def gillzoom(pid):
    """A small fish at the lower left (x -420, y 200) with a dashed line from its gill flap to a round close-up (centre (200, -30), r 330) of the
    gills: a pale gill arch with seven red feathery filaments, water arrow from the left (-arr, opacity 0), oxygen dots in the water at the left
    (-o, opacity 1), the same dots inside the red filaments (-ob, opacity 0: the oxygen has gone into the blood), grey carbon dioxide dots leaving
    to the right (-co, opacity 0); ring -g0 (opacity 0) around the close-up. About 1300 x 800."""
    cx, cy, r = 200, -30, 330
    small = at(-430, 230, fish(pid + "-sf", parts=False), .42)
    line = f'<path d="M-450 200 L{cx - r + 40} {cy + 120}" stroke="{NAVY}" stroke-width="10" stroke-dasharray="26 18"/>'
    fil = "".join(
        f'<g transform="translate({cx - 150 + k * 50} {cy - 150 + abs(k - 3) * 14})">'
        f'<path d="M0 0 C-30 80 -30 200 0 300" stroke="{REDD}" stroke-width="34" fill="none" stroke-linecap="round"/>'
        f'<path d="M0 0 C-30 80 -30 200 0 300" stroke="{RED}" stroke-width="22" fill="none" stroke-linecap="round"/>'
        + "".join(f'<path d="M{-22 + j * .1:.0f} {40 + j * 40} l-30 -10 M{-14:.0f} {40 + j * 40} l26 -12" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>' for j in range(6))
        + '</g>' for k in range(7))
    arch = f'<path d="M{cx - 200} {cy - 170} C{cx - 60} {cy - 230} {cx + 80} {cy - 230} {cx + 210} {cy - 160}" stroke="{BONE}" stroke-width="40" fill="none" stroke-linecap="round"/>'
    zoom = (f'<defs><clipPath id="{pid}-zc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WATER}"/><g clip-path="url(#{pid}-zc)">{arch}{fil}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{NAVY}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r - 14}" fill="none" stroke="{SILVER}" stroke-width="8"/>')
    arr = f'<g id="{pid}-arr" opacity="0">{art.arrow(pid + "a1", cx - 300, cy + 210, cx - 170, cy + 150, WHT)}</g>'
    o = f'<g id="{pid}-o">{dots(((cx - 250, cy - 20), (cx - 270, cy + 80), (cx - 230, cy + 170)), r=18)}</g>'
    ob = f'<g id="{pid}-ob" opacity="0">{dots(((cx - 128, cy - 30), (cx - 30, cy + 60), (cx + 72, cy - 20), (cx + 120, cy + 110)), r=18)}</g>'
    co = f'<g id="{pid}-co" opacity="0">{dots(((cx + 230, cy - 60), (cx + 260, cy + 50), (cx + 220, cy + 150)), col=CO2, r=18)}</g>'
    return f'<g id="{pid}">{line}{small}{zoom}{arr}{o}{ob}{co}{at(cx, cy, ring(pid + "-g0", r + 30))}</g>'


# ================================================================== a shark with gill slits
def shark(pid, rest=False):
    """A friendly shark facing left in a water panel 1500 x 760 (rest=True: a tan nurse shark lying on the sandy bottom). Five gill slits on the
    side of its head (-s0..-s4 at x -250..-90); counting dots above them (-n0..-n4, opacity 0); water arrows in at the mouth (-in) and out of
    the slits (-out) (opacity 0); ring -g0 around the slits (opacity 0); -sh the shark (the engine may drift it)."""
    col, dark, light = (TAN, TAND, "#e8cfa4") if rest else (GREY, GREYD, GREYL)
    body = "M-520 20 C-480 -90 -300 -150 -60 -140 C200 -130 380 -70 470 -10 C380 50 200 110 -60 120 C-300 130 -480 110 -520 20Z"
    tail = f'<path d="M440 -10 L640 -220 C600 -100 600 40 640 160Z" fill="{col}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
    fin = (f'<path d="M-40 -136 C0 -300 80 -330 140 -320 C110 -240 110 -180 140 -128Z" fill="{col}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
           f'<path d="M-120 100 C-140 200 -60 260 20 250 C-10 200 -10 150 10 110Z" fill="{dark}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>')
    belly = f'<path d="M-500 40 C-400 100 -200 120 0 110 C200 100 360 50 450 0 C380 60 200 110 -60 120 C-300 130 -480 110 -500 40Z" fill="{light}"/>'
    eye = f'<circle cx="-380" cy="-40" r="26" fill="{INK}"/><circle cx="-386" cy="-48" r="8" fill="{WHT}"/>'
    smile = f'<path d="M-500 50 C-460 80 -410 84 -370 66" stroke="{NAVY}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    slits = "".join(f'<g id="{pid}-s{k}"><path d="M{-250 + k * 40} -70 C{-265 + k * 40} -30 {-265 + k * 40} 30 {-250 + k * 40} 60" stroke="{dark}" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
                    for k in range(5))
    n = "".join(f'<g id="{pid}-n{k}" opacity="0"><path d="M{-460 + k * 90} -218 L{-252 + k * 40} -84" stroke="{NAVY}" stroke-width="6" opacity=".7"/>'
                f'<circle cx="{-460 + k * 90}" cy="-260" r="40" fill="{ACC}" stroke="{NAVY}" stroke-width="8"/>'
                f'<text x="{-460 + k * 90}" y="-242" font-family="Baloo 2, Arial Rounded MT Bold, sans-serif" font-weight="800" font-size="54" text-anchor="middle" fill="{NAVY}">{k + 1}</text></g>'
                for k in range(5))
    lines = ""
    sh = f'<g id="{pid}-sh"><g transform="translate(0 {150 if rest else 30}) scale(.95)">{tail}{fin}<path d="{body}" fill="{col}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>{belly}{slits}{eye}{smile}</g></g>'
    bottom = (f'<path d="M-740 270 C-300 220 300 300 740 250 V360 Q740 380 700 380 H-700 Q-740 380 -740 360Z" fill="{SAND}"/>' if rest else "")
    pan = (f'<rect x="-750" y="-380" width="1500" height="760" rx="60" fill="{WATER}" stroke="{NAVY}" stroke-width="16"/>'
           f'<path d="M-720 -320 q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" stroke="{WHT}" stroke-width="10" fill="none" opacity=".7"/>' + bottom
           + (weed(620, 300, 220) if rest else "") + bubbles(((560, -250, 18), (600, -300, 12))))
    y0 = 150 if rest else 30
    arr_in = f'<g id="{pid}-in" opacity="0">{art.arrow(pid + "ai", -740, y0 + 30, -540, y0 + 30, ACC)}</g>'
    arr_out = f'<g id="{pid}-out" opacity="0">{art.arrow(pid + "ax", -150, y0 + 70, -60, y0 + 230, ACC)}</g>' if not rest else \
              f'<g id="{pid}-out" opacity="0">{art.arrow(pid + "ax", -150, y0 - 70, -40, y0 - 230, ACC)}</g>'
    return (f'<g id="{pid}">{pan}{sh}<g transform="translate(0 {y0 - 30})">{lines}{n}</g>{arr_in}{arr_out}{at(-160, y0, ring(pid + "-g0", 150))}</g>')


# ================================================================== a dolphin at the top of the water
def dolphin(pid):
    """A panel 1400 x 800: sky above, the water's surface at y 40, water below. A smiling dolphin rises through the surface (-d: the engine
    lifts it), its blowhole on top of its head at about (-60, -90) (-bh), a puff of breath above it (-sp, opacity 0); ring -g0 around the
    blowhole (opacity 0)."""
    sky = (f'<defs><clipPath id="{pid}-cl"><rect x="-700" y="-400" width="1400" height="800" rx="60"/></clipPath></defs>'
           f'<g clip-path="url(#{pid}-cl)"><rect x="-700" y="-400" width="1400" height="800" fill="#bfe6ff"/>'
           f'<ellipse cx="-440" cy="-290" rx="110" ry="36" fill="{WHT}"/><ellipse cx="460" cy="-300" rx="90" ry="30" fill="{WHT}"/>'
           f'<rect x="-700" y="40" width="1400" height="400" fill="{WATERD}"/>')
    body = "M-330 60 C-300 -60 -160 -150 20 -150 C200 -150 330 -60 380 60 C300 30 180 10 40 20 C-120 30 -240 60 -330 60Z"
    dol = (f'<g id="{pid}-d"><g transform="translate(0 30)">'
           f'<path d="M-40 -140 C-10 -230 60 -250 100 -246 C70 -200 70 -170 90 -140Z" fill="#6d8fb8" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
           f'<path d="{body}" fill="#86a8d0" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>'
           f'<path d="M-330 60 C-380 50 -420 40 -440 20 C-410 10 -370 14 -330 30" fill="#86a8d0" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
           f'<path d="M-300 40 C-200 0 -60 0 60 10" stroke="#c9d9ee" stroke-width="22" fill="none" stroke-linecap="round"/>'
           f'<circle cx="-220" cy="-40" r="20" fill="{INK}"/><circle cx="-225" cy="-46" r="6" fill="{WHT}"/>'
           f'<path d="M-420 28 C-380 46 -330 46 -300 34" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>'
           f'<g id="{pid}-bh"><ellipse cx="-60" cy="-136" rx="26" ry="11" fill="{NAVY}"/></g>'
           f'<g id="{pid}-sp" opacity="0"><ellipse cx="-60" cy="-230" rx="46" ry="38" fill="{WHT}" stroke="{WLINE}" stroke-width="6"/>'
           f'<ellipse cx="-110" cy="-300" rx="40" ry="32" fill="{WHT}" stroke="{WLINE}" stroke-width="6"/><ellipse cx="-10" cy="-310" rx="44" ry="34" fill="{WHT}" stroke="{WLINE}" stroke-width="6"/></g>'
           f'</g></g>')
    front = (f'<rect x="-700" y="70" width="1400" height="400" fill="{WATERD}" opacity=".88"/>'
             f'<path d="M-700 70 q50 -24 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" stroke="{WHT}" stroke-width="12" fill="none"/>'
             + bubbles(((-300, 250, 16), (360, 300, 14), (120, 200, 10))) + '</g>')
    edge = f'<rect x="-700" y="-400" width="1400" height="800" rx="60" fill="none" stroke="{NAVY}" stroke-width="16"/>'
    return f'<g id="{pid}">{sky}{dol}{front}{edge}{at(-60, -110, ring(pid + "-g0", 110))}</g>'


# ================================================================== a tarpon gulps air at the surface
def tarpon(pid):
    """A panel 1400 x 800, the surface at y -150: a big silver tarpon tipped up (-t) with its mouth at the surface (about (-330, -150)); an air
    bubble going into its mouth (-bub, opacity 0); ring -g0 around the mouth (opacity 0)."""
    clip = f'<defs><clipPath id="{pid}-cl"><rect x="-700" y="-400" width="1400" height="800" rx="60"/></clipPath></defs>'
    back = (f'<g clip-path="url(#{pid}-cl)"><rect x="-700" y="-400" width="1400" height="800" fill="#bfe6ff"/>'
            f'<rect x="-700" y="-150" width="1400" height="600" fill="{WATER}"/>'
            f'<path d="M-700 -150 q50 -24 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" stroke="{WHT}" stroke-width="12" fill="none"/>'
            + weed(-560, 420, 300) + weed(540, 420, 260) + '</g>')
    t = f'<g id="{pid}-t">{at(-64, -16, fish(pid + "-tf", "#c9d6e8", "#8fa3bf", "#eef3fa", parts=False), .85, 35)}</g>'
    bub = f'<g id="{pid}-bub" opacity="0"><circle cx="-300" cy="-150" r="46" fill="{WHT}" fill-opacity=".8" stroke="{WLINE}" stroke-width="8"/><circle cx="-314" cy="-166" r="12" fill="{WHT}"/></g>'
    edge = f'<rect x="-700" y="-400" width="1400" height="800" rx="60" fill="none" stroke="{NAVY}" stroke-width="16"/>'
    return f'<g id="{pid}">{clip}{back}{t}{bub}{edge}{at(-280, -120, ring(pid + "-g0", 120))}</g>'


# ================================================================== the place: a park pond, cut away
def bg_gpond(p):
    """A sunny park pond seen from its grassy bank: the bank on the left (Gizmo stands on it, x up to about 850), the pond on the right with its
    surface at y 760; below the surface the water is cut away, with fish, weeds and pebbles."""
    far = (_grad(f"{p}s", B2, "#bfe6ff") + f'<rect x="-600" y="-900" width="3120" height="1700" fill="url(#{p}s)"/>'
           + f'<ellipse cx="300" cy="140" rx="120" ry="38" fill="#fff"/><ellipse cx="380" cy="116" rx="76" ry="34" fill="#fff"/><ellipse cx="1500" cy="80" rx="110" ry="34" fill="#fff" opacity=".9"/>'
           + f'<path d="M-600 620 C-100 520 500 560 1000 580 S1900 520 2520 580 V800 H-600Z" fill="#8fd08a"/>')
    tree = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="170" rx="12" fill="#8a5a32"/>'
                            f'<circle cx="0" cy="-230" r="120" fill="#4fae4a"/><circle cx="-80" cy="-180" r="80" fill="#5fbf5a"/><circle cx="80" cy="-190" r="86" fill="#57b552"/></g>')
    reeds = "".join(f'<g transform="translate({x} 770)"><path d="M0 0 V-170" stroke="{WEEDD}" stroke-width="10"/><rect x="-11" y="-200" width="22" height="70" rx="11" fill="#8a5a32"/></g>'
                    for x in (880, 920, 2380, 2430))
    mid = (f'<path d="M-600 700 C200 660 900 690 1500 670 S2200 680 2520 680 V900 H-600Z" fill="#6cc070"/>'
           + tree(-300, 710, 1.0) + tree(120, 700, .8) + tree(2300, 700, .85) + reeds)
    fishes = (at(1250, 1000, fish(p + "pf1", parts=False), .3) + at(1900, 1150, fish(p + "pf2", "#ffd23f", "#e0a91c", "#fff0a0", parts=False), .26, 0)
              + at(1600, 1320, fish(p + "pf3", "#ff7aa2", "#d2507a", "#ffc0d4", parts=False), .22))
    near = (f'<rect x="-600" y="780" width="3120" height="1300" fill="#5fb85f"/>'
            f'<path d="M940 760 H2520 V2100 H1100 C1000 1500 960 1000 940 760Z" fill="{WATER}"/>'
            f'<path d="M1000 1300 H2520 V2100 H1100Z" fill="{WATERD}" opacity=".35"/>'
            f'<path d="M940 760 q40 -16 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="{WHT}" stroke-width="10" fill="none"/>'
            f'<path d="M940 760 C960 1000 1000 1500 1100 2100" stroke="#3f8f43" stroke-width="16" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="770" rx="70" ry="20" fill="{WEED}" stroke="{WEEDD}" stroke-width="6"/>' for x in (1350, 2050))
            + weed(1120, 1500, 380) + weed(1780, 1500, 300) + weed(2300, 1500, 420) + fishes
            + bubbles(((1330, 900, 16), (1310, 850, 11), (1960, 1060, 14)))
            + "".join(_flower(x, y, .8, c) for x, y, c in ((-350, 1150, "#ff7aa2"), (60, 1170, "#ffd23f"), (640, 1160, ACC)))
            + "".join(f'<path d="M{x} 1200 l-8 -34 M{x + 10} 1200 l2 -40 M{x + 20} 1200 l12 -30" stroke="#3f9e3c" stroke-width="7" stroke-linecap="round"/>' for x in range(-560, 860, 110)))
    return far, mid, near


art.BG.update({"gpond": bg_gpond})
art.PLACE.update({"gpond": "the park pond"})
