"""zc_ep57: "How Does an Octopus Squeeze Through Tiny Gaps?" - a cartoon fact lesson (2D, Ocean week: Ollie the octopus and Tula the sea
turtle), told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking
pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE", "A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day with Ollie, who needs a door for his home. Cold open on the promise: an orange arm curls out of a tiny hole in a rock,
then the whole octopus pours out after it. Milo says his name, the main intro. Part 1 (the reef, morning: too small): Tula visits Ollie's
home, a hole she could only fit her nose in; Ollie squeezes out, one arm, more arms, then his head; he has no bones, his beak is his only
hard part (board), the steps (board); his goal: a round stone to close his door at night (octopuses really do pull a rock in as a door);
a coral wall stands in the way with a teeny gap at the bottom: Tula's hard shell cannot fit, so she swims the long way round, and Ollie
squeezes through. Part 2 (the stones: too steep): stones too big and too small; the right one sits on top of the big steep rock; Ollie's
suckers hold on, he climbs, he tastes the stone with his suckers (board); two arms to carry, the others to creep down. Part 3 (the sand:
too far): crawling home on his arms is slow and the sun is going down, so Ollie shoots water out of his siphon and zooms (board); home
at starlight, he squeezes back in (callback to the morning) and pulls the stone into the doorway; goodnight. Quiz, goodbye, like and
subscribe, the intro.
Nobody is hurt, lost, scared or trapped: the wall is a shortcut only Ollie can take (Tula swims round, happily), the rock is a climb he
can do, the dark is bedtime at home with friends.

FACTS, read at the source on Dec 20 2026, about 1:45 PM ET (found by a web search, read by the session's page reader, which quoted these
verbatim; all seven pages loaded):
 [RR]  Ranger Rick, "8 Great Octopus Facts" (kids.rangerrick.org/articles/8-great-octopus-facts/): "Because an octopus has no bones, it's
       almost totally soft and squishy."; "An octopus gets its name from its eight long arms."; "The arms are lined with suckers";
       "it uses them to hold on to things such as rocks, coral, even the glass sides of an aquarium."; "The octopus is also able to taste
       with its suckers."; "An octopus likes to hide in a den."; "Its den can be anything from a hole or crack in rock or coral to an old
       shell"; "When an octopus needs to move fast, it shoots water out of the siphon."
 [NG]  National Geographic, "Octopuses, facts and information": "Their soft bodies mean octopuses can fit into impossibly small nooks and
       crannies"; "as long as the holes are not smaller than the only hard parts of their bodies: their beaks."; "eight very useful arms";
       "The octopus's arms are lined with hundreds of suckers"; "letting the animal touch, smell, and manipulate objects."; "Some even make a
       door for themselves—a rock pulled into place once they're safely tucked into their homes."; "shooting themselves forward by
       expelling water from a muscular tube called a siphon."
 [NGK] National Geographic Kids, "Octopus": "eight long arms"; "blasting water through a muscular tube on the body called a siphon.";
       "Octopuses also crawl along the ocean's floor"; "Octopuses sometimes even fashion a rock "door" for their den".
 [SM]  Smithsonian Magazine, "Octopuses Are the Ultimate Escape Artists..." (Nov 10 2026): "Octopus bodies are mostly soft and pliable.";
       "First, they probed the hole with one arm"; "Then, they snaked a few more arms through the hole."; "Then, they pulled their head and
       mantle through."
 [SN]  Science News, "How octopuses squeeze through tiny openings, step by step" (Nov 5 2026): "First, they snuck one or two arms through the
       hole and then threaded a couple more arms through."; "Octopuses are mostly squishy muscle".
 [PS]  Popular Science, "How do octopuses squeeze through tiny holes?" (Nov 5 2026): "each octopus initially prodded the opening with its arms
       before passing one limb through the hole."
 Said as: an octopus has no bones, it is soft and squishy [RR, NG, SM, SN]; its only hard part is its beak, and it can fit through a gap as
 long as its beak fits [NG]; first one arm goes through, then more arms, last the head and body [SM, SN, PS]; an octopus has eight arms [RR,
 NG, NGK]; the arms are lined with suckers that hold on to rocks and coral [RR, NG]; an octopus can taste with its suckers [RR]; an octopus
 lives in a den, a hole in a rock [RR, NG, NGK]; some octopuses pull a rock into place as a door [NG, NGK]; octopuses crawl along the sea
 floor [NGK]; to move fast an octopus shoots water out of a tube on its body called a siphon [RR, NG, NGK].
 Not facts, said as what happens in THIS story: the coral wall and its gap, the stone on the big rock, what the stone tastes like (a joke:
 "salty and smooth"), Tula swimming round, two arms carrying.
 Not used: ink, colour change (za_ep35 had it), sucker numbers, hunting, "eye distance" of the Smithsonian study.
 Ollie and his drawing are za_ep35's; he speaks for the first time here (his own voice setting below).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts (kit.PT["turtle"])
import art_za_ep13 as A13        # "rocks"
import art_za_ep24 as A24        # "sandy_sea", "rainbowreef" (Milo's reef rock)
import art_za_ep35 as A35        # Ollie ("octopus"), suckerboard, armsboard, bubbles
import art_za_ep67 as A67        # "starreef", "starrock", "starreef_eve"
import art_zc_ep57 as A          # den, armpeek, gapwall, stone, the boards
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-56's helper)."""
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


EP = {"id": "zc_ep57", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "tula": {"voice": "bf_emma", "speed": .8, "gain": .8},
               "ollie": {"voice": "af_nova", "speed": .92, "pitch": 4, "formant": 1.18, "gain": 1.05}},
      "title": "How Does an Octopus Squeeze Through Tiny Gaps?", "thumb_text": "SQUISH!", "series": "Animal Facts with Milo",
      "description": ("How does an octopus squeeze through tiny gaps? Ollie the octopus lives in a hole in a rock, and today he needs a door for his "
                      "home: one round, smooth stone. Spend one day under the sea with Ollie, Tula the sea turtle and Milo the bluebird: a gentle "
                      "ocean animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that an octopus has no bones and is soft and squishy; that its only hard part is its little beak, so it can fit "
                      "through a gap its beak fits through; that it goes through one arm first, then more arms, then its head and body; that its "
                      "eight arms are lined with suckers that hold on to rocks and can even taste; that octopuses crawl along the sea floor and "
                      "move fast by shooting water out of a tube called a siphon; and that some octopuses pull a rock into place as a door.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nRanger Rick (8 Great Octopus Facts); National Geographic (Octopuses, facts and information); "
                      "National Geographic Kids (Octopus); Smithsonian Magazine (Octopuses Are the Ultimate Escape Artists); Science News (How "
                      "octopuses squeeze through tiny openings, step by step); Popular Science (How do octopuses squeeze through tiny holes?)."),
      "tags": ["how does an octopus squeeze through tiny gaps", "octopus for kids", "octopus facts for kids", "octopus cartoon", "octopus has no bones",
               "ocean animals for kids", "under the sea for kids", "sea animals for kids", "animal facts for kids", "learning videos for toddlers",
               "preschool", "Ollie the octopus", "Tula the sea turtle", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
RT = A67.REEF_TOP                                   # (1640, 250): Milo's rock at the reef (starreef, starreef_eve, rainbowreef)
SY = 905                                            # where Ollie sits on the sand
MR = lambda x=RT[0], y=RT[1], s=.5: ("milo", "milo", x, y, s)
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)
T = lambda x, y, s=.46, f=False: ("tula", "turtle", x, y, s, f)
O = lambda x, y=SY, s=.4: ("ollie", "octopus", x, y, s)
DENX, DENY, DS = 560, 935, .7                       # Ollie's den in starreef / starreef_eve
HX, HY = DENX + A.HOLE[0] * DS, DENY + A.HOLE[1] * DS      # its door: (532, 830), r about 38
OUT = 1060                                          # where Ollie sits beside his den, clear of it
WX = 1000                                           # the coral wall in rainbowreef
STX, STY = 1290, 344                                # the door stone on top of the big rock (starrock)

REEF = [MR(), T(300, 600), O(OUT)]
WALL = [MR(), T(420, 640), O(720)]
STONES = [T(420, 600), O(1000)]
ROCK = [T(480, 760), O(860, 900)]
SAND = [T(560, 640), MF(1500, 290), O(800, 925)]
EVE = [MR(), T(1080, 640), O(OUT)]
STAGES = {
    "starreef": REEF, "rainbowreef": WALL, "rocks": STONES, "starrock": ROCK, "sandy_sea": SAND, "starreef_eve": EVE,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
DEN = lambda: prop("dn", A.den, DENX, DENY, DS)
PEEK = lambda hidden=False: prop("ap", A.armpeek, HX + 20, HY + 20, .9, hidden)
GAP = lambda: prop("gw", A.gapwall, WX, SY + 15, 1.0)
STN = lambda x, y, s=.8, pid="ds": prop(pid, A.stone, x, y, s)
BUBB = lambda x, y, s=1.0: prop("bb", A35.bubbles, x, y, s)
BEAK_B = lambda y=560, s=1.0: prop("kb", A.beakboard, 960, y, s)
STEP_B = lambda y=560, s=1.0: prop("pb", A.stepboard, 960, y, s)
SUCK_B = lambda y=560, s=1.0: prop("sb", A35.suckerboard, 960, y, s)
JET_B = lambda y=560, s=1.0: prop("jb", A.jetboard, 960, y, s)
DOOR_B = lambda y=560, s=1.0: prop("db", A.doorboard, 960, y, s)
ARMS_B = lambda y=560, s=1.0: prop("ab", A35.armsboard, 960, y, s)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
TBOB = lambda at, n=5, dy=12: ("to", at, "#{p}tula", {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
GO = lambda at, dx, d, dy=0, what="Ollie creeps along", ease="sine.inOut": ("to", at, "#{p}ollie_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)
SQ = lambda at, sx=1.35, sy=.22, d=.5, what="Ollie squishes flat and thin": ("to", at, "#{p}ollie", {"scaleX": sx, "scaleY": sy, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, what)
POP = lambda at, d=.5, what="Ollie pops back to his round shape": ("to", at, "#{p}ollie", {"scaleX": 1, "scaleY": 1, "svgOrigin": "0 0", "duration": d, "ease": "back.out(2)"}, what)
STONE_GO = lambda at, dx, d, dy=0, pid="ds", what="the stone goes along": ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "sine.inOut"}, what)
PEEKWAVE = lambda at, n=3: ("to", at, "#{p}ap-in", {"rotation": -28, "svgOrigin": "0 0", "duration": .32, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the arm curls and waves")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def SHOW(at, sel, what=""): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def HIDE(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .25}, what)
def HIDE0(sel): return ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def RISE(at, n=3): return ("fromto", at, "#{p}bb", {"y": 30, "opacity": 0}, {"y": -80, "opacity": 1, "duration": 1.6, "repeat": n, "ease": "sine.out"}, "bubbles rise")


def ARMS(at, n=3, deg=9, d=.4, who="ollie"):
    """all eight arms wave, neighbours in turn."""
    return [("to", at, "#{p}%s-a%d" % (who, i), {"rotation": deg if i % 2 else -deg, "svgOrigin": "%d %d" % A35.ARM_ROOT[i], "duration": d, "yoyo": True,
                                                  "repeat": 2 * n - 1, "ease": "sine.inOut", "delay": .05 * i}, "Ollie waves his arms" if i == 0 else "") for i in range(8)]


def REACH(at, i=7, deg=-40, d=.5, what="one arm reaches out"):
    return ("to", at, "#{p}ollie-a%d" % i, {"rotation": deg, "svgOrigin": "%d %d" % A35.ARM_ROOT[i], "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, what)


def WAVE(at, n=3): return ("to", at, "#{p}ollie-a7", {"rotation": -38, "svgOrigin": "%d %d" % A35.ARM_ROOT[7], "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Ollie waves")


# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 550, 1920)                              # the split views: Milo whole at the top (590 cut his crest, stills r2)
OC = lambda place, st=None, w=820, dx=-80, dy=-10: C(place, "ollie", "all", w, dx, dy, stage=st)      # Ollie, his face right of middle, room for words left
OV = lambda place, st=None, h=1000, dx=0, dy=40: V(place, "ollie", "all", h, dx, dy, stage=st)
TC = lambda place, st=None, w=900, dx=80, dy=0: C(place, "tula", "all", w, dx, dy, stage=st)           # Tula, room for words right
TV = lambda place, st=None, h=1150, dx=0, dy=40: V(place, "tula", "all", h, dx, dy, stage=st)
MRC = (RT[0] - 60, 200, 860)                         # Milo on his reef rock, close
MRV = (RT[0] - 20, 190, 900)                         # (280 put the words on his crest in 9:16, p1)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK_Q = [
    {"q": "Inside Ollie's soft body, are there bones, or no bones at all?", "right": "NO BONES", "wrong": ["BONES"],
     "rev": ("beak", "No bones at all! That's why an octopus is so soft and squishy.", "NO BONES!")},
    {"q": "What is the only hard part of an octopus? Its beak, or its arms?", "right": "ITS BEAK", "wrong": ["ITS ARMS"],
     "rev": ("beak", "Its beak! If the beak fits through a gap, the octopus fits too.", "THE BEAK!")},
    {"q": "Octopus suckers can hold on to rocks. What else can they do? Taste, or sing?", "right": "TASTE", "wrong": ["SING"],
     "rev": ("suck", "Taste! An octopus can taste with its suckers.", "TASTE!")},
    {"q": "What did Ollie use to make a door for his home? A stone, or a leaf?", "right": "A STONE", "wrong": ["A LEAF"],
     "rev": ("door", "A round stone! Some octopuses pull a rock into place, like a door.", "A DOOR!")},
    {"q": "How did Ollie zoom home so fast? By squirting water, or by flapping wings?", "right": "SQUIRT WATER", "wrong": ["FLAP WINGS"],
     "rev": ("jet", "He squirted water out of his siphon. Whoosh!", "WHOOSH!")},
    {"q": "How many arms does an octopus have? Eight, or four?", "right": "8", "wrong": ["4"],
     "rev": ("arms", "Eight long arms, all lined with suckers!", "8 ARMS!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: an arm curls out of a tiny hole, then the whole octopus pours out
    S("starreef", (760, 800, 1000), "How does an octopus squeeze through tiny gaps? Look! One arm, then a whole octopus, out of a hole this small!",
      q=True, tag="hook: out of a tiny hole", actors=[O(OUT)], props=[DEN(), PEEK()], cam2=(780, 800, 1100),
      pcam=(760, 760, 1250), pcam2=(800, 760, 1350),
      fx=[PEEKWAVE(0.02, 4), HIDE("w:whole", "#{p}ap", "the arm slips back in"),
          ("fromto", "w:whole", "#{p}ollie_w", {"x": HX, "y": HY + 60}, {"x": OUT, "y": SY, "duration": 1.8, "ease": "sine.out"}, "Ollie pours out of the hole"),
          ("fromto", "w:whole", "#{p}ollie", {"scaleX": .4, "scaleY": .3, "svgOrigin": "0 0"}, {"scaleX": 1, "scaleY": 1, "svgOrigin": "0 0", "duration": 1.8, "ease": "back.out(1.6)"}, ""),
          ("face", 0.02, "ollie", "happy"), *ARMS("w:small!", 2)],
      words=[("w:gaps?", "GAPS?", .3, .3, .8, "sun", (.35, .32), .8), ("w:small!", "SO SMALL!", .76, .3, .7, "pill", (.6, .62), .7)]),
    S("starreef", MRC, "I'm Milo the bluebird! Down on the reef lives my friend Ollie the octopus, and today he has a big job to do.", tag="hook: Milo",
      pcam=MRV, cam2=(RT[0] - 60, 210, 760), pcam2=(RT[0] - 20, 190, 820), hide=["tula", "ollie"],
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Ollie", "milo"), MFLAP("w:job", 5)],
      words=[("w:Milo", "MILO!", .3, .3, .6, "sun", (.5, .32), .7), ("w:job", "BIG JOB!", .3, .62, .6, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the reef: the tiny door, no bones, the beak, the steps, the goal, the gap under the wall
    S("starreef", WIDE, "Good morning, reef! Tula the sea turtle swims down to visit Ollie, at his home in a little hole in a rock.", part=1, trans="iris", tag="morning: Tula visits",
      actors=[MR(), T(-200, 560)], props=[DEN(), PEEK(True)], pcam=(760, 640, 1800), cam2=(900, 600, 1760), pcam2=(760, 660, 1820), hide=["ollie"],
      fx=[SWIM(0.2, 560, 4.0, 60), FLAP(0.2, 11), ("face", 0.02, "tula", "happy"), MFLAP("w:morning,", 5), ("hop", "w:hole", "milo"),
          SHOW("w:Ollie,", "#{p}ap", "an arm peeks out of the hole"), PEEKWAVE("w:Ollie,", 2)],
      words=[("w:morning,", "GOOD MORNING!", .4, .22, .7, "sun", (.5, .3), .7), ("w:Tula", "TULA", .62, .45, .6, "pill", (.6, .45), .6), ("w:hole", "HOME", .2, .62, .7, "pill", (.3, .62), .7)]),
    S("starreef", TC("starreef", [T(360, 620)]), "Ollie! Are you home? Your front door is so tiny, only my nose would fit in there!", who="tula", part=1, tag="Tula: such a tiny door",
      actors=[T(360, 620)], pcam=TV("starreef", [T(360, 620)]), cam2=TC("starreef", [T(360, 620)], 820), pcam2=TV("starreef", [T(360, 620)], 1060), hide=["milo", "ollie"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9), TBOB(0.2, 5), ("face", "w:tiny,", "tula", "wow")],
      words=[("w:tiny,", "SO TINY!", .76, .3, .75, "sun", (.5, .32), .75)]),
    S("starreef", (800, 800, 1100), "Here I come! First one arm, then more arms, then my head. Squish, squeeze, pop!", who="ollie", part=1, tag="Ollie squeezes out",
      actors=[O(OUT)], props=[DEN(), PEEK()], pcam=(820, 760, 1300), cam2=(840, 800, 1000), pcam2=(860, 760, 1220),
      fx=[PEEKWAVE("w:one", 2), HIDE("w:head.", "#{p}ap", "the arm slips out of sight"),
          ("fromto", "w:head.", "#{p}ollie_w", {"x": HX, "y": HY + 60}, {"x": OUT, "y": SY, "duration": 1.6, "ease": "sine.out"}, "Ollie squeezes out"),
          ("fromto", "w:head.", "#{p}ollie", {"scaleX": .4, "scaleY": .3, "svgOrigin": "0 0"}, {"scaleX": 1, "scaleY": 1, "svgOrigin": "0 0", "duration": 1.6, "ease": "back.out(1.6)"}, ""),
          ("face", 0.02, "ollie", "happy"), ("hop", "w:pop!", "ollie")],
      words=[("w:Squish,", "SQUISH!", .3, .3, .75, "sun", (.4, .32), .75), ("w:pop!", "POP!", .78, .3, .8, "pill", (.62, .4), .8)]),
    S("starreef", MRC, "Good morning, Ollie! How do you fit through such a teeny tiny hole?", part=1, tag="Milo: how do you fit?",
      pcam=MRV, cam2=(RT[0] - 60, 210, 760), pcam2=(RT[0] - 20, 190, 820), hide=["tula", "ollie"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Ollie!", 5), ("hop", "w:teeny", "milo")],
      words=[("w:fit", "HOW?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("starreef", OC("starreef", REEF), "Easy! I have no bones at all. I'm soft and squishy, from my head to the tips of my arms!", who="ollie", part=1, tag="Ollie: no bones",
      pcam=OV("starreef", REEF), cam2=OC("starreef", REEF, 720), pcam2=OV("starreef", REEF, 920), hide=["milo", "tula"], props=[DEN()],
      fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:bones", 2), SQ("w:squishy,", 1.18, .8, .35, "Ollie wobbles"), POP("w:head", .4), ("hop", "w:arms!", "ollie")],
      words=[("w:bones", "NO BONES!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("paper", **BOARD, say="An octopus has no bones. Its only hard part is a little beak. If the beak can fit through a gap, the whole octopus can squeeze through too!", part=1, tag="fact: no bones, the beak",
      props=[BEAK_B()],
      fx=[HIDE0("#{p}kb-ring"), ("to", 0.3, "#{p}kb-o", {"x": "+=60", "duration": 3.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the thin octopus slides through the slab"),
          SHOW("w:beak.", "#{p}kb-ring", "the magnifier on the beak"), ("to", "w:gap,", "#{p}kb-ring", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the magnifier pulses"),
          ("to", "w:squeeze", "#{p}kb-o", {"x": "+=80", "duration": 1.2, "ease": "sine.inOut"}, "")],
      words=[("w:bones.", "NO BONES!", .3, .22, .55, "sun", (.3, .26), .45), ("w:beak.", "BEAK", .76, .22, .55, "pill", (.72, .24), .45),
             ("w:squeeze", "SQUEEZE!", .3, .42, .55, "pill", (.3, .45), .45)]),
    S("paper_blue", **BOARD, say="It goes through one arm first. Then more arms follow. Last of all, it pulls its head and body through.", part=1, tag="fact: arm first, then the head",
      props=[STEP_B()],
      fx=[HIDE0("#{p}pb-p1,#{p}pb-p2"), ("to", 0.02, "#{p}pb-p0", {"opacity": 1, "duration": .05}, "panel 1"), SHOW("w:more", "#{p}pb-p1", "panel 2: more arms"), SHOW("w:head", "#{p}pb-p2", "panel 3: all the way through")],
      words=[("w:one", "1 ARM", .2, .78, .5, "sun", (.22, .7), .4), ("w:more", "MORE ARMS", .5, .78, .5, "pill", (.5, .7), .4), ("w:head", "HEAD!", .8, .78, .5, "sun", (.78, .7), .4)]),
    S("starreef", OC("starreef", REEF), "And today, I need a door for my home. A round stone, to close it up at night!", who="ollie", part=1, tag="Ollie: I need a door (the goal)",
      pcam=OV("starreef", REEF), cam2=OC("starreef", REEF, 720), pcam2=OV("starreef", REEF, 920), hide=["milo", "tula"], props=[DEN()],
      fx=[("face", 0.02, "ollie", "happy"), REACH("w:door", 0, 30, .5, "Ollie points at his door"), WAVE("w:stone,", 2), ("hop", "w:night!", "ollie")],
      words=[("w:door", "A DOOR!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("starreef", MRC, "Octopuses really do that! Some pull a rock into place, like a door, when they're tucked in at home.", part=1, tag="Milo: a rock door (fact)",
      pcam=MRV, cam2=(RT[0] - 60, 210, 760), pcam2=(RT[0] - 20, 190, 820), hide=["tula", "ollie"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:really", "milo"), MFLAP("w:door,", 5)],
      words=[("w:rock", "ROCK DOOR!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("starreef", TC("starreef", [T(360, 620)]), "Then off we go, Ollie. We'll look for the roundest, smoothest stone on the whole reef!", who="tula", part=1, tag="Tula: off we go",
      actors=[T(360, 620)], pcam=TV("starreef", [T(360, 620)]), cam2=TC("starreef", [T(360, 620)], 820), pcam2=TV("starreef", [T(360, 620)], 1060), hide=["milo", "ollie"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 11), ("nod", "w:roundest,", "tula")],
      words=[("w:smoothest", "ROUND!", .76, .3, .8, "sun", (.5, .32), .8)]),
    S("rainbowreef", (960, 545, 1920), "So off they go, across the reef. But a tall coral wall stands in the way, with only a teeny gap at the bottom.", part=1, trans="iris", tag="the coral wall",
      actors=[MR(), T(-150, 600), O(300)], props=[GAP()], pcam=(800, 640, 1800), cam2=(900, 620, 1760), pcam2=(800, 660, 1820),
      fx=[SWIM(0.2, 520, 3.6, 40), FLAP(0.2, 9), GO(0.2, 400, 3.6), ("face", 0.02, "tula", "happy"), ("face", "w:wall", "tula", "wow")],
      words=[("w:gap", "TEENY GAP!", .42, .3, .7, "pill", (.32, .36), .7)]),
    S("rainbowreef", TC("rainbowreef", WALL), "Oh! My shell is hard, and much too big for that. I'll swim the long way round, and meet you there.", who="tula", part=1, tag="Tula: my shell won't fit",
      pcam=TV("rainbowreef", WALL), cam2=TC("rainbowreef", WALL, 820), pcam2=TV("rainbowreef", WALL, 1060), hide=["milo", "ollie"], props=[GAP()],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), ("face", "w:I'll", "tula", "happy"), ("nod", "w:meet", "tula")],
      words=[("w:hard,", "TOO BIG!", .76, .3, .75, "pill", (.5, .32), .75)]),
    S("rainbowreef", (1000, 760, 1200), "Watch me, Tula! One arm goes in, then more arms, and now my head. Squeeze! I'm through!", who="ollie", part=1, tag="Ollie squeezes under the wall",
      actors=[O(720)], props=[GAP()], pcam=(1000, 760, 1400), cam2=(1040, 780, 1080), pcam2=(1040, 760, 1320),
      fx=[("face", 0.02, "ollie", "happy"), REACH("w:arm", 7, -60, .6), SQ("w:more", 1.4, .2, .6), GO("w:more", 560, 3.2, 8, "Ollie slides under the wall"),
          POP("w:through!", .5), ("hop", "w:through!", "ollie")],
      words=[("w:Squeeze!", "SQUEEZE!", .3, .3, .8, "sun", (.4, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: the stones: too big, too small, the stone on the steep rock, suckers that hold and taste
    S("rocks", WIDE, "On the other side of the wall lie stones of every size, big and small. And here comes Tula, round the corner, just in time.", part=2, trans="iris", tag="the stones",
      actors=[T(-200, 560), O(1000)], props=[STN(560, 925, 1.8, "s1"), STN(1500, 925, .35, "s2")], pcam=(760, 640, 1800), cam2=(900, 600, 1760), pcam2=(760, 660, 1820),
      fx=[("face", 0.02, "ollie", "happy"), SWIM("w:Tula", 600, 3.0, 40), FLAP("w:Tula", 9), ("face", 0.02, "tula", "happy"), ARMS(0.2, 2)[0]],
      words=[("w:size.", "STONES!", .5, .3, .75, "sun", (.5, .32), .75)]),
    S("rocks", OC("rocks", STONES), "Tula! You made it all the way round. Now, which stone will make the very best door?", who="ollie", part=2, tag="Ollie: which stone?",
      pcam=OV("rocks", STONES), cam2=OC("rocks", STONES, 720), pcam2=OV("rocks", STONES, 920), hide=["tula"],
      fx=[("face", 0.02, "ollie", "happy"), WAVE("w:Tula!", 2), ("lookat", "w:which", "ollie", -10), ("hop", "w:best", "ollie")],
      words=[("w:best", "THE BEST?", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("rocks", OC("rocks", STONES), "This one is much too big. And that one is so tiny, it would fall right in!", who="ollie", part=2, tag="Ollie: too big, too tiny",
      pcam=OV("rocks", STONES), cam2=OC("rocks", STONES, 720), pcam2=OV("rocks", STONES, 920), hide=["tula"], props=[STN(1300, 925, .35, "s2")],
      fx=[("face", 0.02, "ollie", "happy"), REACH("w:big.", 0, 30, .5, "Ollie points left"), REACH("w:tiny,", 7, -40, .5, "Ollie points at the tiny stone"), ("face", "w:fall", "ollie", "wow")],
      words=[("w:big.", "TOO BIG!", .3, .3, .7, "pill", (.4, .32), .7), ("w:tiny,", "TOO TINY!", .3, .45, .7, "sun", (.5, .72), .7)]),
    S("rocks", TC("rocks", STONES), "Look up there, Ollie! A round, smooth stone, right on top of the big rock.", who="tula", part=2, tag="Tula: look up there",
      pcam=TV("rocks", STONES), cam2=TC("rocks", STONES, 820), pcam2=TV("rocks", STONES, 1060), hide=["ollie"],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), ("lookat", "w:up", "tula", -12), ("face", "w:smooth", "tula", "happy")],
      words=[("w:round,", "LOOK!", .76, .3, .8, "sun", (.5, .32), .8)]),
    S("starrock", (980, 640, 1560), "But the big rock is steep, and the water pushes, and pulls. Swoosh!", part=2, trans="iris", tag="the steep rock",
      actors=ROCK, props=[STN(STX, STY), BUBB(700, 700)], pcam=(820, 640, 1700), cam2=(1040, 620, 1380), pcam2=(820, 620, 1560),
      fx=[("face", 0.02, "ollie", "wow"), RISE(0.2, 2), ("to", "w:pushes,", "#{p}ollie_w", {"x": "+=24", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the water rocks Ollie"),
          ("to", "w:pushes,", "#{p}tula_w", {"x": "+=30", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:steep,", "SO STEEP!", .3, .3, .75, "pill", (.4, .32), .75), ("w:Swoosh!", "SWOOSH!", .3, .45, .7, "sun", (.4, .45), .7)]),
    S("starrock", OC("starrock", ROCK), "No problem! My arms are covered in suckers. Watch them hold on!", who="ollie", part=2, tag="Ollie: my suckers hold on",
      pcam=OV("starrock", ROCK), cam2=OC("starrock", ROCK, 720), pcam2=OV("starrock", ROCK, 920), hide=["tula"],
      fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:suckers.", 2), ("hop", "w:hold", "ollie")],
      words=[("w:suckers.", "SUCKERS!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("starrock", (1120, 620, 1300), "Ollie climbs the steep rock, one arm after another. His suckers grip tight, and he does not slip.", part=2, tag="Ollie climbs",
      actors=ROCK, props=[STN(STX, STY)], pcam=(1120, 640, 1500), cam2=(1160, 560, 1120), pcam2=(1160, 600, 1380), hide=["tula"],
      fx=[("face", 0.02, "ollie", "happy"), GO(0.2, 300, 6.4, -470, "Ollie climbs up the rock"), *ARMS(0.2, 7, 12, .45), ("hop", "w:slip.", "ollie")],
      words=[("w:grip", "GRIP!", .3, .3, .8, "sun", (.4, .62), .8)]),
    S("starrock", TC("starrock", ROCK, 900, 80, -60), "Hold on tight, Ollie! You're almost at the very top!", who="tula", part=2, tag="Tula: almost at the top",
      pcam=TV("starrock", ROCK), cam2=TC("starrock", ROCK, 820, 80, -60), pcam2=TV("starrock", ROCK, 1060), hide=["ollie"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 7), ("lookat", "w:top!", "tula", -14), TBOB("w:almost", 3)],
      words=[("w:tight,", "HOLD ON!", .76, .3, .75, "sun", (.5, .32), .75)]),
    S("paper_pink", **BOARD, say="An octopus has eight long arms, lined with suckers. Suckers hold on to rocks and coral, and an octopus can even taste with them!", part=2, tag="fact: suckers hold and taste",
      props=[SUCK_B()],
      fx=[HIDE0("#{p}sb-ring"), SHOW("w:suckers.", "#{p}sb-ring", "the magnifier on the suckers"),
          ("to", "w:taste", "#{p}sb-ring", {"x": "+=160", "y": "-=60", "duration": 1.4, "ease": "sine.inOut"}, "the magnifier moves along the suckers")],
      words=[("w:eight", "8 ARMS", .3, .22, .55, "sun", (.3, .26), .45), ("w:taste", "TASTE!", .76, .22, .55, "pill", (.72, .26), .45)]),
    S("starrock", TC("starrock", ROCK), "You can taste with your arms? Ollie, what does the stone taste like?", who="tula", part=2, tag="Tula: what does it taste like?",
      pcam=TV("starrock", ROCK), cam2=TC("starrock", ROCK, 820), pcam2=TV("starrock", ROCK, 1060), hide=["ollie"],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), ("lookat", "w:stone", "tula", -10), ("face", "w:like?", "tula", "happy")],
      words=[("w:taste", "TASTE?", .76, .3, .8, "sun", (.5, .32), .8)]),
    S("starrock", (1240, 330, 820), "Mmm! Salty, and smooth. This stone tastes just like a door!", who="ollie", part=2, tag="Ollie tastes the stone",
      actors=[O(STX - 150, STY + 30, .4)], props=[STN(STX, STY)], pcam=(1240, 330, 1000), cam2=(1250, 330, 720), pcam2=(1250, 330, 920),
      fx=[("face", 0.02, "ollie", "happy"), REACH("w:Mmm!", 7, -30, .6, "Ollie touches the stone"), ("hop", "w:door!", "ollie")],
      words=[("w:Salty,", "SALTY!", .78, .25, .75, "sun", (.7, .32), .75)]),
    S("starrock", (1240, 330, 820), "And it's just the right size for my door. Not too big, and not too tiny!", who="ollie", part=2, tag="Ollie: just the right size",
      actors=[O(STX - 150, STY + 30, .4)], props=[STN(STX, STY)], pcam=(1240, 330, 1000), cam2=(1230, 330, 900), pcam2=(1240, 330, 1080),
      fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:size", 2), ("hop", "w:tiny!", "ollie")],
      words=[("w:right", "JUST RIGHT!", .78, .25, .7, "sun", (.7, .3), .7)]),
    S("starrock", (1000, 640, 1500), "Ollie wraps two arms round the stone. Then, holding on tight with the others, he creeps all the way down.", part=2, tag="Ollie carries the stone down",
      actors=[O(STX - 150, STY + 30, .4), T(480, 760)], props=[STN(STX, STY)], pcam=(850, 640, 1600), cam2=(1000, 660, 1400), pcam2=(850, 660, 1560),
      fx=[("face", 0.02, "ollie", "happy"), STONE_GO(0.2, -110, 1.0, 40, what="the stone comes into Ollie's arms"),
          GO("w:Then,", -340, 3.4, 520, "Ollie creeps down"), STONE_GO("w:Then,", -340, 3.4, 520, what=""), FLAP(0.2, 13)],
      words=[("w:down.", "DOWN!", .3, .3, .75, "sun", (.4, .32), .75)]),
    S("starrock", TC("starrock", ROCK), "You did it, Ollie! Two arms to carry, and six more to walk. Now let's take it home!", who="tula", part=2, tag="Tula: you did it",
      pcam=TV("starrock", ROCK), cam2=TC("starrock", ROCK, 820), pcam2=TV("starrock", ROCK, 1060), hide=["ollie"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9), TBOB(0.2, 5), ("nod", "w:home!", "tula")],
      words=[("w:did", "YOU DID IT!", .76, .3, .75, "sun", (.5, .32), .75)]),
    # ---------------------------------------------------------------- PART 3: the sand: too far: crawling, the siphon, home at starlight, the door
    S("sandy_sea", WIDE, "Ollie crawls along the sandy sea floor on his arms. Creep, creep, creep. But home is far away, and the sun is going down.", part=3, trans="iris", tag="the long way home",
      actors=SAND, props=[STN(990, 925, .8)], pcam=(860, 640, 1800), cam2=(900, 600, 1760), pcam2=(860, 660, 1820),
      fx=[("face", 0.02, "ollie", "happy"), GO(0.2, 260, 8.0, 0, "Ollie crawls along slowly", "none"), STONE_GO(0.2, 260, 8.0), *ARMS(0.2, 8, 10, .5), FLAP(0.2, 15),
          SWIM(0.2, 240, 8.0), ("face", "w:far", "ollie", "wow")],
      words=[("w:Creep,", "CREEP!", .4, .3, .7, "pill", (.3, .3), .7), ("w:far", "SO FAR!", .66, .3, .75, "sun", (.7, .36), .75)]),
    S("sandy_sea", OC("sandy_sea", SAND), "Crawling with a stone is slow, slow work. My arms are getting sleepy!", who="ollie", part=3, tag="Ollie: slow work",
      pcam=OV("sandy_sea", SAND), cam2=OC("sandy_sea", SAND, 720), pcam2=OV("sandy_sea", SAND, 920), hide=["tula", "milo"], props=[STN(990, 925, .8)],
      fx=[("face", 0.02, "ollie", "sleepy"), ("to", 0.2, "#{p}ollie", {"scaleY": .94, "svgOrigin": "0 0", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Ollie sags a little"),
          ("face", "w:sleepy!", "ollie", "happy")],
      words=[("w:slow,", "SLOW!", .3, .3, .8, "pill", (.4, .32), .8)]),
    S("sandy_sea", TC("sandy_sea", SAND), "The stars will be out before we get there! Is there a faster way to go, Ollie?", who="tula", part=3, tag="Tula: a faster way?",
      pcam=TV("sandy_sea", SAND), cam2=TC("sandy_sea", SAND, 820), pcam2=TV("sandy_sea", SAND, 1060), hide=["ollie", "milo"],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 9), ("face", "w:faster", "tula", "happy")],
      words=[("w:faster", "FASTER?", .76, .3, .8, "sun", (.5, .32), .8)]),
    S("sandy_sea", OC("sandy_sea", SAND), "There is! Hold on tight, little stone. Now watch me zoom!", who="ollie", part=3, tag="Ollie: watch me zoom",
      pcam=OV("sandy_sea", SAND), cam2=OC("sandy_sea", SAND, 720), pcam2=OV("sandy_sea", SAND, 920), hide=["tula", "milo"], props=[STN(990, 925, .8)],
      fx=[("face", 0.02, "ollie", "happy"), ("hop", "w:is!", "ollie"), SQ("w:zoom!", 1.15, .85, .4, "Ollie gets ready")],
      words=[("w:zoom!", "ZOOM!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("sandy_sea", WIDE, "Ollie squirts water out of a little tube on his body, and whoosh! He shoots forward, fast as a fish.", part=3, tag="Ollie zooms",
      actors=[T(300, 600), MF(1500, 290), O(500, 925)], props=[STN(690, 925, .8), BUBB(380, 860, 1.3)], pcam=(1050, 640, 1800), cam2=(1000, 600, 1760), pcam2=(1050, 660, 1820),
      fx=[("face", 0.02, "ollie", "happy"), ("to", "w:whoosh!", "#{p}ollie", {"rotation": 18, "svgOrigin": "0 -230", "duration": .4}, "Ollie leans forward"), *ARMS("w:whoosh!", 3, 14, .3),
          GO("w:whoosh!", 850, 2.4, -180, "Ollie shoots forward", "power2.out"), STONE_GO("w:whoosh!", 850, 2.4, -180), RISE("w:squirts", 3),
          ("to", "w:whoosh!", "#{p}bb_w", {"x": "+=750", "y": "-=180", "duration": 2.4, "ease": "power2.out"}, "bubbles follow"),
          SWIM("w:whoosh!", 700, 3.0, -40), FLAP("w:whoosh!", 9, .3)],
      words=[("w:whoosh!", "WHOOSH!", .5, .3, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="When an octopus needs to go fast, it shoots water out of a tube called a siphon, and off it zips!", part=3, tag="fact: the siphon",
      props=[JET_B()],
      fx=[("fromto", 0.3, "#{p}jb-jet", {"opacity": .3, "x": 0}, {"opacity": 1, "x": -40, "duration": .6, "yoyo": True, "repeat": 5}, "the water squirts out"),
          ("to", "w:zips!", "#{p}jb-o", {"x": "+=60", "duration": .6, "yoyo": True, "repeat": 1}, "Ollie zips")],
      words=[("w:siphon,", "SIPHON", .3, .22, .55, "sun", (.3, .26), .45), ("w:zips!", "ZIP!", .76, .22, .55, "pill", (.72, .26), .45)]),
    S("sandy_sea", OC("sandy_sea", [O(1500, 700)]), "Water goes out this way, and I zoom off that way. Isn't that fun, Tula?", who="ollie", part=3, tag="Ollie: water out, zoom",
      actors=[O(1500, 700)], props=[BUBB(1300, 760, 1.2)], pcam=OV("sandy_sea", [O(1500, 700)]), cam2=OC("sandy_sea", [O(1500, 700)], 720), pcam2=OV("sandy_sea", [O(1500, 700)], 920),
      fx=[("face", 0.02, "ollie", "happy"), RISE("w:Water", 2), REACH("w:way,", 0, 40, .4, "Ollie points back"), REACH("w:zoom", 7, -40, .4, "Ollie points ahead"), ("hop", "w:fun,", "ollie")],
      words=[("w:zoom", "ZOOM!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("sandy_sea", (1400, 300, 900), "Wait for me, Ollie! Even with my wings, I can hardly keep up!", part=3, tag="Milo: wait for me",
      actors=[MF(1300, 290)], pcam=(1400, 320, 1000), cam2=(1500, 300, 800), pcam2=(1480, 320, 920),
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.1, "milo", 1600, 290, 3.0), MFLAP(0.1, 13), ("hop", "w:keep", "milo")],
      words=[("w:Wait", "WAIT!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("starreef_eve", WIDE, "Just as the first stars come out, they're home again, at the little hole in the rock.", part=3, trans="iris", tag="home at starlight",
      actors=[MR(), T(1500, 620), O(1600, 905)], props=[DEN(), STN(1790, 925, .8)], pcam=(760, 640, 1800), cam2=(860, 600, 1760), pcam2=(760, 660, 1820),
      fx=[GO(0.2, -540, 3.6, 0, "Ollie comes home"), STONE_GO(0.2, -540, 3.6), SWIM(0.2, -420, 3.6), FLAP(0.2, 11), ("face", 0.02, "ollie", "happy"), ("face", 0.02, "tula", "happy")],
      words=[("w:home", "HOME!", .66, .3, .8, "sun", (.6, .32), .8)]),
    S("starreef_eve", OC("starreef_eve", EVE), "Home, sweet home! And not one bit late for bed.", who="ollie", part=3, tag="Ollie: home sweet home",
      pcam=OV("starreef_eve", EVE), cam2=OC("starreef_eve", EVE, 720), pcam2=OV("starreef_eve", EVE, 920), hide=["tula", "milo"], props=[DEN(), STN(OUT + 220, 925, .8)],
      fx=[("face", 0.02, "ollie", "happy"), *ARMS("w:Home,", 2), ("face", "w:bed.", "ollie", "sleepy")],
      words=[("w:Home,", "HOME!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("starreef_eve", (780, 800, 1100), "Then Ollie squeezes back into his home, the very same way he came out this morning.", part=3, tag="Ollie squeezes back in (callback)",
      actors=[O(OUT)], props=[DEN(), STN(OUT + 220, 925, .8)], pcam=(780, 760, 1300), cam2=(740, 800, 1000), pcam2=(760, 760, 1220),
      fx=[("face", 0.02, "ollie", "happy"), REACH("w:squeezes", 0, 40, .6, "an arm reaches for the door"),
          ("to", "w:back", "#{p}ollie_w", {"x": HX, "y": HY + 60, "duration": 1.8, "ease": "sine.in"}, "Ollie slips in"),
          ("to", "w:back", "#{p}ollie", {"scaleX": .4, "scaleY": .3, "svgOrigin": "0 0", "duration": 1.8, "ease": "sine.in"}, ""), HIDE("w:same", "#{p}ollie_w", "")],
      words=[("w:back", "SQUEEZE!", .3, .3, .75, "sun", (.4, .32), .75)]),
    S("starreef_eve", (700, 800, 900), "Then out pops one arm, and pulls the round stone into the doorway. Clunk! A door, just right.", part=3, tag="the stone door",
      actors=[O(OUT)], props=[DEN(), STN(OUT + 220, 925, .8), PEEK()], pcam=(700, 760, 1100), cam2=(640, 800, 800), pcam2=(660, 760, 1020), hide=["ollie"],
      fx=[PEEKWAVE("w:arm,", 2), ("to", "w:pulls", "#{p}ds_w", {"x": HX, "y": HY + 42, "duration": 1.4, "ease": "power2.inOut"}, "the stone rolls into the doorway"),
          ("to", "w:pulls", "#{p}ds-in", {"rotation": -360, "svgOrigin": "0 -52", "duration": 1.4, "ease": "power2.inOut"}, ""), HIDE("w:Clunk!", "#{p}ap", "")],
      words=[("w:Clunk!", "CLUNK!", .76, .3, .8, "sun", (.6, .32), .8), ("w:door,", "A DOOR!", .76, .45, .7, "pill", (.6, .5), .7)]),
    S("starreef_eve", MRC, "What a clever octopus! A squeezy body to get in, and a stone to close the door.", part=3, tag="Milo: what a clever octopus",
      pcam=MRV, cam2=(RT[0] - 60, 210, 760), pcam2=(RT[0] - 20, 190, 820), hide=["tula", "ollie"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:clever", 5), ("hop", "w:door.", "milo")],
      words=[("w:clever", "CLEVER!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("starreef_eve", TC("starreef_eve", [T(1000, 640)]), "Goodnight, Ollie! What a squeezy, creepy, zoomy day it was.", who="tula", part=3, tag="Tula: goodnight",
      actors=[T(1000, 640)], pcam=TV("starreef_eve", [T(1000, 640)]), cam2=TC("starreef_eve", [T(1000, 640)], 820), pcam2=TV("starreef_eve", [T(1000, 640)], 1060), hide=["milo", "ollie"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 7), ("face", "w:day", "tula", "sleepy")],
      words=[("w:Goodnight,", "GOODNIGHT!", .76, .3, .75, "sun", (.5, .32), .75)]),
    S("starreef_eve", (640, 790, 860), "Goodnight, Tula! Goodnight, Milo! See you in the morning, at my brand new door.", who="ollie", part=3, tag="Ollie's arm waves goodnight",
      actors=[O(OUT)], props=[DEN(), STN(HX, HY + 42, .8), PEEK()], pcam=(640, 760, 1060), cam2=(620, 800, 760), pcam2=(640, 760, 980), hide=["ollie"],
      fx=[PEEKWAVE(0.1, 7)],
      words=[("w:morning,", "SEE YOU!", .3, .3, .75, "sun", (.45, .32), .75)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK_Q by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Ollie's day under the sea?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:sea?", "milo", 2)])]
QB = {"beak": ("paper", lambda: BEAK_B(690, .74), [("to", 0.3, "#{p}kb-o", {"x": "+=60", "duration": 2.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the thin octopus slides")]),
      "suck": ("paper_pink", lambda: SUCK_B(690, .74), [("to", 0.3, "#{p}sb-ring", {"x": "+=120", "y": "-=40", "duration": 1.6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the magnifier moves")]),
      "door": ("paper_blue", lambda: DOOR_B(690, .74), [("fromto", 0.3, "#{p}db-st", {"x": "+=0"}, {"rotation": 8, "svgOrigin": "0 -50", "duration": .5, "yoyo": True, "repeat": 3}, "the stone door wobbles")]),
      "jet": ("paper", lambda: JET_B(690, .74), [("fromto", 0.3, "#{p}jb-jet", {"opacity": .3}, {"opacity": 1, "duration": .5, "yoyo": True, "repeat": 5}, "the water squirts")]),
      "arms": ("paper_blue", lambda: ARMS_B(690, .74), [("to", 0.3, "#{p}abo-a%d" % i, {"y": -14, "duration": .3, "yoyo": True, "repeat": 3, "delay": .06 * i}, "the arms wiggle" if i == 0 else "") for i in range(8)])}
_bank = {b["q"]: b for b in BANK_Q}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK_Q), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 600, 1300), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 600, 1700), cam2=(960, 600, 1380), pcam2=(960, 600, 1780),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("starreef", (900, 600, 1800), "Thank you, Ollie and Tula, for a squeezy day on the reef! Sweet dreams, little octopus!", tag="goodbye Ollie and Tula",
      actors=[MR(), T(380, 600), O(OUT)], props=[DEN()], pcam=(860, 640, 1800), cam2=(900, 600, 1640),
      fx=[("face", 0.02, "ollie", "happy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), *ARMS("w:Ollie", 2), FLAP("w:Tula,", 7), ("hop", "w:octopus!", "milo")],
      words=[("w:Thank", "THANK YOU!", .3, .25, .8, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep57_short1", "title": "How Can an Octopus Squeeze So Small?", "band": ("SQUEEZE", "SO SMALL?"), "thumb_text": "NO BONES!", "part": 1,
     "extra_first": [S("starreef", (760, 800, 1000), "How can a whole octopus fit through a hole this small?", part=1, q=True, tag="hook: through a tiny hole?",
                       actors=[O(OUT)], props=[DEN(), PEEK()], pcam=(760, 760, 1250), cam2=(780, 800, 900), pcam2=(780, 760, 1150), hide=["ollie"],
                       fx=[PEEKWAVE(0.02, 6)],
                       words=[("w:small?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep57_short2", "title": "How Does an Octopus Climb a Steep Rock?", "band": ("CLIMB A STEEP", "ROCK?"), "thumb_text": "SUCKERS!", "part": 2,
     "extra_first": [S("starrock", (1120, 620, 1300), "How can an octopus hold on to a steep rock, and never slip?", part=2, q=True, tag="hook: hold on to a rock?",
                       actors=[O(1000, 700, .4)], props=[STN(STX, STY)], pcam=(1120, 640, 1500), cam2=(1100, 640, 1100), pcam2=(1100, 640, 1380),
                       fx=[("face", 0.02, "ollie", "happy"), GO(0.2, 60, 4.0, -120, "Ollie climbs"), *ARMS(0.2, 4, 12, .45)],
                       words=[("w:slip?", "?", .3, .3, 1.4, "sun", (.75, .55), 1.5)])]},
    {"id": "zc_ep57_short3", "title": "How Does an Octopus Zoom So Fast?", "band": ("ZOOM SO", "FAST?"), "thumb_text": "WHOOSH!", "part": 3,
     "extra_first": [S("sandy_sea", (900, 760, 1100), "How can a little octopus zoom along, faster than it can crawl?", part=3, q=True, tag="hook: zoom along?",
                       actors=[O(700, 925)], props=[BUBB(560, 860, 1.2)], pcam=(900, 760, 1300), cam2=(960, 740, 960), pcam2=(940, 760, 1220),
                       fx=[("face", 0.02, "ollie", "happy"), ("to", 0.1, "#{p}ollie", {"rotation": 18, "svgOrigin": "0 -230", "duration": .4}, "Ollie leans forward"), *ARMS(0.3, 3, 14, .3),
                           GO(0.3, 420, 3.0, -160, "Ollie zooms", "power2.out"), RISE(0.3, 3)],
                       words=[("w:crawl?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep57": {"place": "starreef", "cam": (700, 800, 760), "actors": [], "props": [(A.den, DENX, DENY, DS), (A.armpeek, HX + 20, HY + 20, 1.2)],
                "words": [("SQUISH!", 1440, 640, 170, "sun", -5)]},
    "zc_ep57_short1": {"place": "starreef", "cam": (1060, 760, 700), "actors": [("octopus", OUT, SY, .4, False, "")], "props": [],
                       "words": [("NO BONES!", 540, 1640, 140, "sun")]},
    "zc_ep57_short2": {"place": "paper_pink", "cam": (960, 560, 1400), "actors": [], "props": [(A35.suckerboard, 960, 520, .7)],
                       "words": [("SUCKERS!", 540, 1640, 150, "sun")]},
    "zc_ep57_short3": {"place": "paper", "cam": (960, 560, 1400), "actors": [], "props": [(A.jetboard, 960, 520, .7)],
                       "words": [("WHOOSH!", 540, 1640, 160, "sun")]},
}
