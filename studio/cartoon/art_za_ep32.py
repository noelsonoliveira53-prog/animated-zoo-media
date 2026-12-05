"""Pictures for za_ep32 "Who Is Hiding in Mango's Tree?" (Dec 5 2026). New places, one new kind and new props only: no character, place or older
prop is drawn differently (Mango is art2's monkey; Milo is art.py's; jungle_path, figtree and the canopy are older places used as they are).

Places (every sky runs to y 1100 or further):
  "mangotree"  the green jungle (art2.bg_jungle) with more sky above and Mango's favourite tree on the right: a great trunk (x 1480-1700) and one
               strong branch reaching left. The branch's TOP line is BR_TOP(x) (about y 180 at the trunk, 205 at x 300); it is 60 thick.
               A sloth hangs under it with its anchor at y = BR_TOP(x) + 16. Actors on the ground stand at y 930.
  "treetop"    high in the same tree (art2.bg_canopy, the branch's top at y about 410-430) with more leaves above: Mango sits ON the branch
               (monkey at y 420), the sloth hangs UNDER it (anchor y 440).
Kind (registered into art2.RIGS, kit.PT, kit.BOX):
  "sloth"      Sunny the three-toed sloth, hanging under a branch by all four limbs, back down, head on the RIGHT turned to us: brown-grey fur with
               green patches (algae, Smithsonian's National Zoo: "blue-green algae grow" in the grooves of the fur), a cream face, the dark stripe
               through each eye, a small dark nose, a gentle smile. (0, 0) is the branch line where the claws hold; she hangs below it (y > 0).
               Parts: -body (breathes), -neck (the head: nods, looks), -arm (the near front arm: it lets go and waves, pivot 120 100),
               -eyeL -eyeR (-lid), -browL -browR, -jaw (opens with the voice), -smile / -frown, -shut (closed eyes, opacity 0: set it to 1 for
               asleep), -zz (little z's, opacity 0).
Props:
  leafscreen(p)  a bunch of big leaves on a stalk that hides part of the sloth (hook and first looks). Anchored at the stalk's top.
  zz(p)          three little z's rising. Anchored at the lowest one.
  slowboard(p)   picture board: a sloth on a branch, a dotted "slow" trail behind her and a little clock. About 900 wide, anchored at the middle.
  upsideboard(p) picture board: a sloth asleep upside down under a branch, a moon and stars. About 900 wide, anchored at the middle.
  furboard(p)    picture board: a big patch of sloth fur with green algae, a magnifying glass showing the tiny green plants (#<p>-lens). About
                 900 wide, anchored at the middle.
  leafpile(p)    a few green leaves (sloth food) on a big leaf. Anchored at the middle.
"""
import art, art2, kit
from art import eye, INK
from art2 import _ol, _leaf

FUR, FUR_D, FUR_L, FACE, MASK, LN, ALGAE, CLAW = "#9d9a6c", "#7f7c52", "#c4bf92", "#efe2c4", "#5a4232", "#4f3c2a", "#7fb04e", "#3b2c1e"
FONT = 'font-family="Fredoka, Nunito, sans-serif" font-weight="700"'


# ------------------------------------------------------------------ the sloth
def _limb(d, w=34):
    return f'<path d="{d}" stroke="{LN}" stroke-width="{w + 14}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{FUR}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def _claws(x):
    """three long curved claws hooked over the branch (the branch line is y = 0)"""
    return "".join(f'<path d="M{x + dx - 8} 6 C{x + dx - 8} -26 {x + dx + 18} -30 {x + dx + 20} -12" stroke="{CLAW}" stroke-width="9" fill="none" stroke-linecap="round"/>' for dx in (-14, 0, 14))


def sloth(pid):
    body_sh = '<ellipse cx="0" cy="150" rx="178" ry="106"/>'
    body = (f'<g id="{pid}-body">' + _ol(body_sh, LN, 7) + f'<ellipse cx="0" cy="150" rx="178" ry="106" fill="{FUR}"/>'
            f'<ellipse cx="10" cy="182" rx="128" ry="62" fill="{FUR_L}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{ALGAE}" opacity=".8" transform="rotate({r} {x} {y})"/>'
                      for x, y, rx, ry, r in ((-104, 112, 44, 22, -12), (36, 82, 50, 20, 4), (-30, 214, 42, 16, 6), (118, 158, 30, 16, -20), (-150, 176, 22, 14, 30)))
            + "".join(f'<path d="M{x} {y} q10 14 4 30" stroke="{FUR_D}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((-60, 120), (0, 150), (70, 120), (-120, 150), (90, 196)))
            + '</g>')
    far = _limb("M-60 92 C-64 50 -70 20 -70 0") + _claws(-70) + _limb("M64 84 C62 50 60 20 60 0") + _claws(60)
    hind = _limb("M-130 112 C-150 70 -152 30 -150 0") + _claws(-150)
    arm = f'<g id="{pid}-arm">{_limb("M120 104 C140 70 150 30 150 0")}{_claws(150)}</g>'
    hx, hy, hr = 210, 176, 90
    head_sh = f'<circle cx="{hx}" cy="{hy}" r="{hr}"/>'
    eL, eR = (hx - 30, hy - 8), (hx + 30, hy - 8)
    stripe = lambda x, y, r: f'<ellipse cx="{x}" cy="{y + 6}" rx="34" ry="18" fill="{MASK}" transform="rotate({r} {x} {y + 6})"/>'
    shut = (f'<g id="{pid}-shut" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="{MASK}"/><path d="M{x - 15} {y + 1} q15 12 30 0" stroke="#24180e" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in (eL, eR)) + '</g>')
    zz = (f'<g id="{pid}-zz" opacity="0" {FONT} fill="#ffffff" stroke="{INK}" stroke-width="5" paint-order="stroke">'
          f'<text x="{hx + 80}" y="{hy - 70}" font-size="56">z</text><text x="{hx + 120}" y="{hy - 120}" font-size="72">z</text><text x="{hx + 170}" y="{hy - 180}" font-size="90">Z</text></g>')
    head = (f'<g id="{pid}-neck">' + _ol(head_sh, LN, 7) + f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{FUR}"/>'
            f'<path d="M{hx - 60} {hy - 64} q14 -22 30 -10 q12 -24 32 -10 q16 -20 30 -2 q18 -14 26 8" stroke="{FUR_D}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{hx}" cy="{hy + 8}" rx="74" ry="62" fill="{FACE}"/>' + stripe(*eL, 22) + stripe(*eR, -22)
            + eye(f"{pid}-eyeL", *eL, 16, iris="#3a2a1a", lid=MASK) + eye(f"{pid}-eyeR", *eR, 16, iris="#3a2a1a", lid=MASK) + shut
            + f'<path id="{pid}-browL" d="M{eL[0] - 20} {eL[1] - 30} q20 -10 38 0" stroke="{LN}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + f'<path id="{pid}-browR" d="M{eR[0] + 20} {eR[1] - 30} q-20 -10 -38 0" stroke="{LN}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="{hx}" cy="{hy + 22}" rx="16" ry="11" fill="#2a1e14"/><ellipse cx="{hx - 5}" cy="{hy + 18}" rx="5" ry="3" fill="#fff" opacity=".6"/>'
            + f'<ellipse cx="{hx - 50}" cy="{hy + 30}" rx="13" ry="8" fill="#ff8fb1" opacity=".7"/><ellipse cx="{hx + 50}" cy="{hy + 30}" rx="13" ry="8" fill="#ff8fb1" opacity=".7"/>'
            + f'<g id="{pid}-jaw" opacity="0"><ellipse cx="{hx}" cy="{hy + 48}" rx="16" ry="12" fill="#8a2f3f" stroke="{LN}" stroke-width="5"/></g>'
            + art2._mouth(pid, hx, hy + 42, 40, LN, 6) + zz + '</g>')
    return f'<g id="{pid}">{far}{hind}{body}{arm}{head}</g>'


art2.RIGS["sloth"] = dict(build=lambda p: sloth(p), neck="150 160", tail=None, ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eyeL", "eyeR"], brows=["browL", "browR"])
kit.PT["sloth"] = {"head": (210, 176), "eye": (210, 168), "body": (20, 150), "top": (40, -30), "feet": (0, 260), "all": (40, 130)}
kit.BOX["sloth"] = (-200, 300, -40)


# ------------------------------------------------------------------ places
def BR_TOP(x): return round(180 + (1500 - x) * .02)       # the branch's top line in "mangotree"


def _bark(d, col="#8a6238"): return f'<path d="{d}" fill="{col}" stroke="#4a3220" stroke-width="10" stroke-linejoin="round"/>'


def bg_mangotree(p):
    far, mid, near = art2.bg_jungle(p)
    sky = '<rect x="-500" y="-1900" width="2920" height="1010" fill="#bff0d4"/>'
    top = lambda x: BR_TOP(x)
    xs = list(range(1520, 140, -60))
    upper = " ".join(f"L{x} {top(x)}" for x in xs)
    lower = " ".join(f"L{x} {top(x) + 60 - (1520 - x) * .006:.0f}" for x in reversed(xs))
    branch = (_bark(f"M1520 {top(1520) - 10} {upper} C120 {top(120) + 4} 100 {top(120) + 40} 140 {top(140) + 52} {lower} L1520 {top(1520) + 80}Z")
              + "".join(f'<path d="M{x} {top(x) + 22} q30 -8 56 2" stroke="#6a4a26" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (300, 620, 980, 1300)))
    trunk = (_bark("M1440 960 C1470 600 1480 0 1460 -1100 L1720 -1100 C1700 0 1700 600 1740 960Z")
             + '<path d="M1620 960 C1610 600 1620 0 1620 -1100 L1720 -1100 C1700 0 1700 600 1740 960Z" fill="#735029" opacity=".7"/>'
             + "".join(f'<path d="M{1500 + (k % 2) * 80} {820 - k * 170} q20 -30 6 -70" stroke="#6a4a26" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(8))
             + '<path d="M1380 960 q60 -40 90 -110 M1800 960 q-60 -40 -80 -100" stroke="#4a3220" stroke-width="12" fill="none" stroke-linecap="round"/>')
    leaves = ("".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                      ((1590, -240, 520, 260, "#3f9e5c"), (980, -60, 520, 170, "#4fb56c"), (380, 10, 380, 150, "#3f9e5c"), (1950, -40, 360, 190, "#4fb56c"), (1300, 40, 300, 110, "#57c078")))
              + "".join(_leaf(x, y, s, r, c) for x, y, s, r, c in ((260, 150, .9, 70, "#2f8a4c"), (560, 160, .8, 110, "#3f9e5c"), (1180, 140, .9, 80, "#2f8a4c"), (1400, 150, .8, 120, "#3f9e5c"), (40, 170, .9, 95, "#3f9e5c"))))
    return sky + far, mid + trunk + leaves + branch, near


def bg_treetop(p):
    far, mid, near = art2.bg_canopy(p)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in
                     ((300, -60, 460, 170, "#3f9e5c"), (1560, -40, 520, 180, "#4fb56c"), (940, -150, 620, 150, "#3f9e5c"), (-280, 60, 300, 160, "#4fb56c"), (2220, 40, 320, 170, "#3f9e5c")))
    hang = "".join(_leaf(x, y, s, r, c) for x, y, s, r, c in ((520, 120, .9, 80, "#2f8a4c"), (1100, 110, .8, 100, "#57c078"), (1720, 140, .9, 70, "#2f8a4c")))
    return '<rect x="-500" y="-1900" width="2920" height="1010" fill="#9fe0ff"/>' + far, mid + leaves + hang, near


art.BG.update({"mangotree": bg_mangotree, "treetop": bg_treetop})
art.PLACE.update({"mangotree": "Mango's favourite tree in the jungle", "treetop": "high up on the branch of Mango's tree"})


# ------------------------------------------------------------------ props
def leafscreen(p):
    stalk = '<path d="M0 0 C-10 60 10 120 0 190" stroke="#2f7a44" stroke-width="12" fill="none" stroke-linecap="round"/>'
    lv = "".join(_leaf(x, y, s, r, c) for x, y, s, r, c in ((0, 40, 1.3, 60, "#2f8a4c"), (0, 80, 1.2, 120, "#3f9e5c"), (0, 130, 1.1, 75, "#57c078"), (0, 170, 1.0, 105, "#2f8a4c")))
    return f'<g id="{p}">{stalk}{lv}</g>'


def zz(p):
    return (f'<g id="{p}" {FONT} fill="#ffffff" stroke="{INK}" stroke-width="5" paint-order="stroke">'
            '<text x="0" y="0" font-size="56">z</text><text x="40" y="-50" font-size="72">z</text><text x="90" y="-110" font-size="90">Z</text></g>')


def _card(w=900, h=600, col="#fffaf0"):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{col}" stroke="{INK}" stroke-width="10"/>'


def _bar(x0, x1, y, col="#8a6238"):
    return f'<rect x="{x0}" y="{y - 22}" width="{x1 - x0}" height="44" rx="22" fill="{col}" stroke="#4a3220" stroke-width="8"/>'


def _mini(pid, x, y, s, asleep=False):
    g = sloth(pid)
    if asleep: g = g.replace(f'id="{pid}-shut" opacity="0"', f'id="{pid}-shut" opacity="1"').replace(f'id="{pid}-zz" opacity="0"', f'id="{pid}-zz" opacity="1"')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def slowboard(p):
    trail = "".join(f'<circle cx="{x}" cy="{-110 + (x + 380) * .02:.0f}" r="10" fill="#c9a86a"/>' for x in range(-380, -110, 46))
    clock = ('<g transform="translate(300 -150)"><circle r="78" fill="#fff" stroke="#3b2c1e" stroke-width="10"/>'
             + "".join(f'<circle cx="{58 * __import__("math").cos(a * 0.5236):.0f}" cy="{58 * __import__("math").sin(a * 0.5236):.0f}" r="6" fill="#3b2c1e"/>' for a in range(12))
             + '<path d="M0 0 L0 -46 M0 0 L32 14" stroke="#3b2c1e" stroke-width="10" stroke-linecap="round"/><circle r="9" fill="#3b2c1e"/></g>')
    return f'<g id="{p}">' + _bar(-420, 420, -160) + trail + _mini(f"{p}s", -60, -160, .9) + clock + '</g>'


def upsideboard(p):
    moon = '<path d="M300 -210 a70 70 0 1 0 60 110 a56 56 0 1 1 -60 -110Z" fill="#ffd23f" stroke="#c99a10" stroke-width="7"/>'
    stars = "".join(f'<path d="M{x} {y} l9 20 22 3 -16 15 4 22 -19 -11 -19 11 4 -22 -16 -15 22 -3Z" fill="#ffe680" stroke="#c99a10" stroke-width="4"/>' for x, y in ((-330, -230), (-190, -260), (180, -250)))
    return f'<g id="{p}"><rect x="-450" y="-300" width="900" height="600" rx="40" fill="#2b3a7a"/>' + moon + stars + _bar(-420, 420, -120) + _mini(f"{p}s", -40, -120, .95, asleep=True) + '</g>'


def furboard(p):
    import random
    r = random.Random(32)
    strands = "".join(f'<path d="M{x} {y} q{r.randint(-14, 14)} 30 {r.randint(-10, 10)} 64" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                      for x, y, c in ((r.randint(-400, 40), r.randint(-240, 160), r.choice((FUR_D, FUR_L, FUR))) for _ in range(90)))
    algae = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{ALGAE}" opacity=".85"/>' for x, y, rx, ry in ((-300, -150, 60, 30), (-120, -40, 70, 34), (-260, 100, 54, 26), (-40, 150, 50, 24), (-360, 20, 40, 20)))
    patch = f'<g><ellipse cx="-180" cy="0" rx="270" ry="250" fill="{FUR}" stroke="{LN}" stroke-width="10"/>{strands}{algae}</g>'
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#5f9e3a" stroke="#3d6e22" stroke-width="4"/>' for x, y, rr in ((-40, -50, 22), (20, -10, 26), (-20, 40, 18), (40, 50, 20), (-60, 10, 16), (60, -60, 14)))
    lens = (f'<g id="{p}-lens" transform="translate(240 -20)"><circle r="150" fill="#e8f6ff" stroke="#3b2c1e" stroke-width="14"/>'
            f'<circle r="136" fill="#cfe9b8"/>{dots}<path d="M106 106 L220 220" stroke="#3b2c1e" stroke-width="34" stroke-linecap="round"/>'
            '<path d="M-90 -80 q30 -40 80 -50" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    link = '<path d="M-60 -20 L100 -20" stroke="#3b2c1e" stroke-width="8" stroke-dasharray="18 14"/>'
    return f'<g id="{p}">{patch}{link}{lens}</g>'


def leafpile(p):
    return f'<g id="{p}">' + "".join(_leaf(x, y, s, r, c) for x, y, s, r, c in ((-110, 0, .9, -20, "#3f9e5c"), (-60, 10, .8, -60, "#57c078"), (0, 4, .9, -100, "#2f8a4c"))) + '</g>'
