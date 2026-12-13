"""Pictures for za_ep53 "Who Is Zooming Across the Savanna?" (Savanna week, Dec 13 2026). One new rig (a cheetah), new props and boards.
No character, place or older prop is drawn differently (Tumble is art2's calf, Milo art.py's; the savanna places are art2's / art_za_ep21's /
art_za_ep47's; the giraffe and the zebras are art_zc_ep11's).

Looks read on Dec 13 2026 (quotes in episodes/za_ep53.py): "solid black round or oval spots" on "yellow or tan short, coarse fur"
(Smithsonian's National Zoo), "A black tear mark runs from the inner corner of each eye down to the mouth" (Smithsonian), "Bold black stripes
streak like tears from the inner corners of their eyes down to both sides of their mouths" (National Geographic Kids), the tail's "rings"
(National Geographic Kids), "The flattened tip of the tail" (SeaWorld). So: a slim golden cat with long legs, small round head, small ears,
solid black spots, a black tear line from each eye to the mouth, a long spotted tail with dark rings and a white tip. Cartoon choices (not from a
page): the big round eye, the smile, the exact shades, the light belly.

Kind (rig; side view facing right, feet at y = 0, about 545 tall to the ear tips, about 790 long with the tail):
  "cheetah"   parts: -neck (head, ears, muzzle, tear line), -jaw, -eye, -brow, -smile / -frown, -tear (the near tear line), -tail (round -236 -330),
              -fl -fl2 -bl -bl2 (legs, round x, -300).
Props (drawn IN FRONT of the actors):
  blur(p), blur_l(p)  the golden spotty blur (blur_l runs to the left) that zooms past: a long streak with black spots and speed lines, about 640 wide and 250 tall, anchored
                  at its bottom middle; parts -a -b -c (streak pieces), -sl (speed lines).
  grasswind(p)    three curly gusts of wind with grass bits, about 900 wide, anchored at its middle; part -in.
  speedboard(p)   board drawing: a cheetah running flat out along a ground line, speed lines behind it (parts -ch, -sl); about 1400 wide,
                  anchored at the ground line middle.
  faceboard(p)    picture board 1300 x 760, anchored at its middle: a big cheetah face from the front; the two tear lines (parts -tl, -tr).
  turnboard(p)    board drawing: a cheetah running round a curve (curved arrow, part -arr), its long tail out to the side (part -tail); about
                  1400 wide, anchored at the ground line middle.
  cheetah_thumb(p)  the thumbnail drawing: the cheetah running flat out, speed lines behind it.
"""
import random
import art, art2, kit
from art import eye, INK

CH = {"fill": "#f2bd4e", "far": "#d9a43c", "light": "#fbecc8", "spot": "#2a1f16", "line": "#5a3a14", "nose": "#3a2a22", "muzzle": "#fff4dc",
      "ear": "#2a1f16", "iris": "#a8661c", "tear": "#1f1712"}


def _ol(shapes, ln, w=8): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def _spots(r, box, n, rad=(9, 15), col=CH["spot"]):
    x0, x1, y0, y1 = box
    return "".join(f'<ellipse cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" rx="{r.uniform(*rad):.0f}" ry="{r.uniform(rad[0] * .8, rad[1] * .9):.0f}" fill="{col}"/>'
                   for _ in range(n))


BODY_D = ("M-240 -320 C-240 -372 -140 -384 -20 -372 C80 -384 168 -394 210 -344 C232 -304 204 -262 150 -252 "
          "C60 -240 -20 -264 -100 -264 C-180 -258 -240 -272 -240 -320Z")
TAIL_D = "M-236 -330 C-320 -312 -380 -232 -380 -150 C-380 -110 -362 -92 -338 -102"
NECK_D = "M170 -350 C220 -390 260 -420 296 -446"


def cheetah(pid, c=CH, run=False, seed=53):
    ln = c["line"]; r = random.Random(seed)
    LEGS = {"fl": 150, "fl2": 112, "bl": -170, "bl2": -206}
    ROT = {"fl": -42, "fl2": -22, "bl": 44, "bl2": 26} if run else {}

    def leg(name):
        x = LEGS[name]; far = name.endswith("2"); col = c["far"] if far else c["fill"]
        shp = f'<rect x="{x - 21}" y="-306" width="42" height="296" rx="19"/><ellipse cx="{x + 10}" cy="-12" rx="31" ry="16"/>'
        rr = random.Random(seed + x)
        sp = _spots(rr, (x - 12, x + 12, -280, -60), 6, (6, 9), c["spot"] if not far else "#4a3624")
        rot = f' transform="rotate({ROT[name]} {x} -300)"' if name in ROT else ""
        return (f'<g id="{pid}-{name}"{rot}>{_ol(shp, ln, 6)}<rect x="{x - 21}" y="-306" width="42" height="296" rx="19" fill="{col}"/>'
                f'<ellipse cx="{x + 10}" cy="-12" rx="31" ry="16" fill="{col}"/>{sp}</g>')
    tail = (f'<g id="{pid}-tail"><path d="{TAIL_D}" stroke="{ln}" stroke-width="46" fill="none" stroke-linecap="round"/>'
            f'<path d="{TAIL_D}" stroke="{c["fill"]}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c["spot"]}"/>' for x, y in ((-270, -322), (-306, -302), (-336, -276), (-358, -244)))
            + "".join(f'<path d="M{x - 17} {y} h34" stroke="{c["spot"]}" stroke-width="13" stroke-linecap="round"/>' for x, y in ((-376, -200), (-380, -170), (-378, -140)))
            + f'<circle cx="-342" cy="-103" r="15" fill="#fffaf0"/></g>')
    clip = f'<clipPath id="{pid}-bc"><path d="{BODY_D}"/></clipPath>'
    body = (_ol(f'<path d="{BODY_D}"/>', ln, 8) + clip + f'<g clip-path="url(#{pid}-bc)"><path d="{BODY_D}" fill="{c["fill"]}"/>'
            f'<path d="M210 -300 C200 -262 160 -250 150 -252 C60 -240 -20 -264 -100 -264 C-180 -258 -240 -272 -240 -300 L-240 -240 L210 -240Z" fill="{c["light"]}"/>'
            + _spots(r, (-230, 200, -372, -280), 34) + '</g>')
    head_d = '<ellipse cx="312" cy="-462" rx="74" ry="62"/>'
    ears = '<circle cx="270" cy="-514" r="22"/><circle cx="318" cy="-524" r="21"/>'
    neck = (f'<g id="{pid}-neck">' + _ol(f'<path d="{NECK_D}" fill="none" stroke-width="{104 + 16}" stroke-linecap="round"/>{head_d}{ears}', ln, 7)
            + f'<path d="{NECK_D}" fill="none" stroke="{c["fill"]}" stroke-width="104" stroke-linecap="round"/>'
            f'<g fill="{c["ear"]}">{ears}</g><circle cx="270" cy="-512" r="10" fill="{c["fill"]}"/><circle cx="318" cy="-522" r="10" fill="{c["fill"]}"/>'
            f'<g fill="{c["fill"]}">{head_d}</g>'
            + _spots(random.Random(seed + 7), (180, 270, -430, -370), 7, (7, 11))
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["spot"]}"/>' for x, y in ((276, -490), (296, -500), (262, -470), (284, -476)))
            + f'<ellipse cx="362" cy="-432" rx="40" ry="28" fill="{c["muzzle"]}"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M352 -412 q18 12 36 0 q-4 18 -18 20 q-14 0 -18 -20Z" fill="#c9667d" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>'
            f'<path d="M380 -452 q12 -6 22 2 q-2 12 -12 14 q-10 -2 -10 -16Z" fill="{c["nose"]}"/>'
            f'<path id="{pid}-tear" d="M340 -456 C346 -440 352 -428 358 -414" stroke="{c["tear"]}" stroke-width="11" fill="none" stroke-linecap="round"/>'
            + art2._mouth(pid, 372, -412, 30, ln, 5)
            + eye(f"{pid}-eye", 330, -472, 19, iris=c["iris"], lid=c["fill"]) + art2._brow(pid, 330, -500, 30, ln, 6) + '</g>')
    sh = '<ellipse cx="0" cy="4" rx="250" ry="16" fill="#000" opacity=".13"/>'
    return (f'<g id="{pid}">{sh}<g id="{pid}-all">{tail}<g>{leg("bl2")}{leg("fl2")}</g>{body}{leg("bl")}{leg("fl")}{neck}</g></g>')


art2.RIGS["cheetah"] = dict(build=lambda p: cheetah(p), neck="190 -360", tail="-236 -330", ear=None,
                            legs={"fl": 150, "bl": -170, "fl2": 112, "bl2": -206}, hip=-300, jaw=("y", 8), eyes=["eye"], brows=["brow"])
kit.PT["cheetah"] = {"head": (312, -462), "eye": (330, -472), "body": (0, -320), "top": (300, -545), "legs": (0, -150), "feet": (0, 0),
                     "all": (60, -300), "tail": (-360, -200)}
kit.BOX["cheetah"] = (-395, 410, -548)


# ------------------------------------------------------------------ props
def blur(p, col="#f2bd4e", line="#d99a2a", flip=False):
    """flip=True: the same blur running to the LEFT (speed lines behind it on the right)."""
    r = random.Random(7)

    def piece(n, x0, x1, h, y):
        sp = "".join(f'<circle cx="{r.uniform(x0 + 30, x1 - 30):.0f}" cy="{r.uniform(y - h / 2 + 22, y + h / 2 - 22):.0f}" r="{r.uniform(9, 15):.0f}" fill="#2a1f16"/>' for _ in range(7))
        return (f'<g id="{p}-{n}"><rect x="{x0}" y="{y - h / 2}" width="{x1 - x0}" height="{h}" rx="{h / 2}" fill="{col}" stroke="{line}" stroke-width="7" opacity=".95"/>{sp}</g>')
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#fff6dc" stroke-width="16" stroke-linecap="round"/>' for x, y, w in ((-330, -200, 170), (-350, -120, 220), (-320, -50, 160)))
    inner = f'<g id="{p}-sl">{sl}</g>' + piece("c", -300, -120, 70, -110) + piece("b", -200, 60, 110, -130) + piece("a", -40, 300, 150, -125)
    return f'<g id="{p}"><g transform="scale(-1 1)">{inner}</g></g>' if flip else f'<g id="{p}">{inner}</g>'


def blur_l(p): return blur(p, flip=True)


def grasswind(p):
    lines = "".join(f'<path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#9cc46a" stroke-width="22" fill="none" stroke-linecap="round"/>'
                    f'<path d="M{x} {y} C{x + 140} {y - 40} {x + 280} {y + 40} {x + 420} {y} c60 -20 70 -80 20 -86 c-40 -4 -50 40 -16 50" stroke="#f4fbe6" stroke-width="10" fill="none" stroke-linecap="round"/>'
                    for x, y in ((-350, -90), (-300, 20), (-380, 120)))
    bits = "".join(f'<path d="M{x} {y} q14 -22 30 -30 q-6 22 -30 30Z" fill="#c9a84a" stroke="#8a6a20" stroke-width="4"/>' for x, y in ((-200, -40), (40, 70), (200, -120), (-80, 160), (260, 40)))
    return f'<g id="{p}"><g id="{p}-in"><g opacity=".92">{lines}</g>{bits}</g></g>'


def speedboard(p):
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#ffb85c" stroke-width="22" stroke-linecap="round"/>' for x, y, w in ((-380, -330, 220), (-410, -230, 300), (-370, -130, 200)))
    ch = f'<g id="{p}-ch"><g transform="translate(40 0) scale(.85)">{cheetah(p + "c", run=True)}</g></g>'
    return f'<g id="{p}"><path d="M-700 6 H700" stroke="#c9a84a" stroke-width="22" stroke-linecap="round"/><g id="{p}-sl">{sl}</g>{ch}</g>'


def faceboard(p):
    W, H = 1300, 760; c = CH; ln = c["line"]
    bg = f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" rx="44" fill="#fff3c9" stroke="{INK}" stroke-width="10"/>'
    face = ('<ellipse cx="0" cy="20" rx="300" ry="260"/><circle cx="-220" cy="-200" r="70"/><circle cx="220" cy="-200" r="70"/>')
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c["spot"]}"/>' for x, y, rr in
                    ((-150, -150, 12), (-90, -190, 11), (0, -205, 12), (90, -190, 11), (150, -150, 12), (-40, -150, 9), (40, -150, 9), (-230, -40, 12), (230, -40, 12), (-250, 40, 10), (250, 40, 10)))
    eyes = eye(p + "-el", -110, -50, 52, iris=c["iris"], lid=c["fill"]) + eye(p + "-er", 110, -50, 52, iris=c["iris"], lid=c["fill"])
    tl = f'<path id="{p}-tl" d="M-80 -6 C-76 40 -64 90 -50 140" stroke="{c["tear"]}" stroke-width="26" fill="none" stroke-linecap="round"/>'
    tr = f'<path id="{p}-tr" d="M80 -6 C76 40 64 90 50 140" stroke="{c["tear"]}" stroke-width="26" fill="none" stroke-linecap="round"/>'
    muz = (f'<ellipse cx="0" cy="150" rx="120" ry="80" fill="{c["muzzle"]}"/><path d="M-36 96 q36 -14 72 0 q-10 34 -36 40 q-26 -6 -36 -40Z" fill="{c["nose"]}"/>'
           f'<path d="M-50 170 q25 26 50 0 q25 26 50 0" stroke="{ln}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return (f'<g id="{p}">{bg}{_ol(face, ln, 9)}<g fill="{c["ear"]}"><circle cx="-220" cy="-200" r="70"/><circle cx="220" cy="-200" r="70"/></g>'
            f'<circle cx="-220" cy="-196" r="34" fill="{c["fill"]}"/><circle cx="220" cy="-196" r="34" fill="{c["fill"]}"/>'
            f'<ellipse cx="0" cy="20" rx="300" ry="260" fill="{c["fill"]}"/>{spots}{muz}{eyes}{tl}{tr}</g>')


def turnboard(p):
    arr = (f'<g id="{p}-arr"><path d="M-560 -60 C-300 -360 300 -360 520 -120" stroke="#ff7a2a" stroke-width="24" fill="none" stroke-linecap="round" stroke-dasharray="4 40"/>'
           f'<path d="M470 -170 L530 -110 L450 -96" stroke="#ff7a2a" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    ch = f'<g transform="translate(-40 0) scale(.78)">{cheetah(p + "c", run=True)}</g>'
    tail = (f'<g id="{p}-tail"><path d="M-330 -250 C-420 -240 -500 -280 -560 -340" stroke="#3aa0ff" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="2 26"/></g>')
    return f'<g id="{p}"><path d="M-700 6 H700" stroke="#c9a84a" stroke-width="22" stroke-linecap="round"/>{arr}{ch}{tail}</g>'


def cheetah_thumb(p):
    sl = "".join(f'<path d="M{x} {y} h-{w}" stroke="#fff6dc" stroke-width="26" stroke-linecap="round" opacity=".9"/>' for x, y, w in ((-430, -380, 260), (-470, -280, 340), (-430, -170, 240)))
    return f'<g id="{p}">{sl}{cheetah(p + "c", run=True)}</g>'
