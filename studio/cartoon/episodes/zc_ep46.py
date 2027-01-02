"""zc_ep46: "How Does a Hummingbird Hover?" - a cartoon fact lesson (2D, Jungle week: Mango the spider monkey and her hummingbird friend;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise: a tiny hummingbird standing still in the air at a red flower: "How does a
hummingbird hover?", FLYING / BRANCH signs inside the first 20 s. Milo says his name once after the hook; the main intro right after the hook
and again as the last four shots, both entering on a cut; Milo's like-and-subscribe goodbye right before the closing intro, the goodbye before
it without "Bye-bye". Three parts ("the hummingbird's three flying secrets"), each cut whole into one Short:
1. its wings beat very, very fast: more than twenty times in one second; the hum comes from its wings; when it hovers its wings move in a
   shape like a sideways eight (wing board, figure-eight board, flap your arms, draw an eight in the air),
2. it hovers: it stays in one place in the air, like a tiny helicopter, at a flower, and drinks nectar with a long tongue that is split at
   the tip like a fork, licking about thirteen times a second (stay board, nectar board, tongue board, stick out your tongue),
3. it can fly backward: the only birds that can; up, down, forward, backward and even upside down; the smallest bird in the world is a
   hummingbird (backward board, arrows board, reach up / bend down / step back).
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro. Mango and the hummingbird have no voices. The adventure
za_ep46 (Who Is Humming Near the Jungle Flowers?, live since Dec 10) said "the hum comes from its fast wings", "nectar with a long tongue",
"stays still in the air" and "the only bird that can fly backward" inside a story: this lesson is the build plan's Jungle-week lesson on
hovering and adds how fast the wings beat, the figure-eight wing path, the helicopter, the forked tongue and how fast it licks, the
directions board and the smallest bird.

FACTS, read at the source on Dec 14 2026, about 1:35-1:45 PM ET (pages read by the session's page reader after a web search returned the URLs;
quoted verbatim, each under 125 characters; all loaded as full text, as the reader's stored copies):
 [NZ]   Smithsonian's National Zoo, Hummingbirds (nationalzoo.si.edu/migratory-birds/hummingbirds): "hummingbirds are the only vertebrates
   capable of sustained hovering (staying in one place during flight)";  "they can fly backward and upside-down as well.";  "rely on a long,
   tube-like tongue to draw nectar into their mouths";  "Its wings beat about 70 times per second in direct flight and more than 200 times
   per second while diving.";  "The bee hummingbird of Cuba weighs only 1.95 grams"
 [SDZ]  San Diego Zoo Wildlife Alliance, Zoonooz: Flights of Fancy (blogs.sandiegozoo.org/zoonooz/flights-of-fancy): "Like a helicopter, a
   hummingbird can go up, down, sideways, backward, and even upside down!";  "When hovering, the wings turn in opposite directions and then
   reverse themselves in a figure-eight movement.";  "refers to the humming sound these birds make with their tiny, beating wings";  "It
   protects the bird's long, split tongue";  "the smallest bird in the world, Cuba's bee hummingbird Mellisuga helenae";  "because they
   hover and sip, they keep beating their wings ... even as they eat."
 [UCD]  UC Davis Hummingbird Health and Conservation Program, Interesting Facts on Hummingbirds: "Hummingbirds are the only birds that can fly
   backwards.";  "Hummingbirds got their name from the humming noise their wings make in flight.";  "drinks nectar by protracting and
   contracting its tongue around 13 times per second";  "A hummingbird tongue is flat and split at the tip, bifurcated like a forked tongue."
 [AUD]  Audubon (BirdNote), Hummingbird Flight Is Like Nothing Else in the Bird World: "It manages this by flapping its wings 20 to 80 times a
   second.";  "The hummingbird is the only bird that can truly hover.";  "It can fly straight up and down. Backwards and forwards. Or upside down."
 [ST]   Stanford Birds, Hovering Flight: "Since the wings beat more than 20 times per second (sometimes as rapidly as 80 beats per second)";
   "moves its wings in more or less a figure-eight pattern, with the "eight" lying on its side"
 [SM]   Smithsonian Magazine (National Museum of Natural History blog), Four reasons ...: "These diminutive fliers hold the record of world's
   tiniest bird";  "can fly sideways, backward, and directly upwards like a drone"
 NOT READ: animals.sandiegozoo.org/animals/hummingbird (the reader's permission request was not answered in time); nothing is taken from it.
 Said as: a hummingbird's wings beat very, very fast, more than twenty times in one second [AUD, ST; NZ: about 70]; the humming sound comes
 from its wings, that is how it got its name [SDZ, UCD]; when it hovers its wings move in a shape like the number eight lying on its side
 [SDZ, ST]; it can hover: it stays in one place in the air [NZ, AUD], like a tiny helicopter [SDZ]; it hovers at a flower and drinks nectar
 [SDZ, NZ]; with a long tongue [NZ, SDZ], split in two at the tip like a fork [UCD, SDZ]; it licks very fast, about thirteen times every second
 [UCD]; hummingbirds are the only birds that can fly backward [UCD]; it can fly up, down, forward, backward and even upside down [SDZ, AUD,
 NZ]; the smallest bird in the whole world is a hummingbird [SDZ, UCD, NZ, SM].
 Read but NOT said: the exact wing-beat numbers of each kind (70, 80, 200 while diving), the heartbeat, weights in grams, that the tongue
 works like a pump, migration, "sweet" nectar (no page read today says sweet). Kid safety: nobody is hurt, lost, scared or stuck; nobody
 touches or chases the bird; the copy-me moves are on the spot: flap your arms, draw an eight with one finger, stick out your tongue, reach
 up, bend down, a little step back.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep46 as H           # the hummingbird, the flowers, the "humflowers" place (read only)
import art_zc_ep46 as A           # eightboard, tongueboard, dirboard, stillboard, humthumb
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep45: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
    camera and never above .3 of the 9:16 height, under the two-line title band)."""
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


EP = {"id": "zc_ep46", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Does a Hummingbird Hover?", "thumb_text": "ZOOM!", "series": "Animal Facts with Milo",
      "description": ("How does a hummingbird hover? A tiny bird stands still in the air by a red flower... how does it do that? Find out the "
                      "hummingbird's three flying secrets with Milo the bluebird and Mango the spider monkey: a gentle jungle animal lesson for "
                      "ages 2-6, with answer signs, thinking time, picture boards, moves to copy and a quiz at the end.\n"
                      "Kids learn that a hummingbird's wings beat very, very fast, more than twenty times in one second, that the humming sound "
                      "comes from its wings and that they move in a shape like a sideways eight; that it can hover, staying in one place in the "
                      "air like a tiny helicopter, and drinks nectar from flowers with a long tongue split at the tip like a fork; and that "
                      "hummingbirds are the only birds that can fly backward, and the smallest bird in the world is a hummingbird.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSmithsonian's National Zoo (Hummingbirds); San Diego Zoo Wildlife Alliance (Zoonooz: Flights "
                      "of Fancy); UC Davis Hummingbird Health and Conservation Program (Interesting Facts on Hummingbirds); Audubon (Hummingbird "
                      "Flight Is Like Nothing Else in the Bird World); Stanford Birds (Hovering Flight); Smithsonian Magazine (Four reasons why "
                      "there is more to hummingbirds than meets the eye)."),
      "tags": ["how does a hummingbird hover", "hummingbird for kids", "hummingbird facts for kids", "how fast do hummingbird wings beat",
               "hummingbird flies backward", "jungle animals for kids", "birds for kids", "animal facts for kids", "learning videos for toddlers",
               "preschool", "Mango the spider monkey", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
G = 930
MA = lambda x, y=G, s=.62, f=False: ("mango", "monkey", x, y, s, f)
STAGES = {
    "humflowers": [MA(560)],
    "jungle": [MA(640)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# the hummingbird at a flower: she faces RIGHT (humr) with her bill tip in the mouth of the bush's second flower (H.FLOWERS: mouths face left)
HS = .9
FX, FY = H.FLOWERS[1]
BX, BY = round(FX - 175 * HS), round(FY + 26 * HS)          # her middle when her bill is in that flower: (1092, 683)
HB = lambda x=BX, y=BY, s=HS, hidden=False: prop("hb", H.humr, x, y, s, hidden)
HL = lambda x, y, s=HS: prop("hl", H.hum, x, y, s)          # facing LEFT (the directions game in the jungle)
HW = lambda x=BX + 210, y=BY - 140, s=.8, hidden=True: prop("hw", H.humwaves, x, y, s, hidden)


def FLUT(at=0.05, pid="hb", n=200): return ("to", at, "#{p}%s-wing" % pid, {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": n, "ease": "none"}, "her wings beat very fast")
def HOVER(at=0.1, pid="hb", n=11, dy=-8): return ("to", at, "#{p}%s-bird" % pid, {"y": dy, "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "she hovers in one place")
def SIP(at, pid="hb", n=7): return ("to", at, "#{p}%s-tongue" % pid, {"opacity": 1, "duration": .12, "yoyo": True, "repeat": n}, "her long tongue sips")
def BLINK(at, pid="hb"): return ("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08, "delay": .1}]}, "she blinks")
def HUMS(at, n=7): return [("show", at, "hw"), ("to", at, "#{p}hw", {"scale": 1.12, "transformOrigin": "0% 50%", "duration": .3, "yoyo": True, "repeat": n}, "the hum lines pulse")]
def BACK(at, dx=300, d=1.4, pid="hb"): return ("to", at, "#{p}%s-bird" % pid, {"x": dx, "duration": d, "ease": "sine.inOut"}, "she flies backward")
def TAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def WAVE(at): return [("arm", at, "mango", "r", -120)]
def DOWN(at): return [("arm", at, "mango", "l", 0), ("arm", at, "mango", "r", 0)]
def MFLAP(at, n=7): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def BWING(at, nm, n=200): return ("to", at, "#{p}%sb-wing" % nm, {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": n, "ease": "none"}, "the board bird's wings beat fast")

# ------------------------------------------------------------------ props (boards)
CARD = lambda fn, nm, s=1.0, x=960, y=600, px=960, py=660, ps=.85: prop(nm, fn, x, y, s, p=(px, py, ps))
WING = lambda s=1.4, nm="wb", **k: CARD(H.wingboard, nm, s, **{"x": 880, **k})
EIGHT = lambda s=1.15, nm="eb", **k: CARD(A.eightboard, nm, s, **{"y": 700, "py": 760, **k})
STILL = lambda s=1.3, nm="sb", **k: CARD(A.stillboard, nm, s, **{"x": 900, **k})
NECTAR = lambda s=1.25, nm="nb", **k: CARD(H.nectarboard, nm, s, **{"x": 900, "px": 910, **k})
TONGUE = lambda s=1.1, nm="tb", **k: CARD(A.tongueboard, nm, s, **{"x": 930, "ps": .74, **k})
BACKB = lambda s=1.25, nm="bb", **k: CARD(H.backboard, nm, s, **{"x": 760, "px": 814, **k})
DIRS = lambda s=1.15, nm="db", **k: CARD(A.dirboard, nm, s, **k)

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
HC = (1130, 640, 820); HCP = (1130, 660, 1000)                       # the hummingbird at the flower, close
HQ = (1080, 600, 1300); HQP = (1110, 620, 1350)                      # question view at the flower (Mango hidden)
HWD = (960, 640, 1920); HWDP = (880, 600, 1750)                      # wide: Mango and the hummingbird at the flowers
HBK = (1000, 640, 1150); HBKP = (980, 640, 1350)                     # the backward flight
JW = (980, 640, 1920); JWP = (900, 600, 1750)                        # the jungle: the directions game
BRD = (960, 560, 1700); BRDP = (960, 600, 1600); BRQ = (960, 600, 2000); BRQP = (960, 560, 1900)
QS = dict(y=660, py=820, ps=1.0)                                     # a board under the question signs

MAP = WV("humflowers", ["mango"], floor=.74, top=.46, pad=.45)          # 9:16: Mango alone, close (Short 1 pace: two wide views in a row read as one)
AT = dict(props=[HB(), HW()])                                         # the bird at the flower, its hum lines hidden


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: a tiny bird standing still in the air)
    S("humflowers", HC, "How does a hummingbird hover? Look! A tiny bird, standing still in the air!", q=True, tag="hook: standing still in the air",
      pcam=HCP, cam2=W(HC, 1.08), pcam2=W(HCP, 1.08), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=13), BLINK("w:Look!"), SIP("w:still", n=5)],
      words=[("w:hover?", "?", .3, .3, 1.6, "sun", (.5, .32), 1.3)]),
    S("humflowers", HQ, "Is this little bird flying, or sitting on a branch?", q=True, tag="hook: flying or branch?", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=13), ("signs", "w:flying,", ["FLYING", "BRANCH"], 0, "wait:2.0"), BLINK("wait:1.0")]),
    S("zoo_eve", say="Flying! I'm Milo the bluebird. Let's find out how a hummingbird hovers!", q=True, tag="hook: Milo", fx=[("hop", "w:Flying!", "milo"), MFLAP("w:find", 5)],
      words=[("w:hovers!", "LET'S GO!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("humflowers", HWD, "This is Mango the spider monkey, with her hummingbird friend. Hummingbirds have three flying secrets. Let's find them!", q=True, tag="meet Mango and the hummingbird",
      pcam=HWDP, cam2=W(HWD, 1.0), pcam2=W(HWDP, .96), **AT,
      fx=[FLUT(0.02, n=300), HOVER(0.05, n=15), ("face", 0.02, "mango", "happy"), *WAVE("w:Mango"), *DOWN("w:friend."), TAIL("w:three", 5), ("hop", "w:find", "mango")],
      words=[("w:three", "1, 2, 3!", .45, .26, .9, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: its wings beat very, very fast
    S("humflowers", HC, "Here is the first secret. A hummingbird's wings beat very, very fast!", part=1, q=True, tag="secret 1: fast wings",
      pcam=HCP, cam2=W(HC, .92), pcam2=W(HCP, .94), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=11), BLINK("w:first")],
      words=[("w:fast!", "SO FAST!", .3, .3, .8, "sun", (.5, .3), .8)]),
    S("humflowers", HQ, "Hmm. Do its wings beat slowly, or very fast?", part=1, q=True, tag="question 1-: slowly or fast", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=13), ("signs", "w:slowly,", ["SLOWLY", "FAST"], 1, "wait:2.0")]),
    S("paper_blue", BRD, "Very fast! More than twenty times, in just one second!", part=1, tag="board: more than twenty times a second",
      pcam=BRDP, props=[WING()], fx=[BWING(0.05, "wb"), PULSE("w:twenty", "#{p}wb-bird", 1.06, 1)],
      words=[("w:twenty", "20+", .76, .3, 1.2, "sun", (.5, .3), 1.0), ("w:second!", "1 SECOND!", .76, .72, .7, "pill", (.5, .74), .6)]),
    S("zoo", say="Can you flap your arms very fast, like a hummingbird? Flap, flap, flap!", part=1, q=True, tag="copy me: flap your arms", pause=2.8,
      fx=[("hop", "w:flap:1", "milo"), MFLAP("w:fast,", 9), ("face", "w:Flap,", "milo", "happy"), MFLAP("wait:0.2", 11)],
      words=[("w:Flap,", "FLAP, FLAP!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo", 940)),
    S("humflowers", HWD, "Those fast wings make a sound. Hum, hum, hum! That is how the hummingbird got its name!", part=1, tag="the hum comes from the wings",
      pcam=HWDP, cam2=W(HWD, .94), pcam2=W(HWDP, 1.0), **AT,
      fx=[FLUT(0.02, n=320), HOVER(0.05, n=17), *HUMS("w:Hum,:1", 9), ("face", "w:sound.", "mango", "wow"), ("arm", "w:Hum,:1", "mango", "l", 118), ("arm", "w:Hum,:1", "mango", "r", -118),
          ("face", "w:name!", "mango", "happy"), *DOWN("w:name!")],
      words=[("w:Hum,:1", "HUM, HUM!", .45, .26, .8, "sun", (.5, .3), .75)]),
    S("paper_blue", BRQ, "Hmm. What makes the humming sound? Its wings, or its beak?", part=1, q=True, tag="question 1a: wings or beak", pause=3.2,
      pcam=BRQP, props=[WING(1.15, **QS)], fx=[BWING(0.05, "wb"), ("signs", "w:wings,", ["WINGS", "BEAK"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Its wings! The humming sound comes from its fast wings.", part=1, tag="its wings make the hum",
      pcam=BRDP, props=[WING()], fx=[BWING(0.05, "wb"), PULSE("w:wings!", "#{p}wbb-wing", 1.15, 2)],
      words=[("w:wings!", "WINGS!", .76, .74, .8, "sun", (.5, .3), .75)]),
    S("paper", BRD, "When it hovers, its wings swish in a shape like the number eight, lying on its side!", part=1, tag="board: a sideways eight",
      pcam=BRDP, props=[EIGHT()],
      fx=[BWING(0.05, "eb"), PULSE("w:shape", "#{p}eb-eight", 1.06, 1),
          ("to", "w:eight,", "#{p}eb-dot", {"keyframes": [{"x": -200, "y": -60, "duration": .5}, {"x": -400, "y": 0, "duration": .5}, {"x": -200, "y": 60, "duration": .5},
                                                         {"x": 0, "y": 0, "duration": .5}], "repeat": 1, "ease": "none"}, "a dot runs round the eight"),
          PULSE("w:side!", "#{p}eb-eight", 1.06, 1)],
      words=[("w:eight,", "8", .26, .5, 1.4, "sun", (.2, .55), 1.0)]),
    S("paper", BRQ, "Hmm. What shape do its wings make? An eight, or a square?", part=1, q=True, tag="question 1b: eight or square", pause=3.2,
      pcam=BRQP, props=[EIGHT(.85, **{**QS, "y": 780, "py": 880, "ps": .9})], fx=[BWING(0.05, "eb"), PULSE(0.6, "#{p}eb-eight", 1.05, 2), ("signs", "w:eight,", ["EIGHT", "SQUARE"], 0, "wait:2.0")]),
    S("zoo_eve", say="An eight! Let's draw a sideways eight in the air, with one finger. Round, and round!", part=1, q=True, tag="copy me: draw an eight", pause=2.8,
      fx=[("hop", "w:eight!:1", "milo"), ("to", "w:draw", "#{p}milo", {"rotation": 7, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 7}, "Milo sways round"),
          ("face", "w:Round,", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:draw", "DRAW IT!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo_eve", 940)),
    S("humflowers", HWD, "Mango flaps her arms too. Monkeys can't fly, but she loves to watch!", part=1, tag="Mango flaps her arms",
      pcam=MAP, cam2=W(HWD, .94), pcam2=W(MAP, 1.08), **AT,
      fx=[FLUT(0.02, n=300), HOVER(0.05, n=13), ("face", 0.02, "mango", "happy"),
          ("arm", "w:flaps", "mango", "l", 100), ("arm", "w:flaps", "mango", "r", -100), ("arm", "w:arms", "mango", "l", 40), ("arm", "w:arms", "mango", "r", -40),
          ("arm", "w:too.", "mango", "l", 100), ("arm", "w:too.", "mango", "r", -100), *DOWN("w:Monkeys"), ("hop", "w:watch!", "mango"), TAIL("w:loves", 5)],
      words=[("w:flaps", "FLAP!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("humflowers", HWD, "Say it with me. Hummingbird wings beat very fast!", part=1, q=True, tag="say it: fast wings",
      pcam=HWDP, cam2=W(HWD, .95), pcam2=W(HWDP, .95), **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=11), ("hop", "w:Say", "mango"), TAIL("w:wings", 5)],
      words=[("w:Say", "SAY IT!", .45, .26, 1.0, "sun", (.5, .3), .9)]),
    S("humflowers", HQ, "Quick check! How do a hummingbird's wings beat? Very fast, or very slow?", part=1, q=True, tag="question 1c", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=260), HOVER(0.05, n=13), ("signs", "w:fast,", ["FAST", "SLOW"], 0, "wait:2.0")]),
    S("humflowers", HWD, "Very fast! Great job, friends!", part=1, tag="great job 1", pcam=HWDP, cam2=W(HWD, 1.04), pcam2=W(HWDP, .96), **AT,
      fx=[FLUT(0.02, n=120), HOVER(0.05, n=5), ("hop", "w:Great", "mango"), *WAVE("w:job,"), *DOWN("w:friends!")],
      words=[("w:Great", "GREAT!", .45, .26, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: it hovers in one place and sips nectar with a long tongue
    S("humflowers", HC, "Here is the second secret. A hummingbird can hover. It stays in one place, in the air!", part=2, q=True, tag="secret 2: it hovers",
      pcam=HCP, cam2=W(HC, .92), pcam2=W(HCP, .94), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=300), HOVER(0.05, n=15, dy=-6), BLINK("w:second")],
      words=[("w:hover.", "HOVER!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("paper_pink", BRD, "Look! It does not go up. It does not go down. It stays right here!", part=2, tag="board: it stays in one place",
      pcam=BRDP, props=[STILL()],
      fx=[BWING(0.05, "sb"), PULSE("w:up.", "#{p}sb-pin", 1.04, 1), PULSE("w:down.", "#{p}sb-pin", 1.04, 1), PULSE("w:here!", "#{p}sb-bird", 1.06, 2)],
      words=[("w:stays", "STAY!", .76, .3, .9, "sun", (.5, .3), .8)]),
    S("humflowers", HQ, "Hmm. When it hovers, does it zoom away, or stay in one place?", part=2, q=True, tag="question 2-: zoom away or stay", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=280), HOVER(0.05, n=15, dy=-6), ("signs", "w:zoom", ["ZOOM AWAY", "STAY"], 1, "wait:2.0")]),
    S("humflowers", HC, "It stays! It stays in one place, like a tiny helicopter. So still!", part=2, tag="like a tiny helicopter",
      pcam=HCP, cam2=W(HC, 1.06), pcam2=W(HCP, 1.06), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=200), HOVER(0.05, n=9, dy=-6), BLINK("w:tiny")],
      words=[("w:helicopter.", "WHIRR!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("paper", BRD, "It hovers by a flower, to drink nectar. Sip, sip!", part=2, tag="board: it drinks nectar",
      pcam=BRDP, props=[NECTAR()],
      fx=[BWING(0.05, "nb"), ("to", "w:nectar.", "#{p}nb-drop", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the nectar drop shines"),
          SIP("w:Sip,", "nbb", 7)],
      words=[("w:nectar.", "NECTAR!", .76, .3, .8, "sun", (.5, .3), .75)]),
    S("paper", BRQ, "Hmm. What does a hummingbird drink? Nectar, or juice?", part=2, q=True, tag="question 2a: nectar or juice", pause=3.2,
      pcam=BRQP, props=[NECTAR(1.05, **QS)], fx=[BWING(0.05, "nb"), ("signs", "w:Nectar,", ["NECTAR", "JUICE"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Nectar! It drinks with a long tongue. Look! The tip splits in two, like a fork!", part=2, tag="board: a long tongue like a fork",
      pcam=BRDP, props=[TONGUE()],
      fx=[BWING(0.05, "tb"), PULSE("w:tongue.", "#{p}tb-tongue", 1.04, 1), SHOW("w:tip", "#{p}tb-ring", "a ring round the split tip"), PULSE("w:fork!", "#{p}tb-ring", 1.1, 2)],
      words=[("w:long", "LONG!", .5, .26, .9, "sun", (.5, .3), .8), ("w:fork!", "FORK!", .78, .7, .8, "sun", (.72, .74), .7)]),
    S("paper_blue", BRQ, "Hmm. Is a hummingbird's tongue short, or long?", part=2, q=True, tag="question 2b: short or long", pause=3.2,
      pcam=BRQP, props=[TONGUE(.95, **{**QS, "ps": .85})], fx=[BWING(0.05, "tb"), PULSE(0.6, "#{p}tb-tongue", 1.04, 2), ("signs", "w:short,", ["SHORT", "LONG"], 1, "wait:2.0")]),
    S("humflowers", HC, "Long! It licks very, very fast. About thirteen times, every second!", part=2, tag="it licks very fast",
      pcam=HCP, cam2=W(HC, .94), pcam2=W(HCP, .96), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=11, dy=-6), SIP("w:licks", n=40)],
      words=[("w:thirteen", "13!", .3, .3, 1.1, "sun", (.5, .3), .9)]),
    S("zoo", say="Can you stick out your tongue, like a hummingbird? Lick, lick, lick!", part=2, q=True, tag="copy me: stick out your tongue", pause=2.8,
      fx=[("hop", "w:stick", "milo"), ("face", "w:Lick,:1", "milo", "happy"), ("to", "w:Lick,:1", "#{p}milo", {"y": "-=10", "duration": .14, "yoyo": True, "repeat": 7}, "Milo bobs"),
          ("hop", "wait:1.2", "milo")],
      words=[("w:Lick,:1", "LICK, LICK!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo", 940)),
    S("humflowers", HWD, "Mango sits very still, and watches her friend sip. Sip, sip, sip!", part=2, tag="Mango watches her friend sip",
      pcam=HWDP, cam2=W(HWD, .94), pcam2=W(HWDP, 1.0), **AT,
      fx=[FLUT(0.02, n=320), HOVER(0.05, n=15, dy=-6), ("face", 0.02, "mango", "happy"), SIP("w:Sip,:1", n=9), BLINK("w:watches")],
      words=[("w:Sip,:1", "SIP, SIP!", .45, .26, .8, "sun", (.5, .3), .75)]),
    S("humflowers", HWD, "Say it with me. A hummingbird hovers, and sips nectar!", part=2, q=True, tag="say it: hovers and sips",
      pcam=HWDP, cam2=W(HWD, .95), pcam2=W(HWDP, .95), **AT,
      fx=[FLUT(0.02, n=240), HOVER(0.05, n=11, dy=-6), ("hop", "w:Say", "mango"), SIP("w:sips", n=5), TAIL("w:nectar!", 5)],
      words=[("w:Say", "SAY IT!", .45, .26, 1.0, "sun", (.5, .3), .9)]),
    S("humflowers", HQ, "Quick check! What does a hummingbird sip from flowers? Nectar, or mud?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=260), HOVER(0.05, n=13, dy=-6), ("signs", "w:Nectar,", ["NECTAR", "MUD"], 0, "wait:2.0")]),
    S("humflowers", HWD, "Nectar! Super, friends!", part=2, tag="super 2", pcam=HWDP, cam2=W(HWD, 1.04), pcam2=W(HWDP, .96), **AT,
      fx=[FLUT(0.02, n=120), HOVER(0.05, n=5), ("hop", "w:Super,", "mango"), *WAVE("w:Super,"), *DOWN("w:friends!")],
      words=[("w:Super,", "SUPER!", .45, .26, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: it can fly backward (and up, down, upside down); the smallest bird
    S("humflowers", HBK, "Here is the third secret. A hummingbird can fly backward! Watch!", part=3, q=True, tag="secret 3: it flies backward",
      pcam=HBKP, cam2=W(HBK, 1.02), pcam2=W(HBKP, 1.02), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=240), SIP(0.1, n=5), BACK("w:backward!", 300, 1.6)],
      words=[("w:backward!", "BACKWARD!", .3, .3, .8, "sun", (.5, .3), .75)]),
    S("humflowers", HQ, "Hmm. Can other birds fly backward, too? Yes, or no?", part=3, q=True, tag="question 3-: other birds?", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=260), HOVER(0.05, n=13), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_pink", BRD, "No! Hummingbirds are the only birds that can fly backward.", part=3, tag="board: the only birds that fly backward",
      pcam=BRDP, props=[BACKB()],
      fx=[BWING(0.05, "bb"), ("to", "w:only", "#{p}bb-arrow", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the arrow pulses"),
          ("to", "w:fly", "#{p}bb-bird", {"x": 120, "duration": 1.2, "ease": "sine.inOut"}, "the bird flies backward")],
      words=[("w:only", "ONLY ONE!", .76, .72, .75, "sun", (.5, .3), .7)]),
    S("paper", BRD, "It can fly up, down, forward, backward, and even upside down!", part=3, tag="board: every way",
      pcam=BRDP, props=[DIRS()],
      fx=[BWING(0.05, "db"), PULSE("w:up,", "#{p}db-up", 1.15, 1), PULSE("w:down,", "#{p}db-down", 1.15, 1), PULSE("w:forward,", "#{p}db-fwd", 1.15, 1),
          PULSE("w:backward,", "#{p}db-back", 1.15, 1),
          ("to", "w:upside", "#{p}dbb-bird", {"rotation": 180, "svgOrigin": "0 0", "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": .35, "ease": "sine.inOut"}, "the bird flips upside down")],
      words=[("w:upside", "UPSIDE DOWN!", .78, .74, .65, "sun", (.5, .3), .6)]),
    S("paper", BRQ, "Hmm. Can a hummingbird fly straight up? Yes, or no?", part=3, q=True, tag="question 3a: straight up?", pause=3.2,
      pcam=BRQP, props=[DIRS(.95, **{**QS, "ps": .95})], fx=[BWING(0.05, "db"), PULSE(0.6, "#{p}db-up", 1.12, 2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("zoo_eve", say="Yes! Let's move like a hummingbird. Reach up high! Bend down low! Now take a little step back!", part=3, q=True, tag="copy me: up, down, back", pause=2.8,
      fx=[("hop", "w:Yes!", "milo"), ("to", "w:Reach", "#{p}milo", {"y": "-=40", "duration": .4, "yoyo": True, "repeat": 1}, "Milo reaches up"),
          ("to", "w:Bend", "#{p}milo-body", {"scaleY": .9, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 1}, "Milo bends down"),
          ("to", "w:step", "#{p}milo", {"x": "+=30", "duration": .4, "yoyo": True, "repeat": 1}, "Milo steps back"), ("face", "w:back!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:Reach", "UP!", .8, .3, .9, "sun", (.5, .33), .8), ("w:Bend", "DOWN!", .8, .45, .9, "sun", (.5, .45), .8)], **MILO("zoo_eve", 940)),
    S("jungle", JW, "Up, and down, and backward! Mango claps for her flying friend.", part=3, tag="Mango claps for her flying friend",
      pcam=JWP, cam2=W(JW, .96), pcam2=W(JWP, 1.0), props=[HL(1250, 560)],
      fx=[FLUT(0.02, "hl", 300), ("to", "w:Up,", "#{p}hl-bird", {"y": -150, "duration": .6, "ease": "sine.inOut"}, "she flies up"),
          ("to", "w:down,", "#{p}hl-bird", {"y": 80, "duration": .6, "ease": "sine.inOut"}, "she flies down"),
          ("to", "w:backward!", "#{p}hl-bird", {"x": -160, "y": 0, "duration": .9, "ease": "sine.inOut"}, "she flies backward"),
          ("face", 0.02, "mango", "happy"), ("arm", "w:claps", "mango", "l", 60), ("arm", "w:claps", "mango", "r", -60), *DOWN("w:her"), ("arm", "w:flying", "mango", "l", 60),
          ("arm", "w:flying", "mango", "r", -60), *DOWN("w:friend."), ("hop", "w:friend.", "mango")],
      words=[("w:claps", "CLAP, CLAP!", .5, .26, .8, "sun", (.5, .3), .75)]),
    S("jungle", (1150, 560, 1300), "Hmm. Look at her now! Is she flying up, or down?", part=3, q=True, tag="question 3-b: up or down", pause=3.2,
      pcam=(1200, 420, 1600), cam2=W((1150, 560, 1300), 1.06), pcam2=(1200, 420, 1660), hide=["mango"], props=[HL(1250, 640)],
      fx=[FLUT(0.02, "hl", 300), ("to", 0.3, "#{p}hl-bird", {"y": -170, "duration": 2.2, "ease": "sine.inOut"}, "she flies up"),
          ("signs", "w:up,", ["UP", "DOWN"], 0, "wait:2.0")]),
    S("humflowers", HC, "Hummingbirds are tiny. The smallest bird in the whole world is a hummingbird!", part=3, tag="the smallest bird in the world",
      pcam=HCP, cam2=W(HC, 1.1), pcam2=W(HCP, 1.1), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=300), HOVER(0.05, n=13), BLINK("w:smallest")],
      words=[("w:tiny.", "SO TINY!", .3, .3, .85, "sun", (.5, .3), .8)]),
    S("humflowers", HQ, "Hmm. What is the smallest bird in the world? A hummingbird, or an ostrich?", part=3, q=True, tag="question 3b: hummingbird or ostrich", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=280), HOVER(0.05, n=15), ("signs", "w:hummingbird,", ["HUMMINGBIRD", "OSTRICH"], 0, "wait:2.0")]),
    S("humflowers", HWD, "A hummingbird! Tiny, but a super flyer! Say it with me. A hummingbird can fly backward!", part=3, q=True, tag="say it: it can fly backward",
      pcam=HWDP, cam2=W(HWD, .95), pcam2=W(HWDP, .95), **AT,
      fx=[FLUT(0.02, n=320), HOVER(0.05, n=9), ("hop", "w:super", "mango"), ("hop", "w:Say", "mango"), TAIL("w:fly", 5), BACK("w:backward!", 180, 1.2)],
      words=[("w:Say", "SAY IT!", .45, .26, 1.0, "sun", (.5, .3), .9)]),
    S("humflowers", HQ, "Quick check! Which bird can fly backward? A hummingbird, or a penguin?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=HQP, cam2=W(HQ, 1.06), pcam2=W(HQP, 1.05), hide=["mango"], **AT,
      fx=[FLUT(0.02, n=280), HOVER(0.05, n=15), ("signs", "w:hummingbird,", ["HUMMINGBIRD", "PENGUIN"], 0, "wait:2.0")]),
    S("humflowers", HWD, "A hummingbird! Hooray for hummingbirds!", part=3, tag="hooray for hummingbirds", pcam=HWDP, cam2=W(HWD, 1.04), pcam2=W(HWDP, .96), **AT,
      fx=[FLUT(0.02, n=160), HOVER(0.05, n=7), ("hop", "w:Hooray", "mango"), *WAVE("w:Hooray"), *DOWN("w:hummingbirds!"), BLINK("w:hummingbirds!")],
      words=[("w:Hooray", "HOORAY!", .45, .26, 1.1, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "Very fast wings, a long tongue, and flying backward! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:wings,", "milo"), ("hop", "w:backward!", "milo"), ("hop", "w:quiz", "milo", 2)]),
    S("paper_blue", BRQ, "How do a hummingbird's wings beat? Slowly, or very fast?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=BRQP,
      props=[WING(1.15, **QS)], fx=[BWING(0.05, "wb"), ("signs", "w:Slowly,", ["SLOWLY", "FAST"], 1, "wait:2.0")]),
    S("paper_blue", BRD, "Very fast! Hum, hum, hum!", part=4, tag="quiz 1: very fast", pcam=BRDP, props=[WING()],
      fx=[BWING(0.05, "wb"), PULSE("w:Hum,:1", "#{p}wbw", 1.15, 3, "0% 50%")], words=[("w:fast!", "SO FAST!", .76, .74, .8, "sun", (.5, .3), .7)]),
    S("paper", BRQ, "What does a hummingbird drink from flowers? Nectar, or milk?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRQP,
      props=[NECTAR(1.05, **QS)], fx=[BWING(0.05, "nb"), ("signs", "w:Nectar,", ["NECTAR", "MILK"], 0, "wait:2.0")]),
    S("paper", BRD, "Nectar! It sips with its long tongue.", part=4, tag="quiz 2: nectar", pcam=BRDP, props=[NECTAR()],
      fx=[BWING(0.05, "nb"), SIP("w:sips", "nbb", 9)], words=[("w:Nectar!", "NECTAR!", .76, .3, .8, "sun", (.5, .3), .7)]),
    S("paper_pink", BRQ, "Can a hummingbird fly backward? Yes, or no?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=BRQP,
      props=[BACKB(1.05, **QS)], fx=[BWING(0.05, "bb"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "Yes! It is the only bird that can.", part=4, tag="quiz 3: yes", pcam=BRDP, props=[BACKB()],
      fx=[BWING(0.05, "bb"), ("to", "w:Yes!", "#{p}bb-bird", {"x": 120, "duration": 1.2, "ease": "sine.inOut"}, "the bird flies backward")],
      words=[("w:only", "ONLY ONE!", .76, .72, .75, "sun", (.5, .3), .7)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Its wings beat very fast, it hovers and sips nectar, and it can fly backward. Now you know!", part=4, tag="recap",
      pcam=(960, 640, 2600), cam2=(960, 600, 1800),
      props=[WING(.62, nm="r1", x=420, y=620, px=900, py=400, ps=.4), NECTAR(.5, nm="r2", x=960, y=620, px=960, py=740, ps=.36),
             BACKB(.55, nm="r3", x=1480, y=640, px=880, py=1080, ps=.4)],
      fx=[PULSE("w:wings", "#{p}r1", 1.08, 2), PULSE("w:hovers", "#{p}r2", 1.08, 2), PULSE("w:backward.", "#{p}r3", 1.08, 2)],
      words=[("w:wings", "1", .2, .3, 1.0, "sun", (.18, .2), .9), ("w:hovers", "2", .5, .3, 1.0, "sun", (.18, .5), .9), ("w:backward.", "3", .8, .3, 1.0, "sun", (.18, .78), .9)]),
    S("humflowers", HWD, "Thank you, little hummingbird! See you soon, Mango!", part=4, tag="goodbye friends", pcam=HWDP, cam2=W(HWD, 1.04), **AT,
      fx=[FLUT(0.02, n=200), HOVER(0.05, n=7), *WAVE("w:soon,"), TAIL("w:Mango!", 5), BLINK("w:hummingbird!")],
      words=[("w:soon,", "SEE YOU!", .45, .26, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep46_short1", "title": "How Fast Do Hummingbird Wings Beat?", "band": ("HOW FAST", "WINGS GO?"), "thumb_text": "FLAP!", "part": 1,
     "extra_first": [S("humflowers", HC, "How fast do hummingbird wings beat? Watch closely!", part=1, q=True, tag="hook: how fast?",
                       pcam=W(HCP, .92), pcam2=HCP, cam2=W(HC, .9), hide=["mango"], **AT, fx=[FLUT(0.02, n=200), HOVER(0.05, n=9), BLINK("w:Watch")],
                       words=[("w:beat?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep46_short2", "title": "How Does a Hummingbird Drink?", "band": ("HOW DOES IT", "DRINK?"), "thumb_text": "SIP!", "part": 2,
     "extra_first": [S("paper", (960, 580, 1500), "How does a hummingbird drink? Look closely!", part=2, q=True, tag="hook: how does it drink?",
                       pcam=(960, 620, 1400), pcam2=(960, 620, 1500), cam2=(960, 580, 1600), props=[NECTAR()],
                       fx=[BWING(0.05, "nb"), SIP("w:Look", "nbb", 7)],
                       words=[("w:drink?", "?", .76, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep46_short3", "title": "Can a Hummingbird Fly Backward?", "band": ("CAN IT FLY", "BACKWARD?"), "thumb_text": "WHOA!", "part": 3,
     "extra_first": [S("humflowers", HC, "Can a hummingbird fly backward? Watch!", part=3, q=True, tag="hook: fly backward?",
                       pcam=W(HCP, .92), pcam2=HCP, cam2=W(HC, .9), hide=["mango"], **AT, fx=[FLUT(0.02, n=160), SIP(0.2, n=5), BLINK("w:Watch!")],
                       words=[("w:backward?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep46": {"place": "humflowers", "cam": (1000, 560, 1100), "actors": [], "props": [(A.humthumb, 900, 620, .62)],
                "words": [("ZOOM!", 960, 200, 160, "sun", -4)]},
    "zc_ep46_short1": {"place": "humflowers", "cam": (1000, 620, 1300), "actors": [], "props": [(A.eightboard, 990, 820, .75)],
                       "words": [("FLAP!", 540, 1640, 170, "sun")]},
    "zc_ep46_short2": {"place": "humflowers", "cam": (1000, 620, 1300), "actors": [], "props": [(A.tongueboard, 958, 640, .56)],
                       "words": [("SIP!", 540, 1640, 170, "sun")]},
    "zc_ep46_short3": {"place": "humflowers", "cam": (1000, 620, 1300), "actors": [], "props": [(H.backboard, 888, 660, .66)],
                       "words": [("WHOA!", 540, 1640, 170, "sun")]},
}
