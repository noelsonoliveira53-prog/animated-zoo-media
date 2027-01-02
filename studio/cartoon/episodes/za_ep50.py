"""za_ep50 - Milo's Zoo Adventures: "Who Blows a Fountain Out of the Sea?" (cartoon adventure, the 3D music-and-sync process: "beat").
Ocean week: Tula the sea turtle and a big whale (new drawing, no voice: it comes up from the deep, breathes out through its blowhole, wags its tail).
A tall white fountain shoots up out of the sea far from Tula's reef, and Tula and Milo want to know who is making it. Every time Tula swims
closer, the fountain is gone. Guess 1: a big wave? A wave rolls along the top of the water and splashes down; the fountain goes straight up.
Guess 2 (Milo's): a rain cloud? Rain falls DOWN from the sky; the fountain comes UP out of the sea. Guess 3: a jumping fish? A fish is little and
splashes back down; the fountain is big, tall and white. Low moment: Tula a little sad ("maybe I will never know"; never crying; Milo stays).
Then Tula's OWN idea: every time she swims close, it goes away, so she floats very still at the top of the water and waits. Something big comes
up from the deep near her and, whoosh, breathes out: a whale. Milo shows the blowhole on the top of its head. Three fact boards with questions;
in the evening the whale comes up near Tula to breathe again; Tula SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost,
crying or trapped: the whale is never chased or touched, it comes up near Tula (not under her) while she is still, and the copy-me moves are on
the spot (paddle your arms, float with your arms out wide, take a big breath and blow it out).

FACTS, read at the source on Dec 11 2026, about 8:15 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [NG]   National Geographic, "Whales don't spray water from their blowholes, and other myths debunked" (the reader's stored copy of Dec 10 2026):
        "whales have a blowhole on the top of their head—or two in the case of baleen whales."   "this is where they breathe in and out."
        "As mammals, whales also "have lungs just like we do and breathe air like we do,""   "These animals also can't breathe underwater"
        "what we're actually seeing is the whale's breath."   (warm air from the lungs meets cold air and condenses into a cloud, like seeing your
        breath on a cold day)   "they have to come out to breathe"   the heading: "Whales expel air—not water—from their blowholes".
 [SI]   Smithsonian Ocean, Humpback Whale Spout (loaded live): "Both baleen and toothed whales breathe through blowholes--the whale's version of
        nostrils."   "The telltale spouts that are formed on the surface occur when whales expel warm air that meets colder air on the surface
        and condenses into small water droplets."
 [NOAA] NOAA Stellwagen Bank, Whale Behaviors (the reader's stored copy of Dec 6 2026): "A spout (or blow) is the cloud of air and condensed water
        vapor that forms when a whale exhales."
 [CIMI] CIMI, Blowholes: what are they (loaded live): "The blowhole is also not located on the front of the whale but in fact on top of their head,"
        "In fact a whale can't even breathe through its mouth it can only breathe through its blowhole."   "they aren't releasing water from their
        blowhole they are letting out air"   "After they hold their breath they let it out once they reach the surface letting out a huge burst of air."
 [JN]   Journey North, Gray Whales for Kids (stored copies): "They breathe air using their lungs."   "Did you notice the blowhole on top of the
        head? This is where air comes in and goes out."   "When they exhale the warm, moist air, you see the spout shoot straight up!"
        "A whale can only breathe when its blowhole is above the surface."   "This spout (or blow) tells us that the whale is breathing!"
 [WP]   Wikipedia, Blowhole (anatomy) (the reader's stored copy of Oct 12 2026): "a blowhole is the hole (or spiracle) at the top of the head
        through which the animal breathes air."   "As whales reach the water surface to breathe, they forcefully expel air through the blowhole."
 Said as facts in the film (three fact boards, questions, recap): a whale breathes air through a blowhole on the top of its head [NG, CIMI, JN,
 WP, SI]; the fountain (the spout) is the whale breathing out: its warm breath makes a white cloud, it is not water [NG, SI, NOAA, CIMI, JN];
 a whale can't breathe under the water, so it swims up to the top of the water to breathe [NG, JN, WP, CIMI].
 NOT said as facts: which kind of whale it is (one blowhole is drawn; baleen whales have two [NG]: the film says "a blowhole" and never names the
 kind), how long a whale holds its breath, how big whales get, what whales eat. That the fountain is "gone" when Tula swims close (the whale
 dives) and that it comes up when Tula is still is the story's.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep12 as A12        # Tula's parts (kit.PT["turtle"])
import art_za_ep13 as A13        # the shore with Milo's little rock, think_bulb
import art_za_ep24 as A24        # the rainbow reef
import art_za_ep50 as A          # the whale, its breath, the wave, the rain cloud, the leaping fish, the boards, the open sea
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7). As in za_ep43 (Tula floats or swims: no feet on the ground)."""
    ws = kw.pop("words", ())
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    lo = min([w[3] for w in ws if not str(w[0]).startswith("~")] or [1]); up = max(0, .2 - lo)
    for w in ws:
        w = list(w); fx, fy = w[2], w[3] + up
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep50", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tula": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Who Blows a Fountain Out of the Sea?", "thumb_text": "WHOOSH!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who blows a fountain out of the sea? A tall, white fountain shoots up far from Tula's reef, and Tula the sea turtle wants to "
                      "know who is making it. Is it a big wave? A rain cloud? A jumping fish? Every time Tula swims closer, the fountain is gone! "
                      "Then Tula has her very own idea. A gentle ocean adventure for ages 2-6 about keeping still and waiting, with questions to "
                      "answer, moves to copy and a little tune.\n"
                      "Kids see that a whale breathes air through a blowhole on the top of its head, that the tall white spout is the whale "
                      "breathing out (its warm breath, not water), and that a whale swims up to the top of the water to breathe.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (whale myths debunked); Smithsonian Ocean (humpback whale spout); NOAA "
                      "Stellwagen Bank National Marine Sanctuary (whale behaviors); CIMI (blowholes); Journey North (gray whales for kids)."),
      "tags": ["whale", "whale for kids", "whale cartoon", "whale blowhole", "whale spout", "how do whales breathe", "sea turtle for kids",
               "ocean animals for kids", "sea animals for kids", "under the sea", "animal stories for kids", "kids adventure cartoon", "preschool",
               "toddlers", "Milo the bluebird", "The Animated Zoo"]}

ROCK = A13.ISLE_TOP                                # (1560, 256): Milo's little rock at the shore
RT = A24.REEF_TOP                                  # (1640, 250): Milo's rock at the rainbow reef
WL = A12.WL                                        # 300: the water line
MR = lambda x, y, s=.5: ("milo", "milo", x, y, s)                                    # Milo standing on a rock top
MF = lambda x, y, s=.5: ("milo", "milo", x, y, s, False, True)                      # Milo flying, just above the waves
T = lambda x, y=480, s=.48, f=False: ("tula", "turtle", x, y, s, f)                  # y 480: her shell top just under the waves

STAGES = {
    "opensea": [T(420), MF(760, 170)],
    "shore": [MR(*ROCK), T(620, 640)],
    "rainbowreef": [MR(*RT), T(420, 600, .46)],
    "opensea_eve": [T(420), MF(760, 170)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    "zoo_eve": [("milo", "milo", 1180, 440, .62, False, True)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TCL = lambda place, w=860, dx=0, dy=0, stage=None: C(place, "tula", "all", w, dx, dy, stage=stage)      # Tula, close
MC = lambda place, w=820, dx=-60, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)   # Milo

WX, WS = 1150, .62                                 # the whale's blowhole x when it is up, its scale
WY = WL + 4                                        # the blowhole at the top of the water
SPS = .72                                          # the spout's scale over the whale (about 340 tall)
WHALE = lambda x=WX, s=WS: prop("wh", A.whale, x, WY, s)
SPOUT = lambda x=WX, s=SPS: prop("sp", A.spout, x, WY - 4, s)
FAR = lambda x=1560, s=.32: prop("fs", A.spout, x, WL + 6, s)            # the fountain far, far away
RIP = lambda x=1560, s=.6: prop("rp", A.ripple, x, WL, s)
WAVE = lambda x=900: prop("wv", A.bigwave, x, WL + 30, 1.0)
CLOUD = lambda x=1200, y=120, s=.8: prop("rc", A.raincloud, x, y, s)
LEAP = lambda x=760: prop("lf", A.leapfish, x, WL + 60, 1.0)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .4, True)

SWIM = lambda at, dx, d, dy=0, ease="sine.inOut": ("to", at, "#{p}tula_w", {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": ease}, "Tula swims")
FLAP = lambda at, n=7, d=.45: ("to", at, "#{p}tula-ff", {"rotation": 24, "svgOrigin": "95 -122", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tula paddles")
TBOB = lambda at, n=5, dy=12: ("to", at, "#{p}tula", {"y": "-=%d" % dy, "duration": .6, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")


def WH_AT(y=0, o=1): return [("fromto", 0.02, "#{p}wh-in", {"y": y, "opacity": o}, {"y": y, "opacity": o, "duration": .05}, "")]
def WH_UP(at, d=3.2, what="something big comes up from the deep"): return [("to", at, "#{p}wh-in", {"y": 0, "opacity": 1, "duration": d, "ease": "sine.out"}, what)]
def WH_DOWN(at, d=2.0): return [("to", at, "#{p}wh-in", {"y": 420, "opacity": 0, "duration": d, "ease": "sine.in"}, "the whale swims down")]
def WBOB(at, n=3): return [("to", at, "#{p}wh-bob", {"y": -10, "duration": .7, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the whale bobs")]
def WTAIL(at, n=2): return [("to", at, "#{p}wh-tail", {"rotation": -10, "svgOrigin": "%d %d" % A.TAIL, "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the whale wags its tail")]
def WBLINK(at): return [("fromto", at, "#{p}wh-lid", {"opacity": 0}, {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 1}, "the whale blinks")]
def HOLE(at): return [("to", at, "#{p}wh-hole", {"opacity": 1, "duration": .3}, "a ring round the blowhole"),
                      ("to", at, "#{p}wh-hole", {"rotation": 90, "svgOrigin": "0 -8", "duration": 4.0, "ease": "none"}, "")]
def BLOW(at, pid="sp", hold=2.2):
    """the whale breathes out: the white cloud grows up from the blowhole, holds, and fades (a fromTo: unseen until its moment)."""
    return [("fromto", at, "#{p}%s-col" % pid, {"scaleY": 0, "scaleX": .5, "opacity": 1, "svgOrigin": "0 0"}, {"scaleY": 1, "scaleX": 1, "duration": .7, "ease": "power2.out"}, "whoosh: the whale breathes out"),
            ("fromto", at, "#{p}%s-mist" % pid, {"y": 60, "opacity": 0}, {"y": -40, "opacity": 1, "duration": 1.4, "delay": .4, "ease": "sine.out"}, ""),
            ("to", at, "#{p}%s-col" % pid, {"opacity": 0, "duration": .9, "delay": .7 + hold}, "the breath cloud fades"),
            ("to", at, "#{p}%s-mist" % pid, {"opacity": 0, "duration": .9, "delay": .7 + hold}, "")]
def NOBLOW(pid="sp"): return [("fromto", 0.02, "#{p}%s-col" % pid, {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("fromto", 0.02, "#{p}%s-mist" % pid, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")]
def PUFFS(at, n=3, gap=2.4, pid="fs"):
    """the far fountain puffs up again and again"""
    return [("fromto", at, "#{p}%s-col" % pid, {"scaleY": 0, "scaleX": .5, "opacity": 1, "svgOrigin": "0 0"},
             {"scaleY": 1, "scaleX": 1, "duration": .6, "ease": "power2.out", "repeat": n - 1, "repeatDelay": gap - .6}, "the fountain puffs up, far away"),
            ("fromto", at, "#{p}%s-mist" % pid, {"opacity": 0}, {"opacity": 1, "duration": .6, "delay": .3, "repeat": n - 1, "repeatDelay": gap - .6}, "")]
def GONE(at, pid="fs"): return [("to", at, "#{p}%s_w" % pid, {"opacity": 0, "duration": .5}, "the fountain is gone")]
def RIPS(at): return [("fromto", at, "#{p}rp_w", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .8, "ease": "sine.out"}, "rings on the water where it went down")]
def ROLL(at, dx=520, d=3.2, keep=False): return [("fromto", at, "#{p}wv-in", {"x": -dx // 2, "scaleY": .7, "opacity": 1, "transformOrigin": "50% 100%"}, {"x": dx // 2, "scaleY": 1, "duration": d, "ease": "sine.inOut"}, "the wave rolls along the top of the water"),
                                     ("to", at, "#{p}wv-in", {"scaleY": .1, "opacity": 0, "duration": .6, "delay": d}, "and splashes down")][:1 if keep else 2]
def RAIN(at, n=4): return [("to", at, "#{p}rc-rain", {"opacity": 1, "duration": .3}, "rain falls"),
                           ("fromto", at, "#{p}rc-rain", {"y": 0}, {"y": 120, "duration": .6, "repeat": n, "ease": "none"}, "down, down")]
def DRIFT(at, dx=-120, d=4.0): return [("to", at, "#{p}rc-in", {"x": dx, "duration": d, "ease": "sine.inOut"}, "the little cloud drifts")]
def JUMP(at, dx=360, h=300, d=1.4):
    return [("to", at, "#{p}lf-arc", {"x": f"+={dx}", "rotation": 40, "duration": d, "ease": "none"}, "a little fish jumps out of the water"),
            ("to", at, "#{p}lf-arc", {"y": -h, "duration": d / 2, "yoyo": True, "repeat": 1, "ease": "sine.out"}, ""),
            ("fromto", at, "#{p}rp_w", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "delay": d - .1}, "splash, back down")]
def FISHAT(x=0, y=0, o=1): return [("fromto", 0.02, "#{p}lf-arc", {"x": x, "y": y, "opacity": o}, {"x": x, "y": y, "opacity": o, "duration": .05}, "")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep49's (za_ep48's and za_ep33's, checked by listen.py there; score_za_ep50 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 D5:1 B4:1 G4:1", "rest": 1},      # up, up, from the deep blue sea (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C4:1", "rest": 1}])     # whoosh goes the fountain, high and white (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "G4:1 B4:1 D5:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Up, up, from the deep blue sea, a big, big whale comes up near me! Whoosh goes the fountain, high and white. A big whale breath, oh, what a sight!"

SEA = [T(420), MF(760, 170)]
SEA_FAR = [T(520), MF(900, 210)]
FLOAT = [T(470), MF(640, 250)]            # Tula floating still at the top of the water; the whale comes up on her right
EVE = [T(430), MF(640, 180)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first frame: a tall white fountain far out at sea; the tune from frame one
    S("opensea", (1160, 380, 1500), "Who blows a fountain out of the sea? Look! A tall, white fountain, far, far away! Who is making it?", beat="hook", tag="hook: the far fountain",
      cam2=(1100, 400, 1600), actors=[T(640), MF(900, 210)], hide=["milo"], props=[FAR()],
      fx=PUFFS(0.1, 4, 2.4) + [("face", 0.02, "tula", "wow"), FLAP(0.2, 9), TBOB(0.2, 7)],
      words=[("w:blows", "WHO?", .62, .24, .9, "sun"), ("w:tall,", "A TALL FOUNTAIN!", .3, .24, .5, "pill")]),
    S("opensea", (1560, 250, 900), "Does the fountain go up, or down?", q=True, beat="hook", tag="question: up or down", pause=3.2,
      cam2=(1520, 270, 1100), actors=SEA_FAR, hide=["milo", "tula"], props=[FAR()],
      fx=PUFFS(0.1, 4, 2.4) + [("signs", "w:up,", ["UP", "DOWN"], 0, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Tula wants to know who is making it
    S("shore", WIDE, "Hello, I'm Milo! This is my friend Tula, the sea turtle. Far out in the sea, a fountain shoots up, again, and again!", trans="cut", beat="goal", tag="Milo, Tula and the far fountain",
      cam2=(1000, 500, 1760), actors=[MR(*ROCK), T(560, 640)], props=[FAR(700, .45)],
      fx=PUFFS("w:Far", 3, 2.0) + [("hop", "w:Milo!", "milo"), ("nod", "w:Tula,", "tula"), FLAP("w:Tula,", 7), TBOB("w:Tula,", 3)],
      words=[("w:Tula,", "TULA", .3, .42, .6, "pill"), ("w:fountain", "A FOUNTAIN!", .6, .26, .56, "sun")]),
    S("shore", TCL("shore", 860, stage=[MR(*ROCK), T(560, 640)]), "Who is making that fountain? I want to find out!", who="tula", beat="goal", tag="Tula: I want to find out",
      actors=[MR(*ROCK), T(560, 640)], hide=["milo"], fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 7), TBOB(0.2, 5), ("face", "w:want", "tula", "happy"), ("nod", "w:find", "tula")],
      words=[("w:fountain?", "WHO?", .3, .2, .8, "sun"), ("w:find", "LET'S FIND OUT!", .78, .22, .44, "pill")]),
    S("opensea", (1000, 400, 1700), "Tula swims closer, and closer. But, look! The fountain is gone!", beat="goal", tag="swim closer: gone",
      cam2=(1100, 400, 1500), actors=SEA_FAR, props=[FAR(), RIP()],
      fx=PUFFS(0.1, 2, 1.8) + [("face", 0.02, "tula", "happy"), FLAP(0.2, 11), SWIM(0.3, 300, 3.4), ("fly", 0.3, "milo", 1000, 220, 3.0), ("face", "w:gone!", "tula", "wow")] + GONE("w:look!") + RIPS("w:look!"),
      words=[("w:closer.", "CLOSER...", .6, .24, .5, "pill"), ("w:gone!", "GONE!", .6, .38, .8, "sun")]),
    S("opensea", (760, 420, 1300), "Can you paddle your arms, like Tula? Paddle, paddle, paddle!", q=True, beat="goal", tag="copy me: paddle", pause=3.0,
      cam2=(760, 420, 1600), actors=SEA, hide=["milo"],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 19, .4), TBOB(0.2, 9)],
      words=[("w:Paddle,", "PADDLE!", .72, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .72, .4, .56, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 1: a big wave? A wave rolls along the top of the water and splashes down
    S("shore", WIDE, "Maybe it is a big wave! Look, here comes a wave, rolling on the water.", trans="cut", beat="obstacle1", tag="a wave?",
      cam2=(900, 460, 1700), actors=[MR(*ROCK), T(420, 640)], props=[WAVE(820)],
      fx=[("face", 0.02, "tula", "wow"), FLAP(0.2, 9), ("lookat", "w:wave,", "tula", -8), ("hop", "w:Look,", "milo")] + ROLL(0.4, 560, 4.0),
      words=[("w:wave!", "A WAVE?", .36, .26, .66, "sun")]),
    S("shore", (900, 300, 1200), "But a wave rolls along, on top of the water. Then, splash! It goes down. And the fountain goes straight up!", beat="obstacle1", tag="the wave rolls along",
      cam2=(900, 320, 1080), actors=[MR(*ROCK), T(420, 640)], hide=["milo", "tula"], props=[WAVE(900)],
      fx=ROLL(0.2, 520, 4.4) + ROLL("w:fountain", 400, 2.6),
      words=[("w:rolls", "ROLL, ROLL!", .3, .3, .56, "pill"), ("w:splash!", "SPLASH!", .7, .26, .7, "sun"), ("w:straight", "STRAIGHT UP!", .7, .4, .5, "pill")]),
    S("opensea", (1000, 400, 1700), "And there is the fountain again! Tula swims closer. But, it is gone, again!", trans="cut", beat="obstacle1", tag="there again: gone again",
      cam2=(1100, 400, 1500), actors=SEA_FAR, props=[FAR(), RIP()],
      fx=PUFFS(0.1, 2, 1.8) + [("face", 0.02, "tula", "happy"), FLAP(0.2, 11), SWIM("w:swims", 280, 3.0), ("face", "w:gone,", "tula", "wow")] + GONE("w:But,") + RIPS("w:But,"),
      words=[("w:again!", "THERE!", .6, .24, .7, "sun"), ("w:gone,", "GONE AGAIN!", .6, .38, .56, "pill")]),
    S("shore", (900, 300, 1100), "Does a wave shoot straight up, or roll along?", q=True, beat="obstacle1", tag="question: roll or up", pause=3.2,
      cam2=(900, 300, 1400), actors=[MR(*ROCK), T(420, 640)], hide=["milo", "tula"], props=[WAVE(900)],
      fx=[("signs", "w:shoot", ["UP", "ROLL"], 1, "wait:1.8")] + ROLL(0.2, 520, 3.0) + ROLL("wait:0.4", 520, 3.0, True)),
    # ------------------------------------------------------------ OBSTACLE 2 (Milo's guess): a rain cloud? Rain falls DOWN from the sky
    S("opensea", (900, 380, 1800), "Maybe it is a rain cloud! Look, Milo found a little grey cloud, up in the sky.", trans="cut", beat="obstacle2", tag="a rain cloud?",
      cam2=(1000, 360, 1600), actors=[T(360), MF(700, 190)], props=[CLOUD(1300, 120)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 9), ("fly", "w:Milo", "milo", 1000, 200, 2.0), ("lookat", "w:cloud,", "tula", -14)] + DRIFT(0.2, -120, 5.0),
      words=[("w:rain", "A RAIN CLOUD?", .36, .3, .56, "sun")]),
    S("opensea", (1180, 260, 1100), "But rain falls down, down, down, from the sky. Pitter, patter! And the fountain comes up, out of the sea.", beat="obstacle2", tag="rain falls down",
      cam2=(1180, 280, 1000), actors=[T(360), MF(700, 190)], hide=["milo", "tula"], props=[CLOUD(1180, 120)],
      fx=RAIN("w:falls", 9) + DRIFT(0.2, -60, 6.0),
      words=[("w:down,:1", "DOWN!", .3, .3, .8, "sun"), ("w:Pitter,", "PITTER, PATTER!", .3, .46, .44, "pill"), ("w:up,", "THE FOUNTAIN GOES UP!", .72, .66, .44, "pill")]),
    S("opensea", (1180, 280, 1050), "Which way does rain fall? Up, or down?", q=True, beat="obstacle2", tag="question: rain up or down", pause=3.2,
      cam2=(1180, 300, 1350), actors=[T(360), MF(700, 190)], hide=["milo", "tula"], props=[CLOUD(1180, 120)],
      fx=[("signs", "w:Up,", ["UP", "DOWN"], 1, "wait:1.8")] + RAIN(0.3, 11)),
    # ------------------------------------------------------------ OBSTACLE 3: a jumping fish? A fish is little and splashes back down
    S("rainbowreef", WIDE, "Maybe it is a jumping fish! Tula swims to her rainbow reef. Look! A little fish jumps up, out of the water. Splash!", trans="cut", beat="obstacle3", tag="a jumping fish?",
      cam2=(900, 500, 1700), actors=[MR(*RT), T(240, 600, .46)], props=[LEAP(760), RIP(1120, .5)],
      fx=[("face", 0.02, "tula", "happy"), FLAP(0.2, 13), SWIM(0.3, 200, 3.0), ("lookat", "w:jumps", "tula", -10), ("hop", "w:Splash!", "milo")] + FISHAT(0, 0, 1) + JUMP("w:jumps", 360, 320, 1.4)
         + [("fromto", 0.02, "#{p}rp_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")],
      words=[("w:jumping", "A JUMPING FISH?", .4, .24, .52, "sun")]),
    S("rainbowreef", (900, 330, 1200), "But a fish is little. And it splashes back down. The fountain is big, and tall, and white!", beat="obstacle3", tag="a fish is little",
      cam2=(900, 340, 1080), actors=[MR(*RT), T(240, 600, .46)], hide=["milo", "tula"], props=[LEAP(720), RIP(1080, .5)],
      fx=FISHAT(0, 0, 1) + JUMP("w:little.", 360, 300, 1.4) + [("fromto", 0.02, "#{p}rp_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")],
      words=[("w:little.", "LITTLE", .3, .3, .66, "pill"), ("w:big,", "BIG, TALL, WHITE!", .7, .26, .46, "sun")]),
    S("opensea", (1000, 400, 1700), "The fountain comes up again, far away. Tula swims fast. Swish, swish! Gone again.", trans="cut", beat="obstacle3", tag="swims fast: gone again",
      cam2=(1100, 400, 1500), actors=SEA_FAR, props=[FAR(), RIP()],
      fx=PUFFS(0.1, 2, 1.8) + [("face", 0.02, "tula", "happy"), FLAP("w:fast.", 9, .3), SWIM("w:fast.", 320, 2.2), ("face", "w:Gone", "tula", "wow")] + GONE("w:Swish,") + RIPS("w:Swish,"),
      words=[("w:Swish,", "SWISH, SWISH!", .6, .24, .5, "pill"), ("w:Gone", "GONE AGAIN!", .6, .38, .56, "sun")]),
    S("rainbowreef", (900, 360, 1000), "Is the little fish big, or little?", q=True, beat="obstacle3", tag="question: big or little", pause=3.2,
      cam2=(900, 360, 1300), actors=[MR(*RT), T(240, 600, .46)], hide=["milo", "tula"], props=[LEAP(720)],
      fx=FISHAT(0, 0, 1) + [("signs", "w:big,", ["BIG", "LITTLE"], 1, "wait:1.8")] + JUMP("wait:0.4", 360, 260, 1.4)),
    # ------------------------------------------------------------ LOW MOMENT: Tula a little sad (gentle: nobody cries, Milo stays)
    S("opensea", (760, 420, 1500), "Not a wave. Not a rain cloud. Not a fish. And every time, the fountain is gone. Tula feels a little sad.", trans="cut", beat="low", tag="Tula a little sad",
      cam2=(740, 430, 1340), actors=SEA,
      fx=[("face", 0.02, "tula", "sad"), FLAP(0.2, 3, .7), ("lookat", "w:sad.", "tula", 10), ("fly", "w:every", "milo", 640, 190, 2.0)],
      words=[("w:wave.", "NOT A WAVE", .78, .26, .42, "pill"), ("w:cloud.", "NOT A CLOUD", .78, .36, .42, "pill"), ("w:fish.", "NOT A FISH", .78, .46, .42, "pill")]),
    S("opensea", TCL("opensea", 820, stage=SEA), "Maybe I will never know who makes the fountain.", who="tula", beat="low", tag="Tula: maybe never",
      actors=SEA, hide=["milo"], fx=[("face", 0.02, "tula", "sad"), FLAP(0.2, 3, .7), ("lookat", "w:Maybe", "tula", 10)],
      words=[("w:never", "MAYBE NOT...", .76, .26, .6, "pill")]),
    S("opensea", MC("opensea", stage=SEA), "It's okay, Tula. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      actors=SEA, hide=["tula"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:right", "milo"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .36, .3, .56, "sun"), ("w:think,", "LET'S THINK!", .36, .44, .56, "pill")]),
    S("opensea", (640, 420, 1250), "How does Tula feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(640, 420, 1530), actors=SEA, hide=["milo"],
      fx=[("face", 0.02, "tula", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), FLAP("wait:0.6", 5, .6)]),
    # ------------------------------------------------------------ SOLUTION: Tula's own idea: float very still at the top of the water, and wait
    S("opensea", TCL("opensea", 900, stage=SEA), "I know! Every time I swim close, it goes away. So I will float very still, at the top of the water, and wait!", who="tula", beat="solution", tag="Tula's idea: float still and wait",
      actors=SEA, hide=["milo"], props=[BULB(560, 230)],
      fx=[("face", 0.02, "tula", "wow"), ("show", "w:know!", "bulb"), ("face", "w:So", "tula", "happy"), ("nod", "w:still,", "tula"), ("nod", "w:wait!", "tula"), FLAP(0.2, 9)],
      words=[("w:still,", "VERY STILL!", .76, .26, .56, "sun"), ("w:wait!", "AND WAIT!", .76, .4, .56, "pill")]),
    S("opensea", WIDE, "So Tula floats at the top of the water. She keeps very, very still. And she waits, and waits.", trans="cut", beat="solution", tag="Tula floats still and waits",
      cam2=(900, 480, 1600), actors=FLOAT,
      fx=[("face", 0.02, "tula", "happy"), SWIM(0.3, 60, 3.0, -10), TBOB(0.3, 9, 6), ("fly", 0.3, "milo", 660, 250, 2.0), ("lookat", "w:waits,", "tula", 4)],
      words=[("w:still.", "VERY STILL...", .62, .26, .56, "pill"), ("w:waits,", "WAIT...", .62, .4, .7, "sun")]),
    S("opensea", (620, 420, 1250), "Can you float still, like Tula? Quiet, quiet. Arms out wide.", q=True, beat="solution", tag="copy me: float still", pause=3.0,
      cam2=(620, 420, 1520), actors=FLOAT, hide=["milo"],
      fx=[("face", 0.02, "tula", "happy"), TBOB(0.2, 9, 6)],
      words=[("w:Quiet,:1", "QUIET...", .78, .26, .66, "sun"), ("wait:0.4", "YOUR TURN!", .78, .4, .56, "pill")]),
    S("opensea", (1000, 520, 1800), "Then, something big comes up, up, up, from the deep blue sea, near Tula!", beat="solution", tag="something big comes up",
      cam2=(1000, 420, 1700), actors=FLOAT, hide=["milo"], props=[WHALE()],
      fx=WH_AT(420, 0) + WH_UP("w:comes", 3.6) + [("face", 0.02, "tula", "happy"), TBOB(0.2, 9, 6), ("face", "w:near", "tula", "wow"), ("lookat", "w:near", "tula", 6)],
      words=[("w:up,:1", "UP, UP, UP!", .3, .26, .56, "sun")]),
    S("opensea", (1000, 330, 1700), "And, whoosh! A tall, white fountain! It is a big whale!", beat="solution", tag="whoosh: a whale",
      cam2=(1000, 340, 1600), actors=FLOAT, hide=["milo"], props=[WHALE(), SPOUT()],
      fx=WH_AT() + BLOW("w:whoosh!", "sp", 3.0) + WBOB(0.2, 4) + WTAIL("w:whale!", 2) + [("face", 0.02, "tula", "wow"), ("hop", "w:whale!", "tula")],
      words=[("w:whoosh!", "WHOOSH!", .3, .26, .8, "sun"), ("w:whale!", "A WHALE!", .3, .42, .62, "pill")]),
    S("opensea", (760, 400, 1300), "Hello, whale! The fountain was you!", who="tula", beat="solution", tag="Tula: hello, whale",
      cam2=(780, 400, 1200), actors=FLOAT, hide=["milo"], props=[WHALE()],
      fx=WH_AT() + WBOB(0.2, 3) + WBLINK("w:you!") + [("face", 0.02, "tula", "happy"), ("hop", "w:Hello,", "tula"), FLAP("w:Hello,", 5), ("nod", "w:you!", "tula")],
      words=[("w:Hello,", "HELLO!", .36, .2, .7, "sun"), ("w:you!", "IT WAS YOU!", .36, .31, .52, "pill")]),
    S("opensea", (900, 380, 1500), "Who made the fountain? A whale, or a fish?", q=True, beat="solution", tag="question: whale or fish", pause=3.2,
      cam2=(900, 380, 1800), actors=FLOAT, hide=["milo"], props=[WHALE()],
      fx=WH_AT() + WBOB(0.2, 5) + [("face", 0.02, "tula", "happy"), ("signs", "w:whale,", ["WHALE", "FISH"], 0, "wait:1.8")] + WTAIL("wait:0.6", 2)),
    S("opensea", (WX - 60, 320, 1100), "Look, Tula! The whale has a hole, on the top of its head. It is called a blowhole!", beat="solution", tag="Milo: the blowhole",
      cam2=(WX - 40, 330, 1000), actors=FLOAT, hide=["milo", "tula"], props=[WHALE()],
      fx=WH_AT() + WBOB(0.2, 4) + HOLE("w:hole,") + WBLINK("w:blowhole!"),
      words=[("w:top", "ON TOP!", .26, .3, .7, "sun"), ("w:blowhole!", "BLOWHOLE!", .26, .46, .6, "pill")]),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1700), "A whale breathes air, like you! It breathes in, and out, through a blowhole, on the top of its head.", trans="cut", beat="fact", tag="fact: the blowhole on top",
      cam2=(960, 550, 1560), props=[prop("hb", A.holeboard, 1100, 560, 1.0)],
      fx=[("fromto", 0.02, "#{p}hb-ring", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("to", "w:blowhole,", "#{p}hb-ring", {"opacity": 1, "duration": .3}, "a ring round the blowhole"),
          ("to", "w:blowhole,", "#{p}hb-ring", {"rotation": 90, "svgOrigin": "-180 54", "duration": 4.0, "ease": "none"}, ""),
          ("to", "w:top", "#{p}hb-arrow", {"y": 24, "duration": .35, "yoyo": True, "repeat": 5}, "the arrow points at the top of the head")],
      words=[("w:air,", "AIR!", .24, .3, .8, "sun"), ("w:blowhole,", "BLOWHOLE!", .24, .46, .56, "pill")]),
    S("paper_blue", (960, 600, 1500), "Where is the whale's blowhole? On the top of its head, or on its tail?", q=True, beat="fact", tag="question: top or tail", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("hb", A.holeboard, 1060, 700, .8)],
      fx=[("signs", "w:top", ["TOP", "TAIL"], 0, "wait:1.8"), ("to", "w:blowhole?", "#{p}hb-arrow", {"y": 20, "duration": .35, "yoyo": True, "repeat": 11}, "the arrow points")]),
    S("paper", (960, 540, 1700), "The fountain is the whale, breathing out! It looks like water. But it is a white cloud, from the whale's warm breath. Whoosh!", beat="fact", tag="fact: the fountain is its breath",
      cam2=(960, 520, 1560), props=[prop("bb", A.breathboard, 960, 700, .9)],
      fx=[("fromto", "w:breathing", "#{p}bb-cl", {"scaleY": .2, "opacity": .3, "svgOrigin": "-60 34"}, {"scaleY": 1, "opacity": 1, "duration": .8, "ease": "power2.out"}, "the breath cloud grows"),
          ("to", "w:Whoosh!", "#{p}bb-cl", {"scale": 1.08, "svgOrigin": "-60 34", "duration": .3, "yoyo": True, "repeat": 3}, "whoosh"),
          ("to", "w:warm", "#{p}bb-ln", {"y": -20, "duration": .4, "yoyo": True, "repeat": 5}, "")],
      words=[("w:breathing", "BREATHING OUT!", .74, .26, .5, "sun"), ("w:warm", "WARM BREATH", .74, .4, .5, "pill")]),
    S("paper", (960, 560, 1300), "Can you take a big breath, and blow it out, like a whale? Whoosh!", q=True, beat="fact", tag="copy me: breathe out like a whale", pause=3.0,
      cam2=(960, 540, 1600), props=[prop("bb", A.breathboard, 960, 720, .75)],
      fx=[("to", "w:breath,", "#{p}bb-cl", {"scale": .9, "svgOrigin": "-60 34", "duration": .6}, "breathe in"),
          ("to", "w:Whoosh!", "#{p}bb-cl", {"scale": 1.12, "svgOrigin": "-60 34", "duration": .5, "yoyo": True, "repeat": 5}, "whoosh!")],
      words=[("w:Whoosh!", "WHOOSH!", .76, .26, .7, "sun"), ("wait:0.4", "YOUR TURN!", .76, .4, .56, "pill")]),
    S("paper", (960, 580, 1500), "What makes the fountain? The whale's breath, or rain?", q=True, beat="fact", tag="question: breath or rain", pause=3.2,
      cam2=(960, 560, 1850), props=[prop("bb", A.breathboard, 960, 760, .7)],
      fx=[("signs", "w:breath,", ["BREATH", "RAIN"], 0, "wait:1.8"), ("to", "wait:0.4", "#{p}bb-cl", {"scale": 1.08, "svgOrigin": "-60 34", "duration": .4, "yoyo": True, "repeat": 7}, "the cloud puffs")]),
    S("paper_pink", (960, 540, 1700), "A whale can't breathe under the water. So it swims up, to the top of the water, to breathe!", beat="fact", tag="fact: up to the top to breathe",
      cam2=(960, 550, 1560), props=[prop("ub", A.upboard, 960, 600, 1.0)],
      fx=[("fromto", "w:swims", "#{p}ub-wh", {"y": 0}, {"y": -150, "duration": 2.4, "ease": "sine.inOut"}, "the whale swims up"),
          ("to", "w:top", "#{p}ub-arr", {"y": -24, "duration": .35, "yoyo": True, "repeat": 5}, "the arrow points up")],
      words=[("w:up,", "UP!", .22, .36, .8, "sun"), ("w:breathe!", "TO BREATHE!", .3, .5, .5, "pill")]),
    S("paper_pink", (960, 600, 1500), "Where does a whale go, to breathe? Up to the top, or down to the bottom?", q=True, beat="fact", tag="question: top or bottom", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("ub", A.upboard, 960, 700, .8)],
      fx=[("signs", "w:Up", ["TOP", "BOTTOM"], 0, "wait:1.8"), ("to", "w:breathe?", "#{p}ub-arr", {"y": -20, "duration": .35, "yoyo": True, "repeat": 11}, "the arrow points up")]),
    # ------------------------------------------------------------ WARM ENDING: the evening; the whale comes up near Tula to breathe; the rhyme and the tune
    S("opensea_eve", WIDE, "In the evening, the whale comes up near Tula, to breathe. Whoosh! And Tula floats, very still, and says hello.", trans="cut", beat="ending", tag="the evening: breathing together",
      cam2=(1000, 420, 1700), actors=EVE, hide=["milo"], props=[WHALE(), SPOUT()],
      fx=WH_AT(300, 0) + WH_UP(0.2, 2.6, "the whale comes up") + BLOW("w:Whoosh!", "sp", 2.4) + WTAIL("w:hello.", 2)
         + [("face", 0.02, "tula", "happy"), TBOB(0.2, 9, 6), ("nod", "w:hello.", "tula")],
      words=[("w:breathe.", "TO BREATHE", .34, .22, .5, "pill"), ("w:hello.", "HELLO!", .34, .33, .7, "sun")]),
    S("opensea_eve", TCL("opensea_eve", 900, stage=EVE), "Hooray! Now I know who makes the fountain! Keeping still was the best way!", who="tula", beat="ending", tag="Tula: now I know",
      actors=EVE, hide=["milo"], fx=[("face", 0.02, "tula", "happy"), ("hop", "w:Hooray!", "tula"), FLAP(0.2, 11), ("nod", "w:best", "tula")],
      words=[("w:Hooray!", "HOORAY!", .34, .22, .7, "sun"), ("w:best", "THE BEST WAY!", .34, .33, .5, "pill")]),
    S("opensea_eve", TCL("opensea_eve", 1000, dx=60, dy=-30, stage=EVE), RHYME, who="tula", beat="ending", tag="the whale rhyme",
      actors=EVE, hide=["milo"],
      fx=[FLAP(0.2, 15), ("face", 0.02, "tula", "happy"), ("nod", "w:sea,", "tula"), ("hop", "w:Whoosh", "tula"), ("nod", "w:white.", "tula"), ("hop", "w:sight!", "tula")],
      words=[("w:sea,", "UP, UP!", .82, .22, .5, "pill"), ("w:Whoosh", "WHOOSH!", .82, .32, .56, "sun"), ("w:breath,", "A WHALE BREATH!", .82, .42, .4, "pill")]),
    S("opensea_eve", (1000, 400, 1820), who="", sing=SING_PLAY, beat="song", tag="song: the whale tune", cam2=(960, 420, 1600),
      actors=EVE, props=[WHALE(), SPOUT()],
      fx=WH_AT() + WBOB(TB(0), 7) + BLOW(TB(0), "sp", 2.4) + WTAIL(TB(4), 2) + BLOW(TB(8), "sp", 2.4) + WTAIL(TB(12), 2)
         + [("face", 0.02, "tula", "happy"), FLAP(TB(1), 13), ("hop", TB(2), "tula"), ("fly", TB(1), "milo", 560, 200, 2.0), ("nod", TB(6), "tula"),
            ("fly", TB(9), "milo", 400, 210, 2.0), ("hop", TB(14), "tula")]
         + [("word", TB(0), "UP, UP, UP!", {"x": 1500, "y": 120, "size": 54, "cls": "sun", "hold": 4.4}),
            ("word", TB(8), "WHOOSH!", {"x": 1500, "y": 120, "size": 60, "cls": "pill", "hold": 4.4})]),
    S("opensea_eve", MC("opensea_eve", stage=EVE), "Tula, you floated still, and you waited. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=EVE, hide=["tula"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:waited.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .36, .36, .66, "sun")]),
    S("opensea_eve", (640, 420, 1300), "Do you remember? Did Tula float still, or did she splash?", q=True, beat="ending", tag="question: still or splash", pause=3.2,
      cam2=(660, 420, 1600), actors=EVE, hide=["milo"],
      fx=[("face", 0.02, "tula", "happy"), ("signs", "w:still,", ["STILL", "SPLASH"], 0, "wait:1.8"), TBOB(0.2, 9, 6)]),
    S("paper_blue", (960, 600, 1500), "And where is the whale's blowhole? On the top of its head, or on its nose?", q=True, beat="ending", tag="question: top or nose", pause=3.2,
      cam2=(960, 590, 1850), props=[prop("hb", A.holeboard, 1060, 700, .8)],
      fx=[("signs", "w:top", ["TOP", "NOSE"], 0, "wait:1.8"), ("to", "w:blowhole?", "#{p}hb-arrow", {"y": 20, "duration": .35, "yoyo": True, "repeat": 11}, "the arrow points")]),
    S("opensea_eve", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 440, 1700),
      actors=EVE, props=[WHALE(), SPOUT()],
      fx=WH_AT() + WBOB(0.2, 8) + BLOW("w:Whoosh", "sp", 2.4) + WTAIL("w:sight!", 2)
         + [("face", 0.02, "tula", "happy"), FLAP(0.2, 15), ("hop", "w:me!", "tula"), ("fly", "w:Whoosh", "milo", 380, 210, 1.6), ("hop", "w:sight!", "tula")],
      words=[("w:sea,", "UP, UP!", .44, .22, .5, "pill"), ("w:Whoosh", "WHOOSH!", .44, .32, .56, "sun")]),
    S("opensea_eve", (900, 400, 1700), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(920, 420, 1500),
      actors=EVE, hide=["milo"], props=[WHALE(), SPOUT()],
      fx=WH_AT() + WBOB(0.2, 3) + BLOW(0.4, "sp", 1.8) + [("face", 0.02, "tula", "happy"), ("hop", 0.6, "tula"), FLAP(0.4, 5)] + WTAIL(2.0, 2),
      words=[(TB(3), "A BIG NEW FRIEND!", .52, .32, .5, "sun")]),
    S("opensea_eve", (860, 380, 1500), "What a splashy, happy day, with a big new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(880, 400, 1700), actors=EVE, props=[WHALE()],
      fx=WH_AT() + WBOB(0.2, 5) + WTAIL("w:friend!", 2) + WBLINK("w:See") + [("face", 0.02, "tula", "happy"), ("hop", "w:happy", "tula"), ("hop", "w:See", "milo"), FLAP("w:See", 7)],
      words=[("w:friend!", "A NEW FRIEND!", .72, .22, .5, "sun"), ("w:See", "SEE YOU SOON!", .72, .32, .46, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", C("zoo_eve", "milo", "body", 760, 0, -40), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[("milo", "milo", 1180, 440, .62, False, True)],
      cam2=C("zoo_eve", "milo", "body", 1150, 0, -40),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep50:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))

# thumbnail (thumb.py): the promise: a tall white breath cloud over a big blue whale's back, Tula looking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep50": {"place": "opensea", "cam": (1000, 290, 1640),
                "actors": [("turtle", 420, 500, .52, False, "")],
                "props": [(A.whale, WX, WY, .7), (A.spout, WX, WY - 4, .9)],
                "words": [("WHOOSH!", 560, 120, 180, "sun", -4)]},
}
