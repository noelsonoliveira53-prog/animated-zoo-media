"""zc_ep55: "How Do Bats Find Their Way in the Dark?" - a cartoon fact lesson (2D, Night forest week: Puff the little bat and Hazel the
hedgehog), told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking
pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE", "A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one night in the wood, from dusk to dawn. Cold open on the promise: Puff flying in the dark wood, her call going out. Milo says
his name, the main intro. Part 1 (dusk): Hazel trots out of her nest; up on a branch Puff is still asleep, hanging upside down; she wakes:
night is a bat's time; why upside down? so she can just let go, drop and fly; she drops and flies; she wants a moth for supper at the moon
pond past the tall trees (the goal); the friends go with her, BUT under the tall trees it is too dark for Milo to see the path; Puff: I have
a bat trick. Part 2 (the dark wood, a different kind of problem: no light): Puff calls, the sound bounces off a big tree and comes back, an
echo; the echo tells her the tree is right ahead, so she flies round it; Milo heard nothing: most bat calls are too high for people to hear;
bats are not blind, they can see, but echoes help in the deep dark; call and listen, she leads her friends between the trees to the moon pond.
Part 3 (the pond: finding a small, moving thing): Puff calls for an echo from a moth; the echo tells where a thing is, how big, its shape;
her calls come faster as she gets close; snap, the moth; a bat can eat over a thousand tiny insects in one night; dawn: Puff flies home and
hangs upside down to sleep, Hazel curls up in her nest (callback to the first scene). Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Nobody is hurt, lost, scared or alone: the friends are together the whole time, "too dark to see" is a puzzle Puff solves at once, nobody
bumps into anything, the moth is supper the way bats really eat (as zc_ep49's frog), shown as a quick snap with no fear.

FACTS, read at the source on Dec 19 2026, about 1:50 PM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all seven loaded):
 [NPS]  National Park Service, Echolocation - Bats (nps.gov/subjects/bats/echolocation.htm): "Bats navigate and find insect prey using
        echolocation."; "The sound waves emitted by bats bounce off objects in their environment."; "Then, the sounds return to the bats'
        ears"; "They produce sound waves at frequencies above human hearing, called ultrasound."; "it produces a rapid series of calls to
        pin-point the exact location of its prey".
 [MD]   Maryland DNR, Bat Echolocation: "enables them to navigate and find food in the dark"; "Bats produce echolocation by emitting high
        frequency sound pulses through their mouth or nose and listening to the echo."; "With this echo, the bat can determine the size,
        shape and texture of objects in its environment."; "Most bat echolocation occurs beyond the range of human hearing."; "Bats can see as
        well as humans can".
 [ASU]  Ask A Biologist (Arizona State University), Echolocation (the page's description, verbatim): "Bats use echolocation to navigate and
        find food in the dark."; "To echolocate, bats send out sound waves from the mouth or nose."; "Bats listen to the echoes to figure out
        where the object is, how big it is, and its shape."
 [FM]   Field Museum, "Do All Bats Echolocate?": "Echolocation is useful for navigation (not running into that tree up ahead)"; "finding food
        (zeroing in on a tasty moth fluttering nearby)".
 [PIS]  National Park Service, Pipe Spring National Monument, Bats: "Bats can eat over 1,000 mosquito sized insects in one night".
 [IFAW] International Fund for Animal Welfare, Facts About Bats: "During the day, they rest in shelters known as roosts"; "They also rest
        upside down so they can drop quickly and fly away if needed."; "you'll only see bats flying around outside during the night";
        "advanced vision that's attuned to low light and helps them hunt in the dark".
 [CMI]  The Children's Museum of Indianapolis, "Why Do Bats Sleep Upside Down?": "And while you and I are awake, bats are sleeping ... upside
        down!"; "these nocturnal creatures".
 Said as: bats rest in the daytime, hanging upside down, and fly at night [IFAW, CMI]; hanging upside down, a bat can just let go, drop and fly
 away [IFAW]; a bat sends out calls from its mouth or its nose [MD, ASU]; the sound bounces off things and comes back to its ears, an echo,
 and the bat listens [NPS, MD, ASU]; the echo tells it where a thing is, how big it is and its shape [ASU, MD]; so it does not bump into the
 tree ahead [FM] and finds insects like moths [NPS, FM]; most bat calls are too high for people to hear [MD, NPS]; bats are not blind, they
 can see [MD, IFAW], and echoes help them find the way in the dark [MD, ASU]; close to an insect the calls come quick, quick, quick, to find
 just the right spot [NPS]; a bat can eat over a thousand tiny insects in one night [PIS].
 Not facts, said as what happens in THIS story: Puff's branch and her supper wish, the moon pond, Milo not hearing the call (said only by
 Milo, about Milo), Hazel following Puff's voice. Hazel's night walks were told in za_ep17; Puff met Hazel in za_ep44.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep06                # Puff the little bat (rigs "bat", "bat_hang")
import art_za_ep17 as A17         # dusk_wood, darkwood, dawn_wood
import art_za_ep29                # moonpond
import art_za_ep44                # glidewood
import art_za_ep61 as A61         # the moth with a soft glow (art_zc_ep49.moth)
import art_zc_ep55 as A           # Puff asleep, the branch tree, the sound rings, the boards
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep47-54's helper)."""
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


EP = {"id": "zc_ep55", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8},
               "puff": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9},
               "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "How Do Bats Find Their Way in the Dark?", "thumb_text": "ECHO!", "series": "Animal Facts with Milo",
      "description": ("How do bats find their way in the dark? When the moon comes up, Puff the little bat wakes up hungry, and the way to the moon "
                      "pond goes under the tall, dark trees. Spend one night in the wood with Puff, Hazel the hedgehog and Milo the bluebird: a "
                      "gentle night forest animal story for ages 2-6, with a little quiz at the end.\n"
                      "Kids see that bats rest in the daytime, hanging upside down, and fly at night; that hanging upside down, a bat can just let "
                      "go and fly; that a bat sends out calls from its mouth or nose and listens for the echo that bounces back; that the echo "
                      "tells it where things are, how big they are and their shape, so it flies around trees and finds insects like moths; that "
                      "most bat calls are too high for people to hear; that bats are not blind; and that a bat can eat over a thousand tiny "
                      "insects in one night.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Park Service (Echolocation - Bats; Pipe Spring National Monument, Bats); Maryland "
                      "Department of Natural Resources (Bat Echolocation); Ask A Biologist, Arizona State University (Echolocation); Field Museum "
                      "(Do All Bats Echolocate?); International Fund for Animal Welfare (Facts About Bats); The Children's Museum of Indianapolis "
                      "(Why Do Bats Sleep Upside Down?)."),
      "tags": ["how do bats find their way in the dark", "bats for kids", "bat facts for kids", "echolocation for kids", "bat echolocation",
               "nocturnal animals for kids", "night animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Puff the bat", "Hazel the hedgehog", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ actors
GD = 935                                  # dusk_wood, dawn_wood, darkwood: where feet stand
GW = 945                                  # glidewood
GP = 948                                  # moonpond
BX, BY = 1240, 330                        # dusk_wood / dawn_wood: where Puff's toes hold the branch
HZ = lambda x, y=GD, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
PH = lambda x=BX, y=BY + 8, s=.42, k="bat_hang": ("puff", k, x, y, s, False)          # Puff hanging (k: bat_hang awake, bat_sleep asleep)
PF = lambda x, y, s=.42: ("puff", "bat", x, y, s, False)                               # Puff flying
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)
DUSK = [HZ(560), PH(k="bat_sleep"), MI(860, 520)]
DUSKA = [HZ(560), PH(), MI(860, 520)]
DARK = [HZ(560), PF(1060, 560), MI(820, 520)]
GLIDE = [HZ(700, GW), PF(1000, 540), MI(1220, 600)]
POND = [HZ(420, GP), PF(1000, 520), MI(700, 540)]
DAWN = [HZ(560), PH(), MI(860, 560)]
STAGES = {
    "dusk_wood": DUSK, "darkwood": DARK, "glidewood": GLIDE, "moonpond": POND, "dawn_wood": DAWN,
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ props and moves
TREE = lambda: prop("tr", A.branchtree, BX, BY, 1.0)
RING = lambda x, y, s=.6, n="rg": prop(n, A.rings, x, y, s, True)
ECHO = lambda x, y, s=.6, n="ec": prop(n, lambda q: A.rings(q, True), x, y, s, True)
MOTH = lambda x, y, s=.9, hidden=False: prop("mo", A61.moth, x, y, s, hidden)
ZZZ = lambda x, y, s=.5: prop("zz", A17.zzz, x, y, s)
NIGHT_B = lambda y=560, s=.76: prop("nb", A.nightboard, 960, y, s)
ECHO_B = lambda y=560, s=.76: prop("eb", A.echoboard, 960, y, s)
MOTH_B = lambda y=560, s=.76: prop("mb", A.mothboard, 960, y, s)


def FLAP(at, n=9, who="puff", d=.12): return ("to", at, f"#{{p}}{who}-wl,#{{p}}{who}-wr", {"scaleY": .55, "transformOrigin": "50% 50%", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} flaps her wings")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")
def CALL(at, n="rg", times=2, what="Puff calls: the sound goes out"):
    """the three arcs of a rings prop light up one after another, nearest first, `times` times"""
    return [("fromto", at, f"#{{p}}{n}_w", {"opacity": 0}, {"opacity": 1, "duration": .1}, what),
            ("fromto", at, f"#{{p}}{n}-a,#{{p}}{n}-b,#{{p}}{n}-c", {"opacity": 0}, {"opacity": 1, "duration": .22, "stagger": {"each": .22, "repeat": 2 * times, "yoyo": True}}, "")]
def BACK(at, n="ec", times=2, what="the echo comes back"):
    """an echo: the arcs light up farthest first, toward the bat"""
    return [("fromto", at, f"#{{p}}{n}_w", {"opacity": 0}, {"opacity": 1, "duration": .1}, what),
            ("fromto", at, f"#{{p}}{n}-c,#{{p}}{n}-b,#{{p}}{n}-a", {"opacity": 0}, {"opacity": 1, "duration": .22, "stagger": {"each": .22, "repeat": 2 * times, "yoyo": True}}, "")]
def FLUTTER(at, n=41): return ("to", at, "#{p}mo-wl,#{p}mo-wr", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .1, "yoyo": True, "repeat": n}, "the moth flutters")
def SWAY(at, who="puff", n=5): return ("to", at, f"#{{p}}{who}-swing", {"rotation": 6, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} sways on her branch")
def TROT(at, dx, d): return ("walk", at, "hazel", dx, d)
def HIDE0(who): return ("fromto", 0.02, f"#{{p}}{who}_w", {"opacity": 0}, {"opacity": 0, "duration": .1}, "")
def SWAP(at, a, b, what): return [("to", at, f"#{{p}}{a}_w", {"opacity": 0, "duration": .08}, what), ("to", at, f"#{{p}}{b}_w", {"opacity": 1, "duration": .08}, "")]

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (960, 540, 1920)
HC = lambda place, st=None, w=980, dx=-20, dy=-80: C(place, "hazel", "head", w, dx, dy, stage=st)       # Hazel whole, her face in the middle, room above her spines
HV = lambda place, st=None, h=1150, dx=-120, dy=40: V(place, "hazel", "head", h, dx, dy, stage=st)
FC = lambda place, st=None, w=720, dx=-80, dy=40: C(place, "puff", "head", w, dx, dy, stage=st)         # Puff's face, room for words on the left
FV = lambda place, st=None, h=1050, dx=-20, dy=60: V(place, "puff", "head", h, dx, dy, stage=st)
BC = lambda place, st=None, w=760: C(place, "milo", "body", w, -60, 30, stage=st)
BV = lambda place, st=None, h=900: V(place, "milo", "body", h, -60, -40, stage=st)
BOARD = dict(cam=(960, 560, 1600), cam2=(960, 560, 1680), pcam=(960, 560, 1900), pcam2=(960, 560, 1980))

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "When does Puff sleep? In the day, or at night?", "right": "IN THE DAY", "wrong": ["AT NIGHT"],
     "rev": ("night", "In the day! Bats rest all day long, and fly at night.", "IN THE DAY!")},
    {"q": "How does Puff hang when she sleeps? Upside down, or on her tummy?", "right": "UPSIDE DOWN", "wrong": ["ON HER TUMMY"],
     "rev": ("night", "Upside down! So she can just let go, and fly away.", "UPSIDE DOWN!")},
    {"q": "What came back to Puff's ears? An echo, or a song?", "right": "AN ECHO", "wrong": ["A SONG"],
     "rev": ("echo", "An echo! Her call bounced off the tree, and came right back.", "AN ECHO!")},
    {"q": "What did Puff find for supper at the pond? A moth, or an apple?", "right": "A MOTH", "wrong": ["AN APPLE"],
     "rev": ("moth", "A moth! Her echo told her just where it was.", "A MOTH!")},
    {"q": "Can bats see? Yes, or no?", "right": "YES", "wrong": ["NO"],
     "rev": ("echo", "Yes! Bats can see, and echoes help them in the dark, too.", "YES!")},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Puff flying in the dark wood, her call going out
    S("darkwood", (1220, 500, 1000), "How do bats find their way in the dark? Look! Puff the little bat is flying, and it's so very dark in here!",
      q=True, tag="hook: Puff in the dark", actors=[PF(1000, 600, .5)], props=[RING(1150, 470, .55)], cam2=(1200, 500, 900),
      pcam=(1160, 520, 1250), pcam2=(1160, 520, 1180),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 61), ("to", 0.02, "#{p}puff_w", {"x": "+=120", "y": "-=30", "duration": 6.0, "ease": "sine.inOut"}, "Puff flies on"), ("to", 0.02, "#{p}rg_w", {"x": "+=120", "y": "-=30", "duration": 6.0, "ease": "sine.inOut"}, "")]
         + CALL("w:Look!", "rg", 3),
      words=[("w:dark?", "DARK?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("darkwood", BC("darkwood", DARK, 820), "I'm Milo the bluebird! Tonight, Hazel and I fly along with Puff, to see how a bat finds its way.", tag="hook: Milo",
      pcam=BV("darkwood", DARK), cam2=BC("darkwood", DARK, 680), pcam2=BV("darkwood", DARK, 820), hide=["puff", "hazel"],
      fx=[MFLAP("w:Milo", 5), ("face", 0.02, "milo", "happy"), ("hop", "w:Hazel", "milo"), MFLAP("w:Puff,", 5), ("hop", "w:way.", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .6, "sun", (.5, .32), .7), ("w:Puff,", "PUFF!", .3, .62, .7, "pill", (.5, .62), .7)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: dusk: Puff wakes, why upside down, she drops and flies, the goal, too dark for Milo
    S("dusk_wood", WIDE, "The sun is down, and the moon comes up over the wood. Hazel trots out of her leafy nest, ready for the night.", part=1, trans="iris", tag="dusk: Hazel comes out",
      actors=[HZ(330), PH(k="bat_sleep"), MI(-80, 400)], props=[TREE()], pcam=(860, 640, 1800), cam2=(940, 560, 1760), pcam2=(860, 640, 1820),
      fx=[("fly", 0.2, "milo", 860, 520, 4.0), MFLAP(0.2, 11), ("face", 0.02, "hazel", "happy"), TROT("w:trots", 230, 2.2), ("hop", "w:night.", "hazel")],
      words=[("w:moon", "THE MOON!", .38, .22, .7, "pill", (.32, .3), .7), ("w:night.", "NIGHT TIME!", .25, .58, .8, "sun", (.62, .5), .6)]),
    S("dusk_wood", HC("dusk_wood", DUSK), "Good evening, Milo! Look up there, on that branch. Somebody is still fast asleep.", who="hazel", part=1, tag="Hazel: somebody is asleep",
      pcam=HV("dusk_wood", DUSK), cam2=HC("dusk_wood", DUSK, 900), pcam2=HV("dusk_wood", DUSK, 1080), hide=["milo", "puff"], props=[TREE()],
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:Milo!", "hazel"), ("lookat", "w:up", "hazel", -14), ("nod", "w:asleep.", "hazel")],
      words=[("w:branch.", "UP THERE!", .72, .22, .7, "sun", (.5, .32), .7)]),
    S("dusk_wood", (1160, 470, 900), "It's Puff the little bat, hanging upside down, holding on with her feet. She has slept there all day long.", part=1, tag="Puff asleep upside down",
      actors=[PH(k="bat_sleep")], props=[TREE(), ZZZ(1330, 470, .45)], pcam=(1200, 520, 1050), cam2=(1180, 470, 800), pcam2=(1200, 510, 880),
      fx=[SWAY(0.2, "puff", 9), ("to", 0.2, "#{p}zz", {"y": "-=24", "opacity": .5, "duration": 1.2, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "zzz")],
      words=[("w:upside", "UPSIDE DOWN", .3, .7, .7, "sun", (.5, .74), .7), ("w:day", "ALL DAY", .3, .3, .7, "pill", (.3, .6), .7), ("w:slept", "SO SLEEPY", .75, .72, .6, "sun", (.32, .47), .5)]),
    S("dusk_wood", FC("dusk_wood", DUSKA, 760, -100, -20), "Oh! Good evening, Hazel! Good evening, Milo! Is it night already? Then it's my time to wake up!", who="puff", part=1, tag="Puff wakes up",
      actors=[PH()], props=[TREE()], pcam=FV("dusk_wood", DUSKA, 1100, -30, 40), cam2=FC("dusk_wood", DUSKA, 680, -100, -20), pcam2=FV("dusk_wood", DUSKA, 1040, -30, 40),
      fx=[("face", 0.02, "puff", "wow"), SWAY(0.2, "puff", 3), ("face", "w:Good", "puff", "happy"), FLAP("w:night", 5), ("hop", "w:wake", "puff")],
      words=[("w:night", "NIGHT!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_blue", **BOARD, say="Bats rest in the daytime, often hanging upside down. Then, when night comes, out they fly!", part=1, tag="fact: rest by day, fly by night",
      props=[NIGHT_B()],
      fx=[("to", 0.2, "#{p}nb-zzz", {"y": "-=20", "opacity": .4, "duration": 1.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "zzz in the day"),
          ("to", "w:night", "#{p}nb-fbat-wl,#{p}nb-fbat-wr", {"scaleY": .55, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 21, "ease": "sine.inOut"}, "the night bat flaps"),
          ("to", "w:fly!", "#{p}nb-flyer", {"y": "-=60", "duration": 1.0, "ease": "sine.out"}, "the night bat flies up")],
      words=[("w:daytime,", "DAY: REST", .28, .22, .6, "sun", (.27, .3), .42), ("w:night", "NIGHT: FLY", .72, .22, .6, "pill", (.73, .3), .42)]),
    S("dusk_wood", (1000, 600, 1500), "Puff, why do you sleep upside down? Doesn't it feel funny?", who="hazel", part=1, tag="Hazel: why upside down?",
      actors=[HZ(700), PH()], props=[TREE()], pcam=(1000, 620, 1500), cam2=(1000, 600, 1400), pcam2=(1000, 620, 1440), hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy"), ("lookat", 0.02, "hazel", -12), ("nod", "w:upside", "hazel"), ("face", 0.02, "puff", "happy"), SWAY("w:funny?", "puff", 3)],
      words=[("w:upside", "WHY?", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("dusk_wood", FC("dusk_wood", DUSKA, 760, -100, -20), "Not for a bat! Hanging upside down, I can just let go, and drop, and fly away. Watch me!", who="puff", part=1, tag="Puff: I can just let go",
      actors=[PH()], props=[TREE()], pcam=FV("dusk_wood", DUSKA, 1100, -30, 40), cam2=FC("dusk_wood", DUSKA, 680, -100, -20), pcam2=FV("dusk_wood", DUSKA, 1040, -30, 40),
      fx=[("face", 0.02, "puff", "happy"), SWAY("w:Hanging", "puff", 5), FLAP("w:fly", 5)],
      words=[("w:go,", "LET GO!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("dusk_wood", (1100, 560, 1400), "Puff lets go of the branch. Down she drops, and out go her wings. Flap, flap, flap!", part=1, tag="Puff drops and flies",
      actors=[PH(), ("puffb", "bat", BX, BY + 300, .42), MI(940, 620)], props=[TREE()], pcam=(1040, 600, 1500), cam2=(1100, 560, 1240), pcam2=(1040, 600, 1440),
      fx=[HIDE0("puffb"), ("to", "w:Down", "#{p}puff_w", {"y": "+=120", "duration": .45, "ease": "power2.in"}, "Puff drops"), *SWAP("w:out", "puff", "puffb", "her wings open"),
          ("to", "w:out", "#{p}puffb_w", {"y": "-=60", "duration": .5, "ease": "sine.out"}, ""), FLAP("w:out", 31, "puffb"),
          ("fly", "w:Flap,", "puffb", 740, 390, 2.2), ("face", 0.02, "milo", "wow"), ("face", "w:Flap,", "milo", "happy")],
      words=[("w:drops,", "DROP!", .62, .72, .8, "pill", (.62, .7), .8), ("w:Flap,", "FLAP, FLAP!", .75, .3, .8, "sun", (.7, .36), .5)]),
    S("dusk_wood", HC("dusk_wood", [HZ(700)]), "Wow, Puff! Down you dropped, and then up you flew!", who="hazel", part=1, tag="Hazel: down and up",
      actors=[HZ(700)], props=[TREE()], pcam=HV("dusk_wood", [HZ(700)]), cam2=HC("dusk_wood", [HZ(700)], 900), pcam2=HV("dusk_wood", [HZ(700)], 1080),
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", "w:Down", "hazel", 6), ("lookat", "w:up", "hazel", -14), ("face", "w:up", "hazel", "happy"), ("hop", "w:flew!", "hazel")],
      words=[("w:flew!", "UP, UP!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("dusk_wood", FC("dusk_wood", [PF(760, 560)], 760, -80, 40), "I'm so hungry! I want a moth for supper. The best moths are at the moon pond, past the tall trees.", who="puff", part=1, tag="Puff: a moth for supper (the goal)",
      actors=[PF(760, 560)], props=[TREE()], pcam=FV("dusk_wood", [PF(760, 560)], 1100, -20, 60), cam2=FC("dusk_wood", [PF(760, 560)], 680, -80, 40), pcam2=FV("dusk_wood", [PF(760, 560)], 1040, -20, 60),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 81), ("hop", "w:hungry!", "puff"), ("hop", "w:moth", "puff"), ("to", "w:pond,", "#{p}puff_w", {"x": "+=40", "duration": 1.2, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "")],
      words=[("w:moth", "A MOTH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("dusk_wood", BC("dusk_wood", DUSKA, 760), "The moon pond? Hazel and I will come with you! Let's all go together.", part=1, tag="Milo: we'll come too",
      pcam=BV("dusk_wood", DUSKA), cam2=BC("dusk_wood", DUSKA, 680), pcam2=BV("dusk_wood", DUSKA, 820), hide=["puff", "hazel"], props=[TREE()],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:moon", 5), ("hop", "w:you!", "milo"), MFLAP("w:together.", 7)],
      words=[("w:together.", "TOGETHER!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("darkwood", WIDE, "So the three friends head into the wood. But under the tall trees, it gets darker, and darker.", part=1, trans="iris", tag="into the dark wood",
      actors=[HZ(200), PF(320, 520), MI(60, 480)], pcam=(820, 640, 1800), cam2=(900, 560, 1720), pcam2=(820, 640, 1820),
      fx=[TROT(0.2, 360, 4.6), ("fly", 0.2, "puff", 900, 560, 4.6), FLAP(0.2, 41), ("fly", 0.2, "milo", 700, 500, 4.8), MFLAP(0.2, 15), ("face", 0.02, "hazel", "happy")],
      words=[("w:darker,", "DARKER...", .75, .62, .8, "pill", (.65, .47), .7)]),
    S("darkwood", BC("darkwood", DARK, 760), "Oh! It's so dark in here, I can't see the path at all. Which way do we go?", part=1, tag="Milo: I can't see the path",
      pcam=BV("darkwood", DARK), cam2=BC("darkwood", DARK, 680), pcam2=BV("darkwood", DARK, 820), hide=["puff", "hazel"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:dark", 5), ("hop", "w:path", "milo"), ("face", "w:Which", "milo", "happy")],
      words=[("w:way", "WHICH WAY?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("darkwood", FC("darkwood", DARK), "Don't worry, Milo. I don't need much light. I have a special bat trick. Listen!", who="puff", part=1, tag="Puff: I have a bat trick",
      pcam=FV("darkwood", DARK), cam2=FC("darkwood", DARK, 640), pcam2=FV("darkwood", DARK, 980), hide=["milo", "hazel"],
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 61), ("hop", "w:worry,", "puff"), ("hop", "w:trick.", "puff"), ("face", "w:Listen!", "puff", "wow")],
      words=[("w:trick.", "A BAT TRICK!", .3, .3, .75, "sun", (.5, .32), .75)]),
    # ---------------------------------------------------------------- PART 2: the dark wood: a call, an echo, around the tree, too high to hear, not blind, out to the pond
    S("darkwood", (1240, 560, 1200), "Puff opens her mouth, and sends out a call. The sound flies into the dark, and bumps into a big tree.", part=2, tag="Puff calls: the sound hits the tree",
      actors=[PF(1060, 560)], props=[RING(1120, 480, .6)], pcam=(1200, 600, 1300), cam2=(1240, 560, 1080), pcam2=(1200, 600, 1240),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 71), ("to", "w:mouth,", "#{p}puff-jaw", {"opacity": 1, "duration": .1}, "")] + CALL("w:call.", "rg", 3)
         + [("to", "w:tree.", "#{p}rg_w", {"x": "+=200", "duration": .8, "ease": "sine.out"}, "the sound reaches the tree")],
      words=[("w:call.", "A CALL!", .3, .3, .8, "sun", (.4, .32), .8), ("w:tree.", "BUMP!", .78, .3, .8, "pill", (.7, .45), .7)]),
    S("paper", **BOARD, say="A bat sends out calls, from its mouth, or its nose. The sound bounces off things, and comes back, like an echo. And the bat listens.", part=2, tag="fact: call and echo",
      props=[ECHO_B()],
      fx=[("fromto", 0.02, "#{p}eb-out,#{p}eb-back", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("to", "w:calls,", "#{p}eb-out", {"opacity": 1, "duration": .1}, "the call goes out"),
          ("fromto", "w:calls,", "#{p}eb-outa,#{p}eb-outb,#{p}eb-outc", {"opacity": 0}, {"opacity": 1, "duration": .25, "stagger": .25}, ""),
          ("to", "w:bounces", "#{p}eb-back", {"opacity": 1, "duration": .1}, "the echo comes back"),
          ("fromto", "w:bounces", "#{p}eb-backa,#{p}eb-backb,#{p}eb-backc", {"opacity": 0}, {"opacity": 1, "duration": .25, "stagger": .25}, ""),
          ("to", "w:listens.", "#{p}eb-bat", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": 3}, "the bat listens")],
      words=[("w:calls,", "CALL", .3, .24, .6, "sun", (.3, .3), .5), ("w:echo.", "ECHO", .72, .24, .6, "pill", (.7, .3), .5)]),
    S("darkwood", BC("darkwood", DARK, 760), "An echo? Like when I sing hello near a big rock, and the hello comes back to me?", part=2, tag="Milo: like an echo by a rock",
      pcam=BV("darkwood", DARK), cam2=BC("darkwood", DARK, 680), pcam2=BV("darkwood", DARK, 820), hide=["puff", "hazel"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:hello", 5), ("face", "w:rock,", "milo", "happy"), ("hop", "w:me?", "milo")],
      words=[("w:hello", "HELLO!", .3, .3, .8, "sun", (.4, .32), .8), ("w:comes", "...HELLO!", .7, .62, .6, "pill", (.6, .74), .6)]),
    S("darkwood", FC("darkwood", DARK, 760, -60, 40), "Yes, just like that! But I listen very closely, and my echo tells me what is out there.", who="puff", part=2, tag="Puff: just like that",
      pcam=FV("darkwood", DARK, 1100, 0, 60), cam2=FC("darkwood", DARK, 680, -60, 40), pcam2=FV("darkwood", DARK, 1040, 0, 60), hide=["milo", "hazel"],
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 81), ("hop", "w:Yes,", "puff"), ("nod", "w:closely,", "puff"), ("face", "w:out", "puff", "wow")],
      words=[("w:listen", "LISTEN!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("darkwood", FC("darkwood", DARK, 760, -60, 40), "There's my echo, back in my ears! It tells me there's a big tree, right in front of me. So I fly around it.", who="puff", part=2, tag="Puff: my echo says tree",
      actors=[PF(1060, 560)], props=[ECHO(1090, 470, .55)], pcam=FV("darkwood", DARK, 1100, 0, 60), cam2=FC("darkwood", DARK, 680, -60, 40), pcam2=FV("darkwood", DARK, 1040, 0, 60),
      fx=[("face", 0.02, "puff", "wow"), FLAP(0.02, 81)] + BACK(0.3, "ec", 2) + [("face", "w:tells", "puff", "happy"), ("hop", "w:tree,", "puff")],
      words=[("w:echo,", "MY ECHO!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("darkwood", WIDE, "Puff swoops around the big trunk, and never bumps it. Hazel follows her voice, step by step.", part=2, tag="around the tree",
      actors=[HZ(560), PF(1180, 520), MI(820, 520)], pcam=(1100, 640, 1800), cam2=(1040, 580, 1720), pcam2=(1100, 640, 1820),
      fx=[FLAP(0.02, 61), ("fly", 0.3, "puff", 1400, 440, 1.6), ("fly", 1.9, "puff", 1500, 580, 1.6), ("face", 0.02, "hazel", "happy"), TROT("w:follows", 260, 2.4),
          ("fly", "w:follows", "milo", 1100, 480, 2.4), MFLAP("w:follows", 11)],
      words=[("w:never", "NO BUMPS!", .3, .3, .8, "sun", (.62, .55), .7)]),
    S("darkwood", HC("darkwood", [HZ(820)]), "I can't see much in here, but I can follow your voice, Puff. Sniff, sniff, here I come!", who="hazel", part=2, tag="Hazel: I follow your voice",
      actors=[HZ(820)], pcam=HV("darkwood", [HZ(820)]), cam2=HC("darkwood", [HZ(820)], 900), pcam2=HV("darkwood", [HZ(820)], 1080),
      fx=[("face", 0.02, "hazel", "happy"), ("nod", "w:voice,", "hazel"), ("hop", "w:Sniff,", "hazel"), TROT("w:here", 60, .9)],
      words=[("w:Sniff,", "SNIFF, SNIFF!", .72, .22, .75, "sun", (.5, .32), .75)]),
    S("darkwood", BC("darkwood", [MI(1100, 480)], 760), "Puff, that's amazing! But I didn't hear your call at all.", part=2, tag="Milo: I didn't hear it",
      actors=[MI(1100, 480)], pcam=BV("darkwood", [MI(1100, 480)]), cam2=BC("darkwood", [MI(1100, 480)], 680), pcam2=BV("darkwood", [MI(1100, 480)], 820),
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:amazing!", 7), ("face", "w:But", "milo", "happy"), ("hop", "w:all.", "milo")],
      words=[("w:hear", "NOT A PEEP!", .3, .3, .75, "sun", (.5, .32), .75)]),
    S("darkwood", FC("darkwood", [PF(1500, 560)], 760, -80, 40), "That's because my calls are very, very high. Most bat calls are too high for people to hear.", who="puff", part=2, tag="Puff: too high to hear",
      actors=[PF(1500, 560)], props=[RING(1560, 470, .5)], pcam=FV("darkwood", [PF(1500, 560)], 1100, -20, 60), cam2=FC("darkwood", [PF(1500, 560)], 680, -80, 40), pcam2=FV("darkwood", [PF(1500, 560)], 1040, -20, 60),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 71), ("hop", "w:high.", "puff")] + CALL("w:Most", "rg", 2),
      words=[("w:high.", "SO HIGH!", .3, .3, .8, "sun", (.5, .32), .8), ("w:hear.", "TOO HIGH TO HEAR", .3, .7, .6, "pill", (.5, .7), .6)]),
    S("darkwood", HC("darkwood", [HZ(820)]), "So you can hear the trees in the dark! But Puff, can you see, too?", who="hazel", part=2, tag="Hazel: can you see?",
      actors=[HZ(820)], pcam=HV("darkwood", [HZ(820)]), cam2=HC("darkwood", [HZ(820)], 900), pcam2=HV("darkwood", [HZ(820)], 1080),
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", 0.02, "hazel", -10), ("face", "w:But", "hazel", "happy"), ("nod", "w:see,", "hazel")],
      words=[("w:see,", "SEE?", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("darkwood", FC("darkwood", [PF(1500, 560)], 760, -80, 40), "Yes! Bats are not blind. We can see, too. But in the deep dark, echoes help me find the way.", who="puff", part=2, tag="Puff: bats are not blind",
      actors=[PF(1500, 560)], pcam=FV("darkwood", [PF(1500, 560)], 1100, -20, 60), cam2=FC("darkwood", [PF(1500, 560)], 680, -80, 40), pcam2=FV("darkwood", [PF(1500, 560)], 1040, -20, 60),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 81), ("hop", "w:Yes!", "puff"), ("to", "w:see,", "#{p}puff-eyeL,#{p}puff-eyeR", {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .2, "yoyo": True, "repeat": 1}, "her eyes shine"), ("hop", "w:way.", "puff")],
      words=[("w:blind.", "NOT BLIND!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("glidewood", WIDE, "Call, and listen. Call, and listen. Puff zips between the trees, and leads her friends along.", part=2, trans="iris", tag="between the trees",
      actors=[HZ(300, GW), PF(620, 640), MI(160, 680)], props=[RING(680, 560, .45)], pcam=(1000, 640, 1800), cam2=(960, 560, 1720), pcam2=(1000, 640, 1820),
      fx=[FLAP(0.02, 81), ("fly", 0.2, "puff", 1300, 640, 5.6), ("fly", 0.2, "milo", 820, 680, 5.6), MFLAP(0.2, 19), TROT(0.2, 420, 5.2), ("face", 0.02, "hazel", "happy"), ("hop", "w:zips", "hazel"), ("hop", "w:friends", "hazel")]
         + CALL(0.3, "rg", 2) + [("to", 0.3, "#{p}rg_w", {"x": "+=680", "y": "-=40", "duration": 5.6, "ease": "sine.inOut"}, "")],
      words=[("w:Call,", "CALL...", .3, .2, .7, "sun", (.35, .3), .7), ("w:listen.", "...LISTEN!", .62, .2, .7, "pill", (.62, .37), .7)]),
    S("glidewood", BC("glidewood", GLIDE, 760), "Look, the trees are opening up! I can see the moon again.", part=2, tag="Milo: the moon again",
      pcam=BV("glidewood", GLIDE), cam2=BC("glidewood", GLIDE, 680), pcam2=BV("glidewood", GLIDE, 820), hide=["puff", "hazel"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:Look,", 7), ("hop", "w:moon", "milo")],
      words=[("w:moon", "THE MOON!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("glidewood", FC("glidewood", GLIDE, 760, -60, 40), "And there's the moon pond, shining! Now, where is my supper hiding?", who="puff", part=2, tag="Puff: where is my supper?",
      pcam=FV("glidewood", GLIDE), cam2=FC("glidewood", GLIDE, 680, -60, 40), pcam2=FV("glidewood", GLIDE, 1040), hide=["milo", "hazel"],
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 61), ("hop", "w:pond,", "puff"), ("face", "w:where", "puff", "wow")],
      words=[("w:supper", "SUPPER?", .3, .3, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: the moon pond: the moth, quick calls, snap, a thousand insects, dawn, home upside down
    S("moonpond", WIDE, "At the moon pond, the water shines. A little moth flutters in the moonlight, over the water.", part=3, trans="iris", tag="the moon pond: a moth",
      actors=[HZ(420, GP), PF(700, 480), MI(520, 560)], props=[MOTH(1500, 560, .9)], pcam=(1100, 640, 1800), cam2=(1040, 560, 1720), pcam2=(1100, 640, 1820),
      fx=[FLAP(0.02, 61), ("fly", 0.2, "puff", 1000, 520, 2.4), TROT(0.2, 120, 1.6), ("face", 0.02, "hazel", "happy"), FLUTTER(0.02, 61),
          ("to", 0.02, "#{p}mo_w", {"x": "+=120", "y": "-=50", "duration": 3.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the moth flutters about")],
      words=[("w:moth", "A MOTH!", .7, .3, .8, "sun", (.62, .6), .8)]),
    S("moonpond", FC("moonpond", POND, 760, -80, 40), "Shh. I'll call, and listen for an echo from that moth.", who="puff", part=3, tag="Puff: I'll listen for the moth",
      pcam=FV("moonpond", POND), cam2=FC("moonpond", POND, 680, -80, 40), pcam2=FV("moonpond", POND, 1040), hide=["milo", "hazel"],
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 51), ("nod", "w:Shh.", "puff"), ("face", "w:moth.", "puff", "wow")],
      words=[("w:Shh.", "SHH!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("paper_pink", **BOARD, say="The echo tells a bat where something is, how big it is, and what shape it is. That's how many bats find insects, like moths.", part=3, tag="fact: the echo finds the moth",
      props=[MOTH_B()],
      fx=[("fromto", 0.02, "#{p}mb-back", {"opacity": 0}, {"opacity": 0, "duration": .1}, ""),
          ("fromto", 0.2, "#{p}mb-outa,#{p}mb-outb,#{p}mb-outc,#{p}mb-outd,#{p}mb-oute", {"opacity": .2}, {"opacity": 1, "duration": .2, "stagger": {"each": .2, "repeat": 5, "yoyo": True}}, "the calls go out"),
          ("to", "w:where", "#{p}mb-back", {"opacity": 1, "duration": .3}, "the echo comes back"),
          ("to", 0.2, "#{p}mb-mothm-wl,#{p}mb-mothm-wr", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .1, "yoyo": True, "repeat": 61}, "the moth flutters"),
          ("to", "w:moths.", "#{p}mb-bat", {"y": "-=14", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:big", "HOW BIG?", .3, .24, .55, "sun", (.3, .3), .45), ("w:shape", "WHAT SHAPE?", .72, .24, .55, "pill", (.7, .3), .45)]),
    S("moonpond", (1300, 520, 1200), "As Puff gets close, her calls come faster. Quick, quick, quick! She finds just the right spot.", part=3, tag="quick calls, closer",
      actors=[PF(1000, 600)], props=[MOTH(1560, 500, .9), RING(1050, 510, .45)], pcam=(1300, 560, 1300), cam2=(1340, 520, 1040), pcam2=(1300, 560, 1240),
      fx=[FLAP(0.02, 81), FLUTTER(0.02, 61), ("to", 0.2, "#{p}puff_w", {"x": "+=380", "y": "-=60", "duration": 5.0, "ease": "sine.inOut"}, "Puff flies closer"),
          ("to", 0.2, "#{p}rg_w", {"x": "+=380", "y": "-=60", "duration": 5.0, "ease": "sine.inOut"}, "")] + CALL(0.3, "rg", 2)
         + [("fromto", "w:Quick,", "#{p}rg-a,#{p}rg-b,#{p}rg-c", {"opacity": 0}, {"opacity": 1, "duration": .1, "stagger": {"each": .1, "repeat": 9, "yoyo": True}}, "the calls come quick")],
      words=[("w:Quick,", "QUICK, QUICK!", .3, .3, .75, "sun", (.45, .32), .7)]),
    S("moonpond", (1360, 520, 1000), "And, snap! Puff catches her moth, right out of the air. Supper!", part=3, tag="snap: supper",
      actors=[PF(1300, 600)], props=[MOTH(1440, 470, .9)], pcam=(1360, 560, 1150), cam2=(1360, 520, 900), pcam2=(1360, 560, 1100),
      fx=[FLAP(0.02, 61), FLUTTER(0.02, 21), ("face", 0.02, "puff", "happy"), ("to", "w:snap!", "#{p}puff_w", {"x": "+=80", "y": "-=30", "duration": .3, "ease": "power2.out"}, "Puff darts"),
          ("to", "w:snap!", "#{p}mo_w", {"opacity": 0, "delay": .25, "duration": .05}, "the moth is caught"), ("hop", "w:Supper!", "puff")],
      words=[("w:snap!", "SNAP!", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("moonpond", BC("moonpond", POND, 760), "Wow, Puff! You found one tiny moth, in the dark!", part=3, tag="Milo: you found it",
      pcam=BV("moonpond", POND), cam2=BC("moonpond", POND, 680), pcam2=BV("moonpond", POND, 820), hide=["puff", "hazel"],
      fx=[("face", 0.02, "milo", "wow"), MFLAP("w:Puff!", 7), ("face", "w:found", "milo", "happy"), ("hop", "w:dark!", "milo")],
      words=[("w:tiny", "ONE TINY MOTH", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("moonpond", FC("moonpond", [PF(1380, 560)], 760, -80, 40), "Mmm, yummy! And there are lots more. A bat can eat over a thousand tiny insects in one night!", who="puff", part=3, tag="Puff: a thousand insects",
      actors=[PF(1380, 560)], pcam=FV("moonpond", [PF(1380, 560)], 1100, -20, 60), cam2=FC("moonpond", [PF(1380, 560)], 680, -80, 40), pcam2=FV("moonpond", [PF(1380, 560)], 1040, -20, 60),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 81), ("hop", "w:yummy!", "puff"), ("hop", "w:thousand", "puff")],
      words=[("w:thousand", "OVER 1,000!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("moonpond", HC("moonpond", POND), "Over a thousand! That's a lot of supper, Puff. Your echo trick really works!", who="hazel", part=3, tag="Hazel: the trick works",
      pcam=HV("moonpond", POND), cam2=HC("moonpond", POND, 900), pcam2=HV("moonpond", POND, 1080), hide=["milo", "puff"],
      fx=[("face", 0.02, "hazel", "wow"), ("hop", "w:thousand!", "hazel"), ("face", "w:That's", "hazel", "happy"), ("nod", "w:works!", "hazel")],
      words=[("w:works!", "IT WORKS!", .72, .22, .8, "sun", (.5, .32), .8)]),
    S("moonpond", BC("moonpond", POND, 760), "So that's how a bat finds its way in the dark: it calls, then listens for the echo.", part=3, tag="Milo: call, then listen",
      pcam=BV("moonpond", POND), cam2=BC("moonpond", POND, 680), pcam2=BV("moonpond", POND, 820), hide=["puff", "hazel"],
      fx=[("face", 0.02, "milo", "happy"), MFLAP("w:way", 5), ("hop", "w:calls,", "milo"), ("hop", "w:echo.", "milo")],
      words=[("w:calls,", "CALL", .25, .33, .7, "sun", (.3, .32), .7), ("w:echo.", "ECHO!", .25, .62, .8, "pill", (.7, .42), .6)]),
    S("moonpond", FC("moonpond", [PF(1380, 560)], 760, -80, 40), "I'll catch a few more, and then fly home, before the sun comes up.", who="puff", part=3, tag="Puff: home before the sun",
      actors=[PF(1380, 560)], pcam=FV("moonpond", [PF(1380, 560)], 1100, -20, 60), cam2=FC("moonpond", [PF(1380, 560)], 680, -80, 40), pcam2=FV("moonpond", [PF(1380, 560)], 1040, -20, 60),
      fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 81), ("nod", "w:more,", "puff"), ("hop", "w:home,", "puff")],
      words=[("w:home,", "HOME!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("dawn_wood", WIDE, "All night long, Puff flies, and calls, and listens. Then the sky turns pink, and the sun peeps up.", part=3, trans="iris", tag="dawn",
      actors=[HZ(800), PF(300, 420), MI(600, 520)], props=[TREE()], pcam=(860, 640, 1800), cam2=(940, 560, 1760), pcam2=(860, 640, 1820),
      fx=[FLAP(0.02, 81), ("fly", 0.2, "puff", 980, 470, 5.0), ("fly", 0.2, "milo", 560, 640, 5.0), MFLAP(0.2, 15), TROT(0.2, -180, 3.0), ("face", 0.02, "hazel", "sleepy")],
      words=[("w:pink,", "MORNING!", .3, .3, .8, "sun", (.45, .32), .8)]),
    S("dawn_wood", (1160, 480, 1000), "Puff flies home to her branch, holds on with her feet, and hangs upside down, cozy and full.", part=3, tag="Puff home upside down",
      actors=[("puffb", "bat", 900, 520, .42), PH()], props=[TREE()], pcam=(1160, 520, 1150), cam2=(1180, 470, 880), pcam2=(1160, 520, 1080),
      fx=[HIDE0("puff"), FLAP(0.02, 31, "puffb"), ("fly", 0.2, "puffb", BX, BY + 210, 2.4), *SWAP("w:holds", "puffb", "puff", "Puff grabs the branch"), SWAY("w:hangs", "puff", 5)],
      words=[("w:upside", "COZY!", .3, .3, .8, "sun", (.4, .32), .8)]),
    S("dawn_wood", FC("dawn_wood", DAWN, 760, -100, -20), "Good morning, Hazel! Good morning, Milo! Now it's my bedtime. Sleep tight!", who="puff", part=3, tag="Puff: my bedtime",
      actors=[PH()], props=[TREE()], pcam=FV("dawn_wood", DAWN, 1100, -30, 40), cam2=FC("dawn_wood", DAWN, 680, -100, -20), pcam2=FV("dawn_wood", DAWN, 1040, -30, 40),
      fx=[("face", 0.02, "puff", "happy"), SWAY(0.2, "puff", 5), ("face", "w:bedtime.", "puff", "sleepy")],
      words=[("w:bedtime.", "BEDTIME!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("dawn_wood", (900, 520, 1700), "Hazel curls up in her leafy nest, and Puff shuts her eyes, upside down, just like last night.", part=3, tag="asleep again (callback)",
      actors=[HZ(560), PH(k="bat_sleep")], props=[TREE(), ZZZ(1330, 470, .45)], pcam=(900, 600, 1700), cam2=(880, 520, 1600), pcam2=(900, 600, 1640),
      fx=[TROT(0.2, -200, 2.4), ("face", 0.02, "hazel", "sleepy"), ("asleep", "w:nest,", "hazel"), SWAY(0.2, "puff", 7),
          ("to", "w:Puff", "#{p}zz", {"y": "-=24", "opacity": .5, "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "zzz")],
      words=[("w:eyes,", "SLEEP TIGHT!", .3, .3, .75, "sun", (.45, .32), .75)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about Puff's night in the wood?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:wood?", "milo", 2)])]
QB = {"night": ("paper_blue", lambda: NIGHT_B(690, .58), [("to", 0.3, "#{p}nb-fbat-wl,#{p}nb-fbat-wr", {"scaleY": .55, "transformOrigin": "50% 50%", "duration": .12, "yoyo": True, "repeat": 31, "ease": "sine.inOut"}, "the night bat flaps")]),
      "echo": ("paper", lambda: ECHO_B(690, .58), [("fromto", 0.3, "#{p}eb-outa,#{p}eb-outb,#{p}eb-outc", {"opacity": .2}, {"opacity": 1, "duration": .25, "stagger": {"each": .25, "repeat": 5, "yoyo": True}}, "the call goes out")]),
      "moth": ("paper_pink", lambda: MOTH_B(690, .58), [("to", 0.3, "#{p}mb-mothm-wl,#{p}mb-mothm-wr", {"scaleY": .3, "transformOrigin": "50% 100%", "duration": .1, "yoyo": True, "repeat": 41}, "the moth flutters")])}
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; kind, line, word = b["rev"]
    place, board, bfx = QB[kind]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    QUIZ.append(S(place, (960, 560, 1500), question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=(960, 560, 1900), props=[board()],
                  fx=bfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, (960, 560, 1600), line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=(960, 560, 1900), cam2=(960, 560, 1680), pcam2=(960, 560, 1980),
                  props=[board()], fx=bfx, words=[(f"w:{line.split()[0]}", word, .5, .2, .9, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("dawn_wood", (1000, 540, 1700), "Thank you, Puff and Hazel, for a wonderful night in the wood! Sweet dreams, little friends!", tag="goodbye Puff and Hazel",
      actors=[HZ(560), PH(k="bat_sleep"), MI(860, 520)], props=[TREE()], pcam=(1000, 600, 1800), cam2=(1000, 540, 1560),
      fx=[("face", 0.02, "hazel", "sleepy"), ("face", 0.02, "milo", "happy"), MFLAP("w:Thank", 5), SWAY(0.2, "puff", 7), ("hop", "w:dreams,", "milo")],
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
    {"id": "zc_ep55_short1", "title": "Why Do Bats Hang Upside Down?", "band": ("WHY HANG", "LIKE THAT?"), "thumb_text": "SO COZY!", "part": 1,
     "extra_first": [S("dusk_wood", (1180, 470, 800), "Why does a little bat hang upside down, all day long?", part=1, q=True, tag="hook: why hang?",
                       actors=[PH(k="bat_sleep")], props=[TREE(), ZZZ(1330, 470, .45)], pcam=(1200, 520, 1000), cam2=(1180, 470, 720), pcam2=(1200, 520, 940),
                       fx=[SWAY(0.2, "puff", 7), ("to", 0.2, "#{p}zz", {"y": "-=24", "opacity": .5, "duration": 1.2, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "zzz")],
                       words=[("w:down,", "?", .3, .3, 1.4, "sun", (.3, .6), 1.5)])]},
    {"id": "zc_ep55_short2", "title": "How Does a Bat Not Bump Into Trees?", "band": ("HOW DOES IT", "NOT BUMP?"), "thumb_text": "ZOOM!", "part": 2,
     "extra_first": [S("darkwood", (1240, 520, 1000), "How does a little bat fly in the dark, and never bump into a tree?", part=2, q=True, tag="hook: no bumps?",
                       actors=[PF(1060, 560)], props=[RING(1120, 480, .6)], pcam=(1200, 560, 1200), cam2=(1240, 520, 900), pcam2=(1200, 560, 1140),
                       fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 61)] + CALL(0.4, "rg", 3),
                       words=[("w:tree?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
    {"id": "zc_ep55_short3", "title": "How Does a Bat Find a Moth at Night?", "band": ("FIND A MOTH", "AT NIGHT?"), "thumb_text": "YUM!", "part": 3,
     "extra_first": [S("moonpond", (1300, 520, 1000), "How does a little bat find one tiny moth, in the middle of the night?", part=3, q=True, tag="hook: find a moth?",
                       actors=[PF(1100, 600)], props=[MOTH(1500, 480, .9)], pcam=(1300, 560, 1150), cam2=(1300, 520, 900), pcam2=(1300, 560, 1100),
                       fx=[("face", 0.02, "puff", "happy"), FLAP(0.02, 61), FLUTTER(0.02, 61), ("to", 0.02, "#{p}mo_w", {"x": "+=60", "y": "-=30", "duration": 2.0, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the moth flutters")],
                       words=[("w:night?", "?", .3, .3, 1.4, "sun", (.5, .32), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep55": {"place": "darkwood", "cam": (1200, 480, 760), "actors": [("bat", 1060, 600, .5, False, "")],
                "props": [(A.rings, 1140, 470, .8)],
                "words": [("ECHO!", 560, 200, 190, "sun", -5)]},
    "zc_ep55_short1": {"place": "dusk_wood", "cam": (1200, 480, 700), "actors": [("bat_sleep", BX, BY + 8, .42, False, "")], "props": [(A.branchtree, BX, BY, 1.0)],
                       "words": [("SO COZY!", 540, 1640, 150, "sun")]},
    "zc_ep55_short2": {"place": "darkwood", "cam": (1150, 470, 900), "actors": [("bat", 1020, 600, .5, False, "")], "props": [(A.rings, 1100, 470, .75)],
                       "words": [("ZOOM!", 540, 1640, 170, "sun")]},
    "zc_ep55_short3": {"place": "moonpond", "cam": (1250, 480, 900), "actors": [("bat", 1120, 620, .5, False, "")], "props": [(A61.moth, 1360, 400, 1.3)],
                       "words": [("YUM!", 540, 1640, 180, "sun")]},
}
