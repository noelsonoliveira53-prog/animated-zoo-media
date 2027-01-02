"""Art for gc_ep19 "How Do Snowflakes Form?" (Gizmo Explains, daily run Dec 11 2026, session_014CFVfWH25ftXXW1FSLzSat): no new place (the
episode uses glab, gbench, gpark, gtrack, gc_ep07's gsnow, gc_ep03's winter window in gwindow, and the board) and the props: a cold cloud with a
thermometer below freezing and snow falling from it; a tiny speck of dust seen very big, with water vapor dots that freeze onto it into a small
six-sided ice crystal, then six arms, then branches; a big snowflake whose six arms are counted one by one; a cloud with one snowflake that gets
heavier and falls; three kinds of snow crystals (a flat plate, a star with branches, a long needle); two snowflakes that are not the same; three
small crystals that stick together into one snowflake; one clear crystal next to a white heap of snow that bounces light.
Registered nothing: props only, nothing that exists changes. Props are drawn around (0, 0); a part the engine moves has no transform of its own
(its place and size are on a group inside it)."""
import math
from art_gizmo import NAVY, ACC
import art_gc_ep03 as A3
import art_gc_ep07 as A7

ICE = "#c9efff"; ICE2 = "#a6e0fa"; ICED = "#2f80c0"; VAP = "#ffffff"; SNOW = "#f6fbff"; SNOWD = "#c7d8ea"; SUNY = "#ffd23f"
DUST = "#a0784a"; DUSTD = "#5e4226"


def ring(pid, r, op=0, col=ACC, w=14):
    return f'<g id="{pid}" opacity="{op}"><circle r="{r}" fill="none" stroke="{NAVY}" stroke-width="{w + 10}"/><circle r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/></g>'


def hexagon(r, fill=ICE, line=ICED, w=10, extra=""):
    pts = " ".join(f"{r * math.cos(math.pi / 3 * k):.0f},{r * math.sin(math.pi / 3 * k):.0f}" for k in range(6))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def arm(L=170, w=16, branches=True):
    """one arm of a snowflake, pointing up from (0, 0): an ice-blue outline under white"""
    d = f"M0 0 V-{L}"
    if branches: d += f" M0 -{L * .58:.0f} l-{L * .26:.0f} -{L * .26:.0f} M0 -{L * .58:.0f} l{L * .26:.0f} -{L * .26:.0f} M0 -{L * .3:.0f} l-{L * .17:.0f} -{L * .17:.0f} M0 -{L * .3:.0f} l{L * .17:.0f} -{L * .17:.0f}"
    return (f'<path d="{d}" stroke="{ICED}" stroke-width="{w + 14}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="#ffffff" stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def flake(L=170, w=16, branches=True, centre=True):
    out = "".join(f'<g transform="rotate({a})">{arm(L, w, branches)}</g>' for a in range(0, 360, 60))
    if centre: out += hexagon(L * .2, "#ffffff", ICED, 8)
    return out


def _speck(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-40 -10 L-20 -38 L14 -34 L40 -8 L34 26 L4 40 L-30 30Z" fill="{DUST}" stroke="{DUSTD}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="-6" cy="-10" r="7" fill="{DUSTD}"/><circle cx="16" cy="12" r="5" fill="{DUSTD}"/></g>')


def _thermo_cold(pid):
    """gc_ep07's thermometer with its 0°C / 32°F mark shown and the red line held LOW (under the mark): colder than freezing."""
    t = A7.thermo(pid)
    t = t.replace(f'<g id="{pid}-mark" opacity="0">', f'<g id="{pid}-mark" opacity="1">')
    t = t.replace(f'<g id="{pid}-red"><rect x="-18" y="-300" width="36" height="300"', f'<g id="{pid}-red"><rect x="-18" y="-150" width="36" height="150"')
    return t


# ================================================================== the cold cloud
def coldcloud(pid, snow=0):
    """A white cloud (centre about (-120, -120), about 560 wide) with gc_ep03's falling snow under it (-cl-snow, opacity snow) and, at the right,
    a thermometer whose red line sits under the freezing mark (0°C, 32°F): -th (opacity 0, the engine shows it). Ring -g0 around the cloud."""
    return (f'<g id="{pid}"><g transform="translate(-140 -110)">{A3.cloud(pid + "-cl").replace(f"{pid}-cl-snow" + chr(34) + " opacity=" + chr(34) + "0", f"{pid}-cl-snow" + chr(34) + " opacity=" + chr(34) + str(snow))}</g>'
            f'<g id="{pid}-th" opacity="0"><g transform="translate(390 170) scale(.8)">{_thermo_cold(pid + "-t")}</g></g>'
            f'<g transform="translate(-140 -100)">{ring(pid + "-g0", 300)}</g></g>')


# ================================================================== from a speck to a snowflake
def start(pid, stage=0):
    """Very big, in a round 'magnifier' window (r 330, centre (0, 0)): a tiny speck of dust in the middle (-sp, always); water vapor as little
    white dots all around (-v, opacity 1 when stage 0, the engine moves them in); -hx: a small clear six-sided ice crystal around the speck;
    -ar: six arms (each -a0 ... -a5); -br: the branches on the arms. Shown by stage (1 = crystal, 2 = arms, 3 = branches), opacity 0 otherwise.
    Ring -g0 around the speck (opacity 0)."""
    dots = ""
    for k in range(18):
        a = k * 2 * math.pi / 18 + (.17 if k % 2 else 0); r = 205 + 55 * ((k * 7) % 3)
        dots += f'<circle cx="{r * math.cos(a):.0f}" cy="{r * math.sin(a):.0f}" r="24" fill="{VAP}" stroke="{ICED}" stroke-width="6"/>'
    arms = "".join(f'<g id="{pid}-a{k}" opacity="{1 if stage >= 2 else 0}"><g transform="rotate({60 * k})">{arm(250, 22, False)}</g></g>' for k in range(6))
    br = "".join(f'<g transform="rotate({60 * k})"><path d="M0 -150 l-60 -60 M0 -150 l60 -60 M0 -85 l-38 -38 M0 -85 l38 -38" stroke="{ICED}" stroke-width="34" fill="none" stroke-linecap="round"/>'
                 f'<path d="M0 -150 l-60 -60 M0 -150 l60 -60 M0 -85 l-38 -38 M0 -85 l38 -38" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round"/></g>' for k in range(6))
    return (f'<g id="{pid}"><circle r="340" fill="#dff3ff" stroke="{NAVY}" stroke-width="16"/><circle r="322" fill="none" stroke="{ACC}" stroke-width="10" opacity=".7"/>'
            f'<g id="{pid}-v" opacity="{1 if stage == 0 else 0}">{dots}</g>'
            f'<g id="{pid}-br" opacity="{1 if stage >= 3 else 0}">{br}</g>{arms}'
            f'<g id="{pid}-hx" opacity="{1 if stage >= 1 else 0}">{hexagon(108, ICE, ICED, 14, "fill-opacity=" + chr(34) + ".75" + chr(34))}</g>'
            f'{_speck(1.7)}{ring(pid + "-g0", 150)}</g>')


# ================================================================== count the six arms
def six(pid, nums=0):
    """A big snowflake (arm length 260) with six arms -a0 ... -a5 (each its own group) and a number badge at each arm tip -n0 ... -n5
    (1 to 6, opacity nums; the engine shows them one by one). Ring -g0 around the whole flake (opacity 0)."""
    out = ""
    for k in range(6):
        a = math.radians(60 * k - 90); x, y = 345 * math.cos(a), 345 * math.sin(a)
        out += f'<g id="{pid}-a{k}"><g transform="rotate({60 * k})">{arm(260, 24)}</g></g>'
        out += (f'<g id="{pid}-n{k}" opacity="{nums}"><circle cx="{x:.0f}" cy="{y:.0f}" r="54" fill="{SUNY}" stroke="{NAVY}" stroke-width="10"/>'
                f'<text x="{x:.0f}" y="{y + 22:.0f}" font-family="Fredoka, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="66" fill="{NAVY}" text-anchor="middle">{k + 1}</text></g>')
    return f'<g id="{pid}">{out}{hexagon(56, "#ffffff", ICED, 10)}{ring(pid + "-g0", 420)}</g>'


# ================================================================== it gets heavy and falls
def falling(pid):
    """A cloud at the top (centre (0, -260)), snowy ground at the bottom (top y 330), and one snowflake -f just under the cloud (its own group,
    no transform: the engine moves it down about 430). -trail: three little dashes above the flake (opacity 0)."""
    trail = "".join(f'<path d="M{x} -175 v30" stroke="{ACC}" stroke-width="12" stroke-linecap="round"/>' for x in (-50, 0, 50))
    return (f'<g id="{pid}"><path d="M-460 330 C-200 300 200 300 460 330 V400 H-460Z" fill="{SNOW}" stroke="{SNOWD}" stroke-width="10"/>'
            f'<g transform="translate(0 -300) scale(.8)">{A3._cloud_shape("#ffffff")}</g>'
            f'<g id="{pid}-f"><g transform="translate(0 -60)"><g id="{pid}-trail" opacity="0">{trail}</g>{flake(115, 16)}</g></g></g>')


# ================================================================== three kinds of crystals
def shapes(pid, show=1):
    """Three round cards in a row (centres x -340, 0, 340, r 160): -k0 a flat six-sided plate, -k1 a star with branches, -k2 a long thin
    needle (a narrow six-sided column). Opacity show each; the engine shows them one by one."""
    def card(k, x, inner):
        return (f'<g id="{pid}-k{k}" opacity="{show}"><circle cx="{x}" cy="0" r="160" fill="#ffffff" stroke="{NAVY}" stroke-width="12"/>'
                f'<circle cx="{x}" cy="0" r="142" fill="{ACC}" opacity=".18"/><g transform="translate({x} 0)">{inner}</g></g>')
    plate = hexagon(105, ICE, ICED, 14) + hexagon(62, "none", "#ffffff", 9)
    star = flake(110, 14)
    needle = (f'<g transform="rotate(-30)"><rect x="-22" y="-120" width="44" height="240" rx="6" fill="{ICE}" stroke="{ICED}" stroke-width="12"/>'
              f'<path d="M0 -110 V110" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>')
    return f'<g id="{pid}">{card(0, -340, plate)}{card(1, 0, star)}{card(2, 340, needle)}</g>'


# ================================================================== no two the same
def twins(pid):
    """Two snowflakes side by side (centres x -250 and 250, arms 170): -f0 with long simple branches, -f1 with short, many branches and a
    plate in its middle. Rings -g0, -g1 around each (opacity 0)."""
    other = "".join(f'<g transform="rotate({a})"><path d="M0 0 V-170 M0 -60 l-22 -12 M0 -60 l22 -12 M0 -95 l-28 -16 M0 -95 l28 -16 M0 -130 l-20 -12 M0 -130 l20 -12" '
                    f'stroke="{ICED}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M0 0 V-170 M0 -60 l-22 -12 M0 -60 l22 -12 M0 -95 l-28 -16 M0 -95 l28 -16 M0 -130 l-20 -12 M0 -130 l20 -12" '
                    f'stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/></g>' for a in range(0, 360, 60)) + hexagon(52, ICE, ICED, 10)
    return (f'<g id="{pid}"><g id="{pid}-f0"><g transform="translate(-250 0)">{flake(170, 16)}</g></g>'
            f'<g id="{pid}-f1"><g transform="translate(250 0)">{other}</g></g>'
            f'<g transform="translate(-250 0)">{ring(pid + "-g0", 215)}</g><g transform="translate(250 0)">{ring(pid + "-g1", 215)}</g></g>')


# ================================================================== crystals stick together
CLUMP = [((-330, 40), (-70, -30)), ((0, -200), (20, 60)), ((330, 40), (80, -40))]


def clump(pid):
    """Three small snow crystals (-c0, -c1, -c2, each its own group, no transform: the engine moves each by the offsets in CLUMP) that come
    together in the middle; -glow (opacity 0) a soft cyan ring around the clump they make."""
    cs = "".join(f'<g id="{pid}-c{k}"><g transform="translate({a[0]} {a[1]}) rotate({15 * k})">{flake(95, 12)}</g></g>' for k, (a, b) in enumerate(CLUMP))
    return f'<g id="{pid}">{cs}<g transform="translate(10 0)">{ring(pid + "-glow", 210)}</g></g>'


# ================================================================== clear, but snow looks white
def clearwhite(pid, light=0):
    """Left (x -300): one snow crystal drawn clear, like glass (pale blue lines, see-through middle, a little shine). Right (x 290): a heap of
    white snow (bottom y 200) with sun rays bouncing off it in many directions (-rays, opacity light). Rings -g0 / -g1 (opacity 0)."""
    clr = "".join(f'<g transform="rotate({a})"><path d="M0 0 V-170 M0 -100 l-44 -44 M0 -100 l44 -44 M0 -50 l-30 -30 M0 -50 l30 -30" stroke="{ICE2}" stroke-width="22" '
                  f'fill="none" stroke-linecap="round" stroke-opacity=".9"/><path d="M0 0 V-170" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/></g>' for a in range(0, 360, 60))
    clr += hexagon(40, "#ffffff", ICE2, 8, 'fill-opacity="0.25"')
    heap = (f'<path d="M50 200 C40 60 160 -60 290 -70 C420 -80 540 60 530 200Z" fill="{SNOW}" stroke="{SNOWD}" stroke-width="10"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#dbe8f6"/>' for x, y in ((180, 60), (300, 0), (420, 80), (250, 130), (370, 150))))
    rays = "".join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{SUNY}" stroke-width="14" stroke-linecap="round"/>'
                   for x1, y1, x2, y2 in ((200, -60, 130, -170), (290, -90, 290, -220), (380, -60, 460, -170), (470, 20, 580, -40), (120, 20, 20, -40)))
    sun = f'<circle cx="290" cy="-310" r="0" fill="{SUNY}"/>'
    return (f'<g id="{pid}"><g transform="translate(-300 0)">{clr}</g>{heap}<g id="{pid}-rays" opacity="{light}">{rays}{sun}</g>'
            f'<g transform="translate(-300 0)">{ring(pid + "-g0", 215)}</g><g transform="translate(290 10)">{ring(pid + "-g1", 225)}</g></g>')
