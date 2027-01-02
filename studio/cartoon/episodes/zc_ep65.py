"""zc_ep65: "How Do Ducks Stay Dry in the Pond?" - a cartoon fact lesson (2D, Farm week: Clover the lamb, Milo, Pearl the duck), told by FLOW
(docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of
2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three
Shorts", and the 3D music-and-sync process ("beat").

The story: one rainy day at the farm pond. Cold open on the promise: rain falls on a duck's back and every drop rolls off; Milo says his name, the
main intro. Part 1 (a problem of rain): Clover trots out for breakfast and gets soaking wet; she wishes for a dry coat; out paddles Pearl the duck,
in the pond, in the rain, and not drippy at all; a drop sits on her like a marble and rolls away; close up: the tiny hooks zip the feather shut; Milo:
she has one more secret, by her tail; the rain stops and Pearl paddles to the bank. Part 2 (a puzzle: what is she doing?): she bends her neck back and
pokes her beak in by her tail; an itch? no: a spot that makes oil; she spreads it over her feathers; oil on zipped feathers = a raincoat; Clover tries
it on her wool and gets fluff on her nose; it takes ducks a couple of hours a day; Pearl tests her coat: tail up, and dry. Part 3 (a problem of cold):
a chilly wind, cold water: is Pearl not cold? she naps, cosy; a fluffy feather floats down: down, hidden under the others, it holds warm air; the rain comes back: this time Clover runs to the barn and stays dry her own way (callback to the first scene); Milo's answer;
Pearl splashes in the puddle. Quiz, goodbye, like and subscribe, the intro.
Nobody is hurt, lost, scared, crying or trapped: wet wool is funny and drippy, nobody shivers or is ill, nobody touches the duck, Clover stays on the
bank (one hoof in the water). Pearl has no voice.

FACTS, read at the source on Jan 2 2027, about 12:45 AM ET (found by a web search, read by the session's page reader, which quoted these verbatim,
each under 125 characters; all eight pages loaded):
 [MDC]  Missouri Department of Conservation, "Water Off a Duck's Back" (mdc.mo.gov/blogs/discover-nature-notes/water-ducks-back, live, Mar 28 2021):
        "A gland near their tail, known as the uropygial or preen gland, has a wax-like, oily substance."   "Ducks dip their bills into it and
        spread it over their feathers from head to tail."   "This makes water literally roll off their backs, keeping them dry, warm, and afloat."
        "Contour feathers with vanes that function like zippers aid flight and keep ducks insulated from the water and cold."   "The feathers are
        interlocked with a system of barbs that hold air in."   "Down feathers next to the skin keep ducks warm."   "Duck feathers also trap air,
        which helps in floating."   "Ducks are constantly preening to repair feathers and keep them waterproof."
 [KQED] KQED Deep Look, "What Actually Makes Water Roll Off a Duck's Back?" (kqed.org/science/1968261, stored copy Dec 31 2026): "contour feathers are
        loaded with barbicels that interlock the neighboring barbs together like Velcro"   "birds rub their beaks against their preen gland to
        collect oil and then rub it over their feathers."   "These keep birds warm by trapping a layer of air next to their skin"   The structure
        alone "doesn't make them waterproof": "it's really the combination of the two" (hooks AND oil).
 [DU]   Ducks Unlimited, "Waterfowl Feathers" (ducks.org, stored copy Jan 1 2027, Dec 23 2010): "An oil gland at the base of the tail secretes a
        preening fluid"   "Waterfowl use their bills to distribute this fluid throughout their feathers while preening."   "Tightly interlocking
        barbules line the edge of each vane and hold them together like Velcro."   "Down feathers serve as an inner layer of insulation that traps
        warm air against a bird's body."   "Waterfowl spend a couple hours each day just caring for their feathers."
 [BS]   Bird Spot, "How do ducks stay dry in water?" (birdspot.co.uk, live): "a series of interlocking hooks called barbules"   "The oil repels water
        and helps to waterproof their feathers."   "The barbules also help trap air between the feathers and the skin which aids the duck's natural
        buoyancy."   (It also says the oil's "main purpose is to keep feathers healthy": so the film never says the oil does it alone.)
 [SF]   BBC Science Focus, "How are birds' feathers waterproofed?" (sciencefocus.com, live): "Birds pick up oil on their beaks, by rubbing against the
        uropygial or preen gland near the tail"   "As water cannot penetrate through the oil coating, the feather is waterproof."
 [SLH]  Science Learning Hub, "Wool fibre properties" (sciencelearn.org.nz/resources/875, stored copy Jan 1 2027): "Wool can absorb up to 30% of its
        weight in water without feeling wet."   [CFW] Campaign for Wool, "About Wool" (stored copy): "it is highly absorbent, and retains liquids".
        Discover magazine (live) was read too and not used.
 Said as: a duck's outside feathers have tiny hooks that hold on to each other like a zipper, which helps keep the water out [MDC, KQED, DU, BS];
 near the tail is a spot that makes oil, the duck rubs her beak on it and spreads it over her feathers [all five]; the oil helps keep the water out,
 zipped feathers AND oil are the raincoat [KQED, MDC, BS, SF]; ducks spend a couple of hours every day looking after their feathers [DU]; down
 feathers, close to the skin, under the others, hold warm air and keep the duck warm [MDC, KQED, DU].
 Not facts, said as what happens in THIS story: that Clover's wool is soaking wet and drinks up the rain like a sponge (wool does take up water
 [SLH, CFW]; its surface also sheds some rain [SLH], so nothing is said about sheep in general), Pearl's timing, the nap, the lost feather, the puddle.
 Read but NOT said: percentages, gland names, parasites, static electricity, ducklings, that air in the feathers helps a duck float (true [MDC, BS], cut for length). "Lambs have no oil" is NOT said (sheep have lanolin).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep16 as A16         # the lamb's kit points
import art_za_ep62 as A62         # mamaduck (Pearl), reedclump, splash, pondside
import art_zc_ep65 as A           # lamb_wet, Pearl's poses, the boards, pond_rain / barn_rain / bank
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with a 9:16 camera on every shot (the 16:9 middle, about 0.95 of its width tall, unless one is given), and the words written for the
    tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band (zc_ep47-64's helper)."""
    ws = kw.pop("words", ()); ph = kw.pop("phold", {})      # phold: {text: seconds}: in 9:16 this word gives its place to the next one
    if isinstance(cam, tuple) and "pcam" not in kw:
        kw["pcam"] = (cam[0], cam[1], round(cam[2] * .95))
        kw.setdefault("pcam2", (cam[0], cam[1], round(cam[2] * .99)))
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        pc, pc2 = kw.get("pcam"), kw.get("pcam2")
        if isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc:
            pf = w[6] if len(w) > 6 else (.5, .34); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pf = (pf[0], max(.3, pf[1]))
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    sh = _kit.S(place, cam, say, words=out, **kw)
    for f in list(sh["fx"]):
        if f[0] == "word" and f[2] in ph:
            sh["fx"].append(("word", f[1], f[2], {**f[3], "hold": ph[f[2]], "portrait_only": True})); f[3]["landscape_only"] = True
    return sh


EP = {"id": "zc_ep65", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "clover": {"voice": "af_bella", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "How Do Ducks Stay Dry in the Pond?", "thumb_text": "PLIP!", "series": "Animal Facts with Milo",
      "description": ("How do ducks stay dry in the pond? It is a rainy day on the farm. Clover the lamb is soaking wet, but Pearl the duck swims in "
                      "the pond, in the rain, and she isn't drippy at all! Spend the day by the water with Milo the bluebird and find out what a duck "
                      "keeps in her feathers: a gentle farm animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a duck's outside feathers have tiny hooks that hold together like a zipper; that near her tail is a little spot "
                      "that makes oil, and she spreads it over her feathers with her beak; that zipped-up feathers with oil on top help keep the water "
                      "out, so it rolls off; that ducks spend a couple of hours every day looking after their feathers; and that soft, fluffy down "
                      "feathers underneath hold warm air and keep her warm.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nMissouri Department of Conservation (Water Off a Duck's Back); KQED Deep Look (What Actually Makes "
                      "Water Roll Off a Duck's Back?); Ducks Unlimited (Waterfowl Feathers); Bird Spot (How do ducks stay dry in water?); BBC Science "
                      "Focus (How are birds' feathers waterproofed?); Science Learning Hub (Wool fibre properties)."),
      "tags": ["how do ducks stay dry", "why does water roll off a duck", "ducks for kids", "duck facts for kids", "duck feathers", "duck cartoon",
               "farm animals for kids", "rainy day cartoon", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Clover the lamb", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
CW = lambda x, y=955, s=.52, f=False: ("clover", "lamb_wet", x, y, s, f)     # Clover wet from the rain
CL = lambda x, y=955, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MS = lambda x, y, s=.5: ("milo", "milo", x, y, s)                            # Milo standing
MI = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)               # Milo flying
LX, LY = 462, 965                                                            # the foot of Milo's big leaf
RAINY = [CW(210), MS(565, 968)]                     # pond_rain: both on the muddy bank, Milo under the leaf
BANK = [CL(400, 950), MI(690, 560)]
DRY = [CL(250), MI(520, 590)]                       # pondside
BARN = [CL(215, 905), MS(640, 912)]                 # barn_rain: Clover in the doorway, Milo under the little roof
STAGES = {
    "barn_rain": BARN, "pond_rain": RAINY, "bank": BANK, "pond_dry": DRY,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 600, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def CC(place, st, w=880, dx=130, dy=10, f=False):
    """Clover close: her face on the left, room for words on the right"""
    return dict(cam=C(place, "clover", "head", w, dx, dy, stage=st), cam2=C(place, "clover", "head", round(w * .9), dx - 10, dy, stage=st),
                pcam=V(place, "clover", "head", 1080, -60, 30, stage=st), pcam2=V(place, "clover", "head", 1080, -60, 30, stage=st), actors=st, hide=["milo"], who="clover")


def MC(place, st, w=820, dx=130, dy=-20):
    """Milo close: on the left, words on the right"""
    return dict(cam=C(place, "milo", "body", w, dx, dy, stage=st), cam2=C(place, "milo", "body", round(w * .9), dx - 10, dy, stage=st),
                pcam=V(place, "milo", "body", 980, 0, -40 if place == "bank" else -100, stage=st), pcam2=V(place, "milo", "body", 980, 0, -40 if place == "bank" else -100, stage=st), actors=st, hide=["clover"])


DX, DY, DS = 1230, 940, .95                                          # Pearl on the water, close
DUCK = lambda x=DX, y=DY, s=DS, h=False, p=None: prop("du", A62.mamaduck, x, y, s, h, p)
DUCKL = lambda x=DX, y=DY, s=DS, h=False, p=None: prop("du", A62.mamaduck_l, x, y, s, h, p)
WALK = lambda x, y=960, s=.8, h=False: prop("dw", A62.mamaduck_walk_l, x, y, s, h)
PRE = lambda x, y=960, s=.8, h=False, feet=True: prop("pr", lambda q: A.preen(q, feet), x, y, s, h)
BEADS = lambda x=DX, y=DY, s=DS: prop("be", A.beads, x, y, s)
LEAF = lambda: prop("lf", A.bigleaf, LX, LY, .98)
REED = lambda x=1560, y=930, s=.9: prop("rd", A62.reedclump, x, y, s)
WIND = lambda x, y, s=1.0, pid="wi": prop(pid, A.wind, x, y, s)
DCAM = (DX - 20, DY - 100, 860); DCAM2 = (DX - 20, DY - 105, 760)
DPC = (DX, DY - 190, 940); DPC2 = (DX, DY - 185, 880)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1720), pcam=(960, 560, 1900), pcam2=(960, 560, 2020))
ZIP_B = lambda y=635, s=.9: prop("zb", A.zipboard, 960, y, s * 1.15, p=(960, y + 20, s * .92))
OIL_B = lambda y=680, s=1.0: prop("ob", A.oilboard, 960, y, s * 1.0, p=(930, y, s * .9))
COAT_B = lambda y=610, s=1.0: prop("cb", A.coatboard, 960, y, s * 1.35, p=(960, y + 20, s * 1.3))
DOWN_B = lambda y=560, s=1.0: prop("nb", A.downboard, 960, y, s * 1.12, p=(960, y + 20, s * 1.15))
FLOAT_B = lambda y=700, s=1.0: prop("fb", A.floatboard, 960, y, s * 1.45, p=(960, y, s * 1.1))

# ------------------------------------------------------------------ moves
def RAINFX(at=0.02): return ("fromto", at, "#{p}rain", {"x": 0, "y": 0}, {"x": -60, "y": 240, "duration": .5, "ease": "none", "repeat": 24}, "")
def BOB(at, n=6, pid="du"): return ("to", at, "#{p}%s-b" % pid, {"y": -7, "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Pearl bobs on the water")
def SWIM(at, dx, d, pid="du", dy=0, ease="sine.inOut"): return ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Pearl paddles along")
def DBLINK(at, pid="du"): return ("to", at, "#{p}%s-lids" % pid, {"opacity": 1, "duration": .07, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "Pearl blinks")
def DSHUT(at, pid="du"): return ("to", at, "#{p}%s-lids" % pid, {"opacity": 1, "duration": .4}, "Pearl closes her eyes")
def WFLAP(at, pid="du", n=3): return ("to", at, "#{p}%s-wing" % pid, {"rotation": -20, "svgOrigin": "-84 -60", "duration": .15, "yoyo": True, "repeat": 2 * n - 1}, "Pearl flaps a wing")
def TAILWAG(at, pid="du", n=5): return ("to", at, "#{p}%s-b" % pid, {"rotation": 4, "svgOrigin": "60 -40", "duration": .14, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Pearl's tail wiggles")
def WAD(at, dx, d, pid="dw"):
    n = int(d / .24) | 1
    return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, "Pearl waddles"),
            ("to", at, "#{p}%s-b" % pid, {"rotation": 6, "svgOrigin": "0 0", "duration": .24, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
def ROLL(at, k, pid="be", dx=-64, dy=104, d=.9): return ("to", at, "#{p}%s-d%d" % (pid, k), {"keyframes": [{"x": dx * .55, "y": dy * .12, "duration": d * .5, "ease": "power1.in"}, {"x": dx, "y": dy, "opacity": 0, "duration": d * .5, "ease": "power1.in"}]}, "a drop rolls off")
def LAND(at, k, pid="be", h=190): return ("fromto", at, "#{p}%s-d%d" % (pid, k), {"y": -h, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .35, "ease": "bounce.out"}, "a raindrop lands on her back")
def HIDEB(pid="be", ks=(0, 1, 2)): return [("fromto", 0.0, "#{p}%s-d%d" % (pid, k), {"opacity": 0}, {"opacity": 0, "duration": .02}, "") for k in ks]
def NIB(at, n=5, a=9): return ("to", at, "#{p}pr-pn", {"rotation": a, "svgOrigin": "84 -80", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "her beak nibbles at her feathers")
def TURNH(at, a, d=.4): return ("to", at, "#{p}pr-pn", {"rotation": a, "svgOrigin": "84 -80", "duration": d, "ease": "sine.inOut"}, "her beak moves along her back")
def SHAKE(at, n=7): return ("to", at, "#{p}clover", {"rotation": 4, "svgOrigin": "0 -120", "duration": .09, "yoyo": True, "repeat": 2 * n - 1}, "Clover shakes")
def FLYD(at, pid="wd"): return [("fromto", at, "#{p}%s-d%d" % (pid, k), {"x": 0, "y": 40, "opacity": 0}, {"keyframes": [{"opacity": 1, "duration": .05}, {"x": (-120, -60, 10, 90, -150, 40)[k], "y": -90 - 14 * k, "duration": .45, "ease": "power2.out"},
                                                                      {"y": 60, "opacity": 0, "duration": .45, "ease": "power2.in"}], "delay": .1 * k}, "drops fly everywhere" if k == 0 else "") for k in range(6)]
def BLOW(at, pid="wi", r=1): return [("fromto", at, "#{p}%s-c%d" % (pid, k), {"opacity": 0, "x": -220}, {"opacity": 1, "x": 200, "duration": 1.1, "delay": .2 * k, "ease": "sine.out", "yoyo": True, "repeat": r}, "the wind blows" if k == 0 else "") for k in range(3)]
def RSWAY(at, n=5, deg=5): return ("to", at, "#{p}rd", {"rotation": deg, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the reeds sway")
def ZIPPED(at, d=.9): return [("to", at, "#{p}zb-za", {"x": 0, "duration": d, "ease": "power2.inOut"}, "the little hooks slide together"), ("to", at, "#{p}zb-zb", {"x": 0, "duration": d, "ease": "power2.inOut"}, "")]
def APART(x=86): return [("fromto", 0.0, "#{p}zb-za", {"x": -x}, {"x": -x, "duration": .02}, ""), ("fromto", 0.0, "#{p}zb-zb", {"x": x}, {"x": x, "duration": .02}, "")]
def PULSE(at, pid, k=1.05, r=3): return ("to", at, "#{p}%s_w" % pid, {"scale": k, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": r, "ease": "sine.inOut"}, "the picture pulses")
def SHOW(at, pid, d=.06): return ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": d}, "")
def HIDE(at, pid, d=.06): return ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": d}, "")
def SPLASH(at, pid="sp"): return [SHOW(at, pid)] + [("fromto", at, "#{p}%s-d%d" % (pid, k), {"y": 40, "opacity": 1}, {"y": -50 - 12 * k, "opacity": 0, "duration": .9, "ease": "power2.out"}, "splash!" if k == 0 else "") for k in range(5)]
def WARM(at): return [("to", at, "#{p}nb-w%d" % k, {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .45, "delay": .1 * k, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the warm air glows" if k == 0 else "") for k in range(5)]
def AIRB(at, n=4): return [("to", at, "#{p}fb-a%d" % k, {"scale": 1.35, "transformOrigin": "50% 50%", "duration": .4, "delay": .08 * k, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the air in her feathers" if k == 0 else "") for k in range(6)]
def FBOB(at, n=5): return ("to", at, "#{p}fb-b", {"y": -9, "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the duck floats")

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK_Q = [
    {"q": "What is hiding near a duck's tail? Oil, or honey?", "right": "OIL", "wrong": ["HONEY"],
     "rev": ("oil", "Oil! She spreads it with her beak.", "OIL!")},
    {"q": "What did Clover get on her nose? Fluff, or mud?", "right": "FLUFF", "wrong": ["MUD"],
     "rev": ("nose", "Fluff! Her very own wool.", "FLUFF!")},
    {"q": "How do feathers stay shut? With tiny hooks, or with buttons?", "right": "HOOKS", "wrong": ["BUTTONS"],
     "rev": ("zip", "Tiny hooks! They hold on like a zipper.", "TINY HOOKS!")},
    {"q": "What keeps a duck warm? Fluffy down, or a scarf?", "right": "DOWN", "wrong": ["SCARF"],
     "rev": ("down", "Down! Soft and fluffy, under all the others.", "FLUFFY DOWN!")},
    {"q": "What does a raindrop do on a duck? Roll off, or stick?", "right": "ROLL OFF", "wrong": ["STICK"],
     "rev": ("coat", "It rolls off! Plip, plop, and away.", "ROLLS OFF!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: rain on a duck's back, and every drop rolls off
    S("pond_rain", DCAM, "How do ducks stay dry in the pond? Look! The rain falls on her back, and every drop rolls right off.",
      q=True, tag="hook: rain on the duck's back", cam2=DCAM2, pcam=DPC, pcam2=DPC2, hide=["milo", "clover"], props=[DUCK(), BEADS()],
      fx=[RAINFX(), BOB(0.1, 7), LAND("w:Look!", 1), LAND("w:rain", 0), LAND("w:falls", 2), ROLL("w:drop", 0), ROLL("w:rolls", 1), ROLL("w:off.", 2), DBLINK("w:dry")],
      words=[("w:dry", "DRY?", .24, .24, .9, "sun", (.5, .32), .9), ("w:rolls", "ROLLS OFF!", .22, .4, .55, "pill", (.5, .43), .7)]),
    S("pond_rain", **MC("pond_rain", RAINY), say="I'm Milo the bluebird! It's a rainy day on the farm, and Clover and I want to know that duck's secret.",
      tag="hook: Milo under the big leaf", props=[LEAF()], fx=[RAINFX(), ("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:farm,", "milo"), ("face", "w:secret.", "milo", "wow")],
      words=[("w:Milo", "MILO!", .76, .34, .8, "sun", (.5, .3), .7), ("w:secret.", "HER SECRET?", .76, .52, .55, "pill", (.5, .31), .6)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the rain: Clover is soaked, Pearl is not; the drop like a marble; the zipped feather
    S("barn_rain", WIDE, "Drip, drop, drip! Rain is falling on the farm. Out trots Clover the lamb, to find a juicy breakfast.", part=1, trans="cut",
      tag="Clover trots out into the rain", actors=[CL(215, 925), MI(640, 900)], cam2=(960, 620, 1780), pcam=(530, 640, 1600), pcam2=(740, 640, 1700),
      fx=[RAINFX(), ("face", 0.02, "clover", "happy"), ("walk", "w:Out", "clover", 560, 4.6), ("fly", "w:Out", "milo", 1075, 890, 4.4), ("nod", "w:breakfast.", "clover")],
      words=[("w:Drip,", "DRIP, DROP!", .62, .24, .7, "sun", (.38, .32), .65), ("w:breakfast.", "BREAKFAST!", .74, .4, .55, "pill", (.5, .42), .6)]),
    S("pond_rain", (700, 690, 1500), "By the time she gets to the pond, her wool is soaking wet. She gives a great big shake, and drops fly everywhere!", part=1, trans="cut",
      tag="soaking wet: a great big shake", cam2=(660, 710, 1340), actors=[CW(-60), MS(565, 968)], pcam=(330, 720, 1200), pcam2=(340, 720, 1240),
      props=[LEAF(), prop("wd", A.wetdrops, 210, 800, .9)],
      fx=[RAINFX(), ("face", 0.02, "clover", "happy"), ("walk", 0.15, "clover", 270, 2.4), SHAKE("w:shake,", 9)] + HIDEB("wd", range(6)) + FLYD("w:shake,") + [("hop", "w:everywhere!", "milo")],
      words=[("w:soaking", "SOAKING WET!", .74, .22, .65, "sun", (.5, .295), .7), ("w:shake,", "SHAKE, SHAKE!", .77, .37, .6, "pill", (.5, .372), .6)]),
    S("pond_rain", **CC("pond_rain", RAINY), say="Oh, Milo, I'm all drippy! My wool drinks up the rain, just like a sponge. I wish I had a coat that stays dry.",
      part=1, tag="Clover: I wish I had a dry coat (the goal)", fx=[RAINFX(), ("face", 0.02, "clover", "wow"), ("nod", "w:sponge.", "clover"), ("face", "w:wish", "clover", "happy"), ("lookat", "w:wish", "clover", -6)],
      words=[("w:drippy!", "DRIPPY!", .76, .28, .8, "sun", (.5, .3), .8), ("w:wish", "A DRY COAT?", .76, .46, .55, "pill", (.5, .4), .6)]),
    S("pond_rain", WIDE, "But who is this, paddling out from the reeds? It's Pearl, the duck! The rain falls on her too, and she doesn't mind one bit.", part=1,
      tag="Pearl paddles out from the reeds", actors=RAINY, cam2=(900, 640, 1700), pcam=(560, 700, 1650), pcam2=(525, 700, 1650), props=[DUCKL(1620, 950, .72), REED(1640, 950, 1.0), LEAF()],
      fx=[RAINFX(), RSWAY(0.1, 3), SWIM(0.5, -790, 5.6), BOB(0.3, 8), ("face", 0.02, "clover", "wow"), ("lookat", "w:Pearl,", "clover", 6), ("hop", "w:duck!", "milo"), WFLAP("w:mind")],
      words=[("w:Pearl,", "PEARL!", .55, .24, .8, "sun", (.5, .31), .8), ("w:mind", "HAPPY IN THE RAIN", .55, .4, .5, "pill", (.5, .41), .55)]),
    S("pond_rain", **CC("pond_rain", RAINY, 900, 150), say="Look at her back, Milo! She's in the pond, and in the rain, and she isn't drippy at all!",
      part=1, tag="Clover: she isn't drippy at all", fx=[RAINFX(), ("face", 0.02, "clover", "wow"), ("lookat", 0.3, "clover", 6), ("nod", "w:pond,", "clover"), ("nod", "w:rain,", "clover"), ("hop", "w:all!", "clover")],
      words=[("w:back,", "HER BACK!", .76, .28, .65, "sun", (.5, .3), .7), ("w:isn't", "NOT DRIPPY!", .76, .46, .55, "pill", (.5, .4), .65)]),
    S("pond_rain", (DX - 50, DY - 110, 720), "One big raindrop lands on Pearl. It sits there, round as a marble.", part=1,
      tag="a drop sits like a marble", cam2=(DX - 60, DY - 112, 620), pcam=(DX - 10, DY - 190, 900), pcam2=(DX - 10, DY - 180, 830), hide=["milo", "clover"],
      props=[DUCK(), BEADS()], fx=[RAINFX(), BOB(0.1, 7), *HIDEB(ks=(0, 2)), LAND("w:lands", 1),
          ("to", "w:round", "#{p}be-d1", {"scale": 1.5, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the round drop wobbles"), DBLINK("w:sits")],
      words=[("w:lands", "PLIP!", .22, .3, .8, "sun", (.5, .31), .9), ("w:marble.", "ROUND!", .22, .46, .6, "pill", (.5, .41), .7)]),
    S("pond_rain", (DX - 120, DY - 90, 1060), "And then, it rolls away.", part=1, tag="and it rolls away", cam2=(DX - 130, DY - 90, 1000), pcam=(DX - 60, DY - 170, 1120), pcam2=(DX - 60, DY - 170, 1120),
      hide=["milo", "clover"], props=[DUCK(), BEADS()], fx=[RAINFX(), BOB(0.1, 4), *HIDEB(ks=(0, 2)), ROLL("w:rolls", 1, d=1.0), TAILWAG("w:away.", n=3)],
      words=[("w:rolls", "ROLLS AWAY!", .27, .3, .55, "sun", (.5, .32), .7)]),
    S("pond_rain", **MC("pond_rain", RAINY), say="Plop, there goes another one. Her feathers won't let the water in! Come closer, and peek at just one feather.",
      part=1, tag="Milo: peek at one feather", phold={"PLOP!": 2.0}, props=[LEAF()], fx=[RAINFX(), ("face", 0.02, "milo", "wow"), ("hop", "w:Plop,", "milo"), ("face", "w:Come", "milo", "happy"), ("hop", "w:closer,", "milo"), ("hop", "w:feather.", "milo")],
      words=[("w:another", "PLOP!", .76, .34, .8, "sun", (.5, .3), .8), ("w:closer,", "COME CLOSER!", .76, .52, .5, "pill", (.5, .31), .6)]),
    S("paper_blue", **BOARD, say="A duck's outside feathers have teeny, tiny hooks. They grab on to each other, and, zip! Like a zipper on a jacket, that helps to keep the water out.", part=1,
      tag="fact: tiny hooks zip the feather shut", props=[ZIP_B()],
      fx=APART() + [PULSE("w:feathers", "zb", 1.03, 1), ("to", "w:hooks.", "#{p}zb-za", {"x": -70, "duration": .25, "yoyo": True, "repeat": 3}, "the hooks wiggle"), *ZIPPED("w:zip!", .5), PULSE("w:zipper", "zb", 1.04, 3)],
      words=[("w:hooks.", "TINY HOOKS", .62, .2, .6, "sun", (.5, .27), .6), ("w:zip!", "ZIP!", .15, .76, .9, "pill", (.5, .7), .8)]),
    S("pond_rain", **CC("pond_rain", RAINY), say="A coat full of zippers! Could I zip up my wool, too, Milo?",
      part=1, tag="Clover: could I zip up my wool?", fx=[RAINFX(), ("face", 0.02, "clover", "wow"), ("hop", "w:zippers!", "clover"), ("face", "w:Could", "clover", "happy"), ("lookat", "w:wool,", "clover", 8)],
      words=[("w:zippers!", "ZIPPERS!", .76, .28, .75, "sun", (.5, .3), .8), ("w:wool,", "ZIP MY WOOL?", .76, .46, .5, "pill", (.5, .4), .6)]),
    S("pond_rain", **MC("pond_rain", RAINY, 800), say="Wool is for cuddling, Clover, not for zipping. But Pearl has one more secret. And she keeps it right by her tail.",
      part=1, tag="Milo: one more secret, by her tail", phold={"CUDDLY!": 2.5}, props=[LEAF()], fx=[RAINFX(), ("face", 0.02, "milo", "happy"), ("hop", "w:cuddling,", "milo"), ("face", "w:secret.", "milo", "wow"), ("hop", "w:tail.", "milo")],
      words=[("w:cuddling,", "CUDDLY!", .76, .34, .7, "sun", (.5, .3), .7), ("w:tail.", "BY HER TAIL?", .76, .52, .5, "pill", (.5, .31), .6)]),
    S("pond_dry", WIDE, "Just then, the rain gets softer, and stops. And Pearl swims straight for the bank, with a wiggle of her tail.", part=1, trans="cut",
      tag="the rain stops, Pearl swims to the bank (part 1 ends)", actors=[CL(230), MI(540, 770)], cam2=(900, 640, 1720), pcam=(560, 700, 1650), pcam2=(525, 700, 1650), props=[DUCKL(1420, 960, .75)],
      fx=[("face", 0.02, "clover", "happy"), SWIM(0.2, -600, 6.6), BOB(0.1, 8), ("lookat", "w:stops.", "clover", -8), ("hop", "w:stops.", "milo"), TAILWAG("w:wiggle", n=6), ("lookat", "w:straight", "clover", 4)],
      words=[("w:stops.", "NO MORE RAIN!", .55, .24, .6, "sun", (.5, .31), .65), ("w:wiggle", "WIGGLE, WIGGLE!", .55, .4, .5, "pill", (.5, .41), .55)]),
    # ---------------------------------------------------------------- PART 2: on the bank: what is she doing? the oil; the raincoat; Clover tries; the test
    S("bank", WIDE, "Up the grassy bank comes Pearl. Waddle, waddle, waddle! And she stops right beside Clover.", part=2, trans="cut",
      tag="Pearl waddles up the bank", actors=[CL(400, 950), MI(670, 740)], cam2=(840, 660, 1640), pcam=(660, 720, 1450), pcam2=(660, 720, 1500), props=[WALK(1500)],
      fx=[("face", 0.02, "clover", "happy"), *WAD(0.2, -560, 4.6), ("lookat", "w:Pearl.", "clover", 4), ("hop", "w:stops", "milo"), ("to", "w:beside", "#{p}dw-head", {"rotation": 8, "svgOrigin": "60 -100", "duration": .22, "yoyo": True, "repeat": 3}, "Pearl nods hello")],
      words=[("w:Waddle,", "WADDLE, WADDLE!", .76, .22, .6, "sun", (.5, .31), .6)]),
    S("bank", (980, 830, 820), "Then she bends her long neck, all the way round, and pokes her beak in by her tail. Nibble, nibble, nibble!", part=2,
      tag="she pokes her beak in by her tail", phold={"ALL ROUND!": 1.8}, cam2=(970, 830, 720), pcam=(950, 740, 940), pcam2=(950, 745, 890), hide=["milo", "clover"], actors=[], props=[prop("dw", A62.mamaduck_walk, 960, 960, .9), PRE(960, 960, .9, True)],
      fx=[("to", 0.3, "#{p}dw-head", {"rotation": -14, "svgOrigin": "60 -100", "duration": .5, "ease": "sine.inOut"}, "Pearl lifts her head"), HIDE("w:round,", "dw"), SHOW("w:round,", "pr"),
          ("fromto", "w:round,", "#{p}pr-pn", {"rotation": 22, "svgOrigin": "84 -80"}, {"rotation": 0, "duration": .45, "ease": "power2.out"}, "she bends her neck round"), NIB("w:Nibble,", 8, 7), DBLINK("w:beak", "pr")],
      words=[("w:round,", "ALL ROUND!", .17, .24, .5, "sun", (.5, .31), .55), ("w:Nibble,", "NIBBLE!", .17, .42, .62, "pill", (.5, .325), .8)]),
    S("bank", **CC("bank", BANK, 900, 150), say="What is she doing back there? Has she got an itch? Or did she lose her breakfast?",
      part=2, tag="Clover: an itch?", fx=[("face", 0.02, "clover", "wow"), ("lookat", "w:doing", "clover", 8), ("nod", "w:itch?", "clover"), ("lookat", "w:lose", "clover", -4), ("hop", "w:breakfast?", "clover")],
      words=[("w:itch?", "AN ITCH?", .76, .28, .75, "sun", (.5, .3), .8), ("w:breakfast?", "BREAKFAST?", .76, .46, .55, "pill", (.5, .4), .65)]),
    S("paper", **BOARD, say="No itch at all! Near a duck's tail is a special little spot that makes oil. The duck rubs her beak on it, and picks some up.", part=2,
      tag="fact: the oil spot near the tail", props=[OIL_B()],
      fx=[("to", "w:spot", "#{p}ob-spot", {"scale": 1.35, "transformOrigin": "50% 50%", "duration": .35, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the oil spot glows"),
          ("to", "w:rubs", "#{p}ob-beak", {"x": -52, "y": 60, "duration": .45, "ease": "power2.inOut"}, "the beak comes to the spot"),
          ("to", "w:beak", "#{p}ob-beak", {"x": -30, "y": 52, "duration": .18, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the beak rubs the spot")],
      words=[("w:oil.", "OIL!", .2, .22, .9, "sun", (.27, .3), .8), ("w:picks", "RUB, RUB!", .13, .78, .6, "pill", (.5, .7), .6)]),
    S("bank", (980, 830, 860), "Now watch her go! Over her back, along her side, and down her tummy. She spreads that oil on feather after feather.", part=2,
      tag="she spreads the oil everywhere", cam2=(970, 830, 760), pcam=(970, 740, 940), pcam2=(970, 745, 890), hide=["milo", "clover"], actors=[], props=[PRE(960, 960, .9), prop("dw", A62.mamaduck_walk, 960, 960, .9, True)],
      fx=[TURNH("w:back,", 16), NIB("w:along", 4, 8), TURNH("w:side,", 4), HIDE("w:down", "pr"), SHOW("w:down", "dw"),
          ("fromto", "w:down", "#{p}dw-head", {"rotation": 30, "svgOrigin": "60 -100"}, {"rotation": 74, "duration": .4, "ease": "sine.inOut"}, "she bends down to her tummy"),
          ("to", "w:spreads", "#{p}dw-head", {"rotation": 62, "svgOrigin": "60 -100", "duration": .2, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "her beak works along her tummy"), WFLAP("w:feather:2", "dw")],
      words=[("w:back,", "OVER HER BACK", .22, .24, .5, "sun", (.5, .31), .6), ("w:tummy.", "HER TUMMY!", .17, .4, .45, "pill", (.5, .41), .55)]),
    S("paper_blue", **BOARD, say="The oil helps to keep the water out, too. Zipped-up feathers, with oil on top. That is a duck's very own raincoat!", part=2,
      tag="fact: zipped feathers + oil = a raincoat", props=[COAT_B()],
      fx=[("to", "w:oil", "#{p}cb-g", {"opacity": 1, "duration": .6}, "the golden oil shines"), ("to", "w:water", "#{p}cb-d1", {"y": -26, "duration": .25, "yoyo": True, "repeat": 3}, "the drop wobbles"),
          ("to", "w:out,", "#{p}cb-d0", {"x": -190, "y": 230, "opacity": 0, "duration": 1.2, "ease": "power1.in"}, "a drop slides off"), ("to", "w:feathers,", "#{p}cb-d1", {"x": -330, "y": 330, "opacity": 0, "duration": 1.3, "ease": "power1.in"}, "a drop slides off"),
          ("to", "w:top.", "#{p}cb-d2", {"x": -460, "y": 340, "opacity": 0, "duration": 1.3, "ease": "power1.in"}, "the last drop slides off"), PULSE("w:raincoat!", "cb", 1.04, 3)],
      words=[("w:oil:2", "ZIP + OIL", .3, .22, .7, "sun", (.5, .28), .7), ("w:raincoat!", "A RAINCOAT!", .7, .76, .65, "pill", (.5, .69), .65)]),
    S("bank", **CC("bank", BANK), say="I want to do that too! I'll just nibble along my wool, and... Oh! Oh, that tickles!",
      part=2, tag="Clover tries it on her wool", fx=[("face", 0.02, "clover", "happy"), ("lookat", "w:nibble", "clover", 26), ("nod", "w:along", "clover"), ("face", "w:Oh!", "clover", "wow"), ("lookat", "w:Oh!", "clover", -8), ("hop", "w:tickles!", "clover")],
      words=[("w:too!", "ME TOO!", .76, .28, .75, "sun", (.5, .3), .8), ("w:tickles!", "IT TICKLES!", .76, .46, .55, "pill", (.5, .4), .65)]),
    S("bank", (620, 670, 1200), "Oh, Clover! Now you've got fluff on your nose. I think the beak trick works best for ducks!",
      part=2, tag="Milo: fluff on your nose", cam2=(620, 670, 1120), pcam=(560, 690, 1150), pcam2=(560, 690, 1120), actors=[CL(400, 950), MI(760, 600)], props=[prop("ff", A.fluff, 562, 776, .5)],
      fx=[("face", 0.02, "milo", "happy"), ("face", 0.02, "clover", "wow"), ("hop", "w:Clover!", "milo"), ("hop", "w:fluff", "clover"), ("to", "w:nose.", "#{p}ff", {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the fluff wobbles"), ("flap", "w:ducks!", "milo", 2)],
      words=[("w:fluff", "FLUFF!", .8, .5, .7, "sun", (.72, .74), .7)]),
    S("bank", (800, 720, 1400), "And Pearl isn't finished yet!", part=2, tag="Pearl isn't finished yet", cam2=(820, 720, 1340), pcam=(675, 740, 1430), pcam2=(675, 740, 1430), hide=["milo"],
      actors=[CL(430, 950)], props=[PRE(950, 965, .8)], fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.3, "clover", 6), NIB(0.2, 6, 8), ("nod", "w:finished", "clover")],
      words=[("w:isn't", "STILL BUSY!", .3, .28, .6, "pill", (.5, .32), .65)]),
    S("bank", (1000, 800, 1000), "Ducks spend a couple of hours, every single day, just looking after their feathers.", part=2,
      tag="fact: a couple of hours every day", phold={"HOURS!": 1.1}, cam2=(990, 810, 880), pcam=(960, 765, 980), pcam2=(960, 770, 930), hide=["milo", "clover"], actors=[], props=[PRE(960, 960, .9)],
      fx=[NIB(0.3, 4, 8), TURNH("w:hours,", 18), ("to", "w:every", "#{p}pr-pn", {"rotation": 6, "svgOrigin": "84 -80", "duration": .22, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "nibble after nibble"), DBLINK("w:day,", "pr"), WFLAP("w:feathers.", "pr")],
      words=[("w:hours,", "HOURS!", .24, .26, .75, "sun", (.5, .31), .8), ("w:single", "EVERY DAY!", .17, .42, .55, "pill", (.5, .32), .7)]),
    S("bank", **CC("bank", BANK, 900, 150), say="Hours? I can't even sit still for one minute! So, is her raincoat ready now?",
      part=2, tag="Clover: is her raincoat ready?", fx=[("face", 0.02, "clover", "wow"), ("hop", "w:Hours?", "clover"), ("nod", "w:still", "clover"), ("face", "w:So,", "clover", "happy"), ("lookat", "w:ready", "clover", 8)],
      words=[("w:minute!", "ONE MINUTE!", .76, .28, .55, "sun", (.5, .3), .65), ("w:ready", "READY?", .76, .46, .7, "pill", (.5, .4), .75)]),
    S("pond_dry", (1060, 800, 1150), "Pearl has a very good answer. Into the pond she goes, and, splash! Head down, tail up!", part=2, trans="cut",
      tag="splash: head down, tail up", cam2=(1080, 830, 1000), pcam=(1060, 730, 1060), pcam2=(1060, 730, 1000), hide=["milo", "clover"], actors=[], props=[DUCK(900, 950, .9), prop("da", A.dabble, 1080, 955, .95, True), prop("sp", A62.splash, 1080, 950, 1.2, True)],
      fx=[SWIM(0.2, 180, 3.6), BOB(0.1, 4), HIDE("w:splash!", "du"), SHOW("w:splash!", "da"), *SPLASH("w:splash!"),
          ("to", "w:Head", "#{p}da-k", {"rotation": 9, "svgOrigin": "0 0", "duration": .35, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "her tail wiggles in the air"),
          ("to", "w:Head", "#{p}da-fa", {"rotation": -16, "svgOrigin": "84 -96", "duration": .2, "yoyo": True, "repeat": 13}, "her foot paddles")],
      words=[("w:splash!", "SPLASH!", .25, .26, .7, "sun", (.5, .31), .8), ("w:tail", "TAIL UP!", .8, .3, .6, "pill", (.5, .41), .75)]),
    S("pond_dry", DCAM, "And up she pops again. Every last drop slides off her back. Pearl's raincoat works!", part=2,
      tag="up she pops, dry (part 2 ends)", cam2=DCAM2, pcam=DPC, pcam2=DPC2, hide=["milo", "clover"], actors=[], props=[DUCK(), BEADS(), prop("sp", A62.splash, DX, DY, 1.1, True)],
      fx=[*SPLASH(0.1), ("fromto", 0.05, "#{p}du_w", {"y": DY + 24}, {"y": DY, "duration": .4, "ease": "back.out(2.5)"}, "up she pops"), BOB(0.6, 6), ROLL("w:Every", 0), ROLL("w:slides", 1), ROLL("w:back.", 2), WFLAP("w:works!", n=4), TAILWAG("w:raincoat", n=3)],
      words=[("w:pops", "POP!", .24, .28, .8, "sun", (.5, .31), .9), ("w:works!", "IT WORKS!", .22, .41, .6, "pill", (.5, .41), .7)]),
    # ---------------------------------------------------------------- PART 3: the cold: wind, cold water, is she cold? the fluffy feather; down; floating; the barn; the answer
    S("pond_dry", WIDE, "Later on, a chilly wind blows over the pond. Whoosh! The reeds bend low, and Pearl rocks up and down.", part=3, trans="cut",
      tag="a chilly wind", actors=DRY, cam2=(880, 640, 1720), pcam=(560, 700, 1650), pcam2=(525, 700, 1650), props=[DUCKL(840, 965, .72), REED(1500, 950, .95), WIND(1050, 560, 1.0), WIND(560, 420, .7, "wj")],
      fx=[("face", 0.02, "clover", "happy"), RSWAY(0.1, 8, 9), *BLOW("w:wind"), *BLOW("w:Whoosh!", "wj"), ("to", 0.1, "#{p}du-b", {"rotation": 5, "svgOrigin": "0 0", "duration": .6, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "Pearl rocks on the waves"), ("face", "w:Whoosh!", "clover", "wow"), ("fly", "w:Whoosh!", "milo", 540, 770, 1.0)],
      words=[("w:Whoosh!", "WHOOSH!", .6, .22, .75, "sun", (.5, .31), .8)]),
    S("pond_dry", **CC("pond_dry", [CL(330, 965), MI(620, 560)], 900, 150), say="Ooh, that water is cold! I only dipped one hoof in. Milo, how can Pearl sit in it all day long?",
      part=3, tag="Clover: the water is cold", fx=[("hop", "w:Ooh,", "clover"), ("face", 0.02, "clover", "wow"), ("lookat", "w:hoof", "clover", 12), ("lookat", "w:Pearl", "clover", 0), ("nod", "w:long?", "clover")],
      words=[("w:cold!", "COLD!", .76, .28, .85, "sun", (.5, .3), .9), ("w:day", "ALL DAY?", .76, .46, .6, "pill", (.5, .4), .7)]),
    S("pond_dry", DCAM, "But Pearl just fluffs up her wings, and slowly, slowly, shuts her eyes. She's as cosy as can be!", part=3,
      tag="Pearl naps on the cold water", cam2=(DX + 10, DY - 105, 740), pcam=DPC, pcam2=DPC2, hide=["milo", "clover"], actors=[], props=[DUCK(DX - 40)],
      fx=[SWIM(0.1, 70, 6.5), BOB(0.1, 7), WFLAP("w:wings,", n=4), DSHUT("w:shuts"), ("to", "w:shuts", "#{p}du-head", {"rotation": 10, "svgOrigin": "60 -100", "duration": 1.0, "ease": "sine.inOut"}, "her head sinks")],
      words=[("w:slowly,:1", "SLEEPY...", .23, .28, .65, "sun", (.5, .31), .8), ("w:cosy", "SO COSY!", .22, .41, .6, "pill", (.5, .41), .75)]),
    S("bank", (740, 620, 1500), "And what comes floating by on the wind? Something small, and light. Round and round it goes, down to the grass.", part=3, trans="cut",
      tag="a little feather floats down", cam2=(740, 680, 1300), pcam=(590, 690, 1300), pcam2=(570, 700, 1240), actors=[CL(400, 950)], props=[prop("df", A.downfeather, 1240, 260, .8, p=(980, 380, .8)), WIND(1050, 420, .7)],
      fx=[("face", 0.02, "clover", "wow"), *BLOW(0.2), ("to", 0.1, "#{p}df_w", {"keyframes": [{"x": 940, "y": 470, "duration": 2.0, "ease": "sine.inOut"}, {"x": 820, "y": 590, "duration": 1.5, "ease": "sine.inOut"}, {"x": 900, "y": 730, "duration": 1.6, "ease": "sine.inOut"}, {"x": 760, "y": 900, "duration": 1.7, "ease": "sine.in"}]}, "a feather floats down"),
          ("to", 0.1, "#{p}df-f", {"rotation": 50, "svgOrigin": "0 0", "duration": .9, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, ""), ("lookat", 0.3, "clover", -14), ("lookat", "w:down", "clover", 14)],
      words=[("w:light.", "SO LIGHT!", .8, .3, .6, "sun", (.5, .31), .7)]),
    S("bank", (700, 790, 980), "It's a feather! But it isn't smooth and zippy, like the others. It's all fluff, like a teeny, tiny cloud!", who="clover", part=3,
      tag="Clover: it's all fluff", cam2=(700, 800, 860), pcam=(578, 750, 1200), pcam2=(578, 755, 1160), actors=[CL(400, 950)], props=[prop("df", A.downfeather, 800, 895, 1.15)],
      fx=[("face", 0.02, "clover", "happy"), ("lookat", 0.1, "clover", 16), ("hop", "w:feather!", "clover"), ("to", "w:zippy,", "#{p}df-f", {"rotation": 12, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the fluffy feather wobbles"), ("nod", "w:cloud!", "clover")],
      words=[("w:feather!", "A FEATHER!", .76, .28, .6, "sun", (.5, .31), .7), ("w:fluff,", "ALL FLUFF!", .76, .44, .6, "pill", (.5, .41), .7)]),
    S("bank", **MC("bank", [CL(400, 950), MI(690, 560)], 800), say="That's called down, Clover. It's the soft feather that a duck hides underneath all the others.",
      part=3, tag="Milo: it is called down", phold={"DOWN!": 2.2}, fx=[("face", 0.02, "milo", "wow"), ("hop", "w:down,", "milo"), ("face", "w:soft", "milo", "happy"), ("hop", "w:underneath", "milo")],
      words=[("w:down,", "DOWN!", .76, .3, .85, "sun", (.5, .3), .8), ("w:underneath", "UNDERNEATH", .76, .48, .5, "pill", (.5, .31), .6)]),
    S("paper_pink", **BOARD, say="Down sits close to a duck's skin. All that fluff holds on to warm air, like a puffy blanket, under the raincoat.", part=3,
      tag="fact: down holds warm air", props=[DOWN_B()],
      fx=[PULSE("w:Down", "nb", 1.03, 1), *WARM("w:warm"), ("to", "w:raincoat.", "#{p}nb-d0", {"x": -190, "y": 120, "opacity": 0, "duration": 1.0, "ease": "power1.in"}, "a drop rolls off outside"), ("to", "w:fluff", "#{p}nb-fl", {"y": -10, "duration": .5, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the fluff puffs up")],
      words=[("w:warm", "WARM AIR!", .15, .6, .6, "sun", (.5, .27), .65), ("w:blanket,", "LIKE A BLANKET", .85, .4, .42, "pill", (.5, .73), .55)]),
    S("barn_rain", WIDE, "Plip! Plop! Oh, here comes the rain again. But this time, Clover runs for the barn, as quick as a wink!", part=3, trans="cut",
      tag="rain again: Clover runs for the barn", phold={"PLIP, PLOP!": 2.4}, actors=[CL(1060, 950, f=True), MI(1010, 650)], cam2=(820, 640, 1740), pcam=(860, 660, 1560), pcam2=(490, 660, 1560),
      fx=[RAINFX(), ("face", 0.02, "clover", "wow"), ("walk", "w:But", "clover", -830, 4.0), ("fly", "w:But", "milo", 660, 880, 3.6), ("face", "w:barn,", "clover", "happy")],
      words=[("w:Plip!", "PLIP, PLOP!", .66, .22, .65, "sun", (.8, .31), .65), ("w:quick", "QUICK, QUICK!", .66, .38, .55, "pill", (.5, .41), .65)]),
    S("barn_rain", **CC("barn_rain", BARN, 900, 150), say="I don't have a duck's raincoat. But I have a cosy barn, and soft, dry wool. That's just right for a lamb!",
      part=3, tag="Clover: just right for a lamb", fx=[RAINFX(), ("face", 0.02, "clover", "happy"), ("nod", "w:barn,", "clover"), ("lookat", "w:wool.", "clover", 8), ("hop", "w:lamb!", "clover")],
      words=[("w:barn,", "COSY BARN!", .77, .42, .55, "sun", (.5, .3), .7), ("w:right", "JUST RIGHT!", .77, .58, .55, "pill", (.5, .4), .65)]),
    S("barn_rain", **MC("barn_rain", BARN, 800, 150), say="So that's how ducks stay dry. Zipped-up feathers, oil from near the tail, and warm, fluffy down underneath.",
      part=3, tag="Milo: the answer", phold={"ZIPPED UP!": 0.9, "OIL!": 1.5}, fx=[RAINFX(), ("face", 0.02, "milo", "happy"), ("hop", "w:feathers,", "milo"), ("hop", "w:oil", "milo"), ("hop", "w:down", "milo")],
      words=[("w:feathers,", "ZIPPED UP!", .78, .32, .5, "sun", (.5, .3), .55), ("w:oil", "OIL!", .78, .47, .6, "pill", (.5, .31), .8), ("w:down", "FLUFFY DOWN!", .78, .62, .45, "sun", (.5, .31), .6)]),
    S("barn_rain", (1080, 740, 1400), "And Pearl? She's found the biggest puddle on the farm. Splish, splash, splosh! What a lovely day, for a duck!", part=3,
      tag="Pearl in the puddle (part 3 ends)", cam2=(1120, 760, 1240), pcam=(1330, 820, 1150), pcam2=(1330, 820, 1210), actors=[CL(215, 905), MS(640, 912)], props=[prop("dw", A62.mamaduck_walk_l, 1340, 1010, .85), prop("sp", A62.splash, 1340, 1010, 1.2, True)],
      fx=[RAINFX(), ("face", 0.02, "clover", "happy"), ("to", "w:Splish,", "#{p}dw_w", {"y": 960, "duration": .22, "yoyo": True, "repeat": 7, "ease": "power2.out"}, "Pearl jumps in the puddle"), *SPLASH("w:splash,"), WFLAP("w:splosh!", "dw", 5), ("hop", "w:lovely", "milo"), ("to", "w:duck!", "#{p}dw-head", {"rotation": -12, "svgOrigin": "60 -100", "duration": .2, "yoyo": True, "repeat": 3}, "Pearl nods")],
      words=[("w:Splish,", "SPLISH, SPLASH!", .7, .24, .5, "sun", (.5, .31), .6), ("w:lovely", "LOVELY DAY!", .7, .4, .5, "pill", (.5, .41), .6)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK_Q by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Pearl the duck, and her coat of feathers?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:feathers?", "milo", 2)])]
QB = {"oil": ("paper", lambda: OIL_B(780, .8), [("to", 0.3, "#{p}ob-spot", {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "the spot glows")]),
      "nose": ("paper_pink", lambda: prop("qf", A.fluff, 960, 600, 4.0), [("to", 0.3, "#{p}qf", {"rotation": 8, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 11, "ease": "sine.inOut"}, "the fluff wobbles")]),
      "zip": ("paper_blue", lambda: ZIP_B(690, .76), [("to", 0.4, "#{p}zb-za", {"x": -40, "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the hooks open and close")]),
      "down": ("paper_pink", lambda: DOWN_B(650, .78), WARM(0.3)),
      "coat": ("paper_blue", lambda: COAT_B(690, .78), [("to", 0.0, "#{p}cb-g", {"opacity": 1, "duration": .1}, ""), ("to", 0.5, "#{p}cb-d1", {"y": -24, "duration": .35, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the drop wobbles")])}
_bank = {b["q"]: b for b in BANK_Q}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK_Q), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    bn = board()[0]
    PU = lambda at: ("to", at, "#{p}%s_w" % bn, {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the picture pulses")
    if kind == "nose":        # Clover herself; the fluff lands on her nose only at the reveal
        big = [CL(820, 950, .9)]; fl = lambda h: [prop("qf", A.fluff, 1104, 648, .85, h)]
        QUIZ.append(S("bank", (960, 600, 1600), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 600, 1900), cam2=(970, 610, 1480), pcam2=(960, 600, 1900), actors=big, props=fl(True),
                      fx=[("face", 0.02, "clover", "happy"), ("nod", 0.8, "clover"), ("lookat", "wait:0.6", "clover", -6), ("lookat", "wait:1.4", "clover", 0), SHOW("wait:2.0", "qf"), ("face", "wait:2.0", "clover", "wow"),
                          ("signs", f"w:{last}", options, correct, "wait:2.0")]))
        QUIZ.append(S("bank", (990, 640, 1300), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 600, 1900), cam2=(1000, 640, 1180), pcam2=(960, 600, 1900), actors=big, props=fl(False),
                      fx=[("face", 0.02, "clover", "wow"), ("hop", 0.2, "clover"), ("to", 0.1, "#{p}qf", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 7}, "the fluff wobbles")],
                      words=[(f"w:{line.split()[0]}", word, .78, .24, .8, "sun", (.5, .3), .8)]))
        continue
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), cam2=(960, 560, 1760), pcam2=(960, 560, 2150), props=[board()],
                  fx=bfx + [PU(1.6), PU(3.6), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx + [PU(0.1)], words=[(f"w:{line.split()[0]}", word, .5, .2, .8, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("pond_dry", (860, 660, 1700), "Thank you, Clover, and thank you, Pearl, for showing us your beautiful coat. Stay dry, friends!", tag="goodbye Clover and Pearl",
      cam2=(820, 670, 1580), actors=DRY, props=[DUCKL(1020, 960, .8)], pcam=(620, 680, 1500),
      fx=[("face", 0.02, "clover", "happy"), ("face", 0.02, "milo", "happy"), ("nod", "w:Clover,", "clover"), BOB(0.1, 6), SWIM(0.2, -130, 5.0), WFLAP("w:Pearl,", n=4), ("hop", "w:dry,", "milo")],
      words=[("w:Thank", "THANK YOU!", .6, .24, .7, "sun", (.5, .3), .7), ("w:dry,", "STAY DRY!", .6, .4, .55, "pill", (.5, .4), .6)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep65_short1", "title": "What Happens When Rain Lands on a Duck?", "band": ("WHEN RAIN FALLS", "ON A DUCK?"), "thumb_text": "ROLLS OFF!", "part": 1,
     "extra_first": [S("pond_rain", DCAM, "Rain is landing on this duck. So why isn't she getting wet?", part=1, q=True, tag="hook: rain on a duck",
                       cam2=DCAM2, pcam=(DX, DY - 130, 1000), pcam2=(DX, DY - 120, 900), hide=["milo", "clover"], props=[DUCK(), BEADS()],
                       fx=[RAINFX(), BOB(0.1, 5), *HIDEB(), LAND(0.3, 1), ROLL("w:duck.", 1), LAND("w:So", 0), ROLL("w:getting", 0), LAND("w:isn't", 2)],
                       words=[("w:wet?", "?", .25, .35, 1.2, "sun", (.22, .36), 1.5)])]},
    {"id": "zc_ep65_short2", "title": "What Is a Duck Doing With Its Beak?", "band": ("WHAT IS IT", "DOING?"), "thumb_text": "NIBBLE!", "part": 2,
     "extra_first": [S("bank", (980, 830, 820), "Why is this duck poking her beak in by her tail? She isn't scratching!", part=2, q=True, tag="hook: beak by the tail",
                       cam2=(970, 830, 720), pcam=(950, 770, 980), pcam2=(950, 770, 900), hide=["milo", "clover"], actors=[], props=[PRE(960, 960, .9)],
                       fx=[NIB(0.2, 6, 8), DBLINK("w:tail?", "pr"), TURNH("w:isn't", 14), NIB("w:scratching!", 2, 8)],
                       words=[("w:tail?", "?", .22, .35, 1.2, "sun", (.2, .36), 1.5)])]},
    {"id": "zc_ep65_short3", "title": "What Keeps a Duck Warm in Cold Water?", "band": ("WHAT KEEPS A", "DUCK WARM?"), "thumb_text": "FLUFF!", "part": 3,
     "extra_first": [S("pond_dry", DCAM, "The pond is so, so cold. But this duck is cosy and warm! How does she do it?", part=3, q=True, tag="hook: cosy in the cold pond",
                       cam2=DCAM2, pcam=(DX, DY - 130, 1000), pcam2=(DX, DY - 120, 900), hide=["milo", "clover"], actors=[], props=[DUCK(), WIND(DX - 60, 645, .6)],
                       fx=[BOB(0.1, 6), *BLOW(0.3), WFLAP("w:cosy", n=4), DBLINK("w:warm!")],
                       words=[("w:How", "?", .25, .35, 1.2, "sun", (.22, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-3 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep65": {"place": "pond_rain", "cam": (1190, 800, 860), "actors": [],
                "props": [(A62.mamaduck, 1290, 985, 1.75), (A.beads, 1290, 985, 1.75)],
                "words": [("PLIP!", 430, 300, 240, "sun", -6)]},
    "zc_ep65_short1": {"place": "pond_rain", "cam": (1230, 800, 900), "actors": [], "props": [(A62.mamaduck, 1235, 985, 1.35), (A.beads, 1235, 985, 1.35)],
                       "words": [("ROLLS OFF!", 540, 420, 165, "sun")]},
    "zc_ep65_short2": {"place": "bank", "cam": (960, 780, 900), "actors": [], "props": [(A.preen, 955, 1020, 1.3)],
                       "words": [("NIBBLE!", 540, 380, 190, "sun")]},
    "zc_ep65_short3": {"place": "paper_pink", "cam": (960, 560, 1500), "actors": [], "props": [(A.downboard, 960, 620, 1.15)],
                       "words": [("FLUFF!", 540, 380, 210, "sun")]},
}
