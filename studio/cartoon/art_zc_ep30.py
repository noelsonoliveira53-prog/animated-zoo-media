"""zc_ep30 "Whose Tail Is This? Guess With Milo": new props only (no new character, place or rig; nothing existing is redrawn).
  bigbush   a tall leafy bush that hides a whole zebra (drawn over the actors), green or jungle green
  ztail     the zebra's tail as the first clue: white with black stripes and a black tuft, hanging from (0, 0); -sw swishes about (0, 0)
  mtail     the second clue: a brown tail coming up from below and curling round a branch (Mango's colours); -sq squeezes
  ftail     the third clue: a big fluffy white tail with a dark-grey outline (the Arctic fox's colours); -sw swishes about its base (0, 0)
  drift     a snowdrift that hides a whole fox (drawn over the actors)
  flies     three little cartoon flies, -f0 -f1 -f2 (each moves on its own)
  qtail     a big yellow question mark (clue boards)
"""
import art, art2
import art_zc_ep11 as A11          # ZEB colours (read only)
import art_zc_ep18 as A18          # AFOX colours (read only)
import art_zc_ep04 as A4           # _limb for Mango's tail (read only)

INK = art.INK
ZEB, AFOX, MON = A11.ZEB, A18.AFOX, art2.MON


def _ol(shapes, ln, w=9): return f'<g fill="{ln}" stroke="{ln}" stroke-width="{w * 2}" stroke-linejoin="round" stroke-linecap="round">{shapes}</g>'


def bigbush(pid, dark="#1f6a36", mid="#3fa65a", light="#57c078", leaf="#6fd08a"):
    """A tall leafy bush, (0, 0) the middle of its bottom, about 760 wide and 700 tall: a zebra (scale .9) stands hidden behind it. -leaves rustle."""
    blobs = [(-280, -120, 140), (-150, -300, 170), (40, -420, 190), (220, -300, 170), (300, -120, 140), (-90, -110, 150), (110, -130, 160),
             (-40, -260, 170), (150, -520, 120), (-120, -480, 120)]
    sh = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in blobs)
    hl = "".join(f'<circle cx="{x - r * .2:.0f}" cy="{y - r * .25:.0f}" r="{r * .55:.0f}" fill="{light}" opacity=".8"/>' for x, y, r in blobs)
    lv = "".join(f'<path d="M{x} {y} q26 -30 54 0 q-26 22 -54 0Z" fill="{leaf}" opacity=".95"/>' for x, y in
                 ((-220, -260), (40, -560), (200, -380), (-80, -170), (120, -90), (-300, -120), (260, -200), (-140, -470), (60, -300)))
    return f'<g id="{pid}"><g id="{pid}-leaves">{_ol(sh, dark, 8)}<g fill="{mid}">{sh}</g>{hl}{lv}</g></g>'


def ztail(pid, c=ZEB):
    """The zebra's tail, big: it hangs from (0, 0) down and to the left, about 420 long; white with black bands and a black tuft at the tip
    (the same tail the zebra rig carries, drawn bigger). -sw is the part that swishes (rotate it about 0 0)."""
    d = "M0 0 C-30 90 -70 170 -90 300"
    bands = "".join(f'<path d="M{x - 26} {y} l52 -8" stroke="{c["stripe"]}" stroke-width="16" stroke-linecap="round"/>' for x, y in ((-8, 50), (-26, 110), (-46, 170), (-64, 230)))
    tuft = f'<path d="M-92 280 C-150 330 -140 420 -100 470 C-80 430 -60 420 -40 470 C-20 400 -40 320 -92 280Z" fill="{c["stripe"]}" stroke="{c["line"]}" stroke-width="10" stroke-linejoin="round"/>'
    return (f'<g id="{pid}"><g id="{pid}-sw"><path d="{d}" stroke="{c["line"]}" stroke-width="58" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{c["fill"]}" stroke-width="38" fill="none" stroke-linecap="round"/>{bands}{tuft}</g></g>')


def mtail(pid, c=MON):
    """The second clue: a branch (about 900 wide, (0, 0) its middle) and a long brown tail coming up from below and curling round it twice,
    the tip hooked over the top (Nat Geo Kids: a prehensile tail "can grasp"). -sq is the curl (scale it a little to squeeze)."""
    br = (f'<rect x="-450" y="-36" width="900" height="64" rx="30" fill="#8a6238" stroke="{INK}" stroke-width="8"/>'
          f'<path d="M-380 -10 h150 M-120 4 h110 M160 -12 h170" stroke="#6a4a26" stroke-width="7" stroke-linecap="round"/>')
    up = "M-60 520 C-80 380 -40 220 -20 80 C-10 30 -60 -10 -60 -50"
    curl = ("M-60 -50 C-60 -90 20 -90 30 -40 C40 10 -10 50 30 60 C70 70 90 20 80 -20 C70 -70 120 -90 140 -50 "
            "C150 -20 120 0 110 -20")
    return (f'<g id="{pid}">{br}<g id="{pid}-sq">{A4._limb(up, 26, c)}{A4._limb(curl, 26, c)}</g></g>')


def ftail(pid, c=AFOX):
    """The third clue: the Arctic fox's own bushy tail (art_zc_ep18.arctic_fox's tail shape), drawn 2.2 times bigger, its base at (0, 0) on the
    right, the fluffy end out to the left and up. -sw swishes (rotate it about 0 0)."""
    ln = c["line"]
    d = "M-130 -190 C-230 -240 -330 -210 -350 -130 C-362 -70 -320 -40 -280 -60 C-250 -110 -200 -150 -130 -140Z"
    fur = '<path d="M-300 -150 q30 -30 80 -30 M-320 -100 q10 -20 30 -30" stroke="#e3e5e6" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return (f'<g id="{pid}"><g id="{pid}-sw"><g transform="scale(2.2) translate(130 165)">{_ol(f"<path d=\"{d}\"/>", ln, 4)}'
            f'<path d="{d}" fill="{c["fill"]}"/>{fur}</g></g></g>')


def drift(pid):
    """A big snowdrift, (0, 0) the middle of its bottom, about 820 wide and 430 tall: a fox (scale 1.0) lies hidden behind it."""
    d = "M-420 0 C-430 -120 -330 -200 -240 -230 C-200 -330 -60 -380 40 -350 C120 -440 300 -400 330 -280 C420 -240 440 -100 420 0Z"
    return (f'<g id="{pid}"><path d="{d}" fill="#f4f9ff" stroke="#8aa3bd" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M-300 -150 C-240 -200 -160 -220 -100 -210 M80 -300 C140 -330 220 -320 260 -280" stroke="#dbe8f4" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M-380 -40 C-200 -10 200 -10 380 -40" stroke="#dbe8f4" stroke-width="16" fill="none" stroke-linecap="round"/></g>')


def _fly(q):
    return (f'<g id="{q}"><ellipse cx="-14" cy="-22" rx="20" ry="12" fill="#dff3ff" stroke="#5a6b78" stroke-width="5" transform="rotate(-30 -14 -22)"/>'
            f'<ellipse cx="14" cy="-22" rx="20" ry="12" fill="#dff3ff" stroke="#5a6b78" stroke-width="5" transform="rotate(30 14 -22)"/>'
            f'<ellipse cx="0" cy="0" rx="24" ry="18" fill="#3b3f4a" stroke="#22252c" stroke-width="5"/>'
            f'<circle cx="16" cy="-4" r="8" fill="#ffffff"/><circle cx="18" cy="-4" r="4" fill="#22252c"/></g>')


def flies(pid, pts=((-90, -40), (40, -110), (110, 20))):
    """Three little cartoon flies around (0, 0): -f0 -f1 -f2 (each one moves on its own)."""
    return f'<g id="{pid}">' + "".join(f'<g transform="translate({x} {y})">{_fly(f"{pid}-f{k}")}</g>' for k, (x, y) in enumerate(pts)) + '</g>'


def qtail(pid, col="#ffd23f"):
    """A big question mark, (0, 0) its middle, about 260 tall."""
    return (f'<g id="{pid}"><path d="M-60 -60 C-60 -140 70 -150 70 -70 C70 -20 0 -10 0 40" stroke="{INK}" stroke-width="58" fill="none" stroke-linecap="round"/>'
            f'<path d="M-60 -60 C-60 -140 70 -150 70 -70 C70 -20 0 -10 0 40" stroke="{col}" stroke-width="34" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="110" r="30" fill="{col}" stroke="{INK}" stroke-width="12"/></g>')
