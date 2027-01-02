"""Art for gc_ep18 "Why Do We Need to Sleep?" (Gizmo Explains, daily run Dec 10 2026, session_014CFVfxHFV7ygXzGcBFRJwd): no new place (the
episode uses glab, gbench, gpark, gtrack, gmeadow, ggarden, gc_ep04's gwindow with its night picture, and the board) and the props: a child asleep
in bed with sleepy Z letters, a small heart and a slow breath puff; a child standing by a growth chart who grows a little; a friendly brain that
takes in three picture cards of the day (a ball, a book, a star); a sleeping child with a dream cloud; two sleep towers (a grown-up's short one,
a child's tall one); a tired child and a rested child; three bedtime routine cards (toothbrush, book, music); a bedtime clock and a tablet that
turns off. Registered nothing: props only, nothing that exists changes.
Props are drawn around (0, 0); a part the engine moves has no transform of its own (its place and size are on a group inside it)."""
import art
from art import INK
from art_gizmo import NAVY, ACC, SILVER
import art_gc_ep04 as A4
import art_gc_ep12 as A12

PINK = "#ffb3c1"; PINKD = "#d9707f"; PINKL = "#ffd6de"; KID = "#ffe2c4"; SHIRT = "#ffd34d"; HAIR = "#6b4226"; BLUE = "#4f86e8"
NIGHT = "#1a2a66"; NIGHT2 = "#2c4a9a"; MOONC = "#fff3a8"; MOONL = "#e8c84a"; LILAC = "#c9b6ff"; ORANGE = "#ff7a59"; GREEN = "#57c078"
BRAIN = "#ffaec4"; BRAIND = "#d9607a"; GREY = "#9aa6c4"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def zee(x, y, s):
    """one sleepy Z letter drawn as a path (not text), top-left at (x, y), size s"""
    return (f'<path d="M{x} {y} H{x + s} L{x} {y + s} H{x + s}" stroke="{NAVY}" stroke-width="{s * .34 + 10:.0f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M{x} {y} H{x + s} L{x} {y + s} H{x + s}" stroke="{MOONC}" stroke-width="{s * .34:.0f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')


def star(x, y, r, col=MOONC, line=MOONL, w=6):
    pts = []
    import math
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .45
        pts.append(f"{x + rr * math.cos(a):.0f},{y + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round"/>'


def head(x, y, r=120, asleep=False, tired=False, hair=HAIR, mouth=True):
    """a child's head, centre (x, y)"""
    k = r / 120
    if asleep:
        eyes = f'<path d="M{x - 58 * k} {y} q16 12 32 0 M{x + 26 * k} {y} q16 12 32 0" stroke="{INK}" stroke-width="{8 * k:.0f}" fill="none" stroke-linecap="round"/>'
    elif tired:
        eyes = (f'<circle cx="{x - 42 * k}" cy="{y}" r="{14 * k}" fill="{NAVY}"/><circle cx="{x + 42 * k}" cy="{y}" r="{14 * k}" fill="{NAVY}"/>'
                f'<path d="M{x - 62 * k} {y - 4 * k} H{x - 22 * k} M{x + 22 * k} {y - 4 * k} H{x + 62 * k}" stroke="{KID}" stroke-width="{18 * k:.0f}" stroke-linecap="round"/>'
                f'<path d="M{x - 64 * k} {y - 2 * k} H{x - 20 * k} M{x + 20 * k} {y - 2 * k} H{x + 64 * k}" stroke="{NAVY}" stroke-width="{7 * k:.0f}" stroke-linecap="round"/>')
    else:
        eyes = (f'<circle cx="{x - 42 * k}" cy="{y}" r="{14 * k}" fill="{NAVY}"/><circle cx="{x + 42 * k}" cy="{y}" r="{14 * k}" fill="{NAVY}"/>'
                f'<circle cx="{x - 37 * k}" cy="{y - 5 * k}" r="{4 * k}" fill="#fff"/><circle cx="{x + 47 * k}" cy="{y - 5 * k}" r="{4 * k}" fill="#fff"/>')
    if not mouth:
        m = ""
    elif tired:
        m = f'<path d="M{x - 30 * k} {y + 55 * k} Q{x} {y + 45 * k} {x + 30 * k} {y + 55 * k}" stroke="{NAVY}" stroke-width="{8 * k:.0f}" fill="none" stroke-linecap="round"/>'
    elif asleep:
        m = f'<path d="M{x - 22 * k} {y + 40 * k} q22 14 44 0" stroke="{INK}" stroke-width="{7 * k:.0f}" fill="none" stroke-linecap="round"/>'
    else:
        m = f'<path d="M{x - 40 * k} {y + 45 * k} Q{x} {y + 85 * k} {x + 40 * k} {y + 45 * k}" stroke="{NAVY}" stroke-width="{9 * k:.0f}" fill="none" stroke-linecap="round"/>'
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{KID}" stroke="{NAVY}" stroke-width="{9 * k:.0f}"/>'
            f'<path d="M{x - r} {y - 20 * k} Q{x - 110 * k} {y - 140 * k} {x} {y - 130 * k} Q{x + 110 * k} {y - 140 * k} {x + r} {y - 20 * k} Q{x + 90 * k} {y - 90 * k} {x} {y - 80 * k} Q{x - 90 * k} {y - 90 * k} {x - r} {y - 20 * k}Z" fill="{hair}" stroke="{NAVY}" stroke-width="{8 * k:.0f}"/>'
            f'{eyes}{m}<circle cx="{x - 80 * k}" cy="{y + 38 * k}" r="{16 * k}" fill="#ff8a96" opacity=".6"/><circle cx="{x + 80 * k}" cy="{y + 38 * k}" r="{16 * k}" fill="#ff8a96" opacity=".6"/>')


def bust(x, y, r=120, shirt=SHIRT, **kw):
    """head and shoulders; shoulders' bottom at y"""
    k = r / 120
    return (f'<path d="M{x - 200 * k} {y} Q{x - 200 * k} {y - 120 * k} {x - 80 * k} {y - 140 * k} H{x + 80 * k} Q{x + 200 * k} {y - 120 * k} {x + 200 * k} {y}Z" fill="{shirt}" stroke="{NAVY}" stroke-width="{9 * k:.0f}"/>'
            f'<rect x="{x - 46 * k}" y="{y - 200 * k}" width="{92 * k}" height="{80 * k}" fill="{KID}" stroke="{NAVY}" stroke-width="{8 * k:.0f}"/>'
            + head(x, y - 300 * k, r, **kw))


# ================================================================== asleep in bed
def sleeper(pid, z=0):
    """gc_ep04's child asleep in bed (blanket, calm smile, a small heart over the chest: -x-h with -x-h-sq), shifted so the whole picture is about
    y -320..260. -z: three Z letters rising from above the child's head (opacity z); -breath: a soft lilac puff at the mouth (opacity 0); rings -g0 around the heart, -g1 around the head (opacity 0)."""
    zs = zee(-300, -250, 50) + zee(-230, -350, 70) + zee(-130, -470, 90)
    return (f'<g id="{pid}"><g transform="translate(0 150)">{A4.bed(pid + "x")}'
            f'<g id="{pid}-breath" opacity="0"><path d="M-195 -50 q24 -20 48 0 q24 20 48 0" stroke="{LILAC}" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
            f'<g id="{pid}-z" opacity="{z}">{zs}</g>'
            f'<g transform="translate(-60 -190)">{ring(pid + "-g0", 85)}</g><g transform="translate(-270 -95)">{ring(pid + "-g1", 125)}</g></g></g>')


# ================================================================== growing by the growth chart
def grow(pid, tall=0):
    """A child standing by a growth chart on the wall (feet on y 330). The chart: a tall strip x 140..260, y -400..330, with tick lines (no
    numbers). -kid: the child (the engine scales it from the feet: it grows a little; drawn at the smaller size unless tall=1); -line0: a navy
    mark at the child's head height now; -star: a star sticker a little higher, where the child will reach (opacity 0); ring -g0 around the child."""
    s = 1.12 if tall else 1.0
    ticks = "".join(f'<path d="M140 {y} H{200 if (y // 40) % 2 else 225}" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>' for y in range(-360, 320, 40))
    chart = (f'<rect x="140" y="-400" width="120" height="730" rx="20" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
             f'<rect x="140" y="-400" width="120" height="730" rx="20" fill="{GREEN}" opacity=".18"/>{ticks}')
    body = (f'<rect x="-150" y="190" width="56" height="140" rx="24" fill="{BLUE}" stroke="{NAVY}" stroke-width="9"/>'
            f'<rect x="-66" y="190" width="56" height="140" rx="24" fill="{BLUE}" stroke="{NAVY}" stroke-width="9"/>'
            f'<ellipse cx="-122" cy="330" rx="44" ry="20" fill="{NAVY}"/><ellipse cx="-38" cy="330" rx="44" ry="20" fill="{NAVY}"/>'
            f'<path d="M-200 200 Q-210 30 -150 0 H-10 Q50 30 40 200Z" fill="{SHIRT}" stroke="{NAVY}" stroke-width="9"/>'
            f'<path d="M-195 30 Q-250 110 -235 190" stroke="{NAVY}" stroke-width="50" fill="none" stroke-linecap="round"/><path d="M-195 30 Q-250 110 -235 190" stroke="{SHIRT}" stroke-width="32" fill="none" stroke-linecap="round"/>'
            f'<path d="M35 30 Q90 110 75 190" stroke="{NAVY}" stroke-width="50" fill="none" stroke-linecap="round"/><path d="M35 30 Q90 110 75 190" stroke="{SHIRT}" stroke-width="32" fill="none" stroke-linecap="round"/>'
            f'<rect x="-110" y="-40" width="60" height="50" fill="{KID}" stroke="{NAVY}" stroke-width="8"/>' + head(-80, -140, 105))
    return (f'<g id="{pid}">{chart}<path d="M120 -265 H280" stroke="{NAVY}" stroke-width="12" stroke-linecap="round" id="{pid}-line0"/>'
            f'<g id="{pid}-star" opacity="0">{star(200, -330, 46, "#ffd23f", NAVY, 8)}</g>'
            f'<g id="{pid}-kid"><g transform="translate(-80 330) scale({s}) translate(80 -330)">{body}</g></g>'
            f'<g transform="translate(-80 -20)">{ring(pid + "-g0", 330)}</g></g>')


# ================================================================== the brain sorts the day
BRAINP = ("M-40 -210 C-120 -250 -230 -210 -240 -130 C-320 -110 -320 10 -260 50 C-290 120 -220 190 -140 170 C-110 220 -20 220 10 180 "
          "C50 220 150 220 170 160 C250 180 310 110 280 40 C330 -10 320 -120 240 -140 C230 -220 120 -250 50 -205 C20 -230 -20 -230 -40 -210Z")
CARDS = [((-330, 300), (-150, -130)), ((0, 330), (0, -160)), ((330, 300), (150, -130))]


def _card(kind):
    face = {"ball": f'<circle r="44" fill="{ORANGE}" stroke="{NAVY}" stroke-width="7"/><path d="M-44 0 Q0 -26 44 0" stroke="#fff" stroke-width="8" fill="none"/>',
            "book": f'<rect x="-50" y="-38" width="100" height="76" rx="8" fill="{BLUE}" stroke="{NAVY}" stroke-width="7"/><path d="M0 -38 V38" stroke="{NAVY}" stroke-width="6"/><path d="M-36 -18 H-12 M-36 0 H-12 M12 -18 H36 M12 0 H36" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',
            "star": star(0, 4, 50, "#ffd23f", NAVY, 7)}[kind]
    return f'<rect x="-70" y="-70" width="140" height="140" rx="26" fill="#fff" stroke="{NAVY}" stroke-width="9"/>{face}'


def brain(pid, show=0, inside=0):
    """A friendly pink brain with soft folds and calm closed eyes (about x -320..330, y -250..220). Three picture cards of the day: -c0 a ball,
    -c1 a book, -c2 a star (each its own group, no transform: the engine moves each by the offsets in CARDS from below the brain into it;
    opacity show; inside=1 draws them already inside). -glow: cyan ring around the brain (opacity 0); -sparks: little stars around it (opacity 0)."""
    folds = (f'<path d="M-180 -120 C-120 -150 -80 -90 -120 -50 C-160 -10 -100 40 -60 10 M60 -170 C40 -110 100 -80 140 -110 M150 -30 C100 0 120 60 180 70 '
             f'M-200 90 C-150 70 -110 110 -70 90 M20 -40 C-10 10 40 60 0 110" stroke="{BRAIND}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    face = (f'<path d="M-90 -10 q20 16 40 0 M50 -10 q20 16 40 0" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M-30 40 q30 22 60 0" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    cards = "".join(f'<g id="{pid}-c{k}" opacity="{show}"><g transform="translate({(b if inside else a)[0]} {(b if inside else a)[1]}) scale({.7 if inside else 1})">{_card(kind)}</g></g>'
                    for k, ((a, b), kind) in enumerate(zip(CARDS, ("ball", "book", "star"))))
    sparks = "".join(star(x, y, 26) for x, y in ((-300, -220), (300, -230), (340, 120), (-350, 120)))
    return (f'<g id="{pid}"><path d="{BRAINP}" fill="{BRAIN}" stroke="{NAVY}" stroke-width="14" stroke-linejoin="round"/>{folds}'
            f'<path d="M-170 -170 C-120 -200 -60 -200 -20 -180" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".6"/>'
            f'{face}<g id="{pid}-sparks" opacity="0">{sparks}</g>{cards}'
            f'<g transform="translate(0 -15)">{ring(pid + "-glow", 330)}</g></g>')


# ================================================================== a dream
def dream(pid, show=0):
    """A child asleep, head on a pillow under a blanket (bottom left), and a dream cloud above (top right) with a rainbow and a smiling star.
    -cloud: the cloud with its picture (opacity show); -bub: three small bubbles from the head to the cloud (opacity show); -z: two Z letters
    (opacity 1)."""
    pillow = f'<rect x="-430" y="140" width="330" height="140" rx="60" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
    blanket = f'<path d="M-180 200 C-20 150 250 150 430 200 L430 330 L-200 330Z" fill="{BLUE}" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>'
    cloud = ("M-160 60 C-240 60 -250 -40 -180 -60 C-190 -140 -90 -170 -40 -120 C-10 -190 110 -190 130 -110 C200 -150 280 -80 240 -20 "
             "C300 10 270 90 200 80 C170 120 60 120 30 80 C-20 120 -120 110 -160 60Z")
    rainbow = "".join(f'<path d="M-130 50 A130 120 0 0 1 130 50" stroke="{c}" stroke-width="22" fill="none" transform="scale({s})"/>'
                      for c, s in (("#ff6b6b", 1), ("#ffd23f", .82), (GREEN, .64), (BLUE, .46)))
    pic = (f'<g transform="translate(130 -200)"><path d="{cloud}" fill="#fff" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
           f'<g transform="translate(0 0)">{rainbow}</g>{star(150, -70, 40, "#ffd23f", NAVY, 7)}'
           f'<circle cx="138" cy="-74" r="5" fill="{NAVY}"/><circle cx="162" cy="-74" r="5" fill="{NAVY}"/></g>')
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{NAVY}" stroke-width="8"/>' for x, y, r in ((-170, 20, 18), (-120, -40, 26), (-60, -100, 34)))
    return (f'<g id="{pid}">{pillow}{head(-250, 150, 105, asleep=True)}{blanket}'
            f'<g id="{pid}-z">{zee(-110, 120, 45)}{zee(-50, 50, 60)}</g>'
            f'<g id="{pid}-bub" opacity="{show}">{bub}</g><g id="{pid}-cloud" opacity="{show}">{pic}</g></g>')


# ================================================================== two sleep towers
def towers(pid, show=1):
    """Two towers of night sky with stars (bottoms on y 330): a grown-up's short tower at x -230 (top at y 40) with a grown-up's head and shoulders
    on it, a child's tall tower at x 230 (top at y -230) with a child on it. -ta / -tk: the towers (the engine scales each from its bottom; opacity
    show); rings -g0 grown-up, -g1 child (opacity 0). A picture of 'more', not a count: the towers carry no numbers."""
    def tower(tid, x, top, n):
        stars = "".join(star(x + (-30 if k % 2 else 30), 300 - 70 * (k + 1), 22) for k in range(n))
        return (f'<g id="{tid}" opacity="{show}"><rect x="{x - 110}" y="{top}" width="220" height="{330 - top}" rx="24" fill="{NIGHT2}" stroke="{NAVY}" stroke-width="12"/>'
                f'<rect x="{x - 90}" y="{top + 20}" width="40" height="{310 - top - 40}" rx="18" fill="#fff" opacity=".15"/>{stars}</g>')
    adult = bust(-230, 40, 110, shirt=GREEN, hair="#3a2a20")
    child = bust(230, -230, 84, shirt=SHIRT)
    return (f'<g id="{pid}">{tower(pid + "-ta", -230, 40, 3)}{tower(pid + "-tk", 230, -230, 7)}{adult}{child}'
            f'<g transform="translate(-230 -100)">{ring(pid + "-g0", 240)}</g><g transform="translate(230 -377)">{ring(pid + "-g1", 185)}</g></g>')


# ================================================================== tired and rested
def pair(pid, show=0):
    """A tired child (left, x -300: heavy eyelids, a flat mouth, a little grey cloud above) and a rested child (right, x 300: bright eyes, a big
    smile, a ball), shoulders' bottom at y 300. -cloud and -sun (sparkles by the rested child) opacity show; rings -g0 / -g1 (opacity 0)."""
    grey = f'<path d="M-400 -330 C-440 -330 -440 -380 -400 -385 C-395 -430 -330 -430 -320 -395 C-290 -420 -240 -400 -250 -360 C-220 -350 -230 -320 -260 -320Z" fill="{GREY}" stroke="{NAVY}" stroke-width="8"/>'
    spark = "".join(star(x, y, 28, "#ffd23f", NAVY, 6) for x, y in ((470, -320), (130, -340), (500, -120)))
    ball = f'<g transform="translate(470 210)"><circle r="70" fill="{ORANGE}" stroke="{NAVY}" stroke-width="9"/><path d="M-70 0 Q0 -40 70 0" stroke="#fff" stroke-width="11" fill="none"/></g>'
    return (f'<g id="{pid}">{bust(-300, 300, 110, shirt="#9aa6c4", tired=True)}{bust(300, 300, 110, shirt=SHIRT)}{ball}'
            f'<g id="{pid}-cloud" opacity="{show}"><g transform="translate(-300 -230) scale(1.6) translate(330 370)">{grey}</g></g><g id="{pid}-sun" opacity="{show}">{spark}</g>'
            f'<g transform="translate(-300 -40)">{ring(pid + "-g0", 270)}</g><g transform="translate(300 -40)">{ring(pid + "-g1", 270)}</g></g>')


# ================================================================== the bedtime routine
def routine(pid, show=1):
    """Three round cards in a row (centres x -330, 0, 330, y 0, r 150): -k0 a toothbrush, -k1 an open book, -k2 music notes (opacity show each;
    the engine shows them one by one)."""
    def card(k, x, inner):
        return (f'<g id="{pid}-k{k}" opacity="{show}"><circle cx="{x}" cy="0" r="150" fill="#fff" stroke="{NAVY}" stroke-width="12"/>'
                f'<circle cx="{x}" cy="0" r="132" fill="{ACC}" opacity=".18"/><g transform="translate({x} 0)">{inner}</g></g>')
    brush = f'<g transform="rotate(-35) scale(.34) translate(-20 40)">{A12.brush(pid + "-br")}</g>'
    book = (f'<path d="M-100 -50 Q-50 -80 0 -55 Q50 -80 100 -50 V70 Q50 40 0 65 Q-50 40 -100 70Z" fill="#fff" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M0 -55 V65" stroke="{NAVY}" stroke-width="7"/><path d="M-80 -20 Q-45 -38 -20 -25 M-80 10 Q-45 -8 -20 5 M80 -20 Q45 -38 20 -25 M80 10 Q45 -8 20 5" stroke="{BLUE}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M-100 70 Q-50 40 0 65 Q50 40 100 70 V90 Q50 60 0 85 Q-50 60 -100 90Z" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>')
    notes = (f'<path d="M-30 50 V-70 L70 -95 V25" stroke="{NAVY}" stroke-width="14" fill="none" stroke-linejoin="round"/><path d="M-30 -70 L70 -95 V-60 L-30 -35Z" fill="{NAVY}"/>'
             f'<ellipse cx="-55" cy="55" rx="32" ry="24" fill="{LILAC}" stroke="{NAVY}" stroke-width="9" transform="rotate(-20 -55 55)"/>'
             f'<ellipse cx="45" cy="30" rx="32" ry="24" fill="{LILAC}" stroke="{NAVY}" stroke-width="9" transform="rotate(-20 45 30)"/>')
    return f'<g id="{pid}">{card(0, -330, brush)}{card(1, 0, book)}{card(2, 330, notes)}</g>'


# ================================================================== the same bedtime, screens off
def bedtime(pid, on=1):
    """Left: a round bedtime clock (centre x -300, r 190, ticks, no numbers) with a little moon on its face, -cl its group (rings -g0);
    right: a tablet (centre x 260, 440 x 320). -on: a bright screen with shapes (opacity on); -off: the screen dark with a small moon
    reflection (opacity 1 - on). Ring -g1 around the tablet (opacity 0)."""
    ticks = "".join(f'<path d="M0 -165 V-140" stroke="{NAVY}" stroke-width="12" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 30))
    clock = (f'<g id="{pid}-cl"><g transform="translate(-300 0)"><circle r="190" fill="#fff" stroke="{NAVY}" stroke-width="14"/>'
             f'<circle r="172" fill="{NIGHT2}" opacity=".12"/>{ticks}'
             f'<g transform="translate(0 70) scale(.28)">{A4.moon(pid + "-m")}</g>'
             f'<path d="M0 0 L-62 36" stroke="{NAVY}" stroke-width="18" stroke-linecap="round"/><path d="M0 0 V-120" stroke="{NAVY}" stroke-width="12" stroke-linecap="round"/>'
             f'<circle r="16" fill="{NAVY}"/></g></g>')
    tab = (f'<rect x="40" y="-160" width="440" height="320" rx="40" fill="{SILVER}" stroke="{NAVY}" stroke-width="14"/>'
           f'<g id="{pid}-off" opacity="{1 - on}"><rect x="70" y="-130" width="380" height="260" rx="20" fill="#14204a"/>'
           f'<path d="M100 -110 L180 -110 L110 -40Z" fill="#fff" opacity=".12"/><g transform="translate(330 30) scale(.25)">{A4.moon(pid + "-m2")}</g></g>'
           f'<g id="{pid}-on" opacity="{on}"><rect x="70" y="-130" width="380" height="260" rx="20" fill="#bff7ff"/>'
           f'<circle cx="170" cy="-30" r="50" fill="{ORANGE}"/><rect x="250" y="-70" width="120" height="90" rx="14" fill="{GREEN}"/>'
           f'<path d="M100 90 H420" stroke="#ffd23f" stroke-width="22" stroke-linecap="round"/></g>')
    return (f'<g id="{pid}">{clock}{tab}<g transform="translate(-300 0)">{ring(pid + "-g0", 220)}</g>'
            f'<g transform="translate(260 0)">{ring(pid + "-g1", 260)}</g></g>')
