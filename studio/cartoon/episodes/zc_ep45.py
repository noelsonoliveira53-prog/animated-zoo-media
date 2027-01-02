"""zc_ep45: "Are All Zebra Stripes the Same?" - a cartoon fact lesson (2D, Savanna week: Tumble the baby elephant and a herd of zebras;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise: two zebras nose to nose: "Are all zebra stripes the same?", SAME / DIFFERENT signs
inside the first 20 s. Milo says his name once after the hook; the main intro right after the hook and again as the last four shots, both
entering on a cut; Milo's like-and-subscribe goodbye right before the closing intro, the goodbye before it without "Bye-bye". Three parts
("the zebras' three stripe secrets"), each cut whole into one Short:
1. every zebra has its very own stripes: no two zebras have the same stripes, just like fingerprints (spot-the-difference board, your
   own fingertip),
2. a baby zebra, a foal, learns its mama's stripes: its stripes are brown and white at first; it learns its mama's stripe pattern to stay
   close to her, and knows her by her stripes, her smell and her voice (a find-mama game: which zebra has the stripes the foal remembers?),
3. zebras live together in a herd: family groups of a dad, mamas and their foals; they eat grass together and keep each other clean.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro. Tumble and the zebras have no voices (as in za_ep47). The
adventure za_ep47 (Whose Stripes Are in the Tall Grass?) said "every zebra has its very own stripes" and "zebras live in a herd" inside a
story: this lesson is the build plan's Savanna-week lesson on the stripes, and adds the spot-the-difference board, the fingertip, the foal's
brown stripes, how a foal knows its mama, the family group and the grooming.

FACTS, read at the source on Dec 14 2026, about 2:05-2:15 AM ET (pages read by the session's page reader after a web search returned the URLs;
quoted verbatim, each under 125 characters; all loaded as full text, AWF / Ranger Rick / Live Science as the reader's stored copies):
 [SDZ]  San Diego Zoo Wildlife Alliance, Zebra (animals.sandiegozoo.org/animals/zebra): "Each zebra has a unique stripe pattern-no two are alike.";
   "Foals must recognize their mother from birth to survive. A foal learns its mother's stripe pattern to stay close to her.";
   "Zebra foals have soft, fuzzy fur, and their stripes are usually brown and white at first.";  "Plains and mountain zebras are social herd
   animals, living in family groups with a stallion, several mares, and their offspring.";  "Zebras also reinforce their bonds by grooming each other."
 [AWF]  African Wildlife Foundation, Zebra stripes are on the line (stored copy of Dec 13 2026): "It's the pattern of stripes, vocalization, and
   scent that a baby zebra imprints on and uses to recognize their mother.";  "they're born with brown streaks that darken to black with age."
 [NG]   National Geographic, Plains zebra: "Each animal's stripes are as unique as fingerprints-no two are exactly alike";  "Zebras are social
   animals that spend time in herds.";  "They live in small family groups consisting of a male (stallion), several females, and their young.";
   "They graze together, primarily on grass, and even groom one another."
 [CZS]  Cleveland Zoo Society, Truth or Tail: "Just like human fingerprints, no two zebra stripes are the same"
 [RR]   Ranger Rick, 8 fantastic zebra facts: "Their stripes are like fingerprints-no two zebras have the same pattern.";  "A baby zebra (foal)";
   "Zebras also keep each other clean, nibbling the dirt and pests from one another's coats."
 [AUK]  Auckland Zoo, Zebra: "No two zebras are the same: the stripe patterns are unique to each animal, like a human fingerprint."
 [LS]   Live Science, Zebra facts: "Just as no two human fingerprints are alike, no two zebras have the same stripe pattern.";  "Another habit of
   zebras is mutual grooming, which they do to strengthen their bonds with each other."
 NOT READ: kids.sandiegozoo.org/animals/zebra redirected to another site and was not read; nothing is taken from it.
 Said as: every zebra has its very own stripes, no two zebras have the same stripes [SDZ, NG, CZS, RR, AUK, LS]; just like fingerprints [NG, CZS,
 RR, AUK, LS]; a baby zebra is called a foal [RR]; a foal's stripes are brown and white at first [SDZ], they get darker as it grows [AWF]; the
 foal learns its mama's stripes, to stay close to her [SDZ]; it knows its mama by her stripes, her smell and her voice [AWF]; zebras live
 together in a group called a herd [NG, SDZ]; a herd is made of families: a dad, some mamas and their foals [NG, SDZ]; they eat grass
 together [NG]; they keep each other clean, nibbling each other's coats [RR, NG]; it helps them stay good friends (the film's words for
 "reinforce their bonds" [SDZ, LS]).
 Read but NOT said: why zebras have stripes (flies, predators: the pages give ideas, not one answer, and predators stay out), that foals stand
 or run soon after birth, how many zebras a herd has, mud baths, kinds of zebra. Each zebra in the film has stripes drawn as its own
 (art_zc_ep45: four patterns and the foal's brown stripes); the "split stripe" is the film's way to show one zebra's own pattern.
 Kid safety: nobody is hurt, lost, scared or stuck; the foal is never lost (it stands beside the herd and looks for mama's stripes as a game);
 nobody chases or touches the zebras; the copy-me moves are on the spot: look at your fingertip, sniff like a foal, wave to your friends.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_zc_ep11                # the zebra rig, the sandy path (read only)
import art_za_ep21                # acacia, waterhole (read only)
import art_za_ep47                # tallgrass (read only)
import art_zc_ep45 as A           # zebA..zebD, foal, the cards, memo
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep44: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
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


EP = {"id": "zc_ep45", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Are All Zebra Stripes the Same?", "thumb_text": "TWINS?", "series": "Animal Facts with Milo",
      "description": ("Are all zebra stripes the same? Two zebras stand nose to nose... look closely! Find out the zebras' three stripe secrets with "
                      "Milo the bluebird and Tumble the baby elephant: a gentle savanna animal lesson for ages 2-6, with answer signs, thinking "
                      "time, a spot-the-difference game, moves to copy and a quiz at the end.\n"
                      "Kids learn that every zebra has its very own stripes, just like fingerprints, so no two zebras are the same; that a "
                      "baby zebra, a foal, has brown and white stripes at first and learns its mama's stripes to stay close to her, and knows "
                      "her by her stripes, her smell and her voice; and that zebras live together in a herd of families, eat grass together "
                      "and keep each other clean.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Zebra); African Wildlife Foundation (Zebra stripes are on the "
                      "line); National Geographic (Plains zebra); Cleveland Zoo Society (No two zebra have the same stripe pattern); Ranger Rick "
                      "(8 fantastic zebra facts); Auckland Zoo (Zebra); Live Science (Zebra facts)."),
      "tags": ["are all zebra stripes the same", "zebra stripes for kids", "zebra facts for kids", "zebras for kids", "baby zebra foal",
               "zebra herd", "savanna animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Tumble the baby elephant", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
GND, GWH = 930, 925
ZS, FS = .5, .3                                                     # grown zebra and foal sizes
Z = lambda who, kind, x, y=GND, s=ZS, f=False: (who, kind, x, y, s, f)
TU = lambda x, y=GND, s=.5, f=False: ("tumble", "tumble", x, y, s, f)
STAGES = {
    "savanna": [TU(300), Z("za", "zebA", 760), Z("zb", "zebB", 1230, f=True)],                       # nose to nose
    "sandtrail": [Z("foal", "foal", 330, s=FS), Z("zb", "zebB", 640, f=True), Z("zc", "zebC", 1030, f=True), Z("za", "zebA", 1560, f=True)],   # find mama
    "acacia": [Z("foal", "foal", 860, s=FS), Z("za", "zebA", 1260, f=True)],                         # mama and her foal
    "waterhole": [TU(170, GWH, .45), Z("zd", "zebD", 620, GWH, .44), Z("za", "zebA", 960, GWH, .46), Z("foal", "foal", 1150, GWH, .27),
                  Z("zb", "zebB", 1460, GWH, .44, True), Z("zc", "zebC", 1720, GWH, .44, True)],                                      # the herd
    "tallgrass": [Z("zc", "zebC", 760), Z("zd", "zebD", 1220, f=True)],                                 # grooming
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def SHOWN(sel): return ("fromto", 0.02, sel, {"opacity": 1}, {"opacity": 1, "duration": .05}, "")
def HID(sel): return ("fromto", 0.02, sel, {"opacity": 0}, {"opacity": 0, "duration": .05}, "")
def ZT(at, who, n=3): return ("to", at, f"#{{p}}{who}-tail", {"rotation": 18, "svgOrigin": "-208 -390", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} swishes its tail")
def NECK(at, who, deg=14, d=.5, n=1): return ("to", at, f"#{{p}}{who}-neck", {"rotation": deg, "svgOrigin": "160 -400", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} bends its neck")
def MUNCH(at, who, n=4): return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "y": 8, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} munches")
def EAR(at, who, n=2): return ("to", at, f"#{{p}}{who}-ear", {"rotation": -16, "svgOrigin": "262 -630", "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, f"{who} flicks an ear")
def TFLAP(at, n=2): return ("to", at, "#{p}tumble-ear", {"rotation": -22, "svgOrigin": "250 -590", "duration": .17, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tumble flaps an ear")
def TRUNK(at, n=1): return ("to", at, "#{p}tumble-trunk", {"rotation": -60, "svgOrigin": "392 -430", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tumble lifts his trunk")

# ------------------------------------------------------------------ props
CARD = lambda fn, nm, s=1.0, x=960, y=560, px=960, py=600, ps=.54: prop(nm, fn, x, y, s, p=(px, py, ps))
STRIPES = lambda s=1.0, nm="sc", **k: CARD(A.stripecard, nm, s, **k)
PRINT = lambda s=1.0, nm="pc", **k: CARD(A.printcard, nm, s, **k)
BROWN = lambda s=1.0, nm="bc", **k: CARD(A.browncard, nm, s, **k)
KNOW = lambda s=1.0, nm="kc", **k: CARD(A.knowcard, nm, s, **k)
HERD = lambda s=1.0, nm="hc", **k: CARD(A.herdcard, nm, s, **k)
MEMO_T = lambda hid=True: prop("mm", A.memo, 470, 520, .9, hid, p=(470, 520, .9))           # over the foal on the sandy path
MEMO_A = lambda hid=True: prop("ma", A.memo, 760, 560, .8, hid, p=(800, 560, .8))           # over the foal at the acacia

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
HK = (995, 720, 900); HKP = (995, 650, 900); HKP2 = (995, 700, 1350)                  # the hook: two zebras nose to nose
HKQ = (995, 630, 1300); HKQP = (995, 600, 1500)
SW = (900, 620, 1920); SWP = (900, 600, 2600)                                         # savanna wide: Tumble and the two zebras
ZAC = C("savanna", "za", "all", 900, 0, -10); ZACP = WV("savanna", ["za"], floor=.74, top=.42, pad=.2)
ZAF = C("savanna", "za", "head", 620, 120, 30); ZAFP = (880, 760, 1050)
ZAQ = C("savanna", "za", "all", 1250, 0, -110); ZAQP = (ZACP[0], ZACP[1] - 30, round(ZACP[2] * 1.15))
TRW = (960, 620, 1920); TRWP = (980, 600, 2800)                                       # the sandy path: the foal and three zebras
TRF = (330, 820, 700); TRFP = (360, 760, 900)                                         # the foal close
FOQ = (520, 700, 1200); FOQP = (430, 700, 1300)
ACW = (1060, 725, 1300); ACWP = WV("acacia", ["foal", "za"], floor=.74, top=.42, pad=.12)    # mama and her foal
ACF = (1000, 760, 800); ACFP = (1080, 700, 1400)
WHW = (960, 640, 1920); WHWP = (1200, 560, 2700)                                      # the herd at the water hole
WHC = (1180, 720, 1150); WHCP = WV("waterhole", ["za", "foal", "zb"], floor=.74, top=.42, pad=.16)
WHQ = (1060, 620, 1700); WHQP = (1200, 580, 2600)
TGW = (990, 650, 1300); TGWP = WV("tallgrass", ["zc", "zd"], floor=.7, top=.42, pad=.16)   # grooming
TGF = (1000, 680, 800); TGFP = W(TGWP, 1.1)
BRD = (960, 560, 1700); BRDP = (960, 600, 1600); BRQ = (960, 600, 2000); BRQP = (960, 560, 1900)


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: two zebras nose to nose)
    S("savanna", HK, "Are all zebra stripes the same? Look! Two zebras, nose to nose!", q=True, tag="hook: nose to nose",
      pcam=HKP, cam2=W(HK, 1.1), pcam2=HKP2, hide=["tumble"],
      fx=[EAR(0.6, "za"), EAR("w:Look!", "zb"), ZT("w:Two", "za", 2), ZT("w:nose:2", "zb", 2)],
      words=[("w:same?", "?", .5, .26, 1.6, "sun", (.5, .32), 1.3)]),
    S("savanna", HKQ, "Do these two zebras have the same stripes, or different stripes?", q=True, tag="hook: same or different?", pause=3.2,
      pcam=HKQP, cam2=W(HKQ, 1.08), pcam2=W(HKQP, 1.05), hide=["tumble"],
      fx=[("signs", "w:same", ["SAME", "DIFFERENT"], 1, "wait:2.0"), ZT("wait:0.6", "za", 2)]),
    S("zoo_eve", say="Different! I'm Milo the bluebird. Let's look closely at zebra stripes!", q=True, tag="hook: Milo", fx=[("hop", "w:Different!", "milo"), ("hop", "w:look", "milo")],
      words=[("w:look", "LOOK!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("savanna", SW, "This is Tumble the baby elephant, with his zebra friends. Zebras have three stripe secrets. Let's find them!", q=True, tag="meet the zebras",
      pcam=SWP, cam2=W(SW, 1.04), pcam2=W(SWP, .96),
      fx=[TFLAP("w:Tumble", 2), TRUNK("w:friends."), ZT("w:zebra", "za", 2), ZT("w:three", "zb", 2)],
      words=[("w:three", "1, 2, 3!", .62, .26, .9, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: every zebra has its very own stripes
    S("savanna", ZAC, "Here is the first secret. Every zebra has its very own stripes!", part=1, q=True, tag="secret 1: its own stripes",
      pcam=V("savanna", "za", "head", 700, 0, 40), cam2=W(ZAC, .9), pcam2=W(ZACP, 1.04), hide=["tumble", "zb"],
      fx=[EAR("w:first", "za"), ZT("w:very", "za", 2)],
      words=[("w:stripes!", "ITS OWN!", .32, .3, .8, "sun", (.66, .3), .9)]),
    S("savanna", ZAQ, "Hmm. Do all zebras have the same stripes? Yes, or no?", part=1, q=True, tag="question 1-: yes or no", pause=3.2,
      pcam=V("savanna", "za", "head", 750, 0, 80), cam2=W(ZAQ, 1.08), pcam2=W(ZAQP, 1.05), hide=["tumble", "zb"],
      fx=[EAR(0.4, "za"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("savanna", (995, 690, 1100), "No! No two zebras have the same stripes. Look at this one, and that one!", part=1, tag="no two the same",
      pcam=(995, 650, 800), cam2=(995, 690, 1200), pcam2=(995, 700, 1350), hide=["tumble"],
      fx=[EAR("w:this", "za"), EAR("w:that", "zb"), ZT("w:that", "zb", 2)],
      words=[("w:two", "NOT THE SAME!", .5, .24, .7, "sun", (.5, .3), .7)]),
    S("paper", BRD, "Let's play spot the difference! Look at this zebra's stripes, and that zebra's stripes.", part=1, q=True, tag="board: spot the difference",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[STRIPES()],
      fx=[PULSE("w:this", "#{p}sc-a", 1.04, 1), PULSE("w:that", "#{p}sc-b", 1.04, 1)],
      words=[("w:spot", "SPOT IT!", .5, .24, .8, "sun", (.5, .3), .7)]),
    S("paper", BRQ, "Hmm. Are these stripes the same, or different?", part=1, q=True, tag="question 1a: same or different", pause=3.2,
      pcam=BRQP, cam2=W(BRQ, 1.04), pcam2=W(BRQP, 1.04), props=[STRIPES(.9, y=640, py=760, ps=.5)],
      fx=[PULSE(0.6, "#{p}sc-a", 1.03, 1), PULSE(1.4, "#{p}sc-b", 1.03, 1), ("signs", "w:same,", ["SAME", "DIFFERENT"], 1, "wait:2.0")]),
    S("paper", (720, 600, 1250), "Different! This zebra has a stripe that splits in two.", part=1, tag="the split stripe",
      pcam=(700, 600, 1100), cam2=(860, 580, 1600), pcam2=W(BRDP, 1.04), props=[STRIPES()],
      fx=[SHOW("w:stripe", "#{p}sc-ra", "a ring round the split stripe"), PULSE("w:splits", "#{p}sc-ra", 1.08, 2)],
      words=[("w:splits", "SPLIT!", .8, .72, .8, "sun", (.5, .3), .75)]),
    S("paper", (1200, 600, 1250), "And this zebra has one big, thick stripe!", part=1, tag="the thick stripe",
      pcam=(1220, 600, 1100), cam2=(1060, 580, 1600), pcam2=W(BRDP, 1.04), props=[STRIPES()],
      fx=[SHOWN("#{p}sc-ra"), SHOW("w:big,", "#{p}sc-rb", "a ring round the thick stripe"), PULSE("w:thick", "#{p}sc-rb", 1.08, 2)],
      words=[("w:thick", "THICK!", .26, .72, .8, "sun", (.5, .3), .75)]),
    S("sandtrail", (1090, 640, 1560), "Look at more zebras! Thick stripes, wavy stripes, a split stripe. All different!", part=1, tag="more zebras: all different",
      pcam=(620, 640, 1300), cam2=W((1090, 640, 1560), .97), pcam2=(1090, 640, 2700), hide=["foal"],
      fx=[PULSE("w:Thick", "#{p}zb-all", 1.04, 1, "50% 100%"), PULSE("w:wavy", "#{p}zc-all", 1.04, 1, "50% 100%"), PULSE("w:split", "#{p}za-all", 1.04, 1, "50% 100%"),
          ZT("w:different!", "zb", 2), ZT("w:different!", "za", 2)],
      words=[("w:All", "ALL DIFFERENT!", .5, .24, .7, "sun", (.5, .3), .65)]),
    S("paper_blue", BRD, "Zebra stripes are like fingerprints. No two are the same!", part=1, tag="board: like fingerprints",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[PRINT()],
      fx=[PULSE("w:Zebra", "#{p}pc-z", 1.05, 1), SHOW("w:fingerprints.", "#{p}pc-rf", "a ring round the fingertip"), PULSE("w:fingerprints.", "#{p}pc-f", 1.05, 1),
          SHOW("w:No", "#{p}pc-rz", "a ring round the stripes")]),
    S("zoo", say="Look at your fingertip! Can you see tiny lines? They are all your own!", part=1, q=True, tag="look at your fingertip", pause=2.8,
      fx=[("hop", "w:Look", "milo"), ("to", "w:tiny", "#{p}milo-body", {"scaleY": .94, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 1, "repeatDelay": .8}, "Milo peers closely"),
          ("face", "w:own!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:fingertip!", "YOUR FINGER!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo", 940)),
    S("paper_blue", BRQ, "Hmm. Who has stripes just like this zebra? Nobody, or everybody?", part=1, q=True, tag="question 1b: nobody or everybody", pause=3.2,
      pcam=BRQP, cam2=W(BRQ, 1.04), pcam2=W(BRQP, 1.04), props=[PRINT(.9, y=640, py=760, ps=.5)],
      fx=[PULSE(0.6, "#{p}pc-z", 1.04, 2), ("signs", "w:Nobody,", ["NOBODY", "EVERYBODY"], 0, "wait:2.0")]),
    S("savanna", ZAF, "Nobody! These stripes belong to this zebra, and only this zebra.", part=1, tag="nobody: only this zebra",
      pcam=ZAFP, cam2=W(ZAF, .94), pcam2=W(ZAFP, 1.06), hide=["tumble", "zb"], fx=[EAR("w:Nobody!", "za"), ZT("w:only", "za", 2)],
      words=[("w:only", "ONLY ME!", .8, .62, .85, "sun", (.5, .3), .8)]),
    S("savanna", SW, "Say it with me. Every zebra has its very own stripes!", part=1, q=True, tag="say it: its own stripes",
      pcam=SWP, cam2=W(SW, .95), pcam2=W(SWP, .95), fx=[TFLAP("w:Say", 2), ZT("w:Every", "za", 2), ZT("w:own", "zb", 2), TRUNK("w:stripes!")],
      words=[("w:Say", "SAY IT!", .62, .26, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", ZAQ, "Quick check! What is every zebra's very own? Its stripes, or a hat?", part=1, q=True, tag="question 1c", pause=3.2,
      pcam=ZAQP, cam2=W(ZAQ, 1.08), pcam2=W(ZAQP, 1.05), hide=["tumble", "zb"],
      fx=[EAR(0.4, "za"), ("signs", "w:stripes,", ["STRIPES", "HAT"], 0, "wait:2.0")]),
    S("savanna", SW, "Its stripes! Great job, friends!", part=1, tag="great job 1", pcam=SWP, cam2=W(SW, 1.04), pcam2=W(SWP, .96),
      fx=[("hop", "w:Great", "tumble"), TRUNK("w:Great"), ZT("w:job,", "za", 2), ZT("w:friends!", "zb", 2)],
      words=[("w:Great", "GREAT!", .62, .26, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the foal learns its mama's stripes
    S("acacia", ACW, "Here is the second secret. Meet a baby zebra, called a foal! The foal stays close to its mama.", part=2, q=True, tag="secret 2: a foal",
      pcam=V("acacia", "foal", "head", 700, 0, 40), cam2=W(ACW, .92), pcam2=W(ACWP, 1.04), hide=["tumble"],
      fx=[EAR("w:baby", "foal"), ZT("w:foal!", "foal", 2), ZT("w:mama.", "za", 2)],
      words=[("w:foal!", "A FOAL!", .4, .3, .9, "sun", (.5, .3), .8)]),
    S("acacia", ACF, "Hmm. What color are a baby zebra's stripes at first? Brown, or blue?", part=2, q=True, tag="question 2-: brown or blue", pause=3.2,
      pcam=V("acacia", "foal", "head", 760, 0, 80), cam2=W(ACF, 1.12), pcam2=W(ACFP, 1.05),
      fx=[EAR(0.4, "foal"), ("signs", "w:Brown,", ["BROWN", "BLUE"], 0, "wait:2.0")]),
    S("paper", BRD, "Brown! A foal's stripes are brown and white at first. They get darker as it grows.", part=2, tag="board: brown stripes",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[BROWN()],
      fx=[PULSE("w:brown", "#{p}bc-f", 1.05, 2), SHOW("w:darker", "#{p}bc-arrow", "an arrow: the foal grows"), PULSE("w:grows.", "#{p}bc-m", 1.04, 1)],
      words=[("w:brown", "BROWN!", .3, .26, .8, "sun", (.3, .3), .7), ("w:darker", "DARKER!", .78, .74, .8, "sun", (.72, .3), .7)]),
    S("acacia", ACW, "The foal learns its mama's stripes, so it can stay close to her.", part=2, tag="it learns mama's stripes",
      pcam=ACWP, cam2=W(ACW, .94), pcam2=W(ACWP, .95), props=[MEMO_A()],
      fx=[SHOW("w:learns", "#{p}ma", "the foal remembers mama's stripes"), PULSE("w:stripes,", "#{p}ma", 1.08, 2), ZT("w:close", "za", 2)],
      words=[("w:learns", "MAMA!", .78, .3, .9, "sun", (.5, .3), .8)]),
    S("sandtrail", TRW, "Let's help the foal find mama! Look for her stripes, the stripe that splits in two!", part=2, q=True, tag="find mama: three zebras",
      pcam=TRWP, cam2=W(TRW, 1.04), pcam2=W(TRWP, .97), props=[MEMO_T(False)],
      fx=[PULSE("w:find", "#{p}mm", 1.08, 1), EAR("w:stripes,", "zb"), EAR("w:stripe", "zc"), EAR("w:splits", "za"), PULSE("w:two!", "#{p}mm", 1.08, 2)],
      words=[("w:find", "FIND MAMA!", .5, .24, .8, "sun", (.5, .3), .7)]),
    S("sandtrail", (1160, 640, 1300), "Hmm. Which one is mama? The zebra with wavy stripes, or the zebra with the split stripe?", part=2, q=True, tag="question 2a: wavy or split", pause=3.2,
      pcam=(1225, 620, 1700), cam2=W((1160, 640, 1300), 1.08), pcam2=(1225, 640, 1800), hide=["foal", "zb"],
      fx=[EAR("w:wavy", "zc"), EAR("w:split", "za"), ("signs", "w:wavy", ["WAVY", "SPLIT"], 1, "wait:2.0")]),
    S("sandtrail", TRW, "The split stripe! The foal trots over to mama. There she is!", part=2, tag="there is mama",
      pcam=TRWP, cam2=W(TRW, 1.03), pcam2=W(TRWP, .97), props=[MEMO_T(False)],
      fx=[PULSE("w:split", "#{p}za-all", 1.03, 2, "50% 100%"), ("to", "w:trots", "#{p}mm", {"opacity": 0, "duration": .3}, ""),
          ("walk", "w:trots", "foal", 910, 2.2), ZT("w:is!", "za", 3)],
      words=[("w:mama!", "MAMA!", .76, .26, .9, "sun", (.75, .3), .8)]),
    S("paper_pink", BRD, "A foal knows its mama by her stripes, by her smell, and by her voice!", part=2, tag="board: stripes, smell, voice",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[KNOW()],
      fx=[PULSE("w:stripes,", "#{p}kc-s", 1.08, 2), PULSE("w:smell,", "#{p}kc-n", 1.08, 2), PULSE("w:voice!", "#{p}kc-waves", 1.15, 2)],
      words=[("w:stripes,", "STRIPES", .18, .74, .6, "sun", (.2, .68), .45), ("w:smell,", "SMELL", .5, .74, .6, "sun", (.49, .68), .45),
             ("w:voice!", "VOICE", .82, .74, .6, "sun", (.78, .68), .45)]),
    S("paper_pink", BRQ, "Hmm. How else does the foal know its mama? By her smell, or by her shoes?", part=2, q=True, tag="question 2b: smell or shoes", pause=3.2,
      pcam=BRQP, cam2=W(BRQ, 1.04), pcam2=W(BRQP, 1.04), props=[KNOW(.9, y=640, py=760, ps=.5)],
      fx=[PULSE(0.6, "#{p}kc-n", 1.05, 2), ("signs", "w:smell,", ["SMELL", "SHOES"], 0, "wait:2.0")]),
    S("zoo_eve", say="By her smell! Let's sniff like a little foal. Sniff, sniff, sniff!", part=2, q=True, tag="sniff like a foal", pause=2.8,
      fx=[("hop", "w:smell!", "milo"), ("to", "w:Sniff,:1", "#{p}milo", {"y": "-=10", "duration": .14, "yoyo": True, "repeat": 7}, "Milo sniffs"),
          ("face", "w:sniff!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sniff,:1", "SNIFF, SNIFF!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo_eve", 940)),
    S("acacia", ACF, "Mama and her foal, side by side. Nose to nose!", part=2, tag="mama and foal nose to nose",
      pcam=ACFP, cam2=W(ACF, 1.06), pcam2=W(ACFP, 1.06), move={"foal": (960, GND, FS)},
      fx=[NECK("w:Mama", "za", 22, .6, 1), EAR("w:side", "foal"), ZT("w:Nose", "foal", 2), ZT("w:nose!", "za", 2)],
      words=[("w:side", "SIDE BY SIDE!", .33, .28, .65, "sun", (.5, .3), .65)]),
    S("acacia", ACW, "Say it with me. The foal knows its mama!", part=2, q=True, tag="say it: the foal knows its mama",
      pcam=ACWP, cam2=W(ACW, .95), pcam2=W(ACWP, .95), fx=[EAR("w:Say", "foal"), ZT("w:knows", "za", 2), ZT("w:mama!", "foal", 2)],
      words=[("w:Say", "SAY IT!", .6, .26, 1.0, "sun", (.5, .3), .9)]),
    S("acacia", ACF, "Quick check! What color are a foal's stripes at first? Brown, or green?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=ACFP, cam2=W(ACF, 1.12), pcam2=W(ACFP, 1.05),
      fx=[EAR(0.4, "foal"), ("signs", "w:Brown,", ["BROWN", "GREEN"], 0, "wait:2.0")]),
    S("acacia", ACW, "Brown! Super, friends!", part=2, tag="super 2", pcam=ACWP, cam2=W(ACW, 1.04), pcam2=W(ACWP, .96),
      fx=[("hop", "w:Super,", "foal"), ZT("w:friends!", "za", 3)],
      words=[("w:Super,", "SUPER!", .5, .26, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: zebras live together in a herd
    S("waterhole", WHW, "Here is the third secret. Zebras live together, in a group called a herd!", part=3, q=True, tag="secret 3: a herd",
      pcam=V("waterhole", "za", "head", 760, 0, 40), cam2=W(WHW, 1.04), pcam2=W(WHWP, .97),
      fx=[ZT("w:third", "za", 2), ZT("w:together,", "zb", 2), ZT("w:group", "zc", 2), ZT("w:herd!", "zd", 2), TFLAP("w:herd!", 2)],
      words=[("w:herd!", "A HERD!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("waterhole", WHQ, "Hmm. Do zebras like to live all alone, or together?", part=3, q=True, tag="question 3-: alone or together", pause=3.2,
      pcam=WHCP, cam2=W(WHQ, 1.08), pcam2=W(WHQP, 1.0), hide=["tumble"],
      fx=[EAR(0.4, "za"), ("signs", "w:alone,", ["ALONE", "TOGETHER"], 1, "wait:2.0")]),
    S("waterhole", WHC, "Together! A herd is made of families: a daddy zebra, some mama zebras, and their foals.", part=3, tag="families: dad, mamas, foals",
      pcam=WHCP, cam2=W(WHC, .94), pcam2=W(WHCP, 1.06), hide=["tumble", "zd", "zc"],
      fx=[EAR("w:daddy", "zb"), EAR("w:mama", "za"), ZT("w:foals.", "foal", 3)],
      words=[("w:families", "FAMILIES!", .5, .24, .8, "sun", (.5, .3), .75)]),
    S("waterhole", (960, 640, 1920), "Let's count the zebras in this herd. One, two, three, four, five!", part=3, q=True, tag="count the herd",
      pcam=WHWP, cam2=(1000, 640, 1840), pcam2=W(WHWP, .97), hide=["tumble"],
      fx=[PULSE("w:One,", "#{p}zd-all", 1.04, 1, "50% 100%"), PULSE("w:two,", "#{p}za-all", 1.04, 1, "50% 100%"), PULSE("w:three,", "#{p}foal-all", 1.06, 1, "50% 100%"),
          PULSE("w:four,", "#{p}zb-all", 1.04, 1, "50% 100%"), PULSE("w:five!", "#{p}zc-all", 1.04, 1, "50% 100%")],
      words=[("w:One,", "1", .35, .33, .8, "sun", (.15, .4), .5), ("w:two,", "2", .52, .33, .8, "sun", (.37, .4), .5), ("w:three,", "3", .61, .4, .7, "sun", (.48, .46), .45),
             ("w:four,", "4", .74, .33, .8, "sun", (.645, .4), .5), ("w:five!", "5", .87, .33, .8, "sun", (.82, .4), .5)]),
    S("tallgrass", TGW, "Zebras help each other stay clean. They gently nibble each other's coats!", part=3, tag="they groom each other",
      pcam=TGWP, cam2=W(TGW, .94), pcam2=W(TGWP, 1.04),
      fx=[NECK("w:help", "zc", 20, .5, 2), NECK("w:nibble", "zd", 20, .5, 2), MUNCH("w:nibble", "zc", 3), MUNCH("w:coats!", "zd", 3)],
      words=[("w:clean.", "SO CLEAN!", .5, .24, .85, "sun", (.5, .3), .75)]),
    S("tallgrass", TGF, "Hmm. Do zebras help each other keep clean? Yes, or no?", part=3, q=True, tag="question 3a: yes or no", pause=3.2,
      pcam=TGFP, cam2=W(TGF, 1.12), pcam2=W(TGFP, 1.06),
      fx=[EAR(0.4, "zc"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("tallgrass", TGW, "Yes! Nibble, nibble. It helps them stay good friends.", part=3, tag="yes: good friends",
      pcam=TGWP, cam2=W(TGW, 1.04), pcam2=W(TGWP, 1.04),
      fx=[NECK("w:Nibble,", "zc", 20, .45, 2), MUNCH("w:nibble.", "zd", 3), ZT("w:friends.", "zc", 2), ZT("w:friends.", "zd", 2)],
      words=[("w:friends.", "FRIENDS!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("waterhole", WHW, "Each family stays together, inside the big herd. Tumble says hello, with his trunk!", part=3, tag="families stay together; Tumble says hello",
      pcam=WHWP, cam2=W(WHW, 1.04), pcam2=(300, 680, 1150), hide=["zd"],
      fx=[PULSE("w:family", "#{p}za-all", 1.04, 1, "50% 100%"), PULSE("w:family", "#{p}foal-all", 1.06, 1, "50% 100%"), ZT("w:herd.", "zb", 2), ZT("w:herd.", "zc", 2),
          TRUNK("w:hello,", 2), TFLAP("w:trunk!", 2)],
      words=[("w:hello,", "HELLO!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("zoo", say="Let's be a happy herd! Stand up tall, and wave to your friends!", part=3, q=True, tag="wave like a herd", pause=2.8,
      fx=[("hop", "w:happy", "milo"), ("to", "w:wave", "#{p}milo", {"rotation": 8, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 7}, "Milo waves"),
          ("face", "w:friends!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:wave", "WAVE!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("waterhole", WHC, "And look! The herd eats grass together. Munch, munch, munch!", part=3, tag="they eat grass together",
      pcam=WHCP, cam2=W(WHC, 1.04), pcam2=W(WHCP, .96), hide=["tumble", "zd", "zc"],
      fx=[NECK("w:eats", "za", 26, .6, 2), NECK("w:grass", "zb", 26, .6, 2), MUNCH("w:Munch,:1", "za", 4), MUNCH("w:Munch,:1", "zb", 4), ZT("w:together.", "foal", 2)],
      words=[("w:grass", "MUNCH!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("waterhole", WHQ, "Hmm. What do zebras eat together? Grass, or pizza?", part=3, q=True, tag="question 3b: grass or pizza", pause=3.2,
      pcam=WHQP, cam2=W(WHQ, 1.06), pcam2=W(WHQP, 1.05), hide=["tumble"],
      fx=[ZT(0.4, "za", 2), ("signs", "w:Grass,", ["GRASS", "PIZZA"], 0, "wait:2.0")]),
    S("waterhole", WHW, "Grass! Say it with me. Zebras live together, in a herd!", part=3, q=True, tag="say it: a herd",
      pcam=WHWP, cam2=W(WHW, 1.04), pcam2=W(WHWP, .97), fx=[TFLAP("w:Say", 2), ZT("w:Zebras", "za", 2), ZT("w:together,", "zb", 2), ZT("w:herd!", "zc", 2)],
      words=[("w:Say", "SAY IT!", .5, .26, 1.0, "sun", (.5, .3), .9)]),
    S("waterhole", WHQ, "Quick check! What do we call a group of zebras? A herd, or a nest?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=WHQP, cam2=W(WHQ, 1.06), pcam2=W(WHQP, 1.05), hide=["tumble"],
      fx=[ZT(0.4, "zb", 2), ("signs", "w:herd,", ["HERD", "NEST"], 0, "wait:2.0")]),
    S("waterhole", WHW, "A herd! Hooray for the zebras!", part=3, tag="hooray for the zebras", pcam=WHWP, cam2=W(WHW, 1.04), pcam2=W(WHWP, .97),
      fx=[("hop", "w:Hooray", "tumble"), TRUNK("w:Hooray"), ("hop", "w:zebras!", "foal"), ZT("w:zebras!", "za", 3), ZT("w:zebras!", "zc", 3)],
      words=[("w:Hooray", "HOORAY!", .5, .26, 1.1, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "Their very own stripes, a foal that knows its mama, and a herd of friends! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:stripes,", "milo"), ("hop", "w:herd", "milo"), ("hop", "w:quiz", "milo", 2)]),
    S("paper", BRQ, "Do two zebras ever have the very same stripes? Yes, or no?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[STRIPES(.9, y=640, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}sc-a", 1.03, 1), PULSE(1.2, "#{p}sc-b", 1.03, 1), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper", BRD, "No! Every zebra has its very own stripes.", part=4, tag="quiz 1: no", pcam=BRDP, cam2=W(BRD, 1.04), props=[STRIPES()],
      fx=[SHOW("w:No!", "#{p}sc-ra", "the ring"), SHOW("w:own", "#{p}sc-rb", "the ring")], words=[("w:own", "ITS OWN!", .5, .74, .8, "sun", (.5, .3), .7)]),
    S("paper_pink", BRQ, "How does a foal know its mama? By her stripes, or by her spots?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[KNOW(.9, y=640, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}kc-s", 1.06, 2), ("signs", "w:stripes,", ["STRIPES", "SPOTS"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "By her stripes! And her smell, and her voice.", part=4, tag="quiz 2: stripes", pcam=BRDP, cam2=W(BRD, 1.04), props=[KNOW()],
      fx=[PULSE("w:stripes!", "#{p}kc-s", 1.08, 2), PULSE("w:smell,", "#{p}kc-n", 1.08, 1), PULSE("w:voice.", "#{p}kc-waves", 1.15, 1)]),
    S("paper_blue", BRQ, "Where do zebras live? Together in a herd, or all alone?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[HERD(.9, y=640, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}hc", 1.03, 1), ("signs", "w:herd,", ["HERD", "ALONE"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Together in a herd! A big zebra family.", part=4, tag="quiz 3: a herd", pcam=BRDP, cam2=W(BRD, 1.04), props=[HERD()],
      fx=[PULSE("w:herd!", "#{p}hc-z4", 1.1, 2, "50% 100%"), PULSE("w:family.", "#{p}hc", 1.03, 1)], words=[("w:herd!", "TOGETHER!", .5, .2, .8, "sun", (.5, .3), .7)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Every zebra has its own stripes, a foal knows its mama, and zebras live in a herd. Now you know!", part=4, tag="recap",
      pcam=(960, 640, 2600), cam2=(960, 600, 1800),
      props=[STRIPES(.36, nm="r1", x=390, y=600, px=960, py=380, ps=.36), KNOW(.36, nm="r2", x=960, y=600, px=960, py=720, ps=.36),
             HERD(.36, nm="r3", x=1530, y=600, px=960, py=1060, ps=.36)],
      fx=[PULSE("w:Every", "#{p}r1", 1.08, 2), PULSE("w:foal", "#{p}r2", 1.08, 2), PULSE("w:herd.", "#{p}r3", 1.08, 2)],
      words=[("w:Every", "1", .2, .3, 1.0, "sun", (.18, .2), .9), ("w:foal", "2", .5, .3, 1.0, "sun", (.18, .5), .9), ("w:herd.", "3", .8, .3, 1.0, "sun", (.18, .78), .9)]),
    S("savanna", SW, "Thank you, zebras! See you soon, Tumble!", part=4, tag="goodbye friends", pcam=SWP, cam2=W(SW, 1.04),
      fx=[ZT("w:zebras!", "za", 2), ZT("w:zebras!", "zb", 2), TFLAP("w:Tumble!", 2), TRUNK("w:soon,")],
      words=[("w:soon,", "SEE YOU!", .62, .26, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep45_short1", "title": "Can You Spot the Different Stripes?", "band": ("SPOT THE", "STRIPES!"), "thumb_text": "FIND IT!", "part": 1,
     "extra_first": [S("paper", (720, 600, 1250), "Can you spot the different stripes? Look closely!", part=1, q=True, tag="hook: spot the stripes?",
                       pcam=(700, 600, 1000), pcam2=W(BRDP, 1.04), cam2=W((720, 600, 1250), .9), props=[STRIPES()],
                       fx=[PULSE("w:spot", "#{p}sc-a", 1.04, 1), PULSE("w:Look", "#{p}sc-b", 1.04, 1)],
                       words=[("w:stripes?", "?", .5, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep45_short2", "title": "How Does a Baby Zebra Find Its Mama?", "band": ("HOW DOES IT", "FIND MAMA?"), "thumb_text": "SNIFF!", "part": 2,
     "extra_first": [S("acacia", ACF, "How does a baby zebra find its mama? Watch!", part=2, q=True, tag="hook: find mama?",
                       pcam=ACFP, pcam2=W(ACFP, .92), cam2=W(ACF, .9), fx=[EAR(0.4, "foal"), ZT("w:Watch!", "foal", 2)],
                       words=[("w:mama?", "?", .5, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep45_short3", "title": "Why Do Zebras Stay Together?", "band": ("WHY STAY", "TOGETHER?"), "thumb_text": "HERD!", "part": 3,
     "extra_first": [S("waterhole", WHC, "Why do zebras stay together? Let's find out!", part=3, q=True, tag="hook: stay together?",
                       pcam=WHCP, pcam2=W(WHCP, .92), cam2=W(WHC, .9), hide=["tumble", "zd", "zc"], fx=[ZT(0.4, "za", 2), ZT("w:find", "zb", 2)],
                       words=[("w:together?", "?", .5, .3, 1.4, "sun", (.5, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep45": {"place": "savanna", "cam": (995, 560, 1100), "actors": [], "props": [(A.twins_thumb, 995, 700, .62)],
                "words": [("TWINS?", 960, 200, 150, "sun", -4)]},
    "zc_ep45_short1": {"place": "savanna", "cam": (995, 720, 1400), "actors": [("zebA", 790, 930, .5, False, ""), ("zebB", 1200, 930, .5, True, "")], "props": [],
                       "words": [("FIND IT!", 540, 1640, 150, "sun")]},
    "zc_ep45_short2": {"place": "acacia", "cam": (1080, 720, 1300), "actors": [("foal", 860, 930, .45, False, ""), ("zebA", 1290, 930, .5, True, "")], "props": [],
                       "words": [("SNIFF!", 540, 1640, 170, "sun")]},
    "zc_ep45_short3": {"place": "waterhole", "cam": (1090, 720, 1450), "actors": [("zebA", 850, 925, .5, False, ""), ("foal", 1060, 925, .3, False, ""), ("zebB", 1330, 925, .5, True, "")],
                       "props": [], "words": [("HERD!", 540, 1640, 170, "sun")]},
}
