"""Moonbeam Bedtime's 2D world (first run, Jan 1 2027; docs/KIDS_SONGS_RUN.md "First run of a channel"): Luna the sleepy owl, her friends Bibi the
bunny and Bo the bear, and her places (the bedroom, the big bed, the hill under the moon, the moonlit sea, the cloud land), in the channel's colours
(#1b1747 to #3b2f86, cream #fff6dc, moon yellow #ffd94a). Same hand as the Zoo's cartoons (flat fills, one dark coloured outline, a highlight, a
shade, big eyes, pink cheeks), quieter: violet outlines, half-closed lids, warm lantern light.
Registers itself into art2.RIGS, kit.PT, kit.BOX, art.BG, art.PLACE. Shipped with ms_ep01: a daily run does not redraw it.
Ids inside a place that an episode may move: {p}_tw0..7 (stars that light up), {p}_moon (the moon's halo), {p}_lamp, {p}_w0..5 (waves), {p}_ff0..4 (fireflies)."""
import math, random
import art, art2, kit

NIGHT0, NIGHT1, CREAM, MOON = "#1b1747", "#3b2f86", "#fff6dc", "#ffd94a"
LINE = "#43367e"; LAV = "#ab98e6"; LAV_D = "#8a76cc"; LAV_L = "#cdbff5"; BELLY = "#efe8ff"; CAP = "#5a78d6"; CAP_D = "#4560b8"; BEAK = "#ffb347"; BEAK_D = "#e08a2e"
PINK = "#ff9dbb"


def _ol(shapes, ln=LINE, w=7): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'
def _two(shape, fill, ln=LINE, w=7): return _ol(shape, ln, w) + f'<g fill="{fill}">{shape}</g>'


def meye(pid, cx, cy, r, lid, iris="#6a4fc0", half=27, ln=LINE):
    """A big sleepy eye: the upper lid always rests on it a little (half = how far down, in degrees above the middle); -lid is the closed eye."""
    a = math.radians(half); x = r * math.cos(a); y = r * math.sin(a)
    return (f'<g id="{pid}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/><circle cx="{cx}" cy="{cy + r * .1:.1f}" r="{r * .66:.1f}" fill="{iris}"/><circle cx="{cx}" cy="{cy + r * .1:.1f}" r="{r * .42:.1f}" fill="#1d1638"/>'
            f'<circle cx="{cx + r * .25:.1f}" cy="{cy - r * .1:.1f}" r="{r * .19:.1f}" fill="#fff"/><circle cx="{cx - r * .2:.1f}" cy="{cy + r * .36:.1f}" r="{r * .1:.1f}" fill="#fff" opacity=".85"/>'
            f'<g transform="rotate({-6 if pid.endswith("eyeL") else 6 if pid.endswith("eyeR") else 0} {cx} {cy})">'
            f'<path d="M{cx - x:.1f} {cy - y:.1f} A{r} {r} 0 0 1 {cx + x:.1f} {cy - y:.1f} Q{cx} {cy - y - r * .5:.1f} {cx - x:.1f} {cy - y:.1f}Z" fill="{lid}" stroke="{lid}" stroke-width="5"/>'
            f'<path d="M{cx - x - 2:.1f} {cy - y:.1f} Q{cx} {cy - y - r * .5:.1f} {cx + x + 2:.1f} {cy - y:.1f}" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
            f'<g id="{pid}-lid" opacity="0"><circle cx="{cx}" cy="{cy}" r="{r + 2}" fill="{lid}"/><path d="M{cx - r * .8:.1f} {cy + r * .1:.1f} Q{cx} {cy + r * .85:.1f} {cx + r * .8:.1f} {cy + r * .1:.1f}" stroke="{ln}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M{cx - r * .62:.1f} {cy + r * .42:.1f} l-7 9 M{cx + r * .62:.1f} {cy + r * .42:.1f} l7 9" stroke="{ln}" stroke-width="5" stroke-linecap="round"/></g></g>')


def glow(gid, cx, cy, r, col=MOON, op=.5):
    return (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset=".55" stop-color="{col}" stop-opacity="{op * .35:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>')


# ================================================================== Luna
def luna(pid, lantern=True):
    """Luna the sleepy owl, front view, feet on y = 0. Parts: -body (breathes), -wl / -wr (wings, shoulders at (-100 -185) / (100 -185)), -lan (the lantern in her
    wing, hangs from (166 -112)), -glow (its light), -eyeL / -eyeR, -jaw (the open beak), -cap (the tip of her night cap with the pompom)."""
    egg = '<path d="M0 -338 C96 -338 142 -262 142 -168 C142 -72 84 -18 0 -18 C-84 -18 -142 -72 -142 -168 C-142 -262 -96 -338 0 -338Z"/>'
    tuft = '<path d="M-118 -268 L-126 -352 L-58 -318Z"/><path d="M118 -268 L126 -352 L58 -318Z"/>'
    foot = lambda x: f'<path d="M{x} -24 v16 M{x} -8 l-19 7 M{x} -8 v9 M{x} -8 l19 7" stroke="{LINE}" stroke-width="20" stroke-linecap="round" fill="none"/><path d="M{x} -24 v16 M{x} -8 l-19 7 M{x} -8 v9 M{x} -8 l19 7" stroke="{BEAK}" stroke-width="10" stroke-linecap="round" fill="none"/>'
    wing = lambda s: (_two(f'<path d="M{s * 104} -206 C{s * 168} -196 {s * 186} -128 {s * 160} -70 C{s * 128} -84 {s * 108} -130 {s * 104} -206Z"/>', LAV_D)
                      + f'<path d="M{s * 150} -112 q{s * -2} 14 {s * 4} 22 M{s * 134} -124 q{s * -2} 14 {s * 2} 24" stroke="{LAV}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    lan = "" if not lantern else (f'<g id="{pid}-lan"><g id="{pid}-glow">{glow(pid + "-gg", 168, -44, 190, "#ffd76a", .62)}</g>'
           f'<path d="M168 -112 C142 -112 142 -84 148 -80 M168 -112 C194 -112 194 -84 188 -80" stroke="#7a5a2e" stroke-width="7" fill="none" stroke-linecap="round"/>'
           f'<rect x="136" y="-82" width="64" height="76" rx="18" fill="#fff3b8" stroke="#7a5a2e" stroke-width="7"/><path d="M168 -66 C186 -44 184 -24 168 -22 C152 -24 150 -44 168 -66Z" fill="#ffb03a"/><path d="M168 -48 C176 -38 176 -28 168 -26 C160 -28 160 -38 168 -48Z" fill="#fff6d0"/>'
           f'<rect x="130" y="-92" width="76" height="17" rx="8" fill="#c98f45" stroke="#7a5a2e" stroke-width="6"/><rect x="130" y="-14" width="76" height="17" rx="8" fill="#c98f45" stroke="#7a5a2e" stroke-width="6"/></g>')
    scallop = "".join(f'<path d="M{x - 17} {y} q17 19 34 0" stroke="#c6b6ee" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((-44, -128), (0, -128), (44, -128), (-22, -98), (22, -98), (-42, -68), (0, -68), (42, -68)))
    capb = '<path d="M-104 -286 C-92 -388 -8 -446 84 -424 C104 -418 118 -404 124 -388 C98 -392 92 -340 100 -290 C40 -322 -44 -322 -104 -286Z"/>'
    tip = '<path d="M76 -425 C130 -430 172 -386 170 -322 L144 -322 C142 -352 122 -378 86 -384Z"/>'
    cap = (_ol(capb) + f'<g id="{pid}-cap">{_two(tip, CAP_D)}<circle cx="157" cy="-306" r="25" fill="{CREAM}" stroke="{LINE}" stroke-width="7"/><circle cx="150" cy="-313" r="8" fill="#fff"/></g>'
           f'<g fill="{CAP}">{capb}</g><path d="M-62 -352 C-34 -396 10 -412 50 -408" stroke="#8aa4f0" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>'
           + "".join(f'<path d="M0 -13 L4 -4 L13 -4 L6 2 L9 12 L0 6 L-9 12 L-6 2 L-13 -4 L-4 -4Z" fill="{MOON}" transform="translate({x} {y}) scale({s})"/>' for x, y, s in ((-34, -346, 1.1), (34, -366, 1.25), (76, -338, .9)))
           + _two('<path d="M-112 -286 C-60 -330 60 -330 112 -286 L108 -258 C56 -298 -56 -298 -108 -258Z"/>', CREAM))
    face = (f'<path d="M0 -206 C-10 -262 -104 -272 -108 -206 C-108 -160 -54 -142 0 -176 C54 -142 108 -160 108 -206 C104 -272 10 -262 0 -206Z" fill="{LAV_L}"/>'
            + meye(f"{pid}-eyeL", -52, -208, 42, LAV_D) + meye(f"{pid}-eyeR", 52, -208, 42, LAV_D)
            + f'<ellipse cx="-80" cy="-150" rx="17" ry="11" fill="{PINK}" opacity=".85"/><ellipse cx="80" cy="-150" rx="17" ry="11" fill="{PINK}" opacity=".85"/>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M-19 -170 Q0 -126 19 -170Z" fill="#8a3a5a" stroke="{BEAK_D}" stroke-width="6" stroke-linejoin="round"/><path d="M-8 -152 Q0 -142 8 -152Z" fill="#ff8fa8"/></g>'
            f'<path d="M0 -204 C16 -204 24 -184 20 -172 Q0 -152 -20 -172 C-24 -184 -16 -204 0 -204Z" fill="{BEAK}" stroke="{BEAK_D}" stroke-width="5" stroke-linejoin="round"/><path d="M-7 -192 q6 -5 12 -2" stroke="#ffe0a6" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return (f'<g id="{pid}"><ellipse cx="0" cy="3" rx="112" ry="13" fill="#0d0a2a" opacity=".3" id="{pid}-shadow"/>{foot(-42)}{foot(42)}<g id="{pid}-body">{_ol(egg + tuft)}<g fill="{LAV_D}">{tuft}</g><g fill="{LAV}">{egg}</g>'
            f'<path d="M-138 -138 C-120 -50 -70 -18 0 -18 C70 -18 120 -50 138 -138 C104 -70 60 -42 0 -42 C-60 -42 -104 -70 -138 -138Z" fill="{LAV_D}" opacity=".55"/>'
            f'<ellipse cx="0" cy="-98" rx="88" ry="68" fill="{BELLY}"/>{scallop}{face}{cap}<g id="{pid}-wl">{wing(-1)}</g><g id="{pid}-wr">{lan}{wing(1)}</g></g></g>')


# ================================================================== the friends
BUN = dict(fur="#f4eefb", shade="#d8cdec", line="#6d5c94", inner="#ffc4d4", pj="#f3a6bf", pj2="#fbd0dd", iris="#7a5bb0")
BEA = dict(fur="#c08a5c", shade="#a06e44", line="#5a3a28", inner="#f0cfa8", pj="#6f9be0", pj2="#bcd4fb", iris="#5b3413")


def friend(pid, kind):
    """Bibi the bunny (kind "bibi", striped pink pyjamas) and Bo the bear (kind "bo", blue pyjamas with moons and a striped night cap), front view.
    Parts: -al / -ar (arms, shoulders (-62 -168) / (62 -168)), -neck (the head), -ear (the left ear), -eyeL / -eyeR, -jaw, -smile."""
    c = BUN if kind == "bibi" else BEA; ln = c["line"]; T = lambda s, f, w=7: _two(s, f, ln, w)
    feet = "".join(T(f'<ellipse cx="{x}" cy="-14" rx="40" ry="20"/>', c["fur"]) for x in (-42, 42))
    body_d = '<path d="M0 -196 C62 -196 92 -128 90 -66 C88 -30 62 -18 0 -18 C-62 -18 -88 -30 -90 -66 C-92 -128 -62 -196 0 -196Z"/>'
    pat = (f'<clipPath id="{pid}-pc">{body_d}</clipPath><g clip-path="url(#{pid}-pc)">' + ("".join(f'<path d="M-100 {y} Q0 {y + 22} 100 {y}" stroke="{c["pj2"]}" stroke-width="13" fill="none"/>' for y in range(-180, -10, 34)) if kind == "bibi" else
           "".join(f'<path d="M6 -14 A15 15 0 1 0 14 10 A12 12 0 1 1 6 -14Z" fill="{c["pj2"]}" transform="translate({x} {y}) scale(1.1)"/>' for x, y in ((-50, -140), (48, -136), (-58, -76), (56, -72), (-24, -42), (26, -40)))) + '</g>')
    btn = "".join(f'<circle cx="0" cy="{y}" r="7" fill="{CREAM}" stroke="{ln}" stroke-width="4"/>' for y in (-138, -104, -70))
    arm = lambda s: (f'<g id="{pid}-a{"l" if s < 0 else "r"}">' + T(f'<circle cx="{s * 104}" cy="-84" r="21"/>', c["fur"]) + T(f'<path d="M{s * 52} -184 C{s * 96} -178 {s * 122} -138 {s * 122} -98 L{s * 84} -94 C{s * 80} -124 {s * 70} -140 {s * 52} -146Z"/>', c["pj"]) + '</g>')
    if kind == "bibi":
        ear = lambda s: T(f'<path d="M{s * 30} -350 C{s * 4} -430 {s * 24} -520 {s * 54} -520 C{s * 92} -516 {s * 92} -420 {s * 66} -338Z"/>', c["fur"]) + f'<path d="M{s * 42} -368 C{s * 26} -430 {s * 38} -494 {s * 54} -494 C{s * 74} -490 {s * 74} -420 {s * 58} -360Z" fill="{c["inner"]}"/>'
        cap = ""; nose = f'<path d="M-13 -252 h26 q2 10 -13 17 q-15 -7 -13 -17Z" fill="#ff8fae" stroke="{ln}" stroke-width="4" stroke-linejoin="round"/>'
        muz = f'<ellipse cx="-20" cy="-232" rx="30" ry="24" fill="#fff"/><ellipse cx="20" cy="-232" rx="30" ry="24" fill="#fff"/>'
    else:
        ear = lambda s: T(f'<circle cx="{s * 84}" cy="-350" r="34"/>', c["fur"]) + f'<circle cx="{s * 84}" cy="-348" r="18" fill="{c["inner"]}"/>'
        nose = f'<ellipse cx="0" cy="-252" rx="19" ry="13" fill="#3a2418"/><ellipse cx="-5" cy="-256" rx="6" ry="3.5" fill="#fff" opacity=".6"/>'
        muz = f'<ellipse cx="0" cy="-236" rx="48" ry="34" fill="{c["inner"]}"/>'
        cone = '<path d="M-58 -352 C-36 -430 10 -474 46 -474 C40 -430 52 -392 58 -352 Q0 -378 -58 -352Z"/>'
        cap = (_ol(cone, ln) + f'<clipPath id="{pid}-cc">{cone}</clipPath><g fill="{c["pj"]}">{cone}</g><g clip-path="url(#{pid}-cc)">' + "".join(f'<path d="M-80 {y} Q0 {y - 30} 80 {y}" stroke="{c["pj2"]}" stroke-width="13" fill="none"/>' for y in (-368, -400, -432, -462)) + '</g>'
               f'<circle cx="48" cy="-478" r="18" fill="{CREAM}" stroke="{ln}" stroke-width="6"/>' + _two('<path d="M-66 -350 Q0 -382 66 -350 L64 -332 Q0 -362 -64 -332Z"/>', CREAM, ln, 6))
    head_d = '<path d="M0 -364 C68 -364 108 -322 106 -268 C104 -212 62 -190 0 -190 C-62 -190 -104 -212 -106 -268 C-108 -322 -68 -364 0 -364Z"/>'
    head = (f'<g id="{pid}-neck"><g id="{pid}-ear">{ear(-1)}</g>{ear(1)}' + T(head_d, c["fur"]) + f'<path d="M-104 -250 C-96 -208 -58 -190 0 -190 C58 -190 96 -208 104 -250 C80 -218 46 -208 0 -208 C-46 -208 -80 -218 -104 -250Z" fill="{c["shade"]}" opacity=".6"/>' + muz
            + meye(f"{pid}-eyeL", -46, -280, 33, c["shade"] if kind == "bo" else "#e4daf3", c["iris"], 27, ln) + meye(f"{pid}-eyeR", 46, -280, 33, c["shade"] if kind == "bo" else "#e4daf3", c["iris"], 27, ln)
            + f'<ellipse cx="-78" cy="-240" rx="16" ry="10" fill="{PINK}" opacity=".8"/><ellipse cx="78" cy="-240" rx="16" ry="10" fill="{PINK}" opacity=".8"/>'
            f'<g id="{pid}-smile"><path d="M-17 -228 q8 11 17 0 q9 11 17 0" stroke="{ln}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
            f'<g id="{pid}-jaw" opacity="0"><path d="M-15 -226 Q0 -192 15 -226Z" fill="#a03a58" stroke="{ln}" stroke-width="5" stroke-linejoin="round"/></g>{nose}{cap}</g>')
    return f'<g id="{pid}"><ellipse cx="0" cy="3" rx="104" ry="13" fill="#0d0a2a" opacity=".3"/>{feet}{_ol(body_d, ln)}<g fill="{c["pj"]}">{body_d}</g>{pat}{btn}{arm(-1)}{arm(1)}{head}</g>'


art2.RIGS.update({"luna": dict(build=lambda p: luna(p), neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 7), eyes=["eyeL", "eyeR"], brows=[]),
                  "luna_bed": dict(build=lambda p: luna(p, lantern=False), neck=None, tail=None, ear=None, legs=None, hip=0, jaw=("y", 7), eyes=["eyeL", "eyeR"], brows=[]),
                  "bibi": dict(build=lambda p: friend(p, "bibi"), neck="0 -190", tail=None, ear="-48 -350", legs=None, hip=0, jaw=("y", 6), eyes=["eyeL", "eyeR"], brows=[]),
                  "bo": dict(build=lambda p: friend(p, "bo"), neck="0 -190", tail=None, ear=None, legs=None, hip=0, jaw=("y", 6), eyes=["eyeL", "eyeR"], brows=[])})
kit.PT.update({"luna": {"head": (0, -220), "body": (0, -170), "top": (0, -430), "feet": (0, 0), "all": (0, -210), "lantern": (168, -44)},
               "bibi": {"head": (0, -280), "body": (0, -110), "top": (0, -520), "feet": (0, 0), "all": (0, -250)},
               "bo": {"head": (0, -280), "body": (0, -110), "top": (0, -495), "feet": (0, 0), "all": (0, -240)}})
kit.PT["luna_bed"] = kit.PT["luna"]
kit.BOX.update({"luna": (-190, 230, -445), "luna_bed": (-190, 190, -445), "bibi": (-130, 130, -525), "bo": (-130, 130, -500)})


# ================================================================== places
def grad(gid, *cols): return f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols)) + '</linearGradient></defs>'


def star(x, y, s=1.0, col=CREAM, op=1.0): return f'<path d="M0 -20 L5 -6 L20 -5 L8 4 L12 19 L0 10 L-12 19 L-8 4 L-20 -5 L-5 -6Z" fill="{col}" opacity="{op}" stroke="{col}" stroke-width="4" stroke-linejoin="round" transform="translate({x} {y}) scale({s})"/>'


def stars(p, big, seed=1, n=90, box=(-600, 2520, -880, 560)):
    """Small still stars, and up to eight big ones ({p}_tw<k>, dim) an episode can light one after the other."""
    r = random.Random(seed); x0, x1, y0, y1 = box
    return ("".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(1.8, 4.6):.1f}" fill="{CREAM}" opacity="{r.uniform(.35, .9):.2f}"/>' for _ in range(n))
            + "".join(f'<g id="{p}_tw{k}" opacity=".62"><circle cx="{x}" cy="{y}" r="{38 * s:.0f}" fill="#fff0b0" opacity=".16"/>{star(x, y, s, "#ffeb9c")}</g>' for k, (x, y, s) in enumerate(big)))


def moon(p, x, y, r, face=True):
    """A full, sleeping moon with a halo ({p}_moon)."""
    f = "" if not face else (f'<path d="M{x - r * .48:.0f} {y - r * .05:.0f} q{r * .16:.0f} {r * .15:.0f} {r * .32:.0f} 0 M{x + r * .16:.0f} {y - r * .05:.0f} q{r * .16:.0f} {r * .15:.0f} {r * .32:.0f} 0 M{x - r * .15:.0f} {y + r * .3:.0f} q{r * .15:.0f} {r * .13:.0f} {r * .3:.0f} 0" stroke="#b98a3a" stroke-width="{r * .055:.1f}" fill="none" stroke-linecap="round"/>'
                             f'<ellipse cx="{x - r * .55:.0f}" cy="{y + r * .2:.0f}" rx="{r * .13:.0f}" ry="{r * .08:.0f}" fill="#ffb59a" opacity=".75"/><ellipse cx="{x + r * .55:.0f}" cy="{y + r * .2:.0f}" rx="{r * .13:.0f}" ry="{r * .08:.0f}" fill="#ffb59a" opacity=".75"/>')
    return (f'<g id="{p}_moon">{glow(p + "mg", x, y, r * 2.6, "#fff0b0", .55)}</g><circle cx="{x}" cy="{y}" r="{r}" fill="#fff0bd"/><path d="M{x - r * .72:.0f} {y + r * .69:.0f} A{r} {r} 0 0 0 {x + r * .72:.0f} {y - r * .69:.0f} A{r * 1.25:.0f} {r * 1.25:.0f} 0 0 1 {x - r * .72:.0f} {y + r * .69:.0f}Z" fill="#f4d98c" opacity=".55"/>'
            f'<circle cx="{x - r * .3:.0f}" cy="{y - r * .5:.0f}" r="{r * .12:.0f}" fill="#f0d68a" opacity=".7"/><circle cx="{x + r * .4:.0f}" cy="{y - r * .45:.0f}" r="{r * .08:.0f}" fill="#f0d68a" opacity=".7"/>{f}')


def cloud(x, y, s, col, op=1.0):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{col}" opacity="{op}"><ellipse cx="0" cy="0" rx="150" ry="42"/><circle cx="-70" cy="-22" r="50"/><circle cx="-4" cy="-46" r="66"/><circle cx="68" cy="-22" r="48"/></g>'


def bg_mroom(p):
    """Luna's bedroom: a violet wall with painted stars, a big window on the moon, curtains, a shelf with books and a toy boat, a moon lamp, a soft round rug."""
    wall = grad(p + "w", "#2c2468", "#4a3c9a", "#5a4aae") + f'<rect x="-600" y="-900" width="3120" height="1760" fill="url(#{p}w)"/>' + "".join(star(x, y, .8, "#7a6ac8", .55) for x, y in ((-420, 120), (-250, 420), (60, 90), (330, 470), (500, 60), (1480, 70), (1610, 430), (1900, 120), (2150, 380), (2350, 90), (180, -180), (900, -240), (1700, -200)))
    win = (grad(p + "s", NIGHT0, "#3a3192", "#6a58c0") + f'<rect x="640" y="60" width="640" height="520" rx="34" fill="url(#{p}s)"/><clipPath id="{p}wc"><rect x="640" y="60" width="640" height="520" rx="34"/></clipPath><g clip-path="url(#{p}wc)">'
           + stars(p, ((720, 140, .9), (840, 250, .7), (900, 110, .8), (760, 360, .8), (930, 400, .7), (1200, 420, .8)), 5, 26, (650, 1270, 70, 460)) + moon(p, 1110, 215, 84)
           + f'<path d="M600 520 C760 440 900 500 1020 470 S1240 450 1320 480 V620 H600Z" fill="#2a2266"/>{cloud(720, 470, .5, "#8b7cd6", .5)}</g>'
           f'<rect x="640" y="60" width="640" height="520" rx="34" fill="none" stroke="{CREAM}" stroke-width="24"/><path d="M960 60 V580 M640 330 H1280" stroke="{CREAM}" stroke-width="14"/><rect x="596" y="574" width="728" height="34" rx="14" fill="{CREAM}"/><rect x="596" y="596" width="728" height="12" rx="6" fill="#d9cdb4"/>')
    curt = lambda s: (f'<g transform="translate({960 + s * 372} 0) scale({s} 1)"><path d="M-70 30 C-40 200 -60 330 -6 420 C-30 500 -46 560 -40 640 H110 V30Z" fill="#8f6fd0"/><path d="M-20 40 C0 200 -10 330 24 420 M40 40 C48 200 40 330 48 420 M12 440 C-4 520 -6 580 -2 636 M60 440 V636" stroke="#7557b8" stroke-width="10" fill="none" stroke-linecap="round"/><rect x="-22" y="404" width="136" height="30" rx="15" fill="{MOON}"/></g>')
    rod = f'<rect x="470" y="10" width="980" height="22" rx="11" fill="#e0b36a"/><circle cx="470" cy="21" r="22" fill="#e0b36a"/><circle cx="1450" cy="21" r="22" fill="#e0b36a"/>'
    books = "".join(f'<rect x="{x}" y="{300 - h}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="{x}" y="{300 - h + 16}" width="{w}" height="9" fill="#fff" opacity=".35"/>' for x, w, h, c in ((70, 34, 110, "#f3a6bf"), (108, 28, 92, "#7fb7e8"), (140, 38, 120, "#ffd27a"), (182, 30, 100, "#9fd3a8")))
    shelf = (books + f'<g transform="translate(320 300)"><path d="M-60 -34 H60 L40 0 H-40Z" fill="#e88a7a"/><path d="M0 -34 V-120" stroke="#8a5a3a" stroke-width="8"/><path d="M6 -116 L54 -48 H6Z" fill="{CREAM}"/><path d="M-6 -104 L-44 -48 H-6Z" fill="#bcd4fb"/></g><rect x="40" y="300" width="370" height="24" rx="10" fill="#c08a5c"/>')
    frame = f'<g transform="translate(1690 240)"><rect x="-110" y="-90" width="220" height="180" rx="18" fill="#e0b36a"/><rect x="-90" y="-70" width="180" height="140" rx="10" fill="#8fc3ee"/><path d="M-90 40 Q-20 0 30 34 T90 30 V70 H-90Z" fill="#8fce9a"/><circle cx="40" cy="-26" r="22" fill="{MOON}"/></g>'
    far = wall + win + rod + curt(-1) + curt(1) + shelf + frame
    mid = (f'<rect x="-600" y="770" width="3120" height="40" fill="{CREAM}" opacity=".85"/><rect x="-600" y="804" width="3120" height="10" fill="#cfc2ee"/>'
           f'<g><g id="{p}_lamp">{glow(p + "lg", 1620, 560, 330, "#ffd76a", .5)}</g><path d="M1644 500 A78 78 0 1 0 1690 610 A64 64 0 1 1 1644 500Z" fill="#ffe79a"/><rect x="1606" y="636" width="20" height="40" fill="#c08a5c"/><rect x="1540" y="674" width="200" height="24" rx="10" fill="#c08a5c"/><rect x="1556" y="698" width="168" height="140" rx="10" fill="#a87448"/><rect x="1576" y="716" width="128" height="50" rx="8" fill="#c08a5c"/><circle cx="1640" cy="741" r="8" fill="{MOON}"/></g>'
           f'<g transform="translate(250 838)"><rect x="-150" y="-130" width="300" height="130" rx="18" fill="#6f9be0"/><rect x="-162" y="-150" width="324" height="36" rx="16" fill="#8fb3ee"/>{star(0, -60, 1.5, MOON)}<circle cx="-70" cy="-176" r="34" fill="#f3a6bf"/><path d="M-102 -184 q32 22 64 0" stroke="#fff" stroke-width="7" fill="none"/></g>')
    near = (grad(p + "f", "#6b4f8f", "#4d3a78") + f'<rect x="-600" y="838" width="3120" height="1200" fill="url(#{p}f)"/>' + "".join(f'<path d="M-600 {y} H2520" stroke="#5a4384" stroke-width="5"/>' for y in (884, 944, 1020, 1120)) + "".join(f'<path d="M{x} {y0} V{y1}" stroke="#5a4384" stroke-width="5"/>' for x, y0, y1 in ((-300, 838, 884), (200, 884, 944), (700, 838, 884), (1300, 884, 944), (1800, 838, 884), (2200, 944, 1020), (40, 944, 1020)))
            + f'<ellipse cx="960" cy="960" rx="760" ry="104" fill="#8b78d6"/><ellipse cx="960" cy="956" rx="700" ry="88" fill="#a593ea"/><ellipse cx="960" cy="952" rx="520" ry="62" fill="#c3b5f6"/>' + "".join(star(960 + 610 * math.cos(a), 954 + 75 * math.sin(a), .7, CREAM, .8) for a in [k * math.pi / 5 + .2 for k in range(10)]))
    return far, mid, near


def bg_mbed(p):
    """The big bed, from the front: a round headboard with a star, three pillows, a moon lamp and the window's moonlight. The quilt is the prop quilt()."""
    far = (grad(p + "w", "#251d5c", "#43368f", "#5445a6") + f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}w)"/>' + stars(p, ((180, 210, 1.0), (430, 40, .8), (250, 400, .8), (1490, 40, .8), (1730, 210, 1.0), (60, 560, .8)), 8, 0)
           + f'<path d="M120 20 Q960 260 1800 20" stroke="#8a76cc" stroke-width="6" fill="none"/>' + "".join(f'<g transform="translate({x} {y})"><path d="M0 -26 V0" stroke="#8a76cc" stroke-width="5"/>{star(0, 18, 1.1, c)}</g>' for x, y, c in ((300, 100, "#f3a6bf"), (560, 158, MOON), (820, 186, "#8fc3ee"), (1100, 186, MOON), (1360, 158, "#f3a6bf"), (1620, 100, "#8fc3ee"))))
    mid = (f'<g id="{p}_lamp">{glow(p + "lg", 1770, 520, 340, "#ffd76a", .55)}</g><path d="M1794 460 A78 78 0 1 0 1840 570 A64 64 0 1 1 1794 460Z" fill="#ffe79a"/><rect x="1756" y="596" width="20" height="60" fill="#c08a5c"/><rect x="1670" y="654" width="230" height="26" rx="10" fill="#c08a5c"/><rect x="1690" y="680" width="190" height="400" fill="#a87448"/>'
           f'<path d="M330 1000 V520 C330 330 620 250 960 250 C1300 250 1590 330 1590 520 V1000Z" fill="#b98656" stroke="#7a5232" stroke-width="14"/><path d="M390 1000 V540 C390 390 650 312 960 312 C1270 312 1530 390 1530 540 V1000Z" fill="#d9a873"/>'
           + "".join(f'<path d="M{x - 175} 600 C{x - 200} 500 {x - 120} 478 {x} 486 C{x + 120} 478 {x + 200} 500 {x + 175} 600 C{x + 200} 700 {x + 120} 716 {x} 710 C{x - 120} 716 {x - 200} 700 {x - 175} 600Z" fill="{c}" stroke="#a695d8" stroke-width="8"/><path d="M{x - 120} 540 q40 -18 90 -18" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>' for x, c in ((590, "#e6dcff"), (1330, "#e6dcff"), (960, "#f6f0ff"))))
    near = f'<rect x="-600" y="1010" width="3120" height="1000" fill="#3a2d6e"/>'
    return far, mid, near


def _pine(x, y, s, c): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><rect x="-12" y="-40" width="24" height="44"/><path d="M0 -330 L74 -190 H40 L96 -90 H52 L116 -24 H-116 L-52 -90 H-96 L-40 -190 H-74Z" stroke="{c}" stroke-width="10" stroke-linejoin="round"/></g>'


def bg_mhill(p):
    """The hill under the moon: a huge sleeping moon, soft hills, a little house with lit windows, flowers closed for the night, fireflies."""
    far = (grad(p + "s", NIGHT0, "#332a80", "#6a55bd", "#9a7fd6") + f'<rect x="-600" y="-900" width="3120" height="1900" fill="url(#{p}s)"/>' + stars(p, ((240, 130, 1.0), (470, 260, .8), (640, 90, .9), (820, 220, .7), (120, 330, .8), (1020, 110, .8), (1720, 420, .8), (1830, 120, .9)), 3)
           + moon(p, 1400, 270, 165) + cloud(1640, 420, .9, "#8f7fd8", .7) + cloud(330, 440, .8, "#7767c6", .6)
           + '<path d="M-600 640 C-200 500 200 600 560 560 S1200 480 1640 560 S2200 520 2520 580 V1000 H-600Z" fill="#4a3d9a"/>')
    mid = ('<path d="M-600 740 C-100 620 420 700 860 680 S1700 620 2520 720 V1100 H-600Z" fill="#3a3184"/>' + _pine(60, 740, .8, "#2b2468") + _pine(190, 730, .6, "#312a72") + _pine(1830, 720, .8, "#2b2468") + _pine(1960, 740, 1.0, "#272060")
           + f'<g transform="translate(560 704)">{glow(p + "hg", 0, -40, 170, "#ffcf6a", .35)}<path d="M-84 -90 L0 -160 L84 -90Z" fill="#c05a7a"/><rect x="-66" y="-92" width="132" height="92" fill="#e9dcc2"/><rect x="36" y="-156" width="22" height="46" fill="#a24a66"/><rect x="-48" y="-72" width="38" height="36" rx="6" fill="{MOON}"/><path d="M-29 -72 v36 M-48 -54 h38" stroke="#a87448" stroke-width="4"/><path d="M12 0 v-50 q18 -18 36 0 v50Z" fill="#8a5a3a"/></g>')
    fl = lambda x, y, s, c: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q6 -40 0 -74" stroke="#3f8a78" stroke-width="8" fill="none"/><ellipse cx="18" cy="-30" rx="18" ry="8" fill="#3f8a78" transform="rotate(-30 18 -30)"/><path d="M-16 -74 Q-20 -112 0 -124 Q20 -112 16 -74 Q0 -62 -16 -74Z" fill="{c}"/><path d="M0 -120 V-76" stroke="#fff" stroke-width="4" opacity=".35"/></g>'
    near = (grad(p + "g", "#3f5fa0", "#2c3f7e") + f'<path d="M-600 860 C0 780 600 800 1000 806 S2000 800 2520 860 V2000 H-600Z" fill="url(#{p}g)"/><path d="M-600 860 C0 780 600 800 1000 806 S2000 800 2520 860" stroke="#6d8fd0" stroke-width="10" fill="none" opacity=".7"/>'
            + "".join(f'<path d="M{x} {y} q-4 -22 -12 -32 M{x + 8} {y} q0 -26 2 -38 M{x + 16} {y} q4 -20 14 -28" stroke="#5a7cc0" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((-300, 900), (80, 890), (380, 960), (700, 1010), (1150, 1000), (1500, 950), (1760, 900), (2100, 940), (980, 870)))
            + fl(150, 1000, .9, "#f3a6bf") + fl(260, 1040, .8, "#ffd27a") + fl(1700, 1010, .9, "#bcd4fb") + fl(1810, 1050, .8, "#f3a6bf") + fl(-120, 1010, .9, "#ffd27a") + fl(2060, 1030, .9, "#ffd27a")
            + "".join(f'<g id="{p}_ff{k}" opacity=".75"><circle cx="{x}" cy="{y}" r="26" fill="{MOON}" opacity=".25"/><circle cx="{x}" cy="{y}" r="8" fill="#fff3a8"/></g>' for k, (x, y) in enumerate(((330, 790), (720, 740), (1230, 730), (1610, 800), (90, 700)))))
    return far, mid, near


def bg_msea(p):
    """The moonlit sea: the low moon and its path of light on slow waves, dark headlands, ribbons of kelp resting on the water."""
    far = (grad(p + "s", NIGHT0, "#2f2a80", "#5f54b8", "#8d7bd0") + f'<rect x="-600" y="-900" width="3120" height="1500" fill="url(#{p}s)"/>' + stars(p, ((260, 120, 1.0), (520, 220, .8), (700, 80, .8), (1560, 90, .9), (1740, 240, .8), (120, 300, .8)), 11) + moon(p, 1160, 250, 130)
           + cloud(480, 370, .9, "#7f70cc", .6) + cloud(1660, 400, .8, "#7f70cc", .6) + '<path d="M-600 560 C-300 440 -60 450 140 520 S380 560 460 566 H-600Z" fill="#3b3188"/><path d="M1560 566 C1700 500 1900 440 2520 470 V566Z" fill="#3b3188"/>')
    wave = lambda k, x, y, w, c: f'<path id="{p}_w{k}" d="M{x} {y} q{w / 4} -18 {w / 2} 0 t{w / 2} 0" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
    mid = (grad(p + "o", "#5a63c4", "#39479f", "#27327c") + f'<rect x="-600" y="560" width="3120" height="1500" fill="url(#{p}o)"/>' + "".join(f'<ellipse cx="{1160 + d}" cy="{y}" rx="{w}" ry="{h}" fill="#fff0bd" opacity="{o}"/>' for d, y, w, h, o in ((0, 578, 120, 7, .8), (14, 606, 90, 7, .65), (-16, 640, 130, 8, .55), (20, 682, 100, 9, .45), (-10, 730, 150, 10, .35), (16, 790, 120, 10, .26), (0, 860, 170, 12, .18)))
           + wave(0, 120, 640, 200, "#8b94e6") + wave(1, 1500, 660, 220, "#8b94e6") + wave(2, 420, 720, 240, "#7d88de"))
    kelp = lambda x, y, s, f=1: f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-240 20 C-140 -16 -60 30 40 0 S200 -10 260 16" stroke="#2f7a66" stroke-width="18" fill="none" stroke-linecap="round"/>' + "".join(f'<path d="M{a} {b} q{20 + k * 2} {-34 if k % 2 else 34} 78 {-26 if k % 2 else 26} q-34 {20 if k % 2 else -20} -78 {26 if k % 2 else -26}Z" fill="{"#3f9a7c" if k % 2 else "#358a70"}"/><circle cx="{a}" cy="{b}" r="10" fill="#7cc79a"/>' for k, (a, b) in enumerate(((-190, 6), (-110, 4), (-30, 12), (50, 2), (130, -4), (200, 4)))) + '</g>'
    near = (wave(3, 1560, 800, 240, "#6f7cd6") + wave(4, 60, 850, 260, "#6f7cd6") + wave(5, 1250, 960, 260, "#5f6ccc") + kelp(250, 930, 1.0) + kelp(1640, 900, 1.0, -1) + kelp(1020, 1040, .9) + kelp(-200, 820, .9) + kelp(2100, 1000, 1.0))
    return far, mid, near


def bg_mcloud(p):
    """The cloud land: soft heaps of cloud in violet and pink, hanging stars, the sleeping moon among them."""
    far = (grad(p + "s", "#221b58", "#463a9c", "#8a6fce", "#d79ac8") + f'<rect x="-600" y="-900" width="3120" height="2900" fill="url(#{p}s)"/>' + stars(p, ((330, 170, 1.1), (560, 90, .9), (740, 260, .8), (1180, 90, .9), (1700, 330, .9), (1400, 60, .8), (150, 60, .9), (1850, 120, .9)), 21) + moon(p, 1480, 270, 120)
           + "".join(cloud(x, y, s, "#7a68c4", .8) for x, y, s in ((120, 560, 1.5), (700, 540, 1.3), (1300, 570, 1.6), (1900, 540, 1.4), (-400, 560, 1.4))) + '<rect x="-600" y="560" width="3120" height="300" fill="#7a68c4" opacity=".8"/>')
    mid = "".join(cloud(x, y, s, "#a58fdf") for x, y, s in ((-300, 730, 1.9), (330, 740, 1.8), (980, 720, 1.9), (1620, 740, 1.9), (2250, 730, 1.9))) + '<rect x="-600" y="735" width="3120" height="600" fill="#a58fdf"/>'
    near = "".join(cloud(x, y, s, "#e6dbfb") for x, y, s in ((-420, 930, 2.3), (200, 940, 2.1), (820, 920, 2.4), (1480, 935, 2.2), (2100, 930, 2.3))) + '<rect x="-600" y="925" width="3120" height="1100" fill="#e6dbfb"/>' + "".join(f'<path d="M{x} {y} q50 -34 110 -6" stroke="#cdbdf0" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, y in ((-60, 960), (380, 1000), (1040, 985), (1560, 1010), (760, 1050), (1900, 965)))
    return far, mid, near


art.BG.update({"mroom": bg_mroom, "mbed": bg_mbed, "mhill": bg_mhill, "msea": bg_msea, "mcloud": bg_mcloud})
art.PLACE.update({"mroom": "Luna's bedroom", "mbed": "the big bed", "mhill": "the hill under the moon", "msea": "the moonlit sea", "mcloud": "the cloud land"})


# ================================================================== props
def quilt(pid):
    """The patchwork quilt of the big bed (place mbed, at (960, 690)): covers the sleepers from the chest down."""
    d = "M-700 30 C-500 -24 -240 -6 0 -14 C240 -6 500 -24 700 30 L740 420 H-740Z"; cols = ["#6f5fc0", "#8b78d6", "#5a78d6", "#a06fb8", "#7f8fe0"]
    sq = "".join(f'<rect x="{-760 + c * 152}" y="{-40 + r * 130}" width="152" height="130" fill="{cols[(c * 2 + r * 3) % 5]}"/>' + (star(-684 + c * 152, 26 + r * 130, 1.0, MOON, .9) if (c + r) % 3 == 0 else "") for c in range(10) for r in range(4))
    return (f'<g id="{pid}"><clipPath id="{pid}-c"><path d="{d}"/></clipPath><path d="{d}" fill="{LINE}" stroke="{LINE}" stroke-width="14" stroke-linejoin="round"/><g clip-path="url(#{pid}-c)">{sq}' + "".join(f'<path d="M{x} -60 V460" stroke="#fff" stroke-width="3" stroke-dasharray="12 12" opacity=".4"/>' for x in range(-608, 640, 152)) + '</g>'
            f'<path d="M-700 30 C-500 -24 -240 -6 0 -14 C240 -6 500 -24 700 30 L708 84 C500 34 240 50 0 42 C-240 50 -500 34 -708 84Z" fill="{CREAM}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/></g>')


def zzz(pid):
    """Three soft z's (-z0..2)."""
    return f'<g id="{pid}">' + "".join(f'<g id="{pid}-z{k}"><text x="{x}" y="{y}" font-family="Baloo" font-weight="800" font-size="{s}" fill="#e6dcff" stroke="{LINE}" stroke-width="10" paint-order="stroke fill" stroke-linejoin="round">z</text></g>' for k, (x, y, s) in enumerate(((0, 0, 70), (46, -58, 92), (108, -128, 120)))) + '</g>'


def card(pid):
    """The channel's name card: a crescent and the name."""
    return (f'<g id="{pid}"><rect x="-330" y="-120" width="660" height="240" rx="70" fill="{NIGHT0}" opacity=".82" stroke="{MOON}" stroke-width="8"/><path d="M-214 -74 A78 78 0 1 0 -164 62 A64 64 0 1 1 -214 -74Z" fill="{MOON}"/>{star(-178, -28, .9, CREAM)}'
            f'<text x="80" y="-8" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="92" fill="{CREAM}">Moonbeam</text><text x="80" y="78" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="92" fill="{MOON}">Bedtime</text></g>')
