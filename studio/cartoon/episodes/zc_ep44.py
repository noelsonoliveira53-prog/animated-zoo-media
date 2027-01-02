"""zc_ep44: "Why Is the Arctic Fox White in Winter?" - a cartoon fact lesson (2D, Arctic week: Poppy the polar bear cub and the Arctic fox;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise: a white snowy slope where two eyes and a little nose blink: "Why is the Arctic fox
white in winter?", answer signs inside the first 20 s. Milo says his name once after the hook; the main intro right after the hook and again
as the last four shots, both entering on a cut; Milo's like-and-subscribe goodbye right before the closing intro, the goodbye before it without
"Bye-bye". Three parts ("the fox's three coat secrets"), each cut whole into one Short:
1. white in winter: in winter the Arctic fox has a thick white coat; the white coat helps it blend in with the snow, so it is hard to see; on
   the brown ground the same white fox is easy to see (the board's picture),
2. brown or grey in summer: when the seasons change the coat turns brown or grey, to match the rocks, soil and plants around it; in summer the
   fox sheds some of its fur and its coat is much less thick; its color depends on the time of year,
3. the bushy tail: the fox wraps its long, fluffy tail around its body to sleep, like a blanket; the tail protects its nose from the cold;
   its feet have thick fur, like built-in snow boots.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro. Poppy and the fox have no voices (as in za_ep39). The
lesson zc_ep18 (Who Lives on the Ice?) showed the two coats in one part and the adventure za_ep39 the hide-and-seek in the snow: this lesson
is the build plan's Arctic-week lesson on the fox alone, and adds the board examples, the shedding, the tail blanket and the furry feet.

FACTS, read at the source on Dec 13 2026, about 1:50-2:05 PM ET (pages read by the session's page reader after a web search returned the URLs;
quoted verbatim, each under 125 characters; loaded fully except as noted):
 [CZ]  Columbus Zoo, Arctic fox: "The Arctic fox is known for its white winter coat, which helps it blend in with the snow.";  "In the summer, its
   fur changes to a grayish-brown color with a lighter belly to match the rocks, soil, and plants around it.";  "This fox has a thick, woolly
   coat that keeps it warm in extremely cold temperatures";  "During the warmer months, it sheds some of its undercoat, making its fur much
   less thick.";  "Its paws are covered in dense fur during winter".
 [NGK] National Geographic Kids, Arctic Fox (the reader's stored copy of Dec 12 2026): "Arctic foxes can be white, brown, or even blueish-gray.
   Its color depends on the time of year.";  "Their long, fluffy tails act like a blanket, keeping the fox warm when it wraps the tail around its
   body to sleep.";  "Their feet also have a layer of thick fur, like built-in snow boots."
 [NG]  National Geographic, Arctic Fox: "Arctic foxes have beautiful white (sometimes blue-gray) coats that act as very effective winter
   camouflage.";  "When the seasons change, the fox's coat turns as well, adopting a brown or gray appearance" ... "that provides cover among the
   summer tundra's rocks and plants.";  "But for an arctic fox the tail (or "brush") is especially useful as warm cover in cold weather."
 [AOP] Aquarium of the Pacific, Arctic Fox (the reader's stored copy of Dec 12 2026): "The Arctic fox's white winter coat blends into the
   snow.";  "A sleeping fox protects its nose from the cold by curling its bushy tail around its body."
 [IFAW] IFAW, Arctic foxes: "The fox actually sheds its coat during the summer";  "An Arctic fox can also use its fluffy tail as a blanket while
   it sleeps to maximise warmth and comfort.";  "Their feet are also covered in a dense layer of fur that acts as a natural snow boot".
 [DW]  Discover Wildlife, Arctic fox (published Sep 24 2026): "a thinner grey fur in the summer, and the iconic thicker white in the winter";
   "When sleeping they use their fluffy tail as a blanket, curling up tightly".
 [BZ]  Buffalo Zoo, Arctic Fox: "This species has a winter-white coat during the winter that turns brown on the upperparts during the summer."
 Not used: Zoo New England, Stone Zoo (the reader returned a summary of the article, not its text).
 Said as: in winter the Arctic fox has a thick, white coat [CZ, BZ, DW]; the white coat helps it blend in with the snow [CZ, AOP, NG], so it is
 hard to see (the film's picture of "very effective winter camouflage" [NG]); on brown ground the white fox is easy to see (the board's picture of
 the same camouflage); in summer its coat turns brown or grey [NG, CZ, BZ], to match the rocks and the plants around it [CZ, NG]; in summer it
 sheds some of its fur, little tufts of white fur come off [IFAW, CZ]; the summer fur is much less thick [CZ, DW]; its color changes with the
 time of year [NGK]; it wraps its long, fluffy tail around its body to sleep, like a blanket [NGK, IFAW, DW]; the tail keeps it warm [NGK, NG];
 the tail covers its nose, to keep it warm (the film's words for "protects its nose from the cold by curling its bushy tail around its body"
 [AOP]); its feet have thick fur, like snow boots [NGK, IFAW, CZ].
 Read but NOT said: predators and hiding from them (said only as "hard to see"), the blue-grey foxes (one sentence on NGK; the lesson shows the
 white and the grey-brown coat), the temperatures, the small ears, the month the winter coat grows (October, AOP), what it eats. The theme's
 "two black eyes and a black nose" is not said: no page read today gives their colour (the rig draws them dark, as zc_ep18 and za_ep39 do).
 Kid safety: nobody is hurt, lost, scared or stuck; the fox lies still in the snow as a game of hide-and-seek and is never chased; the copy-me
 moves are on the spot: curl up small and keep still, shake off your winter coat, wrap your arms around you. Spelling "color" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep10                # snowbottom, arctic_eve (and the bear's PT)
import art_zc_ep18 as A18         # the arcticfox rigs, fox_curl, fox_paw (read only)
import art_za_ep39 as A39         # foxlump (read only)
import art_zc_ep30 as A30         # drift (read only)
import art_zc_ep44 as A           # tundra, blendcard, seasoncard, tufts, blanketcard
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep42: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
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
            pf = (pf[0], max(.3, pf[1]))      # under the title band at the END camera (clamped before the conversion: Short 3 r5 had FLUFFY TAIL! pushed onto the head)
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep44", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Is the Arctic Fox White in Winter?", "thumb_text": "FIND ME!", "series": "Animal Facts with Milo",
      "description": ("Why is the Arctic fox white in winter? Two eyes and a little nose are blinking in the white snow... who is hiding there? "
                      "Find out the Arctic fox's three secrets with Milo the bluebird and Poppy the polar bear cub: a gentle Arctic animal lesson "
                      "for ages 2-6, with answer signs, thinking time, moves to copy and a quiz at the end.\n"
                      "Kids learn that the Arctic fox's thick white winter coat helps it blend in with the snow, so it is hard to see; that in "
                      "summer its coat turns brown or grey, to match the rocks and plants around it, and its fur gets much less thick; and that "
                      "it wraps its long, fluffy tail around its body like a blanket to sleep, and has thick fur on its feet, like snow boots.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nColumbus Zoo (Arctic fox); National Geographic Kids (Arctic Fox); National Geographic (Arctic "
                      "Fox); Aquarium of the Pacific (Arctic Fox); IFAW (Arctic foxes); Discover Wildlife (Arctic fox); Buffalo Zoo (Arctic Fox)."),
      "tags": ["why is the arctic fox white", "arctic fox for kids", "arctic fox facts for kids", "arctic fox winter coat", "arctic fox summer coat",
               "animal camouflage for kids", "arctic animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "polar bear cub", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
GB, GA, GE, GT = 935, 930, 915, 935           # where feet stand: snowbottom, arctic, arctic_eve, tundra
FS = .82                                       # the fox's size
PB = lambda x, y=GA, s=.6, f=False: ("poppy", "bear", x, y, s, f)
FX = lambda x, y=GA, s=FS, f=True, who="fox", kind="arcticfox": (who, kind, x, y, s, f)      # f=True: the fox faces left, to Poppy
STAGES = {
    "snowbottom": [FX(1180, GB)],
    "arctic": [PB(470), FX(1260)],
    "arctic_eve": [PB(430, GE), FX(1220, GE)],
    "tundra": [FX(1000, GT, who="fs", kind="arcticfox_summer"), FX(1000, GT, who="fw")],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

LX, LY = 1180, GB + 50                                                    # the fox curled up in the snow (snowbottom)
LUMP = lambda s=1.1: prop("lump", A39.foxlump, LX, LY, s, p=(LX, LY, s))
CURL = lambda s=.75: prop("cu", A.foxcurl, 1220, GE + 6, s, p=(1220, GE + 6, s))
TUFTS = lambda: prop("tf", A.tufts, 1010, 790, 1.2, p=(1010, 790, 1.2))
ROW = lambda: prop("tr", A.tuftrow, 220, 1010, 1.0, p=(380, 1010, .75))
BLEND = lambda s=1.0, nm="bd", x=960, y=560, px=960, py=600, ps=.54: prop(nm, A.blendcard, x, y, s, p=(px, py, ps))
SEASON = lambda s=1.0, nm="sn", x=960, y=560, px=960, py=600, ps=.54: prop(nm, A.seasoncard, x, y, s, p=(px, py, ps))
BLANK = lambda s=1.0, nm="bk", x=960, y=560, px=960, py=600, ps=.54: prop(nm, A.blanketcard, x, y, s, p=(px, py, ps))
PAW = lambda s=.95, nm="pw", x=960, y=650, px=960, py=640, ps=.72: prop(nm, A18.fox_paw, x, y, s, p=(px, py, ps))

NOFLICK = lambda who="fox": ("face", 0.05, who, "happy")       # a "face" fx turns the engine's idle ear flick off
LOOK = lambda at, a, who="fox": ("lookat", at, who, a)
def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def SHOWN(sel): return ("fromto", 0.02, sel, {"opacity": 1}, {"opacity": 1, "duration": .05}, "")
def TAIL(at, who="fox", n=3): return ("to", at, f"#{{p}}{who}-tail", {"rotation": 12, "svgOrigin": "-140 -160", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} swishes its bushy tail")
def PEEK(at, hold=.8): return ("to", at, "#{p}lump-face", {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "two eyes and a nose blink in the snow")
def FACE_ON(at): return ("to", at, "#{p}lump-face,#{p}lump-ears", {"opacity": 1, "duration": .2}, "two eyes, a nose and two ears show in the snow")
def WIG(at, n=3): return ("to", at, "#{p}lump-wig", {"x": 9, "duration": .12, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the snow wiggles")
def SHAKE(at, who="fox", n=4): return ("to", at, f"#{{p}}{who}-all", {"rotation": 4, "svgOrigin": "0 -150", "duration": .1, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} shakes its fur")
def CURLPULSE(at, n=2): return PULSE(at, "#{p}cu-tail", 1.06, n)
def SHED(at):        # the white coat fades and the grey-brown summer coat shows, little tufts of white fur drift away
    out = [("fromto", 0.02, "#{p}tf", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""),
           ("to", at, "#{p}tf", {"opacity": 1, "duration": .2}, "little tufts of white fur"),
           ("to", at, "#{p}fw_w", {"opacity": 0, "duration": 2.2, "delay": .3, "ease": "sine.inOut"}, "the white coat sheds: the summer coat shows")]
    for k in range(5):
        out.append(("to", at, f"#{{p}}tf-t{k}", {"x": -60 - 50 * k, "y": -120 - 40 * (k % 3), "opacity": 0, "duration": 2.0, "delay": .2 * k, "ease": "sine.out"}, ""))
    return out
GONE_W = ("fromto", 0.02, "#{p}fw_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, "")


# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
HK = (LX - 60, LY - 120, 1000); HKP = (LX, LY - 260, 1300)                              # the hook: the eyes in the snow
HKQ = (LX - 120, LY - 120, 1400); HKQP = (LX, LY - 312, 1300)                           # the hook question: room for the signs
SBW = (960, 600, 1920); SBWP = (950, 700, 1900)                                     # snowbottom wide
AW = (900, 620, 1920); AWP = (900, 600, 2500)                                           # arctic wide: Poppy and the fox
FOXC = C("arctic", "fox", "all", 1150, 0, -10); FOXCP = WV("arctic", ["fox"], floor=.74, top=.42, pad=.2)
FOXF = C("arctic", "fox", "head", 780, 40, 30); FOXFP = V("arctic", "fox", "head", 1150, 0, -60)
FOXQ = C("arctic", "fox", "all", 1500, -40, -110); FOXQP = (1290, 618, 1300)
TW = (980, 640, 1920); TWP = (980, 600, 2500)                                           # tundra wide
TC = C("tundra", "fs", "all", 1200, 0, -10); TCP = WV("tundra", ["fs"], floor=.74, top=.42, pad=.2)
TQ = C("tundra", "fs", "all", 1550, 0, -110); TQP = (1030, 623, 1300)
TF = C("tundra", "fs", "head", 800, 40, 30); TFP = V("tundra", "fs", "head", 1150, 0, -60)
EW = (900, 600, 1920); EWP = (850, 600, 2500)                                          # arctic_eve wide
EFC = C("arctic_eve", "fox", "all", 1150, 0, -10); EFCP = WV("arctic_eve", ["fox"], floor=.74, top=.42, pad=.2)
EFQ = C("arctic_eve", "fox", "all", 1500, -40, -110); EFQP = (1250, 603, 1300)
CUC = (1220, GE - 120, 1000); CUCP = (1220, GE - 300, 1750)                             # the fox curled up, close
CUQ = (1160, GE - 220, 1450); CUQP = (1220, 513, 1700)
BRD = (960, 560, 1700); BRDP = (960, 600, 1600); BRQ = (960, 600, 2000); BRQP = (960, 560, 1900)
PWC = (960, 600, 1600); PWP = (960, 640, 1500)


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: eyes and a nose blinking in the white snow)
    S("snowbottom", HK, "Why is the Arctic fox white in winter? Look! Two eyes, and a little nose, blinking in the snow!", q=True, tag="hook: eyes in the snow",
      pcam=HKP, cam2=W(HK, 1.1), pcam2=W(HKP, 1.08), hide=["fox"], props=[LUMP()],
      fx=[PEEK(0.8, .9), PEEK("w:Look!", .8), FACE_ON("w:blinking"), WIG("w:snow!", 2)],
      words=[("w:winter?", "?", .76, .3, 1.6, "sun", (.75, .32), 1.3)]),
    S("snowbottom", HKQ, "Who is hiding in the white snow? A fox, or a fish?", q=True, tag="hook: fox or fish?", pause=3.2,
      pcam=HKQP, cam2=W(HKQ, 1.08), pcam2=W(HKQP, 1.05), hide=["fox"], props=[LUMP()],
      fx=[SHOWN("#{p}lump-face"), SHOWN("#{p}lump-ears"), ("signs", "w:fox,", ["FOX", "FISH"], 0, "wait:2.0"), WIG("wait:0.6", 2)]),
    S("zoo_eve", say="A fox! I'm Milo the bluebird. Let's find out why it is white!", q=True, tag="hook: Milo", fx=[("hop", "w:fox!", "milo"), ("hop", "w:why", "milo")],
      words=[("w:why", "WHY?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("arctic", AW, "Here is Poppy the polar bear, and her friend, the Arctic fox. The fox has three secrets about its coat. Let's find them!", q=True, tag="meet the fox",
      pcam=AWP, cam2=W(AW, 1.04), pcam2=W(AWP, .96),
      fx=[NOFLICK(), ("face", 0.02, "poppy", "happy"), ("nod", "w:Poppy", "poppy"), ("hop", "w:friend,", "fox"), TAIL("w:three", "fox", 2)],
      words=[("w:three", "1, 2, 3!", .62, .26, .9, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: white in winter, to blend in with the snow
    S("arctic", FOXC, "Here is the first secret. In winter, the Arctic fox has a white coat. White, like the snow!", part=1, q=True, tag="secret 1: a white coat",
      pcam=V("arctic", "fox", "head", 800, 20, 40), cam2=W(FOXC, .9), pcam2=W(FOXCP, 1.04), hide=["poppy"],      # 9:16: from the face out to the whole fox (Short 1 render 1: 11.2 s with no visual change)
      fx=[NOFLICK(), LOOK("w:winter,", -8), TAIL("w:white", "fox", 2), LOOK("w:snow!", 10)],
      words=[("w:snow!", "WHITE!", .72, .3, 1.0, "sun", (.66, .3), .9)]),
    S("arctic", FOXQ, "Hmm. What color is the fox's winter coat? White, or orange?", part=1, q=True, tag="question 1-: white or orange", pause=3.2,
      pcam=V("arctic", "fox", "head", 850, 0, 80), cam2=W(FOXQ, 1.08), pcam2=W(FOXQP, 1.05), hide=["poppy"],      # 9:16 move (Short 1 render 2: 8.2 s)
      fx=[NOFLICK(), LOOK(0.4, -6), ("signs", "w:White,", ["WHITE", "ORANGE"], 0, "wait:2.0")]),
    S("arctic", FOXF, "White! A thick, woolly, white coat, all over.", part=1, tag="a thick white coat",
      pcam=FOXFP, cam2=W(FOXF, .94), pcam2=W(FOXFP, .95), hide=["poppy"],
      fx=[NOFLICK(), SHAKE("w:thick,", "fox", 3), LOOK("w:over.", -6)],
      words=[("w:woolly,", "SO THICK!", .76, .24, .9, "sun", (.5, .3), .8)]),
    S("snowbottom", SBW, "Now the fox lies down in the snow. The white coat helps it blend in with the snow. Where did it go?", part=1, tag="it blends in with the snow",
      pcam=SBWP, cam2=W(SBW, .96), pcam2=W(SBWP, .94), props=[LUMP()],
      fx=[("fromto", 0.02, "#{p}lump", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""),
          ("to", "w:lies", "#{p}fox_w", {"opacity": 0, "duration": .6}, "the fox lies down"), ("to", "w:lies", "#{p}lump", {"opacity": 1, "duration": .6}, "a white lump in the snow"),
          WIG("w:blend", 2)],
      words=[("w:blend", "BLEND IN!", .36, .3, .9, "sun", (.5, .3), .8)]),
    S("snowbottom", HKQ, "Hmm. Is the white fox easy to see in the snow, or hard to see?", part=1, q=True, tag="question 1a: easy or hard", pause=3.2,
      pcam=HKQP, cam2=W(HKQ, 1.08), pcam2=W(HKQP, 1.05), hide=["fox"], props=[LUMP()],
      fx=[WIG(0.6, 2), ("signs", "w:easy", ["EASY", "HARD"], 1, "wait:2.0")]),
    S("snowbottom", W(HK, .96), "Hard to see! White fox, white snow. Peekaboo!", part=1, tag="hard to see: peekaboo",
      pcam=HKP, cam2=W(HK, 1.06), pcam2=W(HKP, 1.04), hide=["fox"], props=[LUMP()],
      fx=[WIG("w:Hard", 2), FACE_ON("w:Peekaboo!")],
      words=[("w:snow.", "SO HARD!", .32, .3, .9, "sun", (.5, .3), .8)]),
    S("paper", BRD, "Look! On white snow, the white fox is hard to see. On brown ground, it is easy to see!", part=1, tag="board: snow and ground",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[BLEND()],
      fx=[PULSE("w:snow,", "#{p}bd-l", 1.03, 1), SHOW("w:hard", "#{p}bd-rl", "a ring round the fox in the snow"), PULSE("w:brown", "#{p}bd-r", 1.03, 1),
          SHOW("w:easy", "#{p}bd-rr", "a ring round the fox on the ground")],
      words=[("w:hard", "HARD!", .3, .24, .8, "sun", (.3, .3), .7), ("w:easy", "EASY!", .74, .24, .8, "sun", (.72, .3), .7)]),
    S("paper", BRQ, "Hmm. Where is the white fox hard to see? On the snow, or on the ground?", part=1, q=True, tag="question 1b: snow or ground", pause=3.2,
      pcam=BRQP, cam2=W(BRQ, 1.04), pcam2=W(BRQP, 1.04), props=[BLEND(.9, py=760, ps=.5)],
      fx=[PULSE(0.6, "#{p}bd-l", 1.03, 2), ("signs", "w:snow,", ["SNOW", "GROUND"], 0, "wait:2.0")]),
    S("paper", (720, 600, 1250), "On the snow! The white coat blends in with the white snow.", part=1, tag="on the snow: it blends in",
      pcam=BRDP, cam2=(860, 580, 1600), pcam2=W(BRDP, 1.04), props=[BLEND()],
      fx=[SHOWN("#{p}bd-rl"), PULSE("w:snow!", "#{p}bd-rl", 1.06, 2), PULSE("w:blends", "#{p}bd-l", 1.03, 1)],
      words=[("w:blends", "BLEND IN!", .8, .22, .8, "sun", (.5, .3), .75)]),
    S("zoo", say="Let's hide like a fox in the snow! Curl up small, and keep very still!", part=1, q=True, tag="curl up small", pause=2.8,
      fx=[("hop", "w:hide", "milo"), ("to", "w:Curl", "#{p}milo-body", {"scaleY": .86, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": 1.4}, "Milo curls up small"),
          ("face", "w:still!", "milo", "happy")],
      words=[("w:small,", "CURL UP!", .8, .3, .85, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("snowbottom", SBW, "Up it pops! Now the fox walks on the snow. White on white!", part=1, q=True, tag="white on white: walking",
      pcam=SBWP, cam2=W(SBW, 1.03), pcam2=W(SBWP, .95), props=[LUMP()],
      fx=[("fromto", 0.02, "#{p}fox_w", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("to", "w:pops!", "#{p}lump", {"opacity": 0, "duration": .3}, ""),
          ("to", "w:pops!", "#{p}fox_w", {"opacity": 1, "duration": .3}, "the fox pops up"), ("walk", "w:walks", "fox", -420, 2.4), TAIL("w:white:2", "fox", 2)],
      words=[("w:white:2", "WHITE ON WHITE!", .5, .24, .8, "sun", (.5, .3), .7)]),
    S("arctic", FOXC, "Say it with me. A white coat, in the white snow!", part=1, q=True, tag="say it: a white coat in the snow",
      pcam=FOXCP, cam2=W(FOXC, .94), pcam2=W(FOXCP, .95), hide=["poppy"], fx=[NOFLICK(), TAIL("w:coat,", "fox", 2), LOOK("w:snow!", 8)],
      words=[("w:Say", "SAY IT!", .72, .3, 1.0, "sun", (.5, .3), .9)]),
    S("arctic", FOXQ, "Quick check! What helps the fox blend in? Its white coat, or its ears?", part=1, q=True, tag="question 1c", pause=3.2,
      pcam=FOXQP, cam2=W(FOXQ, 1.08), pcam2=W(FOXQP, 1.05), hide=["poppy"],
      fx=[NOFLICK(), LOOK(0.4, -8), ("signs", "w:coat,", ["COAT", "EARS"], 0, "wait:2.0")]),
    S("arctic", AW, "Its white coat! Great job, friends!", part=1, tag="great job 1", pcam=AWP, cam2=W(AW, 1.04), pcam2=W(AWP, .96),
      fx=[NOFLICK(), ("face", 0.02, "poppy", "happy"), ("hop", "w:Great", "poppy"), ("hop", "w:Great", "fox"), TAIL("w:friends!", "fox", 2)],
      words=[("w:Great", "GREAT!", .62, .26, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: brown or grey in summer
    S("tundra", TW, "Here is the second secret. When summer comes, the snow melts away. And look at the fox!", part=2, q=True, tag="secret 2: summer comes",
      pcam=TWP, cam2=W(TW, .92), pcam2=W(TWP, .9), hide=["fw"], fx=[NOFLICK("fs"), LOOK("w:summer", -10, "fs"), TAIL("w:fox!", "fs", 2)],
      words=[("w:summer", "SUMMER!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("tundra", TQ, "Hmm. What color is the fox's coat in summer? Brown, or purple?", part=2, q=True, tag="question 2-: brown or purple", pause=3.2,
      pcam=TQP, cam2=W(TQ, 1.08), pcam2=W(TQP, 1.05), hide=["fw"],
      fx=[NOFLICK("fs"), LOOK(0.4, -6, "fs"), ("signs", "w:Brown,", ["BROWN", "PURPLE"], 0, "wait:2.0")]),
    S("tundra", TF, "Brown, or grey! In summer, its coat turns grey-brown.", part=2, tag="grey-brown in summer",
      pcam=TFP, cam2=W(TF, .94), pcam2=W(TFP, .95), hide=["fw"], fx=[NOFLICK("fs"), LOOK("w:grey!", 8, "fs"), TAIL("w:turns", "fs", 2)],
      words=[("w:grey-brown.", "GREY-BROWN!", .76, .2, .65, "sun", (.5, .3), .7)]),
    S("tundra", TC, "How? In summer, the fox sheds some of its thick fur. Little tufts of white fur come off!", part=2, tag="it sheds its winter fur",
      pcam=TCP, cam2=W(TC, .94), pcam2=W(TCP, .95), props=[TUFTS()],
      fx=[NOFLICK("fs"), NOFLICK("fw"), SHAKE("w:sheds", "fw", 3), SHAKE("w:sheds", "fs", 3), *SHED("w:Little")],
      words=[("w:sheds", "SHED!", .74, .3, 1.0, "sun", (.5, .3), .9)]),
    S("tundra", TQ, "Hmm. Is the summer coat thick, or thin?", part=2, q=True, tag="question 2a: thick or thin", pause=3.2,
      pcam=TQP, cam2=W(TQ, 1.08), pcam2=W(TQP, 1.05), hide=["fw"],
      fx=[NOFLICK("fs"), LOOK(0.4, -6, "fs"), ("signs", "w:thick,", ["THICK", "THIN"], 1, "wait:2.0")]),
    S("tundra", TF, "Thin! In summer, its fur is much less thick.", part=2, tag="thin summer fur",
      pcam=TFP, cam2=W(TF, .94), pcam2=W(TFP, .95), hide=["fw"], fx=[NOFLICK("fs"), SHAKE("w:Thin!", "fs", 3), LOOK("w:less", -8, "fs")],
      words=[("w:Thin!", "THIN FUR!", .78, .2, .75, "sun", (.5, .3), .8)]),
    S("paper_blue", BRD, "Look! White in winter. Grey-brown in summer. Its color depends on the time of year!", part=2, tag="board: winter and summer",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[SEASON()],
      fx=[PULSE("w:winter,", "#{p}sn-flake", 1.2, 2), PULSE("w:summer,", "#{p}sn-sun", 1.15, 2), SHOW("w:depends", "#{p}sn-arrow", "an arrow: winter to summer"),
          PULSE("w:year!", "#{p}sn-arrow", 1.15, 2)]),
    S("paper_blue", BRQ, "Hmm. When is the fox's coat white? In winter, or in summer?", part=2, q=True, tag="question 2b: winter or summer", pause=3.2,
      pcam=BRQP, cam2=W(BRQ, 1.04), pcam2=W(BRQP, 1.04), props=[SEASON(.9, py=760, ps=.5)],
      fx=[SHOWN("#{p}sn-arrow"), PULSE(0.6, "#{p}sn-w", 1.03, 2), ("signs", "w:winter,", ["WINTER", "SUMMER"], 0, "wait:2.0")]),
    S("paper_blue", (720, 600, 1250), "In winter! White in winter, and grey-brown in summer.", part=2, tag="white in winter",
      pcam=BRDP, cam2=(960, 580, 1700), pcam2=W(BRDP, 1.04), props=[SEASON()],
      fx=[SHOWN("#{p}sn-arrow"), PULSE("w:winter!", "#{p}sn-flake", 1.2, 2), PULSE("w:summer.", "#{p}sn-sun", 1.15, 2)],
      words=[("w:winter!", "WINTER!", .62, .24, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say="Let's change like a fox! Shake, shake, shake off your winter coat!", part=2, q=True, tag="shake off your winter coat", pause=2.8,
      fx=[("hop", "w:change", "milo"), ("to", "w:Shake,:1", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .12, "yoyo": True, "repeat": 11}, "Milo shakes"),
          ("face", "w:coat!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:Shake,:1", "SHAKE, SHAKE!", .8, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo_eve", 940)),
    S("tundra", TW, "Now the fox matches the rocks and the plants around it. Grey-brown, like the ground!", part=2, tag="it matches the rocks and plants",
      pcam=TWP, cam2=W(TW, 1.04), pcam2=W(TWP, .95), hide=["fw"],
      fx=[NOFLICK("fs"), LOOK("w:rocks,", 10, "fs"), LOOK("w:plants", -6, "fs"), TAIL("w:ground!", "fs", 2)],
      words=[("w:rocks,", "ROCKS!", .84, .3, .8, "sun", (.75, .42), .7), ("w:plants", "PLANTS!", .24, .62, .8, "sun", (.3, .42), .7)]),
    S("tundra", (640, 790, 1350), "Let's count the white tufts of fur. One, two, three!", part=2, q=True, tag="count the tufts of fur",
      pcam=(790, 700, 1980), cam2=W((640, 790, 1350), 1.04), pcam2=W((790, 700, 1980), 1.03), hide=["fw"], props=[ROW()],
      fx=[NOFLICK("fs"), LOOK(0.3, 14, "fs"), PULSE("w:One,", "#{p}tr-t0", 1.25, 1), PULSE("w:two,", "#{p}tr-t1", 1.25, 1), PULSE("w:three!", "#{p}tr-t2", 1.25, 1)],
      words=[("w:One,", "1", .189, .6, .8, "sun", (.132, .6), .7), ("w:two,", "2", .359, .6, .8, "sun", (.286, .6), .7), ("w:three!", "3", .53, .6, .8, "sun", (.441, .6), .7)]),
    S("tundra", TC, "Say it with me. Grey-brown in summer!", part=2, q=True, tag="say it: grey-brown in summer",
      pcam=TCP, cam2=W(TC, .94), pcam2=W(TCP, .95), hide=["fw"], fx=[NOFLICK("fs"), TAIL("w:summer!", "fs", 2)],
      words=[("w:Say", "SAY IT!", .72, .3, 1.0, "sun", (.5, .3), .9)]),
    S("tundra", TQ, "Quick check! What color is the fox in summer? Grey-brown, or white?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=TQP, cam2=W(TQ, 1.08), pcam2=W(TQP, 1.05), hide=["fw"],
      fx=[NOFLICK("fs"), LOOK(0.4, -6, "fs"), ("signs", "w:Grey-brown,", ["BROWN", "WHITE"], 0, "wait:2.0")]),
    S("tundra", TW, "Grey-brown! Super, friends!", part=2, tag="super 2", pcam=TWP, cam2=W(TW, 1.04), pcam2=W(TWP, .96), hide=["fw"],
      fx=[NOFLICK("fs"), ("hop", "w:Super,", "fs"), TAIL("w:friends!", "fs", 3)],
      words=[("w:Super,", "SUPER!", .5, .26, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: the bushy tail, like a blanket (and furry feet)
    S("arctic_eve", EFC, "Here is the third secret. It is bedtime in the snow. Look at the fox's long, fluffy tail!", part=3, q=True, tag="secret 3: the fluffy tail",
      pcam=V("arctic_eve", "fox", "tail", 820, 0, 60), cam2=W(EFC, .9), pcam2=W(EFCP, 1.04), hide=["poppy"],      # 9:16: from the tail out to the whole fox (Short 3 render 1: 14.2 s with no visual change)
      fx=[NOFLICK(), TAIL("w:Look", "fox", 3), PULSE("w:tail!", "#{p}fox-tail", 1.08, 2, "100% 50%")],
      words=[("w:tail!", "FLUFFY TAIL!", .66, .3, .8, "sun", (.6, .3), .7)]),
    S("arctic_eve", EFQ, "Hmm. At bedtime, is the fluffy tail like a blanket, or like a hat?", part=3, q=True, tag="question 3-: blanket or hat", pause=3.2,
      pcam=V("arctic_eve", "fox", "head", 850, 0, 80), cam2=W(EFQ, 1.08), pcam2=W(EFQP, 1.05), hide=["poppy"],
      fx=[NOFLICK(), TAIL(0.4, "fox", 2), ("signs", "w:blanket,", ["BLANKET", "HAT"], 0, "wait:2.0")]),
    S("arctic_eve", CUC, "Like a blanket! The fox curls up, and wraps its fluffy tail around its body, to sleep.", part=3, tag="it wraps its tail around to sleep",
      pcam=CUCP, cam2=W(CUC, .94), pcam2=W(CUCP, .95), hide=["poppy"], props=[CURL()],
      fx=[("fromto", 0.02, "#{p}cu", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""), ("to", "w:curls", "#{p}fox_w", {"opacity": 0, "duration": .5}, ""),
          ("to", "w:curls", "#{p}cu", {"opacity": 1, "duration": .5}, "the fox curls up"), CURLPULSE("w:wraps", 2)],
      words=[("w:wraps", "WRAP UP!", .3, .3, .9, "sun", (.5, .3), .8)]),
    S("arctic_eve", W(CUC, .94), "The tail covers its nose, and keeps its nose warm, in the cold.", part=3, tag="the tail keeps its nose warm",
      pcam=W(CUCP, .95), cam2=W(CUC, 1.02), pcam2=W(CUCP, 1.0), hide=["poppy", "fox"], props=[CURL()],
      fx=[CURLPULSE("w:covers", 1), CURLPULSE("w:warm,", 2)],
      words=[("w:nose,", "COZY NOSE!", .3, .3, .85, "sun", (.5, .3), .75)]),
    S("arctic_eve", CUQ, "Hmm. Does the tail keep the fox warm, or cold?", part=3, q=True, tag="question 3a: warm or cold", pause=3.2,
      pcam=CUQP, cam2=W(CUQ, 1.08), pcam2=W(CUQP, 1.05), hide=["poppy", "fox"], props=[CURL()],
      fx=[CURLPULSE(0.6, 2), ("signs", "w:warm,", ["WARM", "COLD"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "Warm! The long, fluffy tail is like a soft, warm blanket!", part=3, tag="board: the tail is like a blanket",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[BLANK()],
      fx=[PULSE("w:tail", "#{p}bk-fox-tail", 1.05, 2), SHOW("w:like", "#{p}bk-ring", "a ring round the tail"), PULSE("w:blanket!", "#{p}bk-bl", 1.08, 2)],
      words=[("w:blanket!", "A BLANKET!", .72, .74, .8, "sun", (.5, .74), .7)]),
    S("zoo", say="Let's curl up like a sleepy fox! Wrap your arms around you. So cozy!", part=3, q=True, tag="wrap up like a fox", pause=2.8,
      fx=[("hop", "w:curl", "milo"), ("to", "w:Wrap", "#{p}milo-body", {"scaleY": .9, "scaleX": 1.06, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": 1.2}, "Milo wraps up"),
          ("face", "w:cozy!", "milo", "happy"), ("hop", "wait:1.2", "milo")],
      words=[("w:Wrap", "WRAP UP!", .8, .3, .85, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("paper", PWC, "And look at its feet! The fox has thick fur on its feet, like warm snow boots!", part=3, tag="board: furry feet like snow boots",
      pcam=PWP, cam2=W(PWC, 1.04), pcam2=W(PWP, 1.04), props=[PAW()],
      fx=[PULSE("w:feet!", "#{p}pw-fur", 1.08, 2), PULSE("w:fur", "#{p}pw-fur", 1.08, 1), PULSE("w:boots!", "#{p}pw-boot", 1.08, 2)],
      words=[("w:boots!", "SNOW BOOTS!", .5, .2, .7, "sun", (.5, .3), .7)]),
    S("paper", W(PWC, 1.2), "Hmm. What are the fox's furry feet like? Snow boots, or flip-flops?", part=3, q=True, tag="question 3b: boots or flip-flops", pause=3.2,
      pcam=W(PWP, 1.2), cam2=W(PWC, 1.26), pcam2=W(PWP, 1.25), props=[PAW(.95, py=760, ps=.66)],
      fx=[PULSE(0.6, "#{p}pw-fur", 1.06, 2), ("signs", "w:Snow", ["BOOTS", "FLIP-FLOPS"], 0, "wait:2.0")]),
    S("arctic_eve", EFC, "Snow boots! Warm, furry feet, for walking in the snow.", part=3, tag="furry feet in the snow",
      pcam=(EFCP[0] - 90, EFCP[1] - 40, round(EFCP[2] * 1.15)), cam2=W(EFC, .94), pcam2=(EFCP[0] - 90, EFCP[1] - 40, round(EFCP[2] * 1.12)), hide=["poppy"], fx=[NOFLICK(), ("walk", "w:Warm,", "fox", -160, 1.5), TAIL("w:snow.", "fox", 2)],
      words=[("w:boots!", "FURRY FEET!", .66, .3, .8, "sun", (.5, .3), .7)]),
    S("arctic_eve", EFC, "Say it with me. A fluffy tail, like a blanket!", part=3, q=True, tag="say it: a tail like a blanket",
      pcam=EFCP, cam2=W(EFC, .94), pcam2=W(EFCP, .95), hide=["poppy"], fx=[NOFLICK(), TAIL("w:tail,", "fox", 3)],
      words=[("w:Say", "SAY IT!", .66, .3, 1.0, "sun", (.5, .3), .9)]),
    S("arctic_eve", EFQ, "Quick check! What keeps the sleeping fox warm? Its tail, or a snowball?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=EFQP, cam2=W(EFQ, 1.08), pcam2=W(EFQP, 1.05), hide=["poppy"],
      fx=[NOFLICK(), TAIL(0.4, "fox", 2), ("signs", "w:tail,", ["TAIL", "SNOWBALL"], 0, "wait:2.0")]),
    S("arctic_eve", EW, "Its fluffy tail! Hooray for the Arctic fox!", part=3, tag="hooray for the fox", pcam=EWP, cam2=W(EW, 1.04), pcam2=W(EWP, .96),
      fx=[NOFLICK(), ("face", 0.02, "poppy", "happy"), ("hop", "w:Hooray", "poppy"), ("hop", "w:Hooray", "fox"), TAIL("w:fox!", "fox", 3)],
      words=[("w:Hooray", "HOORAY!", .62, .26, 1.1, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "White in winter, grey-brown in summer, and a fluffy tail blanket! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", BRQ, "Why is the fox white in winter? To blend in with the snow, or to shine?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[BLEND(.9, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}bd-l", 1.03, 2), ("signs", "w:blend", ["BLEND IN", "SHINE"], 0, "wait:2.0")]),
    S("paper", BRD, "To blend in with the snow! So it is hard to see.", part=4, tag="quiz 1: blend in", pcam=BRDP, cam2=W(BRD, 1.04), props=[BLEND()],
      fx=[SHOW("w:blend", "#{p}bd-rl", "the ring"), PULSE("w:hard", "#{p}bd-l", 1.03, 2)], words=[("w:snow!", "BLEND IN!", .32, .2, .8, "sun", (.3, .3), .7)]),
    S("paper_blue", BRQ, "What color is the fox in summer? Grey-brown, or pink?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[SEASON(.9, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}sn-sun", 1.12, 2), ("signs", "w:Grey-brown,", ["BROWN", "PINK"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Grey-brown! Like the rocks and the ground.", part=4, tag="quiz 2: grey-brown", pcam=BRDP, cam2=W(BRD, 1.04), props=[SEASON()],
      fx=[SHOW("w:Grey-brown!", "#{p}sn-arrow", "the arrow"), PULSE("w:rocks", "#{p}sn-s", 1.03, 2)], words=[("w:Grey-brown!", "SUMMER!", .82, .42, .7, "sun", (.72, .74), .7)]),
    S("paper_pink", BRQ, "What does the fox wrap around itself to sleep? Its fluffy tail, or a leaf?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=BRQP, cam2=W(BRQ, 1.04),
      props=[BLANK(.9, py=760, ps=.5)], fx=[PULSE(0.6, "#{p}bk-fox-tail", 1.05, 2), ("signs", "w:tail,", ["TAIL", "LEAF"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "Its fluffy tail! Like a warm blanket.", part=4, tag="quiz 3: the tail", pcam=BRDP, cam2=W(BRD, 1.04), props=[BLANK()],
      fx=[SHOW("w:tail!", "#{p}bk-ring", "the ring"), PULSE("w:blanket.", "#{p}bk-bl", 1.08, 2)], words=[("w:tail!", "COZY!", .72, .74, .9, "sun", (.5, .74), .8)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "White to blend in with the snow, grey-brown in summer, and a fluffy tail to stay warm. Now you know why!", part=4, tag="recap",
      pcam=(960, 640, 2600), cam2=(960, 600, 1800),
      props=[BLEND(.36, nm="r1", x=390, y=600, px=960, py=380, ps=.36), SEASON(.36, nm="r2", x=960, y=600, px=960, py=720, ps=.36),
             BLANK(.36, nm="r3", x=1530, y=600, px=960, py=1060, ps=.36)],
      fx=[PULSE("w:White", "#{p}r1", 1.08, 2), PULSE("w:grey-brown", "#{p}r2", 1.08, 2), PULSE("w:tail", "#{p}r3", 1.08, 2)],
      words=[("w:White", "1", .2, .3, 1.0, "sun", (.18, .2), .9), ("w:grey-brown", "2", .5, .3, 1.0, "sun", (.18, .5), .9), ("w:tail", "3", .8, .3, 1.0, "sun", (.18, .78), .9)]),
    S("arctic", AW, "Thank you, Arctic fox! See you soon, Poppy!", part=4, tag="goodbye friends", pcam=AWP, cam2=W(AW, 1.04),
      fx=[NOFLICK(), ("face", 0.02, "poppy", "happy"), TAIL("w:fox!", "fox", 2), ("nod", "w:Poppy!", "poppy"), ("hop", "w:soon,", "fox")],
      words=[("w:soon,", "SEE YOU!", .62, .26, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] == "tundra" and "fw" not in _s["hide"] and not any(f[0] == "to" and "fw_w" in str(f[2]) for f in _s["fx"]): _s["hide"].append("fw")

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep44_short1", "title": "Can You Spot the White Fox in the Snow?", "band": ("CAN YOU SPOT", "THE FOX?"), "thumb_text": "PEEKABOO!", "part": 1,
     "extra_first": [S("snowbottom", HK, "Can you spot the fox in the white snow? Look closely!", part=1, q=True, tag="hook: spot the fox?",
                       pcam=HKP, pcam2=W(HKP, .92), cam2=W(HK, .9), hide=["fox"], props=[LUMP()], fx=[PEEK(0.6, .8), PEEK("w:Look", .9), WIG("w:closely!", 2)],
                       words=[("w:snow?", "?", .76, .3, 1.4, "sun", (.78, .34), 1.5)])]},
    {"id": "zc_ep44_short2", "title": "Why Does the Arctic Fox Turn Brown?", "band": ("WHY BROWN", "IN SUMMER?"), "thumb_text": "SUMMER!", "part": 2,
     "extra_first": [S("tundra", TF, "Why does the Arctic fox turn brown in summer? Look!", part=2, q=True, tag="hook: why brown?",
                       pcam=TFP, pcam2=W(TFP, .92), cam2=W(TF, .9), hide=["fw"], fx=[NOFLICK("fs"), LOOK(0.4, -8, "fs"), TAIL("w:Look!", "fs", 2)],
                       words=[("w:summer?", "?", .3, .3, 1.4, "sun", (.78, .34), 1.5)])]},
    {"id": "zc_ep44_short3", "title": "How Does the Arctic Fox Stay Warm?", "band": ("HOW DOES IT", "STAY WARM?"), "thumb_text": "COZY!", "part": 3,
     "extra_first": [S("arctic_eve", CUC, "How does the Arctic fox stay warm at bedtime? Watch!", part=3, q=True, tag="hook: stay warm?",
                       pcam=CUCP, pcam2=W(CUCP, .92), cam2=W(CUC, .9), hide=["poppy", "fox"], props=[CURL()], fx=[CURLPULSE("w:Watch!", 2)],
                       words=[("w:bedtime?", "?", .3, .3, 1.4, "sun", (.78, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep44": {"place": "snowbottom", "cam": (1100, 700, 1300), "actors": [("arcticfox", 1330, 1000, 1.7, True, "")], "props": [(A30.drift, 1480, 1160, 1.35)],
                "words": [("FIND ME!", 470, 250, 130, "sun", -4)]},
    "zc_ep44_short1": {"place": "snowbottom", "cam": (1250, 900, 1200), "actors": [], "props": [(A39.foxlump_thumb, 1270, 1080, 1.6)], "words": [("PEEKABOO!", 540, 1640, 140, "sun")]},
    "zc_ep44_short2": {"place": "tundra", "cam": (1110, 700, 1600), "actors": [("arcticfox_summer", 1060, 935, 1.3, True, "")], "props": [], "words": [("SUMMER!", 540, 1640, 160, "sun")]},
    "zc_ep44_short3": {"place": "paper_pink", "cam": (960, 560, 1400), "actors": [], "props": [(A.foxcurl, 960, 760, .95)], "words": [("COZY!", 540, 1640, 170, "sun")]},
}
