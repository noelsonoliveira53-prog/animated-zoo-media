"""za_ep46 - Milo's Zoo Adventures: "Who Is Humming Near the Jungle Flowers?" (cartoon adventure, the 3D music-and-sync process: "beat").
Jungle week: Mango the spider monkey meets Zuzu the hummingbird (no voice: she hovers, zips, sips, flies backward and blinks), Milo.
A soft hum comes from the red flowers by Mango's tree, and something tiny and green zips away each time anyone looks. Mango wants to meet the
hummer. Guess 1: a bee? Mango peeks inside the flowers: no bee (and zip, something green zooms away behind her). Guess 2: the wind? The leaves
hang very still: no wind. Guess 3: Milo's own wings? Milo flaps: his wings go swish, not hum. Low moment: every time they hurry back, the hummer
is gone; Mango sits under her tree, a little sad ("maybe we will never meet it"; never crying; Milo stays). Then Mango's OWN idea: they ran
and hurried; she sits very still right by the flowers and waits. A tiny hummingbird zooms in and stops in the air in front of the flowers:
Zuzu. Her wings beat so fast they hum; she sips nectar from a red flower; she flies backward out of it. Three fact boards with questions, Mango
SAYS the rhyme, the tune is played on instruments. Nobody is hurt, lost, crying or trapped; nobody chases or touches the bird; the copy-me
moves are on the spot (hands by your ears, peek, blow like the wind, sit still).
Changed from the premise: "Milo's own wings" became a guess Milo tests himself (his flap goes "swish").

FACTS, read at the source on Dec 9 2026, about 7:45 PM ET by the session's clock (pages fetched by the session's page reader, which quoted these verbatim):
 [SDZ]  San Diego Zoo Wildlife Alliance, Hummingbird (animals.sandiegozoo.org/animals/hummingbird, read as node/100; the reader's stored copy of
        Dec 9 2026, loaded fully):
   "Their name refers to the humming sound made by their tiny, beating wings"   "The long, slender bill is adapted to collect nectar from flowers."
   "The bill protects the long, split tongue"   "Hummingbirds are the only birds that can fly backward."
   "Hummers can hover up to downward-hanging blossoms"   "most live in tropical rainforests."
 [ZN]   San Diego Zoo, Zoonooz "Flights of Fancy" (blogs.sandiegozoo.org; stored copy, loaded fully):
   "The name, "hummingbird," refers to the humming sound these birds make with their tiny, beating wings"
   "Hummingbirds are nectivores—about 90 percent of their diet is the nectar from flowers."   "Most hummingbirds are colored in shades of blue and green"
   "Like a helicopter, a hummingbird can go up, down, sideways, backward, and even upside down!"
 [UCD]  UC Davis Hummingbird Health and Conservation Program, Interesting Facts on Hummingbirds (hummingbirds.vetmed.ucdavis.edu; stored copy, loaded fully):
   "Hummingbirds got their name from the humming noise their wings make in flight."   "A hummingbird drinks nectar by protracting and contracting its tongue"
   "Hummingbirds are the only birds that can fly backwards."
 [NZ1]  Smithsonian's National Zoo, Hummingbirds (nationalzoo.si.edu/migratory-birds/hummingbirds; loaded fully):
   "hummingbirds are the only vertebrates capable of sustained hovering (staying in one place during flight)"   "they can fly backward and upside-down as well."
   "a long, tube-like tongue to draw nectar into their mouths"   "Most species live in the tropics"
 [NZ2]  Smithsonian's National Zoo, Ruby-throated hummingbird (loaded fully): "They feed while hovering, sticking their long tongues into the centers of
        flowers to draw out nectar."   "metallic green plumage"   "Males have a brilliant red throat"
 [BK]   Britannica Kids, Hummingbird (stored copy, loaded fully): "a hummingbird can hover in the air"   "is the only bird that can fly backward"
 Said as facts in the film (three fact boards, questions, recap): a hummingbird's name comes from the humming sound of its tiny wings, which beat
 very fast [SDZ, ZN, UCD]; hummingbirds drink sweet nectar from flowers with a long tongue [SDZ, ZN, UCD, NZ1, NZ2]; a hummingbird can stay still
 in the air (hover) and it is the only bird that can fly backward [SDZ, UCD, NZ1, BK]. Story moments that show them: her wings hum, she sips from a
 red flower with her tongue, she stops in the air in front of the flowers, she flies backward out of the flower.
 Drawn from the sources: green [NZ2 "metallic green plumage", ZN] with a red throat [NZ2], a long thin bill [SDZ]; the jungle home [SDZ "most live in
 tropical rainforests"]. Cartoon choices, not read: the pale belly, the shades, the size next to Mango (drawn bigger than life), the red trumpet flowers.
 NOT said as facts: how many times a second the wings beat (pages give different numbers), anything about bees or wind (the story's guesses only),
 that hummingbirds are shy, what "sweet" nectar is made of, that the bird is a girl (Zuzu is the story's name).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep07               # jungle_path
import art_za_ep26 as A26         # jungle_picnic
import art_za_ep32 as A32         # mangotree
import art_za_ep13 as A13         # think_bulb
import art_za_ep46 as A
import kit
from kit import Kit, prop
import kit as _kit


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (the end of a push-in, the start of a pull-out) and kept clear of the
    watermark corner, the frame top and the caption band (IMPROVE Dec 6-7: no word left of fx .3 above fy .2; words between fy .2 and .78,
    placed from the LAST camera of a push-in). As in za_ep38-za_ep45."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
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
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9: a two-line caption never sits on legs or feet): on the jungle places, wherever Mango's feet
    would be inside the frame but under 78% of its height, the camera's middle moves down until they end at 78%. Done BEFORE the words are
    placed (za_ep46 stills r1: moving the cameras afterwards pushed the words to the frame top)."""
    if place not in JUNGLE or "mango" in kw.get("hide", ()): return cam, kw
    ma = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "mango"]
    if not ma: return cam, kw
    fy = ma[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


JUNGLE = {"humflowers", "jungle_path", "jungle", "mangotree", "jungle_picnic"}

EP = {"id": "za_ep46", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "mango": {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08, "gain": .95}},
      "title": "Who Is Humming Near the Jungle Flowers?", "thumb_text": "ZOOM!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is humming near the jungle flowers? A soft hum comes from the red flowers by Mango's tree, and something tiny and green "
                      "zips away every time she looks. Mango the spider monkey wants to meet the hummer. Is it a bee? The wind? Milo's own wings? "
                      "Then Mango has her very own idea. A gentle jungle adventure for ages 2-6 about being patient and still, with questions to "
                      "answer, moves to copy and a little tune.\n"
                      "Kids see that a hummingbird's name comes from the humming sound of its tiny, fast wings, that hummingbirds drink sweet "
                      "nectar from flowers with a long tongue, and that a hummingbird can stay still in the air and is the only bird that can fly "
                      "backward.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Hummingbird; Zoonooz: Flights of Fancy); UC Davis Hummingbird "
                      "Health and Conservation Program (Interesting Facts on Hummingbirds); Smithsonian's National Zoo (Hummingbirds; Ruby-throated "
                      "hummingbird); Britannica Kids (Hummingbird)."),
      "tags": ["hummingbird for kids", "hummingbird cartoon", "why do hummingbirds hum", "hummingbird flies backward", "birds for kids",
               "rainforest animals for kids", "jungle animals for kids", "spider monkey", "monkey cartoon", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

G = 930                                                     # where feet stand on every jungle place here
MA = lambda x, y=G, s=.62, f=False: ("mango", "monkey", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "humflowers": [MA(640), MI(980, 520)],
    "jungle_path": [MA(760), MI(1100, 520)],
    "jungle": [MA(760), MI(1100, 520)],
    "mangotree": [MA(1000), MI(760, 560)],
    "jungle_picnic": [MA(760), MI(1180, 520)],
    "zoo_eve": [MA(760, 940), MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 560, 1920)
MC = lambda place="humflowers", w=780, dx=0, dy=30, stage=None: C(place, "mango", "head", w, dx, dy, stage=stage)      # Mango's face
MB = lambda place="humflowers", w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)      # Milo

# the hummingbird at a flower: she faces RIGHT (humr) with her bill tip in the mouth of a flower of the bush (A.FLOWERS: mouths face left)
HS = .8
FX, FY = A.FLOWERS[1]
BX, BY = round(FX - 175 * HS), round(FY + 26 * HS)          # her middle when her bill is in that flower
HB = lambda x=BX, y=BY, s=HS, hidden=False: prop("hb", A.humr, x, y, s, hidden)
ZP = lambda x, y, s=.7: prop("zp", A.zipaway, x, y, s, True)
HW = lambda x, y, s=.8, hidden=True: prop("hw", A.humwaves, x, y, s, hidden)
BULB = lambda x, y: prop("bulb", A13.think_bulb, x, y, .5, True)


def FLUT(at, pid="hb", n=120): return [("to", at, "#{p}%s-wing" % pid, {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": n, "ease": "none"}, "her wings beat very fast")]
def HOVER(at, pid="hb", n=11): return [("to", at, "#{p}%s-bird" % pid, {"y": -14, "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "she hovers in the air")]
def SIP(at, pid="hb", n=5): return [("to", at, "#{p}%s-tongue" % pid, {"opacity": 1, "duration": .12, "yoyo": True, "repeat": n}, "her long tongue sips")]
def HBLINK(at, pid="hb"): return [("to", at, "#{p}%s-lids" % pid, {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08, "delay": .1}]}, "she blinks")]
def ZIP(at, d=.7, dx=900): return [("show", at, "zp"), ("fromto", at, "#{p}zp-blur", {"x": 0, "opacity": 1}, {"x": dx, "opacity": 0, "duration": d, "ease": "power1.in"}, "zip! something green zooms away")]
def HUMS(at, n=5): return [("show", at, "hw"), ("to", at, "#{p}hw", {"scale": 1.12, "transformOrigin": "0% 50%", "duration": .3, "yoyo": True, "repeat": n}, "the hum lines pulse")]
def TAIL(at, n=5): return ("to", at, "#{p}mango-tail", {"rotation": 12, "svgOrigin": "40 -80", "duration": .25, "yoyo": True, "repeat": n}, "Mango swishes her tail")
def MFLAP(at, n=5): return [("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")]
def EARS(at): return [("arm", at, "mango", "l", 118), ("arm", at, "mango", "r", -118)]
def DOWN(at): return [("arm", at, "mango", "l", 0), ("arm", at, "mango", "r", 0)]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes are za_ep37's (checked by listen.py there and in za_ep38-45; score_za_ep46 plays them under the hook): chord tones or a whole step from them over C G F C.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 E5:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # hum, hum, hum, by the flowers red, a tiny bird with a shiny head (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "F4:1 A4:1 C5:1 A4:1 G4:1 E4:1 C5:1", "rest": 1}])     # wings so fast, she hums all day, forward, backward, zip away (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 G4:1 B4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Hum, hum, hum, by the flowers red, a tiny bird with a shiny head! Wings so fast, she hums all day. Forward, backward, zip away!"

STILL = [MA(820), MI(590, 840)]               # waiting by the flowers
MEET = [MA(760), MI(520, 700)]

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise from the first frame: a hum by the red flowers, something green zips away
    S("humflowers", (1120, 600, 1500), "Who is humming near the jungle flowers? Listen! Hum, hum, hum! Something is humming by the red flowers!", beat="hook", tag="hook: the hum by the flowers",
      cam2=(1180, 600, 1300), actors=[MA(640)], hide=["milo"], props=[ZP(1180, 470), HW(1150, 600)],
      fx=[("face", 0.02, "mango", "wow"), ("lookat", 0.1, "mango", 10), TAIL(0.3, 7)] + ZIP(0.2) + HUMS("w:Listen!", 9) + ZIP("w:Something", .6) + [("hop", "w:flowers!", "mango")],
      words=[("w:humming", "WHO?", .4, .22, .8, "sun"), ("w:Hum,:1", "HUM, HUM!", .4, .36, .62, "pill")]),
    S("humflowers", (1120, 620, 1400), "Is something humming by the flowers? Yes, or no?", q=True, beat="hook", tag="question: is something humming", pause=3.2,
      cam2=(1120, 620, 1720), actors=[MA(640)], hide=["milo"], props=[ZP(1180, 470), HW(1150, 600)],
      fx=[("face", 0.02, "mango", "wow"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8")] + HUMS(0.1, 13) + ZIP("wait:0.6", .6)),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Mango wants to meet the hummer
    S("jungle_path", WIDE, "Hello, I'm Milo! This is Mango, the spider monkey. Mango loves the red flowers, by her tree. And listen! Hum, hum, hum!", trans="cut", beat="goal", tag="Milo and Mango in the jungle",
      cam2=(960, 600, 1700), actors=[MA(380), MI(220, 700)],
      fx=[("hop", "w:Milo!", "milo"), ("face", 0.02, "mango", "happy"), ("walk", "w:Mango,:1", "mango", 380, 2.6), ("fly", "w:spider", "milo", 1580, 680, 2.0), TAIL("w:flowers,", 5),
          ("face", "w:listen!", "mango", "wow"), ("hop", "w:Hum,:3", "mango")],
      words=[("w:Mango,:1", "MANGO", .56, .3, .6, "pill"), ("w:Hum,:1", "HUM, HUM!", .56, .44, .6, "sun")]),
    S("humflowers", MC("humflowers", 820, 130), "Somebody is humming by my flowers! Who is it? I want to meet them!", who="mango", beat="goal", tag="Mango: I want to meet them",
      hide=["milo"], fx=[("face", 0.02, "mango", "wow"), ("lookat", "w:Somebody", "mango", 10), ("face", "w:want", "mango", "happy"), ("arm", "w:meet", "mango", "r", -110), ("hop", "w:them!", "mango")],
      words=[("w:Who", "WHO?", .74, .24, .9, "sun"), ("w:meet", "LET'S MEET THEM!", .72, .4, .5, "pill")]),
    S("jungle_path", (900, 660, 1300), "Can you put your hands by your ears, and listen, like Mango? Listen, listen!", q=True, beat="goal", tag="copy me: hands by your ears", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(760), MI(1180, 860)],
      fx=[("face", 0.02, "mango", "happy")] + EARS("w:hands") + [("lookat", "w:listen,", "mango", 10), ("fly", "wait:0.4", "milo", 1240, 820, 1.2), ("lookat", "wait:1.2", "mango", -10), ("hop", "wait:2.0", "milo")],
      words=[("w:hands", "LISTEN!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    S("humflowers", (1100, 620, 1400), "Where is the humming coming from? The flowers, or the sky?", q=True, beat="goal", tag="question: flowers or sky", pause=3.2,
      cam2=(1100, 620, 1720), actors=[MA(640)], hide=["milo"], props=[HW(1150, 600)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:flowers,", ["FLOWERS", "SKY"], 0, "wait:1.8"), ("lookat", "w:flowers,", "mango", 10)] + HUMS("w:humming", 13)),
    # ------------------------------------------------------------ OBSTACLE 1: a bee? Mango peeks inside the flowers: no bee; zip!
    S("humflowers", MC("humflowers", 820, 130), "Is it a bee? A little bee, with yellow stripes?", who="mango", beat="obstacle1", tag="Mango: is it a bee",
      hide=["milo"], props=[prop("tb", A.tbee, 900, 640, .5, True)],
      fx=[("face", 0.02, "mango", "happy"), ("show", "w:bee?", "tb"), TAIL("w:little", 5), ("nod", "w:stripes?", "mango")],
      words=[("w:bee?", "A BEE?", .76, .62, .62, "pill")]),
    S("humflowers", (1080, 620, 1500), "Mango tiptoes to the flowers, and peeks inside. No bee! But... zip! Something green zooms away, behind her!", beat="obstacle1", tag="peek: no bee, zip",
      cam2=(1120, 620, 1350), actors=[MA(640)], hide=["milo"], props=[ZP(1220, 380)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", "w:tiptoes", "mango", 400, 3.0), ("lookat", "w:peeks", "mango", 14), ("face", "w:No", "mango", "wow")] + ZIP("w:zip!", .8) + [("hop", "w:away,", "mango")],
      words=[("w:No", "NO BEE!", .4, .24, .62, "pill"), ("w:zip!", "ZIP!", .4, .38, .8, "sun")]),
    S("humflowers", (1100, 620, 1400), "Was there a bee in the flower? Yes, or no?", q=True, beat="obstacle1", tag="question: a bee in the flower", pause=3.2,
      cam2=(1100, 620, 1720), actors=[MA(1040)], hide=["milo"],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), TAIL("wait:0.6", 5)]),
    S("jungle_path", (900, 660, 1300), "Can you peek, like Mango? Hands over your eyes, and peek, peek, peek!", q=True, beat="obstacle1", tag="copy me: peek", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(760), MI(1180, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hands", "mango", "r", -160), ("arm", "w:peek,:1", "mango", "r", -120), ("arm", "w:peek,:2", "mango", "r", -160),
          ("fly", "wait:0.4", "milo", 1240, 820, 1.2), ("arm", "wait:1.2", "mango", "r", -120), ("hop", "wait:2.0", "milo")],
      words=[("w:peek,:1", "PEEK!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: the wind? The leaves hang very still
    S("jungle", WIDE, "Next, Mango looks up at the big leaves. Maybe it is the wind, humming in the trees!", trans="cut", beat="obstacle2", tag="is it the wind?",
      cam2=(960, 560, 1700), actors=[MA(400), MI(1500, 640)], props=[prop("tw", A.twind, 600, 430, .5, True)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.3, "mango", 300, 2.4), ("lookat", "w:up", "mango", -16), ("show", "w:wind,", "tw"), ("face", "w:wind,", "mango", "wow"), ("fly", "w:trees!", "milo", 1560, 600, 1.4)],
      words=[("w:leaves.", "BIG LEAVES", .55, .3, .56, "pill"), ("w:wind,", "THE WIND?", .55, .44, .62, "sun")]),
    S("jungle", (960, 300, 1300), "But the leaves hang very, very still. There is no wind at all!", beat="obstacle2", tag="still leaves, no wind",
      cam2=(960, 320, 1150), actors=[],
      fx=[],
      words=[("w:still.", "VERY STILL", .5, .4, .62, "sun"), ("w:wind", "NO WIND!", .5, .54, .62, "pill")]),
    S("jungle", (900, 660, 1300), "Can you blow, like the wind? Take a big breath, and blow, blow, blow!", q=True, beat="obstacle2", tag="copy me: blow like the wind", pause=3.0,
      cam2=(920, 650, 1600), actors=[MA(700), MI(1160, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:breath,", "mango"), ("face", "w:blow,:1", "mango", "wow"), ("fly", "wait:0.4", "milo", 1220, 820, 1.2), ("hop", "wait:1.6", "mango"), ("face", "wait:2.4", "mango", "happy")],
      words=[("w:blow,:1", "BLOW!", .6, .2, .66, "sun"), ("wait:0.4", "YOUR TURN!", .6, .31, .6, "pill")]),
    S("jungle", (900, 640, 1400), "Is it windy in the jungle? Yes, or no?", q=True, beat="obstacle2", tag="question: is it windy", pause=3.2,
      cam2=(900, 640, 1720), actors=[MA(700), MI(1160, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("lookat", "wait:0.6", "mango", -14), ("hop", "wait:2.0", "milo")]),
    # ------------------------------------------------------------ OBSTACLE 3: Milo's own wings? His flap goes swish, not hum
    S("jungle_path", MB("jungle_path", 820, stage=[MI(1100, 520)]), "Maybe it is my wings! Birds flap their wings. Let me try!", beat="obstacle3", tag="Milo: maybe my wings",
      actors=[MI(1100, 520)], hide=["mango"], props=[prop("tg", A.twing, 1340, 380, .5, True)],
      fx=[("face", 0.02, "milo", "wow"), ("show", "w:wings!", "tg"), ("hop", "w:flap", "milo"), ("face", "w:try!", "milo", "happy")] + MFLAP("w:try!", 3),
      words=[("w:wings!", "MY WINGS?", .2, .66, .5, "pill")]),
    S("jungle_path", (960, 600, 1500), "Milo flaps, and flaps. Flap, flap, flap! But his wings go swish, swish. Not hum!", beat="obstacle3", tag="Milo flaps: swish",
      cam2=(960, 600, 1350), actors=[MA(640), MI(1100, 720)],
      fx=[("face", 0.02, "mango", "happy")] + MFLAP("w:flaps,", 11) + [("fly", "w:Flap,:1", "milo", 1140, 660, 1.4), ("fly", "w:swish,:1", "milo", 1100, 720, 1.2), ("face", "w:Not", "mango", "wow"), ("nod", "w:hum!", "mango")],
      words=[("w:swish,:1", "SWISH!", .32, .2, .66, "sun"), ("w:Not", "NOT A HUM", .32, .31, .54, "pill")]),
    S("jungle_path", MC("jungle_path", 820, 130, stage=[MA(760)]), "It's not Milo's wings. But listen! Hum, hum! It's back at the flowers!", who="mango", beat="obstacle3", tag="Mango: not Milo's wings",
      actors=[MA(760)], hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("nod", "w:wings.", "mango"), ("face", "w:listen!", "mango", "wow"), ("lookat", "w:listen!", "mango", 10), ("hop", "w:flowers!", "mango")],
      words=[("w:wings.", "NOT MILO!", .74, .24, .6, "pill"), ("w:Hum,:1", "HUM, HUM!", .74, .38, .6, "sun")]),
    S("jungle_path", (920, 640, 1400), "Do Milo's wings go hum, or swish?", q=True, beat="obstacle3", tag="question: hum or swish", pause=3.2,
      cam2=(920, 640, 1720), actors=[MA(640), MI(1100, 860)],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:hum,", ["HUM", "SWISH"], 1, "wait:1.8")] + MFLAP("wait:0.4", 9)),
    # ------------------------------------------------------------ LOW MOMENT: gone again; a little sad (gentle: nobody cries, Milo stays)
    S("humflowers", WIDE, "Mango and Milo hurry back to the flowers. But zip! The hummer zooms away again. Every time they look, it is gone.", trans="cut", beat="low", tag="gone again",
      cam2=(1040, 600, 1700), actors=[MA(240), MI(90, 600)], props=[ZP(1180, 470)],
      fx=[("face", 0.02, "mango", "happy"), ("walk", 0.2, "mango", 560, 2.4), ("fly", 0.3, "milo", 560, 760, 2.4)] + ZIP("w:zip!", .7) + [("face", "w:zip!", "mango", "wow"), ("face", "w:gone.", "mango", "sad")],
      words=[("w:zip!", "ZIP!", .5, .26, .8, "sun"), ("w:gone.", "GONE AGAIN", .5, .4, .56, "pill")]),
    S("mangotree", (960, 640, 1400), "Mango sits under her tree. Not a bee. Not the wind. Not Milo's wings. Mango feels a little sad.", trans="cut", beat="low", tag="Mango a little sad",
      cam2=(980, 660, 1200), actors=[MA(1000), MI(700, 900)],
      fx=[("face", 0.02, "mango", "sad"), ("lookat", "w:sad.", "mango", 10), ("fly", "w:wind.", "milo", 740, 920, 1.4)],
      words=[("w:sad.", "A LITTLE SAD", .3 + .06, .24, .56, "pill")]),
    S("mangotree", MC("mangotree", 820, -120, stage=[MA(1000)]), "Every time we look, it zips away. Maybe we will never meet the hummer.", who="mango", beat="low", tag="Mango: maybe never",
      actors=[MA(1000)], hide=["milo"], fx=[("face", 0.02, "mango", "sad"), ("lookat", "w:Maybe", "mango", 12), ("arm", "w:never", "mango", "l", 30)],
      words=[("w:never", "MAYBE NOT...", .3, .26, .6, "pill")]),
    S("mangotree", (900, 700, 1200), "It's okay, Mango. I'm right here with you. Let's think, together.", beat="low", tag="Milo: let's think together",
      cam2=(900, 710, 1100), actors=[MA(1000), MI(760, 880)],
      fx=[("face", 0.02, "mango", "sad"), ("fly", 0.2, "milo", 780, 900, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "mango", "happy"), ("hop", "w:think,", "milo")],
      words=[("w:right", "RIGHT HERE", .34, .2, .5, "sun"), ("w:think,", "LET'S THINK!", .34, .31, .48, "pill")]),
    S("mangotree", (960, 660, 1300), "How does Mango feel now? Happy, or a little sad?", q=True, beat="low", tag="question: happy or sad", pause=3.2,
      cam2=(960, 660, 1600), actors=[MA(1000), MI(760, 740)],
      fx=[("face", 0.02, "mango", "sad"), ("signs", "w:Happy,", ["HAPPY", "SAD"], 1, "wait:1.8"), ("lookat", "wait:1.0", "mango", 10)]),
    # ------------------------------------------------------------ SOLUTION: Mango's own idea: sit very still by the flowers and wait
    S("mangotree", MC("mangotree", 820, -120, stage=[MA(1000)]), "I know! We ran, and we hurried, and we looked everywhere. I will sit very, very still, right by the flowers, and wait.", who="mango", beat="solution", tag="Mango's idea: sit still and wait",
      actors=[MA(1000)], hide=["milo"], props=[BULB(1170, 700)],
      fx=[("face", 0.02, "mango", "wow"), ("show", "w:know!", "bulb"), ("face", "w:still,", "mango", "happy"), ("arm", "w:flowers,", "mango", "r", -100), ("arm", "w:wait.", "mango", "r", 0), ("nod", "w:wait.", "mango")],
      words=[("w:hurried,", "SO FAST...", .3, .24, .56, "pill"), ("w:still,", "SIT STILL!", .3, .38, .62, "sun")]),
    S("humflowers", (1000, 640, 1500), "So Mango sits by the red flowers, as still as a stone. Milo sits very still, too. Quiet, quiet...", trans="cut", beat="solution", tag="they sit still",
      cam2=(1000, 650, 1350), actors=STILL,
      fx=[("face", 0.02, "mango", "happy"), ("face", "w:Milo", "milo", "happy"), ("arm", "w:Quiet,", "mango", "r", -150)],
      words=[("w:still:1", "STILL...", .56, .21, .6, "pill"), ("w:Quiet,", "QUIET...", .56, .33, .62, "sun")]),
    S("humflowers", (1000, 660, 1300), "Can you sit very still, like Mango? Still, still, still.", q=True, beat="solution", tag="copy me: sit still", pause=3.0,
      cam2=(1000, 660, 1600), actors=STILL,
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:still,:1", "mango", "r", -150), ("arm", "wait:1.4", "mango", "r", 0)],
      words=[("w:still,:1", "STILL!", .56, .21, .66, "sun"), ("wait:0.4", "YOUR TURN!", .56, .33, .6, "pill")]),
    S("humflowers", (1060, 620, 1400), "Hum, hum, hum... Look! A tiny bird zooms in, and stops in the air, right in front of the flowers!", beat="solution", tag="the tiny bird zooms in",
      cam2=(1020, 630, 1240), actors=STILL, props=[HB(hidden=True), HW(BX + 110, BY - 120, .7)],
      fx=[("face", 0.02, "mango", "happy")] + HUMS(0.1, 7) + [("show", "w:zooms", "hb"), ("fromto", "w:zooms", "#{p}hb-bird", {"x": -700, "y": -260}, {"x": 0, "y": 0, "duration": .8, "ease": "power2.out"}, "the tiny bird zooms in")]
         + FLUT("w:zooms", n=140) + HOVER("w:stops", n=9) + [("face", "w:Look!", "mango", "wow"), ("face", "w:Look!", "milo", "wow")] + HBLINK("w:front"),
      words=[("w:bird", "A TINY BIRD!", .42, .2, .56, "sun"), ("w:stops", "STOP!", .66, .64, .6, "pill")]),
    S("humflowers", (1060, 640, 1400), "Who is it? A bee, or a little bird?", q=True, beat="solution", tag="question: bee or bird", pause=3.2,
      cam2=(1060, 640, 1720), actors=STILL, props=[HB()],
      fx=[("face", 0.02, "mango", "wow"), ("signs", "w:bee,", ["BEE", "BIRD"], 1, "wait:1.8")] + FLUT(0.05, n=160) + HOVER(0.1, n=13) + HBLINK("wait:1.0")),
    S("humflowers", (BX + 40, BY - 40, 900), "It's a hummingbird! Hello, little hummingbird! Her name is Zuzu.", beat="solution", tag="reveal: Zuzu the hummingbird",
      cam2=(BX + 40, BY - 40, 800), actors=[], props=[HB()],
      fx=FLUT(0.05, n=140) + HOVER(0.1, n=9) + HBLINK("w:Hello,") + HBLINK("w:Zuzu."),
      words=[("w:hummingbird!:1", "A HUMMINGBIRD!", .4, .24, .5, "sun"), ("w:Zuzu.", "ZUZU", .4, .38, .62, "pill")]),
    S("humflowers", (BX + 40, BY - 40, 1000), "Listen! Zuzu's tiny wings beat so fast, they hum! Hum, hum, hum!", beat="solution", tag="her wings hum",
      cam2=(BX + 40, BY - 40, 880), actors=[], props=[HB(), HW(BX - 260, BY - 60, .7)],
      fx=FLUT(0.05, n=140) + HOVER(0.1, n=9) + HUMS("w:hum!", 9),
      words=[("w:fast,", "SO FAST!", .3 + .05, .24, .6, "sun"), ("w:hum!", "HUM, HUM!", .35, .38, .6, "pill")]),
    S("humflowers", (BX + 60, BY - 30, 1000), "Zuzu puts her long beak into a red flower, and drinks the sweet nectar. Sip, sip!", beat="solution", tag="she sips nectar",
      cam2=(BX + 80, BY - 30, 860), actors=[], props=[HB()],
      fx=FLUT(0.05, n=140) + HOVER(0.1, n=3) + SIP("w:drinks", 7) + SIP("w:Sip,", 5) + HBLINK("w:sweet"),
      words=[("w:nectar.", "NECTAR", .3 + .05, .24, .6, "pill"), ("w:Sip,", "SIP, SIP!", .35, .38, .66, "sun")]),
    S("humflowers", (BX - 40, BY - 40, 1200), "And look! Zuzu flies backward, out of the flower! Back, back, back!", beat="solution", tag="she flies backward",
      cam2=(BX - 80, BY - 40, 1300), actors=[], props=[HB()],
      fx=FLUT(0.05, n=140) + [("to", "w:backward,", "#{p}hb-bird", {"x": -320, "duration": 2.2, "ease": "sine.inOut"}, "she flies backward out of the flower")] + HBLINK("w:Back,:1"),
      words=[("w:backward,", "BACKWARD!", .5, .24, .66, "sun"), ("w:Back,:1", "BACK, BACK!", .5, .38, .56, "pill")]),
    S("humflowers", (1000, 700, 1000), "Hello, Zuzu! It was you! You were humming by my flowers!", who="mango", beat="solution", tag="Mango: hello, Zuzu",
      actors=[MA(820)], hide=["milo"], props=[HB(BX + 20, BY - 10)],
      fx=[("face", 0.02, "mango", "happy"), ("arm", "w:Hello,", "mango", "r", -120), ("hop", "w:you!", "mango"), ("arm", "w:flowers!", "mango", "r", 0)] + FLUT(0.05, n=140) + HOVER(0.1, n=9),
      words=[("w:Hello,", "HELLO!", .76, .56, .62, "sun"), ("w:you!", "IT WAS YOU!", .76, .68, .5, "pill")]),
    S("humflowers", (1040, 640, 1400), "Who was humming near the jungle flowers? Zuzu, or a frog?", q=True, beat="solution", tag="question: Zuzu or frog", pause=3.2,
      cam2=(1040, 640, 1720), actors=STILL, props=[HB()],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:Zuzu,", ["ZUZU", "FROG"], 0, "wait:1.8")] + FLUT(0.05, n=160) + HOVER(0.1, n=13) + HBLINK("wait:0.8")),
    # ------------------------------------------------------------ the three facts, each with its question
    S("paper_blue", (960, 540, 1560), "A hummingbird's name comes from the humming sound of its tiny wings. They beat so fast!", beat="fact", tag="fact: the hum comes from the wings",
      cam2=(960, 550, 1440), props=[prop("wb", A.wingboard, 700, 600, 1.0)],
      fx=[("to", "w:humming", "#{p}wbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 120, "ease": "none"}, "the wings beat fast"),
          ("to", "w:tiny", "#{p}wb-bird", {"y": -16, "duration": .4, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the bird hovers")],
      words=[("w:humming", "HUM!", .74, .3, .8, "sun"), ("w:fast!", "SO FAST!", .74, .46, .6, "pill")]),
    S("paper_blue", (960, 600, 1300), "What makes the humming sound? Its wings, or its feet?", q=True, beat="fact", tag="question: wings or feet", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("wb", A.wingboard, 900, 700, .8)],
      fx=[("signs", "w:wings,", ["WINGS", "FEET"], 0, "wait:1.8"), ("to", 0.1, "#{p}wbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 160, "ease": "none"}, "the wings beat fast")]),
    S("paper", (960, 540, 1560), "Hummingbirds drink sweet nectar from flowers. They sip it, with a long tongue!", beat="fact", tag="fact: nectar with a long tongue",
      cam2=(960, 550, 1440), props=[prop("nb", A.nectarboard, 820, 640, 1.0)],
      fx=[("to", "w:nectar", "#{p}nb-drop", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the nectar drop shines"),
          ("to", "w:sip", "#{p}nbb-tongue", {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 9}, "the long tongue sips"),
          ("to", 0.05, "#{p}nbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 140, "ease": "none"}, "the wings beat fast")],
      words=[("w:nectar", "NECTAR!", .74, .24, .62, "sun"), ("w:tongue!", "LONG TONGUE", .74, .38, .5, "pill")]),
    S("paper", (960, 600, 1300), "What does a hummingbird drink from flowers? Nectar, or milk?", q=True, beat="fact", tag="question: nectar or milk", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("nb", A.nectarboard, 960, 720, .75)],
      fx=[("signs", "w:Nectar,", ["NECTAR", "MILK"], 0, "wait:1.8"), ("to", 0.05, "#{p}nbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 160, "ease": "none"}, "the wings beat fast")]),
    S("paper_pink", (960, 540, 1560), "A hummingbird can stay still in the air. And it is the only bird that can fly backward!", beat="fact", tag="fact: hover and fly backward",
      cam2=(960, 550, 1440), props=[prop("bb", A.backboard, 640, 640, 1.0)],
      fx=[("to", "w:still", "#{p}bb-bird", {"y": -12, "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the bird stays still in the air"),
          ("to", 0.05, "#{p}bbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 140, "ease": "none"}, "the wings beat fast"),
          ("to", "w:backward!", "#{p}bb-bird", {"x": 120, "duration": 1.2, "ease": "sine.inOut"}, "the bird flies backward"),
          ("to", "w:only", "#{p}bb-arrow", {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "the arrow pulses")],
      words=[("w:still", "STAY STILL!", .76, .64, .5, "pill"), ("w:backward!", "BACKWARD!", .76, .78, .56, "sun")]),
    S("paper_pink", (960, 600, 1300), "Can a hummingbird fly backward? Yes, or no?", q=True, beat="fact", tag="question: fly backward", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("bb", A.backboard, 860, 720, .8)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:1.8"), ("to", 0.05, "#{p}bbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 160, "ease": "none"}, "the wings beat fast")]),
    # ------------------------------------------------------------ WARM ENDING: friends by the flowers; the rhyme and the tune
    S("humflowers", WIDE, "All afternoon, Mango and Zuzu are friends. Zuzu sips from the flowers, and Mango swings her tail!", trans="cut", beat="ending", tag="friends all afternoon",
      cam2=(1040, 600, 1700), actors=MEET, props=[HB()],
      fx=[("face", 0.02, "mango", "happy"), ("fly", 0.3, "milo", 540, 520, 1.6), ("hop", "w:friends.", "mango")] + FLUT(0.05, n=200) + HOVER(0.1, n=5) + SIP("w:sips", 5) + [TAIL("w:swings", 7), ("hop", "w:tail!", "mango")],
      words=[("w:friends.", "FRIENDS!", .44, .24, .66, "sun"), ("w:sips", "SIP, SIP!", .44, .38, .58, "pill")]),
    S("humflowers", MC("humflowers", 820, 130, stage=MEET), "Hooray! I found a new friend! Sitting still was the best way!", who="mango", beat="ending", tag="Mango: a new friend",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("hop", "w:Hooray!", "mango"), ("arm", "w:friend!", "mango", "r", -120), ("arm", "w:best", "mango", "r", 0), ("hop", "w:best", "mango")],
      words=[("w:Hooray!", "HOORAY!", .74, .24, .8, "sun"), ("w:best", "THE BEST WAY!", .74, .4, .56, "pill")]),
    S("humflowers", MC("humflowers", 900, 160, 0, stage=MEET), RHYME, who="mango", beat="ending", tag="the hum rhyme",
      actors=MEET, hide=["milo"], fx=[("face", 0.02, "mango", "happy"), ("nod", "w:Hum,:1", "mango"), ("arm", "w:tiny", "mango", "r", -120), ("arm", "w:Wings", "mango", "r", 0), TAIL("w:Wings", 5), ("hop", "w:Forward,", "mango"), ("hop", "w:away!", "mango")],
      words=[("w:Hum,:1", "HUM, HUM!", .64, .24, .6, "sun"), ("w:Wings", "WINGS SO FAST!", .64, .38, .44, "pill"), ("w:Forward,", "ZIP AWAY!", .64, .52, .54, "sun")]),
    S("humflowers", (1000, 640, 1800), who="", sing=SING_PLAY, beat="song", tag="song: the hum tune", cam2=(1040, 640, 1560),
      actors=MEET, props=[HB()],
      fx=[("face", 0.02, "mango", "happy"), ("fly", TB(1), "milo", 620, 640, 2.4), ("hop", TB(4), "mango"), ("fly", TB(7.5), "milo", 460, 700, 2.2), ("hop", TB(10), "mango"),
          ("fly", TB(11), "milo", 560, 660, 1.6), ("hop", TB(14), "mango"), TAIL(TB(6), 7)]
         + FLUT(0.05, n=220) + HOVER(TB(0), n=7) + SIP(TB(5), 5) + [("to", TB(8.5), "#{p}hb-bird", {"x": -160, "duration": 1.6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "she flies backward and back")] + HBLINK(TB(2)) + HBLINK(TB(12))
         + [("word", TB(0), "HUM, HUM!", {"x": 900, "y": 380, "size": 64, "cls": "sun", "hold": 4.4}),
            ("word", TB(7.5), "WINGS SO FAST!", {"x": 900, "y": 380, "size": 52, "cls": "sun", "hold": 2.4}),
            ("word", TB(13), "ZIP AWAY!", {"x": 900, "y": 380, "size": 58, "cls": "pill", "hold": 1.9})]),
    S("humflowers", MB("humflowers", 820, stage=MEET), "Mango, you sat so still. That was your own idea!", beat="ending", tag="Milo: your own idea",
      actors=MEET, hide=["mango"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:still.", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .3, .7, "sun")]),
    S("humflowers", (1000, 640, 1400), "Do you remember? How did Mango meet Zuzu? By sitting still, or by running fast?", q=True, beat="ending", tag="question: still or run", pause=3.2,
      cam2=(1000, 640, 1720), actors=STILL, props=[HB()],
      fx=[("face", 0.02, "mango", "happy"), ("signs", "w:sitting", ["STILL", "RUN"], 0, "wait:1.8"), ("hop", "wait:1.0", "mango")] + FLUT(0.05, n=180) + HOVER(0.1, n=15)),
    S("paper_blue", (960, 600, 1300), "And what makes a hummingbird hum? Its wings, or its tail?", q=True, beat="ending", tag="question: wings or tail", pause=3.2,
      cam2=(960, 610, 1600), props=[prop("wb", A.wingboard, 900, 700, .8)],
      fx=[("signs", "w:wings,", ["WINGS", "TAIL"], 0, "wait:1.8"), ("to", 0.1, "#{p}wbb-wing", {"scaleY": .2, "svgOrigin": "10 -18", "duration": .05, "yoyo": True, "repeat": 160, "ease": "none"}, "the wings beat fast")]),
    S("jungle_picnic", WIDE, RHYME, trans="cut", beat="ending", tag="the closing rhyme", cam2=(1000, 600, 1700),
      actors=[MA(760), MI(560, 560)], props=[prop("tr1", A.trumpet, 1320, 700, .7), HB(1320 - round(175 * HS), 700 + round(26 * HS))],
      fx=[("face", 0.02, "mango", "happy"), ("hop", "w:flowers", "milo"), ("arm", "w:tiny", "mango", "r", -120), TAIL("w:Wings", 5), ("arm", "w:Forward,", "mango", "r", 0),
          ("fly", "w:Forward,", "milo", 480, 560, 1.6), ("hop", "w:away!", "mango")] + FLUT(0.05, n=220) + HOVER(0.1, n=9) + SIP("w:fast,", 5),
      words=[("w:Hum,:1", "HUM, HUM!", .5, .22, .55, "sun"), ("w:Wings", "WINGS SO FAST!", .5, .34, .5, "pill")]),
    S("jungle_picnic", (1000, 640, 1500), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(1020, 650, 1840),
      actors=[MA(760), MI(560, 560)], props=[prop("tr1", A.trumpet, 1320, 700, .7), HB(1320 - round(175 * HS), 700 + round(26 * HS))],
      fx=[("face", 0.02, "mango", "happy"), ("hop", 0.6, "mango"), ("hop", 2.0, "milo"), ("fly", 2.4, "milo", 500, 560, 1.0)] + FLUT(0.05, n=140) + HOVER(0.1, n=7),
      words=[(TB(3), "FRIENDS!", .5, .2, .8, "sun")]),
    S("jungle_picnic", (1000, 640, 1600), "What a happy day, with a tiny new friend! See you on the next adventure, friends!", beat="ending", tag="goodbye: next adventure",
      cam2=(1000, 640, 1800), actors=[MA(760), MI(560, 560)], props=[prop("tr1", A.trumpet, 1320, 700, .7), HB(1320 - round(175 * HS), 700 + round(26 * HS))],
      fx=[("face", 0.02, "mango", "happy"), ("face", "w:happy", "milo", "happy"), ("arm", "w:See", "mango", "r", -130), ("hop", "w:friends!", "mango")] + FLUT(0.05, n=200) + HOVER(0.1, n=9) + HBLINK("w:adventure,"),
      words=[("w:friend!", "A NEW FRIEND!", .5, .22, .56, "sun"), ("w:See", "SEE YOU SOON!", .5, .34, .5, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the zoo gate behind him
    S("zoo_eve", MB("zoo_eve", w=760, stage=[MI(1180, 440, .68)]), SUBSCRIBE_LINE, trans="cut", beat="ending", tag="goodbye: like and subscribe", actors=[MI(1180, 440, .68)],
      cam2=MB("zoo_eve", w=1150, stage=[MI(1180, 440, .68)]),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("fly", "w:forget", "milo", 1100, 470, 1.2), ("hop", "w:subscribe,", "milo"), ("fly", "w:supporting", "milo", 1240, 430, 1.2), ("hop", "w:See", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

_i = next(k for k, x in enumerate(SHOTS) if (x.get("tag") or "").startswith("INTRO 1")); SHOTS[_i] = dict(SHOTS[_i], trans="cut")      # the first intro enters on a cut: no iris disc
SHOTS[0]["score"] = "score_za_ep46:score"; SHOTS[0]["score_shots"] = 2      # the episode's tune on recorded instruments from the first frame of the hook (IMPROVE Dec 6)
SHOTS[-4] = dict(SHOTS[-4], trans="cut")      # the closing intro enters on a cut, not the iris (IMPROVE Dec 6, zc_ep31: no blue disc)

# every question and copy-me shot ends on a real pull-out of at least 20% (IMPROVE Dec 4, gc_ep11: 10% pull-outs failed pace_check)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.22)))
        _s["cam2"] = _feet(_s["place"], _s["cam"], dict(cam2=_s["cam2"], actors=_s["actors"], hide=_s["hide"]))[1]["cam2"]      # the wider end keeps her feet above the band too

# thumbnail (thumb.py): the promise's answer picture: one tiny green hummingbird hovering at a red flower, Mango peeking; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep46": {"place": "humflowers", "cam": (BX + 20, BY - 40, 820),
                "actors": [("monkey", 800, 930, .62, False, "")],
                "props": [(A.humr, BX, BY, HS * 1.0)],
                "words": [("ZOOM!", 960, 170, 190, "sun", -4)]},
}
