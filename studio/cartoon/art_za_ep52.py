"""Pictures for za_ep52 "Who Is Racing Along the Desert Road?" (Desert week, Dec 12 2026). One new rig (a greater roadrunner), one new
place (a sandy dirt road across the desert), new props and boards. No character, place or older prop is drawn differently (Sandy is art.py's
calf, Mama art.py's camel, Milo art.py's; hotdunes / cactusspot are art_za_ep27's, rocky is art_za_ep23's).

Looks read on Dec 12 2026 (quotes in episodes/za_ep52.py): "a bushy blue-black crest" (All About Birds), "reveal a bright orange patch of skin
behind the eye" (All About Birds, life history), "long tail" (Audubon, All About Birds), "two toes pointing forward and two backward",
"X-shaped footprint" (All About Birds, National Geographic), "Their long green and purple tail feathers" (National Geographic), "a white edging
along the tail" (NPS, stored copy). So: a streaky brown-and-white bird, a dark crest that goes up and down, an orange patch behind the eye, a
long dark tail with white tips, long legs, feet with two toes forward and two back. Cartoon choices (not from a page): the big round eye, the
smile, the exact shades, the light belly.

Kind (rig; side view facing right, feet at y = 0, about 470 tall with the tail up, about 760 long):
  "roadrunner"   parts: -neck (head, beak, crest), -crest (the crest feathers: rotate round 128 -430 to raise them), -jaw (the lower beak),
                 -eye, -brow, -smile / -frown, -wing, -tail (round -150 -250), -fl (near leg), -fl2 (far leg) (round x, -200).
Props (drawn IN FRONT of the actors):
  dust(p)        a big running dust cloud, about 560 wide and 330 tall, anchored at its bottom middle; parts -a -b -c (puff groups), -sl (speed lines).
  xprint(p)      one X-shaped footprint on the sand seen from above and a little flattened, about 120 wide; anchored at its middle.
  xtrack(p)      a row of 6 X footprints along the ground, 1200 long from x 0 to the right; parts -k0 .. -k5 (one per print).
  tumbleweed(p)  a dry tangled ball, about 260 across, anchored at its bottom; part -in (turns).
  lizard(p)      a round desert rock with a little lizard resting on its top in the sun, about 300 wide; parts -lz (the lizard), -leye (its eye).
  sandwind(p)    three curly gusts of wind with sand bits, about 900 wide, anchored at its middle; part -in.
  runboard(p)    board drawing: a roadrunner running along a ground line with speed lines behind it (parts -rr, -sl); about 1300 wide, anchored at
                 the ground line middle.
  flyboard(p)    board drawing: left, a post with a roadrunner gliding down from it, a short arrow (part -fly); right, a roadrunner running with a
                 long arrow (part -run); about 1500 wide, anchored at the ground line middle.
  toeboard(p)    picture board 1300 x 760, anchored at its middle: a big X footprint on the sand; the two front toes (part -front, green) and the
                 two back toes (part -back, orange) light up.
  roadrunner_thumb(p)  the thumbnail drawing: the roadrunner mid-stride, dust behind it.
Place: "desertroad"  a sandy dirt road across the desert, far red mesas, a saguaro, little cacti; actors stand on the road at y 935.
"""
import art, art2, kit
from art import eye, INK
import art_za_ep27 as A27

RR = {"body": "#9a7350", "dark": "#5a3f2a", "light": "#f4ead8", "spot": "#fbf6ec", "streak": "#3f2c1e", "crest": "#26283e", "crest2": "#3b4066",
      "tail": "#3a3a44", "tail2": "#4f5c4a", "leg": "#8f97a8", "leg2": "#6f7688", "beak": "#2e2e36", "patch": "#ff8a3a", "line": "#2a1c12"}


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _foot(x, col, ln):
    """two toes forward and two back (the X foot), seen from the side: two thin toes ahead, two behind."""
    t = (f'<path d="M{x} -6 L{x + 62} -2 M{x} -6 L{x + 44} 6 M{x} -6 L{x - 52} -2 M{x} -6 L{x - 36} 6" stroke="{ln}" stroke-width="17" stroke-linecap="round" fill="none"/>'
         f'<path d="M{x} -6 L{x + 62} -2 M{x} -6 L{x + 44} 6 M{x} -6 L{x - 52} -2 M{x} -6 L{x - 36} 6" stroke="{col}" stroke-width="8" stroke-linecap="round" fill="none"/>')
    return t


def roadrunner(pid, c=RR, wings=False):
    ln = c["line"]

    def leg(x, far, name):
        col = c["leg2"] if far else c["leg"]
        shank = f'<path d="M{x} -212 L{x - 6} -110 L{x + 4} -8" stroke="{ln}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        shank2 = f'<path d="M{x} -212 L{x - 6} -110 L{x + 4} -8" stroke="{col}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        return f'<g id="{pid}-{name}">{shank}{shank2}{_foot(x + 4, col, ln)}</g>'
    tail_d = "M-120 -268 C-210 -320 -330 -400 -420 -452 C-440 -462 -458 -440 -444 -424 C-360 -350 -240 -280 -140 -224Z"
    tail = (f'<g id="{pid}-tail">{_ol(f"<path d=\"{tail_d}\"/>", ln, 7)}<path d="{tail_d}" fill="{c["tail"]}"/>'
            f'<path d="M-160 -270 C-250 -324 -340 -384 -420 -436" stroke="{c["tail2"]}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-444 -424 C-430 -410 -410 -404 -398 -420 M-446 -452 C-430 -462 -414 -452 -404 -440" stroke="{c["spot"]}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    body_d = "M-170 -250 C-160 -310 -60 -340 40 -330 C120 -322 170 -300 176 -262 C180 -226 130 -196 40 -190 C-60 -184 -150 -196 -170 -250Z"
    streaks = "".join(f'<path d="M{x} {y} l18 -12" stroke="{c["streak"]}" stroke-width="9" stroke-linecap="round"/>'
                      for x, y in ((-120, -280), (-80, -300), (-40, -312), (0, -316), (-100, -250), (-60, -266), (-20, -276), (20, -290), (60, -300)))
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c["spot"]}"/>' for x, y in ((-110, -296), (-70, -314), (-30, -322), (-90, -268), (-50, -284), (-10, -296), (30, -306)))
    body = (_ol(f'<path d="{body_d}"/>', ln, 8) + f'<path d="{body_d}" fill="{c["body"]}"/>'
            f'<path d="M-140 -214 C-60 -194 60 -190 150 -232 C170 -220 140 -196 40 -190 C-60 -184 -130 -194 -140 -214Z" fill="{c["light"]}"/>'
            f'<path d="M60 -320 C130 -310 176 -284 172 -246 C150 -230 110 -226 70 -240Z" fill="{c["light"]}"/>' + streaks + spots)
    if wings:
        wing_d = "M-40 -300 C-80 -420 -210 -500 -330 -520 C-250 -470 -200 -420 -170 -370 C-230 -380 -270 -370 -300 -350 C-200 -320 -110 -300 -40 -300Z"
        wing = (f'<g id="{pid}-wing">{_ol(f"<path d=\"{wing_d}\"/>", ln, 7)}<path d="{wing_d}" fill="{c["dark"]}"/>'
                f'<path d="M-60 -320 C-120 -400 -200 -450 -290 -490" stroke="{c["spot"]}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    else:
        wing_d = "M-130 -268 C-90 -306 20 -312 80 -284 C40 -250 -40 -236 -130 -268Z"
        wing = (f'<g id="{pid}-wing">{_ol(f"<path d=\"{wing_d}\"/>", ln, 6)}<path d="{wing_d}" fill="{c["dark"]}"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c["spot"]}"/>' for x, y in ((-80, -276), (-40, -284), (0, -286), (40, -282)))
                + '</g>')
    neck_d = "M90 -316 C110 -350 130 -380 150 -400 L196 -380 C180 -350 170 -320 160 -286Z"
    head = '<circle cx="180" cy="-412" r="50"/>'
    beak_up = "M218 -428 C270 -428 320 -414 350 -402 C320 -396 270 -398 222 -400Z"
    beak_lo = "M222 -402 C268 -400 310 -398 338 -400 C306 -388 262 -384 226 -388Z"
    crest_d = "M132 -440 C110 -490 120 -520 134 -536 C140 -508 150 -496 160 -488 C160 -520 174 -544 190 -552 C186 -520 190 -500 198 -486 C206 -508 222 -520 238 -522 C224 -500 214 -476 206 -456Z"
    crest = (f'<g id="{pid}-crest">{_ol(f"<path d=\"{crest_d}\"/>", ln, 6)}<path d="{crest_d}" fill="{c["crest"]}"/>'
             f'<path d="M140 -470 C136 -496 140 -514 146 -522 M176 -480 C176 -508 182 -526 188 -534" stroke="{c["crest2"]}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    neck = (f'<g id="{pid}-neck">{crest}' + _ol(f'<path d="{neck_d}"/>{head}<path d="{beak_up}"/>', ln, 7)
            + f'<path d="{neck_d}" fill="{c["body"]}"/><path d="M160 -286 C170 -320 178 -350 192 -378 L176 -384 C160 -350 150 -320 136 -296Z" fill="{c["light"]}"/>'
            f'<g fill="{c["body"]}">{head}</g>'
            + "".join(f'<path d="M{x} {y} l14 -10" stroke="{c["streak"]}" stroke-width="7" stroke-linecap="round"/>' for x, y in ((140, -436), (156, -446), (128, -414), (104, -352), (120, -372)))
            + f'<path d="M150 -386 C170 -372 200 -372 222 -386" stroke="{c["light"]}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<g id="{pid}-jaw">{_ol(f"<path d=\"{beak_lo}\"/>", ln, 4)}<path d="{beak_lo}" fill="{c["beak"]}"/></g>'
            f'<path d="{beak_up}" fill="{c["beak"]}"/><path d="M232 -420 C262 -420 290 -414 310 -408" stroke="#5c5c68" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="166" cy="-404" rx="16" ry="10" fill="{c["patch"]}" transform="rotate(-20 166 -404)"/>'
            + art2._mouth(pid, 250, -396, 1, ln, 1).replace('stroke-width="1"', 'stroke-width="0"')
            + eye(f"{pid}-eye", 196, -420, 20, lid=c["body"]) + art2._brow(pid, 198, -450, 28, ln, 6) + '</g>')
    sh = '<ellipse cx="0" cy="4" rx="190" ry="14" fill="#000" opacity=".13"/>'
    return f'<g id="{pid}">{sh}<g id="{pid}-all">{leg(-10, True, "fl2")}{tail}{body}{wing}{leg(30, False, "fl")}{neck}</g></g>'


art2.RIGS["roadrunner"] = dict(build=lambda p: roadrunner(p), neck="150 -320", tail="-140 -250", ear=None, legs={"fl": 30, "fl2": -10}, hip=-212,
                               jaw=("y", 5), eyes=["eye"], brows=["brow"])
kit.PT["roadrunner"] = {"head": (190, -420), "eye": (196, -420), "body": (0, -260), "top": (180, -520), "beak": (300, -404), "tail": (-330, -380),
                        "legs": (10, -100), "feet": (0, 0), "all": (0, -260)}
kit.BOX["roadrunner"] = (-460, 360, -552)


# ------------------------------------------------------------------ place
def bg_desertroad(p):
    far = (art._sky(p, "#9fdcff", "#fff0c8", y0=-1900, y1=1100) + art._cloud(p + "c1", 1480, 150, .7) + art._cloud(p + "c2", 300, 110, .5)
           + '<path d="M-500 640 L-500 520 L-80 520 L-40 470 L240 470 L280 520 L420 640Z" fill="#d98b6a"/>'
           + '<path d="M1300 640 L1360 500 L1700 500 L1740 450 L1960 450 L2000 520 L2420 520 L2420 640Z" fill="#cf7f62"/>'
           + '<path d="M-40 470 L240 470 L232 486 L-32 486Z M1740 450 L1960 450 L1954 466 L1746 466Z" fill="#e8a888" opacity=".8"/>'
           + art._dune(620, 26, "#f4d39c", 521))
    mid = (art._dune(720, 34, "#efc283", 523) + art._cactus(1640, 730, .5) + art._cactus(260, 740, .42)
           + f'<g transform="translate(1180 760) scale(.36)">{A27.saguaro(p + "sg")}</g>')
    road = ('<path d="M-500 870 C200 856 900 884 1500 866 C1900 856 2200 870 2420 866 L2420 1012 C2000 1020 1400 1004 900 1016 C400 1024 0 1006 -500 1014Z" fill="#f1d6a4"/>'
            '<path d="M-500 870 C200 856 900 884 1500 866 C1900 856 2200 870 2420 866" stroke="#d6a868" stroke-width="10" fill="none"/>'
            '<path d="M-500 1014 C0 1006 400 1024 900 1016 C1400 1004 2000 1020 2420 1012" stroke="#d6a868" stroke-width="10" fill="none"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="#c9a070" opacity=".7"/>' for x, y, r in
                      ((120, 990, 9), (420, 900, 7), (760, 996, 8), (1080, 896, 6), (1380, 992, 9), (1720, 900, 7), (1980, 990, 8))))
    near = A27._ground(860, "#e4a456", 525) + road + "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="6" fill="#d18f48" opacity=".6"/>' for x, y, w in ((260, 1060, 90), (1100, 1070, 120), (1700, 1056, 80)))
    return far, mid, near


art.BG.update({"desertroad": bg_desertroad})
art.PLACE.update({"desertroad": "the desert road"})


# ------------------------------------------------------------------ props
def dust(p, col="#f3d7a2", line="#d9a854"):
    def blob(n, pts):
        return f'<g id="{p}-{n}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{line}" stroke-width="7"/>' for x, y, r in pts) + '</g>'
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#fff6dc" stroke-width="16" stroke-linecap="round"/>' for x, y, w in ((-300, -250, 160), (-320, -160, 200), (-290, -70, 150)))
    return (f'<g id="{p}"><g id="{p}-sl">{sl}</g>' + blob("c", ((-220, -110, 70), (-250, -200, 50), (-180, -40, 46)))
            + blob("b", ((-120, -180, 90), (-60, -90, 84), (-150, -60, 60)))
            + blob("a", ((40, -150, 110), (110, -70, 76), (0, -60, 70), (60, -250, 64), (170, -170, 60))) + '</g>')


def _x(col="#b07a40", w=14):
    return (f'<path d="M0 0 L46 -22 M0 0 L40 22 M0 0 L-42 -20 M0 0 L-46 20" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<circle r="{w * .8:.0f}" fill="{col}"/>')


def xprint(p):
    return f'<g id="{p}"><g transform="scale(1 .62)"><ellipse rx="70" ry="44" fill="#d9a868" opacity=".35"/>{_x()}</g></g>'


def xtrack(p, n=6, step=200):
    return f'<g id="{p}">' + "".join(f'<g id="{p}-k{k}" transform="translate({k * step} {(-14 if k % 2 else 14)}) scale(1 .62)">{_x()}</g>' for k in range(n)) + '</g>'


def tumbleweed(p):
    import random
    r = random.Random(52)
    curls = "".join(f'<path d="M{r.uniform(-90, 90):.0f} {r.uniform(-90, 90):.0f} C{r.uniform(-130, 130):.0f} {r.uniform(-130, 130):.0f} {r.uniform(-130, 130):.0f} {r.uniform(-130, 130):.0f} {r.uniform(-90, 90):.0f} {r.uniform(-90, 90):.0f}" '
                    f'stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
                    for col, w in (("#6a4a26", 16), ("#a8783e", 9)) for _ in range(16))
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="120" ry="12" fill="#000" opacity=".13"/><g transform="translate(0 -130)"><g id="{p}-in">'
            f'<circle r="124" fill="#c99a5a" opacity=".35"/><circle r="124" fill="none" stroke="#6a4a26" stroke-width="12"/>{curls}</g></g></g>')


def lizard(p):
    rock = A27._rock(0, 0, 1.25)
    lz = (f'<g id="{p}-lz" transform="translate(0 -150)">'
          f'<path d="M-150 -8 C-110 -30 -60 -28 -20 -22 C20 -30 60 -32 90 -18 C110 -10 110 6 90 8 C60 12 20 8 -20 6 C-60 10 -110 10 -150 -8Z" fill="#c9b04a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M-150 -8 C-200 -20 -240 -14 -270 2" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
          f'<path d="M-150 -8 C-200 -20 -240 -14 -270 2" stroke="#c9b04a" stroke-width="8" fill="none" stroke-linecap="round"/>'
          f'<path d="M-80 4 l-14 18 M-10 6 l-10 18 M40 6 l14 18" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
          + "".join(f'<circle cx="{x}" cy="-14" r="6" fill="#a8902e"/>' for x in (-100, -60, -20, 20))
          + f'<circle id="{p}-leye" cx="70" cy="-14" r="7" fill="{INK}"/><path d="M84 -2 q10 4 18 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="170" ry="14" fill="#000" opacity=".13"/>{rock}{lz}</g>'


def sandwind(p):
    lines = "".join(f'<path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#d9a854" stroke-width="22" fill="none" stroke-linecap="round"/>'
                    f'<path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#fff4dc" stroke-width="10" fill="none" stroke-linecap="round"/>'
                    for x, y in ((-350, -90), (-300, 20), (-380, 120)))
    bits = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f0c878" stroke="#d9a854" stroke-width="4"/>' for x, y, r in ((-200, -40, 12), (40, 70, 10), (200, -120, 9), (-80, 160, 11), (260, 40, 8)))
    return f'<g id="{p}"><g id="{p}-in"><g opacity=".92">{lines}</g>{bits}</g></g>'


def runboard(p):
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#ffb85c" stroke-width="22" stroke-linecap="round"/>' for x, y, w in ((-330, -330, 220), (-360, -230, 300), (-320, -130, 200)))
    rr = f'<g id="{p}-rr"><g transform="translate(60 0) scale(.9)">{roadrunner(p + "r")}</g></g>'
    return f'<g id="{p}"><path d="M-680 6 H680" stroke="#d6a868" stroke-width="22" stroke-linecap="round"/><g id="{p}-sl">{sl}</g>{rr}</g>'


def flyboard(p):
    post = f'<rect x="-640" y="-420" width="60" height="420" rx="14" fill="#a8743c" stroke="{INK}" stroke-width="9"/>'
    fly = (f'<g id="{p}-fly"><g transform="translate(-420 -170) rotate(14) scale(.5)">{roadrunner(p + "f", wings=True)}</g>'
           f'<path d="M-520 -330 C-470 -300 -420 -200 -380 -110" stroke="#3aa0ff" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="2 30"/></g>')
    run = (f'<g id="{p}-run"><g transform="translate(330 0) scale(.6)">{roadrunner(p + "u")}</g>'
           f'<path d="M-60 80 H640" stroke="#ff7a2a" stroke-width="22" stroke-linecap="round"/><path d="M600 46 L650 80 L600 114" stroke="#ff7a2a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g id="{p}"><path d="M-760 6 H760" stroke="#d6a868" stroke-width="22" stroke-linecap="round"/>{post}{fly}{run}</g>'


def toeboard(p):
    W, H = 1300, 760
    clip = f'<clipPath id="{p}cl"><rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44"/></clipPath>'
    sand = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#f1d6a4"/>' + "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="#d9b07a" opacity=".6"/>' for x, y, r in ((-520, -280, 14), (480, 260, 16), (-460, 240, 10), (520, -240, 12)))
    def toe(a, col, ln=INK):
        return (f'<g transform="rotate({a})"><path d="M30 0 H230" stroke="{ln}" stroke-width="78" stroke-linecap="round"/>'
                f'<path d="M30 0 H230" stroke="{col}" stroke-width="58" stroke-linecap="round"/></g>')
    front = f'<g id="{p}-front">{toe(-30, "#6cc04f")}{toe(30, "#6cc04f")}</g>'
    back = f'<g id="{p}-back">{toe(150, "#ff9a3c")}{toe(210, "#ff9a3c")}</g>'
    pad = f'<circle r="70" fill="#c9905a" stroke="{INK}" stroke-width="10"/>'
    arrow = (f'<path d="M260 -300 H470" stroke="#2f7fb8" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M430 -334 L478 -300 L430 -266" stroke="#2f7fb8" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    frame = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="none" stroke="{INK}" stroke-width="10"/>'
    return f'<g id="{p}"><defs>{clip}</defs><g clip-path="url(#{p}cl)">{sand}{arrow}<g transform="translate(-20 30)">{back}{front}{pad}</g></g>{frame}</g>'


def roadrunner_thumb(p):
    return (f'<g id="{p}"><g transform="translate(-520 0) scale(1.3)">{dust(p + "d")}</g>'
            f'<g transform="rotate(-6)">{roadrunner(p + "r")}</g></g>')
