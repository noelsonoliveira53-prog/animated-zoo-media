"""za_ep59 - Milo's Zoo Adventures: "Who Has Branches on Its Head in the Snow?" (cartoon adventure, the 3D music-and-sync process: "beat").
Arctic week: Poppy the polar bear cub, Milo the bluebird and two reindeer (new drawing, no voice: they walk, scrape the snow with a front hoof,
graze and munch). Told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is played by instruments).

The story: two big branches walk along the top of a snowdrift by Poppy's shore (the hook, on frame one), and Poppy wants to meet whoever carries
them (goal). BUT they walk on, SO she hurries after them: obstacle 1 (too far): from the top of the hill they are far, far away, and only big
split footprints are left (feet: not trees). SO Milo follows the prints from the sky: obstacle 2 (can't see): soft snow falls, the world turns
white and covers the prints. When it stops the branches are back by the ice, SO Poppy tiptoes closer: obstacle 3 (too loud): the fresh snow
goes crunch, and the branches hurry away. Low moment: "maybe they don't want to meet a bear like me" (a little sad, never crying; Milo comes
close). Milo's clue: every set of prints stopped at a little green patch where the snow was pushed away; Poppy's idea: they are hungry, SO
wait by the green patch, quietly. Out walks a reindeer: the branches are its antlers; it scrapes the snow away with its hooves and eats the
lichen under it; a mama reindeer comes too, with antlers of her own. Poppy SAYS the rhyme, the tune on instruments. Evening: callback to the
morning's walking branches. Quiz, goodbye, like-and-subscribe, the main intro. Nobody is hurt, lost, crying or trapped; nobody is chased:
the reindeer only walk away and come back to eat.

FACTS, read at the source on Dec 15 2026, about 7:50 PM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; five of six loaded, four as stored copies of Dec 13-15 2026):
 [NGK]  National Geographic Kids, Reindeer facts (natgeokids.com/uk/discover/animals/general-animals/reindeer-facts; loaded live):
        "the only deer species in which both the male and female can grow antlers"; "Reindeer live in the Arctic tundra and damp forests of
        Greenland, Scandinavia, Russia, Alaska and Canada."; "Their cloven hooves (divided into two) spread their weight, helping them stand on
        snow and soft ground."; "a reindeer's preferred food is a lichen"
 [PBS]  PBS Nature, Reindeer fact sheet (pbs.org/wnet/nature/blog/reindeer-fact-sheet): "In winter, they mainly consume lichen and fungi,
        scraping the snow away with their hooves to get it."; "A male's antlers can measure up to 51 inches long, and a female's antlers can
        reach 20 inches."
 [FDA]  U.S. Food and Drug Administration, Fun facts about reindeer and caribou (fda.gov/animal-veterinary/animal-health-literacy/...):
        "Both male and female reindeer grow antlers, while in most other deer species, only the males have antlers."; "In winter, they make
        do with lichen (also called reindeer moss) and fungi," ... "scraping the snow away with their hooves to get it"
 [NZ]   Smithsonian's National Zoo, 25 Days of Reindeer (nationalzoo.si.edu/node/8334): "Uniquely among the more than 45 species of deer,
        reindeer (caribou) of both sexes grow large antlers!"; "Antlers are bony appendages that grow every year."; "so food is available if
        they dig through the snow layer."; "A circumpolar species, reindeer and caribou are found around the world's north."
 [PBSN] PBS NewsHour, 7 things you didn't know about reindeer (pbs.org/newshour/science/7-things-didnt-know-reindeer): "Reindeer live
        primarily in the Arctic, where winter is drastically colder and darker than the summer."; "Reindeer, however, are the only deer species
        in which females have antlers too."
 Not used: kids.sandiegozoo.org/animals/reindeer (redirected to another site; not read).
 Said as facts: the branches are antlers, made of bone, growing on its head [NZ "bony appendages", all pages]; a reindeer scrapes the snow
 away with its hooves to find food, lichen, also called reindeer moss [PBS, FDA, NZ]; papa and mama reindeer both grow antlers, most other
 deer mamas don't [FDA, NGK, NZ, PBSN]; the mama's antlers are smaller [PBS]; reindeer live in the cold far north, the Arctic [NGK, NZ, PBSN];
 its footprints are split in two [NGK "cloven hooves (divided into two)"].
 NOT said as facts (the story's, no page says them): that reindeer walk away from a crunching noise, or come back for a still visitor.
 Read but not said: shedding and regrowing every year, the hollow fur, swimming, the wide feet like snowshoes.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_za_ep10 as A10         # kit.PT["bear"], bear_belly, snowhill, arctic_eve
import art_za_ep42 as A42         # icewall, icicles
import art_za_ep51 as A51         # the snow bank (drift), the snow puffs, the falling flakes
import art_za_ep59 as A           # the reindeer, the antlers over the drift, the lichen, the hoofprints, the crunch marks
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

GA, IW, TY = 930, 858, A10.TOP_Y              # the snow line of "arctic" (and arctic_eve), the ice floor of "icewall", the flat top of "snowhill"
ICEP = {"arctic", "icewall", "snowhill", "arctic_eve"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Poppy's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep51's helper)."""
    if place not in ICEP: return cam, kw
    acts = kw.get("actors") if kw.get("actors") is not None else STAGES[place]
    hid = set(kw.get("hide") or ())
    fys = [a[3] for a in acts if a[0] == "poppy" and "poppy" not in hid]
    if not fys: return cam, kw
    fy = max(fys)

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep51's helper). Feet above the caption band first."""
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


EP = {"id": "za_ep59", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "poppy": {"voice": "af_jessica", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .9}},
      "title": "Who Has Branches on Its Head in the Snow?", "thumb_text": "WALKING TREES?",
      "series": "Milo's Zoo Adventures",
      "description": ("Who has branches on its head in the snow? Two big branches are walking along a snowdrift by Poppy's shore, and Poppy the "
                      "polar bear cub wants to meet whoever is carrying them. But they are too far away, then soft snow hides their footprints, "
                      "and then the crunchy snow is much too noisy! A little green patch in the snow gives Milo and Poppy an idea. A gentle "
                      "Arctic story for ages 2-6 about waiting quietly, with a little tune and a quiz at the end.\n"
                      "Kids see that a reindeer's branches are antlers, that a reindeer scrapes the snow away with its hooves to find lichen "
                      "(reindeer moss) to eat, that mama and papa reindeer both grow antlers, and that reindeer live in the cold far north.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (reindeer facts); PBS Nature (reindeer fact sheet); U.S. Food and Drug "
                      "Administration (fun facts about reindeer and caribou); Smithsonian's National Zoo (25 Days of Reindeer); PBS NewsHour "
                      "(7 things you didn't know about reindeer)."),
      "tags": ["reindeer", "reindeer for kids", "reindeer antlers", "what do reindeer eat", "reindeer cartoon", "polar bear cub",
               "polar bear for kids", "arctic animals for kids", "winter animals for kids", "snow animals for kids", "animal stories for kids",
               "kids adventure cartoon", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

PB = lambda x, y=GA, s=.6, f=False: ("poppy", "bear", x, y, s, f)
PL = lambda x, y=GA + 60, s=.62: ("poppy", "bear_belly", x, y, s, False)          # Poppy lying on her tummy, keeping quiet
MI = lambda x, y, s=.66: ("milo", "milo", x, y, s, False, True)                     # Milo flying
MS = lambda x, y=GA + 14, s=.5: ("milo", "milo", x, y, s)                           # Milo standing on the snow
STAGES = {
    "arctic": [PB(560), MI(820, 520)],
    "icewall": [PB(700, IW), MI(1240, 560)],
    "snowhill": [PB(420, TY, .5), MI(760, 300)],
    "arctic_eve": [PL(420), MS(260)],
    "zoo_eve": [MI(1180, 440)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
PC = lambda place, w=860, dx=-120, dy=30, stage=None: C(place, "poppy", "head", w, dx, dy, stage=stage)        # Poppy's face, room for words on the left
MC = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)          # Milo

BX = 1320                                  # the middle of the snowdrift on "arctic"
BT = GA + 6 - A51.BANK_H                   # the top of the drift (726)
DRIFT = lambda x=BX, y=GA + 6, s=1.0, w=900, pid="bk": prop(pid, lambda q: A51.bank(q, w), x, y, s)
ANTS = lambda x=BX, y=BT + 6, s=.56, pid="au": prop(pid, lambda q: A.antup(q, 1.0), x, y, s)          # the antlers over the drift (drawn BEFORE it)
RD = lambda x, y=GA + 4, s=.46, graze=False, pid="rd", f=False: prop(pid, lambda q: A.reindeer(q, 1.0, graze, f), x, y, s)
RM = lambda x, y=GA + 4, s=.4, graze=False, pid="rm", f=False: prop(pid, lambda q: A.reindeer(q, .62, graze, f), x, y, s)
LICH = lambda x=1060, y=GA + 30, s=.62, pid="lc": prop(pid, A.lichen, x, y, s)
PRINTS = lambda x, y, s=.5, pid="pr", h=False, ang=0: prop(pid, lambda q: A.prints(q, ang), x, y, s, h)
CRUNCH = lambda x, y, s=.6: prop("cr", A.crunch, x, y, s, True)
PUFF = lambda x, y, s=.7, pid="pf": prop(pid, A51.puffs, x, y, s, True)
FLAKES = lambda x=960, y=380, s=1.0, pid="fl": prop(pid, A51.flakes, x, y, s)
VEIL = lambda: prop("vl", lambda q: f'<g id="{q}"><rect id="{q}-r" x="-1300" y="-800" width="2600" height="1600" fill="#ffffff" opacity="0"/></g>', 960, 540, 1.0)
LOOK = lambda at, a, who="poppy": ("lookat", at, who, a)


def GLIDE(at, dx, d, who="au", what="the branches walk along the top of the drift"):
    """the antlers over the drift move along it, with a little up-and-down of each step"""
    return [("to", at, "#{p}%s-in" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what),
            ("to", at, "#{p}%s-in" % who, {"y": "-=26", "duration": .32, "yoyo": True, "repeat": int(d / .32) | 1, "ease": "sine.inOut"}, "")]
def AU_AT(x=0, y=0, who="au"): return [("fromto", 0.02, "#{p}%s-in" % who, {"x": x, "y": y}, {"x": x, "y": y, "duration": .05}, "")]
def AU_GONE(at, who="au", d=.8): return [("to", at, "#{p}%s_w" % who, {"opacity": 0, "duration": d}, "")]
def WALK(at, dx, d, who="rd", what="the reindeer walks"):
    n = int(d / .3) | 1; out = [("to", at, "#{p}%s_w" % who, {"x": "+=%d" % dx, "duration": d, "ease": "none"}, what)]
    for k, ox, ph in ((1, -118, 1), (2, -84, -1), (3, 116, -1), (4, 150, 1)):
        out.append(("fromto", at, "#{p}%s-l%d" % (who, k), {"rotation": -11 * ph, "svgOrigin": "%d %d" % (ox, A.LEG_TOP)},
                    {"rotation": 11 * ph, "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""))
        out.append(("to", at, "#{p}%s-l%d" % (who, k), {"rotation": 0, "duration": .15, "delay": d}, ""))
    out.append(("to", at, "#{p}%s-in" % who, {"y": "-=8", "duration": .3, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, ""))
    return out
def DOWN(at, who="rd", d=.5): return [("to", at, "#{p}%s-up" % who, {"opacity": 0, "duration": d}, "the reindeer bends down"), ("to", at, "#{p}%s-dn" % who, {"opacity": 1, "duration": d}, "")]
def UP(at, who="rd", d=.5): return [("to", at, "#{p}%s-dn" % who, {"opacity": 0, "duration": d}, "the reindeer looks up"), ("to", at, "#{p}%s-up" % who, {"opacity": 1, "duration": d}, "")]
def SCRAPE(at, n=4, who="rd"): return [("to", at, "#{p}%s-fl" % who, {"rotation": 26, "svgOrigin": "%d %d" % A.FL_TOP, "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "it scrapes the snow with its front hoof")]
def MUNCH(at, n=6, who="rd"): return [("to", at, "#{p}%s-dn" % who, {"rotation": 3, "svgOrigin": "-160 -300", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "munch, munch")]
def EAR(at, n=2, who="rd"): return [("to", at, "#{p}%su-ear" % who, {"rotation": -14, "svgOrigin": "34 0", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "an ear twitches")]
def TAIL(at, n=5, who="rd"): return [("to", at, "#{p}%s-tail" % who, {"rotation": -16, "svgOrigin": "206 -284", "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, "")]
def UNCOVER(at, who="lc", d=1.2): return [("to", at, "#{p}%s-snow" % who, {"opacity": 0, "y": -40, "duration": d, "ease": "power1.out"}, "the snow is scraped away: lichen!")]
def LC_OPEN(who="lc"): return [("fromto", 0.02, "#{p}%s-snow" % who, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")]
def PUFFS(at, n=2, who="pf", what="snow flies up"):
    return [("to", at, "#{p}%s_w" % who, {"opacity": 1, "duration": .05}, ""),
            ("fromto", at, ",".join("#{p}%s-%s" % (who, c) for c in "abcde"), {"y": 20, "scale": .8, "opacity": 1, "transformOrigin": "50% 50%"},
             {"y": -150, "scale": 1.3, "opacity": 0, "duration": .9, "ease": "power2.in", "stagger": {"each": .07, "repeat": n - 1, "repeatDelay": .2}}, what)]
def FALL(at, d=4.0, who="fl"): return [("fromto", at, "#{p}%s-%d" % (who, k), {"y": -360, "rotation": 0}, {"y": 60 + 30 * k, "rotation": 120, "duration": d + .3 * k, "ease": "sine.out"}, "snowflakes fall" if k == 0 else "") for k in range(6)]
def WHITE(at, o=.6, d=3.0): return [("to", at, "#{p}vl-r", {"opacity": o, "duration": d, "ease": "sine.inOut"}, "the whole world turns white")]
def STEPS(at, who="pr", d=2.4): return [("fromto", at, "#{p}%s-%d" % (who, k), {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .3, "delay": k * d / 5}, "a footprint" if k == 0 else "") for k in range(5)]
def CRUNCHES(at, n=3): return [("show", at, "cr"), ("to", at, "#{p}cr-0,#{p}cr-1,#{p}cr-2", {"scale": 1.3, "transformOrigin": "50% 50%", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "stagger": .12}, "crunch!")]

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones or a whole step from them over C G F C (the pattern of za_ep58 / za_ep51, checked by listen.py there; checked again here).
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # scrape, scrape, scrape with hooves so strong (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 A4:1 F4:1 G4:1 E4:1 C4:1", "rest": 1}])     # munching lichen all day long (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Scrape, scrape, scrape, with hooves so strong, munching lichen all day long! Mama, papa, antlers too. Reindeer friends, hello to you!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "What were the branches on the reindeer's head? Antlers, or sticks?", "right": "ANTLERS", "wrong": ["STICKS"],
     "rev": ("Antlers! They grow right on its head.", "ANTLERS!")},
    {"q": "What does a reindeer scrape the snow with? Its hooves, or its tail?", "right": "HOOVES", "wrong": ["TAIL"],
     "rev": ("Its hooves! Scrape, scrape, scrape.", "HOOVES!")},
    {"q": "What did the reindeer find under the snow? Lichen, or fish?", "right": "LICHEN", "wrong": ["FISH"],
     "rev": ("Lichen, the reindeer moss, to munch!", "LICHEN!")},
    {"q": "Can a mama reindeer have antlers? Yes, or no?", "right": "YES", "wrong": ["NO"],
     "rev": ("Yes! Mama and papa reindeer both can.", "YES!")},
    {"q": "How did Poppy meet the reindeer? By crunching closer, or by waiting quietly?", "right": "QUIETLY", "wrong": ["CRUNCHING"],
     "rev": ("By waiting quietly, by the green patch!", "QUIETLY!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

SHORE = [PB(560), MI(820, 520)]
CHASE = [PB(300), MI(560, 480)]
WAIT = [PL(420), MS(250)]
FX0 = 1900                                  # where the reindeer comes from (off the right edge)
RDX, RMX = 1270, 1640                       # where the papa and the mama reindeer stand to eat
LCX, LMX = 1080, 1470                       # their lichen patches

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: two branches walking along a snowdrift
    S("arctic", (1080, 600, 1500), "Who has branches on its head in the snow? Look, Poppy! Two big branches, walking along the top of the snowdrift!", q=True, beat="hook", tag="hook: walking branches",
      cam2=(1120, 600, 1400), actors=SHORE, hide=["milo"], props=[ANTS(), DRIFT()],
      fx=[*AU_AT(-260), *GLIDE(0.02, 520, 9.0), ("face", 0.02, "poppy", "wow"), LOOK(0.3, 4), ("hop", "w:Look,", "poppy")],
      words=[("w:branches:1", "BRANCHES?", .74, .24, .8, "sun"), ("w:walking", "WALKING!", .74, .38, .6, "pill")]),
    S("arctic", PC("arctic", 900, stage=SHORE), "But branches can't walk, Milo! Trees stay in one place. I want to meet whoever is carrying them!", who="poppy", beat="hook", tag="Poppy: branches can't walk",
      actors=SHORE, hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), LOOK(0.02, 4), ("nod", "w:place.", "poppy"), ("face", "w:meet", "poppy", "happy"), ("hop", "w:carrying", "poppy")],
      words=[("w:walk,", "NO WALKING TREES!", .3, .22, .5, "pill"), ("w:meet", "MEET THEM!", .3, .36, .7, "sun")]),
    S("arctic", MC("arctic", 820, stage=SHORE), "I'm Milo the bluebird, and Poppy the polar bear cub is my friend. Off we go, after the walking branches!", beat="hook", tag="hook: Milo",
      cam2=(MC("arctic", 820, stage=SHORE)[0], MC("arctic", 820, stage=SHORE)[1], 700), actors=SHORE, hide=["poppy"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("hop", "w:friend.", "milo"), ("hop", "w:Off", "milo")],
      words=[("w:Milo", "MILO!", .3, .26, .8, "sun"), ("w:Off", "OFF WE GO!", .72, .3, .6, "pill")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: too far: the branches walk away over the hill
    S("arctic", WIDE, "So Poppy pads across the snow, as fast as her big paws can go. But the branches walk on, toward the big white hill.", trans="iris", beat="goal", tag="Poppy hurries after them",
      cam2=(1040, 560, 1760), actors=CHASE, props=[ANTS(), DRIFT()],
      fx=[*AU_AT(0), ("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 380, 5.0), ("fly", 0.3, "milo", 1000, 460, 4.0), *GLIDE("w:walk", 560, 5.0), *AU_GONE("w:hill.", d=1.2)],
      words=[("w:fast", "PAD, PAD!", .3, .26, .7, "sun")]),
    S("snowhill", WIDE, "Puff, pant! Poppy climbs up to the top of the hill. Now the branches are far, far away, down the other side.", beat="obstacle1", tag="too far: from the top of the hill",
      cam2=(1060, 560, 1760), actors=[PB(300, TY, .5), MI(520, 360)], props=[ANTS(1760, A10.BOT_Y - 120, .2), DRIFT(1820, A10.BOT_Y + 6, .42, 900)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 180, 2.4), ("fly", 0.3, "milo", 900, 330, 2.0), ("face", "w:far,:1", "poppy", "wow"), *AU_AT(-200), *GLIDE("w:Now", 420, 5.0), *AU_GONE("w:side.", d=1.0)],
      words=[("w:far,:1", "FAR, FAR AWAY!", .62, .3, .6, "pill")]),
    S("snowhill", PC("snowhill", 820, -100, 20, stage=[PB(480, TY, .5), MI(700, 280)]), "Oh! They're so far away now. I can hardly see them at all.", who="poppy", beat="obstacle1", tag="Poppy: so far away",
      actors=[PB(480, TY, .5), MI(700, 280)], hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), LOOK(0.2, 10), ("face", "w:hardly", "poppy", "sad")],
      words=[("w:far", "TOO FAR!", .3, .24, .8, "pill")]),
    S("snowhill", (880, 430, 1300), "But look what they left behind, right by your paws! Big footprints, and each one is split in two.", beat="obstacle1", tag="the split footprints",
      cam2=(880, 420, 1200), actors=[PB(480, TY, .5), MI(700, 280)], hide=["milo"], props=[PRINTS(600, TY + 24, .5, h=True, ang=A10.SLOPE)],
      fx=[("face", 0.02, "poppy", "happy"), LOOK("w:behind,", 20), ("show", "w:behind,", "pr", None, False), *STEPS("w:behind,", "pr", 2.0), ("face", "w:split", "poppy", "wow")],
      words=[("w:footprints,", "FOOTPRINTS!", .6, .26, .7, "sun"), ("w:split", "SPLIT IN TWO", .6, .4, .55, "pill")]),
    S("snowhill", MC("snowhill", 760, stage=[PB(480, TY, .5), MI(700, 280)]), "Footprints mean feet! So whoever carries those branches has feet. And trees don't have feet!", beat="obstacle1", tag="Milo: footprints mean feet",
      actors=[PB(480, TY, .5), MI(700, 280)], hide=["poppy"], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:feet!:1", "milo"), ("face", "w:trees", "milo", "happy"), ("hop", "w:feet!:3", "milo")],
      words=[("w:feet!:1", "FEET!", .74, .26, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: can't see: soft snow falls and covers the footprints
    S("snowhill", WIDE, "So down the hill they go, one footprint at a time. Step, and step, and step.", beat="obstacle1", tag="down the hill after the prints",
      cam2=(1000, 580, 1700), actors=[PB(640, A10.hill_y(640), .5), MI(800, 300)], props=[PRINTS(700, A10.hill_y(700) + 20, .42, ang=A10.SLOPE)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 420, 5.0), ("to", 0.2, "#{p}poppy_w", {"y": "+=%d" % (A10.hill_y(1060) - A10.hill_y(640)), "duration": 5.0, "ease": "none"}, ""),
          ("fly", 0.3, "milo", 1240, 420, 4.6), ("to", "w:one", "#{p}pr-0,#{p}pr-1,#{p}pr-2,#{p}pr-3,#{p}pr-4", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 1, "stagger": .5}, "the prints, one by one")],
      words=[("w:footprint", "STEP, STEP!", .5, .26, .66, "pill")]),
    S("arctic", MC("arctic", 820, stage=SHORE), "I'll fly up high, and follow the footprints from the sky!", beat="obstacle2", tag="Milo: from the sky",
      actors=SHORE, hide=["poppy"], props=[PRINTS(900, GA + 40, .5)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:fly", "milo"), ("hop", "w:sky!", "milo")],
      words=[("w:sky!", "FROM THE SKY!", .3, .26, .66, "sun")]),
    S("arctic", WIDE, "So up flies Milo. But soft snow begins to fall, more and more and more, and the whole world turns white.", beat="obstacle2", tag="the snow falls: all white",
      cam2=(980, 520, 1800), actors=[PB(560), MI(820, 520)], props=[PRINTS(900, GA + 40, .5), FLAKES(700, 360, 1.0), FLAKES(1300, 300, .9, "fl2"), VEIL()],
      fx=[("face", 0.02, "poppy", "wow"), ("fly", 0.2, "milo", 1100, 410, 2.6), *FALL("w:soft", 5.0), *FALL("w:more:2", 4.0, "fl2"), *WHITE("w:more:1", .55, 3.4), LOOK("w:white.", -14)],
      words=[("w:white.", "ALL WHITE!", .5, .3, .8, "pill")]),
    S("arctic", (1100, 330, 900), "Snowflakes on my beak, and snowflakes on my wings! I can't see one footprint anymore.", beat="obstacle2", tag="Milo: I can't see",
      cam2=(1100, 330, 820), actors=[PB(560), MI(1100, 330)], hide=["poppy"], props=[FLAKES(730, 330, .5), FLAKES(1470, 300, .5, "fl2")],
      fx=[*FALL(0.02, 4.5), *FALL(1.4, 4.5, "fl2"), ("face", 0.02, "milo", "wow"), ("face", "w:can't", "milo", "sad"), ("hop", "w:beak,", "milo")],
      words=[("w:beak,", "BRRR!", .3, .3, .8, "sun"), ("w:can't", "CAN'T SEE!", .7, .3, .66, "pill")]),
    S("arctic", PC("arctic", 900, stage=SHORE), "The new snow covered them all up. Come back down, Milo! We'll look again when it stops.", who="poppy", beat="obstacle2", tag="Poppy: come back down",
      actors=SHORE, hide=["milo"], props=[FLAKES(500, 300, .8)], fx=[*FALL(0.02, 5.0), ("face", 0.02, "poppy", "sad"), LOOK("w:Come", -12), ("face", "w:look", "poppy", "happy")],
      words=[("w:covered", "ALL COVERED!", .3, .24, .6, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 3: too loud: the fresh snow crunches
    S("icewall", WIDE, "When the snow stops, the sky is bright again. And there are the branches, over a drift beside the ice!", trans="iris", beat="obstacle3", tag="the branches by the ice",
      cam2=(1040, 560, 1760), actors=[PB(500, IW), MI(800, 420)], props=[ANTS(1380, IW + 6 - A51.BANK_H + 6, .46, "au"), DRIFT(1380, IW + 6, 1.0, 820)],
      fx=[("face", 0.02, "poppy", "happy"), ("fly", 0.2, "milo", 760, 460, 2.0), *AU_AT(-200), *GLIDE("w:there", 220, 3.0), LOOK("w:branches,", 4), ("face", "w:branches,", "poppy", "wow")],
      words=[("w:branches,", "THERE!", .74, .26, .8, "sun")]),
    S("icewall", PC("icewall", 860, stage=[PB(500, IW), MI(800, 420)]), "This time, I'll be careful. One paw, and then the other paw, very, very slowly.", who="poppy", beat="obstacle3", tag="Poppy: I'll be careful",
      actors=[PB(500, IW), MI(800, 420)], hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), LOOK(0.02, 6), ("nod", "w:careful.", "poppy"), ("to", "w:paw,", "#{p}poppy", {"y": "-=20", "duration": .3, "yoyo": True, "repeat": 3}, "one paw, then the other"), LOOK("w:slowly.", 14)],
      words=[("w:careful.", "CAREFUL...", .3, .24, .7, "pill")]),
    S("icewall", (760, 640, 1300), "Poppy tiptoes closer. But the fresh snow is crunchy! Crunch! Crunch! Crunch!", who="milo", beat="obstacle3", tag="crunch, crunch",
      cam2=(800, 650, 1200), actors=[PB(500, IW), MI(800, 420)], hide=["milo"], props=[CRUNCH(640, IW - 10, .6)],
      fx=[("face", 0.02, "poppy", "happy"), ("walk", 0.2, "poppy", 260, 4.6), ("to", 0.2, "#{p}cr_w", {"x": "+=260", "duration": 4.6, "ease": "none"}, ""), *CRUNCHES("w:Crunch!:1", 3), ("face", "w:Crunch!:2", "poppy", "wow")],
      words=[("w:Crunch!:1", "CRUNCH!", .3, .26, .7, "pill"), ("w:Crunch!:3", "CRUNCH!", .62, .22, .7, "sun")]),
    S("icewall", (1340, 560, 1100), "Up go the branches, high over the drift. They turn around, and hurry away across the ice.", beat="obstacle3", tag="the branches hurry away",
      cam2=(1360, 570, 1000), actors=[PB(760, IW), MI(800, 420)], hide=["milo", "poppy"], props=[ANTS(1380, IW + 6 - A51.BANK_H + 6, .46, "au"), DRIFT(1380, IW + 6, 1.0, 820)],
      fx=[*AU_AT(20), ("to", "w:Up", "#{p}au-in", {"y": -14, "duration": .6, "ease": "back.out(1.6)"}, "the branches lift up high"),
          ("to", "w:turn", "#{p}au-in", {"scaleX": -1, "transformOrigin": "50% 100%", "duration": .4}, "they turn around"), *GLIDE("w:hurry", 700, 3.0), *AU_GONE("w:ice.", d=.8)],
      words=[("w:Up", "UP!", .26, .3, .8, "sun"), ("w:hurry", "AWAY!", .26, .44, .66, "pill")]),
    S("icewall", PC("icewall", 860, stage=[PB(760, IW), MI(1000, 460)]), "Oh no. My paws are much too noisy in the crunchy snow.", who="poppy", beat="obstacle3", tag="Poppy: too noisy",
      actors=[PB(760, IW), MI(1000, 460)], hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK("w:paws", 18), ("nod", "w:noisy", "poppy")],
      words=[("w:noisy", "TOO NOISY!", .3, .24, .8, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("arctic", (800, 680, 1300), "Too far, too snowy, and too crunchy. Maybe the walking branches don't want to meet a bear like me.", who="poppy", beat="low", tag="Poppy: maybe not",
      cam2=(780, 690, 1200), actors=[PB(620), MI(1040, 460)], hide=["milo"], fx=[("face", 0.02, "poppy", "sad"), LOOK(0.02, 10), LOOK("w:Maybe", 16), ("nod", "w:me.", "poppy")],
      words=[("w:far,", "TOO FAR", .3, .24, .5, "pill"), ("w:snowy,", "TOO SNOWY", .3, .34, .5, "pill"), ("w:crunchy.", "TOO CRUNCHY", .3, .44, .5, "pill")]),
    S("arctic", WIDE, "Milo flies down, and lands on the snow, close beside his friend.", beat="low", tag="Milo comes close",
      cam2=(860, 600, 1600), actors=[PB(620), MI(1300, 300)], props=[LICH(LCX, GA + 30, .62)],
      fx=[*LC_OPEN(), ("face", 0.02, "poppy", "sad"), ("fly", 0.2, "milo", 960, GA - 40, 3.0), LOOK("w:beside", 4)],
      words=[("w:close", "CLOSE BY", .5, .26, .7, "pill")]),
    S("arctic", (900, 720, 1100), "I'm right here, Poppy. And look! Every time, the footprints stopped at a little green patch, like this one.", beat="low", tag="Milo: the green patch",
      cam2=(960, 740, 1000), actors=[PB(620), MS(960)], props=[LICH(LCX, GA + 30, .62)],
      fx=[*LC_OPEN(), ("face", 0.02, "poppy", "sad"), ("hop", "w:here,", "milo"), ("face", "w:look!", "poppy", "wow"), LOOK("w:patch,", 14),
          ("to", "w:green", "#{p}lc-moss", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 3}, "the green patch")],
      words=[("w:green", "A GREEN PATCH", .76, .26, .6, "sun")]),
    # ------------------------------------------------------------ SOLUTION: they are hungry! wait by the green patch, quietly
    S("arctic", PC("arctic", 880, stage=[PB(620), MS(960)]), "Something green, under the snow! Maybe the branches are hungry. So let's wait right here, quietly, by the green patch.", who="poppy", beat="solution", tag="Poppy's idea: they are hungry",
      actors=[PB(620), MS(960)], hide=["milo"], fx=[("face", 0.02, "poppy", "wow"), LOOK(0.02, 12), ("face", "w:hungry.", "poppy", "happy"), ("nod", "w:wait", "poppy"), ("nod", "w:quietly,", "poppy")],
      words=[("w:hungry.", "HUNGRY?", .3, .24, .8, "sun"), ("w:quietly,", "SHH...", .3, .38, .7, "pill")]),
    S("arctic", WIDE, "So Poppy lies down behind a little snowdrift, as quiet as falling snow. Milo sits still beside her.", beat="solution", tag="lying quietly",
      cam2=(900, 600, 1700), actors=WAIT, props=[LICH(LCX, GA + 30, .62), DRIFT(640, GA + 50, .5, 640, "bk2")],
      fx=[*LC_OPEN(), ("face", 0.02, "poppy", "happy"), ("nod", "w:quiet", "poppy"), ("hop", "w:Milo", "milo"), ("to", "w:still", "#{p}poppy", {"y": "+=6", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Poppy breathes slowly")],
      words=[("w:quiet", "QUIET AS SNOW", .5, .24, .6, "sun")]),
    S("arctic", WIDE, "Step, step, step. In come the branches, and under them walks a reindeer!", beat="solution", tag="a reindeer walks in",
      cam2=(1000, 560, 1800), actors=WAIT, props=[LICH(LCX, GA + 30, .62), DRIFT(640, GA + 50, .5, 640, "bk2"), RD(FX0 + 120)],
      fx=[*LC_OPEN(), ("face", 0.02, "poppy", "happy"), *WALK("w:Step,:1", -(FX0 + 120 - RDX), 6.0), *EAR("w:reindeer!", 2), ("face", "w:reindeer!", "poppy", "wow"), TAIL(1.0, 5)[0]],
      words=[("w:Step,:1", "STEP, STEP!", .3, .26, .6, "pill"), ("w:reindeer!", "A REINDEER!", .62, .24, .7, "sun")]),
    S("arctic", (RDX - 230, 640, 900), "The branches are antlers! Antlers are made of bone, and they grow right on the reindeer's head.", beat="fact", tag="fact: antlers",
      cam2=(RDX - 230, 640, 840), actors=WAIT, hide=["poppy", "milo"], props=[LICH(LCX, GA + 30, .62), RD(RDX)],
      fx=[*LC_OPEN(), *EAR("w:antlers!", 2), ("to", "w:bone,", "#{p}rd-upant", {"rotation": -4, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the reindeer tips its antlers"), TAIL("w:head.", 4)[0]],
      words=[("w:antlers!", "ANTLERS!", .3, .36, .8, "sun"), ("w:bone,", "MADE OF BONE", .3, .5, .55, "pill")]),
    S("arctic", PC("arctic", 900, -60, 30, stage=WAIT), "Walking branches! It was a reindeer, all along!", who="poppy", beat="solution", tag="Poppy: a reindeer!",
      actors=WAIT, hide=["milo"], props=[DRIFT(640, GA + 50, .5, 640, "bk2")], fx=[("face", 0.02, "poppy", "wow"), ("face", "w:reindeer,", "poppy", "happy"), ("nod", "w:along!", "poppy")],
      words=[("w:reindeer,", "A REINDEER!", .3, .24, .7, "sun")]),
    S("arctic", (RDX - 120, 760, 1000), "The reindeer scrapes the snow away, with its hooves. Scrape, scrape, scrape! It is digging for its food.", beat="fact", tag="fact: it scrapes the snow with its hooves",
      cam2=(RDX - 120, 760, 920), actors=WAIT, hide=["poppy", "milo"], props=[RD(RDX), LICH(LCX, GA + 30, .62), PUFF(RDX - 45, GA + 6, .6)],
      fx=[*DOWN(0.1), *SCRAPE("w:scrapes", 3), *PUFFS("w:scrapes", 2), *SCRAPE("w:Scrape,:1", 5), *PUFFS("w:Scrape,:1", 3), *UNCOVER("w:digging", d=1.2)],
      words=[("w:hooves.", "HOOVES!", .72, .2, .8, "sun"), ("w:Scrape,:1", "SCRAPE, SCRAPE!", .72, .32, .55, "pill")]),
    S("arctic", (LCX + 40, 830, 760), "Under the snow, there is lichen. Some people call it reindeer moss. Munch, munch, munch!", beat="fact", tag="fact: lichen under the snow",
      cam2=(LCX + 40, 830, 700), actors=WAIT, hide=["poppy", "milo"], props=[RD(RDX, graze=True), LICH(LCX, GA + 30, .62)],
      fx=[*LC_OPEN(), ("to", "w:lichen.", "#{p}lc-moss", {"scale": 1.1, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 3}, "the lichen"), *MUNCH("w:Munch,:1", 7), *EAR(0.5, 2)],
      words=[("w:lichen.", "LICHEN!", .74, .2, .8, "sun"), ("w:moss.", "REINDEER MOSS", .74, .32, .5, "pill")]),
    S("arctic", WIDE, "And here comes another reindeer, a mama, with smaller antlers. She scrapes, and she munches too.", beat="fact", tag="the mama reindeer",
      cam2=(1040, 560, 1800), actors=WAIT, props=[LICH(LCX, GA + 30, .62), LICH(LMX, GA + 34, .55, "lc2"), DRIFT(640, GA + 50, .5, 640, "bk2"), RD(RDX, graze=True), RM(FX0 + 80), PUFF(RMX - 40, GA + 8, .5)],
      fx=[*LC_OPEN(), *MUNCH(0.2, 9), *WALK("w:here", -(FX0 + 80 - RMX), 4.0, "rm", "the mama reindeer walks in"), *DOWN("w:scrapes,", "rm"), *SCRAPE("w:scrapes,", 4, "rm"), *PUFFS("w:scrapes,", 2), *UNCOVER("w:munches", "lc2", 1.0), *MUNCH("w:munches", 4, "rm")],
      words=[("w:mama,", "A MAMA!", .7, .26, .7, "sun")]),
    S("arctic", (RMX - 60, 690, 900), "Papa and mama reindeer can both grow antlers. In most other kinds of deer, only the papas do!", beat="fact", tag="fact: mamas grow antlers too",
      cam2=(RMX - 60, 700, 840), actors=WAIT, hide=["poppy", "milo"], props=[LICH(LMX, GA + 34, .55, "lc2"), RM(RMX)],
      fx=[*LC_OPEN("lc2"), *EAR("w:both", 2, "rm"), TAIL("w:papas", 4, "rm")[0]],
      words=[("w:both", "MAMAS TOO!", .3, .26, .8, "sun")]),
    S("arctic", (1300, 660, 1400), "The two reindeer munch side by side, and their antlers bob up and down, like dancing branches.", beat="solution", tag="dancing branches",
      cam2=(1350, 720, 1300), actors=WAIT, hide=["poppy", "milo"], props=[LICH(LCX, GA + 30, .62), LICH(LMX, GA + 34, .55, "lc2"), RD(RDX, graze=True), RM(RMX, graze=True)],
      fx=[*LC_OPEN(), *LC_OPEN("lc2"), *MUNCH(0.2, 13), *MUNCH(0.5, 13, "rm"), ("to", "w:bob", "#{p}rd-dn,#{p}rm-dn", {"y": "-=24", "duration": .35, "yoyo": True, "repeat": 7, "stagger": .2, "ease": "sine.inOut"}, "the antlers bob up and down")],
      words=[("w:dancing", "DANCING BRANCHES!", .5, .26, .6, "sun")]),
    S("arctic", PC("arctic", 900, -60, 30, stage=WAIT), "So the branches were walking to lunch! They were looking for lichen, under the snow.", who="poppy", beat="solution", tag="Poppy: walking to lunch",
      actors=WAIT, hide=["milo"], props=[DRIFT(640, GA + 50, .5, 640, "bk2")], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:lunch!", "poppy"), LOOK("w:lichen,", 6)],
      words=[("w:lunch!", "LUNCH!", .3, .24, .8, "sun")]),
    S("arctic", (520, 760, 900), "Reindeer live in the cold, snowy far north, the Arctic. Just like you, Poppy!", beat="fact", tag="fact: they live in the far north",
      cam2=(540, 760, 840), actors=WAIT, hide=["poppy"], props=[DRIFT(640, GA + 50, .5, 640, "bk2")], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:north,", "milo"), ("hop", "w:you,", "milo")],
      words=[("w:north,", "THE FAR NORTH", .7, .3, .6, "sun"), ("w:Arctic.", "THE ARCTIC", .7, .44, .55, "pill")]),
    S("arctic", WIDE, "Hello, reindeer. I'll stay right here, nice and quiet, while you eat your lunch.", who="poppy", beat="solution", tag="Poppy says hello softly",
      cam2=(1000, 600, 1700), actors=WAIT, props=[LICH(LCX, GA + 30, .62), LICH(LMX, GA + 34, .55, "lc2"), DRIFT(640, GA + 50, .5, 640, "bk2"), RD(RDX, graze=True), RM(RMX, graze=True)],
      fx=[*LC_OPEN(), *LC_OPEN("lc2"), *UP("w:Hello,"), *EAR("w:reindeer.", 2), *DOWN("w:quiet,"), *MUNCH("w:eat", 4), *MUNCH(0.2, 13, "rm"), ("face", 0.02, "poppy", "happy"), ("nod", "w:Hello,", "poppy")],
      words=[("w:Hello,", "HELLO...", .3, .26, .7, "pill")]),
    # ------------------------------------------------------------ the song moment: Poppy SAYS the rhyme, then the tune on instruments
    S("arctic", (880, 640, 1500), RHYME, who="poppy", beat="solution", tag="the reindeer rhyme",
      cam2=(900, 640, 1440), actors=WAIT, hide=["milo"], props=[LICH(LCX, GA + 30, .62), RD(RDX, graze=True), DRIFT(640, GA + 50, .5, 640, "bk2")],
      fx=[*LC_OPEN(), *MUNCH(0.2, 15), *SCRAPE("w:Scrape,:1", 3), ("face", 0.02, "poppy", "happy"), ("nod", "w:strong,", "poppy"), ("nod", "w:too.", "poppy"), *EAR("w:Reindeer", 2)],
      words=[("w:Scrape,:1", "SCRAPE, SCRAPE!", .3, .2, .5, "pill"), ("w:Mama,", "ANTLERS TOO!", .3, .32, .5, "sun")]),
    S("arctic", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the reindeer tune", cam2=(1000, 580, 1700),
      actors=WAIT, props=[LICH(LCX, GA + 30, .62), LICH(LMX, GA + 34, .55, "lc2"), DRIFT(640, GA + 50, .5, 640, "bk2"), RD(RDX, graze=True), RM(RMX, graze=True)],
      fx=[*LC_OPEN(), *LC_OPEN("lc2"), *MUNCH(TB(1), 14), *MUNCH(TB(1), 14, "rm"), ("face", 0.02, "poppy", "happy"), ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("to", TB(0), "#{p}poppy", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Poppy bobs to the tune"),
          ("word", TB(0), "SCRAPE, SCRAPE!", {"x": 760, "y": 180, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "MUNCH, MUNCH!", .45, .26, .66, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: evening; the callback to the morning's walking branches
    S("arctic_eve", WIDE, "Now the sky turns pink and gold. The reindeer walk slowly on, side by side, over the snow.", trans="iris", beat="ending", tag="evening: the reindeer walk on",
      cam2=(1000, 560, 1760), actors=WAIT, props=[RD(1150, f=True), RM(1500, f=True)],
      fx=[("face", 0.02, "poppy", "happy"), *WALK("w:walk", 1000, 4.2), *WALK("w:walk", 900, 4.2, "rm", ""), LOOK("w:side", 4)],
      words=[("w:gold.", "PINK AND GOLD", .4, .26, .7, "sun")]),
    S("arctic_eve", (1300, 640, 1200), "The papa reindeer looks back, and gives Poppy a little nod of his big antlers.", beat="ending", tag="the papa reindeer nods",
      cam2=(1320, 640, 1100), actors=WAIT, hide=["poppy", "milo"], props=[RD(1560)],
      fx=[*EAR("w:looks", 2), ("to", "w:nod", "#{p}rd-up", {"rotation": -6, "svgOrigin": "-150 -300", "duration": .3, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the reindeer nods"), TAIL(0.4, 6)[0], *TAIL("w:antlers.", 4)],
      words=[("w:nod", "A LITTLE NOD!", .3, .26, .66, "sun")]),
    S("arctic_eve", MC("arctic_eve", 760, stage=WAIT), "This morning, we saw two branches walking on the snow. Now we know who was carrying them!", beat="ending", tag="Milo: now we know",
      actors=WAIT, hide=["poppy"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:know", "milo"), ("hop", "w:them!", "milo")],
      words=[("w:know", "NOW WE KNOW!", .7, .26, .7, "sun")]),
    S("arctic_eve", PC("arctic_eve", 900, -40, 30, stage=WAIT), "Goodnight, reindeer! Next time, I'll come softly, and wait by the little green patch.", who="poppy", beat="ending", tag="Poppy: goodnight, reindeer",
      actors=WAIT, hide=["milo"], fx=[("face", 0.02, "poppy", "happy"), ("nod", "w:Goodnight,", "poppy"), ("nod", "w:softly,", "poppy")],
      words=[("w:Goodnight,", "GOODNIGHT!", .3, .24, .7, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our snowy day?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:day?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("arctic", (RDX - 60, 620, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=WAIT, hide=["poppy", "milo"],
                  props=[LICH(LCX, GA + 30, .62), RD(RDX, graze=n % 2 == 0)],
                  fx=[*LC_OPEN(), *(MUNCH(0.2, 9) if n % 2 == 0 else EAR(0.4, 3)), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("arctic", (RDX - 100, 700, 1000), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=WAIT, hide=["poppy", "milo"],
                  cam2=(RDX - 100, 700, 940), props=[LICH(LCX, GA + 30, .62), RD(RDX, graze=n % 2 == 1)],
                  fx=[*LC_OPEN(), *(SCRAPE(0.3, 4) if n % 2 == 1 else EAR(0.3, 3))],
                  words=[(f"w:{line.split()[0]}", word, .3, .24, .8, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("arctic_eve", WIDE, "What a gentle, snowy day. Thank you, Poppy, for waiting so quietly!", beat="ending", tag="goodbye friends",
      cam2=(900, 600, 1700), actors=WAIT, props=[DRIFT(640, GA + 50, .5, 640, "bk2")],
      fx=[("face", 0.02, "poppy", "happy"), ("hop", "w:Thank", "milo"), ("nod", "w:quietly!", "poppy")],
      words=[("w:Thank", "THANK YOU, POPPY!", .5, .26, .66, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro
    S("zoo_eve", (1180, 400, 1000), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 410, 1100),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: big antlers sticking up over a snowdrift, Poppy peeking; 1-2 words, none of the title's words, no watermark
THUMBS = {
    "za_ep59": {"place": "arctic", "cam": (1240, 640, 1100), "actors": [("bear", 780, GA, .66, False)],
                "props": [(lambda q: A.antup(q, 1.0), 1360, BT + 6, .62), (lambda q: A51.bank(q, 900), BX, GA + 6, 1.0)],
                "words": [("WALKING TREES?", 960, 160, 130, "sun", -4)]},
}
