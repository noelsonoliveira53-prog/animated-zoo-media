"""za_ep58 - Milo's Zoo Adventures: "Who Lives in the Wiggly Sea Garden?" (cartoon adventure, the 3D music-and-sync process: "beat").
Ocean week: Tula the sea turtle, Milo the bluebird and a clownfish (new drawing with three white bands, no voice) in a big sea anemone.
The FIRST adventure told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).

The story: a flash of orange zips into the wiggly sea garden on Tula's reef (the hook), and Tula wants to meet whoever lives there (goal).
Milo wonders if it is an orange flower, BUT flowers don't zip, SO Tula rushes over: obstacle 1 (too fast): the water swirls, the orange friend
dives deep among the arms. SO Milo tries from the sky: obstacle 2 (too far and blurry): the waves ripple and the orange is only a wobbly blur
("a sunbeam?"). BUT Tula won't give up, SO she sneaks up through the seagrass: obstacle 3 (in the way): a crowd of little fish swims right in
front of her nose, and when they are gone the orange friend is gone too ("orange seaweed?" seaweed can't swim). Low moment: "maybe it doesn't
want a friend like me" (a little sad, never crying; Milo stays beside her). They float and rest, SO the water goes calm, and Milo sees from his
rock that the orange friend always goes back to the very same garden: it is its HOME. Tula's idea: be a kind neighbour, float still by the door
and say hello softly. Out peeks the clownfish. Facts (shown as they are said): bright orange with three white stripes; it lives among the
wiggly arms of a sea anemone (the wiggly sea garden's name); the arms sting other fish, but the clownfish isn't bothered by them, so its home
keeps it safe, and it stays close to home. Tula SAYS the rhyme, the tune on instruments. Evening: callback to the morning's question. Quiz,
goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying or trapped; nobody is stung; the fish only hides and comes out.

FACTS, read at the source on Dec 15 2026, about 9:05 AM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all five loaded, three as stored copies):
 [NGK] National Geographic Kids, Clown anemonefish (kids.nationalgeographic.com/animals/fish/clown-anemonefish/): "The colorful clown anemonefish,
       also called a clownfish, is bright orange with three white stripes"; "Anemones have tentacles that sting, but the clownfish isn't
       bothered by them."; "In fact, it lives among the tentacles."; "Living among the tentacles of the anemone, the clown anemonefish gains
       protection from predators"
 [GA]  Georgia Aquarium, Clown Anemonefish (georgiaaquarium.org/animal/clown-anemonefish/): "Its body is bright orange with three vertical white
       bars"; "Always seen swimming in or near its host sea anemone in shallow, coastal waters"; "Association with anemones provides the
       clownfish with protection from predators"; "The clownfish is "immune" to the stinging cells of the anemone and lives among the tentacles"
 [AOP] Aquarium of the Pacific, Clown Anemonefish (aquariumofpacific.org/onlinelearningcenter/species/clown_anemonefish): "Their body color is a
       bright orange with three white bars"; "They rarely move more than 30 cm (12 in) from the protection of their host anemone."
 [OC]  Ocean Conservancy, Clownfish (oceanconservancy.org/wildlife-factsheet/clownfish): "Clownfish live in a symbiotic relationship with a host
       anemone."; "the host anemone helps deter potential clownfish predators"
 [FM]  Florida Museum, Clown anemonefish (floridamuseum.ufl.edu/discover-fish/species-profiles/amphiprion-ocellaris): "usually found as a bright
       orange color with three white bands outlined in very fine black lines"; "Anemones provide protection for these fish as well as their nests."
 Said as: a clownfish is bright orange with three white stripes [NGK, GA, AOP, FM]; it lives among the tentacles ("wiggly arms") of a sea anemone
 [NGK, GA, OC]; the arms sting other fish but the clownfish isn't bothered by them [NGK, GA]; its home keeps it safe [NGK, GA, OC, FM]; it stays
 close to its home [GA "always seen swimming in or near", AOP "rarely move more than 30 cm"].
 NOT said as facts (the story's, no page says them): that the clownfish hides when someone swims fast or comes close, that it comes out for a
 still visitor. Read but not said: the mucus coat, predators by name, nests and eggs, "more than 30 species", the 30 cm figure.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts, the seagrass meadow and the coral garden ("reef")
import art_za_ep13 as A13        # the shore with Milo's little rock
import art_za_ep15 as N          # sea_front: the sheet of water in front of the swimmers
import art_za_ep24 as A24        # the rainbow reef, the reef fish, ripples
import art_za_ep58 as A          # the clownfish, the wiggly sea garden (anemone), the blur, the wobble, the heart
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (za_ep50's helper)."""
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
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep58", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Lives in the Wiggly Sea Garden?", "thumb_text": "PEEK-A-BOO!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who lives in the wiggly sea garden? A flash of orange zips into the soft, waving arms on Tula's reef, and Tula the sea turtle "
                      "wants to meet whoever lives there. But every time she comes close, the orange friend hides! Rushing in, looking down from "
                      "the sky, sneaking through the seagrass... nothing works. Then Milo and Tula find a kinder way. A gentle ocean story for "
                      "ages 2-6 about patience and being a good neighbour, with a little tune and a quiz at the end.\n"
                      "Kids see that a clownfish is bright orange with three white stripes, that it lives among the wiggly arms (tentacles) of a "
                      "sea anemone, that the arms sting other fish but the clownfish isn't bothered by them, so its home keeps it safe, and that "
                      "it stays close to home.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (clown anemonefish); Georgia Aquarium (clown anemonefish); Aquarium of "
                      "the Pacific (clown anemonefish); Ocean Conservancy (clownfish); Florida Museum of Natural History (clown anemonefish)."),
      "tags": ["clownfish", "clownfish for kids", "sea anemone", "clownfish and anemone", "where do clownfish live", "sea turtle for kids",
               "ocean animals for kids", "sea animals for kids", "under the sea", "coral reef for kids", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
RT = A24.REEF_TOP                                  # (1640, 250): Milo's rock at the rainbow reef
WL = A12.WL                                        # 300: the water line of the split views
MR = lambda x=RT[0], y=RT[1], s=.5: ("milo", "milo", x, y, s)                       # Milo standing on his rock
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y, s=.48, f=False: ("tula", "turtle", x, y, s, f)

STAGES = {
    "reef": [T(560, 620, .52)],
    "rainbowreef": [MR(), T(420, 560, .45)],
    "meadow": [T(520, 700, .52)],
    "shore": [MR(*ROCK), T(760, 640)],
    "rainbowreef_eve": [MR(), T(420, 540, .45)],
    "zoo_eve": [("milo", "milo", 1180, 440, .62, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TCL = lambda place, w=1000, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
MRC = (RT[0] - 40, 170, 820)                       # Milo on his reef rock, close

GX, GY = 1250, 980                                 # the wiggly sea garden in the reef (close views)
RX, RY, RS = 1060, 900, .62                        # the same garden in the rainbow reef (wide views)
GARD = lambda x=GX, y=GY, s=1.0: prop("g", A.garden, x, y, s)
GARDR = lambda: prop("g", A.garden, RX, RY, RS)
GCAM = (GX, 700, 1150)                             # close on the garden
FISHC = (GX + 20, 650, 640)                   # close on the clownfish at home (its middle is at GY - 250 - 60)
SF = lambda: prop("sf", N.sea_front, 960, WL)
SFE = lambda: prop("sf", N.sea_front_eve, 960, WL)
CROWD = lambda: prop("rf", A24.reeffish, 780, 470, 1.9)
GRASS = lambda: prop("sg", A12.seagrass_front, 900, 1010, .75)
RIPS = lambda x, y: prop("rs", A24.ripple_slow, x, y, 1.0)
WOB = lambda: prop("wb", A.wobble, RX, WL + 10, 1.0)
BLUR = lambda: prop("bl", A.blur, RX, WL + 120, 1.0)
HEART = lambda x, y: prop("ht", A.heart, x, y, .8, True)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
TBOB = lambda at, n=5, dy=12: ("to", at, "#{p}tula", {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
SWAY = lambda at, n=11, k=5, d=.9: [("to", at, "#{p}g-tb", {"skewX": k, "transformOrigin": "50% 100%", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the wiggly arms sway"),
                                    ("to", at, "#{p}g-tf", {"skewX": -k, "transformOrigin": "50% 100%", "duration": d * 1.1, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")]
TOSS = lambda at, n=5: SWAY(at, n, 14, .35)                                         # the arms toss about in swirling water
CF_IN = lambda: ("fromto", 0.02, "#{p}g-cf", {"y": 150, "opacity": 0}, {"y": 150, "opacity": 0, "duration": .1}, "")      # the clownfish deep inside
CF_DIVE = lambda at, d=.5: ("to", at, "#{p}g-cf", {"y": 150, "opacity": 0, "duration": d, "ease": "power2.in"}, "the orange friend dives deep inside")
CF_PEEK = lambda at, y=60, d=1.0: ("fromto", at, "#{p}g-cf", {"y": 150, "opacity": 0}, {"y": y, "opacity": 1, "duration": d, "ease": "back.out(1.4)"}, "a little face peeks out")
CF_UP = lambda at, d=.9: ("to", at, "#{p}g-cf", {"y": 0, "opacity": 1, "duration": d, "ease": "back.out(1.5)"}, "out comes the clownfish")
CF_WIG = lambda at, n=7: ("to", at, "#{p}g-cfw", {"x": 22, "rotation": 4, "svgOrigin": "0 -250", "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the clownfish wiggles")
CF_TAIL = lambda at, n=11: ("to", at, "#{p}g-cff-tail", {"scaleX": .8, "svgOrigin": "-136 -120", "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
CF_LOOP = lambda at, d=2.6: ("to", at, "#{p}g-cfw", {"keyframes": [{"x": 160, "y": -90, "duration": d * .3}, {"x": 0, "y": -170, "duration": d * .3}, {"x": -150, "y": -80, "duration": d * .2}, {"x": 0, "y": 0, "duration": d * .2}], "ease": "sine.inOut"}, "a happy little loop")
CF_ZIP = lambda at: [("fromto", at, "#{p}g-cf", {"y": -40, "opacity": 1}, {"y": 150, "opacity": 0, "duration": .45, "ease": "power2.in"}, "zip! the orange friend goes down inside")]
CROSS = lambda at, d=4.0: ("fromto", at, "#{p}rf", {"x": 900}, {"x": -250, "duration": d, "ease": "none"}, "a crowd of little fish swims by")
WIGGLE = lambda at, n=9: ("to", at, ",".join("#{p}rf-f%d" % k for k in range(6)), {"y": "+=22", "duration": .45, "yoyo": True, "repeat": n, "stagger": .1, "ease": "sine.inOut"}, "")
RIPPLE = lambda at: ("fromto", at, "#{p}rs-0,#{p}rs-1,#{p}rs-2", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": .8, "scale": 1, "duration": 1.4, "stagger": .5, "repeat": 3}, "calm little ripples")
WOBBLE = lambda at, n=9: ("to", at, "#{p}wb-0,#{p}wb-1,#{p}wb-2,#{p}wb-3", {"x": "+=60", "duration": .7, "yoyo": True, "repeat": n, "stagger": .15, "ease": "sine.inOut"}, "the waves ripple")
BLURRY = lambda at, n=9: ("to", at, "#{p}bl-0,#{p}bl-1,#{p}bl-2", {"x": "+=40", "scaleX": 1.3, "transformOrigin": "50% 50%", "duration": .6, "yoyo": True, "repeat": n, "stagger": .12, "ease": "sine.inOut"}, "the orange blur wobbles")
GRASSWAY = lambda at, n=9: ("to", at, "#{p}sg", {"skewX": 4, "transformOrigin": "50% 100%", "duration": 1.0, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the seagrass sways")
HEART_UP = lambda at: [("show", at, "ht"), ("to", at, "#{p}ht", {"y": -70, "scale": 1.2, "transformOrigin": "50% 50%", "duration": 1.4, "ease": "sine.out"}, "a little heart floats up")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # wiggly arms and stripes of white (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 F4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # a little home that's snug and right (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Wiggly arms and stripes of white, a little home that's snug and right! Float so still, and whisper low, and peek! The little friend will show!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What colour is the clownfish? Orange, or green?", "right": "ORANGE", "wrong": ["GREEN"],
     "rev": ("Bright orange, with white stripes!", "ORANGE!")},
    {"q": "Where does the clownfish live? In a sea anemone, or in the sand?", "right": "ANEMONE", "wrong": ["SAND"],
     "rev": ("In a sea anemone, among its wiggly arms!", "ANEMONE!")},
    {"q": "How many white stripes does the clownfish have? Three, or ten?", "right": "3", "wrong": ["10"],
     "rev": ("Three white stripes, from its head to its tail!", "THREE!")},
    {"q": "How did Tula meet her new friend? By rushing in, or by floating still?", "right": "STILL", "wrong": ["RUSHING"],
     "rev": ("By floating still, and saying hello softly!", "STILL!")},
    {"q": "Do the wiggly arms bother the clownfish? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": ("No! They sting other fish, but the clownfish lives right among them.", "SAFE!")},
]

QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: the wiggly sea garden and a flash of orange
    S("reef", (1000, 650, 1500), "Who lives in the wiggly sea garden? Milo, look! Something orange just went zip, right down inside!", who="tula", q=True, beat="hook", tag="hook: who lives in the garden?",
      cam2=(1040, 660, 1400), props=[GARD()], actors=[T(470, 640, .5)],
      fx=[("face", 0.02, "tula", "wow"), *SWAY(0.02, 13), ("fromto", 0.02, "#{p}g-cf", {"y": 0, "opacity": 1}, {"y": 0, "opacity": 1, "duration": .1}, ""), CF_TAIL(0.02, 9),
          *CF_ZIP("w:zip,"), FLAP("w:look!", 5), TBOB(0.3, 9)],
      words=[("w:orange", "ORANGE!", .72, .22, .8, "sun"), ("w:zip,", "ZIP!", .5, .3, .9, "pill")]),
    S("rainbowreef", MRC, "I saw it too! I'm Milo the bluebird, and from my rock, I can see the whole sea garden waving below us.", beat="hook", tag="hook: Milo on his rock",
      cam2=(RT[0] - 60, 190, 900), props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:Milo", "milo"), ("face", "w:whole", "milo", "happy"), ("hop", "w:waving", "milo")],
      words=[("w:Milo", "MILO!", .3, .22, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL: Tula wants to meet whoever lives there
    S("rainbowreef", WIDE, "This morning, Tula found a soft pink garden on her reef. Its wiggly arms sway, back and forth, with the water.", trans="iris", beat="goal", tag="the garden on the reef",
      cam2=(1000, 560, 1780), props=[GARDR()], fx=[CF_IN(), *SWAY(0.02, 15), FLAP(0.1, 9, .7), SWIM(0.1, 240, 5.0), TBOB(0.2, 9), ("hop", "w:wiggly", "milo")],
      words=[("w:garden", "A PINK GARDEN", .55, .3, .7, "sun"), ("w:sway,", "SWAY...", .55, .45, .7, "pill")]),
    S("reef", TCL("reef", 1000, 40, -40), "Somebody lives in there, Milo. I want to meet them. Maybe we can be friends!", who="tula", beat="goal", tag="Tula: I want to meet them",
      props=[GARD()], fx=[CF_IN(), *SWAY(0.02, 11), ("face", 0.02, "tula", "happy"), ("nod", "w:meet", "tula"), FLAP("w:friends!", 5)],
      words=[("w:friends!", "FRIENDS?", .72, .26, .8, "sun")]),
    S("rainbowreef", MRC, "An orange somebody. Is it an orange flower, growing in the garden?", beat="goal", tag="Milo: an orange flower?",
      props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:flower,", "milo"), ("lookat", "w:growing", "milo", -8)],
      words=[("w:flower,", "A FLOWER?", .3, .24, .8, "pill")]),
    S("reef", TCL("reef", 1040, 60, -40), "Flowers don't zip, and flowers don't zoom! So I'll swim over, and say hello right now.", who="tula", beat="goal", tag="Tula: flowers don't zip",
      props=[GARD()], fx=[CF_IN(), *SWAY(0.02, 11), ("face", 0.02, "tula", "happy"), ("nod", "w:zoom!", "tula"), FLAP("w:swim", 7, .3)],
      words=[("w:zip,", "NO ZIPPING FLOWERS!", .7, .26, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: too fast: the water swirls and the orange friend dives deep
    S("reef", (960, 620, 1800), "Tula paddles hard. Whoosh! She zooms straight at the garden, and the water swirls all around.", beat="obstacle1", tag="Tula rushes in",
      cam2=(1040, 640, 1600), props=[GARD()], actors=[T(160, 600, .5)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 21, .2), SWIM("w:Whoosh!", 520, 1.8, 20, "power2.in"), CF_TAIL(0.1, 7), *TOSS("w:swirls", 7),
          ("to", 0.02, "#{p}g-cf", {"y": 0, "opacity": 1, "duration": .1}, "")],
      words=[("w:Whoosh!", "WHOOSH!", .3, .24, .9, "sun")]),
    S("reef", GCAM, "Zip! The orange friend dives down, deep among the wiggly arms. Now there is nothing to see.", beat="obstacle1", tag="the friend dives deep",
      cam2=(GX, 710, 1080), props=[GARD()], hide=["tula"],
      fx=[("to", 0.02, "#{p}g-cf", {"y": -20, "opacity": 1, "duration": .1}, ""), CF_TAIL(0.02, 3), *TOSS(0.02, 5), CF_DIVE("w:Zip!", .45), *SWAY("w:arms.", 5, 7, .6), ("to", "w:see.", "#{p}g", {"scale": 1.03, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 1}, "the garden settles")],
      words=[("w:Zip!", "ZIP!", .3, .3, .9, "sun"), ("w:nothing", "ALL GONE!", .7, .3, .7, "pill")]),
    S("reef", TCL("reef", 1000, 40, -40, stage=[T(680, 610, .5)]), "Oh dear. I came too fast. My big flippers made the whole garden wobble.", who="tula", beat="obstacle1", tag="Tula: too fast",
      actors=[T(680, 610, .5)], props=[GARD()], fx=[CF_IN(), *SWAY(0.02, 9, 8, .6), ("face", 0.02, "tula", "sad"), ("nod", "w:fast.", "tula"), FLAP("w:flippers", 3, .5)],
      words=[("w:fast.", "TOO FAST!", .3, .26, .8, "pill")]),
    S("rainbowreef", MRC, "Then I'll try from the sky! A bird can see a long way, from high above the water.", beat="obstacle1", tag="Milo: from the sky",
      props=[SF()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:sky!", "milo"), ("hop", "w:high", "milo")],
      words=[("w:sky!", "FROM THE SKY!", .3, .24, .7, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: too far and blurry: the waves wiggle the view from above
    S("rainbowreef", WIDE, "So up flies Milo, over the waves, and he looks down at the sea garden below.", beat="obstacle2", tag="Milo flies up over the garden",
      cam2=(1000, 500, 1760), actors=[MF(1640, 210), T(420, 560, .45)], props=[GARDR()],
      fx=[CF_IN(), *SWAY(0.02, 11), ("fly", "w:flies", "milo", 1080, 250, 2.6), TBOB(0.2, 9), ("lookat", "w:down", "milo", 12)],
      words=[("w:up", "UP!", .3, .26, .9, "sun")]),
    S("rainbowreef", (RX, 330, 1000), "But the waves roll and ripple. Down below, the orange is only a wobbly blur.", beat="obstacle2", tag="the wobbly blur",
      cam2=(RX, 340, 900), actors=[MF(RX + 20, 110)], hide=["tula", "milo"], props=[GARDR(), BLUR(), WOB()],
      fx=[CF_IN(), WOBBLE(0.02, 13), BLURRY(0.02, 13), ("to", "w:blur.", "#{p}bl", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 1}, "")],
      words=[("w:blur.", "WOBBLY!", .3, .5, .8, "pill")]),
    S("rainbowreef", (RX + 60, 150, 820), "Is it a sunbeam, dancing on the water? I really can't tell from up here!", beat="obstacle2", tag="Milo: a sunbeam?",
      cam2=(RX + 60, 160, 780), actors=[MF(RX + 20, 260)], hide=["tula"], props=[WOB()],
      fx=[WOBBLE(0.02, 11), ("face", 0.02, "milo", "wow"), ("hop", "w:sunbeam,", "milo"), ("face", "w:can't", "milo", "sad")],
      words=[("w:sunbeam,", "A SUNBEAM?", .74, .3, .7, "sun")]),
    S("reef", TCL("reef", 1000, 40, -40), "A sunbeam doesn't swim home, Milo. But I'm not giving up. I'll sneak in, through the tall seagrass.", who="tula", beat="obstacle2", tag="Tula: I'll sneak in",
      props=[GARD()], fx=[CF_IN(), *SWAY(0.02, 13), ("face", 0.02, "tula", "happy"), ("nod", "w:giving", "tula"), FLAP("w:sneak", 5, .6)],
      words=[("w:sneak", "SNEAK...", .72, .26, .8, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: something in the way: a crowd of little fish
    S("meadow", WIDE, "Tula swims low, behind the tall green seagrass. Closer, and closer, and closer...", trans="iris", beat="obstacle3", tag="sneaking through the seagrass",
      cam2=(1020, 580, 1760), actors=[T(260, 720, .5)], props=[GRASS()],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.1, 13, .6), SWIM(0.1, 520, 7.0), GRASSWAY(0.02, 11)],
      words=[("w:seagrass.", "SEAGRASS", .62, .26, .8, "pill")]),
    S("meadow", (960, 600, 1700), "But just then, a busy crowd of little fish comes swimming by, right in front of her nose!", beat="obstacle3", tag="a crowd of little fish",
      cam2=(960, 610, 1600), actors=[T(780, 720, .5)], props=[GRASS(), CROWD()],
      fx=[("fromto", 0.02, "#{p}rf-f1", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("face", 0.02, "tula", "happy"), ("face", "w:crowd", "tula", "wow"), ("fromto", 0.02, "#{p}rf", {"x": 900}, {"x": 900, "duration": .05}, ""), CROSS("w:busy", 5.5), WIGGLE(0.1, 13), GRASSWAY(0.02, 9)],
      words=[("w:crowd", "SO MANY FISH!", .5, .24, .8, "sun")]),
    S("meadow", TCL("meadow", 1000, 40, -60, stage=[T(780, 720, .5)]), "Excuse me, little fish! Oh, I can't see past you at all!", who="tula", beat="obstacle3", tag="Tula: excuse me",
      actors=[T(780, 720, .5)], props=[GRASS(), CROWD()],
      fx=[("fromto", 0.02, "#{p}rf-f1", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("face", 0.02, "tula", "wow"), ("fromto", 0.02, "#{p}rf", {"x": 250}, {"x": -150, "duration": 4.0, "ease": "none"}, "the fish swim on"), WIGGLE(0.1, 11), ("nod", "w:Excuse", "tula")],
      words=[("w:past", "EXCUSE ME!", .7, .24, .8, "pill")]),
    S("reef", GCAM, "When the crowd swims away, the orange friend is gone again. Was it a piece of orange seaweed?", beat="obstacle3", tag="gone again: seaweed?",
      cam2=(GX, 700, 1080), props=[GARD()], hide=["tula"], fx=[CF_IN(), *SWAY(0.02, 13)],
      words=[("w:gone", "GONE AGAIN!", .3, .3, .8, "pill"), ("w:seaweed?", "SEAWEED?", .72, .3, .8, "sun")]),
    S("rainbowreef", MRC, "Seaweed can't swim, Tula. Whoever it is, they swam right back inside, every time.", beat="obstacle3", tag="Milo: seaweed can't swim",
      props=[SF()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:swim,", "milo"), ("lookat", "w:inside,", "milo", -10)],
      words=[("w:inside,", "BACK INSIDE", .3, .24, .7, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo stays beside her)
    S("reef", TCL("reef", 1000, 40, -40), "Every time I come close, my orange friend hides. Maybe it doesn't want a friend like me.", who="tula", beat="low", tag="Tula: maybe not",
      props=[GARD()], fx=[CF_IN(), *SWAY(0.02, 13, 4, 1.1), ("face", 0.02, "tula", "sad"), ("lookat", "w:Maybe", "tula", 8)],
      words=[("w:hides.", "IT HIDES...", .72, .26, .7, "pill")]),
    S("rainbowreef", WIDE, "Milo flies down to his rock, close by, and keeps his good friend company.", beat="low", tag="Milo comes close",
      cam2=(1040, 540, 1820), actors=[MF(1080, 250), T(560, 540, .45)], props=[GARDR()],
      fx=[CF_IN(), *SWAY(0.02, 11), ("face", 0.02, "tula", "sad"), ("fly", "w:flies", "milo", RT[0], RT[1], 2.4), TBOB(0.2, 7, 8)],
      words=[("w:close", "CLOSE BY", .4, .24, .7, "pill")]),
    S("rainbowreef", (RT[0] - 160, 260, 1000), "I'm here, Tula. Let's float for a while, and rest. No more rushing, and no more sneaking.", beat="low", tag="Milo: let's rest",
      cam2=(RT[0] - 160, 270, 920), actors=[MR(), T(560, 540, .45)], props=[SF()],
      fx=[("face", 0.02, "milo", "happy"), ("face", 0.02, "tula", "sad"), ("hop", "w:here,", "milo"), ("face", "w:rest.", "tula", "happy")],
      words=[("w:rest.", "REST...", .3, .26, .8, "pill")]),
    # ------------------------------------------------------------ SOLUTION: the garden is its home: be a kind neighbour, float still, say hello softly
    S("rainbowreef", WIDE, "So Tula floats, as still as a sleepy stone. The water grows calm, and the wiggly arms sway softly.", beat="solution", tag="floating still",
      cam2=(1040, 540, 1820), actors=[MR(), T(560, 540, .45)], props=[GARDR(), RIPS(1340, WL + 4)],
      fx=[CF_IN(), *SWAY(0.02, 13, 4, 1.2), ("face", 0.02, "tula", "happy"), RIPPLE(0.3), TBOB(0.2, 7, 6), ("hop", "w:calm,", "milo")],
      words=[("w:still", "SO STILL", .45, .26, .8, "sun")]),
    S("rainbowreef", MRC, "Tula, I know! Every time, our orange friend went back to the very same garden. That garden is its home!", beat="solution", tag="Milo: the garden is its home",
      props=[SF()], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:know!", "milo"), ("lookat", "w:same", "milo", -10), ("face", "w:home!", "milo", "happy"), ("hop", "w:home!", "milo")],
      words=[("w:same", "THE SAME GARDEN", .3, .36, .6, "pill"), ("w:home!", "ITS HOME!", .3, .24, .8, "sun")]),
    S("rainbowreef", (860, 540, 1100), "Its home! Then I'll be a kind neighbour. I'll float by the door, very still, and say hello softly.", who="tula", beat="solution", tag="Tula: a kind neighbour",
      cam2=(860, 540, 1040), actors=[T(560, 540, .45)], hide=["milo"], props=[GARDR()],
      fx=[CF_IN(), *SWAY(0.02, 11, 4, 1.2), ("face", 0.02, "tula", "happy"), ("nod", "w:neighbour.", "tula"), FLAP("w:float", 3, 1.0)],
      words=[("w:neighbour.", "A KIND NEIGHBOUR", .5, .24, .6, "sun")]),
    S("reef", (1000, 640, 1500), "Hello, little friend. I'm Tula. I'll just wait right here, by your door.", who="tula", beat="solution", tag="Tula says hello softly",
      cam2=(1040, 650, 1400), actors=[T(620, 640, .5)], props=[GARD(), RIPS(620, 300)],
      fx=[CF_IN(), *SWAY(0.02, 13, 4, 1.2), ("face", 0.02, "tula", "happy"), FLAP(0.2, 3, 1.2), ("nod", "w:Hello,", "tula"), ("nod", "w:door.", "tula")],
      words=[("w:Hello,", "HELLO...", .72, .24, .8, "pill")]),
    S("reef", GCAM, "Peek! Out comes a little face... and then a whole little fish!", beat="solution", tag="the clownfish peeks out",
      cam2=(GX, 680, 1060), props=[GARD()], hide=["tula"],
      fx=[CF_IN(), *SWAY(0.02, 11, 4, 1.2), CF_PEEK("w:Peek!", 70, 1.0), CF_UP("w:whole", .9), CF_TAIL("w:whole", 9)],
      words=[("w:Peek!", "PEEK!", .3, .3, .9, "sun")]),
    S("reef", FISHC, "It's a clownfish! It is bright orange, with one, two, three white stripes.", beat="fact", tag="fact: orange with three white stripes",
      cam2=(GX + 20, 650, 600), props=[GARD()], hide=["tula"],
      fx=[*SWAY(0.02, 9, 3, 1.2), CF_TAIL(0.02, 21), CF_WIG(0.3, 7)],
      words=[("w:clownfish!", "CLOWNFISH!", .78, .72, .6, "sun"), ("w:one,", "1", .56, .2, .55, "pill"), ("w:two,", "2", .47, .2, .55, "pill"), ("w:three", "3", .38, .2, .55, "pill")]),
    S("reef", (920, 630, 1500), "Hello, clownfish! Your stripes are so pretty.", who="tula", beat="solution", tag="Tula: hello, clownfish",
      cam2=(940, 630, 1420), actors=[T(620, 640, .5)], props=[GARD()],
      fx=[*SWAY(0.02, 9, 4, 1.2), CF_TAIL(0.02, 11), CF_WIG(0.2, 5), ("face", 0.02, "tula", "happy"), ("nod", "w:pretty.", "tula")],
      words=[("w:pretty.", "SO PRETTY!", .72, .26, .8, "sun")]),
    S("reef", GCAM, "The clownfish lives right here, among the wiggly arms of a sea anemone. That's the name of the wiggly sea garden!", beat="fact", tag="fact: it lives in a sea anemone",
      cam2=(GX, 690, 1060), props=[GARD()], hide=["tula"],
      fx=[*SWAY(0.02, 15), CF_TAIL(0.02, 21), ("to", "w:among", "#{p}g-cf", {"y": 40, "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "it tucks in among the arms")],
      words=[("w:among", "AMONG THE ARMS", .3, .26, .6, "pill"), ("w:anemone.", "SEA ANEMONE", .72, .26, .7, "sun")]),
    S("reef", (GX, 660, 1300), "The anemone's arms sting other fish. But the clownfish isn't bothered by them at all.", beat="fact", tag="fact: the arms sting other fish",
      cam2=(GX, 670, 1200), props=[GARD(), prop("rf", A24.reeffish, 780, 500, .8)], hide=["tula"],
      fx=[("fromto", 0.02, "#{p}rf-f1", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), *SWAY(0.02, 13), CF_TAIL(0.02, 21), CF_WIG("w:clownfish", 5), ("fromto", 0.02, "#{p}rf", {"x": 0}, {"x": -400, "duration": 6.0, "ease": "none"}, "the other fish keep away"), WIGGLE(0.1, 9)],
      words=[("w:other", "OTHER FISH: NO!", .32, .22, .5, "pill"), ("w:isn't", "CLOWNFISH: OKAY!", .72, .22, .5, "sun")]),
    S("reef", (920, 630, 1500), "So that's why it zipped inside! Its home keeps it safe, and it stays close to home.", who="tula", beat="solution", tag="Tula: its home keeps it safe",
      cam2=(940, 630, 1420), actors=[T(620, 640, .5)], props=[GARD()],
      fx=[*SWAY(0.02, 11), CF_TAIL(0.02, 11), ("face", 0.02, "tula", "wow"), ("face", "w:safe,", "tula", "happy"), ("nod", "w:safe,", "tula")],
      words=[("w:safe,", "SAFE AT HOME!", .72, .26, .7, "sun")]),
    S("reef", GCAM, "The clownfish swims a happy little loop, then tucks back in, snug among the wiggly arms.", beat="solution", tag="a happy little loop",
      cam2=(GX, 690, 1100), props=[GARD()], hide=["tula"],
      fx=[*SWAY(0.02, 13), CF_TAIL(0.02, 21), CF_LOOP("w:loop,", 2.6), ("to", "w:tucks", "#{p}g-cf", {"y": 50, "duration": .8, "ease": "sine.inOut"}, "it tucks back in")],
      words=[("w:loop,", "WHEE!", .3, .3, .9, "sun"), ("w:snug", "SNUG!", .72, .3, .8, "pill")]),
    # ------------------------------------------------------------ the song moment: Tula SAYS the rhyme, then the tune on instruments
    S("reef", (920, 630, 1500), RHYME, who="tula", beat="solution", tag="the sea garden rhyme",
      cam2=(940, 630, 1440), actors=[T(620, 640, .5)], props=[GARD()],
      fx=[*SWAY(0.02, 15), ("fromto", 0.02, "#{p}g-cf", {"y": 50, "opacity": 1}, {"y": 50, "opacity": 1, "duration": .1}, ""), CF_TAIL(0.02, 21), ("face", 0.02, "tula", "happy"),
          FLAP(0.2, 9, .8), ("nod", "w:white,", "tula"), ("nod", "w:low,", "tula")],
      words=[("w:Wiggly", "WIGGLY ARMS!", .72, .2, .5, "pill"), ("w:home", "A SNUG HOME!", .72, .29, .5, "sun"), ("w:peek!", "PEEK!", .5, .2, .55, "pill")]),
    S("rainbowreef", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the sea garden tune", cam2=(1000, 540, 1760),
      actors=[MR(), T(560, 540, .45)], props=[GARDR()],
      fx=[*SWAY(0.02, 9), ("fromto", 0.02, "#{p}g-cf", {"y": 30, "opacity": 1}, {"y": 30, "opacity": 1, "duration": .1}, ""), CF_WIG(TB(1), 9), ("face", 0.02, "tula", "happy"),
          FLAP(0.1, 9, .8), TBOB(TB(1), 9), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("word", TB(0), "WIGGLY ARMS!", {"x": 760, "y": 180, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "A SNUG HOME!", .45, .26, .66, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening; the callback to the morning's question
    S("rainbowreef_eve", WIDE, "Now the sun is low, and the sea glows gold. Tula and Milo float beside the sea garden.", trans="iris", beat="ending", tag="evening at the garden",
      cam2=(1000, 540, 1820), actors=[MR(), T(560, 520, .45)], props=[GARDR()],
      fx=[*SWAY(0.02, 13), ("fromto", 0.02, "#{p}g-cf", {"y": 30, "opacity": 1}, {"y": 30, "opacity": 1, "duration": .1}, ""), CF_WIG(0.3, 9), ("face", 0.02, "tula", "happy"), TBOB(0.2, 9, 6)],
      words=[("w:gold.", "GOLDEN SEA", .4, .26, .7, "sun")]),
    S("rainbowreef_eve", MRC, "This morning we wondered, who lives in the wiggly sea garden? Now we know!", beat="ending", tag="Milo: now we know",
      props=[SFE()], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:know!", "milo"), ("lookat", "w:garden?", "milo", -10)],
      words=[("w:know!", "NOW WE KNOW!", .3, .24, .7, "sun")]),
    S("rainbowreef_eve", (860, 520, 1100), "Goodnight, little clownfish! I'll come back tomorrow, slowly and softly, to say hello.", who="tula", beat="ending", tag="Tula: goodnight, clownfish",
      cam2=(860, 520, 1040), actors=[T(560, 520, .45)], hide=["milo"], props=[GARDR(), HEART(RX + 40, RY - 330)],
      fx=[*SWAY(0.02, 11), ("fromto", 0.02, "#{p}g-cf", {"y": 30, "opacity": 1}, {"y": 30, "opacity": 1, "duration": .1}, ""), CF_WIG(0.2, 9), ("face", 0.02, "tula", "happy"),
          ("nod", "w:Goodnight,", "tula"), *HEART_UP("w:tomorrow,")],
      words=[("w:Goodnight,", "GOODNIGHT!", .5, .24, .7, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from the wiggly sea garden?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:garden?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("reef", (GX - 80, 620, 1600), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, props=[GARD()], hide=["tula"],
                  fx=[*SWAY(0.02, 13), ("fromto", 0.02, "#{p}g-cf", {"y": 40, "opacity": 1}, {"y": 40, "opacity": 1, "duration": .1}, ""), CF_TAIL(0.02, 21),
                      ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("reef", FISHC if n % 2 else GCAM, line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", props=[GARD()], hide=["tula"],
                  cam2=(GX + 20, 650, 600) if n % 2 else (GX, 690, 1080),
                  fx=[*SWAY(0.02, 9), CF_TAIL(0.02, 21), CF_WIG(0.3, 5)],
                  words=[(f"w:{line.split()[0]}", word, .5, .2, .8, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("rainbowreef_eve", WIDE, "What a gentle day at the reef. Thank you, Tula, my kind and patient friend!", beat="ending", tag="goodbye friends",
      cam2=(1000, 540, 1820), actors=[MR(), T(560, 520, .45)], props=[GARDR()],
      fx=[*SWAY(0.02, 11), ("fromto", 0.02, "#{p}g-cf", {"y": 30, "opacity": 1}, {"y": 30, "opacity": 1, "duration": .1}, ""), CF_WIG(0.3, 7), ("face", 0.02, "tula", "happy"),
          ("hop", "w:Thank", "milo"), ("nod", "w:patient", "tula")],
      words=[("w:Thank", "THANK YOU, TULA!", .45, .26, .66, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("rainbowreef_eve", MRC, SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", hide=["tula"], cam2=(RT[0] - 60, 200, 1150), props=[SFE()],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .3, .22, .7, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: the clownfish peeking out of the pink sea anemone; 1-2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep58": {"place": "reef", "cam": (1250, 620, 760), "actors": [],
                "props": [(A.garden, 1250, 1010, 1.25)],
                "words": [("PEEK-A-BOO!", 960, 150, 140, "sun", -4)]},
}
