"""zc_ep59: "How Does a Seal Breathe Under the Ice?" - a cartoon fact lesson (2D, Arctic week: Poppy the polar bear cub, Selma the ringed seal
and her pup Pebble), told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE", "A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one spring day at a little round hole in the sea ice. Cold open on the promise: a seal's face pops up through the hole. Part 1 (who
made this hole?): the hole blows bubbles at Poppy; does the ice have hiccups? Up pops Selma for a big breath; she swims like a fish but
breathes air; she scratched the hole with the claws on her front flippers and keeps it open while the ice grows (board); it is narrow on top
and wide below; "you walk on the top, I'll swim along the bottom", and down she goes. BUT where will she come up? Part 2 (how long can she
stay down?): under the ice; out goes the air, the nose shuts (board); Poppy guards the door while Selma has lunch; about three minutes, up to
forty-five (board); Poppy yawns, and Selma pops up behind her; Poppy runs over, she is gone again: lots of doors. SO she rests on the ice in
the sun, and keeps peeking at a heap of snow. Part 3 (what is in the heap?): it sneezes; a snow cave on top of another breathing hole; Selma
comes in through the floor; Pebble, her white woolly pup (board); wind outside, warm milk inside; Poppy was born in a snow den, too; Pebble's
first swim; tiny bubbles in Poppy's hole (callback): two heads pop up; the ice never had hiccups, it was breathing. Quiz, goodbye, the
like-and-subscribe line, the intro. Nobody is hurt, lost, scared or trapped; nobody hunts; Poppy stays off the roof of the cave.

FACTS, read at the source on Dec 21 2026, about 1:45-2:00 PM ET, by the session's page reader (verbatim quotes, some pages were stored copies):
 [NG] National Geographic, Ringed seal: "cone-shaped breathing holes-which the animals excavate in the ice using the claws of their front
   flippers"; "remaining submerged for up to 45 minutes"; "They build lairs-a kind of snow cave"; caption: "Before surfacing, ringed seals
   sometimes blow bubbles up their breathing hole"; "sticking close to breathing holes and cracks in the ice".
 [ADFG] Alaska Department of Fish and Game, Ringed Seal (PDF): "Ringed seals use their claws to maintain breathing holes"; "Females dig birth
   lairs in the snow above the breathing holes where they raise their pups."; "Pups are born covered in lanugo, a white wooly hair that insulates
   them until they can build fat reserves."; "long periods hauled out on the ice 'basking' in the sun"; "raising their heads every 20 seconds or
   so to look around"; "eat a variety of invertebrates, fish, and amphipods"; "arctic cod, saffron cod, shrimps".
 [OC1] Oceana, Ringed Seal: "using their sharp claws to maintain breathing holes in ice over 1.8 meters (6 feet) thick."
 [ADW] Animal Diversity Web, Pusa hispida: "Adults establish breathing holes in landfast ice as ice forms in autumn, which is then maintained by
   the seals heavy claws."; "they use multiple breathing holes"; "never far from a breathing hole while on ice"; "These lairs offer thermal
   protection to the pups against wind chill and cold weather"; "Swimming is taught by the mother within the first week of life."
 [NH] Natural Habitat Adventures, Ringed Seal Facts: "Cone-shaped and covered with an ice dome perforated by a tiny vent"; "Average dives for food
   last approximately 3 minutes"; "nursing them ... in the sheltered warmth of the protected den"; "This keeps them warm until they gain the layer
   of blubber needed for insulation."
 [SI] Smithsonian Ocean (pinnipeds): "Right before a dive, pinnipeds will exhale all the air out of their lungs"; "their blood can carry about three
   times the amount of oxygen as human blood."   [DW] Discover Wildlife: "Most of the oxygen required to sustain a seal on a dive is dissolved in
   its blood".   [WHOI] Woods Hole Oceanographic Institution, seals: "their nostrils close".
 [PBI] Polar Bears International, Top Mom and Cub Facts: "enter a maternity den in the fall, which is soon hidden under drifts of snow"; "In the
   late fall or early winter, they give birth"; "Twin cubs ... newly emerged from their snow den".
 "Eight of our stories": 45 minutes / about 5.5 minutes for one episode.
 Not facts, said as what happens in THIS story: the names, the hiccups, the sneeze, the submarine and ice-cream-cone pictures.
 Not used: that the bubbles check for bears, any hunting, dive depth (the pages disagree), when the white coat is shed (they disagree), the
 number of holes, that snow hides the cave from anyone.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep10            # "arctic_eve"
import art_zc_ep18            # "seal" lying on the ice
import art_zc_ep59 as A
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-58's helper)."""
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


EP = {"id": "zc_ep59", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "selma": {"voice": "bf_emma", "speed": .84, "pitch": 1, "formant": 1.05, "gain": .8}},
      "title": "How Does a Seal Breathe Under the Ice?", "thumb_text": "PEEKABOO!", "series": "Animal Facts with Milo",
      "description": ("How does a seal breathe under the ice? A little round hole in the frozen sea is blowing bubbles at Poppy the polar bear cub... and up pops "
                      "Selma the ringed seal for a big breath of air! Spend one day over and under the ice with Poppy, Selma and Milo the bluebird, and find "
                      "out what is hidden in the heap of snow: a gentle Arctic animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that seals swim like fish but breathe air; that ringed seals make breathing holes with the claws on their front flippers and "
                      "keep them open in thick ice; that they can stay under water for up to 45 minutes; and that a mother seal digs a snow cave over a "
                      "breathing hole for her white, woolly pup.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Ringed seal); Alaska Department of Fish and Game (Ringed Seal); Oceana (Ringed Seal); "
                      "Animal Diversity Web (Pusa hispida); Natural Habitat Adventures (Ringed Seal Facts); Smithsonian Ocean (Seals, sea lions and walruses); "
                      "Discover Wildlife (Why do seals breathe out when they dive?); Woods Hole Oceanographic Institution (Seals); Polar Bears International "
                      "(Top Mom and Cub Facts)."),
      "tags": ["how does a seal breathe under the ice", "seal for kids", "seal facts for kids", "ringed seal", "baby seal", "seal cartoon", "arctic animals for kids",
               "polar animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Poppy the polar bear cub",
               "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
G = 930; HX, HY = 1230, 965      # the snow where Poppy stands; the middle of her hole
PB = lambda x, f=False, y=G, s=.75: ("poppy", "bear", x, y, s, f)
MI = lambda x, y, s=.42: ("milo", "milo", x, y, s, False, True)
SE = lambda x=HX, y=HY, s=.9, k="seal_pop", n="selma": (n, k, x, y, s, False)
SW = lambda x, y, s=.42, f=False, n="selma", k="seal_swim": (n, k, x, y, s, f)
PU = lambda x, y=A.HOME_T + 4, s=.5, f=True: ("pebble", "pup", x, y, s, f)
UB = lambda x, f=False, s=.42: ("poppy", "bear", x, A.ICE_T - 6, s, f)            # Poppy on the ice, seen from the side
MEET = [SE(), PB(560), MI(850, 400)]
HOLE = [SE()]
STAGES = {"arctic": MEET, "underice": [SW(1010, 760), UB(760), MI(1220, 230, .3)], "icehome": [SW(880, 900), PU(1180)], "arctic_eve": MEET,
          "zoo_eve": [("milo", "milo", 960, 940, 1.0)], "paper": [], "paper_blue": [], "paper_pink": [], **INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ cameras
WIDE = (960, 560, 1920); WIDE2 = (960, 590, 1780)
def only(st, who): return dict(actors=st, hide=[a[0] for a in st if a[0] != who])
def SC(x=HX, y=HY, s=.9, w=900, dx=70, k=.92, st=None, who="selma", place=None):          # the seal in her hole, room for a word on the right
    c = (round(x + dx), round(y - 175 * s), w); pc = (x, round(y - 200 * s), round(1230 * s))
    d = dict(cam=c, cam2=(c[0], c[1], round(w * k)), pcam=W(pc, 1.06), pcam2=pc)
    if st: d.update(actors=st)
    return d
def PC(st=MEET, w=860, dx=-120, dy=10, k=.94):          # Poppy's face, room for words on the left (she faces right) or on the right
    a = next(x for x in st if x[0] == "poppy"); f = len(a) > 5 and a[5]
    c = C("arctic", "poppy", "head", w, -dx if f else dx, dy, stage=st); v = V("arctic", "poppy", "head", 1240, (90 if f else -90), 70, stage=st)
    return dict(cam=c, cam2=(c[0], c[1], round(w * k)), pcam=W(v, 1.05), pcam2=v, **only(st, "poppy"))
def BIRD(st=MEET, w=640):
    a = next(x for x in st if x[0] == "milo"); x, y, s = a[2:5]
    return dict(cam=(x, y - 100, w), cam2=(x, y - 100, round(w * .94)), pcam=(x, y - 100, 860), pcam2=(x, y - 100, 800), **only(st, "milo"))
BOARD = dict(cam=(960, 605, 1600), cam2=(960, 605, 1660), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))
HOLE_B = lambda y=570, s=1.0: prop("hb", A.holeboard, 960, y, s * .95, p=(960, y, .78 * s))
DIVE_B = lambda y=570, s=1.0: prop("db", A.diveboard, 960, y, s * .95, p=(960, y, .78 * s))
CLOCK_B = lambda y=570, s=1.0: prop("cb", A.clockboard, 960, y, s * .95, p=(960, y, .78 * s))
COAT_B = lambda y=570, s=1.0: prop("wb", A.coatboard, 960, y, s * .95, p=(960, y, .78 * s))

# ------------------------------------------------------------------ moves
DEEP = 410
SUNK = lambda who="selma": ("fromto", 0.02, "#{p}%s-up" % who, {"y": DEEP}, {"y": DEEP, "duration": .04}, "")
UP = lambda at, who="selma", d=.5: ("to", at, "#{p}%s-up" % who, {"y": 0, "duration": d, "ease": "back.out(1.7)"}, "%s pops up through the hole" % who)
DOWN = lambda at, who="selma", d=.45: ("to", at, "#{p}%s-up" % who, {"y": DEEP, "duration": d, "ease": "power2.in"}, "%s slips under the water" % who)
DIP = lambda at, who="selma", y=40, n=1: ("to", at, "#{p}%s-up" % who, {"y": y, "duration": .24, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s bobs in the water" % who)
RIP = lambda at, who="selma", n=2: ("fromto", at, "#{p}%s-rip" % who, {"opacity": .9, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 0, "scale": 1.05, "duration": .9, "repeat": n - 1, "ease": "sine.out"}, "rings on the water")
BREATH = lambda at, who="selma": ("fromto", at, "#{p}%s-h" % who, {"opacity": 0, "x": -40, "y": 20}, {"opacity": 1, "x": 30, "y": -30, "duration": .8, "yoyo": True, "repeat": 1, "ease": "sine.out"}, "a warm breath in the cold air")
def BUBS(at, n=5, m=5, pid="bb", dy=-150): return ("fromto", at, ",".join("#{p}%s-b%d" % (pid, k) for k in range(m)), {"opacity": 0, "y": 60, "scale": .4, "transformOrigin": "50% 50%"},
                                                   {"opacity": 1, "y": dy, "scale": 1.1, "duration": .8, "stagger": {"each": .16, "repeat": n - 1}, "ease": "sine.out"}, "bubbles come up")
BB = lambda x=HX, y=HY - 10, s=1.0, m=5: prop("bb", lambda p: A.bubs(p, m), x, y, s)
def SCRATCH(at, n=5): return [("to", at, "#{p}selma-fl", {"y": 20, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "scratch, scratch"), ("to", at, "#{p}selma-scr", {"opacity": 1, "duration": .3}, "")]
MOVE = lambda at, who, dx, d, dy=0, what="", ease="sine.inOut": ("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, what or "%s swims" % who)
ROT = lambda at, who, deg, d=.6: ("to", at, "#{p}%s" % who, {"rotation": deg, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, "%s turns" % who)
ROT0 = lambda who, deg: ("fromto", 0.02, "#{p}%s" % who, {"rotation": deg, "svgOrigin": "0 0"}, {"rotation": deg, "svgOrigin": "0 0", "duration": .04}, "")
def PADDLE(at, who="selma", n=5): return ("to", at, "#{p}%s-ff" % who, {"rotation": 34, "svgOrigin": "60 50", "duration": .34, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s paddles" % who)
MFLAP = lambda at, n=5: ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
SHOW = lambda at, sel, what="", d=.3: ("to", at, sel, {"opacity": 1, "duration": d}, what)
HIDE = lambda at, sel, what="", d=.25: ("to", at, sel, {"opacity": 0, "duration": d}, what)
HIDE0 = lambda sel: ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
PULSE = lambda at, sel, k=1.1, n=2, what="it pulses": ("to", at, sel, {"scale": k, "transformOrigin": "50% 50%", "duration": .24, "yoyo": True, "repeat": 2 * n - 1}, what)
SWIMBY = lambda at, d=5.0: [("to", at, "#{p}sn-s%d" % k, {"x": -(160 + 30 * k), "y": (-1) ** k * 26, "duration": d, "ease": "sine.inOut"}, "little fish and shrimps drift by" if k == 0 else "") for k in range(6)]
WIND = lambda at, n=2: ("fromto", at, ",".join("#{p}sw-s%d" % k for k in range(3)), {"x": -240, "opacity": 0}, {"x": 160, "opacity": .95, "duration": 1.2, "stagger": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the wind blows")
DRIFT = lambda x=1360, y=925, s=1.0: prop("dr", A.drift, x, y, s)
SHAKE = lambda at, n=7, dx=9, sel="#{p}dr": ("to", at, sel, {"x": dx, "duration": .07, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the snow shakes")
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "What did Selma pop up for? A breath of air, or a cup of tea?", "right": "AIR", "wrong": ["TEA"], "rev": ("air", "Air! Seals swim like fish, but they breathe like us.", "AHH!")},
    {"q": "What does Selma scratch the ice with? Her strong claws, or a spoon?", "right": "CLAWS", "wrong": ["A SPOON"], "rev": ("claws", "Her claws! They keep her front door open.", "SCRATCH!")},
    {"q": "How many doors does Selma have in the ice? Just one, or lots?", "right": "LOTS", "wrong": ["JUST ONE"], "rev": ("doors", "Lots! No wonder Poppy got so dizzy.", "LOTS!")},
    {"q": "What was inside the heap of snow? A snow cave, or a shoe shop?", "right": "A CAVE", "wrong": ["A SHOP"], "rev": ("cave", "A snow cave, with Pebble snuggled inside!", "ACHOO!")},
    {"q": "What color is Pebble's woolly coat? White, or green?", "right": "WHITE", "wrong": ["GREEN"], "rev": ("coat", "White! White and woolly, to keep him nice and warm.", "WHITE!")},
]

UW = (960, 560, 1920); UW2 = (960, 590, 1760)
BEHIND = 400                                   # the second hole in the wide shots of part 2 (behind Poppy) and the third one far away
SM = lambda x, y, s, n="selma": SE(x, y, s, n=n)
TWO = [SM(330, 965, .62), PB(900, False, G, .7), MI(1050, 420)]
FAR = [SM(1560, 900, .42), PB(520, False, G, .7), MI(1010, 400)]
REST = [("selma", "seal", 1240, 940, .95, False), PB(480), MI(820, 400)]
HEAP = [PB(520), MI(900, 380)]
IN = [SW(880, 610, .42), PU(1180)]            # Selma upright in the hole in the floor of the cave, Pebble beside it

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: a seal's face popping up through a hole
    S("arctic", say="How does a seal breathe under the ice? Look! Pop! She has her very own little round door!", q=True, tag="hook: a seal in a hole",
      fx=[DIP(0.1, y=26, n=2), DOWN("w:ice?", d=.4), UP("w:Pop!", d=.4), RIP("w:Pop!"), ("face", "w:Pop!", "selma", "wow"), BREATH("w:own"), DIP("w:door!", n=1)],
      words=[("w:Pop!", "POP!", .84, .3, .95, "sun", (.5, .32), 1.0)], **SC(w=820, dx=60, st=HOLE)),
    S("arctic", (790, 640, 1420), "I'm Milo the bluebird! My friend Poppy found that door this morning, because it went... blip!", tag="hook: Milo and Poppy",
      actors=[SE(), PB(500), MI(860, 520, .5)], cam2=(800, 640, 1320), props=[BB(1230, 950, .7, 3)], pcam=(700, 560, 1500), pcam2=(700, 560, 1420),
      fx=[SUNK(), HIDE0("#{p}bb"), MFLAP("w:Milo", 5), ("face", 0.02, "poppy", "happy"), ("nod", "w:Poppy", "poppy"), SHOW("w:went...", "#{p}bb", "", .05), BUBS("w:went...", 1, 3), ("face", "w:blip!", "poppy", "wow"), ("hop", "w:blip!", "poppy")],
      words=[("w:Milo", "MILO!", .78, .26, .7, "sun", (.62, .32), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
    # ---------------------------------------------------------------- PART 1: bubbles in the ice; up pops Selma; who made the hole; down she goes
    S("arctic", WIDE, "Good morning, snowy Arctic! Poppy pads across the frozen sea, and something in the ice goes blip, blip, blip.", part=1, trans="iris", tag="morning: Poppy walks",
      actors=[SE(), PB(180), MI(420, 420)], props=[BB()], cam2=(1000, 600, 1720), pcam=(800, 540, 2000), pcam2=(925, 540, 1920),
      fx=[SUNK(), HIDE0("#{p}bb"), ("walk", 0.1, "poppy", 400, 5.0), ("fly", 0.1, "milo", 800, 400, 4.6), ("face", 0.02, "poppy", "happy"), SHOW("w:something", "#{p}bb", "", .05), BUBS("w:something", 3), ("face", "w:blip,", "poppy", "wow")],
      words=[("w:morning,", "GOOD MORNING!", .73, .2, .7, "sun", (.5, .3), .65), ("w:blip,", "BLIP!", .74, .42, .8, "pill", (.68, .42), .7)]),
    S("arctic", say="Milo, come quick! There's a little round hole here, and it's blowing bubbles at me!", who="poppy", part=1, tag="Poppy: it's blowing bubbles",
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:quick!", "poppy"), LOOK("w:hole", 12), ("nod", "w:me!", "poppy")],
      words=[("w:bubbles", "BUBBLES?", .3, .22, .8, "sun", (.45, .32), .8)], **PC()),
    S("arctic", say="Big ones, small ones, wobbly ones! Do you think the ice has the hiccups?", part=1, tag="bubbles in the hole", props=[BB(s=1.1)],
      fx=[SUNK(), BUBS(0.05, 5), RIP(0.4, n=4), PULSE("w:hiccups?", "#{p}selma-rip", 1.1, 2, "the water wobbles")],
      words=[("w:hiccups?", "HICCUPS?", .78, .26, .8, "sun", (.5, .32), .8)], **SC(st=HOLE)),
    S("arctic", say="Whoosh! Up comes a round grey head, with long, long whiskers. And she takes a great big breath. Ahh!", part=1, tag="Selma pops up",
      fx=[SUNK(), UP("w:Up"), RIP("w:Up"), ("face", "w:round", "selma", "happy"), PULSE("w:whiskers.", "#{p}selma-neck", 1.05, 2, "her whiskers wiggle"), DIP("w:great", y=-24), BREATH("w:Ahh!")],
      words=[("w:Whoosh!", "WHOOSH!", .8, .24, .75, "sun", (.5, .32), .8), ("w:Ahh!", "AHH!", .82, .42, .75, "pill", (.8, .42), .6)], **SC(w=960, dx=90, st=HOLE)),
    S("arctic", say="Oh, hello! I'm Selma. I'm a ringed seal, and I popped up for some lovely fresh air.", who="selma", part=1, tag="Selma: hello",
      fx=[("face", 0.02, "selma", "happy"), DIP("w:hello!"), ("nod", "w:Selma.", "selma"), PULSE("w:ringed", "#{p}selma-neck", 1.04, 2, ""), BREATH("w:air.")],
      words=[("w:ringed", "RINGED SEAL", .8, .24, .55, "sun", (.5, .32), .7)], **SC(w=860, st=HOLE)),
    S("arctic", say="Air? But you live down there in the water, just like a fish!", who="poppy", part=1, tag="Poppy: like a fish!",
      fx=[("face", 0.02, "poppy", "wow"), LOOK("w:down", 12), LOOK("w:fish!", 0), ("hop", "w:fish!", "poppy")],
      words=[("w:fish!", "A FISH?", .3, .24, .8, "sun", (.45, .32), .8)], **PC(w=820)),
    S("arctic", say="Hee hee! I swim like a fish, but I breathe air, the same as you. So I always need a hole in the ice.", who="selma", part=1, tag="Selma: I breathe air",
      fx=[("face", 0.02, "selma", "happy"), DIP(0.1, n=2, y=22), BREATH("w:breathe"), ("nod", "w:you.", "selma"), RIP("w:hole", n=2)],
      words=[("w:breathe", "I BREATHE AIR", .8, .24, .5, "sun", (.5, .32), .65)], **SC(w=960, dx=80, k=.88, st=HOLE)),
    S("arctic", (900, 610, 1500), "But this ice is so hard! Stamp, stamp, stamp. Nothing! Who made your hole?", who="poppy", part=1, tag="Poppy stamps",
      actors=[SE(), PB(560), MI(850, 450)], cam2=(870, 640, 1360), pcam=(930, 520, 2060), pcam2=(930, 520, 1980),
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Stamp,", "poppy", 3), ("face", "w:Nothing!", "poppy", "sad"), ("face", "w:Who", "poppy", "wow"), ("nod", "w:hole?", "poppy"), DIP("w:Nothing!", n=2, y=20)],
      words=[("w:Stamp,", "STAMP!", .8, .24, .8, "sun", (.4, .32), .8)]),
    S("arctic", say="I did! I have strong claws on my front flippers. Scratch, scratch, scratch!", who="selma", part=1, tag="Selma: strong claws",
      fx=[("face", 0.02, "selma", "happy"), ("nod", "w:did!", "selma"), PULSE("w:claws", "#{p}selma-fl", 1.05, 2, "she shows her claws"), *SCRATCH("w:Scratch,")],
      words=[("w:claws", "CLAWS!", .82, .22, .75, "sun", (.5, .32), .8)], **dict(SC(w=960, dx=70, st=[SE(k="seal_claws")]), pcam=(HX, 845, 1230), pcam2=(HX, 845, 1160))),
    S("paper_blue", **BOARD, say="She starts when the ice is new and thin, and she keeps on scratching while it grows. It can grow as thick as a grown-up is tall!", part=1, tag="fact: scratching while the ice grows",
      props=[HOLE_B()],
      fx=[HIDE0("#{p}hb-thick,#{p}hb-man"), ("to", 0.3, "#{p}hb-s1", {"y": -14, "duration": .16, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "she scratches the thin ice"), SHOW("w:keeps", "#{p}hb-thick", "the ice is thick now", .4),
          ("to", "w:scratching", "#{p}hb-s2", {"y": -14, "duration": .16, "yoyo": True, "repeat": 19, "ease": "sine.inOut"}, "she scratches the thick ice"), SHOW("w:grown-up", "#{p}hb-man", "a grown-up beside the ice")],
      words=[("w:thin,", "THIN", .3, .2, .5, "sun", (.27, .3), .5), ("w:thick", "THICK!", .7, .2, .6, "sun", (.73, .3), .55)]),
    S("underice", (1010, 530, 1260), "From the side, it looks like an upside-down ice cream cone. Tiny at the top, and nice and wide at the bottom.", part=1, trans="iris", tag="the hole from the side",
      actors=[SW(1010, 600, .38), UB(730)], cam2=(1010, 520, 1150), pcam=(960, 540, 1400), pcam2=(960, 535, 1340),
      fx=[ROT0("selma", -84), ("face", 0.02, "poppy", "wow"), LOOK("w:side,", 14), PADDLE(0.2, n=8), MOVE("w:cone.", "selma", 0, 1.0, 40, "Selma bobs in her hole"), MOVE("w:wide", "selma", 0, .9, -30, "")],
      words=[("w:Tiny", "TINY", .7, .24, .55, "sun", (.78, .425), .5), ("w:wide", "WIDE", .72, .6, .75, "sun", (.8, .58), .6)]),
    S("arctic", say="So it's your front door! But what do you do down there, under all that ice?", who="poppy", part=1, tag="Poppy: your front door",
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:door!", "poppy"), LOOK("w:down", 14), ("face", "w:ice?", "poppy", "wow")],
      words=[("w:door!", "FRONT DOOR!", .32, .22, .62, "sun", (.45, .32), .7)], **PC(w=880)),
    S("arctic", say="Come along and see! You walk on the top, and I'll swim along the bottom. Ready?", who="selma", part=1, tag="Selma: come along",
      fx=[("face", 0.02, "selma", "happy"), DIP("w:see!"), ("nod", "w:top,", "selma"), DIP("w:bottom.", y=60), PULSE("w:Ready?", "#{p}selma-neck", 1.05, 2, "")],
      words=[("w:Ready?", "READY?", .82, .24, .75, "sun", (.5, .32), .8)], **SC(w=880, st=HOLE)),
    S("underice", UW, "And down she goes, with a flip of her flippers. Now, where will Selma pop up next?", part=1, tag="down she goes",
      actors=[SW(1010, 560, .42), UB(760), MI(560, 260, .32)], cam2=UW2, pcam=(1010, 600, 1640), pcam2=(1160, 600, 1640),
      fx=[ROT0("selma", 84), MOVE(0.1, "selma", 0, 1.1, 230, "Selma dives"), ROT(0.9, "selma", 8, .8), MOVE(1.2, "selma", 420, 4.4, 30, "Selma swims away under the ice"), PADDLE(0.8, n=6), ("face", 0.02, "poppy", "wow"), ("walk", "w:Now,", "poppy", 170, 2.0)],
      words=[("w:down", "DOWN!", .34, .72, .8, "sun", (.3, .6), .7), ("w:next?", "WHERE?", .74, .2, .7, "pill", (.7, .32), .65)]),
    # ---------------------------------------------------------------- PART 2: under the ice; how long; Poppy guards the wrong door; lots of doors; a rest, a peek
    S("underice", (700, 700, 1500), "Under the ice, everything is blue and quiet. Selma glides along, like a little grey submarine.", part=2, tag="Selma glides",
      actors=[SW(380, 800, .6)], cam2=(900, 720, 1400), pcam=(560, 740, 1500), pcam2=(900, 760, 1500),
      fx=[MOVE(0.05, "selma", 560, 6.4, 20, "Selma glides", "none"), PADDLE(0.4, n=7), PULSE("w:submarine.", "#{p}selma-tail", 1.12, 2, "a flick of her tail")],
      words=[("w:quiet.", "SO QUIET...", .8, .42, .6, "sun", (.5, .33), .7)]),
    S("paper", **BOARD, say="Before a dive she blows her air out, whoosh, and her nose shuts tight. She keeps what she needs in her blood!", part=2, tag="fact: air out, nose shut",
      props=[DIVE_B()],
      fx=[("fromto", "w:out,", "#{p}db-out", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 10, "duration": .5}, "the air goes out"), HIDE("w:nose", "#{p}db-out", "", .3), HIDE("w:shuts", "#{p}db-open", "", .1), SHOW("w:shuts", "#{p}db-shut", "her nose shuts", .1),
          SHOW("w:keeps", "#{p}db-blood", "her heart and her blood"), PULSE("w:blood!", "#{p}db-heart", 1.14, 3, "her heart beats")],
      words=[("w:out,", "WHOOSH!", .78, .3, .5, "pill", (.76, .32), .5), ("w:tight.", "SHUT!", .8, .3, .5, "sun", (.76, .32), .5), ("w:blood!", "IN HER BLOOD", .4, .78, .5, "sun", (.36, .66), .5)][1:]),
    S("arctic", say="I'll wait right here, next to her door. She'll be back any second. Any second now...", who="poppy", part=2, tag="Poppy guards the door",
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:door.", 12), ("nod", "w:back", "poppy"), LOOK("w:Any", 16), ("face", "w:now...", "poppy", "sleepy")],
      words=[("w:wait", "I'LL WAIT!", .3, .24, .68, "sun", (.45, .32), .75)], **PC(w=900)),
    S("underice", (900, 760, 1300), "But Selma is in no hurry at all. There are pink shrimps to nibble, and shiny little fish for lunch!", part=2, trans="iris", tag="Selma's lunch",
      actors=[SW(620, 820, .6)], props=[prop("sn", A.snacks, 1180, 800, .8)], cam2=(940, 780, 1200), pcam=(780, 800, 1500), pcam2=(840, 810, 1500),
      fx=[MOVE(0.05, "selma", 140, 5.6, -10, "Selma swims to lunch"), PADDLE(0.2, n=7), *SWIMBY(0.1, 6.5), ("nod", "w:nibble,", "selma"), HIDE("w:nibble,", "#{p}sn-s1", "", .2), HIDE("w:lunch!", "#{p}sn-s0", "", .2)],
      words=[("w:nibble,", "NIBBLE!", .4, .22, .65, "sun", (.36, .33), .65), ("w:lunch!", "LUNCH!", .76, .22, .65, "pill", (.68, .4), .65)]),
    S("arctic", say="Most of her dives take about three minutes. That's long enough to sing a whole song!", part=2, tag="Milo: three minutes",
      fx=[MFLAP("w:three", 5), ("hop", "w:sing", "milo"), MFLAP("w:whole", 7), ("hop", "w:song!", "milo")],
      words=[("w:three", "3 MINUTES", .5, .2, .7, "sun", (.5, .3), .75)], **BIRD()),
    S("paper_blue", **BOARD, say="But a ringed seal can stay under for forty-five minutes. You could watch eight of our stories in that time!", part=2, tag="fact: forty-five minutes",
      props=[CLOCK_B()],
      fx=[HIDE0("#{p}cb-long," + ",".join("#{p}cb-v%d" % k for k in range(8))), ("to", 0.1, "#{p}cb-seal", {"x": 40, "duration": 1.2, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the seal swims"), ("to", "w:stay", "#{p}cb-hand", {"rotation": 270, "svgOrigin": "0 0", "duration": 1.8, "ease": "power1.inOut"}, "the clock hand goes round"),
          SHOW("w:minutes.", "#{p}cb-long", "forty-five minutes", .4), ("to", "w:eight", ",".join("#{p}cb-v%d" % k for k in range(8)), {"opacity": 1, "duration": .15, "stagger": .16}, "eight little videos")],
      words=[("w:minutes.", "45 MINUTES!", .68, .2, .55, "sun", (.7, .3), .5)]),
    S("arctic", say="Eight whole stories? My eyes are getting so heavy. Yaaawn!", who="poppy", part=2, tag="Poppy yawns",
      fx=[("face", 0.02, "poppy", "wow"), ("face", "w:eyes", "poppy", "sleepy"), LOOK("w:heavy.", 14), LOOK("w:Yaaawn!", -8)],
      words=[("w:Yaaawn!", "YAWN!", .3, .24, .85, "sun", (.45, .32), .85)], **PC(w=840)),
    S("arctic", (900, 600, 1760), "Pop! There she is! But not at this door. She's way over there, behind Poppy's fluffy tail!", part=2, tag="Selma pops up behind Poppy",
      actors=TWO, props=[prop("h2", A.hole, 1390, 965, .62)], cam2=(820, 640, 1500), pcam=(690, 545, 1980), pcam2=(680, 545, 1900),
      fx=[SUNK(), UP("w:Pop!"), RIP("w:Pop!"), ("face", 0.02, "poppy", "sleepy"), ("face", "w:door.", "poppy", "wow"), DIP("w:over", n=2, y=30), ("hop", "w:tail!", "poppy"), MFLAP("w:There", 5)],
      words=[("w:Pop!", "POP!", .3, .34, .9, "sun", (.34, .32), .9)]),
    S("arctic", say="Hey! How did you get over there? I was guarding the door!", who="poppy", part=2, tag="Poppy: I was guarding the door",
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:Hey!", "poppy"), ("nod", "w:guarding", "poppy")],
      words=[("w:Hey!", "HEY!", .74, .24, .9, "sun", (.55, .32), .9)], **PC([SM(330, 965, .62), PB(900, True, G, .7)], w=840)),
    S("arctic", WIDE, "Poppy gallops over. But blip, Selma is gone again! And pop! Now she's far away, by the hills.", part=2, tag="gone again",
      actors=[SM(420, 975, .62), ("far", "seal_pop", 1440, 890, .42, False), PB(1080, True, G, .7), MI(1150, 380)], cam2=(960, 590, 1800), pcam=(900, 500, 2480), pcam2=(905, 500, 2400),
      fx=[("walk", 0.05, "poppy", -240, 2.0), DOWN("w:blip,"), RIP("w:blip,"), SUNK("far"), UP("w:pop!", "far"), RIP("w:pop!", "far"), ("face", "w:gone", "poppy", "wow"), ("fly", "w:And", "milo", 1010, 400, 1.0), DIP("w:hills.", "far")],
      words=[("w:blip,", "BLIP!", .2, .5, .7, "pill", (.22, .5), .55), ("w:pop!", "POP!", .8, .46, .8, "sun", (.82, .5), .6)]),
    S("arctic", say="Hee hee! I don't have just one door, silly. I have lots, all over the ice!", who="selma", part=2, tag="Selma: lots of doors",
      fx=[("face", 0.02, "selma", "happy"), DIP("w:hee!", n=2, y=24), ("nod", "w:one", "selma"), DIP("w:lots,", y=-20), RIP("w:ice!")],
      words=[("w:lots,", "LOTS!", .82, .24, .85, "sun", (.5, .32), .9)], **SC(w=840, st=HOLE)),
    S("underice", UW, "A ringed seal looks after many breathing holes. One here, one here, and one over here!", part=2, trans="iris", tag="fact: many holes",
      actors=[SW(420, 800, .42), UB(700), MI(1300, 230, .32)], cam2=(960, 580, 1840), pcam=(960, 560, 2560), pcam2=(960, 560, 2480),
      fx=[("face", 0.02, "poppy", "wow"), MOVE(0.05, "selma", 1000, 6.4, 0, "Selma swims past her holes", "none"), PADDLE(0.2, n=9), MFLAP("w:many", 5)],
      words=[("w:here,", "1", .207, .45, .8, "sun", (.113, .475), .6), ("w:here,:2", "2", .527, .45, .8, "sun", (.536, .475), .6), ("w:here!", "3", .848, .45, .8, "sun", (.935, .475), .6)]),
    S("arctic", (960, 600, 1700), "Now the sun is high, so Selma wriggles right up onto the ice, and stretches out for a rest.", part=2, tag="Selma rests on the ice",
      actors=[("selma", "seal", 1380, 940, .95, True), PB(480), MI(1010, 450)], cam2=(980, 640, 1520), pcam=(1250, 560, 1660), pcam2=(1280, 580, 1620),
      fx=[("fromto", 0.02, "#{p}selma_w", {"x": 1520}, {"x": 1520, "duration": .04}, ""), ("to", "w:wriggles", "#{p}selma_w", {"x": 1300, "duration": 1.8, "ease": "sine.inOut"}, "Selma wriggles along"), ("to", "w:wriggles", "#{p}selma", {"y": -16, "duration": .22, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, ""), ("face", "w:rest.", "selma", "sleepy"), ("face", 0.02, "poppy", "happy")],
      words=[("w:sun", "SUNNY!", .74, .24, .75, "sun", (.5, .32), .75)]),
    S("arctic", (900, 600, 1620), "You rest, and you peek. You rest, and you peek! But that's only a heap of snow. What are you looking at?", who="poppy", part=2, tag="Poppy: what are you peeking at?",
      actors=[("selma", "seal", 840, 950, .72, False), PB(290, False, G, .7)], props=[DRIFT(1360, 920, .62)], cam2=(900, 630, 1540), pcam=(650, 540, 1860), pcam2=(1095, 550, 1920),
      fx=[LOOK("w:peek.", -14, "selma"), LOOK("w:rest,:2", 6, "selma"), LOOK("w:peek!", -14, "selma"), ("face", 0.02, "poppy", "happy"), ("nod", "w:snow.", "poppy"), ("face", "w:What", "poppy", "wow"), PULSE("w:heap", "#{p}dr", 1.03, 2, "the heap of snow")],
      words=[("w:peek.", "PEEK!", .52, .4, .7, "sun", (.36, .34), .7), ("w:heap", "JUST SNOW?", .8, .3, .55, "pill", (.68, .46), .55)]),
    # ---------------------------------------------------------------- PART 3: the heap of snow sneezes; the snow cave; Pebble; the first swim; two heads pop up
    S("arctic", (1100, 620, 1640), "It does look like a plain old heap of snow. But listen... it goes achoo!", part=3, trans="iris", tag="the snow sneezes",
      actors=[PB(470, False, G, .7), MI(940, 430)], props=[DRIFT(1330, 925, 1.0)], cam2=(1040, 640, 1500), pcam=(790, 560, 1900), pcam2=(1270, 560, 1860),
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:listen...", "poppy"), PULSE("w:listen...", "#{p}dr", 1.02, 2, "the snow wobbles"), SHAKE("w:achoo!"), ("face", "w:achoo!", "poppy", "wow"), MFLAP("w:achoo!", 7), ("hop", "w:achoo!", "poppy")],
      words=[("w:achoo!", "ACHOO!", .78, .22, .85, "sun", (.62, .33), .75)]),
    S("arctic", say="Did that snow just sneeze? It hasn't even got a nose!", who="poppy", part=3, tag="Poppy: snow can't sneeze",
      fx=[("face", 0.02, "poppy", "wow"), ("hop", "w:sneeze?", "poppy"), ("nod", "w:even", "poppy"), LOOK("w:nose!", -8)],
      words=[("w:nose!", "NO NOSE!", .3, .24, .72, "sun", (.45, .32), .8)], **PC(w=840)),
    S("arctic", say="Shh! That's my secret. Keep your paws off the roof, and I'll show you.", who="selma", part=3, tag="Selma: my secret",
      fx=[("face", 0.02, "selma", "happy"), LOOK("w:Shh!", 8, "selma"), LOOK("w:secret.", -6, "selma"), ("nod", "w:roof,", "selma"), LOOK("w:show", -10, "selma")],
      words=[("w:Shh!", "SHH!", .3, .24, .85, "sun", (.4, .32), .9)], cam=(1330, 760, 1060), cam2=(1350, 760, 960), pcam=(1240, 680, 1620), pcam2=(1240, 690, 1560),
      actors=[("selma", "seal", 1240, 940, .95, False)]),
    S("icehome", (960, 540, 1900), "It's a snow cave! Selma dug it all by herself, right on top of another breathing hole.", part=3, trans="iris", tag="fact: a snow cave over a hole",
      actors=[SW(880, 950, .42), PB(330, False, A.HOME_T - 4, .42), PU(1180)], cam2=(990, 520, 1660), pcam=(1010, 520, 1760), pcam2=(1030, 520, 1640),
      fx=[ROT0("selma", -40), ("face", 0.02, "poppy", "wow"), MOVE(0.1, "selma", 0, 5.0, -90, "Selma swims below the hole"), PADDLE(0.2, n=7), ("nod", "w:cave!", "poppy"), ("face", 0.02, "pebble", "happy")],
      words=[("w:cave!", "A SNOW CAVE!", .56, .3, .6, "sun", (.52, .3), .6)]),
    S("icehome", (950, 610, 1240), "So she doesn't come in through a door in the wall. She comes up through the floor! Splash!", part=3, tag="in through the floor",
      actors=[SW(880, 960, .42), PU(1180)], props=[prop("sp", A.bubs, 772, 610, .45)], cam2=(980, 560, 1100), pcam=(1040, 600, 1500), pcam2=(1040, 540, 1400),
      fx=[ROT0("selma", -88), HIDE0("#{p}sp"), MOVE("w:comes", "selma", 0, 1.4, -330, "Selma swims up through the floor", "power2.out"), PADDLE(0.2, n=6), SHOW("w:Splash!", "#{p}sp", "splash!", .1), ("to", "w:Splash!", "#{p}selma-neck", {"rotation": 60, "svgOrigin": "170 -10", "duration": .5}, "she looks at her pup"), ("hop", "w:Splash!", "pebble"), ("face", 0.02, "pebble", "happy")],
      words=[("w:Splash!", "SPLASH!", .54, .28, .75, "sun", (.5, .31), .75)]),
    S("icehome", (1150, 450, 820), "And who's this, all snuggled up? Her baby, Pebble! He's as white as the snow, and fluffy all over.", part=3, tag="Pebble the pup",
      actors=[PU(1130, s=.72)], cam2=(1150, 450, 740), pcam=(1130, 440, 980), pcam2=(1130, 440, 920),
      fx=[("face", 0.02, "pebble", "happy"), ("hop", "w:Pebble!", "pebble"), ("nod", "w:white", "pebble"), ("to", "w:fluffy", "#{p}pebble", {"rotation": 4, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "Pebble wiggles")],
      words=[("w:Pebble!", "PEBBLE!", .72, .24, .75, "sun", (.5, .32), .8)]),
    S("paper_pink", **BOARD, say="A ringed seal pup is born in a white, woolly coat. It keeps him warm, until he grows a thick layer of fat like his mom.", part=3, tag="fact: a woolly coat, then a layer of fat",
      props=[COAT_B()],
      fx=[HIDE0("#{p}wb-big,#{p}wb-fat"), ("to", 0.1, ",".join("#{p}wb-f%d" % k for k in range(5)), {"y": 46, "duration": 1.1, "yoyo": True, "repeat": 7, "stagger": .15, "ease": "sine.inOut"}, "snowflakes fall"), PULSE("w:woolly", "#{p}wb-pup", 1.03, 2, "the woolly coat"),
          SHOW("w:warm,", "#{p}wb-glow", "a warm glow", .4), SHOW("w:grows", "#{p}wb-big", "the grown-up seal", .3), SHOW("w:fat", "#{p}wb-fat", "her layer of fat", .4)],
      words=[("w:woolly", "WOOLLY!", .3, .24, .5, "sun", (.27, .33), .45), ("w:fat", "COZY FAT!", .7, .3, .5, "sun", (.73, .33), .45)]),
    S("icehome", (1010, 470, 1480), "Outside, the cold wind blows. But inside it's calm and snug, with warm milk for lunch.", part=3, tag="wind outside, snug inside",
      actors=[SW(880, 610, .42), PU(1180)], props=[prop("sw", A.swirls, 640, 190, .9)], cam2=(1040, 470, 1300), pcam=(1000, 440, 1560), pcam2=(1040, 440, 1420),
      fx=[ROT0("selma", -80), ("fromto", 0.02, "#{p}selma-neck", {"rotation": 62, "svgOrigin": "170 -10"}, {"rotation": 62, "svgOrigin": "170 -10", "duration": .04}, ""), WIND(0.1, 2), ("face", "w:snug,", "pebble", "sleepy"), ("nod", "w:calm", "pebble"), MOVE("w:milk", "pebble", -44, .8, 0, "Pebble snuggles closer")],
      words=[("w:wind", "WHOO!", .34, .3, .6, "pill", (.3, .32), .55), ("w:snug,", "SNUG!", .62, .46, .6, "sun", (.6, .4), .6)]),
    S("arctic", say="I was born in a snow den, too! Just me and Mama, cuddled up under the snow.", who="poppy", part=3, tag="Poppy: I was born in a snow den",
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:too!", "poppy"), ("nod", "w:Mama,", "poppy"), ("face", "w:cuddled", "poppy", "sleepy")],
      words=[("w:too!", "ME TOO!", .3, .24, .8, "sun", (.45, .32), .85)], **PC(w=900)),
    S("icehome", (980, 560, 1240), "Well, Poppy, today is a very big day. Pebble is learning to swim!", who="selma", part=3, tag="Selma: a big day",
      actors=[SW(880, 610, .42), PU(1150)], cam2=(1000, 540, 1120), pcam=(1010, 520, 1440), pcam2=(1010, 510, 1360),
      fx=[ROT0("selma", -80), ("fromto", 0.02, "#{p}selma-neck", {"rotation": 62, "svgOrigin": "170 -10"}, {"rotation": 62, "svgOrigin": "170 -10", "duration": .04}, ""), ("hop", "w:big", "pebble"), ("face", 0.02, "pebble", "happy"), MOVE("w:Poppy.", "selma", 0, .5, 16, ""), ("nod", "w:swim!", "pebble")],
      words=[("w:big", "BIG DAY!", .56, .28, .65, "sun", (.5, .31), .7)]),
    S("icehome", (980, 600, 1200), "First one flipper. Then one little nose. And... plip! In he goes, right beside his mom.", part=3, tag="plip! in he goes",
      actors=[SW(1220, 900, .42), PU(1120), ("pebs", "pup_swim", 860, 660, .36, True)], cam2=(960, 680, 1100), pcam=(990, 640, 1560), pcam2=(1070, 700, 1500),
      fx=[HIDE0("#{p}pebs"), ROT0("pebs", -60), MOVE("w:flipper.", "pebble", -60, .5, 0, "one flipper"), MOVE("w:nose.", "pebble", -40, .5, 0, "one nose"), ("nod", "w:nose.", "pebble"), HIDE("w:plip!", "#{p}pebble_w", "", .12), SHOW("w:plip!", "#{p}pebs", "plip!", .12), MOVE("w:plip!", "pebs", 0, 1.3, 210, "Pebble slides into the water", "power2.out"), ROT("w:goes,", "pebs", 0, .7), PADDLE(0.2, n=8)],
      words=[("w:plip!", "PLIP!", .54, .24, .85, "sun", (.5, .31), .8)]),
    S("underice", (800, 740, 1360), "Paddle, paddle, wiggle! Off they go, the big seal and the small one.", part=3, trans="iris", tag="two seals swim",
      actors=[SW(560, 760, .6), SW(330, 930, .42, n="pebs", k="pup_swim")], cam2=(1000, 760, 1300), pcam=(560, 760, 1500), pcam2=(960, 780, 1500),
      fx=[MOVE(0.05, "selma", 560, 6.4, 0, "Selma swims", "none"), MOVE(0.05, "pebs", 600, 6.4, -10, "Pebble swims beside her", "none"), PADDLE(0.1, n=8), PADDLE(0.1, "pebs", 9), ("to", "w:wiggle!", "#{p}pebs", {"rotation": 9, "svgOrigin": "0 0", "duration": .22, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "Pebble wiggles")],
      words=[("w:Paddle,", "PADDLE!", .7, .24, .65, "sun", (.45, .32), .7)]),
    S("arctic", (900, 640, 1400), "Milo, Milo! My hole is blowing bubbles again! Look, teeny tiny ones!", who="poppy", part=3, tag="Poppy: teeny tiny bubbles (callback)",
      actors=[SE(), PB(560), MI(850, 480)], props=[BB(s=.55)], cam2=(960, 660, 1280), pcam=(930, 570, 2060), pcam2=(930, 570, 1980),
      fx=[SUNK(), BUBS(0.1, 5, dy=-190), ("face", 0.02, "poppy", "wow"), ("hop", "w:Milo!", "poppy"), LOOK("w:Look,", 10), ("fly", "w:bubbles", "milo", 940, 500, .8)],
      words=[("w:tiny", "TEENY TINY!", .82, .24, .6, "sun", (.5, .32), .7)]),
    S("arctic", (1230, 740, 1180), "Pop! goes Selma. And pop! goes Pebble, for a little breath of his very own.", part=3, tag="two heads pop up",
      actors=[SE(1080, 960, .85), ("pebble", "pup_pop", 1440, 975, .55, False)], cam2=(1230, 760, 1060), pcam=(1220, 700, 1560), pcam2=(1220, 710, 1480),
      fx=[SUNK(), SUNK("pebble"), UP("w:Pop!"), RIP("w:Pop!"), UP("w:pop!:2", "pebble"), RIP("w:pop!:2", "pebble"), ("face", "w:Pebble,", "pebble", "wow"), BREATH("w:breath", "pebble"), DIP("w:own.", n=2, y=20)],
      words=[("w:Pop!", "POP!", .72, .24, .7, "sun", (.36, .32), .7), ("w:pop!:2", "POP!", .84, .4, .55, "pill", (.76, .42), .6)]),
    S("arctic", (850, 640, 1500), "So the ice never had the hiccups at all, Milo. It was full of friends, coming up to breathe!", who="poppy", part=3, tag="Poppy: no hiccups (callback)",
      actors=[SE(1130, 965, .8), ("pebble", "pup_pop", 1410, 975, .5, False), PB(530), MI(800, 460)], cam2=(900, 660, 1380), pcam=(950, 590, 2240), pcam2=(950, 590, 2160),
      fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:hiccups", "poppy"), DIP("w:friends,", n=2, y=24), DIP("w:friends,", "pebble", 24, 2), BREATH("w:breathe!"), BREATH("w:breathe!", "pebble"), ("hop", "w:breathe!", "poppy"), MFLAP("w:friends,", 7)],
      words=[("w:friends,", "FRIENDS!", .72, .24, .75, "sun", (.6, .32), .75)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Selma and her holes in the ice?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:ice?", "milo", 2)])]
QCAM = (HX, 700, 1300); QCAM2 = (HX, 700, 1220)
def QSET(kind, rev):
    """(place, camera, end camera, keywords) of a question (rev False: the answer still hidden) and of its reveal (rev True)"""
    if kind == "air": return ("arctic", (HX, 790, 900), (HX, 790, 830), dict(actors=HOLE, fx=[DIP(0.1, n=2), BREATH(0.6), RIP(0.3)])) if rev else ("arctic", QCAM, QCAM2, dict(actors=HOLE, props=[BB()], fx=[SUNK(), BUBS(0.1, 8), UP("wait:2.0")]))
    if kind == "claws": return ("arctic", (HX, 800, 960), (HX, 800, 890), dict(actors=[SE(k="seal_claws")], fx=[*SCRATCH(0.2, 6)])) if rev else ("arctic", QCAM, QCAM2, dict(actors=[SE(k="seal_claws")], fx=[HIDE0("#{p}selma-fl"), DIP(0.1, n=2, y=20), RIP(0.2, n=5), SHOW("wait:2.0", "#{p}selma-fl", "her claws")]))
    if kind == "doors": return ("underice", UW2, UW, dict(actors=[SW(420, 800), UB(760), MI(1300, 230, .32)], fx=[MOVE(0.05, "selma", 700, 4.0, 0, "Selma swims past her holes"), PADDLE(0.1, n=6)])) if rev else ("underice", (1010, 640, 1000), (1010, 640, 1900), dict(actors=[SW(1010, 850), UB(760)], fx=[PADDLE(0.1, n=12), MOVE(0.1, "selma", 0, 2.0, -40, "Selma bobs")]))
    if kind == "cave": return ("icehome", (1060, 420, 1080), (1060, 420, 1000), dict(actors=[PU(1130, s=.62)], fx=[("hop", 0.4, "pebble"), ("face", 0.02, "pebble", "happy")])) if rev else ("arctic", (1230, 640, 1500), (1230, 640, 1420), dict(actors=[PB(470, False, G, .7)], props=[DRIFT(1330, 925, 1.0)], fx=[SHAKE(0.3, 9), SHAKE("wait:2.0", 11), ("face", 0.02, "poppy", "wow")]))
    return ("paper_pink", (960, 600, 1300), (960, 600, 1380), dict(props=[COAT_B(640, .7)], fx=[PULSE(0.3, "#{p}wb-pup", 1.03, 3, "Pebble in his coat"), HIDE0("#{p}wb-fat")])) if rev else ("paper_pink", (960, 560, 1500), (960, 560, 1560), dict(props=[COAT_B(640, .7)], fx=[HIDE0("#{p}wb-pup,#{p}wb-fat"), PULSE(0.3, "#{p}wb-big", 1.03, 5, "his mom"), SHOW("wait:2.0", "#{p}wb-pup", "Pebble in his white coat")]))
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    kind, line, word = _bank[question]["rev"]; right = options[correct]; last = question.rstrip("?").split()[-1] + "?"
    place, cam, cam2, kw = QSET(kind, False)
    QUIZ.append(S(place, cam, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, cam2=cam2, pcam=(cam[0], cam[1], 1900), actors=kw.get("actors"), props=kw.get("props", ()),
                  fx=kw["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    place, cam, cam2, kw = QSET(kind, True)
    QUIZ.append(S(place, cam, line, beat="quiz", tag=f"quiz {n}: {right.lower()}", cam2=cam2, pcam=(cam[0], cam[1], 1700), actors=kw.get("actors"), props=kw.get("props", ()),
                  fx=kw["fx"], words=[(f"w:{line.split()[0]}", word, .71 if kind == "coat" else .78, .37 if kind == "coat" else .24, .5 if kind == "coat" else .75, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    S("arctic_eve", WIDE, "Good night, Selma! Good night, little Pebble! And sweet dreams, Poppy. What a lovely day on the ice!", tag="goodbye Selma, Pebble and Poppy",
      actors=[SE(1220, 965, .8), ("pebble", "pup_pop", 1560, 985, .5, False), PB(520), MI(860, 420)], cam2=WIDE2, pcam=(960, 340, 2600), pcam2=(960, 340, 2500),
      fx=[("face", 0.02, "poppy", "happy"), DIP("w:Selma!", n=2, y=24), DIP("w:Pebble!", "pebble", 24, 2), ("nod", "w:dreams,", "poppy"), ("face", "w:Poppy.", "poppy", "sleepy"), MFLAP("w:lovely", 7)],
      words=[("w:night,", "GOOD NIGHT!", .74, .22, .65, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep59_short1", "title": "Who Made This Hole in the Ice?", "band": ("WHO MADE THIS", "ICE HOLE?"), "thumb_text": "SCRATCH!", "part": 1,
     "extra_first": [S("arctic", say="Look! Who's that, peeking out of the ice? And who made that little round hole?", part=1, q=True, tag="hook: who made this hole?",
                       fx=[DIP(0.1, y=60, n=2), RIP(0.2, n=4), ("face", "w:peeking", "selma", "wow"), DIP("w:round", n=2, y=30)],
                       words=[("w:Look!", "?", .82, .3, 1.4, "sun", (.82, .36), 1.4)], **SC(w=860, st=HOLE))]},
    {"id": "zc_ep59_short2", "title": "How Long Can a Seal Stay Under Water?", "band": ("HOW LONG CAN A", "SEAL DIVE?"), "thumb_text": "45 MINUTES?!", "part": 2,
     "extra_first": [S("underice", (820, 700, 1400), "This seal is holding her breath under the ice. How long can she stay down there?", part=2, q=True, tag="hook: how long?",
                       actors=[SW(500, 800, .7)], cam2=(900, 720, 1240), pcam=(590, 760, 1440), pcam2=(850, 780, 1400),
                       fx=[MOVE(0.05, "selma", 330, 5.6, 10, "Selma glides", "none"), PADDLE(0.1, n=7)], words=[("w:How", "?", .78, .3, 1.4, "sun", (.8, .37), 1.4)])]},
    {"id": "zc_ep59_short3", "title": "Where Does a Baby Seal Stay Warm?", "band": ("WHO IS IN THE", "SNOW HEAP?"), "thumb_text": "ACHOO!", "part": 3,
     "extra_first": [S("arctic", (1330, 700, 1300), "This heap of snow is wiggling! Who do you think is hiding in there?", part=3, q=True, tag="hook: who is in the snow?",
                       actors=[], props=[DRIFT(1330, 925, 1.0)], cam2=(1330, 720, 1160), pcam=(1330, 640, 1720), pcam2=(1330, 650, 1640),
                       fx=[SHAKE(0.1, 25, 10), SHAKE("w:hiding", 21, 10)], words=[("w:Who", "?", .8, .3, 1.4, "sun", (.8, .36), 1.4)])]},
]

THUMBS = {
    "zc_ep59": {"place": "arctic", "cam": (1360, 815, 900), "actors": [("seal_pop", 1200, 1010, 1.35, False, "")], "props": [], "words": [("PEEKABOO!", 1480, 170, 150, "sun", -5)]},
    "zc_ep59_short1": {"place": "arctic", "cam": (1230, 800, 1180), "actors": [("seal_claws", 1230, 1000, 1.0, False, "")], "props": [], "words": [("SCRATCH!", 540, 420, 190, "sun")]},
    "zc_ep59_short2": {"place": "underice", "cam": (900, 800, 1300), "actors": [("seal_swim", 890, 800, .85, False, "")], "props": [], "words": [("45 MINUTES?!", 540, 1480, 150, "sun")]},
    "zc_ep59_short3": {"place": "icehome", "cam": (1060, 420, 900), "actors": [("pup", 1070, 604, .85, False, "")], "props": [], "words": [("ACHOO!", 540, 1540, 220, "sun")]},
}
