"""zc_ep61: "Why Can't an Ostrich Fly?" - a cartoon fact lesson (2D, Savanna week: Tumble the baby elephant, Milo and a mama ostrich), told by
FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it,
ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and
its three Shorts", and the 3D music-and-sync process ("beat").

The story: one morning on the savanna. Cold open on the promise: the ostrich flaps and flaps, and her feet stay on the ground; Milo says his
name, the main intro. Part 1 (the water hole: a problem of FLYING): a very tall bird walks up to drink; Milo wants to race her to the big acacia,
"I'll fly, and you fly with me!" (the goal); she flaps and hops and comes down again; Tumble: why won't she lift off?; she is the biggest and
heaviest bird, far too heavy to fly (board); her wings are small for her big body (board); her feathers are soft and loose and do not hook
together (board); SO how will she ever get to the tree? She lifts one long, strong leg. Part 2 (the golden grass: a problem of SPEED): "go!",
she runs past Milo; no bird runs as fast on land (board); her long strong legs take giant steps and leave footprints; each print has two toes
(board: the only bird with two toes, made for speed); BUT a prickly bush is right in her way. Part 3 (the bush and the acacia: a problem of
TURNING): she holds her wings out, tips one up and one down and swoops round the bush; wings help her balance and turn (board); Tumble tries it
with his ears; she reaches the tree first; Milo: you're a running bird; the recap; callback to the first scene: this time Milo does not race,
he rides on her back to the water hole. Quiz, goodbye, like and subscribe, intro.
Nobody is hurt, lost, scared, trapped or alone; nothing chases anyone: they race for fun; the bush is passed with room to spare. The ostrich
has no voice (as in za_ep57), she is "she" (a grey-brown female, art_zc_ep14's ostrich_mom).

FACTS, read at the source on Dec 22 2026, about 1:55 PM ET (pages found by a web search and read by the session's page reader, which quoted these
verbatim, each under 125 characters):
 [SDZ]  San Diego Zoo Wildlife Alliance, Ostrich (animals.sandiegozoo.org/node/118; stored copy of Dec 22 2026):
        "The ostrich is the largest and heaviest living bird."   "As it is so heavy, this flightless bird that can never take to the skies;
        instead, it's built to run."   "Unlike most birds' feathers, ostrich feathers are loose, soft, and smooth."   "They don't hook together
        the way feathers of other birds do."   "its feet have only two toes for greater speed"   "Its long, thick, and powerful legs can cover great
        distances without much effort"   "ostriches hold their wings out to help them balance when they run, especially if they suddenly change
        direction."
 [NZ]   Smithsonian's National Zoo, How Fast Is an Ostrich? And More Fun Facts (stored copy of Dec 22 2026): "The common ostrich is the largest
        living bird in the world!"   "Ostriches can't fly, but no birds can match their speed on land."   "Ostriches are heavy with small flight
        wings and a flattened sternum (breastbone)."   "Ostriches are the fastest running birds in the world!"   "With their long, strong legs
        ostriches can cover more than 10 feet in a single stride."
 [RR]   Ranger Rick, The Body of a Ratite (stored copy): "The ostrich is the world's biggest bird."   "Ostriches and rheas, for example, have small
        wings that could never lift their heavy bodies off the ground."   "The feathers of ratites are loose."   "The ostrich is the only bird in
        the world that has only two toes."   "They can change direction quickly by raising one wing and lowering the other."
 [COL]  Columbus Zoo, Common ostrich (live): "The ostrich is the biggest and heaviest bird in the world."   "Ostriches can reach speeds of 35 to 40
        miles per hour in short bursts, making them the fastest birds on land."   "They have strong legs and long wings that help steer them as
        they run."   "Each leg has two toes"
 [PBS]  PBS Nature, Ostrich fact sheet (stored copy of Dec 21 2026): "The ostrich is the largest and heaviest living bird."   "Given their weight,
        they are flightless and cannot fly into the sky."   "They have long, strong legs with two clawed toes".
 [NGK]  National Geographic Kids, Ostrich (stored copy of Dec 11 2026): "The ostrich uses its short wings for balance, holding them outstretched
        when it runs."
 Said as: the ostrich is the biggest and heaviest bird in the whole world [SDZ, NZ, COL, PBS]; she is far too heavy to fly up into the sky
 [SDZ, PBS]; her wings are small for her big, heavy body and could never lift her off the ground [RR, NZ]; her feathers are soft and loose and
 do not hook together the way most birds' feathers do [SDZ, RR]; no other bird can run as fast on land [NZ, COL]; her long, strong legs take
 giant steps [NZ, SDZ]; she is the only bird with just two toes on each foot, feet made for running fast [RR, SDZ, COL]; when she runs she holds
 her wings out to help her balance and to turn quickly [SDZ, NGK, COL], tipping one wing up and one down [RR].
 Not facts, said as what happens in THIS story: the race to the acacia, the footprints in the sand, the bush, Tumble's ears, Milo's ride.
 Read but NOT said: speeds in numbers, stride lengths in feet, the breastbone, the eye size, the claws and defence.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep14 as A14        # the ostrich rigs
import art_za_ep57 as A57        # runboard
import art_za_ep28 as A28        # bush
import art_zc_ep58 as A58        # the tall-sky savanna places rh_hole, rh_sav, rh_bush, rh_acacia
import art_zc_ep61 as A          # prints, the boards, the thumbnail
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-60's helper)."""
    ws = kw.pop("words", ())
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
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep61", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Why Can't an Ostrich Fly?", "thumb_text": "FLAP, FLAP!", "series": "Animal Facts with Milo",
      "description": ("Why can't an ostrich fly? Milo the bluebird wants to race a very tall new friend to the big acacia tree: he will fly, and "
                      "she can fly with him! But the ostrich flaps and flaps, and her feet stay on the ground. Then she runs... A gentle savanna "
                      "animal story with Tumble the baby elephant for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that the ostrich is the biggest and heaviest bird in the world, far too heavy to fly; that her wings are small for "
                      "her big body and her feathers are soft and loose; that no other bird runs as fast on land, on long, strong legs; that she is "
                      "the only bird with just two toes on each foot; and that she holds her wings out to balance and turn when she runs.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Ostrich); Smithsonian's National Zoo (How Fast Is an Ostrich? "
                      "And More Fun Facts); Ranger Rick (The Body of a Ratite); Columbus Zoo (Common ostrich); PBS Nature (Ostrich fact sheet); "
                      "National Geographic Kids (Ostrich)."),
      "tags": ["why can't an ostrich fly", "ostrich for kids", "ostrich facts for kids", "biggest bird", "flightless bird", "ostrich cartoon",
               "savanna animals for kids", "african animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Tumble the baby elephant", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (every animal stands on G; f = faces left)
G = 930
TU = lambda x, f=False, y=G, s=.5: ("tumble", "tumble", x, y, s, f)
OS = lambda x, f=True, y=G, s=.5, who="ost": (who, "ostrich_mom", x, y, s, f)
MI = lambda x, y, s=.42: ("milo", "milo", x, y, s, False, True)
HOLE = [TU(420), OS(1320), MI(860, 420)]                     # the water hole: Tumble left, the ostrich right, facing each other
RACE = [TU(300), OS(620, False), MI(460, 380)]               # the start of the race: everyone facing right
BUSH = [TU(260), OS(560, False), MI(400, 360)]
TREE = [TU(380), OS(1250), MI(1000, 560)]                     # at the acacia: the ostrich already there
STAGES = {
    "rh_hole": HOLE, "rh_sav": RACE, "rh_bush": BUSH, "rh_acacia": TREE,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 560, 1920)


def T1(place, st, w=1000):
    """Tumble close: his whole body and room above for a word; 9:16 the whole calf above the caption"""
    a = next(x for x in st if x[0] == "tumble"); x, y = a[2], a[3]; d = -1 if a[5] else 1
    return dict(cam=(x + d * 70, y - 200, w), cam2=(x + d * 70, y - 200, round(w * .92)), pcam=(x + d * 70, y - 250, 1150), pcam2=(x + d * 70, y - 250, 1090),
                actors=st, hide=[b[0] for b in st if b[0] != "tumble"])


def O1(place, st, w=1000, who="ost"):
    """the ostrich close: her body, long neck and head; 9:16 all of her"""
    a = next(x for x in st if x[0] == who); x, y = a[2], a[3]; d = -1 if a[5] else 1
    return dict(cam=(x + d * 40, y - 330, w), cam2=(x + d * 40, y - 330, round(w * .92)), pcam=(x + d * 30, y - 300, 1200), pcam2=(x + d * 30, y - 300, 1140),
                actors=st, hide=[b[0] for b in st if b[0] != who])


def B1(place, st, w=640):
    a = next(x for x in st if x[0] == "milo"); x, y = a[2], a[3]
    return dict(cam=(x, y - 60, w), cam2=(x, y - 60, round(w * .92)), pcam=(x, y - 60, 860), pcam2=(x, y - 60, 800),
                actors=st, hide=[b[0] for b in st if b[0] != "milo"])


BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))
BIG_B = lambda y=560, s=1.0: prop("bb", A.bigboard, 960, y, s * 1.1, p=(960, y, s * .8))
WING_B = lambda y=560, s=1.0: prop("wb", A.wingboard, 960, y, s * 1.1, p=(960, y, s * .8))
TOE_B = lambda y=560, s=1.0: prop("tb", A.toeboard, 960, y, s * 1.1, p=(960, y, s * .8))
STEER_B = lambda y=560, s=1.0: prop("sb", A.steerboard, 960, y, s * 1.1, p=(960, y, s * .8))
RUN_B = lambda y=830, s=.62: prop("rb", A57.runboard, 960, y, s, p=(960, y - 40, s * .9))
PRINTS = lambda x=420, y=G + 10, s=.8: prop("pr", A.prints, x, y, s)
BUSHP = lambda x=980, y=G + 4, s=1.25: prop("bs", A28.bush, x, y, s)

# ------------------------------------------------------------------ moves
OW = "-150 -600"         # the ostrich's wing turns about its back end
def WFLAP(at, who="ost", n=4, deg=-34, d=.2): return ("to", at, "#{p}%s-wing" % who, {"rotation": deg, "svgOrigin": OW, "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the ostrich flaps her wings")
def WOUT(at, who="ost", deg=-24, d=.35): return ("to", at, "#{p}%s-wing" % who, {"rotation": deg, "svgOrigin": OW, "duration": d, "ease": "power2.out"}, "she holds her wing out")
def TILT(at, who="ost", deg=-8, d=.5): return ("to", at, "#{p}%s" % who, {"rotation": deg, "svgOrigin": "0 0", "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "she leans into the turn")
def RUN(at, dx, d, who="ost"): return [("walk", at, who, dx, d), ("to", at, "#{p}%s-fl,#{p}%s-fl2" % (who, who), {"rotation": 26, "svgOrigin": "10 -420", "duration": .14, "yoyo": True, "repeat": int(d / .14) | 1, "ease": "sine.inOut"}, "she runs, long legs pumping")]
def NECKUP(at, who="ost", deg=-10): return ("lookat", at, who, deg)
def EFLAP(at, n=5): return ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": "250 -590", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps an ear")
def EOUT(at): return ("to", at, "#{p}tumble-ear", {"rotation": -26, "svgOrigin": "250 -590", "duration": .4, "ease": "power2.out"}, "Tumble spreads his ear wide")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def RING(at, board, name): return ("fromto", at, f"#{{p}}{board}-{name}", {"opacity": 0}, {"opacity": 1, "duration": .3}, f"the {name} is ringed")
def STAMP(at, k, n="pr"): return ("fromto", at, f"#{{p}}{n}-{k}", {"opacity": 0}, {"opacity": 1, "duration": .15}, "a footprint")
def PATH(at, d=3.0): return ("fromto", at, "#{p}sb-path", {"strokeDashoffset": 400}, {"strokeDashoffset": 0, "duration": d, "ease": "none"}, "the path runs round the bush")
def ZOOM(at, d=2.4): return [("to", at, "#{p}rb-os", {"x": "+=60", "duration": d / 4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the board ostrich runs"),
                             ("fromto", at, "#{p}rb-sl", {"opacity": .2}, {"opacity": 1, "duration": .2, "yoyo": True, "repeat": 9}, "")]

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "Can an ostrich fly up into the sky? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": ("big", "No! She is far too big and heavy to fly.", "NO!")},
    {"q": "How many toes are on each ostrich foot? Two, or five?", "right": "TWO", "wrong": ["FIVE"],
     "rev": ("toe", "Two! Two strong toes, made for running fast.", "TWO!")},
    {"q": "What do her wings help her do when she runs? Turn, or swim?", "right": "TURN", "wrong": ["SWIM"],
     "rev": ("turn", "Turn! She tips her wings and swoops around.", "TURN!")},
    {"q": "Is the ostrich the biggest bird, or the smallest?", "right": "BIGGEST", "wrong": ["SMALLEST"],
     "rev": ("big", "The biggest! The biggest bird in the whole world.", "BIGGEST!")},
    {"q": "How did the ostrich get to the big tree? Did she run, or fly?", "right": "RUN", "wrong": ["FLY"],
     "rev": ("run", "She ran! No other bird runs so fast on land.", "RUN!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: she flaps and flaps, feet on the ground
    S("rh_sav", (900, 640, 1100), "Why can't an ostrich fly? Look! She flaps her wings, again and again. But her feet stay on the ground!",
      q=True, tag="hook: she flaps, feet on the ground", actors=[OS(900, False), MI(1250, 520)], cam2=(900, 640, 1000), pcam=(960, 600, 1300), pcam2=(960, 600, 1240),
      fx=[WFLAP(0.3, n=8), ("hop", "w:again", "ost", 2), WFLAP("w:feet", n=3), MFLAP(0.3, 30)],
      words=[("w:flaps", "FLAP, FLAP!", .25, .3, .7, "pill", (.5, .3), .7), ("w:ground!", "STILL DOWN", .75, .72, .7, "sun", (.5, .72), .7)]),
    S("rh_sav", **B1("rh_sav", [MI(1250, 520)], 680), say="I'm Milo the bluebird, and I can fly way up high! Today Tumble and I find out why our tall new friend stays down.",
      tag="hook: Milo", fx=[MFLAP("w:Milo", 7), ("face", 0.02, "milo", "happy"), ("hop", "w:high!", "milo"), ("face", "w:down.", "milo", "wow")],
      words=[("w:Milo", "MILO!", .3, .3, .7, "sun", (.5, .32), .7), ("w:high!", "UP HIGH!", .72, .7, .7, "pill", (.5, .7), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the water hole: the goal, the flapping, big and heavy, small wings, soft loose feathers
    S("rh_hole", WIDE, "Early in the morning, Tumble splashes at the water hole. Then a very tall bird walks up on long legs, step, step, step.",
      part=1, trans="iris", tag="the water hole: a tall bird walks up", actors=[TU(420), OS(1800)], pcam=(900, 560, 2200), cam2=(1000, 560, 1760), pcam2=(900, 560, 2240),
      fx=[EFLAP(0.2, 5), ("trunk", 0.3, "tumble", -60), ("trunk", 1.6, "tumble", 0), ("walk", "w:Then", "ost", -480, 3.6), ("lookat", "w:legs,", "tumble", -8)],
      words=[("w:bird", "A TALL BIRD", .7, .25, .6, "sun", (.6, .3), .6)]),
    S("rh_hole", **T1("rh_hole", HOLE), say="Hello! You're so tall, I have to look way up to see you. Milo, come and meet our new friend!", who="tumble", part=1,
      tag="Tumble: so tall", fx=[("face", 0.02, "tumble", "wow"), ("lookat", 0.02, "tumble", -12), ("face", "w:Milo,", "tumble", "happy"), ("trunk", "w:Milo,", "tumble", -70), ("hop", "w:friend!", "tumble")],
      words=[("w:up", "WAY UP!", .7, .24, .8, "sun", (.5, .32), .8)]),
    S("rh_hole", (900, 600, 1500), "Milo swoops down from the blue sky, and lands right between them, on a little rock.", part=1, tag="Milo swoops down",
      actors=[TU(420), OS(1320), MI(1500, 120)], pcam=(885, 560, 2250), cam2=(900, 600, 1400), pcam2=(885, 560, 2200),
      fx=[("fly", 0.2, "milo", 860, 760, 3.0), MFLAP(0.2, 17), ("face", 0.02, "tumble", "happy"), ("lookat", "w:lands", "ost", 6)],
      words=[("w:swoops", "SWOOP!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("rh_hole", **B1("rh_hole", [MI(860, 760)], 660), say="Good morning! Let's race to the big acacia tree, over there. I'll fly, and you can fly with me!", part=1,
      tag="Milo: race me, fly with me (the goal)", fx=[("face", 0.02, "milo", "happy"), ("hop", "w:race", "milo"), MFLAP("w:fly,", 5), ("hop", "w:me!", "milo")],
      words=[("w:race", "A RACE!", .3, .3, .8, "sun", (.5, .32), .8), ("w:fly,", "FLY WITH ME!", .7, .7, .62, "pill", (.5, .7), .62)]),
    S("rh_hole", **O1("rh_hole", HOLE), say="The ostrich opens her wings. Flap, flap, flap! She hops up, and down she comes again.", part=1, tag="she flaps and hops: down again",
      fx=[WFLAP("w:opens", n=7), ("hop", "w:hops", "ost"), ("lookat", "w:down", "ost", 8), ("lookat", "w:again.", "ost", 0)],
      words=[("w:Flap,", "FLAP!", .25, .3, .8, "sun", (.5, .32), .8), ("w:down", "BUMP!", .75, .72, .7, "pill", (.78, .55), .6)]),
    S("rh_hole", **T1("rh_hole", HOLE), say="She can't take off! Why won't she lift up into the air, Milo? Her wings are working so hard.", who="tumble", part=1,
      tag="Tumble: why won't she lift off?", fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:Why", "tumble", -40), ("trunk", "w:Her", "tumble", 0), ("nod", "w:hard.", "tumble")],
      words=[("w:Why", "WHY?", .7, .24, .9, "sun", (.5, .32), .9)]),
    S("rh_hole", **B1("rh_hole", [MI(860, 760)], 660), say="Nothing is wrong with her wings. Let's see how big she is, next to a little bird like me.", part=1,
      tag="Milo: let's see how big she is", fx=[("face", 0.02, "milo", "happy"), ("nod", "w:Nothing", "milo"), ("hop", "w:big", "milo")],
      words=[("w:big", "HOW BIG?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="The ostrich is the biggest, heaviest bird in the whole world. She is far too heavy to fly up into the sky.", part=1,
      tag="fact: the biggest, heaviest bird, too heavy to fly", props=[BIG_B()],
      fx=[RING("w:biggest,", "bb", "rbig"), ("to", "w:world.", "#{p}bb-bird", {"y": "-=20", "duration": .2, "yoyo": True, "repeat": 3}, ""),
          ("to", "w:heavy", "#{p}bb-os", {"y": "+=8", "duration": .25, "yoyo": True, "repeat": 3}, "the ostrich stomps")],
      words=[("w:biggest,", "BIGGEST BIRD", .28, .24, .55, "sun", (.3, .3), .45), ("w:heavy", "TOO HEAVY", .3, .44, .55, "pill", (.3, .72), .45)]),
    S("paper_blue", **BOARD, say="And her wings are small for her big, heavy body. They could never lift her off the ground.", part=1,
      tag="fact: small wings for her big body", props=[WING_B()],
      fx=[RING("w:wings", "wb", "rwing"), ("to", "w:lift", "#{p}wbo-wing", {"rotation": -30, "svgOrigin": OW, "duration": .2, "yoyo": True, "repeat": 5}, "the board wing flaps")],
      words=[("w:small", "SMALL WINGS", .3, .76, .55, "sun", (.3, .72), .45)]),
    S("paper_pink", **BOARD, say="Her feathers are soft and loose, too. They don't hook together, the way most birds' feathers do.", part=1,
      tag="fact: soft, loose feathers", props=[WING_B()],
      fx=[RING("w:feathers", "wb", "rplume"), ("to", "w:loose,", "#{p}wb-plume", {"x": "+=8", "duration": .25, "yoyo": True, "repeat": 7}, "the plume sways")],
      words=[("w:soft", "SOFT AND LOOSE", .72, .2, .5, "pill", (.7, .3), .42)]),
    S("rh_hole", **T1("rh_hole", HOLE), say="Little wings and fluffy feathers. So how will she ever get all the way to the big tree?", who="tumble", part=1,
      tag="Tumble: so how will she get there?", fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:fluffy", "tumble"), ("face", "w:So", "tumble", "wow"), ("trunk", "w:tree?", "tumble", -50)],
      words=[("w:how", "HOW?", .7, .24, .9, "sun", (.5, .32), .9)]),
    S("rh_hole", **O1("rh_hole", HOLE), say="The ostrich looks far across the grass, at the big acacia tree. Then she lifts one long, strong leg.", part=1,
      tag="she lifts one long leg (part 1 ends)",
      fx=[("lookat", "w:looks", "ost", -10), ("to", "w:lifts", "#{p}ost-fl", {"rotation": -30, "svgOrigin": "40 -420", "duration": .5, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "she lifts one leg")],
      words=[("w:leg.", "READY...", .75, .3, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: the golden grass: she runs, fastest bird on land, giant steps, two toes, a bush ahead
    S("rh_sav", WIDE, "Ready, steady, go! Milo flies off fast. Tumble trots along behind him. And the ostrich runs!", part=2, trans="iris",
      tag="go! she runs", actors=[TU(300), OS(-200, False), MI(460, 380)], pcam=(960, 600, 1800), cam2=(1000, 560, 1760), pcam2=(960, 600, 1820),
      fx=[("fly", "w:Milo", "milo", 1500, 300, 4.0), MFLAP("w:Milo", 25), ("walk", "w:Tumble", "tumble", 400, 3.4), EFLAP("w:Tumble", 9),
          *RUN("w:ostrich", 2300, 1.8), WOUT("w:ostrich", deg=-18)],
      words=[("w:go!", "GO!", .5, .3, 1.0, "sun", (.5, .32), 1.0), ("w:runs!", "ZOOM!", .75, .6, .8, "pill", (.65, .42), .7)]),
    S("rh_sav", **B1("rh_sav", [MI(1100, 330)], 660), say="Whoa! She zoomed right past me, and I'm flying as fast as I can! Look at her go!", part=2,
      tag="Milo: she zoomed past me", fx=[MFLAP(0.02, 20), ("face", 0.02, "milo", "wow"), ("hop", "w:past", "milo"), ("face", "w:can!", "milo", "happy")],
      words=[("w:Whoa!", "WHOA!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("rh_sav", **T1("rh_sav", [TU(700)]), say="Wait for me! My legs are short, and her legs are so long. She's already far away!", who="tumble", part=2,
      tag="Tumble: wait for me", fx=[("face", 0.02, "tumble", "wow"), EFLAP(0.02, 9), ("trunk", "w:Wait", "tumble", -60), ("trunk", "w:legs", "tumble", 0), ("face", "w:She's", "tumble", "happy")],
      words=[("w:Wait", "WAIT FOR ME!", .7, .24, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", **BOARD, say="An ostrich can't fly. But no other bird can run as fast as an ostrich, on land!", part=2, tag="fact: no bird runs faster on land",
      props=[RUN_B()], fx=ZOOM(0.2, 4.0),
      words=[("w:run", "FASTEST RUNNER", .5, .22, .55, "sun", (.5, .3), .45)]),
    S("rh_sav", (1000, 700, 1700), "Her long, strong legs take giant steps, far across the grass, leaving footprints in the sand.", part=2, tag="giant steps, footprints",
      actors=[OS(200, False)], props=[PRINTS(420, G + 10, .8)], pcam=(1000, 650, 1800), cam2=(1000, 700, 1580), pcam2=(1000, 650, 1720),
      fx=[*RUN(0.2, 1500, 4.2), WOUT(0.2, deg=-18), ("fromto", 0.02, "#{p}pr-a,#{p}pr-b,#{p}pr-c,#{p}pr-d", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""),
          STAMP(1.1, "a"), STAMP(1.9, "b"), STAMP(2.7, "c"), STAMP(3.5, "d")],
      words=[("w:giant", "GIANT STEPS", .3, .26, .65, "sun", (.5, .3), .65)]),
    S("rh_sav", (1000, 560, 1700), "Milo flaps faster and faster, but the ostrich is far ahead, with a little cloud of dust behind her.", part=2, tag="Milo can't catch up",
      actors=[OS(900, False), MI(200, 560)], pcam=(1150, 600, 1800), cam2=(1000, 560, 1560), pcam2=(1150, 600, 1720),
      fx=[("fly", 0.2, "milo", 820, 580, 5.4), MFLAP(0.2, 33), *RUN(0.2, 500, 5.4), WOUT(0.2, deg=-18)],
      words=[("w:far", "FAR AHEAD!", .72, .3, .7, "sun", (.5, .32), .7)]),
    S("rh_sav", (780, 780, 1040), "Milo, look down here! Her footprints, pressed in the soft sand. And each one has only two toes!", who="tumble", part=2, tag="Tumble: two toes in the prints",
      actors=[TU(360)], props=[PRINTS(760, G + 10, 1.0)], pcam=(700, 720, 1500), cam2=(800, 770, 980), pcam2=(700, 720, 1440),
      fx=[("walk", 0.1, "tumble", 120, 1.2), ("face", 0.02, "tumble", "happy"), ("face", "w:look!", "tumble", "wow"), ("trunk", "w:footprints", "tumble", 30), ("nod", "w:two", "tumble")],
      words=[("w:two", "TWO TOES!", .72, .28, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="The ostrich is the only bird in the world with just two toes on each foot. Her feet are made for running fast.", part=2,
      tag="fact: the only bird with two toes", props=[TOE_B()],
      fx=[RING("w:two", "tb", "rtoe"), ("to", "w:running", "#{p}tb-print", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "")],
      words=[("w:two", "JUST TWO", .72, .24, .6, "sun", (.7, .3), .45)]),
    S("rh_sav", (780, 780, 1040), "One toe, two toes. A big toe, and a little toe. Like two strong running shoes!", who="tumble", part=2, tag="Tumble: big toe, little toe",
      actors=[TU(520)], props=[PRINTS(800, G + 10, 1.0)], pcam=(760, 720, 1500), cam2=(800, 770, 980), pcam2=(760, 720, 1440),
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:One", "tumble", 30), ("trunk", "w:shoes!", "tumble", -40), ("hop", "w:shoes!", "tumble")],
      words=[("w:big", "BIG TOE", .72, .28, .7, "sun", (.5, .32), .7), ("w:little", "LITTLE TOE", .8, .5, .55, "pill", (.62, .64), .55)]),
    S("rh_sav", **B1("rh_sav", [MI(1100, 330)], 660), say="Two big toes, and long, strong legs. No wonder she's the fastest bird on land!", part=2,
      tag="Milo: no wonder she's so fast", fx=[MFLAP(0.02, 9), ("face", 0.02, "milo", "happy"), ("hop", "w:toes,", "milo"), ("hop", "w:fastest", "milo")],
      words=[("w:fastest", "SO FAST!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("rh_sav", WIDE, "Tumble and Milo follow the footprints across the golden grass, toward the big acacia tree.", part=2, tag="following the footprints",
      actors=[TU(100), MI(-100, 380)], props=[PRINTS(500, G + 10, .8)], pcam=(960, 600, 1800), cam2=(1000, 560, 1760), pcam2=(960, 600, 1820),
      fx=[("walk", 0.2, "tumble", 1100, 5.6), EFLAP(0.2, 11), ("fly", 0.2, "milo", 1100, 360, 5.6), MFLAP(0.2, 33)],
      words=[("w:footprints", "FOLLOW THE PRINTS", .5, .25, .6, "sun", (.5, .3), .6)]),
    S("rh_sav", (1150, 720, 1500), "But look ahead! A big, prickly bush is right in her way. How will she get around it, going so fast?", who="tumble", part=2,
      tag="Tumble: a bush ahead (part 2 ends)", actors=[TU(700)], props=[BUSHP(1300, G + 4, 1.25)], pcam=(1000, 700, 1500), cam2=(1150, 720, 1380), pcam2=(1000, 700, 1440),
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:look", "tumble", -50), ("trunk", "w:How", "tumble", 0), ("nod", "w:fast?", "tumble")],
      words=[("w:bush", "A BUSH!", .8, .3, .8, "sun", (.6, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: the bush and the acacia: wings to turn, Tumble's ears, she arrives first, the ride back
    S("rh_bush", WIDE, "The ostrich holds her wings out wide. She tips one wing up, one wing down, and swoops right around the bush!", part=3, trans="iris",
      tag="she swoops round the bush", actors=[OS(-150, False)], props=[BUSHP(980, G + 4, 1.25)], pcam=(960, 600, 1800), cam2=(1000, 560, 1760), pcam2=(960, 600, 1820),
      fx=[*RUN(0.2, 1550, 6.2), WOUT("w:out", deg=-24), ("to", "w:tips", "#{p}ost_w", {"y": "-=140", "duration": 1.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "she swerves round"),
          TILT("w:tips", deg=-8, d=.9), WOUT("w:down,", deg=-6)],
      words=[("w:swoops", "SWOOP!", .7, .28, .8, "sun", (.6, .32), .8)]),
    S("rh_bush", **B1("rh_bush", [MI(700, 330)], 660), say="Her wings aren't for flying at all. They help her balance, and turn!", part=3, tag="Milo: they help her turn",
      fx=[MFLAP(0.02, 9), ("face", 0.02, "milo", "wow"), ("face", "w:They", "milo", "happy"), ("hop", "w:turn!", "milo")],
      words=[("w:turn!", "TURN!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("paper_pink", **BOARD, say="When an ostrich runs, she holds her wings out to help her balance, and to turn quickly, this way and that way.", part=3,
      tag="fact: wings for balance and turning", props=[STEER_B()],
      fx=[PATH(0.2, 6.0), ("to", "w:balance,", "#{p}sbo-wing", {"rotation": -42, "svgOrigin": OW, "duration": .5, "yoyo": True, "repeat": 3}, "the board wing tips")],
      words=[("w:balance,", "BALANCE", .28, .22, .55, "sun", (.3, .3), .45), ("w:turn", "TURN!", .72, .22, .6, "pill", (.7, .3), .45)]),
    S("rh_bush", **T1("rh_bush", [TU(700)]), say="Wings out, to turn! Can I try it too? I don't have wings, but I have big ears!", who="tumble", part=3, tag="Tumble: can I try with my ears?",
      fx=[("face", 0.02, "tumble", "happy"), EOUT("w:ears?"), ("hop", "w:try", "tumble")],
      words=[("w:ears?", "MY EARS!", .7, .24, .8, "sun", (.5, .32), .8)]),
    S("rh_bush", (980, 680, 1600), "Tumble spreads his ears wide, and trots around the bush, this way, and that way. Round he goes!", part=3, tag="Tumble swerves round the bush",
      actors=[TU(250)], props=[BUSHP(980, G + 4, 1.25)], pcam=(1000, 620, 2100), cam2=(980, 680, 1480), pcam2=(1000, 620, 2040),
      fx=[EOUT(0.2), ("walk", "w:trots", "tumble", 1000, 4.6), ("to", "w:trots", "#{p}tumble_w", {"y": "-=110", "duration": 1.2, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Tumble swerves"),
          ("face", "w:Round", "tumble", "happy")],
      words=[("w:Round", "ROUND HE GOES!", .3, .3, .9, "sun", (.5, .32), .55)]),
    S("rh_acacia", WIDE, "At the big acacia tree, the ostrich is already waiting. Milo flutters down beside her, and Tumble trots up last, puffing.", part=3, trans="cut",
      tag="at the acacia: she won", actors=[TU(-200), OS(1250), MI(-100, 200)], pcam=(900, 600, 1800), cam2=(960, 560, 1760), pcam2=(900, 600, 1820),
      fx=[("face", 0.02, "ost", "happy"), ("nod", 0.4, "ost"), ("fly", "w:Milo", "milo", 1000, 560, 2.6), MFLAP("w:Milo", 15), ("walk", "w:Tumble", "tumble", 580, 3.0), EFLAP("w:puffing.", 5)],
      words=[("w:waiting.", "FIRST!", .72, .28, .8, "sun", (.65, .32), .8)]),
    S("rh_acacia", **T1("rh_acacia", TREE), say="Puff, puff! You're so quick! I trotted as fast as my legs could go.", who="tumble", part=3, tag="Tumble: puff, puff",
      fx=[("face", 0.02, "tumble", "happy"), EFLAP(0.02, 7), ("nod", "w:quick!", "tumble"), ("hop", "w:go.", "tumble")],
      words=[("w:Puff,", "PUFF, PUFF!", .7, .24, .7, "sun", (.5, .32), .7)]),
    S("rh_acacia", **B1("rh_acacia", TREE, 660), say="You win, tall friend! You don't need to fly at all. You're a running bird!", part=3, tag="Milo: you're a running bird",
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:win,", "milo"), MFLAP("w:running", 5)],
      words=[("w:running", "A RUNNING BIRD!", .5, .22, .62, "sun", (.5, .3), .62)]),
    S("rh_acacia", **O1("rh_acacia", TREE), say="The ostrich fluffs up her soft feathers, and bobs her long neck, up and down.", part=3, tag="she fluffs up and bobs",
      fx=[("to", "w:fluffs", "#{p}ost-all", {"scale": 1.04, "transformOrigin": "50% 100%", "duration": .35, "yoyo": True, "repeat": 1}, "she fluffs up"),
          ("nod", "w:bobs", "ost"), WFLAP("w:fluffs", n=2, deg=-14)],
      words=[("w:bobs", "BOB, BOB!", .25, .3, .8, "sun", (.5, .32), .8)]),
    S("rh_acacia", **B1("rh_acacia", TREE, 700), say="So that's why an ostrich can't fly. She's big and heavy, with little wings and soft feathers. But she runs fast, on two-toed feet!",
      part=3, tag="Milo: the answer",
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:heavy,", "milo"), MFLAP("w:wings", 3), ("face", "w:But", "milo", "wow"), ("hop", "w:feet!", "milo")],
      words=[("w:heavy,", "BIG AND HEAVY", .28, .72, .55, "sun", (.5, .3), .5), ("w:wings", "LITTLE WINGS", .75, .25, .55, "pill", (.5, .36), .45),
             ("w:runs", "RUNS FAST!", .72, .72, .62, "sun", (.5, .7), .5)]),
    S("rh_acacia", **T1("rh_acacia", TREE), say="Let's all go back to the water hole, for a cool drink! Milo, will you fly there again?", who="tumble", part=3, tag="Tumble: back to the water hole",
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:back", "tumble", -60), ("trunk", "w:Milo,", "tumble", 0), ("hop", "w:again?", "tumble")],
      words=[("w:water", "WATER HOLE!", .7, .24, .7, "sun", (.5, .32), .7)]),
    S("rh_hole", WIDE, "Not this time! Milo hops onto the ostrich's back, and gets a speedy ride all the way to the water hole. What fun!", part=3, trans="iris",
      tag="back at the water hole: Milo rides (callback)", actors=[TU(-150), OS(-450, False), MI(-460, 600, .36)], pcam=(960, 600, 1800), cam2=(1000, 560, 1760), pcam2=(960, 600, 1820),
      fx=[*RUN(0.3, 1650, 4.0), ("to", 0.3, "#{p}milo_w", {"x": "+=1650", "duration": 4.0, "ease": "none"}, "Milo rides on her back"), ("walk", 0.6, "tumble", 520, 4.0),
          ("face", 0.02, "milo", "happy"), ("hop", "w:fun!", "milo")],
      words=[("w:ride", "A SPEEDY RIDE!", .5, .25, .65, "sun", (.5, .3), .65)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our tall, speedy friend?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:friend?", "milo", 2)])]
QB = {"big": ("paper", lambda: BIG_B(690, .58), [("to", 0.3, "#{p}bb-os", {"y": "+=8", "duration": .25, "yoyo": True, "repeat": 3}, "the ostrich stomps")]),
      "toe": ("paper_blue", lambda: TOE_B(690, .58), [("to", 0.3, "#{p}tb-print", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "")]),
      "turn": ("paper_pink", lambda: STEER_B(690, .58), [PATH(0.3, 4.0)]),
      "run": ("paper", lambda: RUN_B(860, .46), ZOOM(0.3, 3.0))}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("rh_hole", (900, 600, 1700), "Thank you, Ostrich and Tumble, for a speedy morning on the savanna! Run and splash, little friends.", tag="goodbye Ostrich and Tumble",
      actors=[TU(420), OS(1320), MI(860, 420)], pcam=(900, 620, 1800), cam2=(900, 600, 1560),
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), ("hop", "w:speedy", "tumble"), ("nod", "w:Run", "ost"), EFLAP("w:splash,", 5), ("hop", "w:friends.", "milo")],
      words=[("w:Thank", "THANK YOU!", .72, .22, .7, "sun", (.5, .3), .7)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep61_short1", "title": "Why Can't the Biggest Bird Fly?", "band": ("BIGGEST BIRD", "CAN'T FLY?"), "thumb_text": "TOO HEAVY!", "part": 1,
     "extra_first": [S("rh_hole", (1320, 620, 1000), "Why can't the biggest bird in the world fly up into the sky?", part=1, q=True, tag="hook: why can't she fly?",
                       actors=[OS(1320)], pcam=(1320, 620, 1250), cam2=(1320, 620, 920), pcam2=(1320, 620, 1190),
                       fx=[WFLAP(0.3, n=9), ("hop", "w:fly", "ost")],
                       words=[("w:sky?", "?", .25, .3, 1.4, "sun", (.78, .45), 1.5)])]},
    {"id": "zc_ep61_short2", "title": "How Fast Can an Ostrich Run?", "band": ("HOW FAST CAN", "SHE RUN?"), "thumb_text": "ZOOM!", "part": 2,
     "extra_first": [S("rh_sav", (960, 640, 1300), "How fast can a bird run, if she can't fly?", part=2, q=True, tag="hook: how fast?",
                       actors=[OS(500, False)], pcam=(960, 620, 1400), cam2=(960, 640, 1200), pcam2=(960, 620, 1340),
                       fx=[*RUN(0.2, 700, 3.6), WOUT(0.2, deg=-18)],
                       words=[("w:fly?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep61_short3", "title": "What Are an Ostrich's Wings For?", "band": ("WHAT ARE HER", "WINGS FOR?"), "thumb_text": "SWOOSH!", "part": 3,
     "extra_first": [S("rh_bush", (700, 620, 1000), "If an ostrich can't fly, what are her big feathery wings for?", part=3, q=True, tag="hook: what are the wings for?",
                       actors=[OS(700)], pcam=(700, 620, 1250), cam2=(700, 620, 920), pcam2=(700, 620, 1190),
                       fx=[WOUT(0.3, deg=-30), ("lookat", "w:wings", "ost", -8), WFLAP("w:for?", n=2, deg=-34)],
                       words=[("w:for?", "?", .75, .3, 1.4, "sun", (.7, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep61": {"place": "rh_sav", "cam": (760, 520, 1100), "actors": [], "props": [(A.ost_thumb, 640, 1010, .72)],
                "words": [("FLAP, FLAP!", 1500, 430, 150, "sun", -5)]},
    "zc_ep61_short1": {"place": "rh_hole", "cam": (960, 560, 1000), "actors": [("ostrich_mom", 960, 930, .62, True, "")],
                       "words": [("TOO HEAVY!", 540, 1640, 140, "sun")]},
    "zc_ep61_short2": {"place": "rh_sav", "cam": (960, 560, 1000), "actors": [], "props": [(A57.runboard, 900, 1000, .6)],
                       "words": [("ZOOM!", 540, 1640, 180, "sun")]},
    "zc_ep61_short3": {"place": "rh_bush", "cam": (960, 600, 1000), "actors": [("ostrich_mom", 990, 930, .6, False, 'gsap.set("#P-wing",{rotation:-32,svgOrigin:"-150 -600"});gsap.set("#P",{rotation:-6,svgOrigin:"0 0"});')], "props": [(A28.bush, 760, 940, .8)],
                       "words": [("SWOOSH!", 540, 1640, 170, "sun")]},
}
