"""za_ep74 - Milo's Zoo Adventures: "Who Is Weaving a Basket in the Tree?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Milo the bluebird, Mama (art2 "elephant", no voice) and a yellow weaver bird (a new drawing, no voice:
he only weaves, flaps and sings, shown as notes). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without
stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING",
"MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments). The first frame shows
the promise: a green woven ball hanging upside down from a thin branch, a blade of grass zipping up into it.

The story: Tumble picks long grass for a soft bed for Mama's nap (goal), BUT strand by strand his pile under the thorn tree vanishes up into
the branches, where a green ball is growing. SO he stretches his trunk up, on tiptoe, BUT the branch is too high (obstacle 1: too high). SO
Milo flies up to peek, BUT the twig is so thin that the breeze bounces it, boing, and he cannot land (obstacle 2: too wobbly). SO Tumble
tries to make Mama's bed alone, rolling the grass up, BUT it will not hold together and falls apart in a flat heap (obstacle 3: will not hold).
Low moment by the heap (a little sad, never crying; Milo comes close). Tumble's own idea: whoever is up there knows how to make grass hold
together; he will stop guarding his grass and offer the longest blade, holding still. Down zips a little yellow bird: a weaver bird. Facts
as he shows them. Tumble copies the bird's over-and-under and knots with his trunk; Milo tucks the ends. Tumble SAYS the rhyme, the tune on
instruments. Evening: Mama comes to the thorn tree and tries the bed; zip, a blade goes up into the tree, just like this morning (the
callback): Tumble left a little pile of the longest grass for his friend; the weaver hangs upside down under his finished nest and sings.
Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying, trapped or chased; nobody touches the nest.
Changed from the premise: the bird does not "show the friends how to finish Mama's bed" by teaching; they watch him and copy. "In many kinds
the male hangs upside down to BUILD" is not said: the pages read today say the male hangs upside down under the FINISHED nest to show it off.
"The nest hangs from a thin branch" is not said as a fact (no page read says "thin"); the thin bouncing twig is the story's.

FACTS, read at the source on Dec 22 2026, about 8:00 PM ET (pages found by a web search and read by the session's page reader, which quoted
them verbatim, each under 125 characters):
 [LAZ]  Los Angeles Zoo, Black-Headed Weaver (stored copy Dec 22 2026): "crafted from hundreds of blades of grass, reeds, or palm fronds";
        "the male ties knots with his feet and beak to make the structure more secure"; "Only male birds construct nests"; "The nest hangs from
        a tree branch with an entrance at the bottom"; "Once the nest is completed, the male hangs upside-down beneath it and displays,
        singing and flapping."; "the males are brightly colored, with black heads, bright yellow bodies,"; "They live in colonies, so a
        hundred nests may dangle from a single tree."; "Seeds and insects"
 [DW]   Discover Wildlife, How do southern masked weavers weave their nests? (stored copy Dec 22 2026): "knots a long, thin blade of grass
        around it (no easy task when using just your beak and feet)."; "the male advertises the residence to potential mates with fluttering
        wings and song"
 [MAR]  Marwell Zoo, Village weaver: "Males weave intricate nests, which are the shape of a ball with a spout-like entrance at the bottom.";
        "sometimes with more than 200 nests in one tree"
 [AUD]  Audubon, A Weaverbird at Work (2015): "the golden-colored male fashions a nest of palm fronds, tall grasses, and miscellaneous fibers";
        "Often seen hanging upside down and fluttering his wings in courtship display"
 [NM]   Peggy Notebaert Nature Museum, Weaving like a weaverbird: "weaverbirds intentionally tie knots and weave grasses."; "Using their beaks
        and feet, birds are able to create ornate and fully functional nests."; "The male weaverbird builds his nest"
 [LON]  Londolozi blog, Weaving wizardry (Oct 17 2022): "The material used for weaving is grass, stripped palm leaves or reeds"; "Male Village
        Weaver hangs upside down in order to display, through song and flapping wings, to any passing females"
 [DM]   Drayton Manor, Village weaver: "A bright yellow bird known for weaving intricate, hanging nests from grass and leaves!"; "They nest in
        large groups and can have up to 200 nests in one tree."
 Said as facts: a weaver bird weaves his nest out of long blades of grass [LAZ, DW, AUD, NM, LON, DM]; he ties knots with his beak and his feet
 [LAZ, DW, NM]; the boy weaver birds build the nests [LAZ, MAR, AUD, NM, LON]; this one is bright yellow [LAZ, DM; drawn with the black head
 of LAZ's black-headed weaver]; the nest's door is at the bottom [LAZ, MAR]; when the nest is finished he hangs upside down under it, flapping
 and singing, to show it off [LAZ, LON, AUD, DW]; weaver birds live together, and a hundred nests can hang from one tree [LAZ, MAR, DM].
 NOT said: why the door is at the bottom (one page names snakes: left out, no danger in the story); that a female may make him pull it apart
 and build again; what they eat (not shown); that the nest hangs from a thin branch.
 The story's own, said by no page: that the bird takes Tumble's grass, that a weaver comes down to take a blade from a trunk, that an elephant
 makes a grass bed.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep74 as A           # the weaver bird, the nest on its thin branch, the grass, the bed; thorntree / thorntree_eve / thorntop
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

GND = 925
FEET = {"savanna", "thorntree", "thorntree_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Tumble's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep55's helper)."""
    if place not in FEET or "tumble" in (kw.get("hide") or ()): return cam, kw
    cl = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "tumble"]
    if not cl: return cam, kw
    fy = cl[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep62's helper). Feet above the caption band first."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep74", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Who Is Weaving a Basket in the Tree?", "thumb_text": "KNOT, KNOT!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is weaving a basket in the tree? Tumble the baby elephant is picking long, soft grass to make Mama a cosy bed, but "
                      "piece by piece his grass keeps zipping up into the thorn tree, where a round green basket is growing. The branch is too "
                      "high for his trunk, the twig is too bouncy for Milo to land on, and Tumble's own bed just falls apart! Then Tumble has "
                      "a kind idea. A gentle savanna story for ages 2-6 about watching, sharing and trying again, with a little tune and a quiz "
                      "at the end.\n"
                      "Kids see that a weaver bird weaves his nest out of long blades of grass, that he ties knots with his beak and his feet, "
                      "that the boy weaver birds build the nests, that the nest's door is at the bottom, that he hangs upside down under his "
                      "finished nest, flapping and singing, to show it off, and that weaver birds live together, with many nests in one tree.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nLos Angeles Zoo (Black-Headed Weaver); Discover Wildlife (How do southern masked weavers "
                      "weave their nests?); Marwell Zoo (Village weaver); Audubon (A Weaverbird at Work); Peggy Notebaert Nature Museum "
                      "(Weaving like a weaverbird); Londolozi (Weaving wizardry); Drayton Manor (Village weaver)."),
      "tags": ["weaver bird", "weaver bird for kids", "weaver bird nest", "bird nest for kids", "how birds build nests", "birds for kids",
               "baby elephant", "elephant cartoon", "savanna animals for kids", "safari animals for kids", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)          # Milo flying
MA = lambda x, y=GND, s=.9, f=True: ("mama", "elephant", x, y, s, f)     # Mama (faces left, towards Tumble)
TX = 580                                                                 # Tumble under the nest
STAGES = {
    "savanna": [TU(620), MI(1200, 470)],
    "thorntree": [TU(TX), MI(1300, 520)],
    "thorntop": [MI(1500, 520)],
    "thorntree_eve": [TU(TX), MI(1300, 520), MA(1500)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920); WIDE2 = (1000, 570, 1760)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

EAR = "250 -590"
FLAPE = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
LOOK = lambda at, a, who="tumble": ("lookat", at, who, a)
WALK = lambda at, dx, d: ("walk", at, "tumble", dx, d)
TRUNK = lambda at, deg, d=.5: ("trunk", at, "tumble", deg, d)

# ---------------------------------------------------------------- the nest, the bird, the grass
NX, NY = 1160, 120                         # the nest's branch leaves the crown here ("thorntree"): the ball's middle (860, 240), its door (842, 382)
BALL = (NX - 300, NY + 120); DOOR = (NX - 318, NY + 262)
TIP = (932, 484)                           # Tumble's trunk tip at full stretch (trunk -120, Tumble at TX): well under the ball
NEST = lambda x=NX, y=NY, s=1.0, pid="ns", full=True: prop(pid, lambda q: A.nest(q, full), x, y, s)
WB = lambda x, y, s=.5, pid="wb", up=False, carry=False, hidden=False, flip=False: prop(pid, lambda q: A.weaver(q, up, carry, flip), x, y, s, hidden)
BD = lambda x, y, s=.8, pid="bd", hidden=False: prop(pid, A.blade, x, y, s, hidden)
HEAP = lambda x, y=GND + 30, s=.9, pid="hp": prop(pid, A.heap, x, y, s)
BED = lambda x, y=GND + 40, s=.9, pid="bed", hidden=False: prop(pid, A.bed, x, y, s, hidden)
# up in the tree ("thorntop"): the nest at scale 2, its branch from the right edge; the ball's middle (1100, 440), its door (1064, 724)
TNX, TNY, TNS = 1700, 200, 2.0
TBALL = (TNX - 600, TNY + 240)

MOVE = lambda at, pid, x, y, d, ease="power2.inOut", what="", rot=None: ("to", at, "#{p}%s_w" % pid, dict({"x": x, "y": y, "duration": d, "ease": ease}, **({"rotation": rot} if rot is not None else {})), what)
ZIP = lambda at, pid="bd", x=BALL[0] - 40, y=BALL[1] + 40, d=1.1, what="zip! a blade of grass goes up into the tree": [MOVE(at, pid, x, y, d, "power2.in", what, -50), ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .2, "delay": d - .15}, "")]
BOUNCE = lambda at, pid="ns", n=4, a=5, d=.32: ("to", at, "#{p}%s-twig" % pid, {"rotation": a, "svgOrigin": "0 0", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the thin branch bounces")
JIGGLE = lambda at, pid="ns", n=3: ("to", at, "#{p}%s-ball" % pid, {"rotation": 3, "svgOrigin": "-300 30", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the green ball jiggles: somebody is inside")
STRAND = lambda at, pid="ns": ("fromto", at, "#{p}%s-strand" % pid, {"opacity": 0}, {"opacity": 1, "duration": .3}, "a fresh strand of grass is woven in")
DOORR = lambda at, pid="ns", n=2: ("fromto", at, "#{p}%s-door" % pid, {"opacity": 0, "scale": .7, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1.1, "duration": .5, "yoyo": True, "repeat": 2 * n - 1}, "a ring round the door at the bottom")
WFLAP = lambda at, pid="wb", n=6, d=.09: ("to", at, "#{p}%s-wing" % pid, {"rotation": -38, "svgOrigin": "-10 -70", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the weaver flaps his wings")
TUG = lambda at, pid="wb", n=3: ("to", at, "#{p}%s-head" % pid, {"rotation": 18, "svgOrigin": "30 -80", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "he tugs the grass with his beak")
CARRY = lambda at, pid="wb", on=True: ("to", at, "#{p}%s-carry" % pid, {"opacity": 1 if on else 0, "duration": .1}, "he holds the grass in his beak" if on else "")
WSING = lambda at, pid="wb", n=2: ("fromto", at, "#{p}%s-sing" % pid, {"opacity": 0, "y": 20}, {"opacity": 1, "y": -10, "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.out"}, "he sings: notes above him")
HOPB = lambda at, pid="wb", n=2: ("to", at, "#{p}%s-body" % pid, {"y": -14, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.out"}, "the weaver hops")
PILE = lambda at, what, pid="hp": [("to", at, "#{p}%s-%s" % (pid, k), {"opacity": 1 if k == what else 0, "duration": .35}, f"the grass: {what}" if k == what else "") for k in ("pile", "roll", "mess")]
TIPTOE = lambda at, d=1.0: ("to", at, "#{p}tumble_w", {"y": "-=14", "duration": d / 2, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "Tumble stands on tiptoe")
KNOTS = lambda at, pid="bed", gap=.5: [("fromto", at, "#{p}%s-k%d" % (pid, k), {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "duration": .3, "delay": gap * k, "ease": "back.out(2)"}, "a knot is tied" if k == 0 else "") for k in range(4)]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are chord tones over C G F C (bar by bar: E G C G | B D G | F A C A | G E C), checked by listen.py before the render.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # over, under, loop and pull, tie a knot and make it full (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # strand by strand and knot by knot, the cosiest bed that Mama's got (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Over, under, loop and pull! Tie a knot, and make it full! Strand by strand, and knot by knot, the cosiest bed that Mama's got!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What did the weaver bird make his nest out of? Grass, or stones?", "right": "GRASS", "wrong": ["STONES"],
     "rev": ("Grass! Long, soft blades of grass, woven round and round.", "GRASS!")},
    {"q": "What does a weaver bird tie knots with? His beak, or his tail?", "right": "BEAK", "wrong": ["TAIL"],
     "rev": ("His beak! And his feet help too. Tug, tug, knot!", "BEAK!")},
    {"q": "Where is the door of a weaver bird's nest? At the bottom, or on top?", "right": "BOTTOM", "wrong": ["TOP"],
     "rev": ("At the bottom! He pops in from underneath.", "AT THE BOTTOM!")},
    {"q": "What color was the weaver bird who built the nest? Yellow, or purple?", "right": "YELLOW", "wrong": ["PURPLE"],
     "rev": ("Yellow! Bright yellow, like the morning sun.", "YELLOW!")},
    {"q": "How does he show off his finished nest? Hanging upside down, or digging a hole?", "right": "UPSIDE DOWN", "wrong": ["DIGGING"],
     "rev": ("Upside down! Flapping and singing, under his nest.", "UPSIDE DOWN!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

UNDER = [TU(TX), MI(300, 520)]                 # Tumble under the nest, Milo behind him
PICK = [TU(620), MI(1200, 470)]
WB_TOP = lambda **k: WB(TBALL[0] + 330, TBALL[1] + 60, 1.4, flip=True, **k)    # the weaver clinging to the side of his nest, facing it, up in the tree, close
WB_HANG = lambda pid="wu": WB(TBALL[0] + 110, TBALL[1] + 185, 1.3, pid, up=True)   # hanging upside down under his nest, up in the tree, close
HANG = lambda pid="wu": WB(BALL[0] + 50, BALL[1] + 90, .5, pid, up=True)          # hanging upside down under his nest ("thorntree")
NCAM = (BALL[0] + 60, BALL[1] + 60, 900)                                  # the nest from below, close
TCAM = (TBALL[0] + 80, TBALL[1] + 60, 1500)                               # up in the tree: the nest and the weaver

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the green ball on its thin branch; a blade of grass zips up into it
    S("thorntree", NCAM, "Who is weaving a basket in the tree? Zip! Up goes a long piece of grass. Swish, tug, and in it goes!", q=True, beat="hook", tag="hook: the green basket in the tree",
      cam2=(NCAM[0], NCAM[1], 800), actors=UNDER, hide=["tumble", "milo"], props=[NEST(), BD(BALL[0] - 40, BALL[1] + 420, .8)],
      fx=[*ZIP(0.1, d=1.4), JIGGLE(1.4, n=4), BOUNCE(0.02, n=6, a=2, d=.5), STRAND("w:Swish,"), JIGGLE("w:tug,", n=4)],
      words=[("w:weaving", "WHO?", .78, .3, .9, "sun"), ("w:Zip!", "ZIP!", .78, .5, .7, "pill"), ("w:tug,", "TUG!", .3, .66, .6, "pill")]),
    S("thorntree", MB("thorntree", 820, stage=[TU(TX), MI(1300, 520)]), "I'm Milo the bluebird. And that grass belongs to my best friend, Tumble!", beat="hook", tag="hook: Milo",
      actors=[TU(TX), MI(1300, 520)], hide=["tumble"],
      fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("flap", "w:grass", "milo", 4), ("face", "w:friend,", "milo", "happy"), ("hop", "w:Tumble!", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .8, "sun"), ("w:Tumble!", "TUMBLE'S GRASS!", .3, .46, .46, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL: grass for Mama's soft bed; but it zips up into the tree
    S("savanna", WIDE, "This morning, Tumble the baby elephant was pulling up long, soft grass with his trunk, to make Mama a cosy bed for her nap.", trans="iris", beat="goal", tag="Tumble picks long grass",
      cam2=WIDE2, actors=[TU(260), MI(700, 420)], props=[HEAP(1060, s=.7)],
      fx=[("face", 0.02, "tumble", "happy"), WALK(0.05, 360, 3.4), ("fly", 0.1, "milo", 1100, 400, 3.6), TRUNK("w:pulling", -40, .5), TRUNK("w:grass", 10, .5), TRUNK("w:trunk,", -40, .5),
          ("hop", "w:Mama", "tumble"), FLAPE("w:cosy", 5), TRUNK("w:nap.", 0, .5)],
      words=[("w:grass", "LONG GRASS", .78, .26, .55, "pill"), ("w:cosy", "A BED FOR MAMA!", .78, .42, .46, "sun")]),
    S("savanna", TH("savanna", stage=[TU(620)]), "Mama always makes me feel cosy. So today, I'll make something cosy for her!", who="tumble", beat="goal", tag="Tumble: something cosy for Mama",
      actors=[TU(620)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.2, -6), FLAPE("w:cosy.", 5), ("nod", "w:today,", "tumble"), ("hop", "w:her!", "tumble")],
      words=[("w:today,", "FOR MAMA!", .74, .3, .6, "sun")]),
    S("thorntree", WIDE, "So Tumble leaves his pile under the thorn tree, and goes back for one more trunkful. But a long piece of grass is zipping up, up, up into the branches!", trans="iris", beat="goal", tag="the grass zips up into the tree",
      cam2=WIDE2, actors=[TU(TX, f=True), MI(560, 520)], props=[HEAP(TX + 400), NEST(), BD(TX + 400, GND - 10, .8)],
      fx=[("face", 0.02, "tumble", "happy"), WALK("w:goes", -140, 2.0), ("fly", "w:goes", "milo", 420, 540, 2.4), *ZIP("w:zipping", d=1.6), JIGGLE("w:branches!", n=3),
          ("face", "w:zipping", "milo", "wow")],
      words=[("w:pile", "THE PILE", .5, .62, .5, "pill"), ("w:zipping", "ZIP!", .7, .28, .8, "sun")]),
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "Hey! That's Mama's grass! Who's up there, taking it away?", who="tumble", beat="goal", tag="Tumble: who's taking it?",
      actors=[TU(TX)], hide=["milo"], props=[HEAP(TX + 400)],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.02, -26), FLAPE("w:Hey!", 5), ("face", "w:Who's", "tumble", "happy"), LOOK("w:taking", -34)],
      words=[("w:Hey!", "HEY!", .74, .3, .8, "sun"), ("w:up", "WHO?", .74, .46, .7, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: too high: his trunk can't reach
    S("thorntree", (880, 540, 1900), "So Tumble stretches his trunk up, as high as it can go. He even stands on his tiptoes. But the branch is higher still.", beat="obstacle1", tag="the trunk stretches up: too high",
      cam2=(880, 540, 1760), actors=[TU(TX)], hide=["milo"], props=[NEST()],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.1, -26), TRUNK("w:stretches", -120, 1.2), TIPTOE("w:tiptoes.", 1.4), JIGGLE("w:higher", n=3), ("face", "w:higher", "tumble", "wow")],
      words=[("w:stretches", "STRETCH!", .72, .3, .6, "pill"), ("w:higher", "TOO HIGH!", .72, .46, .7, "sun")]),
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "My trunk is long, but that branch is longer. Milo, you can fly! Can you see who it is?", who="tumble", beat="obstacle1", tag="Tumble: Milo, you can fly",
      actors=[TU(TX)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "sad"), TRUNK(0.02, -60, .02), TRUNK(0.3, 0, .8), LOOK(0.2, -16), ("face", "w:fly!", "tumble", "happy"), FLAPE("w:fly!", 5), LOOK("w:who", -26)],
      words=[("w:longer.", "LONGER!", .74, .26, .6, "pill"), ("w:fly!", "FLY UP, MILO!", .74, .42, .5, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: too wobbly: the thin twig bounces in the breeze
    S("thorntree", (900, 400, 1300), "So Milo flaps up, up, to the very thin twig where the green ball hangs. But a breeze blows, whoosh, and the twig bounces, boing, boing! There's nowhere to land.", trans="cut", beat="obstacle2", tag="the thin twig bounces: nowhere to land",
      cam2=(900, 400, 1180), actors=[TU(TX), MI(500, 700)], hide=["tumble"], props=[NEST()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.05, "milo", 760, 330, 2.4), ("flap", "w:thin", "milo", 3), JIGGLE("w:ball", n=3), BOUNCE("w:breeze", n=2, a=2, d=.3), BOUNCE("w:whoosh,", n=6, a=7, d=.26), ("fly", "w:boing,:1", "milo", 640, 250, .6), ("fly", "w:boing,:2", "milo", 760, 300, .6),
          ("face", "w:nowhere", "milo", "wow"), ("fly", "w:land.", "milo", 520, 360, 1.0)],
      words=[("w:whoosh,", "WHOOSH!", .76, .3, .6, "pill"), ("w:boing,:1", "BOING, BOING!", .76, .46, .5, "sun")]),
    S("thorntop", (1100, 480, 1600), "Up close, Milo sees a round green ball, woven from grass, hanging upside down. Something wiggles inside. But it swings and spins in the breeze, much too fast to peek in.", trans="iris", beat="obstacle2", tag="up close: the ball swings too fast",
      cam2=(1100, 480, 1440), actors=[MI(400, 560, .7)], props=[NEST(TNX, TNY, TNS)],
      fx=[("face", 0.02, "milo", "wow"), ("fly", 0.1, "milo", 480, 520, 2.0), JIGGLE("w:wiggles", n=5), BOUNCE("w:swings", n=6, a=6, d=.28), ("flap", "w:spins", "milo", 4)],
      words=[("w:woven", "WOVEN GRASS", .84, .5, .5, "pill"), ("w:wiggles", "WIGGLE!", .84, .64, .6, "sun"), ("w:fast", "TOO WOBBLY!", .3, .36, .5, "pill")]),
    S("thorntree", MB("thorntree", 800, stage=[TU(TX), MI(1300, 520)]), "It's a basket, Tumble, a basket made of your grass! But the twig is far too bouncy for me.", beat="obstacle2", tag="Milo: far too bouncy for me",
      actors=[TU(TX), MI(1300, 520)], hide=["tumble"],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.02, "milo", 1300, 560, .8), ("hop", "w:basket,:1", "milo"), ("face", "w:bouncy", "milo", "sad"), ("flap", "w:me.", "milo", 3)],
      words=[("w:basket,:1", "A BASKET!", .3, .3, .7, "sun"), ("w:bouncy", "TOO BOUNCY!", .3, .46, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: will not hold: Tumble's own bed falls apart
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "Then I'll make Mama's bed all by myself! I'll roll my grass up round and tight, like that basket.", who="tumble", beat="obstacle3", tag="Tumble: I'll make it by myself",
      actors=[TU(TX)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.1, 6), FLAPE("w:myself!", 5), ("nod", "w:roll", "tumble"), ("hop", "w:basket.", "tumble")],
      words=[("w:myself!", "BY MYSELF!", .74, .3, .6, "sun")]),
    S("thorntree", (1000, 760, 1300), "So Tumble pats the grass, and rolls it, and squishes it with his trunk. But the moment he lets go, flump! It all falls apart, into a flat, messy heap.", beat="obstacle3", tag="the grass falls apart: flump",
      cam2=(1000, 770, 1180), actors=[TU(TX), MI(300, 520)], hide=["milo"], props=[HEAP(TX + 400)],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK("w:pats", -30, .3), TRUNK("w:rolls", 6, .4), *PILE("w:rolls", "roll"), TRUNK("w:squishes", -30, .3), TRUNK("w:go,", 0, .4),
          *PILE("w:flump!", "mess"), ("face", "w:flump!", "tumble", "wow"), FLAPE("w:apart,", 3), LOOK("w:heap.", 14)],
      words=[("w:rolls", "ROLL IT!", .78, .26, .6, "pill"), ("w:flump!", "FLUMP!", .78, .42, .8, "sun")]),
    # ------------------------------------------------------------ LOW MOMENT: by the flat heap (a little sad, nobody cries; Milo comes close)
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "Mama's bed is just a flat old pile. I don't know how to make the grass hold together.", who="tumble", beat="low", tag="Tumble: I don't know how",
      actors=[TU(TX)], hide=["milo"], props=[HEAP(TX + 400)],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "sad"), LOOK(0.1, 14), ("to", 0.3, "#{p}tumble-ear", {"rotation": -10, "svgOrigin": EAR, "duration": .8}, "Tumble's ears droop"), ("nod", "w:together.", "tumble")],
      words=[("w:pile.", "ALL FLAT", .74, .3, .6, "pill")]),
    S("thorntree", (700, 600, 1500), "Milo flutters down and lands on Tumble's head. We tried hard, Tumble. But somebody up in that tree knows a way.", beat="low", tag="Milo: somebody knows a way",
      cam2=(700, 600, 1400), actors=[TU(TX), MI(240, 520)], props=[HEAP(TX + 400)],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "sad"), ("face", 0.02, "milo", "happy"), ("fly", "w:flutters", "milo", TX + 190, GND - 380, 1.6), ("hop", "w:tried", "milo"), LOOK("w:somebody", -26), ("face", "w:way.", "tumble", "wow")],
      words=[("w:way.", "A WAY?", .8, .26, .7, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Tumble's own idea: share, hold still, and watch
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "That's it! Whoever is up there knows how to make grass stay together. So I won't hide my grass. I'll give them the longest piece, and keep very still.", who="tumble", beat="solution", tag="Tumble's idea: give the longest piece",
      actors=[TU(TX)], hide=["milo"], props=[HEAP(TX + 400)],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "wow"), LOOK(0.02, -20), FLAPE("w:together.", 5), ("face", "w:give", "tumble", "happy"), ("nod", "w:longest", "tumble"), ("nod", "w:still.", "tumble")],
      words=[("w:give", "SHARE IT!", .74, .26, .6, "sun"), ("w:still.", "KEEP STILL", .74, .42, .55, "pill")]),
    S("thorntree", (880, 540, 1900), "So Tumble holds the longest piece of grass up high, on the tip of his trunk, as still as a tree. And, zip! Down comes a little yellow bird.", beat="solution", tag="the longest piece: down comes a yellow bird",
      cam2=(880, 540, 1760), actors=[TU(TX), MI(300, 520)], hide=["milo"], props=[HEAP(TX + 400), NEST(), BD(TIP[0], TIP[1], .7, "tb"), WB(BALL[0] - 20, DOOR[1] - 10, .5, "wb")],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "happy"), TRUNK(0.02, -120, .02), LOOK(0.02, -26), ("to", 0.02, "#{p}wb_w", {"opacity": 0, "duration": .02}, ""),
          ("to", "w:zip!", "#{p}wb_w", {"opacity": 1, "duration": .1}, "the weaver pops out of the door at the bottom"), MOVE("w:Down", "wb", TIP[0] + 30, TIP[1] - 50, .9, "power2.out", "he zips down to the trunk tip"),
          WFLAP("w:zip!", n=10, d=.08), ("face", "w:yellow", "tumble", "wow")],
      words=[("w:still", "SO STILL", .76, .4, .55, "pill"), ("w:yellow", "A YELLOW BIRD!", .76, .56, .5, "sun")]),
    S("thorntree", (880, 420, 1100), "Tug, tug! He takes the grass in his beak, and off he flies, back to his ball of green.", beat="solution", tag="tug, tug: he takes the grass",
      cam2=(880, 420, 1000), actors=[TU(TX)], props=[NEST(), BD(TIP[0], TIP[1], .7, "tb"), WB(TIP[0] + 30, TIP[1] - 50, .5, "wb")],
      fx=[TRUNK(0.02, -120, .02), ("face", 0.02, "tumble", "wow"), TUG("w:Tug,:1", n=4), WFLAP(0.02, n=6, d=.1), ("to", "w:beak,", "#{p}tb_w", {"opacity": 0, "duration": .1}, ""), CARRY("w:beak,"),
          WFLAP("w:off", n=10, d=.08), MOVE("w:off", "wb", BALL[0] + 40, BALL[1] - 20, 1.4, "power2.inOut", "he flies back to his nest with it")],
      words=[("w:Tug,:1", "TUG, TUG!", .76, .3, .6, "sun")]),
    # ------------------------------------------------------------ the facts, as the weaver shows them (up in the tree, close)
    S("thorntop", TCAM, "Tumble, he's a weaver bird! A weaver bird makes his nest out of long blades of grass, woven round and round.", trans="iris", beat="fact", tag="fact: a nest woven from grass",
      cam2=(TCAM[0], TCAM[1], 1360), actors=[MI(260, 560, .55)], props=[NEST(TNX, TNY, TNS), WB_TOP(carry=True)],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.02, "milo", 300, 600, 1.0), ("hop", "w:weaver:1", "milo"), TUG("w:blades", n=3), STRAND("w:woven"), JIGGLE("w:round:1", n=3), CARRY("w:round:2", on=False)],
      words=[("w:weaver:1", "WEAVER BIRD!", .2, .62, .5, "sun"), ("w:grass,", "GRASS", .3, .4, .7, "pill")]),
    S("thorntop", (TBALL[0] + 300, TBALL[1] + 20, 1000), "Watch his beak! He pokes the grass in, pulls it through, and ties a knot. His beak and his feet both help.", beat="fact", tag="fact: he ties knots with his beak and feet",
      cam2=(TBALL[0] + 300, TBALL[1] + 20, 920), actors=[MI(260, 560, .55)], hide=["milo"], props=[NEST(TNX, TNY, TNS), WB_TOP(carry=True)],
      fx=[TUG("w:pokes", n=2), TUG("w:pulls", n=2), HOPB("w:knot.", 2), STRAND("w:knot."), CARRY("w:knot.", on=False), TUG("w:feet", n=2)],
      words=[("w:knot.", "KNOT!", .82, .26, .8, "sun"), ("w:feet", "BEAK AND FEET", .8, .72, .5, "pill")]),
    S("thorntop", (TBALL[0] - 60, TBALL[1] + 40, 1600), "It's the boy weaver birds who build the nests. And look how bright yellow he is!", beat="fact", tag="fact: the boy weavers build",
      cam2=(TBALL[0] - 40, TBALL[1] + 40, 1460), actors=[MI(520, 600, .6)], props=[NEST(TNX, TNY, TNS), WB_TOP()],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:boy", "milo"), TUG("w:build", n=2), ("flap", "w:build", "milo", 3), ("face", "w:yellow", "milo", "wow"), HOPB("w:yellow", n=2), ("hop", "w:is!", "milo")],
      words=[("w:boy", "THE BOYS BUILD", .84, .24, .46, "pill"), ("w:yellow", "BRIGHT YELLOW!", .84, .74, .46, "sun")]),
    S("thorntree", (DOOR[0] + 40, DOOR[1] - 80, 760), "Then he flies under the ball, and pops inside. The door isn't on the side. It's right at the very bottom!", beat="fact", tag="fact: the door is at the bottom",
      cam2=(DOOR[0] + 40, DOOR[1] - 80, 700), actors=[TU(TX)], hide=["tumble", "milo"], props=[NEST(), WB(BALL[0] + 160, BALL[1] + 40, .5, "wb")],
      fx=[WFLAP(0.02, n=8, d=.08), MOVE(0.3, "wb", DOOR[0] + 10, DOOR[1] + 40, 1.4, "power2.inOut", "he flies under the ball"),
          ("to", "w:pops", "#{p}wb_w", {"y": DOOR[1] - 10, "opacity": 0, "duration": .4, "ease": "power2.in"}, "he pops in at the door"), JIGGLE("w:pops", n=3), DOORR("w:bottom!", n=2)],
      words=[("w:side.", "NOT THE SIDE", .2, .3, .5, "pill"), ("w:bottom!", "AT THE BOTTOM!", .8, .66, .5, "sun")]),
    S("thorntree", TH("thorntree", stage=[TU(TX), ("milo", "milo", TX + 190, GND - 380, .42)]), "A door at the bottom! So that's how he gets in. He's been weaving my grass all morning.", who="tumble", beat="solution", tag="Tumble: so that's how he gets in",
      actors=[TU(TX), ("milo", "milo", TX + 190, GND - 380, .42)], hide=["milo"],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.02, -26), ("face", "w:that's", "tumble", "happy"), FLAPE("w:in.", 3), ("nod", "w:morning.", "tumble")],
      words=[("w:bottom!", "THE DOOR!", .74, .3, .6, "sun")]),
    S("thorntop", TCAM, "And when the last knot is tied, out he pops, and hangs upside down under his nest. Flap, flap, sing, sing! He's showing off his brand new home.", trans="iris", beat="fact", tag="fact: he hangs upside down to show it off",
      cam2=(TCAM[0], TCAM[1] + 40, 1360), actors=[MI(260, 560, .55)], hide=["milo"], props=[NEST(TNX, TNY, TNS), WB_HANG()],
      fx=[STRAND(0.02), ("to", 0.02, "#{p}wu_w", {"opacity": 0, "duration": .02}, ""), JIGGLE("w:knot", n=2), ("to", "w:pops,", "#{p}wu_w", {"opacity": 1, "duration": .2}, "he hangs upside down under the nest"),
          WFLAP("w:Flap,:1", "wu", n=12, d=.1), WSING("w:sing,:1", "wu", 3), ("to", "w:showing", "#{p}wu-body", {"rotation": 8, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3}, "he swings under his nest")],
      words=[("w:upside", "UPSIDE DOWN!", .82, .4, .5, "sun"), ("w:Flap,:1", "FLAP, FLAP!", .3, .34, .5, "pill"), ("w:home.", "NEW HOME!", .82, .56, .5, "pill")]),
    # ------------------------------------------------------------ Tumble copies the weaving and the knots: Mama's bed
    S("thorntree", TH("thorntree", stage=[TU(TX)]), "Over, under, and a knot! I can do that with my trunk. Milo, will you help me tuck the ends?", who="tumble", beat="solution", tag="Tumble: I can do that with my trunk",
      actors=[TU(TX)], hide=["milo"], props=[HEAP(TX + 400)],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "happy"), TRUNK("w:Over,", -40, .3), TRUNK("w:under,", 10, .3), TRUNK("w:knot!", -30, .3), TRUNK("w:trunk.", 0, .4), FLAPE("w:help", 4)],
      words=[("w:Over,", "OVER, UNDER!", .74, .26, .5, "sun"), ("w:tuck", "TUCK!", .74, .42, .7, "pill")]),
    S("thorntree", (1000, 760, 1300), "So Tumble lays the long blades over, and under, and over again. Milo tucks the ends in with his beak. And Tumble ties four big knots with his trunk.", beat="solution", tag="they weave Mama's bed",
      cam2=(1000, 770, 1180), actors=[TU(TX), MI(1250, 880)], props=[HEAP(TX + 400), BED(TX + 420, hidden=True)],
      fx=[*PILE(0.02, "mess"), ("face", 0.02, "tumble", "happy"), TRUNK("w:lays", -30, .3), TRUNK("w:under,", 6, .3), TRUNK("w:again.", -30, .3),
          ("to", "w:again.", "#{p}hp_w", {"opacity": 0, "duration": .6}, "the heap becomes a mat"), ("show", "w:again.", "bed"),
          ("fly", "w:tucks", "milo", 1060, 840, 1.0), ("hop", "w:beak.", "milo"), *KNOTS("w:ties"), TRUNK("w:knots", -30, .3), TRUNK("w:trunk.", 0, .4)],
      words=[("w:tucks", "TUCK, TUCK!", .78, .26, .55, "pill"), ("w:knots", "FOUR KNOTS!", .78, .42, .55, "sun")]),
    S("thorntree", TH("thorntree", stage=[TU(TX)]), RHYME, who="tumble", beat="solution", tag="Tumble's rhyme",
      actors=[TU(TX)], hide=["milo"], props=[BED(TX + 420)],
      fx=[("face", 0.02, "tumble", "happy"), TRUNK("w:Over,", -40, .3), TRUNK("w:under,", 10, .3), FLAPE("w:knot,", 3), ("nod", "w:full!", "tumble"), TRUNK("w:Strand", -30, .3), TRUNK("w:knot:2", 0, .3), ("hop", "w:got!", "tumble")],
      words=[("w:Over,", "OVER, UNDER!", .74, .24, .5, "sun"), ("w:knot:2", "KNOT BY KNOT!", .74, .42, .5, "pill")]),
    # ------------------------------------------------------------ the tune: Tumble and Milo dance round the bed, the weaver sings above (instruments)
    S("thorntree", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the knot-by-knot tune", cam2=WIDE2,
      actors=[TU(TX - 80), MI(1400, 640)], props=[BED(TX + 420), NEST(), HANG()],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "milo", "happy"), ("bounce", TB(0), "tumble", 14, 16), ("flap", TB(0), "milo", 16),
          *[TRUNK(TB(2 * k), -60 if k % 2 == 0 else 0, 60 / 96) for k in range(8)], *[("hop", TB(4 * k + 2), "milo") for k in range(4)],
          WFLAP(TB(0), "wu", n=20, d=60 / 96 / 2), WSING(TB(0), "wu", 4), BOUNCE(TB(0), n=8, a=2, d=60 / 96),
          ("word", TB(0), "OVER, UNDER!", {"x": 560, "y": 300, "size": 80, "cls": "sun", "hold": 4.4})],
      words=[(TB(6), "KNOT!", .5, .26, .8, "pill"), (TB(10), "KNOT BY KNOT!", .72, .5, .6, "sun")]),
    # ------------------------------------------------------------ WARM ENDING: Mama comes; zip, up goes a blade, just like this morning; many nests in one tree
    S("thorntree_eve", WIDE, "When the sun gets low, Mama comes walking to the thorn tree. Tumble shows her the soft, woven bed, and Mama pats it with her trunk. So soft!", trans="iris", beat="ending", tag="evening: Mama and the bed",
      cam2=WIDE2, actors=[TU(TX - 160), MI(440, 540), MA(2100)], props=[BED(TX + 300), NEST()],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), ("walk", 0.1, "mama", -560, 4.2), FLAPE("w:shows", 5), ("trunk", "w:pats", "mama", -40, .5), ("trunk", "w:trunk.", "mama", 0, .5), ("hop", "w:soft!", "tumble")],
      words=[("w:Mama:1", "MAMA!", .5, .26, .7, "sun"), ("w:soft!", "SO SOFT!", .5, .42, .6, "pill")]),
    S("thorntree_eve", (1000, 540, 1920), "And then, zip! Up goes a long piece of grass, just like this morning. But this time, Tumble giggles. He left a little pile of the longest pieces, just for his friend.", beat="ending", tag="zip: just like this morning",
      cam2=(1000, 560, 1760), actors=[TU(TX - 160), MA(1540)], props=[HEAP(1100, s=.45, pid="lp"), BED(TX + 300), NEST(), BD(1100, GND - 10, .6)],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), *ZIP("w:zip!", d=1.5), JIGGLE("w:morning.", n=3), FLAPE("w:giggles.", 5), ("hop", "w:giggles.", "tumble"), ("trunk", "w:friend.", "tumble", -60, .5)],
      words=[("w:zip!", "ZIP!", .5, .24, .8, "sun"), ("w:friend.", "FOR MY FRIEND", .3, .22, .5, "pill")]),
    S("thorntree_eve", (1000, 420, 1500), "Weaver birds like to live together. Soon more green balls are hanging in the thorn tree. A hundred nests can dangle from just one tree!", beat="ending", tag="fact: many nests in one tree",
      cam2=(1000, 420, 1360), actors=[TU(TX - 160), MA(1540)], hide=["tumble", "mama"],
      props=[NEST(), NEST(1500, 130, .7, "n2"), NEST(1760, 160, .6, "n3"), NEST(1300, 110, .55, "n4"), HANG()],
      fx=[WFLAP(0.1, "wu", n=12, d=.12), WSING("w:together.", "wu", 2), ("fromto", "w:Soon", "#{p}n2_w", {"opacity": 0}, {"opacity": 1, "duration": .5}, "another nest"),
          ("fromto", "w:hanging", "#{p}n3_w", {"opacity": 0}, {"opacity": 1, "duration": .5}, "another nest"), ("fromto", "w:hundred", "#{p}n4_w", {"opacity": 0}, {"opacity": 1, "duration": .5}, "another nest"),
          BOUNCE("w:dangle", n=3, a=2, d=.4)],
      words=[("w:together.", "TOGETHER!", .3, .6, .55, "pill"), ("w:hundred", "100 NESTS!", .3, .74, .6, "sun")]),
    S("thorntree_eve", TH("thorntree_eve", stage=[TU(TX - 160), MA(1540)]), "Thank you, little weaver! You showed me how to make grass hold together. Now everybody has a cosy home tonight.", who="tumble", beat="ending", tag="Tumble: thank you, little weaver",
      actors=[TU(TX - 160), MA(1540)], hide=["mama"],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.02, -26), FLAPE("w:weaver!", 5), ("nod", "w:together.", "tumble"), LOOK("w:everybody", 0), ("hop", "w:tonight.", "tumble")],
      words=[("w:weaver!", "THANK YOU!", .74, .26, .6, "sun"), ("w:cosy", "COSY HOMES", .74, .42, .55, "pill")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our weaving day?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo")])]


def _mid(question):
    """the cue of the first word of the question's second sentence, with its number when the word is said twice (a "?" comes on there)"""
    ws = question.split(); k = next(i + 1 for i, w in enumerate(ws) if w.endswith("?"))
    key = lambda w: w.strip(".,!?").lower(); n = sum(1 for w in ws[:k + 1] if key(w) == key(ws[k]))
    return f"w:{ws[k]}:{n}" if n > 1 or sum(1 for w in ws if key(w) == key(ws[k])) > 1 else f"w:{ws[k]}"


for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    r = options[correct]
    QUIZ.append(S("thorntop", TCAM, question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[MI(260, 560, .55)], hide=["milo"],
                  props=[NEST(TNX, TNY, TNS), WB_TOP()],
                  fx=[HOPB(0.3, n=2), JIGGLE(1.0, n=2), HOPB(3.0, n=2), ("signs", f"w:{last}", options, correct, "wait:2.0")],
                  words=[(_mid(question), "?", .2, .52, 1.4, "sun")]))
    tag = f"quiz {n}: {r.lower()}"; w0 = f"w:{line.split()[0]}"
    if r == "BOTTOM":
        QUIZ.append(S("thorntree", (DOOR[0] + 40, DOOR[1] - 80, 760), line, beat="quiz", part=0, tag=tag, actors=[TU(TX)], hide=["tumble", "milo"], props=[NEST(), WB(DOOR[0] + 10, DOOR[1] + 40, .5, "wb")],
                      fx=[WFLAP(0.02, n=6, d=.08), ("to", 0.6, "#{p}wb_w", {"y": DOOR[1] - 10, "opacity": 0, "duration": .4, "ease": "power2.in"}, "he pops in at the door"), JIGGLE(1.0, n=3), DOORR(1.2, n=2)],
                      words=[(w0, word, .8, .3, .5, "sun")]))
    elif r == "UPSIDE DOWN":
        QUIZ.append(S("thorntop", TCAM, line, beat="quiz", part=0, tag=tag, actors=[MI(260, 560, .55)], hide=["milo"], props=[NEST(TNX, TNY, TNS), WB_HANG()],
                      fx=[WFLAP(0.1, "wu", n=12, d=.1), WSING(0.5, "wu", 2)], words=[(w0, word, .74, .24, .5, "sun")]))
    elif r == "GRASS":
        QUIZ.append(S("thorntop", TCAM, line, beat="quiz", part=0, tag=tag, actors=[MI(260, 560, .55)], hide=["milo"], props=[NEST(TNX, TNY, TNS), WB_TOP(carry=True)],
                      fx=[TUG(0.3, n=3), STRAND(0.6), JIGGLE(1.4, n=3)], words=[(w0, word, .2, .52, .7, "sun")]))
    else:                                    # BEAK, YELLOW: the weaver close, tugging and knotting
        QUIZ.append(S("thorntop", (TBALL[0] + 260, TBALL[1] - 60, 900), line, beat="quiz", part=0, tag=tag, actors=[MI(260, 560, .55)], hide=["milo"], props=[NEST(TNX, TNY, TNS), WB_TOP(carry=True)],
                      fx=[TUG(0.3, n=3), HOPB(1.4, 2), CARRY(1.8, on=False), TUG(2.2, n=2)], words=[(w0, word, .8, .3, .7, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("thorntree_eve", WIDE, "What a busy, kind day. Thank you, Tumble, for sharing your grass, and for watching so quietly, until you learned to weave.", beat="ending", tag="goodbye friends",
      cam2=WIDE2, actors=[TU(TX - 160), MI(440, 540), MA(1540)], props=[BED(TX + 300), NEST()],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), JIGGLE(0.4, n=3), ("hop", "w:Thank", "milo"), FLAPE("w:sharing", 4), ("trunk", "w:weave.", "mama", -40, .5)],
      words=[("w:Thank", "THANK YOU!", .58, .2, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the yellow weaver hanging upside down under his woven nest; none of the title's words
THUMBS = {
    "za_ep74": {"place": "thorntop", "cam": (960, 540, 1920), "actors": [],
                "props": [(A.weaver_thumb, 1160, 520, 2.0)],
                "words": [("KNOT, KNOT!", 500, 260, 170, "sun", -6)]},
}
