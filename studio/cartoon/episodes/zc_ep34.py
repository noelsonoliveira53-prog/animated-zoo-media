"""zc_ep34: "Why Do Elephants Take Mud Baths?" - Savanna week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise AND the animal
doing the title's thing (IMPROVE Dec 7): Tumble rolls in the mud hole, SPLAT: "Why do elephants take mud baths? Look! Splat! Tumble rolls in the mud!",
then the first answer signs (JUST FUN / HELPS SKIN). Milo says his name after the hook; the main intro right after the hook and again as the last
shots, both entering on a cut (IMPROVE Dec 7, za_ep35); Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("three mud
secrets"), each cut whole into one Short:
1. cool: elephants cannot sweat like you, so a wet mud bath helps them stay cool; elephant skin is wrinkly, and the wrinkles hold the wet mud and
   water, so the elephant stays cool for longer,
2. sun: elephant skin is thick, but it can still get a sunburn; a coat of mud is like sunscreen and keeps the hot sun off; elephants take dust
   baths too: they throw sand on their backs and heads,
3. bugs: elephant skin is so sensitive it can feel a fly land on it; mud keeps the biting bugs away; and mud baths are fun to share.
Quiz, recap, goodbye to Tumble (no "Bye-bye"), the like-and-subscribe line, the intro. No iris wipe anywhere in the lesson's own shots.
za_ep02 (live adventure "Tumble and the Big Muddy Puddle") told the story of Tumble choosing the mud on a hot day (Mama: mud keeps cool, keeps the
sun off); this lesson teaches the three reasons with questions, the wrinkles, the dust bath and the bugs. zc_ep02, zc_ep03, zc_ep07, zc_ep25 (trunk,
ears, baby, talking) are not repeated.

FACTS, read at the source on Dec 7 2026, about 1:35-1:45 PM ET (pages read by the session's page reader, which quoted these verbatim; each quote
under 125 characters, some are fragments of longer sentences):
 [SDZ] San Diego Zoo Wildlife Alliance, Animals and Plants, "Elephant" (animals.sandiegozoo.org/animals/elephant, stored copy):
   "Elephants often spray themselves with water or roll in the mud or dust for protection from the sun and biting insects."
   "It's also wrinkly, which keeps an elephant cool by trapping moisture that takes longer to evaporate."
   "And even though it's thick, an elephant's skin is also very sensitive to touch and sunburn."
   "An elephant's skin is so sensitive that it can feel a fly landing on it."
 [TAR] Taronga Zoo, "Mud glorious mud" (Jul 12 2018): "Elephants don't have sweat glands in their skin, so a mud wallow helps them regulate body
   temperature"   "Wallowing in mud also protects their sensitive skin against sunburn and insect bites."   "Mud wallowing is a fun way for the
   elephants to socialise and strengthen their relationships"   "First in were the three calves, charging shoulder to shoulder through the mud"
 [WWF] WWF UK, elephant page: "Elephants protect themselves from sunburn by taking regular dust baths and mud baths to cover up!"
 [UNIGE] University of Geneva, "How the African elephant cracked its skin to cool off" (Oct 2 2018; the same release on ScienceDaily):
   "By retaining water and mud, these micrometer-wide channels greatly help elephants in regulating their body temperature"
   "By covering themselves with mud, African elephants also avoid the attacks of relentless parasites"
   "African elephants lack the sweat and sebum glands"   "African elephants are well-known to love bathing, spraying, and mud-wallowing."
 [KEYT] KEYT, "Elephants Use Mud to Keep Cool at the Zoo" (Santa Barbara Zoo, Sep 16 2014): "Mud is both a sunscreen and it keeps the bugs away."
 [NG] National Geographic, Photo of the Day, Tsavo East (Aug 12 2022): "Mud provides sun protection, and also rids their skin of pesky ticks and bugs."
 [SM] Smithsonian, "Ask an Expert: Do animals get sunburned?" (National Zoo curator): "Elephants will throw sand on their backs and on their head."
   "They do that to keep them from getting sunburned and to keep bugs off,"
 Said as: elephants cannot sweat like you [TAR, UNIGE], so the wet mud helps them stay cool [TAR, KEYT]; elephant skin is wrinkly, lots of deep
 wrinkles and tiny cracks [SDZ, UNIGE]; the wrinkles hold the wet mud and water, so the elephant stays cool for longer [SDZ, UNIGE]; elephant skin is
 thick, but it can get a sunburn [SDZ]; a coat of mud is like sunscreen [KEYT, TAR, WWF] and keeps the hot sun off their skin [NG, SDZ]; elephants
 take dust baths too [WWF], they throw sand on their backs and heads [SM]; elephant skin is so sensitive it can feel a fly land on it [SDZ]; mud
 keeps the biting bugs away [SDZ, TAR, KEYT, NG]; mud baths are fun to share [TAR].
 Read but NOT said: spraying with water, ear flapping, skin thickness numbers, micrometre channels, parasites and ticks by name, sebum, that the
 trunk throws the sand (no page says the trunk: the picture shows sand puffs over his back and head, nobody says how).
 Kid safety: nobody is hot and sad, burned, bitten or scared; the bugs have no faces and fly away; Tumble is happy in the mud; no child is told to
 get muddy or go in the sun. Copy-me moves: scrunch your nose (wrinkles), wiggle and roll, pat on pretend sunscreen, toss pretend sand, shoo the
 bugs, stamp in pretend mud. Tumble is a boy (za_ep02, zc_ep07, zc_ep25).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_za_ep18 as A18     # sandwich
import art_za_ep20 as A20     # cookie
import art_za_ep33 as A33     # sandpuff
import art_zc_ep33 as A33L    # jamjar
import art_zc_ep34 as A       # skin, smooth, sunscreen, mudbowl, bugs, fly, shield
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep34", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Elephants Take Mud Baths?", "thumb_text": "SPLAT!", "series": "Animal Facts with Milo",
      "description": ("Why do elephants take mud baths? Find Tumble the baby elephant's three mud secrets with Milo the bluebird! A gentle savanna animal "
                      "lesson for ages 2-6 with questions to answer, mud splats and bugs to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that elephants cannot sweat like we do, so a wet mud bath helps them stay cool, and their wrinkly skin holds the wet "
                      "mud and water for longer; that elephant skin is thick but can still get a sunburn, so a coat of mud works like sunscreen, and "
                      "elephants take dust baths too; and that elephant skin is so sensitive it can feel a fly land on it, so mud helps keep the "
                      "biting bugs away.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Elephant); Taronga Zoo (Mud glorious mud); WWF UK (elephants); "
                      "University of Geneva (How the African elephant cracked its skin to cool off); Santa Barbara Zoo via KEYT (Elephants use mud to "
                      "keep cool); National Geographic (elephants in mud, Tsavo East); Smithsonian (Do animals get sunburned?)."),
      "tags": ["why do elephants take mud baths", "elephant mud bath", "elephants for kids", "baby elephant", "elephant facts for kids",
               "savanna animals for kids", "why do elephants roll in mud", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y, s=.6, f=False, k="tumble": ("tumble", k, x, y, s, f)
MA = lambda x, y, s=.88, f=True, k="elephant": ("mama", k, x, y, s, f)
STAGES = {
    "mudhole": [TU(620, 1000, k="tumble_mud"), MA(1560, 1000, k="elephant_mud")],
    "savanna": [TU(560, 936), MA(1560, 930, .9)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)
QU = lambda c, dy=-40: (c[0], c[1] + dy, round(c[2] * 1.1))  # a question view: a little wider and higher, room for the two signs on top


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def NOMUD(who="tumble"): return ("to", 0, "#{p}" + who + " .mud", {"opacity": 0, "duration": .01}, "")
def MUDON(at, who="tumble", d=.5): return ("to", at, "#{p}" + who + " .mud", {"opacity": 1, "duration": d}, f"mud covers {who}")
def ROCK(at, who="tumble", n=3, a=7):      # rolling in the mud: the whole elephant rocks side to side from his feet
    return ("to", at, f"#{{p}}{who}", {"rotation": a, "transformOrigin": "50% 100%", "duration": .28, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} rolls in the mud")
def BOB(at, who="tumble", n=2):
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": 4, "svgOrigin": "200 -420", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who}'s head bobs")
def LOOKUP(at, who="tumble", d=1.4):
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": -10, "svgOrigin": "200 -420", "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": d, "ease": "sine.inOut"}, f"{who} looks up")
def FLAP(at, who="tumble", n=3):
    return ("to", at, f"#{{p}}{who}-ear", {"rotation": -22, "svgOrigin": "250 -590", "duration": .17, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} flaps an ear")
def TOOT(at, who="tumble"): return ("to", at, f"#{{p}}{who}-trunk", {"rotation": -100, "svgOrigin": "392 -430", "duration": .3, "yoyo": True, "repeat": 1, "ease": "power2.out"}, f"{who} lifts his trunk")
def STEP(at, dx, d=.8, who="tumble"): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, f"{who} steps along")
def BOUNCE(at, d=.8, who="tumble"): return ("to", at, f"#{{p}}{who}", {"y": "-=16", "duration": .14, "yoyo": True, "repeat": int(d / .14) | 1, "ease": "sine.inOut"}, "")
def BUZZ(at, sel, d=6.0): return ("to", at, sel, {"x": "+=70", "y": "-=30", "duration": .5, "yoyo": True, "repeat": int(d / .5) | 1, "ease": "sine.inOut"}, "the bugs buzz about")
def WINGS(at, sel, d=6.0): return ("to", at, sel, {"scaleY": .4, "transformOrigin": "50% 100%", "duration": .06, "yoyo": True, "repeat": int(d / .06) | 1}, "")
def FLYOFF(at, sel, dx=900, dy=-260, d=1.2): return ("to", at, sel, {"x": f"+={dx}", "y": f"+={dy}", "opacity": 0, "duration": d, "ease": "power1.in"}, "a bug flies away")
def DRIFTX(at, sel, dx=80, d=8.0): return ("to", at, sel, {"x": f"+={dx}", "duration": d, "ease": "none"}, "the card drifts")
def SLIDE(sel, dx=160): return ("to", "end", sel, {"x": f"+={dx}", "opacity": .3, "duration": 2.4, "ease": "sine.inOut"}, "the wrong picture slides away")


# ------------------------------------------------------------------ cameras: the mud hole (Tumble at 620 in the pool, head at about 812, 742; Mama at 1440)
MHW = (1110, 700, 1760); MHWP = WV("mudhole", ["tumble", "mama"], floor=.7, top=.46, pad=.06)
MT = C("mudhole", "tumble", "all", 1000, 30, -90); MTP = V("mudhole", "tumble", "all", 1400, -30, -10)          # Tumble whole in the pool
MTC = C("mudhole", "tumble", "head", 760, -60, -60); MTCP = V("mudhole", "tumble", "head", 1300, -150, 70)       # Tumble's head and back
MTQ = QU(MT, -60); MTQP = (MTP[0], MTP[1] - 120, round(MTP[2] * 1.15))
MMQ = QU(MHW, -40); MMQP = W(MHWP, 1.1)
# ------------------------------------------------------------------ cameras: the savanna (Tumble at 560, head at about 752, 678; Mama at 1560)
SV = (1080, 600, 1760); SVP = WV("savanna", ["tumble", "mama"], floor=.7, top=.46, pad=.05)
ST = C("savanna", "tumble", "all", 1000, 60, -100); STP = V("savanna", "tumble", "all", 1400, -20, -20)
STQ = QU(ST, -60); STQP = (STP[0], STP[1] - 120, round(STP[2] * 1.15))
STC = C("savanna", "tumble", "head", 800, -80, -70); STCP = V("savanna", "tumble", "head", 1300, -160, 70)
# ------------------------------------------------------------------ boards (paper)
BRD = (960, 600, 1800); BRDP = (960, 760, 1900)
BRDQ = (960, 560, 1900); BRDQP = (960, 640, 2050)

MF = lambda: prop("mf", art3.mud_front, 960, 958, 1.0, p=(960, 958, 1.0))        # the mud in front of whoever stands in the pool
SUN = lambda x=1560, y=250, s=.6, nm="hs": prop(nm, art3.hot_sun, x, y, s, p=(x, y, s))
_TT = P("mudhole", "tumble", "top"); _TB = P("mudhole", "tumble", "body")
SPL = lambda nm="sp", hidden=True, s=.55: prop(nm, art3.splash, _TB[0] - 40, 980, s, hidden, p=(_TB[0] - 40, 980, s))
BUGS = lambda nm="bg", place="mudhole", dx=-150, dy=20, s=.95: prop(nm, A.bugs, P(place, "tumble", "body")[0] + dx, P(place, "tumble", "top")[1] + dy, s, p=(P(place, "tumble", "body")[0] + dx + 60, P(place, "tumble", "top")[1] + dy, s * .9))
SKIN = lambda x=960, y=620, s=1.2, nm="sk", p=(960, 900, 1.0): prop(nm, A.skin, x, y, s, p=p)
WETSKIN = lambda x, y, s, nm, p: prop(nm, lambda q: A.skin(q).replace(f'id="{q}-wet" opacity="0"', f'id="{q}-wet" opacity="1"'), x, y, s, p=p)
BOWL = lambda x=760, y=680, s=1.1, nm="mb", p=(850, 800, .8): prop(nm, A.mudbowl, x, y, s, p=p)
_STB = P("savanna", "tumble", "body"); _STH = P("savanna", "tumble", "head")
PUFF = lambda nm, x, y, s=1.6, hidden=True: prop(nm, A33.sandpuff, x, y, s, hidden, p=(x, y, s))
SPOTS = lambda: [prop(f"m{k}", art3.mud_spot, x, y, 1.6, True, p=(px, py, 1.2)) for k, (x, y, px, py) in enumerate(((800, 690, 830, 860), (950, 630, 960, 800), (1060, 740, 1060, 900)))]
SUNBOARD = lambda: [prop("hz", art3.hot_sun, 600, 350, .8, p=(700, 560, .6)), prop("ar", lambda q: art.arrow(q, 720, 470, 850, 570), 0, 0, 1, True, p=(0, 0, 1)),
                    prop("x", art.cross, 900, 590, .8, True, p=(900, 600, .8))]


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Tumble rolls in the mud, SPLAT)
    S("mudhole", MT, "Why do elephants take mud baths? Look! Splat! Tumble rolls in the mud!", q=True, tag="hook: splat!", hide=["mama"], pcam=MTP, cam2=W(MT, 1.08), pcam2=W(MTP, 1.06),
      props=[MF(), SPL()], fx=[NOMUD(), ("show", "w:Splat!", "sp", 1.2), MUDON("w:Splat!"), ROCK("w:Splat!", n=4), ("face", 0.05, "tumble", "happy"), FLAP("w:baths?", n=2), ROCK("w:rolls", n=3)],
      words=[("w:Splat!", "SPLAT!", .34, .2, 1.1, "sun", (.5, .36), 1.0)]),
    S("mudhole", MTQ, "Hmm. Is the mud just for fun, or does it help his skin?", q=True, tag="hook: fun or skin?", pause=3.2, hide=["mama"], pcam=MTQP, cam2=Q20(MTQ), pcam2=Q20(MTQP),
      props=[MF()], fx=[("signs", "w:fun,", ["JUST FUN", "HELPS SKIN"], 1, "wait:2.0"), ROCK("w:mud", n=2, a=5), BOB("wait:1.0", n=2)]),
    S("zoo", say="It helps his skin! It's Tumble the baby elephant. I'm Milo the bluebird. Let's find out why elephants take mud baths!", q=True, tag="hook: Milo",
      fx=[("hop", "w:helps", "milo"), ("hop", "w:Milo", "milo"), ("hop", "w:baths!", "milo")],
      words=[("w:helps", "SKIN!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 7: both intros enter on a cut
    S("mudhole", MHW, "Here is Tumble the baby elephant, at the mud hole with Mama. Hello, Tumble!", q=True, tag="hello Tumble", pcam=MHWP, cam2=W(MHW, 1.06), pcam2=W(MHWP, 1.05),
      props=[MF()], fx=[("face", 0.05, "tumble", "happy"), ("face", 0.05, "mama", "happy"), FLAP("w:Hello,", n=3), TOOT("w:Tumble!:2"), ("nod", "w:Mama.", "mama")],
      words=[("w:Hello,", "HELLO!", .4, .24, 1.0, "pill", (.5, .33), .9)]),
    # ---------------------------------------------------------------- PART 1: cool (no sweat, wet mud cools, wrinkles hold the mud and water)
    S("savanna", W(ST, .94), "Mud secret number one! The sun is very hot on the savanna today.", part=1, q=True, tag="secret 1", hide=["mama"], pcam=(520, STP[1] - 40, 1500), cam2=W(ST, 1.04), pcam2=(540, STP[1] - 40, 1560),
      move={"tumble": (380, 936, .6)}, props=[SUN(1250, 300, .55)], fx=[("walk", "w:secret", "tumble", 180, 1.4), FLAP("w:hot", n=3), LOOKUP("w:sun", d=1.0),
                                                               ("to", 0.1, "#{p}hs-rays", {"rotation": 45, "svgOrigin": "0 0", "duration": 6, "ease": "none"}, "the sun's rays turn")],
      words=[("w:one!", "1", .74, .2, 1.4, "sun", (.75, .3), 1.2), ("w:hot", "HOT!", .4, .2, 1.0, "sun", (.3, .34), .9)]),
    S("savanna", STQ, "Hmm. How can Tumble cool down on a hot day? A mud bath, or a warm scarf?", part=1, q=True, tag="question 1a", pause=3.2, hide=["mama"], pcam=STQP, cam2=Q20(STQ), pcam2=Q20(STQP),
      props=[SUN(1250, 330, .5, "hq")], fx=[("signs", "w:mud", ["MUD BATH", "SCARF"], 0, "wait:2.0"), FLAP("w:cool", n=3), STEP("wait:0.6", 60, 1.6),
                                         ("to", 0.1, "#{p}hq-rays", {"rotation": 60, "svgOrigin": "0 0", "duration": 9, "ease": "none"}, "the sun's rays turn")]),
    S("mudhole", MT, "A mud bath! Elephants cannot sweat like you, so the wet mud helps them stay cool.", part=1, tag="mud cools", hide=["mama"], pcam=MTP, cam2=W(MT, 1.1), pcam2=W(MTP, 1.08),
      props=[MF(), SPL("sa")], fx=[NOMUD(), ("show", "w:bath!", "sa", 1.2), MUDON("w:bath!"), ROCK("w:sweat", n=2, a=5), ("face", "w:cool.", "tumble", "happy"), BOB("w:cool.", n=2)],
      words=[("w:cool.", "COOL!", .72, .2, 1.0, "sun", (.5, .34), .9)]),
    S("mudhole", MTC, "Splish, splash! The cool, wet mud feels so nice on his skin.", part=1, tag="splish splash", hide=["mama"], pcam=MTCP, cam2=W(MTC, 1.12), pcam2=W(MTCP, 1.08),
      props=[MF(), SPL("sb", s=.45)], fx=[("show", "w:Splish,", "sb", 1.2), ROCK("w:Splish,", n=3, a=5), ("face", 0.05, "tumble", "happy"), TOOT("w:nice.")],
      words=[("w:splash!", "SPLASH!", .7, .2, 1.0, "sun", (.5, .34), .9)]),
    S("paper", BRDQ, "Hmm. Let's look very close at elephant skin. Is it smooth, or wrinkly?", part=1, q=True, tag="question 1b", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[SKIN(1260, 660, 1.2, p=(1260, 800, .75)), prop("sm", A.smooth, 640, 680, 1.2, p=(620, 800, .7))],
      fx=[PULSE("w:smooth,", "#{p}sm", 1.08), PULSE("w:wrinkly?", "#{p}sk", 1.08), ("signs", "w:smooth,", ["SMOOTH", "WRINKLY"], 1, "wait:2.0"),
          ("to", "end", "#{p}sm_w", {"x": "-=80", "duration": 2.4, "ease": "sine.inOut"}, "the smooth card slides aside"), DRIFTX(0.1, "#{p}sk_w", 60, 8.0)]),
    S("paper_blue", BRD, "Wrinkly! Elephant skin has lots of deep wrinkles and tiny cracks.", part=1, tag="board: wrinkly", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[SKIN(960, 620, 1.2, p=(960, 900, 1.0))], fx=[PULSE("w:Wrinkly!", "#{p}sk", 1.1, 2), PULSE("w:cracks.", "#{p}sk", 1.06)],
      words=[("w:Wrinkly!", "WRINKLY!", .5, .2, 1.1, "sun", (.5, .31), 1.0)]),
    S("paper_blue", BRD, "The wrinkles hold the wet mud and water, so the elephant stays cool for longer.", part=1, tag="board: wrinkles hold mud", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[SKIN(960, 620, 1.2, p=(960, 900, 1.0))], fx=[SHOW("w:hold", "#{p}sk-wet", "the wet mud fills the wrinkles"), PULSE("w:water,", "#{p}sk-wet", 1.05), PULSE("w:cool", "#{p}sk", 1.08)],
      words=[("w:cool", "COOL!", .5, .2, 1.1, "sun", (.5, .31), 1.0)]),
    S("zoo", say="Scrunch up your nose. Make lots of wrinkles! Wrinkle, wrinkle!", part=1, q=True, tag="scrunch your nose", pause=2.8,
      fx=[("hop", "w:Scrunch", "milo"), ("hop", "w:Wrinkle,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Wrinkle,", "WRINKLE!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("paper", BRD, "Let's count the mud splats on Tumble! One, two, three! Three muddy splats!", part=1, q=True, tag="count mud splats", pcam=BRDP, cam2=W(BRD, 1.04),
      actors=[("t", "tumble", 960, 980, .8)], props=SPOTS(), fx=[("show", f"w:{n}", f"m{k}") for k, n in enumerate(("One,", "two,", "three!"))] + [BOB("w:Let's", "t", 2)],
      words=[(f"w:{n}", str(k + 1), fx_, .22, 1.0, "sun", (pfx, .3), .8) for k, (n, fx_, pfx) in enumerate((("One,", .3, .25), ("two,", .5, .5), ("three!", .7, .75)))]),
    S("zoo_eve", say="Wiggle and roll, like you are in the mud. Roll, roll, roll!", part=1, q=True, tag="wiggle and roll", pause=2.8,
      fx=[("hop", "w:Wiggle", "milo"), ("hop", "w:Roll,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Roll,", "ROLL!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("mudhole", W(MTC, 1.06), "Say it with me. Mud keeps elephants cool!", part=1, q=True, tag="say it: cool", hide=["mama"], pcam=W(MTCP, 1.04), cam2=W(MTC, 1.18), pcam2=W(MTCP, 1.12),
      props=[MF()], fx=[ROCK("w:Say", n=2, a=4), BOB("w:cool!", n=2), FLAP("w:Mud", n=2)],
      words=[("w:Say", "SAY IT!", .72, .2, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", STQ, "Quick check! Can elephants sweat like you do? Yes, or no?", part=1, q=True, tag="question 1d", pause=3.2, hide=["mama"], pcam=STQP, cam2=Q20(STQ), pcam2=Q20(STQP),
      props=[SUN(1250, 330, .5, "hd")], fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0"), FLAP("w:sweat", n=3), STEP("wait:0.6", 60, 1.6),
                                         ("to", 0.1, "#{p}hd-rays", {"rotation": 60, "svgOrigin": "0 0", "duration": 9, "ease": "none"}, "the sun's rays turn")]),
    S("mudhole", MHW, "No! Elephants cannot sweat, so the wet mud keeps them cool. Great job, friends!", part=1, tag="great job 1", pcam=MHWP, cam2=W(MHW, 1.08), pcam2=W(MHWP, 1.06),
      props=[MF()], fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), ROCK("w:Great", n=2, a=5), TOOT("w:friends!"), ("nod", "w:cool.", "mama")],
      words=[("w:Great", "GREAT!", .42, .24, 1.2, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- PART 2: sun (thick but can sunburn, mud like sunscreen, dust baths)
    S("savanna", W(SV, .94), "Mud secret number two! Tumble and Mama walk in the sunshine. Look up. The sun is big and bright.", part=2, q=True, tag="secret 2", pcam=W(SVP, 1.0), cam2=W(SV, 1.03), pcam2=W(SVP, 1.06),
      move={"tumble": (420, 936, .6)}, props=[SUN(1080, 260, .6, "hb")],
      fx=[("walk", "w:secret", "tumble", 140, 1.2), LOOKUP("w:Look", d=1.2), LOOKUP("w:Look", "mama", 1.2), ("to", 0.1, "#{p}hb-rays", {"rotation": 45, "svgOrigin": "0 0", "duration": 6, "ease": "none"}, "the sun's rays turn")],
      words=[("w:two!", "2", .76, .3, 1.4, "sun", (.75, .3), 1.2), ("w:bright.", "BRIGHT!", .32, .28, 1.0, "sun", (.3, .36), .9)]),
    S("savanna", STQ, "Hmm. Elephant skin is thick. Can it still get a sunburn? Yes, or no?", part=2, q=True, tag="question 2a", pause=3.2, hide=["mama"], pcam=STQP, cam2=Q20(STQ), pcam2=Q20(STQP),
      props=[SUN(1250, 330, .5, "he")], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0"), FLAP("w:thick.", n=2), STEP("wait:0.6", 60, 1.6),
                                         ("to", 0.1, "#{p}he-rays", {"rotation": 60, "svgOrigin": "0 0", "duration": 9, "ease": "none"}, "the sun's rays turn")]),
    S("savanna", STC, "Yes! Elephant skin is thick, but it can still get a sunburn.", part=2, tag="can sunburn", hide=["mama"], pcam=STCP, cam2=W(STC, 1.12), pcam2=W(STCP, 1.08),
      fx=[("face", 0.05, "tumble", "wow"), FLAP("w:thick,", n=2), BOB("w:sunburn.", n=2)],
      words=[("w:sunburn.", "SUNBURN!", .72, .2, .9, "sun", (.5, .34), .8)]),
    S("paper", BRDQ, "Hmm. What works like sunscreen for an elephant? Mud, or jam?", part=2, q=True, tag="question 2b", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[BOWL(700, 680, 1.1, p=(620, 800, .7)), prop("jj", A33L.jamjar, 1340, 760, .9, p=(1280, 880, .6))],
      fx=[PULSE("w:Mud,", "#{p}mb", 1.08), ("signs", "w:Mud,", ["MUD", "JAM"], 0, "wait:2.0"), DRIFTX(0.1, "#{p}mb_w", 60), SLIDE("#{p}jj_w")]),
    S("paper_pink", (960, 540, 1600), "Mud! A coat of mud is like sunscreen. It keeps the hot sun off their skin.", part=2, tag="board: mud like sunscreen", pcam=(960, 760, 1700), cam2=(960, 540, 1700),
      actors=[("e", "elephant_mud", 1000, 960, .8)], props=SUNBOARD() + [prop("ss", A.sunscreen, 1560, 640, .9, True, p=(1260, 1100, .55))],
      fx=[("show", "w:sunscreen.", "ss"), ("show", "w:sun", "ar"), ("show", "w:skin.", "x"), PULSE("w:coat", "#{p}e", 1.04, 1, "50% 100%")],
      words=[("w:sunscreen.", "SUNSCREEN!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("zoo", say="Pat on pretend sunscreen. Pat, pat, pat!", part=2, q=True, tag="pat on sunscreen", pause=2.8,
      fx=[("hop", "w:Pat", "milo"), ("hop", "w:pat,:1", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Pat,", "PAT PAT!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("savanna", ST, "Elephants take dust baths too! They throw sand on their backs and heads.", part=2, tag="dust bath", hide=["mama"], pcam=STP, cam2=W(ST, 1.1), pcam2=W(STP, 1.08),
      props=[PUFF("pa", _STB[0] + 60, _STB[1] - 60), PUFF("pb", _STH[0], _STH[1] - 110, 1.3)],
      fx=[("show", "w:dust", "pa"), ("show", "w:backs", "pa"), ("show", "w:heads.", "pb"), ("face", 0.05, "tumble", "happy"), FLAP("w:sand", n=2), BOUNCE("w:too!", .8)],
      words=[("w:dust", "DUST BATH!", .74, .2, .9, "sun", (.5, .34), .8)]),
    S("savanna", STC, "Let's count the sand puffs! One, two, three! Three sand puffs!", part=2, q=True, tag="count sand puffs", hide=["mama"], pcam=STCP, cam2=W(STC, 1.08), pcam2=W(STCP, 1.06),
      props=[prop("pc", lambda q: A33.sandpuff(q).replace(f'id="{q}-a"', f'id="{q}-a" opacity="0"').replace(f'id="{q}-b"', f'id="{q}-b" opacity="0"').replace(f'id="{q}-c"', f'id="{q}-c" opacity="0"'),
                  _STH[0] - 100, _STH[1] - 20, 1.3, p=(_STH[0] - 100, _STH[1] - 20, 1.3))],
      fx=[SHOW(f"w:{n}", f"#{{p}}pc-{c}", f"sand puff {k + 1}") for k, (n, c) in enumerate((("One,", "a"), ("two,", "b"), ("three!", "c")))] + [BOB("w:Let's", n=2)],
      words=[(f"w:{n}", str(k + 1), fx_, .26, 1.0, "sun", (pfx, .3), .8) for k, (n, fx_, pfx) in enumerate((("One,", .55, .25), ("two,", .7, .5), ("three!", .85, .75)))]),
    S("savanna", SV, "A mud bath, or a dust bath, they both cover up the skin.", part=2, tag="both cover up", pcam=SVP, cam2=W(SV, 1.08), pcam2=W(SVP, 1.06),
      props=[PUFF("pd", _STB[0] + 60, _STB[1] - 60, 1.4), PUFF("pe", 1560 - 30, 930 - 520, 1.8)],
      fx=[("show", "w:dust", "pd"), ("show", "w:cover", "pe"), ("face", 0.05, "tumble", "happy"), ("face", 0.05, "mama", "happy"), ("nod", "w:skin.", "mama"), FLAP("w:mud", n=2)],
      words=[("w:cover", "COVER UP!", .45, .24, 1.0, "sun", (.5, .34), .85)]),
    S("mudhole", MT, "Then Tumble goes back for a fresh coat of mud. Splat!", part=2, tag="fresh coat", hide=["mama"], pcam=MTP, cam2=W(MT, 1.1), pcam2=W(MTP, 1.08),
      props=[MF(), SPL("sf")], fx=[NOMUD(), ("walk", 0.1, "tumble", 60, 1.4), ("show", "w:Splat!", "sf", 1.2), MUDON("w:Splat!"), ROCK("w:Splat!", n=3, a=6), ("face", "w:fresh", "tumble", "happy")],
      words=[("w:Splat!", "SPLAT!", .72, .2, 1.1, "sun", (.5, .34), 1.0)]),
    S("zoo_eve", say="Toss pretend sand over your shoulder. Toss, toss!", part=2, q=True, tag="toss pretend sand", pause=2.8,
      fx=[("hop", "w:Toss", "milo"), ("hop", "w:toss!", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:toss!", "TOSS!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("mudhole", W(MTC, 1.06), "Say it with me. Mud is like sunscreen!", part=2, q=True, tag="say it: sunscreen", hide=["mama"], pcam=W(MTCP, 1.04), cam2=W(MTC, 1.18), pcam2=W(MTCP, 1.12),
      props=[MF()], fx=[ROCK("w:Say", n=2, a=4), BOB("w:sunscreen!", n=2), FLAP("w:Mud", n=2)],
      words=[("w:Say", "SAY IT!", .72, .2, 1.1, "sun", (.5, .32), .9)]),
    S("paper_blue", BRDQ, "Quick check! What keeps the hot sun off an elephant's skin? Mud, or a cookie?", part=2, q=True, tag="question 2d", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[BOWL(700, 680, 1.1, p=(620, 800, .7)), prop("ck", A20.cookie, 1340, 700, 1.0, p=(1280, 800, .7))],
      fx=[("signs", "w:Mud,", ["MUD", "COOKIE"], 0, "wait:2.0"), DRIFTX(0.1, "#{p}mb_w", 60), SLIDE("#{p}ck_w")]),
    S("mudhole", MHW, "Mud! It is like sunscreen. Super job, friends!", part=2, tag="super 2", pcam=MHWP, cam2=W(MHW, 1.1), pcam2=W(MHWP, 1.06),
      props=[MF(), SPL("sc", s=.45)], fx=[("face", 0.02, "tumble", "happy"), ("show", "w:Super", "sc", 1.2), ROCK("w:Super", n=2, a=5), TOOT("w:friends!", "mama")],
      words=[("w:Super", "SUPER!", .42, .24, 1.3, "sun", (.5, .36), 1.0)]),
    # ---------------------------------------------------------------- PART 3: bugs (feels a fly land, mud keeps biting bugs away, fun to share)
    S("mudhole", W(MT, .96), "Mud secret number three! Buzz, buzz. Here come some little flying bugs. Tumble flaps his ears.", part=3, q=True, tag="secret 3", hide=["mama"], pcam=W(MTP, .98), cam2=W(MT, 1.06), pcam2=W(MTP, 1.04),
      props=[MF(), BUGS("ba")], fx=[("to", 0, "#{p}ba_w", {"x": "-=700", "duration": .01}, ""), ("to", 0.05, "#{p}ba_w", {"x": "+=700", "duration": 2.4, "ease": "sine.out"}, "the bugs fly in"), BUZZ(2.4, "#{p}ba", 5.0),
                                   WINGS(0, "#{p}ba-a-w", 8), WINGS(0, "#{p}ba-b-w", 8), WINGS(0, "#{p}ba-c-w", 8), FLAP("w:Buzz,:1", n=3)],
      words=[("w:three!", "3", .76, .2, 1.4, "sun", (.75, .3), 1.2), ("w:Buzz,:1", "BUZZ!", .3, .3, 1.0, "sun", (.3, .38), .9)]),
    S("paper", BRDQ, "Hmm. Can an elephant feel a tiny fly land on its skin? Yes, or no?", part=3, q=True, tag="question 3a", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[SKIN(960, 700, 1.1, p=(960, 900, .9)), prop("fl", A.fly, 1500, 420, .9, p=(1150, 700, .8))],
      fx=[("to", 0.1, "#{p}fl_w", {"x": "-=520", "y": "+=200", "duration": 3.0, "ease": "sine.inOut"}, "the fly lands on the skin"), WINGS(0, "#{p}fl-w", 3.0),
          ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0"), PULSE("w:feel", "#{p}sk", 1.05)]),
    S("paper_blue", BRD, "Yes! Elephant skin is so sensitive, it can feel a fly land on it.", part=3, tag="board: feels a fly", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[SKIN(960, 640, 1.2, p=(960, 920, 1.0)), prop("fm", A.fly, 1600, 300, .9, p=(1400, 640, .8))],
      fx=[("to", "w:feel", "#{p}fm_w", {"x": "-=560", "y": "+=300", "duration": 1.6, "ease": "sine.inOut"}, "the fly lands"), WINGS(0, "#{p}fm-w", 4.0), PULSE("w:land", "#{p}sk", 1.08, 2)],
      words=[("w:sensitive,", "FEEL IT!", .3, .24, 1.0, "sun", (.5, .31), .9)]),
    S("paper", BRDQ, "Hmm. What keeps the biting bugs away? A coat of mud, or a sandwich?", part=3, q=True, tag="question 3b", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ), pcam2=Q20(BRDQP),
      props=[prop("sh", A.shield, 700, 660, 1.2, p=(620, 800, .75)), prop("sd", A18.sandwich, 1340, 700, 1.1, p=(1280, 800, .7))],
      fx=[("signs", "w:coat", ["MUD COAT", "SANDWICH"], 0, "wait:2.0"), PULSE("w:mud,", "#{p}sh", 1.08), DRIFTX(0.1, "#{p}sh_w", 60), SLIDE("#{p}sd_w")]),
    S("mudhole", MT, "A coat of mud! Mud keeps the biting bugs away from his skin. Buzz off, bugs!", part=3, tag="bugs fly away", hide=["mama"], pcam=MTP, cam2=W(MT, 1.08), pcam2=W(MTP, 1.06),
      props=[MF(), BUGS("bb")], fx=[BUZZ(0, "#{p}bb", 4.0), WINGS(0, "#{p}bb-a-w", 9), WINGS(0, "#{p}bb-b-w", 9), WINGS(0, "#{p}bb-c-w", 9),
                                   FLYOFF("w:off,", "#{p}bb_w", -900, -200, 1.4), ROCK("w:coat", n=2, a=4), ("face", "w:off,", "tumble", "happy")],
      words=[("w:away.", "BUZZ OFF!", .72, .2, .9, "sun", (.5, .34), .8)]),
    S("zoo", say="Wave your hands, and shoo the bugs away! Shoo, shoo!", part=3, q=True, tag="shoo the bugs", pause=2.8,
      fx=[("hop", "w:Wave", "milo"), ("hop", "w:Shoo,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Shoo,", "SHOO!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper", BRD, "Let's count the bugs flying away! One, two, three! All gone!", part=3, q=True, tag="count bugs", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[prop("bc", A.bugs, 960, 640, 2.2, p=(960, 820, 1.8)), prop("bm", A.mudbowl, 960, 900, .9, p=(960, 1110, .6))],
      fx=[WINGS(0, f"#{{p}}bc-{c}-w", 9) for c in "abc"] + [FLYOFF(f"w:{n}", f"#{{p}}bc-{c}", dx, -320, 1.0) for n, c, dx in (("One,", "a", -500), ("two,", "b", 120), ("three!", "c", 520))],
      words=[(f"w:{n}", str(k + 1), fx_, .22, 1.0, "sun", (pfx, .3), .8) for k, (n, fx_, pfx) in enumerate((("One,", .3, .25), ("two,", .5, .5), ("three!", .7, .75)))]),
    S("mudhole", MHW, "And mud baths are fun to share with your family! Tumble and Mama splash together.", part=3, tag="fun together", pcam=MHWP, cam2=W(MHW, 1.08), pcam2=W(MHWP, 1.06),
      props=[MF(), SPL("sd2", s=.45), prop("sm2", art3.splash, 1300, 990, .5, True, p=(1300, 990, .5))],
      fx=[("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), ("show", "w:fun", "sd2", 1.2), ("show", "w:splash", "sm2", 1.2), ROCK("w:fun", n=3, a=5),
          ROCK("w:splash", "mama", 2, 3), TOOT("w:together.")],
      words=[("w:fun", "FUN!", .42, .24, 1.2, "sun", (.5, .34), 1.0)]),
    S("mudhole", MT, "Baby elephants splash, and kick, and slide in the mud!", part=3, tag="calves splash", hide=["mama"], pcam=MTP, cam2=W(MT, 1.1), pcam2=W(MTP, 1.08),
      props=[MF(), SPL("sg", s=.5)], fx=[("face", 0.02, "tumble", "happy"), ("show", "w:splash,", "sg", 1.2), ROCK("w:splash,", n=2, a=6), STEP("w:kick,", 50, .5), STEP("w:slide", -60, .8), BOUNCE("w:mud!", .8)],
      words=[("w:slide", "SLIDE!", .72, .2, 1.1, "sun", (.5, .34), 1.0)]),
    S("zoo_eve", say="Stamp your feet in pretend mud. Splish, splash!", part=3, q=True, tag="stamp in pretend mud", pause=2.8,
      fx=[("hop", "w:Stamp", "milo"), ("hop", "w:Splish,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Splish,", "STAMP!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("mudhole", W(MTC, 1.06), "Say it with me. Mud keeps the biting bugs away!", part=3, q=True, tag="say it: bugs", hide=["mama"], pcam=W(MTCP, 1.04), cam2=W(MTC, 1.18), pcam2=W(MTCP, 1.12),
      props=[MF()], fx=[ROCK("w:Say", n=2, a=4), BOB("w:away!", n=2), FLAP("w:bugs", n=2)],
      words=[("w:Say", "SAY IT!", .72, .2, 1.1, "sun", (.5, .32), .9)]),
    S("mudhole", MTQ, "Quick check! Does mud help keep biting bugs away? Yes, or no?", part=3, q=True, tag="question 3d", pause=3.2, hide=["mama"], pcam=MTQP, cam2=Q20(MTQ), pcam2=Q20(MTQP),
      props=[MF(), BUGS("bd", dx=-300, dy=-60)], fx=[BUZZ(0, "#{p}bd", 9.0), WINGS(0, "#{p}bd-a-w", 12), WINGS(0, "#{p}bd-b-w", 12), WINGS(0, "#{p}bd-c-w", 12),
                                                ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0"), FLYOFF("end", "#{p}bd_w", -900, -200, 1.4)]),
    S("paper_pink", W(BRD, .96), "Yes! Mud keeps the biting bugs away. You remembered, friends!", part=3, tag="you remembered", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[prop("sb", A.shield, 960, 640, 1.4, p=(960, 940, 1.1))], fx=[PULSE("w:Yes!", "#{p}sb", 1.12, 2), PULSE("w:remembered,", "#{p}sb", 1.08)],
      words=[("w:remembered,", "YES!", .5, .2, 1.3, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Cool, like sunscreen, and no bugs! Now it is quiz time!", part=4, tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("savanna", STQ, "On a hot day, what helps an elephant stay cool? Mud, or a scarf?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["mama"], pcam=STQP, cam2=Q20(STQ),
      props=[SUN(1250, 330, .5, "hk")], fx=[("signs", "w:Mud,", ["MUD", "SCARF"], 0, "wait:2.0"), STEP("wait:0.6", 60, 1.6),
                                         ("to", 0.1, "#{p}hk-rays", {"rotation": 60, "svgOrigin": "0 0", "duration": 9, "ease": "none"}, "the sun's rays turn")]),
    S("paper_blue", W(BRD, .96), "Mud! The wrinkles hold the wet mud, and keep them cool.", part=4, tag="quiz 1: mud", pcam=BRDP, cam2=W(BRD, 1.04),
      props=[WETSKIN(960, 620, 1.2, "sq", (960, 900, 1.0))], fx=[PULSE("w:Mud!", "#{p}sq", 1.1, 2), PULSE("w:wrinkles", "#{p}sq-wet", 1.05)],
      words=[("w:Mud!", "MUD!", .5, .2, 1.2, "sun", (.5, .31), 1.0)]),
    S("paper", BRDQ, "What is a coat of mud like, for an elephant? Sunscreen, or a sandwich?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRDQP, cam2=Q20(BRDQ),
      props=[prop("sq2", A.sunscreen, 700, 660, 1.0, p=(620, 800, .7)), prop("hz2", A18.sandwich, 1340, 700, 1.1, p=(1280, 800, .7))],
      fx=[("signs", "w:Sunscreen,", ["SUNSCREEN", "SANDWICH"], 0, "wait:2.0"), DRIFTX(0.1, "#{p}sq2_w", 60), SLIDE("#{p}hz2_w")]),
    S("paper_pink", (960, 560, 1700), "Sunscreen! It keeps the hot sun off.", part=4, tag="quiz 2: sunscreen", pcam=(960, 760, 1700), cam2=(960, 560, 1800),
      actors=[("e", "elephant_mud", 1000, 960, .8)], props=SUNBOARD(), fx=[("show", "w:keeps", "ar"), ("show", "w:off.", "x"), PULSE("w:Sunscreen!", "#{p}e", 1.04, 1, "50% 100%")],
      words=[("w:Sunscreen!", "SUNSCREEN!", .5, .2, 1.0, "sun", (.5, .31), .85)]),
    S("mudhole", MTQ, "What does mud keep away? Biting bugs, or the rain?", part=4, q=True, tag="quiz 3", pause=3.2, hide=["mama"], pcam=MTQP, cam2=Q20(MTQ),
      props=[MF(), BUGS("bq", dx=-300, dy=-60)], fx=[BUZZ(0, "#{p}bq", 9.0), WINGS(0, "#{p}bq-a-w", 12), WINGS(0, "#{p}bq-b-w", 12), WINGS(0, "#{p}bq-c-w", 12),
                                                ("signs", "w:Biting", ["BUGS", "RAIN"], 0, "wait:2.0")]),
    S("paper", BRD, "Biting bugs! Buzz off, bugs!", part=4, tag="quiz 3: bugs", pcam=BRDP, cam2=W(BRD, 1.06),
      props=[prop("sz", A.shield, 960, 680, 1.1, p=(960, 960, .9)), prop("bz", A.bugs, 960, 420, 1.4, p=(960, 640, 1.2))],
      fx=[WINGS(0, f"#{{p}}bz-{c}-w", 6) for c in "abc"] + [FLYOFF("w:off,", "#{p}bz_w", 1100, -300, 1.4), PULSE("w:bugs!:2", "#{p}sz", 1.1, 2)],
      words=[("w:Biting", "BUGS!", .5, .2, 1.2, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Mud keeps elephants cool, works like sunscreen, and keeps the bugs away. You found out why elephants take mud baths!", part=4, tag="recap",
      pcam=(960, 760, 2000), cam2=(960, 610, 1980),
      props=[WETSKIN(430, 640, .8, "m1", (960, 560, .62)), prop("m2", A.sunscreen, 960, 640, .9, p=(960, 900, .62)), prop("m3", A.bugs, 1500, 640, 1.3, p=(960, 1320, 1.1))],
      fx=[PULSE("w:cool,", "#{p}m1_w", 1.12), PULSE("w:sunscreen,", "#{p}m2_w", 1.12), PULSE("w:bugs", "#{p}m3_w", 1.12), PULSE("w:found", "#{p}m2_w", 1.06)]
         + [WINGS(0, f"#{{p}}m3-{c}-w", 14) for c in "abc"],
      words=[("w:cool,", "1", .22, .22, 1.0, "sun", (.22, .28), .8), ("w:sunscreen,", "2", .5, .22, 1.0, "sun", (.22, .45), .8), ("w:bugs", "3", .78, .22, 1.0, "sun", (.22, .62), .8)]),
    S("zoo_eve", say="Scrunch your nose, pat on sunscreen, and shoo the bugs!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Scrunch", "milo"), ("hop", "w:pat", "milo"), ("hop", "w:bugs!", "milo")],
      words=[("w:bugs!", "SHOO!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("mudhole", MHW, "Thank you, Tumble! Have a cool, muddy day!", part=4, tag="goodbye Tumble", pcam=MHWP, cam2=W(MHW, 1.08),
      props=[MF(), SPL("se", s=.45)], fx=[FLAP("w:Thank", n=3), ("face", 0.02, "tumble", "happy"), ("face", 0.02, "mama", "happy"), TOOT("w:Tumble!"), ("show", "w:muddy", "se", 1.2), ROCK("w:muddy", n=2, a=5)],
      words=[("w:cool,", "MUDDY DAY!", .42, .24, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the mystery object itself, large, with the question band; a plain cut into the part
SHORTS = [
    {"id": "zc_ep34_short1", "title": "How Does Mud Keep an Elephant Cool?", "band": ("HOW DOES MUD", "KEEP COOL?"), "thumb_text": "WRINKLES!", "part": 1,
     "extra_first": [S("paper", (960, 620, 1100), "How does mud keep an elephant cool?", part=1, q=True, tag="hook: how does mud cool?", pcam=(960, 860, 1150), pcam2=(960, 860, 1250), cam2=(960, 620, 1200),
                       props=[SKIN(960, 620, 1.1, p=(960, 900, .85))], fx=[SHOW(0.6, "#{p}sk-wet", "the wet mud fills the wrinkles"), PULSE(1.2, "#{p}sk", 1.06, 2)],
                       words=[("w:cool?", "?", .8, .24, 1.8, "sun", (.82, .36), 1.5)])]},
    {"id": "zc_ep34_short2", "title": "Can Elephants Get Sunburned?", "band": ("CAN ELEPHANTS", "SUNBURN?"), "thumb_text": "SUNSCREEN!", "part": 2,
     "extra_first": [S("savanna", STC, "Can elephants get sunburned?", part=2, q=True, tag="hook: can they get sunburned?", hide=["mama"], pcam=STCP, pcam2=W(STCP, 1.08), cam2=W(STC, 1.08),
                       props=[prop("hh", art3.hot_sun, _STH[0] + 330, _STH[1] - 330, .5, p=(_STH[0] + 120, _STH[1] - 300, .45))], fx=[LOOKUP(0.3, d=1.0), ("to", 0.1, "#{p}hh-rays", {"rotation": 60, "svgOrigin": "0 0", "duration": 4, "ease": "none"}, "the sun's rays turn")],
                       words=[("w:sunburned?", "?", .3, .3, 1.8, "sun", (.2, .36), 1.5)])]},
    {"id": "zc_ep34_short3", "title": "What Keeps Bugs Off an Elephant?", "band": ("WHAT KEEPS", "BUGS OFF?"), "thumb_text": "SHOO!", "part": 3,
     "extra_first": [S("mudhole", MTC, "What keeps bugs off an elephant?", part=3, q=True, tag="hook: what keeps bugs off?", hide=["mama"], pcam=MTCP, pcam2=W(MTCP, 1.08), cam2=W(MTC, 1.08),
                       props=[MF(), BUGS("bh", dx=-200, dy=-40)], fx=[BUZZ(0, "#{p}bh", 4.0), WINGS(0, "#{p}bh-a-w", 5), WINGS(0, "#{p}bh-b-w", 5), WINGS(0, "#{p}bh-c-w", 5), FLAP(0.5, n=3)],
                       words=[("w:bugs", "?", .8, .26, 1.8, "sun", (.82, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep34": {"place": "mudhole", "cam": C("mudhole", "tumble", "all", 900, 40, -40), "actors": [("tumble_mud", 620, 1000, .6, False, "")],
                "props": [(art3.mud_front, 960, 958, 1.0), (art3.splash, 520, 980, .6)], "words": [("SPLAT!", 1500, 170, 150, "sun")]},
    "zc_ep34_short1": {"place": "paper", "cam": (960, 660, 1000), "props": [(lambda q: A.skin(q).replace(f'id="{q}-wet" opacity="0"', f'id="{q}-wet" opacity="1"'), 960, 640, .78)],
                       "words": [("WRINKLES!", 540, 1640, 170, "sun")]},
    "zc_ep34_short2": {"place": "paper_pink", "cam": (960, 660, 1000), "props": [(A.sunscreen, 860, 640, .85), (A.mudbowl, 1070, 860, .42)], "words": [("SUNSCREEN!", 540, 1640, 160, "sun")]},
    "zc_ep34_short3": {"place": "mudhole", "cam": C("mudhole", "tumble", "head", 900, -110, 40), "actors": [("tumble_mud", 620, 1000, .6, False, "")],
                       "props": [(art3.mud_front, 960, 958, 1.0), (A.bugs, 680, 560, .9)], "words": [("SHOO!", 540, 1640, 220, "sun")]},
}
