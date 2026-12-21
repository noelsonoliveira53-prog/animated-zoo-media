"""zc_ep58: "Why Do Rhinos Have Horns?" - a cartoon fact lesson (2D, Savanna week: Tumble the baby elephant, Juno the baby rhino and her mama),
told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside
it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact
lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day with a rhino family. Cold open on the promise: Milo perched on the tip of a great big horn. The main intro. Part 1 (morning:
what IS it?): Tumble drinks at the water hole and sees something pointy sliding along above the tall grass; out comes Mama Rhino with her calf
Juno; two horns; a baby rhino is born with none (board); Tumble touches the horn, hard like his toenails: keratin (board); it keeps growing;
but what is it FOR? "Walk with us, and you'll see." Part 2 (midday: too hot, too itchy): tender skin, sun and bugs; the mud pool; Mama tests
the mud with her horn first; the roll; the mud coat (board); rest in the shade. Part 3 (afternoon: hungry): dry grass, so Mama digs up roots
with her horn; leaves too high even for Tumble's trunk, so her horn brings the branch down; Juno skips after a butterfly and Mama steers her
back with the side of her horn; the three jobs (board); Juno's own tiny horn digs up one tiny root; a trunk and a horn (callback). Quiz,
goodbye, like and subscribe, the intro.
Nobody is hurt, lost, scared or trapped: the bugs tickle, the grass is only dry, Juno is always in sight of her mama.

FACTS, read at the source on Dec 21 2026, about 2:15-2:30 AM ET (pages found by a web search, read by the session's page reader, which quoted
these verbatim; some pages were stored copies a few days old):
 [IFAW] International Fund for Animal Welfare, rhino FAQ (ifaw.org/international/journal/rhino-faq): "Rhino horns are made of keratin, a fibrous
        protein found in hair, fingernails"; "Like fingernails, horns grow continuously throughout a rhino's life"; "White, black, and Sumatran
        rhinos have two horns-a small horn in the back and a much larger one in the front."; "Rhinos can also use their horns to dig for food and
        unearth small plants with edible roots."; "The white rhino will do this when conditions are dry and there isn't enough grass to eat.";
        "Rhinos in Africa, for example, create and maintain water holes by rolling in the mud".
 [RR]   Ranger Rick, Get Ready for Rhinos: "Like your hair and fingernails, a rhino's horn is made of keratin"; "It grows throughout a rhino's
        life."; wallowing: "It cools them down, protects their skin from sunburn, and keeps biting insects away."; "take a rest during the hottest
        part of the day"; "The calf stays with its mother for about three years".
 [SDZ]  San Diego Zoo, Rhinoceros (zoo.sandiegozoo.org and animals.sandiegozoo.org): "Rhinos may look tough, but their skin is actually quite
        sensitive. They can sunburn, and biting insects "bug" them."; "it puts a layer between their skin and the sun, and insects."; "They use
        their horns to dig up roots and break branches for access to food."; "A mother guards her calf carefully".
 [DSWF] David Shepherd Wildlife Foundation, Rhino Factsheet: "Rhinos are not born with a horn, they start to show when they are 1-2 months old";
        "Rhinos use their horns to: defend themselves and their calves", "dig for water or help them to get tree branches for feeding", "help
        guide their calves"; "they are made of a protein called keratin."
 [INDY] Indianapolis Zoo, Rhinoceros: "they are hornless for the first 6 weeks."
 [SCI]  Sciencing, What Do Rhinos Use Their Horns For?: "Female rhinoceroses use their horns to steer their young and guide them"; "use their
        horns and front feet to test the thickness of a mud hole before entering to cool down."; "the rhinoceros digs in dry riverbeds to find an
        underground supply."
 [NG]   National Geographic, White rhinoceros: "White rhinos have two horns, the foremost more prominent than the other."; "Females use their horns
        to protect their young"; "White rhinos take cover by lying in the shade."
 Said as: Mama has two horns, the front one bigger [IFAW, NG]; a baby rhino is born with no horn, it starts to show after a month or two [DSWF,
 INDY]; the horn is keratin, the same stuff as hair and fingernails [IFAW, RR, DSWF]; it keeps growing all her life [IFAW, RR]; rhino skin is
 tender, the sun can burn it and bugs bite it [SDZ]; a rhino tests the mud with her horn [SCI]; mud keeps off the sun and the bugs and cools
 [RR, SDZ]; rest in the hottest part of the day, in the shade [RR, NG]; digging up roots when the
 grass is dry [IFAW, SDZ]; digging for water in dry riverbeds [SCI, DSWF]; breaking branches [SDZ, DSWF]; steering a calf with the horn [SCI,
 DSWF]; keeping a calf safe [NG, DSWF].
 Not facts, said as what happens in THIS story: Tumble's guesses, his toenails, the chocolate joke, the butterfly, Juno's tiny root.
 Not used: rolling makes water holes, fighting, predators, horn sizes and growth numbers, a broken horn growing back, poaching, oxpeckers, eyesight and ears (zc_ep12).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep08 as A08        # butterfly
import art_zc_ep12 as A12        # the rhino, grass_tall
import art_zc_ep47 as A47        # "savdusk"
import art_zc_ep58 as A          # Juno, the muddy rhinos, the horn, mound, roots, branch, bugs, boards, the tall-sky places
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


EP = {"id": "zc_ep58", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66},
               "juno": {"voice": "af_sky", "speed": .9, "pitch": 6, "formant": 1.25, "gain": .95},
               "mama": {"voice": "af_sarah", "speed": .82, "pitch": 1, "formant": 1.0, "gain": .9}},
      "title": "Why Do Rhinos Have Horns?", "thumb_text": "POINTY!", "series": "Animal Facts with Milo",
      "description": ("Why do rhinos have horns? Tumble the baby elephant sees something big and pointy sliding along above the tall grass... it's a mama "
                      "rhino, with her little calf Juno! Spend one day on the savanna with the rhino family, Tumble and Milo the bluebird, and see "
                      "what that big horn can do: a gentle animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that a baby rhino is born with no horn at all; that a rhino's horn is made of keratin, the same stuff as our hair and "
                      "fingernails, and keeps growing all its life; that rhino skin is tender, so rhinos roll in mud to keep off the hot sun and the "
                      "bugs; and that a horn can dig up roots, bring down leafy branches, and guide a little calf.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nInternational Fund for Animal Welfare (Rhino FAQ); Ranger Rick (Get Ready for Rhinos); San Diego Zoo "
                      "(Rhinoceros); National Geographic (White rhinoceros); David Shepherd Wildlife Foundation (Rhino Factsheet); Indianapolis Zoo "
                      "(Rhinoceros); Sciencing (What Do Rhinos Use Their Horns For?)."),
      "tags": ["why do rhinos have horns", "rhino for kids", "rhino facts for kids", "rhino horn", "baby rhino", "rhino cartoon", "savanna animals for kids",
               "african animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Tumble the baby elephant",
               "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors (every animal stands on G; f = faces left)
G = 930
TU = lambda x, f=False, y=G, s=.5, k="tumble": ("tumble", k, x, y, s, f)
JU = lambda x, f=True, y=G, s=.42, k="rhino_calf": ("juno", k, x, y, s, f)
MA = lambda x, f=True, y=G, s=.85, k="rhino": ("mama", k, x, y, s, f)
MI = lambda x, y, s=.42: ("milo", "milo", x, y, s, False, True)
MEET = [TU(290), JU(850), MA(1450), MI(800, 400)]                                       # face to face: Tumble left, Juno and Mama right
WALK = [TU(290), JU(850, False), MA(1330, False), MI(640, 420)]                         # all walking to the right, Mama first
MUDK = dict(tk="tumble_mud", jk="rhino_calf_mud", mk="rhino_mud")
MMEET = [TU(290, k="tumble_mud"), JU(850, k="rhino_calf_mud"), MA(1450, k="rhino_mud"), MI(800, 400)]
STAGES = {
    "rh_sav": MEET, "rh_hole": [TU(520, True), MI(1160, 430)], "rh_bush": WALK, "rh_mud": MEET, "rh_acacia": MMEET, "savdusk": MMEET,
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras: a close view of one animal, room for words above its back
WIDE = (960, 560, 1920); WIDE2 = (960, 590, 1800)


def ONE(st, who, w, dx=90, up=325, zoom=.93, hp=None):
    """16:9: the animal's front half and head, slowly closer; 9:16: the whole animal, feet above the caption."""
    a = next(x for x in st if x[0] == who); x, y, s = a[2:5]; d = -1 if (len(a) > 5 and a[5]) else 1
    c = (round(x + d * dx * s), round(y - up * s), w); c2 = (c[0], c[1], round(w * zoom))
    pv = WV("rh_sav", [who], stage=st, pad=.06, hmin=hp or 0)
    return dict(cam=c, cam2=c2, pcam=W(pv, 1.05), pcam2=pv, actors=st, hide=[b[0] for b in st if b[0] != who])


def T1(st=MEET, w=800, **k):      # in 9:16 the view leaves room in front of him for a lifted trunk
    d = ONE(st, "tumble", w, dx=150, **k); a = st[0]; x, y = a[2] + 110, a[3] - 312
    return dict(d, pcam=(x, y, 1240), pcam2=(x, y, 1180))
J1 = lambda st=MEET, w=660, **k: ONE(st, "juno", w, **k)
M1 = lambda st=MEET, w=1130, **k: ONE(st, "mama", w, up=350, **k)


def BIRD(st, w=620):
    a = next(x for x in st if x[0] == "milo"); x, y, s = a[2:5]
    return dict(cam=(x, y - 100, w), cam2=(x, y - 100, round(w * .94)), pcam=(x, y - 100, 860), pcam2=(x, y - 100, 800), actors=st, hide=[b[0] for b in st if b[0] != "milo"])


ROOTCAM = dict(J1([JU(850, False, k="rhino_calf_mud")], w=720), pcam=(936, 690, 940), pcam2=(936, 690, 900))      # Juno and the roots in front of her, whole in 9:16
MUNCHCAM = dict(T1(MMEET), pcam=(440, 622, 1210), pcam2=(440, 622, 1150))
PW = lambda st, whos, **k: WV("rh_sav", whos, stage=st, pad=.03, **k)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))
KER_B = lambda y=560, s=1.0: prop("kb", A.keratinboard, 960, y, s * 1.1, p=(960, y, s))
GROW_B = lambda y=615, s=1.0: prop("gb", A.growboard, 960, y, s * 1.3, p=(960, y, 1.0))
MUD_B = lambda y=560, s=1.0: prop("mb", A.mudboard, 960, y, s * 1.15, p=(960, y, s))
JOBS_B = lambda y=615, s=1.0: prop("jb", A.jobsboard, 960, y, s * 1.3, p=(960, y, 1.0))

# ------------------------------------------------------------------ moves
NK = "180 -380"
NECK = lambda at, who, deg, d=.5, y=0, what="": ("to", at, "#{p}%s-neck" % who, {"rotation": deg, "y": y, "svgOrigin": NK, "duration": d, "ease": "sine.inOut"}, what)
def BOB(at, who, a, b, n=3, d=.3, y=0, what=""): return ("fromto", at, "#{p}%s-neck" % who, {"rotation": a, "y": y, "svgOrigin": NK}, {"rotation": b, "y": y, "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def EFLAP(at, n=5): return ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": "250 -590", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps an ear")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def SHOW(at, sel, what="", d=.3): return ("to", at, sel, {"opacity": 1, "duration": d}, what)
def HIDE(at, sel, what="", d=.25): return ("to", at, sel, {"opacity": 0, "duration": d}, what)
def HIDE0(sel): return ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def PULSE(at, sel, k=1.1, n=2, what="it pulses"): return ("to", at, sel, {"scale": k, "transformOrigin": "50% 50%", "duration": .24, "yoyo": True, "repeat": 2 * n - 1}, what)
def MOVE(at, pid, dx, d, dy=0, what="", ease="sine.inOut"): return ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)
def BUZZ(at, n=9): return [("to", at, "#{p}bg-b%d" % i, {"x": (34, -30, 26)[i], "y": (-22, 26, -30)[i], "duration": (.34, .28, .38)[i], "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the bugs buzz about" if i == 0 else "") for i in range(3)]
def FLIT(at, n=9): return ("to", at, "#{p}bf-wings", {"scaleX": .35, "transformOrigin": "50% 50%", "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the butterfly flutters")
def CRUMBS(at): return [("fromto", at, "#{p}cr-c%d" % i, {"x": 0, "y": 60, "opacity": 0}, {"x": (-70, -30, 10, 40, 80)[i], "y": (-60, -120, -150, -110, -50)[i], "opacity": 1, "duration": .45, "yoyo": True, "repeat": 5, "ease": "sine.out"}, "clods of earth fly up" if i == 0 else "") for i in range(5)]
BUGS = lambda x, y, s=.8: prop("bg", A.bugs, x, y, s)
GRASS = lambda x=1360, w=1300, h=340: prop("gr", lambda p: A12.grass_tall(p, w, h, 4), x, 960)
MFRONT = lambda y=985: prop("mf", A.mudfront, 960, y)
HEAT = lambda x, y, s=.9: prop("ht", art3.heat, x, y, s)
RISE = lambda at, n=3: ("fromto", at, "#{p}ht", {"y": 20, "opacity": .2}, {"y": -40, "opacity": 1, "duration": .9, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "heat rises")

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK_Q = [
    {"q": "Is a rhino's horn made of the same stuff as your fingernails, or the same stuff as a rock?", "right": "FINGERNAILS", "wrong": ["A ROCK"],
     "rev": ("ker", "Fingernails! Your hair, your nails and a rhino's horn are all made of keratin.", "KERATIN!")},
    {"q": "When a baby rhino is born, does it have a big horn, or no horn?", "right": "NO HORN", "wrong": ["A BIG HORN"],
     "rev": ("grow", "No horn! It starts to show a month or two later, and then it grows and grows.", "NO HORN YET!")},
    {"q": "What keeps the hot sun and the bugs off a rhino's skin? A coat of mud, or a woolly hat?", "right": "MUD", "wrong": ["A HAT"],
     "rev": ("mud", "Mud! Thick, cool, squishy mud, from head to tail.", "MUDDY!")},
    {"q": "What did Mama dig up with her horn when the grass was dry? Yummy roots, or a drum?", "right": "ROOTS", "wrong": ["A DRUM"],
     "rev": ("jobs", "Roots! A horn is a very good digger.", "DIG!")},
    {"q": "How did Mama show Juno the way? With her horn, or with a map?", "right": "HER HORN", "wrong": ["A MAP"],
     "rev": ("jobs", "With her horn! One soft nudge, and Juno was back beside her.", "THIS WAY!")},
]

HM = MA(700, False, G, 1.0)      # the hook: Mama big, facing right; the tip of her horn is at (1140, 490)

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Milo perched on the tip of a great big horn
    S("rh_sav", (1090, 580, 1100), "Why do rhinos have horns? Just look at this one! It's big, it's curvy, and it's very, very pointy!", q=True, tag="hook: a very pointy horn",
      actors=[HM, ("milo", "milo", 1142, 500, .4)], cam2=(1090, 580, 980), pcam=(1080, 560, 1250), pcam2=(1090, 530, 1130),
      fx=[("face", 0.02, "mama", "happy"), MFLAP("w:look", 5), ("hop", "w:big,", "milo"), ("hop", "w:pointy!", "milo", 2), PULSE("w:curvy,", "#{p}mama-ear", 1.06, 2, "Mama's ear twitches")],
      words=[("w:horns?", "HORNS?", .8, .2, .75, "sun", (.36, .32), .8), ("w:pointy!", "POINTY!", .8, .36, .75, "pill", (.62, .68), .8)]),
    S("rh_hole", (800, 640, 1300), "I'm Milo the bluebird! My friend Tumble wonders what that horn can do. So let's go and meet a rhino!", tag="hook: Milo and Tumble",
      actors=[TU(560), MI(1080, 560, .5)], cam2=(810, 640, 1200), pcam=(800, 560, 1560), pcam2=(800, 560, 1480),
      fx=[("face", 0.02, "tumble", "happy"), MFLAP("w:Milo", 5), EFLAP("w:Tumble", 5), ("trunk", "w:wonders", "tumble", -40, .5), ("trunk", "w:So", "tumble", 0, .5), ("hop", "w:meet", "tumble"), ("hop", "w:rhino!", "milo")],
      words=[("w:Milo", "MILO!", .46, .24, .7, "sun", (.62, .32), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: morning: something pointy in the grass; what is it, what is it made of?
    S("rh_hole", WIDE, "Good morning, savanna! Tumble the baby elephant is at the water hole, having a long, cool drink.", part=1, trans="iris", tag="morning: Tumble drinks",
      actors=[TU(700, y=975), MI(1640, 480, .5)], cam2=(1000, 620, 1640), pcam=(880, 560, 1900), pcam2=(880, 580, 1780),
      fx=[("face", 0.02, "tumble", "happy"), ("fly", 0.1, "milo", 1480, 520, 2.0), MFLAP("w:morning,", 5), NECK("w:water", "tumble", 16, .6, 0, "Tumble bends down to drink"), ("trunk", "w:water", "tumble", 14, .6), EFLAP("w:long,", 5)],
      words=[("w:morning,", "GOOD MORNING!", .45, .22, .75, "sun", (.5, .3), .7), ("w:drink.", "SLURP!", .58, .48, .7, "pill", (.62, .45), .7)]),
    S("rh_sav", say="Slurp! Milo, look over there. Something pointy is sliding along, right above the tall grass!", who="tumble", part=1, tag="Tumble: something pointy",
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:look", "tumble", -50, .5), ("trunk", "w:grass!", "tumble", 0, .5), EFLAP("w:Something", 7), ("hop", "w:above", "tumble")],
      words=[("w:pointy", "POINTY?", .28, .24, .8, "sun", (.5, .32), .8)], **T1()),
    S("rh_sav", (1200, 640, 1500), "Swish, swish, goes the grass. And the pointy thing comes closer, and closer.", part=1, tag="the pointy thing in the grass",
      actors=[], props=[prop("hk", A.hornpeek, 1700, 760, .9), GRASS(1200, 2000)], cam2=(1160, 650, 1300), pcam=(1200, 620, 1600), pcam2=(1160, 640, 1450),
      fx=[MOVE(0.1, "hk", -560, 5.6, 0, "the pointy thing slides along", "none"), ("to", 0.1, "#{p}hk", {"y": -26, "duration": .3, "yoyo": True, "repeat": 17, "ease": "sine.inOut"}, "it bobs up and down"),
          ("to", "w:Swish,", "#{p}gr", {"skewX": 3, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the grass sways")],
      words=[("w:Swish,", "SWISH!", .3, .26, .8, "pill", (.35, .32), .8), ("w:closer,", "CLOSER...", .3, .4, .7, "sun", (.5, .4), .7)]),
    S("rh_sav", say="Is it a stick? Is it a skinny little tree? No... trees don't walk!", who="tumble", part=1, tag="Tumble: trees don't walk",
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:stick?", "tumble", -30, .4), ("trunk", "w:tree?", "tumble", -60, .4), ("trunk", "w:No...", "tumble", 0, .4), ("nod", "w:walk!", "tumble"), EFLAP("w:walk!", 5)],
      words=[("w:stick?", "A STICK?", .28, .24, .7, "sun", (.38, .32), .7), ("w:tree?", "A TREE?", .28, .24, .7, "pill", (.6, .38), .7)][:1], **T1()),
    S("rh_sav", WIDE, "Out of the grass steps a big mama rhino. And trotting along beside her comes her little calf, Juno.", part=1, tag="Mama Rhino and Juno step out",
      actors=[TU(290), JU(1450), MA(2050), MI(970, 420)], cam2=WIDE2, pcam=(1180, 340, 2160), pcam2=PW(MEET, ["juno", "mama"]),
      fx=[("walk", 0.1, "mama", -600, 3.6), ("walk", 0.4, "juno", -600, 3.8), ("face", 0.02, "tumble", "wow"), EFLAP("w:rhino.", 5), ("hop", "w:calf,", "juno"), MFLAP("w:Juno.", 4)],
      words=[("w:rhino.", "A RHINO!", .3, .24, .8, "sun", (.5, .32), .8)]),
    S("rh_sav", say="Good morning, little elephant! That's my horn. I have two, see? A big one in front, and a small one behind.", who="mama", part=1, tag="Mama: two horns",
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:morning,", "mama"), NECK("w:horn.", "mama", -8, .5, 0, "Mama lifts her horn"), NECK("w:small", "mama", 6, .5, 0, "Mama tips her head to show the small horn"), PULSE("w:two,", "#{p}mama-ear", 1.06, 2, "")],
      words=[("w:horn.", "MY HORN!", .74, .22, .7, "sun", (.5, .32), .8), ("w:two,", "2 HORNS", .74, .36, .6, "pill", (.62, .4), .7)][1:], **M1()),
    S("rh_sav", say="And I have one, too! See? It's teeny tiny, because I'm still a baby.", who="juno", part=1, tag="Juno: a teeny tiny horn",
      fx=[("face", 0.02, "juno", "happy"), ("hop", "w:too!", "juno"), NECK("w:See?", "juno", -10, .4, 0, "Juno shows her tiny horn"), ("nod", "w:baby.", "juno")],
      words=[("w:teeny", "TEENY TINY!", .72, .22, .7, "sun", (.5, .32), .8)], **J1()),
    S("paper_blue", **BOARD, say="When a baby rhino is born, it has no horn at all. After a month or two, a little bump shows. And then it grows, and grows!", part=1, tag="fact: born with no horn",
      props=[GROW_B()],
      fx=[HIDE0("#{p}gb-p1,#{p}gb-p2"), PULSE("w:born,", "#{p}gb-p0", 1.04, 2, "the newborn"), SHOW("w:month", "#{p}gb-p1", "a little bump shows"), PULSE("w:bump", "#{p}gb-p1", 1.05, 2, ""), SHOW("w:grows,", "#{p}gb-p2", "a big horn")],
      words=[("w:no", "NO HORN", .235, .2, .38, "sun", (.22, .3), .4), ("w:bump", "A BUMP", .45, .2, .4, "pill", (.48, .3), .4), ("w:grows!:2", "BIG!", .7, .2, .6, "sun", (.76, .3), .5)]),
    S("rh_sav", (1010, 640, 1300), "May I touch it? Ooh! It's hard and smooth, just like my toenails!", who="tumble", part=1, tag="Tumble touches the horn",
      actors=[TU(640), MA(1380)], cam2=(1010, 620, 1250), pcam=PW([TU(640), MA(1380)], ["tumble", "mama"]), pcam2=PW([TU(640), MA(1380)], ["tumble", "mama"]),
      fx=[("face", 0.02, "tumble", "happy"), NECK(0.1, "mama", 18, .8, 0, "Mama lowers her horn"), ("trunk", "w:touch", "tumble", -62, .7), ("face", "w:Ooh!", "tumble", "wow"), EFLAP("w:hard", 5), ("hop", "w:toenails!", "tumble")],
      words=[("w:Ooh!", "OOH!", .5, .22, .8, "sun", (.5, .32), .8)]),
    S("paper", **BOARD, say="Good thinking, Tumble! A rhino's horn is made of keratin. That's the same stuff as your hair, and your fingernails!", part=1, tag="fact: keratin, like hair and nails",
      props=[KER_B()],
      fx=[HIDE0("#{p}kb-hair,#{p}kb-nail"), PULSE("w:horn", "#{p}kb-horn", 1.06, 2, "the horn"), PULSE("w:keratin.", "#{p}kb-horn", 1.06, 2, ""), SHOW("w:hair,", "#{p}kb-hair", "a lock of hair"), SHOW("w:fingernails!", "#{p}kb-nail", "a hand with fingernails")],
      words=[("w:keratin.", "KERATIN", .5, .78, .6, "sun", (.5, .68), .5), ("w:hair,", "HAIR", .24, .78, .55, "pill", (.22, .33), .45), ("w:fingernails!", "NAILS", .76, .78, .55, "pill", (.78, .33), .45)]),
    S("rh_sav", say="And just like your fingernails, my horn keeps on growing, all my life long.", who="mama", part=1, tag="Mama: it keeps growing",
      fx=[("face", 0.02, "mama", "happy"), NECK("w:horn", "mama", -10, .6, 0, "Mama holds her horn up high"), ("nod", "w:life", "mama"), PULSE("w:growing,", "#{p}mama-ear", 1.06, 2, "")],
      words=[("w:growing,", "GROWING!", .74, .22, .7, "sun", (.5, .32), .8)], **M1()),
    S("rh_sav", say="I can drink with my trunk, and hug with my trunk. But what can you do with a horn?", who="tumble", part=1, tag="Tumble: what can a horn do? (the goal)",
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:drink", "tumble", 20, .4), ("trunk", "w:hug", "tumble", -60, .5), ("trunk", "w:But", "tumble", 0, .5), ("face", "w:what", "tumble", "wow"), EFLAP("w:horn?", 5)],
      words=[("w:horn?", "WHAT FOR?", .28, .24, .75, "sun", (.5, .32), .8)], **T1()),
    S("rh_sav", say="Oh, all kinds of things! Come and spend the day with us, and you'll see for yourself.", who="mama", part=1, tag="Mama: spend the day with us",
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:things!", "mama"), PULSE("w:day", "#{p}mama-ear", 1.06, 2, "Mama's ear twitches"), ("nod", "w:yourself.", "mama")],
      words=[("w:Come", "COME ALONG!", .74, .22, .65, "sun", (.5, .32), .75)], **M1()),
    S("rh_bush", WIDE, "Hooray! So off they go, with big steps, little steps, and one bouncy trunk.", part=1, trans="iris", tag="off they go",
      actors=[TU(110), JU(660, False), MA(1130, False), MI(660, 480)], cam2=WIDE2, pcam=(1030, 340, 2160), pcam2=(1290, 340, 2160),
      fx=[("walk", 0.1, "mama", 260, 6.0), ("walk", 0.1, "juno", 250, 6.0), ("walk", 0.1, "tumble", 220, 6.0), ("fly", 0.1, "milo", 930, 480, 5.6), ("hop", "w:steps,:2", "juno"), ("trunk", "w:trunk.", "tumble", -80, .5), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "juno", "happy")],
      words=[("w:Hooray!", "HOORAY!", .48, .2, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 2: midday: too hot, too tickly; the mud pool, the horn tests the mud, the roll, the mud coat
    S("rh_bush", WIDE, "The sun climbs higher and higher, and the savanna gets warm. Then hot. Then very, very hot!", part=2, tag="the sun climbs",
      actors=[TU(170), JU(720, False), MA(1190, False), MI(700, 430)], cam2=WIDE2, pcam=(1090, 340, 2160), pcam2=(1268, 340, 2160),
      fx=[("walk", 0.1, "mama", 180, 6.2), ("walk", 0.1, "juno", 170, 6.2), ("walk", 0.1, "tumble", 150, 6.2), ("fly", 0.1, "milo", 890, 430, 5.8), ("face", "w:hot.", "juno", "sleepy"), ("face", "w:hot.", "tumble", "sleepy")],
      words=[("w:warm.", "WARM", .6, .22, .6, "pill", (.28, .31), .6), ("w:hot!:2", "SO HOT!", .6, .38, .7, "sun", (.64, .38), .8)]),
    S("rh_bush", say="Phew! My back feels toasty. And these little bugs keep tickling me!", who="juno", part=2, tag="Juno: toasty and tickly",
      props=[BUGS(790, 700)], fx=[("face", 0.02, "juno", "sad"), *BUZZ(0.1, 15), ("to", "w:tickling", "#{p}juno", {"x": 10, "duration": .09, "yoyo": True, "repeat": 11}, "Juno wriggles"), ("face", "w:tickling", "juno", "wow")],
      words=[("w:toasty.", "PHEW!", .8, .22, .75, "sun", (.5, .32), .8)][:1], **J1(WALK)),
    S("rh_bush", say="But Juno, your skin looks so thick and strong. Can you really feel a teeny bug?", who="tumble", part=2, tag="Tumble: can you feel a bug?",
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:skin", "tumble", -40, .5), ("trunk", "w:strong.", "tumble", 0, .5), EFLAP("w:feel", 5), ("nod", "w:bug?", "tumble")],
      words=[("w:thick", "SO THICK?", .28, .24, .75, "sun", (.5, .32), .8)], **T1(WALK)),
    S("rh_bush", say="Oh, yes! We rhinos look tough, but our skin is tender. The sun can burn it, and bugs can bite it.", who="mama", part=2, tag="Mama: our skin is tender",
      props=[BUGS(1290, 465, .8)], fx=[("face", 0.02, "mama", "happy"), ("nod", "w:yes!", "mama"), *BUZZ(0.1, 17), NECK("w:sun", "mama", -8, .5, 0, "Mama looks up at the sun"), NECK("w:bugs", "mama", 5, .5, 0, "Mama shakes the bugs off")],
      words=[("w:tender.", "TENDER!", .85, .2, .6, "sun", (.5, .32), .75)], **M1(WALK)),
    S("rh_bush", say="Then a rhino needs sunscreen! But where do you find sunscreen way out here?", part=2, tag="Milo: sunscreen?",
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:sunscreen!", 5), ("hop", "w:sunscreen!", "milo"), MFLAP("w:here?", 5)],
      words=[("w:sunscreen!", "SUNSCREEN?", .5, .2, .8, "sun", (.5, .3), .8)], **BIRD(WALK)),
    S("rh_bush", say="I know just the spot. Sniff, sniff! It's cool, it's brown, and it's wonderfully squishy.", who="mama", part=2, tag="Mama: cool, brown and squishy",
      fx=[("face", 0.02, "mama", "happy"), BOB("w:Sniff,", "mama", 0, -9, 2, .25, 0, "Mama sniffs the air"), ("nod", "w:brown,", "mama"), PULSE("w:squishy.", "#{p}mama-ear", 1.06, 2, "")],
      words=[("w:Sniff,", "SNIFF!", .3, .22, .75, "sun", (.5, .32), .8)], **M1(WALK)),
    S("rh_mud", WIDE, "Mud! A great big pool of mud, shining in the sun!", part=2, trans="iris", tag="the mud pool",
      actors=[TU(-120, y=880), JU(430, False, 880), MA(910, False, 880), MI(660, 380)], cam2=(930, 575, 1860), pcam=(805, 350, 1950), pcam2=(1005, 365, 1900),
      fx=[("walk", 0.05, "mama", 180, 3.6), ("walk", 0.05, "juno", 180, 3.6), ("walk", 0.05, "tumble", 300, 3.6), ("face", 0.02, "tumble", "wow"), ("hop", "w:great", "juno"), ("hop", "w:shining", "tumble"), MFLAP("w:sun!", 5)],
      words=[("w:Mud!", "MUD!", .5, .22, 1.0, "sun", (.5, .32), .9)]),
    S("rh_mud", say="Ooh, may I jump in? Pretty please, with leaves on top?", who="tumble", part=2, tag="Tumble: may I jump in?",
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:jump", "tumble"), ("trunk", "w:please,", "tumble", -70, .5), ("trunk", "w:top?", "tumble", 0, .5), EFLAP("w:leaves", 5)],
      words=[("w:please,", "PLEASE?", .28, .24, .8, "sun", (.5, .32), .8)], **T1([TU(290, y=880), JU(850, y=880), MA(1450, y=880)])),
    S("rh_mud", (1100, 640, 1500), "Wait, little one! First, I poke the mud with my horn, to feel how thick it is. Poke, poke. Perfect!", who="mama", part=2, tag="Mama tests the mud with her horn",
      actors=[MA(900, False, 890)], props=[prop("ms", lambda p: art3.mud_spot(p, 60), 1240, 880, 1.0, True)], cam2=(1080, 680, 1280), pcam=PW([MA(900, False, 890)], ["mama"], hmin=1450), pcam2=PW([MA(900, False, 890)], ["mama"], hmin=1380),
      fx=[("face", 0.02, "mama", "happy"), NECK("w:First,", "mama", 50, .7, 45, "Mama lowers her horn to the mud"), BOB("w:horn,", "mama", 50, 58, 2, .3, 45, "poke, poke"), BOB("w:Poke,:2", "mama", 50, 60, 2, .22, 45, "poke, poke"), NECK("w:Perfect!", "mama", 0, .5, 0, "Mama lifts her head")],
      words=[("w:horn,", "HORN TEST!", .3, .24, .7, "sun", (.4, .32), .75), ("w:Perfect!", "PERFECT!", .84, .22, .62, "pill", (.6, .4), .75)]),
    S("rh_mud", (1000, 600, 1640), "And flop! Down goes Mama Rhino. She rolls this way, and that way, until she's brown from head to tail.", part=2, tag="flop: Mama rolls in the mud",
      actors=[MA(960, False, 1040), ("mamam", "rhino_mud", 960, 1040, .85, False)], props=[MFRONT(960)], cam2=(1000, 640, 1440), pcam=(1000, 600, 1700), pcam2=(1000, 660, 1560),
      fx=[HIDE0("#{p}mamam"), ("face", 0.02, "mama", "happy"), ("face", 0.02, "mamam", "happy"), ("to", "w:flop!", "#{p}mama_w,#{p}mamam_w", {"y": "+=130", "duration": .5, "ease": "bounce.out"}, "Mama flops down"),
          ("to", "w:rolls", "#{p}mama,#{p}mamam", {"rotation": -14, "svgOrigin": "0 -200", "duration": .7, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Mama rolls this way and that way"),
          HIDE("w:until", "#{p}mama", "", .4), SHOW("w:until", "#{p}mamam", "Mama is covered in mud", .4), ("nod", "w:tail.", "mamam")],
      words=[("w:flop!", "FLOP!", .3, .24, .9, "sun", (.4, .32), .9)]),
    S("rh_mud", (900, 640, 1300), "Splish, splash, splosh! Look at me, Tumble! I'm a chocolate rhino!", who="juno", part=2, tag="Juno: a chocolate rhino",
      actors=[TU(520, k="tumble_mud", y=1010), JU(1120, k="rhino_calf_mud", y=1010, s=.5)], props=[MFRONT(965)], cam2=(860, 680, 1230), pcam=(860, 660, 1900), pcam2=(860, 670, 1850),
      fx=[("face", 0.02, "juno", "happy"), ("face", 0.02, "tumble", "happy"), ("hop", "w:Splish,", "juno", 3), ("hop", "w:splosh!", "tumble"), ("trunk", "w:Look", "tumble", -80, .5), ("sway", "w:chocolate", "juno", 5, 4)],
      words=[("w:Splish,", "SPLASH!", .5, .24, .9, "sun", (.5, .32), .9)]),
    S("paper_pink", **BOARD, say="Mud is like a coat. It keeps the hot sun off a rhino's skin, it keeps the biting bugs away, and it feels lovely and cool.", part=2, tag="fact: a coat of mud",
      props=[MUD_B()],
      fx=[HIDE0("#{p}mb-mud"), ("fromto", "w:coat.", "#{p}mb-mud", {"opacity": 0, "y": -90}, {"opacity": 1, "y": 0, "duration": .6, "ease": "bounce.out"}, "the mud coat goes on"),
          PULSE("w:sun", "#{p}mb-sun", 1.05, 3, "the sun stops at the mud"), ("to", "w:bugs", "#{p}mb-bugs", {"x": 40, "y": -60, "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the bugs bounce off")],
      words=[("w:coat.", "A MUD COAT!", .5, .58, .6, "sun", (.5, .27), .55), ("w:cool.", "SO COOL!", .5, .76, .6, "pill", (.5, .72), .55)]),
    S("rh_mud", say="Hee hee! I love my new mud coat. Now not one bug can tickle me!", who="tumble", part=2, tag="Tumble: my mud coat",
      props=[MFRONT(905)], fx=[("face", 0.02, "tumble", "happy"), ("sway", 0.2, "tumble", 3, 4), ("trunk", "w:love", "tumble", -60, .5), ("trunk", "w:bug", "tumble", 0, .5), EFLAP("w:tickle", 5), ("hop", "w:me!", "tumble")],
      words=[("w:love", "HEE HEE!", .28, .24, .8, "sun", (.5, .32), .8)], **T1([TU(290, k="tumble_mud", y=960), JU(850), MA(1450)], up=380)),
    S("rh_acacia", WIDE, "Now the sun is at its hottest, so they all rest together, in the shade of a tall acacia tree.", part=2, trans="iris", tag="rest in the shade",
      actors=[TU(560, k="tumble_mud"), JU(1090, k="rhino_calf_mud"), MA(1640, k="rhino_mud"), MI(760, 500)], cam2=(1100, 580, 1780), pcam=PW([JU(1090), MA(1640)], ["juno", "mama"]), pcam2=PW([JU(1090), MA(1640)], ["juno", "mama"]),
      fx=[("face", "w:rest", "juno", "sleepy"), ("face", "w:rest", "tumble", "sleepy"), ("face", "w:shade", "mama", "sleepy"), MFLAP("w:sun", 5), EFLAP("w:together,", 3), ("nod", "w:tree.", "mama")],
      words=[("w:shade", "SHADY!", .55, .2, .8, "sun", (.5, .32), .8)]),
    S("rh_acacia", say="Ahh. A muddy rhino is a happy rhino!", who="mama", part=2, tag="Mama: a muddy rhino is a happy rhino",
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:muddy", "mama"), PULSE("w:happy", "#{p}mama-ear", 1.06, 2, "Mama's ear twitches")],
      words=[("w:happy", "HAPPY!", .74, .22, .75, "sun", (.5, .32), .8)], **M1(MMEET)),
    # ---------------------------------------------------------------- PART 3: hungry: roots, a branch, the way home, the three jobs of a horn
    S("rh_acacia", (960, 580, 1840), "Rumble, rumble! What's that funny noise? It's Juno's tummy. She's hungry!", part=3, tag="Juno's tummy rumbles",
      actors=MMEET, cam2=(930, 610, 1720), pcam=PW(MMEET, ["tumble", "juno"]), pcam2=PW(MMEET, ["tumble", "juno"]),
      fx=[("to", "w:Rumble,", "#{p}juno", {"x": 9, "duration": .08, "yoyo": True, "repeat": 17}, "Juno's tummy wobbles"), ("face", 0.02, "juno", "wow"), ("face", 0.02, "tumble", "wow"), ("hop", "w:noise?", "milo"), EFLAP("w:funny", 5), ("face", "w:hungry!", "juno", "happy")],
      words=[("w:Rumble,", "RUMBLE!", .64, .22, .8, "sun", (.5, .32), .9)]),
    S("rh_acacia", say="Mama, the grass is all dry and crunchy here. What can we eat?", who="juno", part=3, tag="Juno: what can we eat?",
      fx=[("face", 0.02, "juno", "sad"), NECK("w:grass", "juno", 14, .5, 0, "Juno sniffs the dry grass"), NECK("w:What", "juno", -6, .5, 0, "Juno looks up"), ("nod", "w:eat?", "juno")],
      words=[("w:dry", "SO DRY!", .72, .22, .75, "sun", (.5, .32), .8)], **J1(MMEET)),
    S("rh_acacia", say="When the grass is dry, I look under the ground. Now, Tumble, watch what my horn can do!", who="mama", part=3, tag="Mama: under the ground",
      fx=[("face", 0.02, "mama", "happy"), NECK("w:under", "mama", 14, .5, 0, "Mama looks down"), NECK("w:Tumble,", "mama", -6, .5, 0, "Mama lifts her horn"), ("nod", "w:horn", "mama")],
      words=[("w:under", "UNDERGROUND?", .72, .22, .6, "sun", (.5, .32), .7)], **M1(MMEET)),
    S("rh_bush", (1180, 640, 1500), "Dig, dig, dig! Mama pushes her horn into the hard ground, and up pop the roots!", part=3, trans="iris", tag="Mama digs up roots",
      actors=[MA(820, False, k="rhino_mud")], props=[prop("mo", A.mound, 1300, 940, .9), prop("cr", A.crumbs, 1200, 900, .9)], cam2=(1160, 680, 1280), pcam=(1025, 470, 1880), pcam2=(1025, 480, 1820),
      fx=[("fromto", 0.02, "#{p}mo-roots", {"y": 110, "opacity": 0}, {"y": 110, "opacity": 0, "duration": .05}, ""), NECK(0.05, "mama", 50, .4, 40, "Mama puts her horn to the ground"), BOB("w:dig,", "mama", 50, 38, 7, .32, 40, "dig, dig, dig"), *CRUMBS("w:Dig,"),
          ("to", "w:hard", "#{p}mama_w", {"x": "+=26", "duration": .3, "yoyo": True, "repeat": 1}, "one more push"), SHOW("w:up", "#{p}mo-roots", "", .1), ("to", "w:up", "#{p}mo-roots", {"y": 0, "duration": .6, "ease": "back.out(1.8)"}, "the roots pop up")],
      words=[("w:Dig,", "DIG!", .3, .24, .9, "sun", (.36, .32), .9), ("w:roots!", "ROOTS!", .76, .3, .8, "pill", (.66, .4), .8)]),
    S("rh_bush", say="Yummy! Crunchy, sweet roots, right under our feet!", who="juno", part=3, tag="Juno: yummy roots",
      props=[prop("rt", A.roots, 1098, 940, .52)], fx=[("face", 0.02, "juno", "happy"), ("hop", "w:Yummy!", "juno"), BOB("w:Crunchy,", "juno", 6, 16, 5, .24, 0, "Juno munches"), ("to", "w:Crunchy,", "#{p}rt-in", {"rotation": 6, "transformOrigin": "50% 100%", "duration": .24, "yoyo": True, "repeat": 7}, "the roots wiggle")],
      words=[("w:Yummy!", "YUMMY!", .28, .22, .8, "sun", (.5, .32), .8)], **ROOTCAM),
    S("rh_bush", say="So a horn is a digger! When a river dries out, rhinos even dig for water.", part=3, tag="Milo: a horn is a digger",
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:digger!", "milo"), MFLAP("w:water,", 7)],
      words=[("w:digger!", "A DIGGER!", .5, .2, .8, "sun", (.5, .3), .8)], **BIRD(WALK)),
    S("rh_acacia", (900, 600, 1500), "Now, how about some green leaves? I'll get them with my trunk. Stretch! Almost... but not quite.", who="tumble", part=3, tag="Tumble cannot reach the leaves",
      actors=[TU(640, k="tumble_mud")], props=[prop("br", A.branch, 1040, 430, .9)], cam2=(900, 620, 1340), pcam=(880, 520, 1650), pcam2=(880, 540, 1560),
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:trunk.", "tumble", -62, .6), ("to", "w:Stretch!", "#{p}tumble", {"y": "-=26", "duration": .22, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Tumble stretches up on his toes"), ("trunk", "w:quite.", "tumble", 0, .6), EFLAP("w:Almost...", 5)],
      words=[("w:leaves?", "LEAVES?", .3, .24, .75, "sun", (.36, .32), .75), ("w:Almost...", "TOO HIGH!", .3, .4, .7, "pill", (.36, .4), .7)][:1]),
    S("rh_acacia", (1080, 620, 1560), "But Mama's horn is taller! She hooks the branch, she pushes, and... snap! Leaves for everyone!", part=3, tag="Mama brings the branch down",
      actors=[MA(700, False, k="rhino_mud")], props=[prop("br", A.branch, 1070, 500, .9), prop("tw", A.twig, 1080, 925, 1.0)], cam2=(1080, 640, 1380), pcam=(930, 460, 1960), pcam2=(930, 470, 1920),
      fx=[HIDE0("#{p}tw"), ("face", 0.02, "mama", "happy"), NECK("w:hooks", "mama", -14, .5, 0, "Mama hooks the branch with her horn"), BOB("w:pushes,", "mama", -14, -4, 3, .25, 0, "Mama pushes"),
          ("to", "w:pushes,", "#{p}br-in", {"rotation": 7, "svgOrigin": "860 -350", "duration": .25, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the branch shakes"),
          ("to", "w:snap!", "#{p}br_w", {"y": "+=430", "opacity": 0, "duration": .45, "ease": "power2.in"}, "snap! the branch comes down"), SHOW("w:Leaves", "#{p}tw", "leaves on the ground", .15), ("hop", "w:everyone!", "mama")],
      words=[("w:snap!", "SNAP!", .68, .28, .9, "sun", (.36, .32), .9)]),
    S("rh_acacia", say="Wow! Your horn is a digger and a branch snapper. Munch, munch, munch! Thank you!", who="tumble", part=3, tag="Tumble munches the leaves",
      props=[prop("tw", A.twig, 520, 935, .55)], fx=[("face", 0.02, "tumble", "wow"), EFLAP("w:horn", 5), NECK("w:Munch,", "tumble", 10, .3), ("trunk", "w:Munch,", "tumble", 10, .3), ("to", "w:Munch,", "#{p}tw-in", {"rotation": -5, "transformOrigin": "50% 100%", "duration": .24, "yoyo": True, "repeat": 7}, "the leaves shake"), NECK("w:Thank", "tumble", 0, .3), ("trunk", "w:Thank", "tumble", -60, .4)],
      words=[("w:Munch,", "MUNCH!", .28, .24, .8, "sun", (.5, .32), .8)], **MUNCHCAM),
    S("savdusk", WIDE, "On the way home, Juno skips after a pretty butterfly, right off the path. Boing, boing!", part=3, trans="iris", tag="Juno follows a butterfly",
      actors=[JU(860, False, k="rhino_calf_mud"), MA(420, False, k="rhino_mud")], props=[prop("bf", A08.butterfly, 1180, 640, .7)], cam2=(1000, 620, 1700), pcam=(800, 330, 2220), pcam2=(886, 340, 2220),
      fx=[FLIT(0.1, 39), MOVE(0.8, "bf", 215, 4.6, -70, "the butterfly flutters away"), ("face", 0.02, "juno", "happy"), ("walk", "w:skips", "juno", 420, 3.2), ("walk", 0.1, "mama", 150, 4.0), ("hop", "w:Boing,", "juno", 2)],
      words=[("w:Boing,", "BOING!", .5, .24, .85, "sun", (.5, .32), .85)]),
    S("savdusk", (1000, 620, 1640), "But with the side of her big horn, ever so gently, Mama turns her around. This way, sweet pea!", part=3, tag="Mama steers Juno with her horn",
      actors=[MA(560, False, k="rhino_mud"), JU(1180, False, k="rhino_calf_mud"), ("junob", "rhino_calf_mud", 1180, G, .42, True)], cam2=(960, 640, 1440), pcam=(870, 420, 1960), pcam2=(865, 430, 1880),
      fx=[HIDE0("#{p}junob"), ("walk", 0.1, "mama", 105, 1.8), ("face", 0.02, "juno", "happy"), ("face", 0.02, "junob", "happy"), NECK("w:side", "mama", 24, .7, 0, "Mama lowers the side of her horn"), BOB("w:gently,", "mama", 24, 30, 2, .3, 0, "one soft nudge"),
          HIDE("w:turns", "#{p}juno", "", .12), SHOW("w:turns", "#{p}junob", "Juno turns around", .12), NECK("w:This", "mama", 4, .6, 0, "Mama lifts her head"), ("hop", "w:sweet", "junob")],
      words=[("w:gently,", "GENTLY...", .72, .26, .75, "pill", (.64, .32), .75), ("w:This", "THIS WAY!", .8, .3, .7, "sun", (.64, .4), .75)][1:]),
    S("paper_blue", **BOARD, say="So that's why rhinos have horns! To dig up food, to bring down branches, and to guide a little calf, and keep her safe.", part=3, tag="fact: three jobs of a horn",
      props=[JOBS_B()],
      fx=[HIDE0("#{p}jb-p1,#{p}jb-p2"), PULSE("w:dig", "#{p}jb-p0", 1.05, 2, "a horn digs"), SHOW("w:branches,", "#{p}jb-p1", "a horn brings down branches"), SHOW("w:guide", "#{p}jb-p2", "a horn guides a calf"), PULSE("w:safe.", "#{p}jb-p2", 1.05, 2, "")],
      words=[("w:dig", "DIG!", .26, .2, .55, "sun", (.2, .3), .42), ("w:branches,", "SNAP!", .5, .2, .55, "pill", (.5, .3), .42), ("w:guide", "GUIDE!", .74, .2, .55, "sun", (.8, .3), .42)]),
    S("savdusk", say="One day, my horn will be big too. Look, I can already dig! Scratch, scratch... I found one!", who="juno", part=3, tag="Juno digs up a tiny root",
      props=[prop("rt", A.oneroot, 1095, 935, .55, True)], fx=[("face", 0.02, "juno", "happy"), NECK("w:dig!", "juno", 48, .5, 40, "Juno puts her tiny horn to the ground"), BOB("w:Scratch,", "juno", 48, 38, 4, .2, 40, "scratch, scratch"), ("show", "w:found", "rt"), NECK("w:found", "juno", 4, .4), ("hop", "w:one!:2", "juno")],
      words=[("w:one!:2", "ONE ROOT!", .28, .22, .75, "sun", (.5, .32), .8)], **ROOTCAM),
    S("savdusk", say="You have a horn, and I have a trunk. We've got the two best noses on the whole savanna!", who="tumble", part=3, tag="Tumble: the two best noses (callback)",
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:trunk.", "tumble", -80, .5), ("trunk", "w:best", "tumble", 0, .5), EFLAP("w:noses", 7), ("hop", "w:savanna!", "tumble")],
      words=[("w:noses", "BEST NOSES!", .28, .24, .7, "sun", (.5, .32), .75)], **T1(MMEET)),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK_Q by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our day with the rhinos?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:rhinos?", "milo", 2)])]
QB = {"ker": ("paper", lambda: KER_B(690, .64), [PULSE(0.3, "#{p}kb-horn", 1.05, 3, "the horn pulses")]),
      "grow": ("paper_blue", lambda: GROW_B(680, .72), [PULSE(0.3, "#{p}gb-p2", 1.03, 3, "the grown-up pulses")]),
      "mud": ("paper_pink", lambda: MUD_B(690, .62), [("to", 0.3, "#{p}mb-bugs", {"x": 30, "y": -30, "duration": .5, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the bugs buzz")]),
      "jobs": ("paper", lambda: JOBS_B(680, .72), [PULSE(0.3, "#{p}jb-p1", 1.04, 3, "the board")])}
QH = {"ker": "#{p}kb-nail", "grow": "#{p}gb-p0", "mud": "#{p}mb-mud", "jobs": "#{p}jb-p0"}      # the piece that gives the answer away stays hidden until the reveal
_bank = {b["q"]: b for b in BANK_Q}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK_Q), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [HIDE0(QH[kind]), SHOW("wait:2.0", QH[kind], "the answer shows on the board")] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 600, 1300), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 600, 1700), cam2=(960, 600, 1380), pcam2=(960, 600, 1780),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("savdusk", WIDE, "Thank you, Juno and Mama Rhino, for a wonderful, muddy day! Sweet dreams, Tumble!", tag="goodbye rhinos and Tumble",
      actors=MMEET, cam2=WIDE2, pcam=(960, 340, 2600), pcam2=(960, 340, 2500),
      fx=[("face", 0.02, "juno", "happy"), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), MFLAP("w:Thank", 5), ("nod", "w:Mama", "mama"), ("hop", "w:Juno", "juno"), ("trunk", "w:dreams,", "tumble", -70, .5), ("hop", "w:Tumble!", "milo")],
      words=[("w:Thank", "THANK YOU!", .68, .22, .7, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep58_short1", "title": "What Is a Rhino's Horn Made Of?", "band": ("WHAT IS A HORN", "MADE OF?"), "thumb_text": "SO POINTY!", "part": 1,
     "extra_first": [S("rh_sav", (1080, 520, 1000), "Look at this big, pointy horn! What do you think it's made of?", part=1, q=True, tag="hook: what is it made of?",
                       actors=[HM], cam2=(1090, 520, 860), pcam=(1080, 540, 1150), pcam2=(1090, 520, 1000),
                       fx=[("face", 0.02, "mama", "happy"), ("nod", "w:pointy", "mama"), PULSE("w:think", "#{p}mama-ear", 1.06, 2, "Mama's ear twitches")],
                       words=[("w:made", "?", .8, .3, 1.4, "sun", (.82, .36), 1.5)])]},
    {"id": "zc_ep58_short2", "title": "Why Do Rhinos Roll in Mud?", "band": ("WHY ROLL IN", "THE MUD?"), "thumb_text": "SPLAT!", "part": 2,
     "extra_first": [S("rh_mud", (1000, 620, 1500), "Look who's rolling in the squishy brown mud! Why would a rhino do that?", part=2, q=True, tag="hook: rolling in mud?",
                       actors=[MA(960, False, 1120, k="rhino_mud")], props=[MFRONT(960)], cam2=(1000, 660, 1300), pcam=(1000, 660, 1560), pcam2=(1000, 680, 1440),
                       fx=[("face", 0.02, "mama", "happy"), ("to", 0.1, "#{p}mama", {"rotation": -12, "svgOrigin": "0 -200", "duration": .6, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "Mama rolls this way and that way")],
                       words=[("w:Why", "?", .24, .34, 1.4, "sun", (.3, .35), 1.5)])]},
    {"id": "zc_ep58_short3", "title": "How Does a Rhino Use Its Horn?", "band": ("WHAT CAN A", "HORN DO?"), "thumb_text": "DIG!", "part": 3,
     "extra_first": [S("rh_bush", (1180, 640, 1400), "Look at that dirt fly! What is this rhino doing with her big horn?", part=3, q=True, tag="hook: what is she doing?",
                       actors=[MA(820, False, k="rhino_mud")], props=[prop("mo", A.mound, 1300, 940, .9), prop("cr", A.crumbs, 1200, 900, .9)], cam2=(1160, 680, 1240), pcam=(1025, 470, 1880), pcam2=(1025, 480, 1820),
                       fx=[("fromto", 0.02, "#{p}mo-roots", {"y": 110, "opacity": 0}, {"y": 110, "opacity": 0, "duration": .05}, ""), NECK(0.02, "mama", 50, .3, 40, "Mama puts her horn to the ground"), BOB(0.4, "mama", 50, 38, 7, .3, 40, "she digs"), *CRUMBS(0.4)],
                       words=[("w:doing", "?", .28, .3, 1.4, "sun", (.3, .35), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep58": {"place": "rh_sav", "cam": (1040, 560, 900), "actors": [("rhino", 700, G, 1.0, False, ""), ("milo", 1142, 500, .4, False, "")], "props": [],
                "words": [("POINTY!", 1480, 860, 190, "sun", -5)]},
    "zc_ep58_short1": {"place": "rh_sav", "cam": (1040, 660, 1150), "actors": [("rhino", 700, G, 1.0, False, "")], "props": [],
                       "words": [("SO POINTY!", 540, 1600, 160, "sun")]},
    "zc_ep58_short2": {"place": "rh_mud", "cam": (1010, 800, 1250), "actors": [("rhino_mud", 960, 1120, .85, False, "")], "props": [(A.mudfront, 960, 960, 1)],
                       "words": [("SPLAT!", 540, 1500, 210, "sun")]},
    "zc_ep58_short3": {"place": "rh_bush", "cam": (1120, 760, 1500), "actors": [("rhino", 830, G, .85, False, "gsap.set('#P-neck',{rotation:50,y:40,svgOrigin:'180 -380'});")], "props": [(A.mound, 1320, 940, .95)],
                       "words": [("DIG!", 540, 1600, 240, "sun")]},
}
