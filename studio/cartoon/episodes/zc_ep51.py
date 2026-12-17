"""zc_ep51: "How Do Sea Turtles Sleep?" - a cartoon fact lesson (2D, Ocean week: Tula the green sea turtle), told by FLOW (docs/CARTOON_RUN.md
"FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions
drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts", and
the 3D music-and-sync process ("beat").

The story: one evening, one night and one morning with Tula. Cold open on the promise: Tula fast asleep, tucked under a rock, deep under the
sea. Milo says his name, the main intro. Part 1 (sunset at the reef): Tula yawns after a long day; Milo sleeps in a nest, but Tula sleeps
under the water; she cannot breathe there (a reptile, she breathes air), SO first she swims up to the top for one big breath; a resting sea
turtle can hold its breath for hours; BUT where is her bed? Part 2 (the search: three kinds of problem): the open water rocks her along (too
drifty), the kelp forest is full of zipping little fish (too busy), a hole in a rock is too small for her shell; SO she remembers her own rock:
green sea turtles often go back to rest in the same spot, night after night; there it is: a cosy ledge like a roof. Part 3 (the night): she
tucks under the ledge (some sea turtles sleep wedged under rocks, others rest at the top of the sea); Milo says good night from his rock; her
heart beats very slowly and saves her air; in the night she swims up for a sleepy breath and comes back; the morning light; up for a big
morning breath (callback to the evening's breath). Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Tula speaks with her own voice setting (bf_emma, as in za_ep58); Milo with his. Nobody is hurt, lost, scared or alone: the drifting is gentle,
the fish are friendly and tickly, the hole is just too small.

FACTS, read at the source on Dec 17 2026, about 2:05-2:20 PM ET (pages found by a web search and read by the session's page reader, which
quoted these verbatim, each under 125 characters; all loaded live):
 [SI]   Smithsonian Ocean, Sea Turtles (ocean.si.edu/ocean-life/reptiles/sea-turtles): "Sea turtles cannot breathe underwater, but they can
        hold their breath for long periods of time"; "between 4 to 7 hours when resting."; "While holding their breath, their heart rate slows
        significantly to conserve oxygen"; "Sea turtles, including this Kemp's ridley, must come to the surface to breathe air."; "As reptiles,
        they require air to breathe and land to lay their eggs."
 [ORP]  Olive Ridley Project, Can sea turtles breathe underwater? (Jul 20 2021): "Sea turtles cannot breathe underwater, however they can hold
        their breath for long periods of time."; "For instance, a resting turtle can remain underwater for 4-7 hours"; "When turtles hold their
        breath, their heart rate slows significantly to conserve oxygen"; "A green turtle popping its head above water for a breath, Maldives."
 [ORP2] Olive Ridley Project, How long can sea turtles hold their breath? (Jan 11 2021): "If they are sleeping, they can remain underwater for
        several hours."
 [SWOT] State of the World's Sea Turtles, How Long Can Sea Turtles Hold Their Breath? (SWOT Report vol. 19, 2024): "they must hold their breath
        for at least several hours in order to forage for food, avoid predators, and sleep underwater."; "up to several hours when sleeping.";
        "Sea turtles decrease their heart rate while diving."
 [SD]   Scuba Diving, How Do Sea Turtles Breathe? (David Shiffman, Dec 13 2022): "Some sea turtles rest at the surface, while others wedge
        themselves under rocks, or even in sponges."; "Since they cannot breathe while underwater, they only sleep for relatively short periods
        at a time, not all night."
 [SW]   SeaWorld, All About Sea Turtles - Behavior: "Hawksbill turtles spend some time resting or sleeping wedged into coral or rock ledges.";
        "Hawksbill and green turtles often return to rest in the same spot each night."
 Said as: sea turtles cannot breathe under the water [SI, ORP]; a sea turtle is a reptile and breathes air [SI]; they must come up to the top
 for air [SI]; Tula pops her head out of the water for a breath [ORP]; a resting (sleeping) sea turtle can hold its breath for hours [SI, ORP,
 ORP2, SWOT]; green sea turtles often go back to rest in the same spot, night after night [SW]; some sea turtles sleep wedged under rocks and
 ledges, others rest at the top of the sea [SD, SW]; while it sleeps its heart beats very slowly, which saves its air [SI, ORP, SWOT]; it does
 not sleep all night on one breath: in the night it swims up for a breath and comes back [SD].
 Read but NOT said: the 4-7 hours in numbers, the seven-hour record, sponges, hibernating, leatherbacks, flatbacks.
 Not facts, said as what happens in THIS story: the gentle current, the busy kelp forest, the hole that is too small, Tula's own rock.
 A previous build of Ocean week (zc_ep16, Nov 27) taught breathing with questions; this one tells the night as one story.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's kit points, the water line WL, speed lines
import art_za_ep13 as A13        # the shore with Milo's little rock, the kelp forest, the deep water
import art_za_ep15 as N          # turtle_up, sea_front(_eve), the zzz, the AIR / WATER board
import art_za_ep24 as A24        # the rainbow reef (and its evening), the reef fish
import art_za_ep50               # "opensea_eve"
import art_zc_ep14               # "shore_night"
import art_zc_ep16 as A16        # the slow heart board, the clock, the nose puff
import art_zc_ep51 as A          # Tula's rock at night and in the morning, the ledge's lip, the small hole, the current, the thumbnail turtle
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47/49/50's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for
    the END camera and never above .3 of the 9:16 height, under the two-line title band)."""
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


EP = {"id": "zc_ep51", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "How Do Sea Turtles Sleep?", "thumb_text": "ZZZ!", "series": "Animal Facts with Milo",
      "description": ("How do sea turtles sleep? Way down under the sea, a sea turtle is fast asleep, tucked under a rock... but how can she sleep "
                      "under the water? Spend one evening, one night and one morning with Milo the bluebird and Tula the green sea turtle: a gentle "
                      "ocean animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that sea turtles cannot breathe under the water, because they are reptiles that breathe air, so they come up to "
                      "the top for a breath; that a resting sea turtle can hold its breath for hours; that green sea turtles often go back to rest "
                      "in the same spot, night after night; that some sea turtles sleep wedged under rocks and ledges while others rest at the top "
                      "of the sea; and that while a sea turtle sleeps its heart beats very slowly, which saves its air.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian Ocean (Sea Turtles); Olive Ridley Project (Can sea turtles breathe underwater?; How "
                      "long can sea turtles hold their breath?); The State of the World's Sea Turtles (How long can sea turtles hold their "
                      "breath?); Scuba Diving, Ask a Marine Biologist (How do sea turtles breathe?); SeaWorld (All about sea turtles: behavior)."),
      "tags": ["how do sea turtles sleep", "sea turtle sleep", "do sea turtles sleep underwater", "sea turtles for kids", "sea turtle facts for kids",
               "green sea turtle", "ocean animals for kids", "animal facts for kids", "bedtime animals", "learning videos for toddlers", "preschool",
               "Tula the sea turtle", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
WL = A12.WL                                        # 300: the water line of the split views
RT = A24.REEF_TOP                                  # (1640, 250): Milo's rock at the rainbow reef
ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
T = lambda x, y, s=.6, f=False: ("tula", "turtle", x, y, s, f)
TU = lambda x=1000, y=462, s=.58: ("tula", "turtle_up", x, y, s)          # Tula up for air: her head out of the water
MR = lambda x=RT[0], y=RT[1], s=.5: ("milo", "milo", x, y, s)              # Milo standing on his rock
MF = lambda x, y, s=.42: ("milo", "milo", x, y, s, False, True)           # Milo flying just above the waves
TX, TY = A.TUCK                                    # Tula tucked under her ledge
R_ALL = [MR(), T(820, 700)]                        # rainbowreef_eve: sunset at the reef
O_ALL = [T(700, 820), MF(1380, 220)]               # opensea_eve: the open sea
O_UP = [TU(1000, 462), MF(1380, 220)]              # opensea_eve: Tula's head out of the water
K_ALL = [T(760, 820, .7)]                          # kelp
D_ALL = [T(640, 840, .62)]                         # deep: the small hole
H_ALL = [MR(*ROCK), T(780, 680, .55)]              # shore_eve: Milo's little rock
L_IN = [T(TX, TY, .6)]                             # ledgenight / ledgemorn: tucked under the ledge
STAGES = {
    "rainbowreef_eve": R_ALL, "opensea_eve": O_ALL, "kelp": K_ALL, "deep": D_ALL, "shore_eve": H_ALL, "ledgenight": L_IN, "ledgemorn": L_IN,
    "shore_night": [MR(*ROCK)], "rainbowreef": [MR(), TU(1060, 462)], "paper_sea": [("tula", "turtle_up", 800, N.BWL + 203, .7)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
SFE = lambda: prop("sf", N.sea_front_eve, 960, WL)
SF = lambda: prop("sf", N.sea_front, 960, WL)
LIP = lambda: prop("lp", A.lip, A.HOLLOW[0], A.HOLLOW[1], 1.0)
LIPM = lambda: prop("lp", A.lip_morn, A.HOLLOW[0], A.HOLLOW[1], 1.0)
ZZ = lambda hidden=True, x=TX + 190, y=TY - 190: prop("zz", N.zzz, x, y, .8, hidden)
HOLE = lambda: prop("hl", A.smallhole, 1240, 875, 1.0)
CUR = lambda x=700, y=640: prop("cu", A.current, x, y, 1.0, True)
CROWD = lambda: prop("rf", A24.reeffish, 780, 520, 1.7)
HEART = lambda: prop("ht", A16.slow_heart, 960, 560, 1.0)
CLOCK = lambda: prop("ck", A16.big_clock, 1500, 360, .8)
PUFF = lambda x, y: prop("pf", A16.nose_puff, x, y, 1.0, True)

SWIM = lambda at, dx, d=2.0, dy=0: ("to", at, "#{p}tula_w", {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, "Tula swims")
PADDLE = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
BOB = lambda at, who="tula", n=5, dy=14: ("to", at, "#{p}%s" % who, {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
RISE = lambda at=0.1, y=462, d=1.3: ("to", at, "#{p}tula_w", {"y": y, "duration": d, "ease": "power2.out"}, "Tula comes up")
YAWN = lambda at: ("to", at, "#{p}tula-jaw", {"opacity": 1, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": .8}, "Tula yawns")
SHUT = lambda at: ("asleep", at, "tula")      # the engine's own: the lids stay shut and the idle blinks stop (a plain lid tween was undone by the blinks, frames r1)
OPEN = lambda at: ("fromto", at, "#{p}tula-eye-lid", {"opacity": 1}, {"opacity": 0, "duration": .5}, "Tula opens her eyes")
DRIFT = lambda at, n=3: ("to", at, "#{p}tula_w", {"x": "+=70", "y": "-=16", "duration": 1.1, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the water rocks Tula along")
FLOW = lambda at: ("fromto", at, "#{p}cu-c0,#{p}cu-c1,#{p}cu-c2,#{p}cu-c3", {"x": -120}, {"x": 160, "duration": 2.4, "repeat": 2, "stagger": .2, "ease": "none"}, "the water flows")
CROSS = lambda at, d=4.0: ("fromto", at, "#{p}rf", {"x": 900}, {"x": -300, "duration": d, "ease": "none"}, "a crowd of little fish zips by")
WIGGLE = lambda at, n=9: ("to", at, ",".join("#{p}rf-f%d" % k for k in range(6)), {"y": "+=22", "duration": .45, "yoyo": True, "repeat": n, "stagger": .1, "ease": "sine.inOut"}, "")
BEAT = lambda at: ("to", at, "#{p}ht-h", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3, "repeatDelay": 1.6}, "the heart beats, slowly")
DOT = lambda at, d=4.4: ("fromto", at, "#{p}ht-dot", {"x": 0}, {"x": 1200, "duration": d, "ease": "none"}, "the dot travels along the slow heartbeat")
SPIN = lambda at, d=3.0: ("to", at, "#{p}ck-min", {"rotation": 720, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, "the clock's hand goes round and round")
FLOATZ = lambda at: ("fromto", at, "#{p}zz", {"opacity": 0, "y": 20}, {"opacity": 1, "y": -20, "duration": 1.2, "ease": "sine.out"}, "Z's float up")
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 560, 1900)
TH = lambda place, st, w=1000, dx=-150, dy=60: C(place, "tula", "head", max(w, 940), dx, dy, stage=st)        # Tula's face
TV = lambda place, st, h=1150, dx=-120, dy=60: V(place, "tula", "head", max(h, 1080), dx, dy, stage=st)
MH = lambda place, st, w=700: C(place, "milo", "body", w, -60, 30, stage=st)                       # Milo on his rock
MV = lambda place, st, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
LC = (1220, 820, 980); LV = (1240, 840, 1050)       # close on Tula under her ledge
LW = (1080, 700, 1500); LWV = (1120, 740, 1300)     # the rock and its ledge

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "Can a sea turtle breathe under the water? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": ("paper_sea", "No! A sea turtle breathes air, so it comes up to the top for a breath.", "NO!")},
    {"q": "Where did Tula go for a big breath before bed? To the top, or to the sand?", "right": "TOP", "wrong": ["SAND"],
     "rev": ("opensea_eve", "To the top of the sea! Her head popped out, and in came a big breath of air.", "THE TOP!")},
    {"q": "Where did Tula sleep? Under a rock, or up in a tree?", "right": "ROCK", "wrong": ["TREE"],
     "rev": ("ledgenight", "Under a rock! She tucked in, snug and cosy, under her ledge.", "UNDER A ROCK!")},
    {"q": "How does a sleeping sea turtle's heart beat? Slowly, or fast?", "right": "SLOWLY", "wrong": ["FAST"],
     "rev": ("paper_blue", "Slowly! A slow heart saves air, so one breath lasts a long time.", "SLOWLY!")},
    {"q": "Why was the hole in the rock no good for Tula? Too small, or too cold?", "right": "TOO SMALL", "wrong": ["TOO COLD"],
     "rev": ("deep", "Too small! Her big, round shell did not fit.", "TOO SMALL!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Tula asleep under a rock
    S("ledgenight", LC, "How do sea turtles sleep? Shh, look! This one is fast asleep, tucked under a rock, way down under the sea.", q=True, tag="hook: how do sea turtles sleep?",
      pcam=LV, cam2=W(LC, .92), pcam2=W(LV, .94), props=[LIP(), ZZ(False)], fx=[SHUT(0.02), FLOATZ(0.2), FLOATZ("w:asleep,"), BOB(0.1, "tula", 7, 6)],
      words=[("w:Shh,", "SHH!", .3, .3, 1.0, "sun", (.5, .32), .9)]),
    S("shore_night", MH("shore_night", [MR(*ROCK)], 820), "I'm Milo the bluebird! Tonight, my friend Tula shows me how a sea turtle gets ready for bed, under the water.", tag="hook: Milo",
      pcam=MV("shore_night", [MR(*ROCK)]), cam2=MH("shore_night", [MR(*ROCK)], 640), pcam2=MV("shore_night", [MR(*ROCK)], 820),
      fx=[MFLAP("w:Milo", 5), ("hop", "w:Tonight,", "milo"), ("hop", "w:Tula", "milo"), MFLAP("w:shows", 5), ("face", "w:bed,", "milo", "happy"), ("hop", "w:water.", "milo")],
      words=[("w:Milo", "MILO!", .85, .26, .6, "sun", (.5, .32), .7), ("w:Tula", "TULA!", .85, .5, .6, "pill", (.5, .62), .7), ("w:bed,", "BEDTIME!", .3, .62, .8, "sun", (.5, .5), .8)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: sunset at the reef, one big breath
    S("rainbowreef_eve", WIDE, "The sun is going down over the reef. Tula has been swimming and munching seagrass all day long, and now she gives a big, slow yawn.", part=1, trans="iris", tag="sunset: a big yawn",
      actors=[MR(), T(420, 700)], pcam=(860, 600, 1300), cam2=(960, 560, 1800), pcam2=(900, 620, 1240),
      fx=[SWIM(0.1, 400, 4.0), PADDLE(0.1, 9), MFLAP("w:reef.", 4), ("face", "w:munching", "tula", "happy"), ("nod", "w:long,", "tula"), ("face", "w:yawn.", "tula", "sleepy"), YAWN("w:yawn.")],
      words=[("w:sun", "SUNSET", .3, .62, .7, "sun", (.5, .34), .7), ("w:yawn.", "YAWN!", .62, .3, .9, "sun", (.5, .34), .8)]),
    S("rainbowreef_eve", MH("rainbowreef_eve", R_ALL), "What a big yawn, Tula! Is it bedtime for sea turtles, too? I sleep in my cosy nest, up in a tree.", part=1, tag="Milo: is it bedtime?",
      pcam=MV("rainbowreef_eve", R_ALL), cam2=MH("rainbowreef_eve", R_ALL, 640), pcam2=MV("rainbowreef_eve", R_ALL, 840),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:yawn,", 4), ("face", "w:nest,", "milo", "happy"), ("hop", "w:tree.", "milo")],
      words=[("w:nest,", "A NEST?", .3, .62, .8, "sun", (.5, .32), .8)]),
    S("rainbowreef_eve", TH("rainbowreef_eve", R_ALL), "It's nearly bedtime! But I don't sleep in a tree, Milo. I sleep down here, under the water.", who="tula", part=1, tag="Tula: I sleep under the water",
      pcam=TV("rainbowreef_eve", R_ALL), cam2=TH("rainbowreef_eve", R_ALL, 700), pcam2=TV("rainbowreef_eve", R_ALL, 940),
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:tree,", "tula"), BOB("w:down", "tula", 3, 10)],
      words=[("w:under", "UNDER THE WATER!", .7, .26, .6, "sun", (.5, .32), .6)]),
    S("rainbowreef_eve", MH("rainbowreef_eve", R_ALL), "Under the water? But Tula, you can't breathe under the water!", part=1, tag="Milo: you can't breathe there",
      pcam=MV("rainbowreef_eve", R_ALL), cam2=MH("rainbowreef_eve", R_ALL, 640), pcam2=MV("rainbowreef_eve", R_ALL, 840),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Under", 5), ("hop", "w:breathe", "milo")],
      words=[("w:breathe", "NO AIR?", .3, .62, .9, "sun", (.5, .32), .8)]),
    S("rainbowreef_eve", TH("rainbowreef_eve", R_ALL, 700), "That's true! I'm a reptile, and I breathe air, just like you. So before bed, I always go up for one big breath.", who="tula", part=1, tag="Tula: I breathe air",
      pcam=TV("rainbowreef_eve", R_ALL, 960), cam2=TH("rainbowreef_eve", R_ALL, 640), pcam2=TV("rainbowreef_eve", R_ALL, 900),
      fx=[("face", 0.02, "tula", "happy"), ("nod", "w:true!", "tula"), PADDLE("w:breathe", 3), BOB("w:big", "tula", 3, 12)],
      words=[("w:air,", "BREATHES AIR", .7, .26, .6, "sun", (.5, .32), .6)]),
    S("opensea_eve", (960, 520, 1800), "So up, up, up swims Tula, all the way to the top of the sea, where the water meets the evening sky.", part=1, tag="up to the top",
      actors=[T(560, 900), MF(1380, 220)], pcam=(1040, 540, 1500), cam2=(1000, 480, 1600), pcam2=(1100, 500, 1500),
      props=[SFE()], fx=[SWIM(0.1, 380, 5.0, -380), PADDLE(0.1, 11), ("face", 0.02, "tula", "happy"), MFLAP("w:top", 4)],
      words=[("w:up,:1", "UP, UP, UP!", .3, .3, .7, "sun", (.5, .34), .7), ("w:top", "TO THE TOP!", .3, .62, .8, "sun", (.5, .62), .8)]),
    S("opensea_eve", (1060, 360, 1000), "Pop! Her head comes out of the water, and she takes a big, deep breath of air.", part=1, tag="her head pops out: a breath",
      actors=[TU(1000, 620), MF(1380, 220)], hide=["milo"], pcam=(1080, 380, 1000), cam2=(1080, 360, 920), pcam2=(1090, 370, 940),
      props=[SFE(), PUFF(1190, 210)], fx=[RISE(0.05, 462, 1.0), ("face", 0.02, "tula", "happy"), ("show", "w:deep", "pf"), BOB("w:breath", "tula", 3, 8)],
      words=[("w:Pop!", "POP!", .3, .3, 1.0, "sun", (.5, .32), .9), ("w:breath", "A BIG BREATH!", .7, .7, .6, "pill", (.5, .7), .6)]),
    S("paper_sea", (960, 560, 1700), "Sea turtles can't breathe under the water. They must come up to the top of the sea for air.", part=1, tag="fact: they come up for air",
      pcam=(760, 560, 1700), fx=[BOB(0.2, "tula", 7, 10)],
      words=[("w:can't", "NOT UNDER WATER", .62, .78, .55, "pill", (.5, .64), .6), ("w:air.", "UP FOR AIR!", .7, .2, .8, "sun", (.5, .3), .8)]),
    S("opensea_eve", (1180, 380, 1150), "One big breath, and now you can stay under the water for a long time?", part=1, tag="Milo: a long time?",
      actors=O_UP, pcam=(1180, 420, 1250), cam2=(1200, 320, 1000), pcam2=(1190, 410, 1220),
      props=[SFE()], fx=[("face", 0.02, "milo", "wow"), MFLAP(0.1, 9), BOB(0.2, "tula", 5, 8)],
      words=[("w:long", "A LONG TIME?", .3, .7, .7, "sun", (.5, .58), .7)]),
    S("opensea_eve", (1060, 360, 1000), "A very long time! When I'm resting, one big breath lasts me for hours.", who="tula", part=1, tag="Tula: one breath lasts for hours",
      actors=O_UP, hide=["milo"], pcam=(1080, 380, 1000), cam2=(1070, 360, 920), pcam2=(1090, 370, 940),
      props=[SFE()], fx=[("face", 0.02, "tula", "happy"), ("nod", "w:long", "tula"), BOB("w:hours.", "tula", 3, 8)],
      words=[("w:hours.", "FOR HOURS!", .7, .7, .8, "sun", (.5, .7), .8)]),
    S("paper_blue", (960, 560, 1700), "A resting sea turtle can hold its breath for hours and hours. Round and round goes the clock!", part=1, tag="fact: a resting turtle holds its breath for hours",
      pcam=(960, 560, 1800), props=[prop("ck", A16.big_clock, 960, 600, 1.3)], fx=[SPIN("w:hours", 2.4), SPIN("w:Round", 2.4)],
      words=[("w:breath", "HOLDS ITS BREATH", .5, .2, .7, "sun", (.5, .3), .7), ("w:hours", "HOURS!", .82, .72, .8, "pill", (.5, .63), .8)]),
    S("opensea_eve", (1180, 380, 1150), "Hours? Wow! Then where is your bed, Tula?", part=1, tag="Milo: where is your bed?",
      actors=O_UP, pcam=(1180, 420, 1250), cam2=(1200, 320, 1000), pcam2=(1190, 410, 1220),
      props=[SFE()], fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Wow!", 6), ("face", "w:bed,", "milo", "happy")],
      words=[("w:bed,", "WHERE?", .3, .7, .9, "sun", (.5, .58), .8)]),
    S("opensea_eve", (1060, 360, 1000), "Somewhere quiet and cosy, where I won't float away. Come on, Milo! Let's find it before it gets dark.", who="tula", part=1, tag="Tula: let's find my bed",
      actors=O_UP, hide=["milo"], pcam=(1080, 380, 1000), cam2=(1100, 380, 1100), pcam2=(1100, 380, 1060),
      props=[SFE()], fx=[("face", 0.02, "tula", "happy"), BOB("w:cosy,", "tula", 3, 8), ("to", "w:Let's", "#{p}tula_w", {"y": "+=200", "duration": 1.6, "ease": "power2.in"}, "Tula dives down")],
      words=[("w:cosy,", "QUIET AND COSY", .7, .7, .6, "sun", (.5, .7), .6)]),
    # ---------------------------------------------------------------- PART 2: the search: too drifty, too busy, too small; her own rock
    S("opensea_eve", WIDE, "So down she dives, into the open sea, and Milo flies along above the waves, watching her shell glide below.", part=2, trans="iris", tag="down into the open sea",
      actors=[T(360, 640), MF(760, 240)], pcam=(820, 440, 1450), cam2=(1000, 560, 1760), pcam2=(900, 460, 1450),
      props=[SFE()], fx=[SWIM(0.1, 520, 5.0, 180), PADDLE(0.1, 11), ("fly", "w:Milo", "milo", 1250, 240, 3.0), ("face", 0.02, "tula", "happy")],
      words=[("w:open", "THE OPEN SEA", .62, .3, .7, "sun", (.5, .52), .7)]),
    S("opensea_eve", (760, 720, 1200), "Tula stops to rest, right here in the open water. But the water keeps gently pushing her along, this way, and that way.", part=2, tag="too drifty: the water rocks her",
      actors=O_ALL, hide=["milo"], pcam=(760, 740, 1150), cam2=(820, 700, 960), pcam2=(780, 740, 1100),
      props=[CUR(560, 680)], fx=[("face", 0.02, "tula", "sleepy"), ("nod", "w:rest,", "tula"), ("to", "w:rest,", "#{p}tula", {"rotation": -6, "transformOrigin": "50% 60%", "duration": .5, "yoyo": True, "repeat": 3}, "Tula rocks"), ("show", "w:pushing", "cu"), FLOW("w:pushing"), DRIFT("w:pushing", 3), ("face", "w:that", "tula", "wow")],
      words=[("w:rest,", "REST HERE?", .84, .64, .55, "pill", (.5, .6), .6), ("w:this", "THIS WAY...", .3, .3, .7, "sun", (.5, .32), .7), ("w:that", "THAT WAY!", .74, .3, .7, "sun", (.5, .32), .7)]),
    S("opensea_eve", TH("opensea_eve", O_ALL, 720), "Whoa! Too wobbly. Out here, I just drift along. I need something to tuck under.", who="tula", part=2, tag="Tula: too wobbly",
      pcam=TV("opensea_eve", O_ALL), cam2=TH("opensea_eve", O_ALL, 660), pcam2=TV("opensea_eve", O_ALL, 940),
      props=[CUR(560, 680)], fx=[("face", 0.02, "tula", "wow"), ("show", 0.05, "cu"), FLOW(0.1), DRIFT(0.1, 2), ("face", "w:tuck", "tula", "happy")],
      words=[("w:wobbly.", "TOO WOBBLY!", .76, .26, .8, "sun", (.5, .32), .8)]),
    S("kelp", (860, 600, 1700), "So she swims into the tall kelp forest. Swish! A crowd of little fish zips right past her nose.", part=2, trans="iris", tag="the busy kelp forest",
      actors=[T(300, 820, .7)], pcam=(820, 640, 1400), cam2=(900, 620, 1500), pcam2=(840, 650, 1300),
      props=[CROWD()], fx=[SWIM(0.1, 460, 3.0), PADDLE(0.1, 7), ("fromto", 0.02, "#{p}rf", {"x": 900}, {"x": 900, "duration": .05}, ""), CROSS("w:Swish!", 4.0), WIGGLE(0.1, 13), ("face", "w:zips", "tula", "wow")],
      words=[("w:Swish!", "SWISH!", .7, .3, .9, "sun", (.5, .34), .8)]),
    S("kelp", TH("kelp", K_ALL, 760), "Hee hee! Hello, little fish! But it's much too busy here, and too tickly. I can't rest with everyone zooming by.", who="tula", part=2, tag="Tula: too busy",
      pcam=TV("kelp", K_ALL), cam2=TH("kelp", K_ALL, 700), pcam2=TV("kelp", K_ALL, 940),
      props=[CROWD()], fx=[("face", 0.02, "tula", "happy"), ("fromto", 0.02, "#{p}rf", {"x": 700}, {"x": 700, "duration": .05}, ""), CROSS("w:busy", 3.5), WIGGLE(0.1, 13), ("nod", "w:rest", "tula")],
      words=[("w:busy", "TOO BUSY!", .76, .26, .8, "sun", (.5, .32), .8)]),
    S("deep", (900, 640, 1700), "Deeper down, the water is darker and calm. Tula finds a hole in a rock, and peeks inside.", part=2, trans="iris", tag="the deep water: a hole in a rock",
      actors=[T(300, 840, .62)], pcam=(860, 660, 1400), cam2=(940, 660, 1500), pcam2=(800, 680, 1450),
      props=[HOLE()], fx=[SWIM(0.1, 340, 3.0), PADDLE(0.1, 7), ("face", "w:peeks", "tula", "wow"), BOB("w:peeks", "tula", 3, 8)],
      words=[("w:hole", "A LITTLE HOLE", .7, .26, .7, "sun", (.5, .34), .7)]),
    S("deep", (960, 700, 1250), "Her head would fit. But her big, round shell is much too wide. The hole is far too small.", part=2, tag="too small for her shell",
      actors=D_ALL, pcam=(860, 720, 1500), cam2=(960, 700, 1200), pcam2=(870, 720, 1470),
      props=[HOLE()], fx=[("face", 0.02, "tula", "wow"), SWIM("w:head", 50, .8), SWIM("w:shell", -50, .8), ("nod", "w:small.", "tula")],
      words=[("w:small.", "TOO SMALL!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("deep", TH("deep", D_ALL, 720), "Too small for me! Oh, wait. I know just the place. My own rock, by the sand!", who="tula", part=2, tag="Tula: my own rock",
      pcam=TV("deep", D_ALL), cam2=TH("deep", D_ALL, 660), pcam2=TV("deep", D_ALL, 940),
      props=[HOLE()], fx=[("face", 0.02, "tula", "wow"), ("face", "w:wait.", "tula", "happy"), ("nod", "w:place.", "tula"), BOB("w:rock,", "tula", 3, 10)],
      words=[("w:rock,", "MY ROCK!", .76, .26, .9, "sun", (.5, .32), .8)]),
    S("shore_eve", MH("shore_eve", H_ALL, 760), "Your own rock? Do you go back to the very same spot, every night?", part=2, tag="Milo: the same spot?",
      pcam=MV("shore_eve", H_ALL), cam2=MH("shore_eve", H_ALL, 700), pcam2=MV("shore_eve", H_ALL, 860),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:rock?", 4), ("hop", "w:same", "milo")],
      words=[("w:same", "THE SAME SPOT?", .3, .62, .7, "sun", (.5, .32), .7)]),
    S("shore_eve", (960, 540, 1720), "Night after night! It's my favourite place to sleep. Follow my shell, Milo.", who="tula", part=2, tag="Tula: follow my shell",
      actors=H_ALL, pcam=(1000, 560, 1300), cam2=(980, 540, 1640), pcam2=(1020, 560, 1240),
      props=[SFE()], fx=[("face", 0.02, "tula", "happy"), ("face", 0.02, "milo", "happy"), ("nod", "w:Night", "tula"), SWIM("w:Follow", 260, 2.2), PADDLE("w:Follow", 5), MFLAP("w:Milo.", 4)],
      words=[("w:favourite", "MY FAVOURITE!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("ledgenight", WIDE, "Green sea turtles often go back to rest in the same spot, night after night. And there it is: Tula's big rock.", part=2, trans="iris", tag="fact: the same spot each night",
      actors=[T(260, 820)], pcam=(900, 640, 1500), cam2=(1000, 620, 1700), pcam2=(880, 680, 1600),
      props=[LIP()], fx=[SWIM(0.1, 420, 5.0), PADDLE(0.1, 11), ("face", "w:there", "tula", "happy")],
      words=[("w:same", "THE SAME SPOT", .5, .24, .7, "sun", (.5, .3), .7), ("w:rock.", "HER ROCK!", .8, .42, .7, "pill", (.6, .5), .7)]),
    S("ledgenight", LW, "It has a ledge, like a roof, and a snug space underneath, just the size of a sea turtle.", part=2, tag="the ledge: a roof",
      actors=[T(700, 930)], pcam=(800, 740, 1550), cam2=W(LW, .94), pcam2=(820, 740, 1500),
      props=[LIP()], fx=[("to", "w:ledge,", "#{p}lp", {"scale": 1.04, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the ledge"), ("face", "w:snug", "tula", "happy"), BOB("w:size", "tula", 3, 8)],
      words=[("w:roof,", "LIKE A ROOF", .3, .3, .7, "sun", (.5, .32), .7)]),
    # ---------------------------------------------------------------- PART 3: the night under the ledge, and the morning
    S("ledgenight", LW, "Tula slides under the ledge, and wiggles in, until her shell is snug and tucked under the rock.", part=3, trans="iris", tag="Tula tucks in",
      actors=[T(640, 900)], pcam=LWV, cam2=W(LW, .9), pcam2=W(LWV, .92),
      props=[LIP()], fx=[("to", 0.1, "#{p}tula_w", {"x": TX, "y": TY, "duration": 3.4, "ease": "sine.inOut"}, "Tula slides under the ledge"), PADDLE(0.1, 7),
                         ("to", "w:wiggles", "#{p}tula", {"rotation": 4, "transformOrigin": "50% 80%", "duration": .2, "yoyo": True, "repeat": 5}, "Tula wiggles in"), ("face", "w:snug", "tula", "happy")],
      words=[("w:snug", "SNUG!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("ledgenight", LC, "Ahh. Just right. My rock keeps me cosy, and here I won't drift away.", who="tula", part=3, tag="Tula: just right",
      pcam=LV, cam2=W(LC, .93), pcam2=W(LV, .95), props=[LIP()],
      fx=[("face", 0.02, "tula", "happy"), ("face", "w:cosy,", "tula", "sleepy"), BOB("w:right.", "tula", 3, 6)],
      words=[("w:right.", "JUST RIGHT!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_sea", (960, 560, 1700), "Some sea turtles sleep wedged under rocks and ledges, like Tula. Others rest floating, at the top of the sea.", part=3, tag="fact: under rocks, or at the top",
      pcam=(760, 560, 1700), props=[prop("ts", A.tulasleep, 470, 835, .3), prop("lp", A.lip, 520, 745, .5)], fx=[BOB(0.2, "tula", 9, 10), ("to", "w:wedged", "#{p}lp", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the rock")],
      words=[("w:wedged", "UNDER ROCKS", .7, .78, .6, "pill", (.3, .45), .5), ("w:floating,", "AT THE TOP", .7, .2, .7, "sun", (.5, .3), .7)]),
    S("shore_night", MH("shore_night", [MR(*ROCK)], 760), "Good night, Tula! Sleep well under your rock. I'll rest right up here, on mine.", part=3, tag="Milo: good night",
      pcam=MV("shore_night", [MR(*ROCK)]), cam2=MH("shore_night", [MR(*ROCK)], 700), pcam2=MV("shore_night", [MR(*ROCK)], 860),
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:night,", 4), ("face", "w:rest", "milo", "sleepy")],
      words=[("w:Good", "GOOD NIGHT!", .3, .62, .8, "sun", (.5, .32), .8)]),
    S("ledgenight", LC, "Good night, Milo. See you when the sun comes up!", who="tula", part=3, tag="Tula: good night, Milo",
      pcam=LV, cam2=W(LC, .92), pcam2=W(LV, .94), props=[LIP(), ZZ()],
      fx=[("face", 0.02, "tula", "sleepy"), YAWN("w:Milo."), SHUT("w:up!"), FLOATZ("w:up!")],
      words=[("w:night,", "NIGHT, NIGHT!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper_blue", (960, 600, 1700), "While she sleeps, her heart beats very, very slowly. That saves her air, so one breath lasts a long, long time.", part=3, tag="fact: a slow heart saves air",
      pcam=(960, 560, 1800), props=[HEART()], fx=[BEAT(0.3), DOT(0.3, 4.4), BEAT("w:saves"), DOT("w:saves", 4.4)],
      words=[("w:slowly.", "SLOW, SLOW", .82, .22, .7, "sun", (.5, .3), .7), ("w:saves", "SAVES AIR", .18, .22, .7, "sun", (.5, .74), .7)]),
    S("ledgenight", LW, "The moon shines down into the sea. Tula sleeps on, still and quiet, under her rock.", part=3, tag="Tula sleeps on",
      actors=L_IN, pcam=LWV, cam2=W(LW, .9), pcam2=W(LWV, .92), props=[LIP(), ZZ()],
      fx=[SHUT(0.02), FLOATZ(0.3), FLOATZ("w:quiet,"), BOB(0.1, "tula", 7, 5)],
      words=[("w:quiet,", "SHH...", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("shore_night", (1460, 300, 1200), "Up on his rock, Milo is fast asleep, too. The waves go hush, hush, and the whole sea is quiet.", part=3, tag="Milo asleep on his rock",
      actors=[MR(*ROCK)], pcam=(1500, 360, 1100), cam2=(1480, 300, 1100), pcam2=(1510, 360, 1040),
      fx=[("face", 0.02, "milo", "sleepy"), ("asleep", 0.02, "milo"), ("to", 0.02, "#{p}milo-eyeL-lid,#{p}milo-eyeR-lid", {"opacity": 1, "duration": .3}, "Milo closes his eyes"), ("to", "w:hush,", "#{p}milo", {"y": "+=6", "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Milo breathes softly")],
      words=[("w:hush,", "HUSH, HUSH", .3, .3, .7, "sun", (.5, .6), .7)]),
    S("ledgenight", (900, 560, 1800), "Once in the night, she wakes, swims up for a sleepy breath, and then comes right back down to her rock.", part=3, tag="a sleepy breath in the night",
      actors=L_IN, pcam=(1100, 560, 1500), cam2=(960, 540, 1880), pcam2=(1100, 520, 1600), props=[LIP()],
      fx=[OPEN(0.1), ("to", "w:swims", "#{p}tula_w", {"keyframes": [{"x": TX + 200, "y": 300, "duration": 1.6, "ease": "sine.inOut"}, {"x": TX + 200, "y": 300, "duration": .8},
                                                                    {"x": TX, "y": TY, "duration": 2.2, "ease": "sine.inOut"}]}, "Tula swims up and back"), PADDLE("w:swims", 9), SHUT("w:rock.")],
      words=[("w:sleepy", "A SLEEPY BREATH", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("ledgemorn", LC, "Then the morning light comes shining into the sea. Tula opens her eyes, and stretches her flippers.", part=3, trans="iris", tag="morning: Tula wakes",
      pcam=LV, cam2=W(LC, .9), pcam2=W(LV, .92), props=[LIPM()],
      fx=[SHUT(0.02), OPEN("w:opens"), ("face", "w:opens", "tula", "happy"), PADDLE("w:stretches", 3), YAWN("w:light")],
      words=[("w:morning", "GOOD MORNING!", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("rainbowreef", (1230, 330, 1100), "Up she swims, for a big morning breath, just like last night. Pop! Good morning, Milo!", who="tula", part=3, tag="callback: a big morning breath",
      actors=[MR(), TU(1060, 620)], pcam=(1310, 440, 1480), cam2=(1240, 330, 1000), pcam2=(1310, 430, 1450),
      props=[SF(), PUFF(1250, 210)], fx=[RISE(0.05, 462, 1.2), ("face", 0.02, "tula", "happy"), ("show", "w:Pop!", "pf"), ("face", 0.02, "milo", "happy"), MFLAP("w:Milo!", 4)],
      words=[("w:Pop!", "POP!", .3, .7, .9, "sun", (.35, .56), .8)]),
    S("rainbowreef", MH("rainbowreef", [MR(), TU(1060, 462)], 760), "Good morning, Tula! Did you sleep well, under your rock?", part=3, tag="Milo: did you sleep well?",
      pcam=MV("rainbowreef", [MR(), TU(1060, 462)]), cam2=MH("rainbowreef", [MR(), TU(1060, 462)], 700), pcam2=MV("rainbowreef", [MR(), TU(1060, 462)], 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Tula!", "milo"), MFLAP("w:sleep", 4)],
      words=[("w:sleep", "SLEEP WELL?", .3, .62, .8, "sun", (.5, .32), .8)]),
    S("rainbowreef", (1060, 360, 1000), "I did! One big breath, a cosy rock, and a slow, sleepy heart. That's how a sea turtle sleeps!", who="tula", part=3, tag="Tula: that's how a sea turtle sleeps",
      actors=[MR(), TU(1060, 462)], hide=["milo"], pcam=(1080, 380, 1000), cam2=(1070, 360, 920), pcam2=(1090, 370, 940),
      props=[SF()], fx=[("face", 0.02, "tula", "happy"), ("nod", "w:did!", "tula"), BOB("w:rock,", "tula", 3, 8), BOB("w:sleeps!", "tula", 3, 8)],
      words=[("w:breath,", "BREATH", .24, .5, .6, "pill", (.26, .36), .5), ("w:rock,", "ROCK", .24, .6, .6, "pill", (.26, .42), .5), ("w:heart.", "SLOW HEART", .24, .7, .6, "sun", (.3, .48), .5)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Tula's night?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:night?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper_sea":
        qk = dict(cam=(960, 560, 1900), pcam=(760, 560, 1800), fx=[])
        rk = dict(cam=(960, 560, 1700), pcam=(760, 560, 1700), fx=[BOB(0.3, "tula", 5, 10)])
    elif place == "paper_blue":
        qk = dict(cam=(960, 600, 1900), pcam=(960, 600, 1900), props=[HEART()], fx=[])
        rk = dict(cam=(960, 620, 1700), pcam=(960, 580, 1800), props=[HEART()], fx=[BEAT(0.3), DOT(0.3, 4.0)])
    elif place == "ledgenight":
        qk = dict(cam=LW, pcam=LWV, actors=L_IN, props=[LIP()], fx=[SHUT(0.02)])
        rk = dict(cam=LC, pcam=LV, actors=L_IN, props=[LIP(), ZZ(False)], fx=[SHUT(0.02), FLOATZ(0.3)])
    elif place == "deep":
        qk = dict(cam=(980, 640, 1500), pcam=(980, 680, 1400), actors=D_ALL, props=[HOLE()], fx=[])
        rk = dict(cam=(1000, 700, 1100), pcam=(1000, 720, 1080), actors=D_ALL, props=[HOLE()], fx=[SWIM(0.3, 50, .8), SWIM(1.4, -50, .8)])
    else:   # opensea_eve: Tula's head out of the water
        qk = dict(cam=(1060, 400, 1500), pcam=(1080, 420, 1300), actors=O_UP, hide=["milo"], props=[SFE()], fx=[])
        rk = dict(cam=(1060, 360, 1000), pcam=(1080, 380, 1000), actors=[TU(1000, 620), MF(1380, 220)], hide=["milo"], props=[SFE(), PUFF(1190, 210)],
                  fx=[RISE(0.1, 462, 1.0), ("show", 1.0, "pf")])
    QUIZ.append(S(place, qk.pop("cam"), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, **{k: v for k, v in qk.items() if k != "fx"},
                  fx=qk["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rk.pop("cam"), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", **{k: v for k, v in rk.items() if k != "fx"},
                  fx=rk["fx"], words=[(f"w:{line.split()[0]}", word, *((.8, .3) if place == "paper_blue" else (.5, .2) if place.startswith("paper") else (.3, .3)), .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("rainbowreef", (1240, 330, 1300), "Sleep well tonight, Tula, under your cosy rock! And thank you for showing us your bedtime.", tag="goodbye Tula",
      actors=[MR(), TU(1060, 462)], pcam=(1300, 380, 1100), cam2=(1240, 330, 1200),
      props=[SF()], fx=[("face", 0.02, "tula", "happy"), ("face", 0.02, "milo", "happy"), ("hop", "w:Tula,", "milo"), BOB("w:thank", "tula", 3, 8), MFLAP("w:bedtime.", 4)],
      words=[("w:Sleep", "SLEEP WELL!", .32, .24, .8, "sun", (.4, .34), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep51_short1", "title": "Why Does a Sea Turtle Swim Up Before Bed?", "band": ("SWIM UP", "FOR BED?"), "thumb_text": "BIG BREATH!", "part": 1,
     "extra_first": [S("opensea_eve", (1060, 360, 1000), "Why does this sea turtle swim all the way up to the top, right before bed?", part=1, q=True, tag="hook: why swim up before bed?",
                       actors=[TU(1000, 620), MF(1380, 220)], hide=["milo"], pcam=(1080, 380, 1000), cam2=(1080, 360, 920), pcam2=(1090, 370, 940),
                       props=[SFE()], fx=[RISE(0.1, 462, 1.6), ("face", 0.02, "tula", "happy"), BOB("w:top,", "tula", 3, 8)],
                       words=[("w:bed?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep51_short2", "title": "Where Can a Sea Turtle Find a Bed?", "band": ("WHERE'S", "HER BED?"), "thumb_text": "TOO SMALL!", "part": 2,
     "extra_first": [S("opensea_eve", (760, 720, 1200), "Where can a sea turtle find a bed, way out in the big, wide sea?", part=2, q=True, tag="hook: where is a bed?",
                       actors=O_ALL, hide=["milo"], pcam=(760, 740, 1150), cam2=(800, 720, 1100), pcam2=(780, 740, 1100),
                       props=[CUR(560, 680)], fx=[("face", 0.02, "tula", "wow"), ("show", 0.05, "cu"), FLOW(0.1), DRIFT(0.1, 2)],
                       words=[("w:bed,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep51_short3", "title": "How Does a Sea Turtle Sleep Under a Rock?", "band": ("ASLEEP UNDER", "A ROCK?"), "thumb_text": "SNUG!", "part": 3,
     "extra_first": [S("ledgenight", LC, "How can a sea turtle sleep under a rock, way down under the water?", part=3, q=True, tag="hook: asleep under a rock?",
                       pcam=LV, cam2=W(LC, .92), pcam2=W(LV, .94), props=[LIP(), ZZ(False)], fx=[SHUT(0.02), FLOATZ(0.2), BOB(0.1, "tula", 5, 6)],
                       words=[("w:rock,", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep51": {"place": "ledgenight", "cam": (1240, 820, 900), "actors": [], "props": [(A.tulasleep, TX, TY, .6), (A.lip, A.HOLLOW[0], A.HOLLOW[1], 1.0), (N.zzz, TX + 230, TY - 230, .75)],
                "words": [("ZZZ!", 560, 250, 200, "sun", -5)]},
    "zc_ep51_short1": {"place": "opensea_eve", "cam": (1060, 400, 760), "actors": [], "props": [(N.turtle_up, 1000, 462, .58), (N.sea_front_eve, 960, WL, 1.0), (A16.nose_puff, 1190, 210, 1.0)],
                       "words": [("BIG BREATH!", 540, 1640, 150, "sun")]},
    "zc_ep51_short2": {"place": "deep", "cam": (1080, 720, 1150), "actors": [], "props": [(art2.turtle, 900, 840, .62), (A.smallhole, 1300, 875, 1.0)],
                       "words": [("TOO SMALL!", 540, 1640, 160, "sun")]},
    "zc_ep51_short3": {"place": "ledgenight", "cam": (1220, 820, 900), "actors": [], "props": [(A.tulasleep, TX, TY, .6), (A.lip, A.HOLLOW[0], A.HOLLOW[1], 1.0)],
                       "words": [("SNUG!", 540, 1640, 200, "sun")]},
}
