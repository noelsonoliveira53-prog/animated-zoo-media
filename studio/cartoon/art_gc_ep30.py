"""Art for gc_ep30 "How Does Soap Clean Our Hands?" (Gizmo Explains, daily run Dec 23 2026, session_014CFVfVzvD6q3Q3t9FGX5s6): no new place (the
story uses the kitchen, the bathroom sink, the work bench, the lab and the picture board); the props: a mixing bowl of cookie dough with a stick of
butter, a tray of cookies, the tap's running water with a bar of soap and a cloud of bubbles on the sink, a bar of soap on the bench, and the board
pictures (a hand with buttery spots that water beads off, a soap molecule shaped like a tadpole, soap molecules closing round a drop of grease into a
little ball that the water carries off, the steps of washing, the places to scrub).
Nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own."""
import math, random
import art
from art import SUN
from art_gizmo import NAVY, ACC, SILVER, STEEL, ORANGE, B1, B2
from art_gc_ep22 import at, ring
from art_gc_ep23 import PINK, PINKL, VIOLET, YEL, WATER, WLINE, FOAM

BUTTER = "#ffd84a"; BUTTERD = "#e0a92a"; DOUGH = "#f1cf94"; DOUGHD = "#c99a5a"; CHOC = "#6b4226"; BOWL = "#7fc8f0"; SOAP = "#9fe3c9"; SOAPD = "#4fb08e"
BUB = "#eaf8ff"; GERM = "#9be08a"; GERMD = "#4f9a4a"; HEAD = "#4fa8ff"; TAIL = "#ffb347"


def bubbles(pts, op=1):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BUB}" fill-opacity=".85" stroke="#7fb8dd" stroke-width="5"/>'
                   f'<path d="M{x - r * .45:.0f} {y - r * .2:.0f} q{r * .2:.0f} {-r * .35:.0f} {r * .5:.0f} {-r * .4:.0f}" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y, r in pts)


def bowl(pid):
    """a blue mixing bowl of cookie dough on the counter (bottom at y 0) with chocolate bits, a wooden spoon in it; a stick of butter on its paper
    at the right, a bite of it scooped out"""
    b = (f'<path d="M-200 -170 H200 C196 -60 120 0 0 0 C-120 0 -196 -60 -200 -170Z" fill="{BOWL}" stroke="{NAVY}" stroke-width="11" stroke-linejoin="round"/>'
         f'<path d="M-190 -170 C-150 -240 150 -240 190 -170Z" fill="{DOUGH}" stroke="{NAVY}" stroke-width="9"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{CHOC}"/>' for x, y in ((-110, -192), (-40, -210), (40, -196), (110, -186), (0, -180)))
         + f'<path d="M-160 -120 H160" stroke="#fff" stroke-width="10" opacity=".5"/>'
         + f'<path d="M30 -200 L140 -360" stroke="{NAVY}" stroke-width="26" stroke-linecap="round"/><path d="M30 -200 L140 -360" stroke="#d9a066" stroke-width="13" stroke-linecap="round"/>')
    butter = (f'<g transform="translate(330 0)"><rect x="-120" y="-18" width="240" height="18" rx="6" fill="#fff" stroke="{NAVY}" stroke-width="6"/>'
              f'<path d="M-100 -18 V-80 H60 Q70 -60 90 -66 L100 -18Z" fill="{BUTTER}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
              f'<path d="M-80 -64 H30" stroke="#fff6b8" stroke-width="9" stroke-linecap="round"/></g>')
    return f'<g id="{pid}">{b}{butter}</g>'


def tray(pid):
    """a tray of round cookies with chocolate bits on the counter (bottom at y 0); -c the cookies (opacity 0: the engine shows them)"""
    t = f'<rect x="-260" y="-30" width="520" height="30" rx="12" fill="{SILVER}" stroke="{NAVY}" stroke-width="9"/>'
    ck = "".join(f'<g transform="translate({x} -54)"><ellipse rx="62" ry="28" fill="{DOUGHD}" stroke="{NAVY}" stroke-width="8"/>'
                 f'<circle cx="-20" cy="-6" r="8" fill="{CHOC}"/><circle cx="16" cy="4" r="8" fill="{CHOC}"/><circle cx="26" cy="-10" r="6" fill="{CHOC}"/></g>' for x in (-170, 0, 170))
    return f'<g id="{pid}">{t}<g id="{pid}-c" opacity="0">{ck}</g></g>'


def tapwater(pid):
    """the bathroom sink (art_gc_ep12.bg_gsink): -w the water running from the tap's mouth (1250, 410) into the basin (opacity 0), -s a green bar
    of soap on the sink's left edge, -b a cloud of bubbles over the basin (opacity 0). Drawn in the place's own coordinates (prop at 0, 0)."""
    w = (f'<g id="{pid}-w" opacity="0"><path d="M1236 420 C1232 460 1240 490 1236 530 H1264 C1260 490 1268 460 1264 420Z" fill="{WATER}" stroke="{WLINE}" stroke-width="5"/>'
         f'<path d="M1246 440 V510" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
         f'<ellipse cx="1250" cy="532" rx="60" ry="12" fill="{WATER}" stroke="{WLINE}" stroke-width="4"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{WATER}" stroke="{WLINE}" stroke-width="3"/>' for x, y in ((1196, 516), (1306, 512), (1180, 500), (1320, 498))) + '</g>')
    s = (f'<g id="{pid}-s"><g transform="translate(960 520)"><rect x="-70" y="-50" width="140" height="56" rx="24" fill="{SOAP}" stroke="{NAVY}" stroke-width="8"/>'
         f'<path d="M-40 -34 H20" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>' + bubbles(((-50, -70, 16), (30, -78, 12))) + '</g></g>')
    b = f'<g id="{pid}-b" opacity="0">' + bubbles(((1080, 470, 34), (1150, 440, 26), (1230, 470, 40), (1320, 450, 30), (1400, 476, 24), (1120, 400, 18), (1290, 392, 20), (1200, 360, 16))) + '</g>'
    return f'<g id="{pid}">{s}{w}{b}</g>'


def soapbar(pid):
    """a bar of soap on the bench (bottom at y 0), with two bubbles"""
    return (f'<g id="{pid}"><rect x="-130" y="-90" width="260" height="90" rx="40" fill="{SOAP}" stroke="{NAVY}" stroke-width="11"/>'
            f'<path d="M-80 -62 H50" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/>' + bubbles(((-60, -130, 26), (60, -150, 20), (10, -196, 14))) + '</g>')


def _hand(col, dark):
    """a big round cartoon hand, palm towards us, fingers up (palm about x -170..170, y -330..0; fingers to y -620)"""
    fingers = "".join(f'<rect x="{x - 42}" y="{y}" width="84" height="{-y - 250}" rx="42" fill="{col}" stroke="{NAVY}" stroke-width="12"/>' for x, y in ((-120, -560), (-40, -620), (40, -610), (120, -540)))
    thumb = f'<path d="M150 -200 C230 -240 290 -300 300 -350 C306 -390 250 -400 230 -360 C210 -320 180 -290 140 -280Z" fill="{col}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
    palm = f'<path d="M-170 -330 H170 V-120 C170 -40 100 0 0 0 C-100 0 -170 -40 -170 -120Z" fill="{col}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
    lines = f'<path d="M-110 -200 C-50 -170 50 -170 110 -210 M-100 -120 C-40 -100 40 -100 90 -130" stroke="{dark}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return fingers + thumb + palm + lines


def _germ(x, y, s=1.0):
    """a tiny friendly germ: a little green blob with dots and a smile (not scary)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 C-34 -26 -10 -34 0 -30 C14 -38 36 -22 30 0 C36 22 12 34 0 30 C-14 36 -36 22 -30 0Z" fill="{GERM}" stroke="{GERMD}" stroke-width="6"/>'
            f'<circle cx="-9" cy="-6" r="4" fill="{NAVY}"/><circle cx="9" cy="-6" r="4" fill="{NAVY}"/><path d="M-8 8 Q0 14 8 8" stroke="{NAVY}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def bd_hand(pid):
    """Pal's hand, big: -g buttery yellow spots on the palm and fingers; -d drops of water beading up on the spots and rolling off (opacity 0);
    -m three tiny germs held in the grease (opacity 0); -b bubbles all over (opacity 0); -k a clean sparkle (opacity 0)"""
    h = _hand(PINK, "#e57aae")
    g = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BUTTER}" stroke="{BUTTERD}" stroke-width="7" opacity=".95"/>' for x, y, rx, ry in
                ((-60, -220, 80, 46), (70, -120, 70, 40), (-120, -470, 30, 46), (40, -530, 30, 50), (110, -250, 44, 30)))
    d = "".join(f'<path d="M{x} {y - 26} C{x + 18} {y - 6} {x + 20} {y + 14} {x} {y + 16} C{x - 20} {y + 14} {x - 18} {y - 6} {x} {y - 26}Z" fill="{WATER}" stroke="{WLINE}" stroke-width="6"/>'
                f'<circle cx="{x - 5}" cy="{y + 2}" r="5" fill="#fff"/>' for x, y in ((-80, -236), (-30, -214), (60, -136), (100, -110), (-120, -480), (40, -540)))
    roll = "".join(f'<path d="M{x} {y - 26} C{x + 18} {y - 6} {x + 20} {y + 14} {x} {y + 16} C{x - 20} {y + 14} {x - 18} {y - 6} {x} {y - 26}Z" fill="{WATER}" stroke="{WLINE}" stroke-width="6"/>' for x, y in ((-200, -80), (210, -60), (-230, -300)))
    m = _germ(-40, -230, 1.0) + _germ(80, -116, .9) + _germ(-120, -470, .8)
    b = bubbles(((-90, -230, 50), (20, -180, 40), (90, -270, 36), (-40, -110, 34), (70, -110, 44), (-120, -470, 34), (40, -540, 36), (130, -480, 28), (-40, -580, 26)))
    k = "".join(f'<path d="M{x} {y - 40} L{x + 10} {y - 10} L{x + 40} {y} L{x + 10} {y + 10} L{x} {y + 40} L{x - 10} {y + 10} L{x - 40} {y} L{x - 10} {y - 10}Z" fill="#fff" stroke="{NAVY}" stroke-width="6"/>' for x, y in ((-330, -460), (330, -520), (-300, -120), (330, -150)))
    return (f'<g id="{pid}"><g transform="translate(0 -10)">{h}<g id="{pid}-g">{g}</g><g id="{pid}-m" opacity="0">{m}</g><g id="{pid}-d" opacity="0">{d}{roll}</g>'
            f'<g id="{pid}-b" opacity="0">{b}</g></g><g id="{pid}-k" opacity="0">{k}</g></g>')


def _tadpole(x, y, rot=0, s=1.0, face=True):
    """one soap molecule drawn like a tadpole: a round blue head (it loves water) and a long wavy orange tail (it loves grease); the head is at (x, y), the tail
    points along rot (0 = to the right)"""
    tail = f'<path d="M30 0 C90 -40 130 40 190 0 C230 -26 250 0 270 0" stroke="{NAVY}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M30 0 C90 -40 130 40 190 0 C230 -26 250 0 270 0" stroke="{TAIL}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    head = f'<circle r="56" fill="{HEAD}" stroke="{NAVY}" stroke-width="11"/><circle cx="-18" cy="-20" r="14" fill="#fff" opacity=".8"/>'
    if face: head += f'<circle cx="-14" cy="0" r="7" fill="{NAVY}"/><circle cx="14" cy="0" r="7" fill="{NAVY}"/><path d="M-14 18 Q0 28 14 18" stroke="{NAVY}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{tail}{head}</g>'


def bd_mol(pid):
    """one soap molecule, big, across the board: the head at the left, the tail to the right; -w water drops beside the head (opacity 0), -o a drop of
    yellow grease at the tail's end (opacity 0); -h / -t rings around the head and the tail (opacity 0)"""
    mol = f'<g id="{pid}-mo">{_tadpole(-300, -320, 0, 1.9)}</g>'
    w = "".join(f'<path d="M{x} {y - 40} C{x + 28} {y - 10} {x + 30} {y + 22} {x} {y + 24} C{x - 30} {y + 22} {x - 28} {y - 10} {x} {y - 40}Z" fill="{WATER}" stroke="{WLINE}" stroke-width="7"/>' for x, y in ((-560, -420), (-600, -280), (-520, -170)))
    o = f'<path d="M330 -380 C430 -400 520 -340 500 -270 C480 -200 360 -210 320 -260 C290 -300 290 -370 330 -380Z" fill="{BUTTER}" stroke="{BUTTERD}" stroke-width="9"/>'
    rh = f'<g transform="translate(-300 -320)">{ring(pid + "-h", 140)}</g>'
    rt = f'<g transform="translate(110 -320)">{ring(pid + "-t", 200)}</g>'
    return f'<g id="{pid}"><g id="{pid}-w" opacity="0">{w}</g><g id="{pid}-o" opacity="0">{o}</g>{mol}{rh}{rt}</g>'


def bd_ball(pid):
    """soap closing round grease: -m the whole ball (the engine slides it off to the right on the water): a yellow drop of grease with two specks of dirt
    and a tiny germ in it, and -r twelve soap molecules all round it, tails pointing in, heads out (opacity 0); -a a band of running water along the
    bottom with arrows to the right (opacity 0)"""
    grease = (f'<path d="M-150 -330 C-140 -440 140 -450 150 -330 C160 -220 60 -180 0 -190 C-80 -180 -160 -230 -150 -330Z" fill="{BUTTER}" stroke="{BUTTERD}" stroke-width="9"/>'
              f'<circle cx="-50" cy="-350" r="16" fill="#8a5a32"/><circle cx="60" cy="-280" r="12" fill="#8a5a32"/>' + _germ(20, -370, .9))
    ring_ = "".join(_tadpole(round(math.cos(a) * 290), round(-320 + math.sin(a) * 250), round(math.degrees(a)) + 180, .62, face=False)
                    for a in [2 * math.pi * k / 12 for k in range(12)])
    water = (f'<path d="M-700 -70 C-500 -110 -300 -40 -100 -80 C100 -120 300 -40 500 -80 C600 -100 650 -90 700 -80 V0 H-700Z" fill="{WATER}" stroke="{WLINE}" stroke-width="9"/>'
             + "".join(art.arrow(f"{pid}-a{k}", x, -40, x + 170, -40, "#fff") for k, x in enumerate((-560, -180, 200))))
    return f'<g id="{pid}"><g id="{pid}-a" opacity="0">{water}</g><g id="{pid}-m">{grease}<g id="{pid}-r" opacity="0">{ring_}</g></g></g>'


def _panel(x, inner, k, pid):
    return (f'<g id="{pid}-s{k}" opacity="0"><g transform="translate({x} 0)"><rect x="-160" y="-560" width="320" height="520" rx="34" fill="#e8f6ff" stroke="{NAVY}" stroke-width="11"/>'
            f'<circle cx="-110" cy="-510" r="34" fill="{SUN}" stroke="{NAVY}" stroke-width="7"/><path d="M-118 -528 h10 v40" stroke="{NAVY}" stroke-width="0"/>'
            + "".join(f'<circle cx="{-128 + 14 * j}" cy="-510" r="5" fill="{NAVY}"/>' for j in range(k))
            + f'{inner}</g></g>')


def bd_steps(pid):
    """the steps of washing, four panels in a row (each -s1..-s4, opacity 0, with dots for its number): 1 wet (a tap and a drop), 2 soap and
    lather (a bar and bubbles), 3 scrub (a stopwatch at twenty seconds and two hands), 4 rinse and dry (water and a towel)"""
    tap = (f'<path d="M-40 -440 V-400 Q-40 -380 -20 -380 H50" stroke="{STEEL}" stroke-width="30" fill="none" stroke-linecap="round"/>'
           f'<path d="M30 -370 C26 -320 34 -270 30 -230 H58 C54 -270 62 -320 58 -370Z" fill="{WATER}" stroke="{WLINE}" stroke-width="5"/>'
           f'<path d="M44 -200 C70 -160 72 -120 44 -110 C16 -120 18 -160 44 -200Z" fill="{WATER}" stroke="{WLINE}" stroke-width="7"/>')
    lather = (f'<g transform="translate(0 -170)"><rect x="-90" y="-60" width="180" height="64" rx="28" fill="{SOAP}" stroke="{NAVY}" stroke-width="8"/></g>'
              + bubbles(((-60, -330, 44), (40, -350, 54), (0, -440, 34), (80, -260, 28), (-90, -250, 26))))
    watch = (f'<g transform="translate(0 -330)"><rect x="-20" y="-150" width="40" height="30" rx="8" fill="{STEEL}" stroke="{NAVY}" stroke-width="6"/>'
             f'<circle r="120" fill="#fff" stroke="{NAVY}" stroke-width="12"/><path d="M0 0 L0 -96 A96 96 0 0 1 91 -30Z" fill="{ACC}" opacity=".8"/>'
             + "".join(f'<path d="M0 -104 V-88" stroke="{NAVY}" stroke-width="6" transform="rotate({a})"/>' for a in range(0, 360, 30))
             + f'<path d="M0 0 L91 -30" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/><circle r="12" fill="{NAVY}"/></g>'
             + bubbles(((-100, -150, 24), (100, -140, 20))))
    dry = (f'<path d="M-30 -460 C-34 -420 -26 -380 -30 -340 H-2 C-6 -380 2 -420 -2 -460Z" fill="{WATER}" stroke="{WLINE}" stroke-width="5"/>'
           f'<path d="M-110 -300 H110 V-110 Q0 -80 -110 -110Z" fill="#ffb35c" stroke="#c97a2a" stroke-width="9"/><path d="M-110 -150 H110" stroke="#fff" stroke-width="14" opacity=".7"/>')
    return f'<g id="{pid}">' + "".join(_panel(x, inner, k + 1, pid) for k, (x, inner) in enumerate(zip((-540, -180, 180, 540), (tap, lather, watch, dry)))) + "</g>"


def bd_spots(pid):
    """where to scrub: two hands side by side, the left one shows its back, the right one its fingertips; rings (opacity 0): -r1 the back of the
    hand, -r2 between the fingers, -r3 under the nails"""
    left = at(-300, 0, _hand(PINK, "#e57aae") + f'<rect x="-150" y="-320" width="300" height="10" fill="none"/>', .82)
    nails = "".join(f'<path d="M{x - 26} {y + 18} Q{x} {y - 4} {x + 26} {y + 18}" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, y in ((-120, -560), (-40, -620), (40, -610), (120, -540)))
    right = at(320, 0, _hand(PINKL, "#ff9ccb") + nails, .82)
    r1 = f'<g transform="translate(-300 -170)">{ring(pid + "-r1", 150)}</g>'
    r2 = f'<g transform="translate(-300 -400)">{ring(pid + "-r2", 90)}</g>'
    r3 = f'<g transform="translate(320 -470)">{ring(pid + "-r3", 100)}</g>'
    return f'<g id="{pid}">{left}{right}{r1}{r2}{r3}</g>'
