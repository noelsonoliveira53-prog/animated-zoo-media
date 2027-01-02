"""za_ep79 - Milo's Zoo Adventures: "Who Is Building a Wall Across the Stream?" (cartoon adventure, the 3D music-and-sync process: "beat").
Night forest week: Hazel the hedgehog, Milo the bluebird and a beaver (new drawing, art_za_ep79, no voice: it chews, stacks, swims, carries mud).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz drawn by
quiz.pick at the end. Also VIRAL PACKAGING, MAIN INTRO, GOODBYE: LIKE AND SUBSCRIBE and the STOP rule (the rhyme is SAID, the tune is played).

The story: frame one shows the builder itself, a stick in its big orange teeth, on top of the wall. Right after the intro it is still there, big and
still chomping, while Hazel says what she wants (strategy s179884284401): her little stream has become a big pond, her stepping stones are under
the water, and her crunchy leaf pile is on the other side. SO she says hello, BUT the builder is shy, slaps its tail and dives: obstacle 1 (out of
reach: the pond is wide and deep). SO they come back in the sunshine, BUT nobody builds by day and Hazel, a night animal, falls asleep: obstacle 2
(the wrong time). SO at night Hazel pulls out one stick to make a little door, BUT the wall is packed with mud, and when the stick pops out the
water runs away through the hole: obstacle 3 (she has made a problem herself). Low moment: she spoiled somebody's work (sad, no crying). Her own
idea: if her roof had a hole she would come running; so be quiet and let the sound of the water call the builder. It comes (that is what running
water does to a beaver), Hazel says sorry and gives the stick back, and they mend the wall together. Why the pond: the beaver's front door is under
the water. Ending: the finished wall goes from one bank to the other, so it is her bridge to the leaves (callback to the first scene).
Nobody is hurt, lost, crying, trapped or chased; nobody swims or wades except the beaver.

FACTS, read at the source on Jan 1 2027, about 9:10-9:30 PM ET (pages found by a web search, read by the session's page reader from stored copies, which
quoted them verbatim, each under 125 characters):
 [SI1]  Smithsonian's National Zoo, 8 Facts to Celebrate International Beaver Day: "Beavers build watertight dams made of woven sticks, reeds, branches
        and saplings caulked together with mud and rocks."; "Beavers have long incisors that get their orange color from an iron-rich protective coating
        of enamel."; "Beavers are primarily nocturnal and tend to be most active at night."; "Beavers slap their tails on the water to indicate danger.";
        "A lodge can have multiple underwater entrances"; "provide brand new habitat for small fish and other aquatic wildlife."
 [SI2]  Smithsonian's National Zoo, Beaver: "The tail is used as a rudder in swimming, as a balance prop while working on land"
 [ACAD] National Park Service, Acadia: "carrying mud and stones with their fore-paws and timber between their teeth to build well-maintained dams.";
        "nocturnal creatures that almost always work at night."
 [ROMO] National Park Service, Rocky Mountain: "Large orange-colored teeth continue growing throughout their lives"; "The pond created by the beaver dam
        protects the colony from predators"; "Beaver form nuclear families of a pair of adults, yearlings and the kits."
 [KAWW] National Park Service, Katahdin Woods and Waters: "Lodges are hollow stick structures with two underwater entrances."; "The interior structure
        is warm and dry."; "Beavers have large, flat tails that help them steer while swimming."
 [GAAR] National Park Service, Gates of the Arctic: "The dam is constantly maintained to keep the water at the same level"
 [MDC]  Missouri Department of Conservation, Leave it to Beavers: "A beaver's front teeth are chainsaw-sharp and never stop growing."; "Running water sounds
        like a fire alarm to a beaver."; "The tiniest trickle spurs the whole family into action to patch up the leak."; "Soon, the new habitat hums with
        life as ducks, herons, and muskrats move in."; babies "called kits."
 [BIO]  BioKIDS, University of Michigan: "Beaver dams create ponds that provide homes for many other animals."
 [NG]   National Geographic, Hedgehog: "They usually sleep in this position during the day and awaken to search for food at night."
 NOT said on purpose: that a beaver pats mud with its tail (no page says so; the story shows front paws only); predators and danger (the tail slap is
 told as "careful, somebody's here"); iron in the teeth; the freezing of ponds; that hedgehogs eat berries (no page read today says so: the premise's
 other side of the stream is a leaf pile).
 The story's own, said by no page: that a beaver comes up to a hedgehog and lets her help, the crossing on top of the dam, the leaf pile, Milo's wall.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep17 as A17                # leafpile, zzz, hedgehog points (read only)
import art_za_ep79 as A
from art_za_ep79 import HOLE, DT
import kit as _kit
from kit import Kit, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band, and hold={"WORD": seconds} so that two words on one spot never stack (za_ep78's helper)."""
    ws = kw.pop("words", ()); c2 = kw.get("cam2"); ref = cam
    if isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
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
    hold = kw.pop("hold", {}); sh = _kit.S(place, cam, say, words=out, **kw)
    for fx in sh["fx"]:
        if fx[0] == "word" and fx[2] in hold: fx[3]["hold"] = hold[fx[2]]
    return sh


EP = {"id": "za_ep79", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Who Is Building a Wall Across the Stream?", "thumb_text": "CHOMP CHOMP!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is building a wall across the stream? Hazel the hedgehog's little stream has turned into a great big pond, and her crunchy "
                      "leaf pile is on the other side! But the builder is shy, and dives under the water. In the sunshine, nobody builds at all. And when "
                      "Hazel pulls out just one stick, trickle, trickle, trickle! Then she has a kind idea, and somebody with big orange teeth comes "
                      "swimming. A gentle night forest story for ages 2-6 about saying sorry and mending things together, with a little tune and a quiz "
                      "at the end.\n"
                      "Kids see that a beaver's front teeth are orange and never stop growing, that it carries sticks in its teeth and mud in its front "
                      "paws, that beavers are busiest at night, that the sound of running water brings a beaver to fix its dam, that the front door of "
                      "a beaver's home is under the water while the inside is warm and dry, and that ducks, herons and little fish move into the pond.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (8 Facts to Celebrate International Beaver Day; Beaver); National Park Service "
                      "(Acadia, Rocky Mountain, Katahdin Woods and Waters, and Gates of the Arctic: beavers); Missouri Department of Conservation (Leave "
                      "it to Beavers); BioKIDS, University of Michigan (Castor canadensis); National Geographic (Hedgehog)."),
      "tags": ["beaver for kids", "beaver cartoon", "beaver facts for kids", "beaver dam", "beaver dam for kids", "how do beavers build dams", "beaver lodge",
               "night animals for kids", "nocturnal animals for kids", "hedgehog cartoon", "forest animals for kids", "pond animals for kids",
               "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

GN = 945                                                                   # the near bank of the pond, the wood
DZ = lambda x, y=DT, s=.62, f=False: ("hazel", "hedgehog", x, y, s, f)     # Hazel on the bank or the top of the dam
HZ = lambda x, y=GN, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.55: ("milo", "milo", x, y, s, False, True)            # Milo flying
MS = lambda x, y=GN, s=.5: ("milo", "milo", x, y, s)                       # Milo standing
BV = lambda x, s=1.0, f=True, y=DT - 4: ("bv", "beaver", x, y, s, f)
BS = lambda x, y=655, s=.8, f=False, who="bs": (who, "beaver_swim", x, y, s, f)

STAGES = {
    "dam_night": [DZ(270), MI(520, 470)], "dam_day": [DZ(300), MI(560, 470)], "dam_dawn": [DZ(300), MI(560, 470)],
    "pond_night": [HZ(300), MI(640, 520)], "pond_day": [HZ(300), MI(640, 520)], "pond_dawn": [HZ(300), MI(640, 520)],
    "stumpwood": [HZ(480), MI(800, 480)], "lodgecut": [("bu", "beaver_under", 250, 820, .9)], "zoo_eve": [MI(1180, 440, .6)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C = K.P, K.C
DW, DW2 = (960, 560, 1880), (940, 560, 1740)                 # the whole dam, bank to bank
PW, PW2 = (960, 640, 1860), (950, 650, 1730)                 # the whole pond
CH = lambda place, w=780, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)
MC = lambda place, w=820, dx=0, dy=-30, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)

LOOK = lambda at, a, who="hazel": ("lookat", at, who, a)
FACE = lambda at, f, who="hazel": ("face", at, who, f)
HOP = lambda at, who="hazel": ("hop", at, who)
NOD = lambda at, who="hazel": ("nod", at, who)
SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)
ON = lambda sel, at=0.02: ("fromto", at, sel, {"opacity": 1}, {"opacity": 1, "duration": .04}, "")
OFF = lambda sel: ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .04}, "")
SHOW = lambda at, sel, what="", d=.15: ("to", at, sel, {"opacity": 1, "duration": d}, what)
HIDE = lambda at, sel, what="", d=.15: ("to", at, sel, {"opacity": 0, "duration": d}, what)
MOVE = lambda at, pid, dx, d, dy=0, ease="sine.inOut", what="", delay=0: ("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "delay": delay, "ease": ease}, what)
STK = lambda who="bv": ON("#{p}%s-stk" % who)                # the stick in its teeth
LEAN = lambda at, a, who="bv", d=.5, what="": ("to", at, "#{p}%s-neck" % who, {"rotation": a, "svgOrigin": "110 -190", "duration": d, "ease": "power2.inOut"}, what)


def CHEW(at, d, who="bv", a=5, what="chomp, chomp, chomp"):
    return ("to", at, "#{p}%s-neck" % who, {"rotation": a, "svgOrigin": "110 -190", "duration": .17, "yoyo": True, "repeat": int(d / .17) | 1, "ease": "sine.inOut"}, what)


def PUSH(at, who="bv", dx=36, n=2, what="it pushes the stick in"):
    return ("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.inOut"}, what)


def PAWS(at, a=-52, who="bv", d=.45, what="two front paws full of mud"):
    return [("to", at, "#{p}%s-fl" % who, {"rotation": a, "svgOrigin": "76 -130", "duration": d, "ease": "power2.inOut"}, what), ("to", at, "#{p}%s-fl2" % who, {"rotation": a, "svgOrigin": "118 -130", "duration": d, "ease": "power2.inOut"}, "")]


def PAT(at, n=3, who="bv", a=-16, what="pat, pat, pat"):
    return [("to", at, "#{p}%s-%s" % (who, l), {"rotation": "+=%d" % a, "svgOrigin": "%d -130" % o, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what if l == "fl" else "") for l, o in (("fl", 76), ("fl2", 118))]


TR = lambda pid="tr": prop(pid, A.trickle, *HOLE, 1.0)
def FLOW(at=0.02, d=9, pid="tr"):
    return [("fromto", at, "#{p}%s-dr" % pid, {"y": -24}, {"y": 26, "duration": .42, "repeat": int(d / .42), "ease": "none"}, "the water runs out"),
            ("to", at, "#{p}%s-sp" % pid, {"scaleX": 1.15, "svgOrigin": "0 212", "duration": .21, "yoyo": True, "repeat": int(d / .21) | 1}, "")]
LO = lambda pid="lo", x=HOLE[0], y=HOLE[1]: prop(pid, A.loose, x, y, 1.0)
WIG = lambda at, n=3, a=6, pid="lo", what="the stick wiggles": ("to", at, "#{p}%s-in" % pid, {"rotation": a, "svgOrigin": "0 20", "duration": .11, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
SPL = lambda x, y, s=1.0, pid="sp": prop(pid, A.splash, x, y, s)
def SPLASH(at, pid="sp", what="splash!"):
    return [OFF("#{p}%s_w" % pid), ("to", at, "#{p}%s_w" % pid, {"opacity": 1, "duration": .04}, what), ("fromto", at, "#{p}%s-in" % pid, {"scaleY": .1, "scaleX": .6, "svgOrigin": "0 8"}, {"scaleY": 1, "scaleX": 1, "duration": .28, "ease": "power2.out"}, ""),
            ("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .4, "delay": .65}, "")]
RG = lambda x, y, s=1.0, pid="rg": prop(pid, A.rings, x, y, s)
RINGS = lambda at, pid="rg", n=3, d=1.3: ("fromto", at, "#{p}%s" % pid, {"scale": .25, "opacity": 1, "svgOrigin": "0 0"}, {"scale": 1.5, "opacity": 0, "duration": d, "repeat": n - 1, "ease": "sine.out"}, "ripples spread over the water")
SWIM = lambda at, who, dx, d, dy=0, ease="sine.inOut", what="it glides over the water": ("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what)
STEER = lambda at, d, who="bs": ("to", at, "#{p}%s-tail" % who, {"scaleY": .7, "svgOrigin": "-150 -40", "duration": .35, "yoyo": True, "repeat": int(d / .35) | 1, "ease": "sine.inOut"}, "its flat tail steers")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# Chord tones over C G F C: C E G C | B G D | F A C A | G E C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C4:1 E4:1 G4:1 C5:1 B4:1 G4:1 D4:1", "rest": 1},
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)
RHYME = "Chomp a stick, and carry it through! Scoop some mud, and pat it, too! Quick little stream, now stop and stay, and be a pond where ducks can play!"

BANK = [
    {"q": "What color are a beaver's front teeth? Orange, or blue?", "right": "ORANGE", "wrong": ["BLUE"], "rev": ("Orange! And they never stop growing.", "ORANGE!")},
    {"q": "What does a beaver build across a stream? A dam, or a ladder?", "right": "A DAM", "wrong": ["A LADDER"], "rev": ("A dam, made of sticks and mud!", "A DAM!")},
    {"q": "Where is the beaver's front door? Under the water, or up in a tree?", "right": "UNDERWATER", "wrong": ["IN A TREE"], "rev": ("Under the water, and then up, into a warm, dry room!", "SPLASH!")},
    {"q": "When is a beaver busiest? At night, or at lunchtime?", "right": "NIGHT", "wrong": ["LUNCHTIME"], "rev": ("At night! That's why nobody came in the sunshine.", "AT NIGHT!")},
    {"q": "How does a beaver carry its mud? In its front paws, or in a bucket?", "right": "FRONT PAWS", "wrong": ["A BUCKET"], "rev": ("In its front paws! Pat, pat, pat.", "PAT, PAT!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q); QS.append((_n, _q, _o, _c, _b["rev"]))

LEAF = lambda x=1755, s=.85, pid="lp": prop(pid, A17.leafpile, x, DT, s)
LAY = lambda x=420, y=690, s=.8, pid="ly": prop(pid, A.stick, x, y, s)

SHOTS = [
    # ------------------------------------------------------------ HOOK: frame one: the builder itself, a stick in its big orange teeth
    S("dam_night", (970, 540, 1340), "Who is building a wall across the stream? Chomp, chomp! One more stick, and one more stick, higher and higher!", who="hazel", q=True, beat="hook", tag="hook: the builder on the wall",
      cam2=(985, 530, 1220), actors=[BV(1000, 1.15, False)],
      fx=[STK(), CHEW(0.02, 3.2), PUSH("w:one", "bv", 40, 2), CHEW("w:more:2", 2.4), ("to", "w:higher", "#{p}bv", {"y": -26, "duration": .25, "yoyo": True, "repeat": 3}, "it stretches up higher")],
      words=[("w:Who", "WHO?", .15, .31, .8, "sun"), ("w:Chomp,", "CHOMP, CHOMP!", .165, .45, .42, "pill")]),
    S("dam_night", (900, 540, 1400), "I'm Milo the bluebird, and only yesterday, this stream was no deeper than a puddle!", beat="hook", tag="hook: Milo",
      cam2=(910, 530, 1290), actors=[BV(1050, 1.12, False), MI(430, 560, .62)],
      fx=[STK(), CHEW(0.02, 6), FACE(0.02, "wow", "milo"), HOP("w:Milo", "milo"), ("flap", "w:yesterday,", "milo", 3), HOP("w:puddle!", "milo")],
      words=[("w:Milo", "MILO!", .36, .22, .7, "sun"), ("w:puddle!", "JUST A PUDDLE!", .37, .2, .44, "pill")], hold={"MILO!": 1.5}),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
    # ------------------------------------------------------------ GOAL: same place, the builder still big and still chomping; Hazel says what she wants
    S("dam_night", (800, 550, 1540), "Just look at those big orange teeth! Hello, builder! I'm Hazel, and that's my little stream you're stopping up.", who="hazel", trans="iris", beat="goal", tag="Hazel: those big orange teeth",
      cam2=(810, 550, 1420), actors=[DZ(270), BV(1010, 1.15, False)],
      fx=[STK(), CHEW(0.02, 9), FACE(0.02, "wow"), HOP("w:big"), FACE("w:Hello,", "happy"), HOP("w:Hello,"), NOD("w:Hazel,"), LOOK("w:stream", -8), PUSH("w:stopping", "bv", 30, 1)],
      words=[("w:orange", "ORANGE TEETH!", .3, .24, .46, "sun"), ("w:Hello,", "HELLO!", .24, .4, .56, "pill")], hold={"ORANGE TEETH!": 2.6}),
    S("dam_night", (780, 550, 1460), "Now it's a great big pond! And my stepping stones are gone.", who="hazel", beat="goal", tag="Hazel: a great big pond",
      cam2=(800, 540, 1330), actors=[DZ(270), BV(1010, 1.15, False)],
      fx=[STK(), CHEW(0.02, 6), FACE(0.02, "happy"), LOOK("w:pond!", -10), FACE("w:stones", "sad"), PUSH("w:stepping", "bv", 34, 2), HOP("w:big"), LOOK("w:gone.", 6)],
      words=[("w:pond!", "A BIG POND!", .3, .24, .56, "sun")]),
    S("dam_night", (640, 560, 1240), "My crunchy leaf pile is way over there, on the other side. How do I get across?", who="hazel", beat="goal", tag="Hazel: how do I get across?",      # the draft's single shot stood still for 10.5 s: cut in two
      cam2=(660, 560, 1130), actors=[DZ(250), BV(990, .95)],
      fx=[STK(), CHEW(0.02, 1.4), FACE(0.02, "happy"), LOOK("w:over", -12), LOOK("w:other", -4), LEAN("w:crunchy", 8, what="the builder stops and looks at her"), ("blinkslow", "w:way", "bv", 1), LEAN("w:How", 0), HOP("w:How"), HOP("w:across?")],
      words=[("w:over", "OVER THERE!", .3, .22, .5, "pill"), ("w:How", "HOW?", .3, .22, .8, "sun")], hold={"OVER THERE!": 1.5}),
    # ------------------------------------------------------------ OBSTACLE 1: shy; it dives; the pond is wide and deep
    S("dam_night", (900, 540, 1540), "But the builder is shy! Into the pond it slides. Slap goes its wide, flat tail. And down it dives.", beat="obstacle1", tag="slap! the tail, and down it dives",
      cam2=(890, 540, 1430), actors=[DZ(340), BS(1020, 655, 1.0)], props=[SPL(780, 660, .9), SPL(1120, 662, 1.1, "s2"), RG(1120, 660, .8)],
      fx=[FACE(0.02, "wow"), SWIM(0.05, "bs", 60, 3.0, 0, "sine.out", "it slides into the pond"), ("to", "w:slides.", "#{p}bs-tail", {"rotation": 42, "svgOrigin": "-150 -40", "duration": .45, "ease": "power2.out"}, "up goes the flat tail"),
          ("to", "w:Slap", "#{p}bs-tail", {"rotation": 0, "svgOrigin": "-150 -40", "duration": .1, "ease": "power3.in"}, "slap!"), *SPLASH("w:Slap"), HOP("w:Slap"),
          SWIM("w:dives.", "bs", 40, .4, 50, "power2.in", "down it dives"), HIDE("w:dives.", "#{p}bs_w", "", .35), *SPLASH("w:dives.", "s2"), OFF("#{p}rg_w"), SHOW("w:dives.", "#{p}rg_w"), RINGS("w:dives.", n=2)],
      words=[("w:Slap", "SLAP!", .3, .26, .9, "sun"), ("w:dives.", "SPLASH!", .82, .24, .7, "pill")]),
    S("dam_night", MC("dam_night", 760, dx=60, stage=[MI(620, 430)]), "Ooh! I think that slap means, careful, somebody's here!", beat="obstacle1", tag="Milo: that slap means careful",
      cam2=MC("dam_night", 680, dx=50, stage=[MI(620, 430)]), actors=[MI(620, 430)], fx=[FACE(0.02, "wow", "milo"), HOP("w:slap", "milo"), ("flap", "w:careful,", "milo", 3), HOP("w:here!", "milo")],
      words=[("w:careful,", "CAREFUL!", .8, .3, .56, "sun")]),
    S("pond_night", PW, "So Hazel hurries along the bank to find it again. But there's only water, wide and still, with the moon floating in the middle.", trans="iris", beat="obstacle1", tag="only water, wide and still",
      cam2=PW2, actors=[HZ(60), MI(160, 470)], props=[RG(1180, 840, .8)],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 300, 3.0), ("fly", 0.1, "milo", 520, 440, 3.0), RINGS(0.3, n=4, d=1.6), LOOK("w:water,", -10), FACE("w:still,", "wow"), ("flap", "w:moon", "milo", 3)],
      words=[("w:find", "WHERE?", .42, .3, .56, "sun"), ("w:wide", "SO WIDE!", .69, .22, .7, "pill")]),
    S("pond_night", (560, 740, 1180), "I can see my stepping stones, right down there at the bottom! That's much too deep for little legs.", who="hazel", beat="obstacle1", tag="Hazel: my stepping stones",
      cam2=(560, 740, 1060), actors=[HZ(280)],
      fx=[FACE(0.02, "wow"), LOOK(0.1, 8), HOP("w:stones,"), LOOK("w:bottom!", 14), FACE("w:deep", "sad"), LOOK("w:legs.", 2)],
      words=[("w:stones,", "MY STONES!", .82, .64, .46, "sun"), ("w:deep", "TOO DEEP!", .82, .77, .46, "pill")]),
    S("pond_night", (1000, 600, 1500), "Milo flies out to look. No builder! Only a big, messy heap of sticks, right in the middle.", beat="obstacle1", tag="a messy heap of sticks",
      cam2=(1030, 600, 1340), actors=[MI(430, 520)], props=[RG(700, 800, .7)],
      fx=[FACE(0.02, "happy", "milo"), ("fly", 0.1, "milo", 740, 510, 2.4), RINGS(0.3, n=4, d=1.6), FACE("w:messy", "wow", "milo"), ("flap", "w:messy", "milo", 3), HOP("w:sticks,", "milo"), ("fly", "w:right", "milo", 790, 500, 1.0)],
      words=[("w:messy", "WHAT A MESS!", .6, .22, .5, "sun")]),
    S("pond_night", CH("pond_night", 800, stage=[HZ(300)]), "Then let's come back when it's sunny and bright!", who="hazel", beat="obstacle2", tag="Hazel: let's come back in the sunshine",
      actors=[HZ(300)], fx=[FACE(0.02, "happy"), HOP("w:back"), LOOK("w:sunny", -10), NOD("w:bright!"), LOOK("end", 4)],
      words=[("w:sunny", "SUNSHINE!", .76, .28, .56, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the wrong time of day
    S("pond_day", PW, "But in the morning, the pond is full of sunshine, and nobody is building at all. A fish goes plop. That's it.", trans="iris", beat="obstacle2", tag="nobody builds in the sunshine",
      cam2=PW2, actors=[HZ(120), MI(300, 470)], props=[prop("fi", A.fish, 1330, 850, .7), SPL(1640, 850, .6), RG(1640, 850, .6)],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 240, 2.4), ("fly", 0.1, "milo", 600, 450, 2.4), OFF("#{p}fi_w"), LOOK("w:nobody", -8), ("to", "w:fish", "#{p}fi_w", {"opacity": 1, "duration": .05}, "a fish jumps"), ("to", "w:fish", "#{p}fi_w", {"x": "+=330", "duration": .9, "ease": "none"}, ""),
          ("to", "w:fish", "#{p}fi_w", {"y": "-=190", "duration": .45, "yoyo": True, "repeat": 1, "ease": "power2.out"}, ""), ("fromto", "w:fish", "#{p}fi", {"rotation": -40, "svgOrigin": "0 0"}, {"rotation": 50, "svgOrigin": "0 0", "duration": .9}, ""), ("to", "w:plop.", "#{p}fi_w", {"opacity": 0, "duration": .06, "delay": .1}, ""),
          *SPLASH("w:plop."), OFF("#{p}rg_w"), SHOW("w:plop.", "#{p}rg_w"), RINGS("w:plop.", n=1), FACE("w:nobody", "wow")],
      words=[("w:nobody", "NOBODY?", .5, .24, .7, "sun"), ("w:plop.", "PLOP!", .84, .4, .6, "pill")], hold={"NOBODY?": 2.4}),
    S("stumpwood", (960, 660, 1780), "So they hunt for clues in the wood. And here's a funny one! A tree stump, with a point on top, like a pencil.", trans="iris", beat="obstacle2", tag="a stump like a pencil",
      cam2=(980, 680, 1580), actors=[HZ(200), MI(420, 530)], props=[prop("st", A.stump, 1180, 950, 1.15)],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 440, 4.0), ("fly", 0.1, "milo", 800, 500, 3.6), FACE("w:funny", "wow"), HOP("w:stump,"), ("to", "w:point", "#{p}st", {"scale": 1.05, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 3}, "the pointed stump"), LOOK("w:point", -10)],
      words=[("w:clues", "CLUES!", .62, .22, .6, "sun"), ("w:pencil.", "LIKE A PENCIL!", .74, .2, .46, "pill")], hold={"CLUES!": 2.0}),
    S("stumpwood", (1060, 740, 1200), "Look, tooth marks, all the way round! Somebody cut this down with nothing but their teeth.", who="hazel", beat="obstacle2", tag="Hazel: tooth marks all the way round",
      cam2=(1080, 735, 1060), actors=[HZ(740)], props=[prop("st", A.stump, 1180, 950, 1.15)],
      fx=[FACE(0.02, "wow"), LOOK(0.1, -12), LOOK("w:marks,", -2), LOOK("w:round!", -14), HOP("w:Somebody"), ("to", "w:cut", "#{p}st", {"rotation": 2, "svgOrigin": "0 0", "duration": .1, "yoyo": True, "repeat": 5}, "the stump"), NOD("w:teeth.")],
      words=[("w:marks,", "TOOTH MARKS!", .82, .24, .42, "sun"), ("w:teeth.", "JUST TEETH!", .83, .38, .42, "pill")]),
    S("dam_day", DW, "They wait by the wall, and they wait some more. The sun climbs up. And Hazel's eyes get smaller, and smaller, and...", trans="iris", beat="obstacle2", tag="Hazel gets sleepy",
      cam2=(760, 570, 1480), actors=[DZ(300), MI(860, 470)], props=[prop("zz", A17.zzz, 500, 560, .6)],
      fx=[FACE(0.02, "happy"), ("fromto", 0.02, "#{p}sun", {"y": 200}, {"y": 0, "duration": 9, "ease": "none"}, "the sun climbs"), OFF("#{p}zz_w"), ("blinkslow", "w:some", "hazel", 1), LOOK("w:climbs", -8), FACE("w:eyes", "sleepy"), ("blinkslow", "w:eyes", "hazel", 1), ("asleep", "w:smaller,:2", "hazel"), LOOK("w:smaller,:2", 12),
          SHOW("w:and:4", "#{p}zz_w", "Hazel is asleep", .3), ("to", "w:and:4", "#{p}zz", {"y": -20, "duration": .6, "yoyo": True, "repeat": 3}, "")],
      words=[("w:some", "STILL WAITING...", .36, .24, .46, "pill"), ("w:and:4", "ZZZZZ!", .37, .24, .7, "sun")], hold={"STILL WAITING...": 2.4}),
    S("dam_day", (440, 590, 900), "Hazel? Oh, of course! Hedgehogs sleep in the day, and wake up at night. Maybe our builder does, too!", beat="obstacle2", tag="Milo: maybe the builder sleeps in the day too",
      cam2=(440, 590, 800), actors=[DZ(280), MI(600, 560, .5)], props=[prop("zz", A17.zzz, 420, 540, .42)],
      fx=[("asleep", 0.02, "hazel"), LOOK(0.02, 12), ("to", 0.1, "#{p}zz", {"y": -20, "duration": .6, "yoyo": True, "repeat": 11}, "Hazel sleeps"), FACE(0.02, "happy", "milo"), HOP("w:course!", "milo"), ("flap", "w:sleep", "milo", 3), FACE("w:builder", "wow", "milo"), HOP("w:too!", "milo")],
      words=[("w:sleep", "SLEEPY DAY", .28, .24, .5, "pill"), ("w:night.", "BUSY NIGHT!", .3, .24, .5, "sun")], hold={"SLEEPY DAY": 2.0}),
    # ------------------------------------------------------------ OBSTACLE 3: one stick out, and the water runs away
    S("dam_night", (620, 560, 1240), "So when the moon comes up, they go back to the wall. And this time, Hazel has a plan.", trans="iris", beat="obstacle3", tag="back at the wall with a plan",
      cam2=(600, 570, 1100), actors=[DZ(120), MI(400, 500)], props=[LO()],
      fx=[FACE(0.02, "happy"), SCURRY(0.05, 200, 2.4), ("fly", 0.1, "milo", 800, 480, 2.4), NOD("w:plan."), LOOK("w:time,", -6), HOP("w:plan.")],
      words=[("w:plan.", "A PLAN!", .42, .22, .6, "sun")]),
    S("dam_night", C("dam_night", "hazel", "head", 760, 130, -10, stage=[DZ(320)]), "I'll take out just one stick. That makes a tiny door, and my stream can go back to being small.", who="hazel", beat="obstacle3", tag="Hazel: just one stick",
      cam2=C("dam_night", "hazel", "head", 680, 120, -10, stage=[DZ(320)]), actors=[DZ(320)], props=[LO()],
      fx=[FACE(0.02, "happy"), LOOK("w:one", -6), WIG("w:stick.", 2, 3, what="this stick"), HOP("w:tiny"), NOD("w:small.")],
      words=[("w:one", "JUST ONE!", .8, .26, .54, "sun"), ("w:small.", "SMALL AGAIN!", .8, .4, .44, "pill")]),
    S("dam_night", (520, 610, 980), "She pulls. It won't budge. She pulls harder! It's stuck fast, because every gap is packed with thick, sticky mud.", beat="obstacle3", tag="the stick is stuck fast",
      cam2=(540, 620, 860), actors=[DZ(345)], props=[LO()],
      fx=[FACE(0.02, "happy"), ("to", "w:pulls.", "#{p}hazel_w", {"x": "-=26", "duration": .25, "yoyo": True, "repeat": 3}, "Hazel pulls"), WIG("w:pulls.", 4, 3), FACE("w:budge.", "wow"), ("to", "w:harder!", "#{p}hazel_w", {"x": "-=40", "duration": .2, "yoyo": True, "repeat": 5}, "she pulls harder"), WIG("w:harder!", 6, 5), LOOK("w:gap", 10), NOD("w:sticky")],
      words=[("w:harder!", "HEAVE!", .78, .3, .6, "sun"), ("w:mud.", "STICKY MUD!", .78, .3, .46, "pill")], hold={"HEAVE!": 2.2}),
    S("dam_night", (500, 560, 1120), "So Milo helps her pull. One, two, three, and... pop! Out comes the stick, and down sits Hazel, bump!", beat="obstacle3", tag="pop! out comes the stick",
      cam2=(480, 570, 1020), actors=[DZ(345), MI(420, 470, .5)], props=[LO(), TR()],
      fx=[OFF("#{p}tr_w"), FACE(0.02, "happy"), ("fly", 0.1, "milo", 545, 590, .9), *[WIG(a, 2, 5, what="heave") for a in ("w:One,", "w:two,", "w:three,")], *[("to", a, "#{p}hazel_w", {"x": "-=24", "duration": .18, "yoyo": True, "repeat": 1}, "") for a in ("w:One,", "w:two,", "w:three,")],
          ("to", "w:pop!", "#{p}lo_w", {"x": "-=150", "y": "-=190", "duration": .35, "ease": "power2.out"}, "pop! out comes the stick"), ("to", "w:Out", "#{p}lo_w", {"x": "-=120", "y": "+=140", "duration": .4, "ease": "power2.in"}, ""), ("to", "w:pop!", "#{p}lo-in", {"rotation": -75, "svgOrigin": "0 20", "duration": .7}, ""),
          ("to", "w:pop!", "#{p}hazel_w", {"x": "-=90", "duration": .4, "ease": "power2.out"}, ""), ("to", "w:bump!", "#{p}hazel", {"rotation": -13, "svgOrigin": "-120 0", "duration": .16, "yoyo": True, "repeat": 1}, "down sits Hazel"), ("fly", "w:pop!", "milo", 620, 500, .5), FACE("w:pop!", "wow"), FACE("w:pop!", "wow", "milo"), SHOW("w:pop!", "#{p}tr_w"), *FLOW("w:pop!", 6)],
      words=[("w:One,", "1", .8, .26, .7, "pill"), ("w:two,", "2", .8, .26, .7, "pill"), ("w:three,", "3", .8, .26, .7, "pill"), ("w:pop!", "POP!", .82, .28, .9, "sun")], hold={"1": .5, "2": .5, "3": .8}),
    S("dam_night", (620, 720, 1000), "But now there's a hole in the wall. Trickle, trickle, trickle! The pond is running away.", beat="obstacle3", tag="trickle, trickle: a hole in the wall",
      cam2=(610, 730, 860), actors=[DZ(300)], props=[TR()],
      fx=[*FLOW(0.02, 8), FACE(0.02, "wow"), LOOK("w:hole", 12), HOP("w:hole"), LOOK("w:Trickle,:2", 16), FACE("w:running", "sad"), ("to", "w:running", "#{p}tr-fl", {"scaleX": 1.3, "svgOrigin": "0 0", "duration": .8}, "more water runs out")],
      words=[("w:hole", "UH-OH!", .78, .24, .6, "sun"), ("w:Trickle,", "TRICKLE...", .8, .4, .5, "pill")]),
    # ------------------------------------------------------------ LOW: she spoiled somebody's work (sad, nobody cries)
    S("dam_night", (500, 620, 940), "Oh no. Somebody worked all night on this, and I spoiled it. I was only thinking about my leaf pile.", who="hazel", beat="low", tag="Hazel: I spoiled it",
      cam2=(490, 620, 820), actors=[DZ(300)], props=[TR(), LAY(190, 728, .6)],
      fx=[*FLOW(0.02, 9), FACE(0.02, "sad"), LOOK(0.02, 12), ("blinkslow", "w:night", "hazel", 1), LOOK("w:spoiled", 4), ("blinkslow", "w:thinking", "hazel", 1), LOOK("w:pile.", 14)],
      words=[("w:worked", "ALL NIGHT...", .7, .22, .48, "pill"), ("w:only", "OH, HAZEL", .7, .36, .44, "sun")]),
    S("dam_night", (560, 660, 1000), "She tucks in a leaf, but the water washes it out. She tries a bigger leaf, and that one sails away, too.", beat="low", tag="the leaves wash away",
      cam2=(560, 680, 880), actors=[DZ(325)], props=[TR(), prop("l1", A.leaf, 480, 660, .6), prop("l2", A.leaf, 470, 650, .9)],
      fx=[*FLOW(0.02, 9), FACE(0.02, "sad"), OFF("#{p}l2_w"), NOD("w:tucks"), MOVE("w:tucks", "l1", 120, .7, 76, "power2.inOut", "a leaf in the hole"), MOVE("w:washes", "l1", 20, 1.0, 300, "power2.in", "the water washes it out"), HIDE("w:out.", "#{p}l1_w", "", .2),
          SHOW("w:tries", "#{p}l2_w"), NOD("w:bigger"), MOVE("w:bigger", "l2", 130, .6, 84, "power2.inOut", "a bigger leaf"), MOVE("w:sails", "l2", 50, 1.1, 310, "power2.in", "and it sails away"), LOOK("w:sails", 16)],
      words=[("w:out.", "WHOOPS!", .8, .24, .56, "sun"), ("w:away,", "AWAY IT GOES!", .8, .38, .42, "pill")], hold={"WHOOPS!": 2.2}),
    S("dam_night", (380, 590, 860), "Milo snuggles up close. It was an accident, Hazel. We'll say sorry. But first, we have to find them!", beat="low", tag="Milo: we'll say sorry",
      cam2=(380, 590, 760), actors=[DZ(330), MI(160, 420, .5)], fx=[FACE(0.02, "sad"), ("fly", 0.05, "milo", 85, 700, 1.3), FACE("w:accident,", "happy", "milo"), HOP("w:sorry.", "milo"), LOOK("w:accident,", -4), FACE("w:first,", "happy"), ("flap", "w:find", "milo", 2)],
      words=[("w:sorry.", "WE'LL SAY SORRY", .6, .24, .46, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Hazel's own idea: let the water call
    S("dam_night", (500, 610, 940), "Listen to that trickle! If my roof had a hole in it, I'd come running. So let's be quiet, and let the water do the calling!", who="hazel", beat="solution", tag="Hazel's idea: let the water call",
      cam2=(490, 610, 820), actors=[DZ(300)], props=[TR()],
      fx=[*FLOW(0.02, 10), FACE(0.02, "wow"), LOOK(0.1, 10), HOP("w:trickle!"), LOOK("w:roof", -8), FACE("w:running.", "happy"), NOD("w:quiet,"), HOP("w:calling!")],
      words=[("w:Listen", "LISTEN!", .68, .22, .6, "sun"), ("w:quiet,", "SHHHH...", .68, .36, .5, "pill")]),
    S("dam_night", (760, 580, 1500), "So they sit by the hole. Not a wiggle. Not a whisper. And far out on the pond, somebody lifts up two small ears.", beat="solution", tag="somebody hears it",
      cam2=(840, 570, 1300), actors=[DZ(300), MS(150, 700, .45), BS(1400, 650, .6, True)], props=[TR(), RG(1330, 656, .5)],
      fx=[*FLOW(0.02, 10), OFF("#{p}bs_w"), OFF("#{p}rg_w"), FACE(0.02, "happy"), ("blinkslow", "w:wiggle.", "hazel", 1), SHOW("w:far", "#{p}bs_w", "a head pops up out on the pond", .25), SHOW("w:far", "#{p}rg_w"), RINGS("w:far", n=3), ("to", "w:ears.", "#{p}bs-ear", {"rotation": -16, "svgOrigin": "128 -276", "duration": .12, "yoyo": True, "repeat": 5}, "its ears twitch"), LOOK("w:far", -6)],
      words=[("w:whisper.", "NOT A SOUND", .36, .22, .44, "pill"), ("w:ears.", "EARS UP!", .74, .22, .56, "sun")], hold={"NOT A SOUND": 1.8}),
    S("pond_night", PW, "Here it comes, gliding through the moonlight, with ripples trailing out behind, and its wide, flat tail to steer with.", trans="iris", beat="solution", tag="here it comes, gliding",
      cam2=(900, 660, 1660), actors=[BS(1560, 800, 1.05, True)], props=[],
      fx=[SWIM(0.05, "bs", -900, 8.5, 20, "none"), STEER(0.1, 8), ("to", "w:ripples", "#{p}bs-neck", {"rotation": -5, "svgOrigin": "110 -190", "duration": .5, "yoyo": True, "repeat": 3}, "its nose is up"), ],
      words=[("w:gliding", "HERE IT COMES!", .42, .28, .54, "sun"), ("w:steer", "TAIL TO STEER!", .78, .28, .46, "pill")]),
    S("dam_night", (620, 550, 1240), "It's you! I'm so sorry about the hole. I only wanted to cross over, and I didn't ask you first. Here's your stick back.", who="hazel", trans="iris", beat="solution", tag="Hazel says sorry",
      cam2=(630, 560, 1120), actors=[DZ(290), BV(900, .95)], props=[TR(), LAY(440, 676, .7)],
      fx=[*FLOW(0.02, 11), FACE(0.02, "wow"), HOP("w:you!"), FACE("w:sorry", "sad"), LOOK("w:hole.", 10), ("face", "w:sorry", "bv", "happy"), LEAN("w:hole.", 12), LEAN("w:ask", 0), FACE("w:Here's", "happy"), NOD("w:Here's"), MOVE("w:stick", "ly", 60, .5, -8, "power2.out", "Hazel pushes the stick over"), ("blinkslow", "w:first.", "bv", 1)],
      words=[("w:sorry", "SORRY!", .32, .24, .64, "sun")]),
    S("dam_night", (700, 560, 1100), "And ever so gently, the builder takes the stick in those big orange teeth.", beat="solution", tag="it takes the stick in its teeth",
      cam2=(700, 550, 960), actors=[DZ(290), BV(900, .95)], props=[TR(), LAY(500, 668, .7)],
      fx=[*FLOW(0.02, 9), FACE(0.02, "happy"), LEAN("w:gently,", 34), HIDE("w:takes", "#{p}ly_w", "it takes the stick", .1), ("to", "w:takes", "#{p}bv-stk", {"opacity": 1, "duration": .1}, ""), LEAN("w:stick", 0, d=.7), HOP("w:teeth."), CHEW("w:big", 1.2, a=4)],
      words=[("w:gently,", "SO GENTLY", .2, .3, .46, "pill")]),
    S("dam_night", (700, 600, 1180), "It's a beaver! And when a beaver hears running water, it knows just what to do. It's time to fix the dam!", beat="fact", tag="fact: running water brings a beaver",
      cam2=(710, 610, 1060), actors=[DZ(270), BV(905, .95)], props=[TR(), LO()],
      fx=[*FLOW(0.02, 9), STK(), OFF("#{p}lo_w"), FACE(0.02, "happy"), HOP("w:beaver!"), LEAN("w:water,", 14), LEAN("w:fix", 36, d=.35, what="in goes the stick"), HIDE("w:dam!", "#{p}bv-stk", "", .08), SHOW("w:dam!", "#{p}lo_w", "the stick is back in the wall", .08), ("to", "w:dam!", "#{p}tr-fl", {"scaleX": .5, "svgOrigin": "0 0", "duration": .5}, "less water runs out"), LEAN("end", 8)],
      words=[("w:beaver!", "A BEAVER!", .2, .3, .56, "sun"), ("w:dam!", "FIX THE DAM!", .2, .3, .46, "pill")], hold={"A BEAVER!": 3.2}),
    S("dam_night", (760, 600, 1120), "Next comes mud, scooped up in two front paws. Pat it here, pat it there. The trickle gets smaller, and smaller, and stops.", beat="fact", tag="fact: mud in its front paws",
      cam2=(740, 600, 980), actors=[BV(905, .95)], props=[TR(), prop("mp", A.mudpat, HOLE[0], HOLE[1], .1), prop("m2", A.mudpat, HOLE[0], HOLE[1] - 4, 1.0), LO()],
      fx=[*FLOW(0.02, 10), ("to", 0.02, "#{p}tr-fl", {"scaleX": .5, "svgOrigin": "0 0", "duration": .04}, ""), OFF("#{p}mp_w"), OFF("#{p}m2_w"), ON("#{p}bv-mud"), *PAWS(0.3), *PAWS("w:Pat", -34, d=.25, what="down on the hole"), HIDE("w:here,", "#{p}bv-mud", "", .1), ("fromto", "w:here,", "#{p}m2_w", {"opacity": 0}, {"opacity": 1, "duration": .12}, "mud in the gap"),
          *PAT("w:here,", 4), LEAN("w:here,", 16), ("to", "w:smaller,:1", "#{p}tr-fl", {"scaleX": .25, "svgOrigin": "0 0", "duration": .5}, "the trickle gets smaller"), *PAT("w:smaller,:1", 3), HIDE("w:stops.", "#{p}tr-fl", "the trickle stops", .3), LEAN("w:stops.", 0)],
      words=[("w:Pat", "PAT, PAT!", .18, .32, .56, "sun"), ("w:stops.", "ALL STOPPED!", .165, .32, .42, "pill")], hold={"PAT, PAT!": 2.6}),
    S("dam_night", (560, 580, 1160), "Can I do some? I've got very good paws for patting!", who="hazel", beat="solution", tag="Hazel helps with the mud",
      cam2=(580, 590, 1020), actors=[DZ(360), BV(930, .95)], props=[LO(), prop("m2", A.mudpat, HOLE[0], HOLE[1] - 4, 1.0), prop("m3", A.mudpat, 500, 712, .6)],
      fx=[FACE(0.02, "happy"), HOP("w:I"), OFF("#{p}m3_w"), ("face", "w:Can", "bv", "happy"), NOD("w:some?", "bv"), SHOW("w:good", "#{p}m3_w", "Hazel pats some mud"), ("to", "w:good", "#{p}hazel_w", {"y": "-=22", "duration": .14, "yoyo": True, "repeat": 7}, "pat, pat, pat"), *PAT("w:good", 4, what=""), HOP("w:patting!")],
      words=[("w:patting!", "TEAMWORK!", .33, .22, .6, "sun")]),
    S("dam_night", (1160, 550, 1060), "A beaver chews and chews, all its life. So it's very handy that its front teeth never stop growing!", beat="fact", tag="fact: teeth that never stop growing",
      cam2=(1190, 540, 900), actors=[BV(980, 1.15, False)],
      fx=[STK(), CHEW(0.02, 4.0), ("to", "w:front", "#{p}bv-teeth", {"scaleY": 1.3, "svgOrigin": "275 -172", "duration": .3, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the big orange teeth"), ("face", 0.02, "bv", "happy"), ("face", "w:growing!", "bv", "wow")],
      words=[("w:chews", "CHOMP!", .84, .22, .56, "pill"), ("w:growing!", "STILL GROWING!", .83, .2, .4, "sun")], hold={"CHOMP!": 2.6}),
    S("dam_night", CH("dam_night", 720, dx=130, stage=[DZ(300)]), "But why do you want such a great big pond? What's it for?", who="hazel", beat="solution", tag="Hazel: what is the pond for?",
      actors=[DZ(300)], fx=[FACE(0.02, "happy"), LOOK("w:great", -8), HOP("w:pond?"), LOOK("w:What's", 4), FACE("w:for?", "wow")],
      words=[("w:why", "BUT WHY?", .78, .28, .58, "sun")]),
    S("lodgecut", (880, 620, 1740), "Remember the messy heap? It's the beaver's home! And the front door is deep down, under the water.", trans="iris", beat="fact", tag="fact: the door is under the water",
      cam2=(860, 640, 1560), actors=[("bu", "beaver_under", -80, 800, .75)], props=[],
      fx=[SWIM(0.05, "bu", 560, 7.0, 40, "sine.inOut", "the beaver swims down to its door"), ("to", 0.1, "#{p}bu-tail", {"rotation": 14, "svgOrigin": "-150 -40", "duration": .3, "yoyo": True, "repeat": 23, "ease": "sine.inOut"}, ""), ("to", 0.1, "#{p}bu-bl", {"rotation": 16, "svgOrigin": "-100 30", "duration": .3, "yoyo": True, "repeat": 23, "ease": "sine.inOut"}, ""),
          ("to", "w:home!", "#{p}bu-neck", {"rotation": -8, "svgOrigin": "110 -190", "duration": .4}, "it looks up at its home")],
      words=[("w:home!", "HOME!", .2, .32, .7, "sun"), ("w:door", "FRONT DOOR", .17, .48, .46, "pill")]),
    S("lodgecut", (1080, 470, 1000), "Inside, it's warm and it's dry, and the whole family fits, even the babies. A baby beaver is called a kit.", beat="fact", tag="fact: warm and dry, and the kits",
      cam2=(1080, 460, 880), actors=[("ma", "beaver", 1235, 545, .5, True), ("k1", "beaver", 905, 545, .27), ("k2", "beaver", 1045, 545, .24)],
      fx=[("face", 0.02, "ma", "happy"), ("nod", "w:warm", "ma"), ("nod", "w:family", "ma"), ("to", "w:babies.", "#{p}k1_w", {"y": "-=34", "duration": .16, "yoyo": True, "repeat": 3}, "a kit hops"), ("to", "w:babies.", "#{p}k2_w", {"y": "-=28", "duration": .16, "yoyo": True, "repeat": 3, "delay": .2}, ""), ("nod", "w:kit.", "k1"), ("nod", "w:kit.", "k2"), ("blinkslow", "w:fits,", "ma", 1)],
      words=[("w:dry,", "WARM AND DRY!", .5, .26, .42, "pill"), ("w:kit.", "KITS!", .32, .42, .56, "sun")]),
    S("pond_night", PW, "And a pond is good for everybody! Ducks drop by, and little fish, and a tall, tall heron.", trans="iris", beat="fact", tag="fact: the pond is a home for others",
      cam2=PW2, actors=[HZ(260), MI(560, 430)], props=[prop("du", A.ducks, 820, 845, .75), prop("he", A.heron, 1590, 850, .9), prop("fi", A.fish, 1260, 850, .7)],
      fx=[FACE(0.02, "happy"), OFF("#{p}du_w"), OFF("#{p}he_w"), OFF("#{p}fi_w"), SHOW("w:Ducks", "#{p}du_w", "two ducks", .25), MOVE("w:Ducks", "du", 150, 7, 0, "none"), ("to", "w:fish,", "#{p}fi_w", {"opacity": 1, "duration": .05}, "a fish jumps"), ("to", "w:fish,", "#{p}fi_w", {"x": "+=240", "duration": .9, "ease": "none"}, ""), ("to", "w:fish,", "#{p}fi_w", {"y": "-=170", "duration": .45, "yoyo": True, "repeat": 1, "ease": "power2.out"}, ""), ("to", "w:fish,", "#{p}fi_w", {"opacity": 0, "duration": .06, "delay": .95}, ""),
          ("fromto", "w:fish,", "#{p}fi", {"rotation": -40, "svgOrigin": "0 0"}, {"rotation": 50, "svgOrigin": "0 0", "duration": .9}, ""), SHOW("w:tall,", "#{p}he_w", "a tall heron", .25), ("to", "w:heron.", "#{p}he-hd", {"rotation": -7, "svgOrigin": "40 -240", "duration": .5, "yoyo": True, "repeat": 3}, "the heron looks round"), HOP("w:heron."), HOP("w:fish,", "milo")],
      words=[("w:Ducks", "DUCKS!", .6, .22, .6, "sun"), ("w:fish,", "FISH!", .6, .22, .6, "pill"), ("w:heron.", "HERON!", .66, .22, .6, "sun")], hold={"DUCKS!": 1.0, "FISH!": 1.0}),
    # ------------------------------------------------------------ the rhyme (said), then the tune (instruments)
    S("dam_night", (700, 550, 1420), RHYME, who="hazel", trans="iris", beat="solution", tag="Hazel's rhyme",
      cam2=(720, 550, 1280), actors=[DZ(300), BV(1000, 1.0, False)], props=[],
      fx=[STK(), FACE(0.02, "happy"), NOD("w:Chomp"), CHEW(0.02, 2.4), HIDE("w:Scoop", "#{p}bv-stk", "", .1), SHOW("w:Scoop", "#{p}bv-mud", "", .1), *PAWS("w:Scoop", -40), HIDE("w:pat", "#{p}bv-mud", "", .1), *PAT("w:pat", 4), HOP("w:stop"), NOD("w:stay,"), ("sway", "w:pond", "hazel", 5), ("nod", "w:pond", "bv"), HOP("w:play!")],
      words=[("w:Chomp", "CHOMP!", .36, .24, .6, "sun"), ("w:pat", "PAT, PAT!", .36, .24, .56, "pill"), ("w:stop", "STOP!", .36, .24, .6, "sun"), ("w:play!", "QUACK!", .36, .24, .6, "pill")], hold={"CHOMP!": 2.2, "PAT, PAT!": 1.8, "STOP!": 2.0}),
    S("dam_night", DW, who="", sing=SING_PLAY, beat="song", tag="song: the builder's tune", cam2=(900, 560, 1620),
      actors=[DZ(290), MI(520, 440), BV(1020, 1.0, False)], props=[],
      fx=[STK(), FACE(0.02, "happy"), ("fromto", TB(0), "#{p}bv-neck", {"rotation": -6, "svgOrigin": "110 -190"}, {"rotation": 9, "svgOrigin": "110 -190", "duration": 30 / 96, "yoyo": True, "repeat": 31, "ease": "sine.inOut"}, "chomp to the tune"), ("bounce", TB(0), "bv", 18, 16), ("sway", TB(0), "hazel", 6, 16), *[HOP(TB(k), "milo") for k in (2, 6, 10, 14)], *[HOP(TB(k)) for k in (4, 12)]],
      words=[(TB(0), "CHOMP!", .5, .2, .8, "sun"), (TB(4), "STACK!", .7, .2, .8, "pill"), (TB(8), "SCOOP!", .5, .2, .8, "sun"), (TB(12), "PAT, PAT!", .7, .2, .8, "pill")], hold={"CHOMP!": 2.3, "STACK!": 2.3, "SCOOP!": 2.3}),
    # ------------------------------------------------------------ WARM ENDING: the wall is her bridge
    S("dam_dawn", DW, "By the time the sky turns pink, the dam is finished, all the way from this bank to that one.", trans="iris", beat="ending", tag="sunrise: the dam is finished",
      cam2=(960, 560, 1830), actors=[DZ(290), MI(520, 450), BV(1060, .95, False)], props=[LEAF()],
      fx=[FACE(0.02, "happy"), ("fromto", 0.02, "#{p}sun", {"y": 120}, {"y": 0, "duration": 6}, "the sun comes up"), ("nod", "w:finished,", "bv"), LOOK("w:way", -6), ("flap", "w:bank", "milo", 3), NOD("w:one.")],
      words=[("w:pink,", "PINK SKY!", .47, .24, .56, "sun"), ("w:finished,", "ALL DONE!", .47, .24, .56, "pill")], hold={"PINK SKY!": 1.7}),
    S("dam_dawn", CH("dam_dawn", 740, dx=130, stage=[DZ(300)]), "From this bank to that one? Milo, it isn't just a wall. It's a bridge!", who="hazel", beat="ending", tag="Hazel: it's a bridge!",
      cam2=CH("dam_dawn", 660, dx=120, stage=[DZ(300)]), actors=[DZ(300)], fx=[FACE(0.02, "wow"), LOOK("w:this", 4), LOOK("w:that", -8), HOP("w:Milo,"), FACE("w:bridge!", "happy"), HOP("w:bridge!")],
      words=[("w:bridge!", "A BRIDGE!", .78, .28, .6, "sun")]),
    S("dam_dawn", (1080, 560, 1640), "So over the top she trots, pitter patter, nice and dry, right to her very own leaf pile. Crunch!", beat="ending", tag="across the dam to the leaf pile",
      cam2=(1310, 560, 1380), actors=[DZ(460), MI(560, 430), BV(1060, .8, False, 640)], props=[prop("lp", A17.leafpile, 1780, DT + 6, 1.05), prop("cr", A17.crunch, 1700, 560, .8)], hide=["bv"],
      fx=[FACE(0.02, "happy"), SCURRY(0.1, 1210, 6.2), ("fly", 0.1, "milo", 1150, 420, 6.0), OFF("#{p}cr_w"), SHOW("w:Crunch!", "#{p}cr_w", "crunch!"), ("to", "w:Crunch!", "#{p}lp", {"scaleY": .8, "svgOrigin": "0 0", "duration": .12, "yoyo": True, "repeat": 3}, "the leaves crunch"), HOP("w:Crunch!")],
      words=[("w:pitter", "PITTER PATTER!", .62, .22, .5, "pill"), ("w:Crunch!", "CRUNCH!", .62, .22, .7, "sun")], hold={"PITTER PATTER!": 2.6}),
    S("dam_dawn", (180, 590, 900), "I made a wall, too! It's three twigs tall. And a ladybug has just walked right over it.", beat="ending", tag="Milo's own wall",
      cam2=(180, 600, 800), actors=[MS(20, 698, .6)], props=[prop("tw", A.twigwall, 270, 698, 1.15)],
      fx=[FACE(0.02, "happy", "milo"), HOP("w:wall,", "milo"), ("to", "w:ladybug", "#{p}tw-lb", {"x": 110, "y": -96, "duration": 1.0, "ease": "sine.inOut"}, "the ladybug climbs up"), ("to", "w:right", "#{p}tw-lb", {"x": 220, "y": 0, "duration": 1.0, "ease": "sine.inOut"}, "and down the other side"), FACE("w:ladybug", "wow", "milo"), HOP("end", "milo")],
      words=[("w:three", "3 TWIGS TALL!", .68, .3, .48, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our busy builder?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[HOP("w:Quiz", "milo"), HOP("w:remember", "milo"), HOP("w:builder?", "milo")])]


def _cue(question, i):
    """the cue of the i-th word of the question, with its number when the word is said more than once"""
    ws = question.split(); key = lambda w: w.strip(".,!?").lower(); n = sum(1 for w in ws[:i + 1] if key(w) == key(ws[i]))
    return f"w:{ws[i]}:{n}"


for n, question, options, correct, (line, word) in QS:
    ws = question.split(); r = options[correct]; w0 = f"w:{line.split()[0]}"; tag = f"quiz {n}: {r.lower()}"; mid = next(i + 1 for i, w in enumerate(ws) if w.endswith("?"))
    sg = ("signs", _cue(question, len(ws) - 1), options, correct, "wait:2.0"); mark = [(_cue(question, mid), "?", .33 if r == "NIGHT" else .1, .42, 1.3, "sun")]
    if r == "UNDERWATER":
        QUIZ.append(S("lodgecut", (900, 560, 1860), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[("bu", "beaver_under", 180, 800, .75)],
                      fx=[("to", 0.1, "#{p}bu-tail", {"rotation": 14, "svgOrigin": "-150 -40", "duration": .3, "yoyo": True, "repeat": 33, "ease": "sine.inOut"}, "it swims on the spot"), ("to", 0.1, "#{p}bu_w", {"y": "+=26", "duration": .7, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, ""), sg], words=mark))
        QUIZ.append(S("lodgecut", (760, 650, 1400), line, beat="quiz", part=0, tag=tag, cam2=(820, 620, 1240), actors=[("bu", "beaver_under", 180, 810, .75), ("ma", "beaver", 1235, 545, .5, True)],
                      fx=[SWIM(0.1, "bu", 330, 3.6, 30, "sine.inOut", "down to the door"), ("nod", "w:dry", "ma")], words=[(w0, word, .2, .32, .7, "sun")]))
    elif r == "NIGHT":
        QUIZ.append(S("dam_day", DW, question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[DZ(300)], fx=[FACE(0.02, "happy"), ("blinkslow", 1.5, "hazel", 1), LOOK(2.5, -6), HOP(5.2), sg], words=mark))
        QUIZ.append(S("dam_night", (1000, 550, 1400), line, beat="quiz", part=0, tag=tag, cam2=(1010, 550, 1260), actors=[BV(980, 1.1, False)], fx=[STK(), CHEW(0.02, 4)], words=[(w0, word, .2, .34, .6, "sun")]))
    else:                                    # the builder on its dam: orange teeth, the dam itself, mud in its front paws
        pw = r == "FRONT PAWS"; cm = {"ORANGE": (1100, 490, 1180), "A DAM": (930, 540, 1840), "FRONT PAWS": (1000, 510, 1400)}[r]
        QUIZ.append(S("dam_night", (1000, 520, 1640), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=[BV(960, 1.0, False)],
                      fx=([] if pw else [STK()]) + [CHEW(0.3, 1.5), ("nod", 3.0, "bv"), ("face", 4.4, "bv", "wow"), CHEW(5.6, 1.2), sg], words=mark))
        QUIZ.append(S("dam_night", cm, line, beat="quiz", part=0, tag=tag, cam2=(cm[0] + 10, cm[1], round(cm[2] * (.95 if r == "A DAM" else .88))), actors=[BV(980, 1.1, False)] + ([DZ(310)] if r == "A DAM" else []),
                      fx=([ON("#{p}bv-mud"), *PAWS(0.1, -40), *PAT("w:Pat,", 5)] if pw else [STK(), CHEW(0.02, 3.4)]) + ([("to", 0.3, "#{p}bv-teeth", {"scaleY": 1.3, "svgOrigin": "275 -172", "duration": .3, "yoyo": True, "repeat": 7}, "the orange teeth")] if r == "ORANGE" else []),
                      words=[(w0, word, .18 if r != "A DAM" else .32, .34 if r != "A DAM" else .3, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("dam_dawn", DW, "What a good bit of building! Thank you, Hazel, for saying sorry, and for mending it together. Sleep well!", beat="ending", tag="goodbye friends",
      cam2=(960, 560, 1830), actors=[DZ(290), MI(540, 440), BV(1060, .95, True)], props=[LEAF()],
      fx=[FACE(0.02, "happy"), HOP("w:Thank", "milo"), NOD("w:sorry,"), ("nod", "w:mending", "bv"), HOP("w:together.", "milo"), ("blinkslow", "w:Sleep", "hazel", 1), ("blinkslow", "w:Sleep", "bv", 1)],
      words=[("w:Thank", "THANK YOU, HAZEL!", .68, .22, .5, "sun"), ("w:Sleep", "SLEEP WELL!", .68, .22, .5, "pill")], hold={"THANK YOU, HAZEL!": 3.2}),
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[FACE(0.02, "happy", "milo"), HOP("w:Thank", "milo"), ("flap", "w:like", "milo", 4), HOP("w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
]

# thumbnail (thumb.py): one object: the beaver with a stick in its big orange teeth, on its dam, under the moon; none of the title's words
THUMBS = {
    "za_ep79": {"place": "dam_night", "cam": (1010, 545, 1200), "actors": [("beaver", 1000, 745, 1.3, False, 'gsap.set("#P-stk",{opacity:1});')], "props": [],
                "words": [("CHOMP", 300, 170, 158, "sun", -6), ("CHOMP!", 315, 325, 158, "sun", -6)]},
}
