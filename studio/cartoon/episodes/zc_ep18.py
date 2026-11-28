"""zc_ep18: "Who Lives on the Ice?" - Arctic week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts", "VIRAL PACKAGING",
"MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on Poppy on the ice next to a penguin with
a question mark: "Who lives on the ice with Poppy? Is it a penguin?". Milo says his name after the hook; the main intro right after the hook and
again as the last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("Poppy's three neighbours"), each cut
whole into one Short, each opening on its own question with answer signs and thinking time:
1. a ringed seal: seals live in the Arctic, where there is sea ice; it comes up at a breathing hole in the ice; it keeps the hole open with
   its claws; it rests on the ice in the sun,
2. a walrus: walruses live in the Arctic too; its tusks are long teeth; the tusks help it pull itself out of the water onto the ice; its
   whiskers help it find food on the sea floor; mommy and daddy walruses both have tusks,
3. no penguins: penguins live in the far south, not in the Arctic (polar bears and penguins live far apart); the Arctic fox does live there:
   a white coat in winter, a grey-brown one in summer, thick fur on its feet like snow boots, a fluffy tail it wraps round itself like a blanket.
Quiz with the three neighbours, recap, goodbye, the like-and-subscribe line, the intro.

FACTS, read at the source on Nov 28 2026, about 1:35-1:45 PM ET (pages read by the session's page reader, sentences quoted verbatim):
 [NOAA] NOAA Fisheries, Ringed Seal (fisheries.noaa.gov/species/ringed-seal), verbatim for its first ~40k characters only:
   "Ringed seals are the smallest and most common Arctic seal."   (the rest of the page came back as a summary: nothing is used from that part)
 [ADFG] Alaska Department of Fish and Game, Wildlife Notebook: Ringed Seal (adfg.alaska.gov, PDF, read whole):
   "They are the most ice adapted of all seals and are distributed throughout the Arctic, wherever there is sea ice."
   "Ringed seals use their claws to maintain breathing holes"   "During this time they spend long periods hauled out on the ice “basking” in the sun."
 [PBS] PBS Nature, Walrus Fact Sheet: "Walruses live throughout the Arctic Ocean and sub-Arctic seas."   "Both males and females have tusks"
   "Walruses use their tusks for defense, dominance displays, and to help haul themselves out of the water."
   "Using their sensitive vibrissae (whiskers) to locate prey, walruses use their mouths to create strong suction"
 [SW] SeaWorld, Walrus: "To locate food, walruses use their vibrissae (whiskers)."   "both males and females possess large tusks."
   "The primary functions of the walruses' prominent tusks seem to be aiding in hauling out on ice and rocky shores"
 [WWF] WWF-Canada, Ten wildest facts about walrus: "Walrus tusks are in fact canine teeth that never stop growing."
   "to help haul themselves out of the water and onto sea ice"   "search the bottom with their highly sensitive whiskers or vibrissae"
 [CZ] Columbus Zoo, Arctic fox: "This species can be found throughout the Arctic"   "The Arctic fox is known for its white winter coat, which helps
   it blend in with the snow."   "In the summer, its fur changes to a grayish-brown color with a lighter belly"   "Its paws are covered in dense fur during winter"
 [NGK] National Geographic Kids, Arctic fox: "Arctic foxes live on the land and sea ice within the Arctic Circle."   "Their feet also have a layer
   of thick fur, like built-in snow boots."   "Their long, fluffy tails act like a blanket, keeping the fox warm when it wraps the tail around its body to sleep."
 [NG] National Geographic, Arctic and Antarctica wildlife myths explained: "One of the most common mistakes is that penguins live in the Arctic."
   "Some species, like polar bears, evolved to hunt and breed on the ever-shifting ice pack of the Arctic"
 [DW] Discover Wildlife, Why aren't there any penguins in the Arctic?: "penguins live only in the Southern Hemisphere" (it names one exception on the
   equator, the Galapagos penguin: so the script says "far, far away, in the south", not "only at the bottom of the world")
 [AE] Aurora Expeditions, Why are there no penguins in the Arctic?: "Penguins live in Antarctica, not the Arctic."   "For now, the only place you'll
   see penguins and polar bears together is in a documentary or a children's book!"
 Said as: a ringed seal lives in the Arctic, where there is ice [NOAA, ADFG]; it comes up at its breathing hole in the ice to breathe [ADFG
 "breathing holes"]; its claws keep the hole open [ADFG]; it rests on the ice in the sun [ADFG]; walruses live in the Arctic [PBS]; tusks are long
 teeth [WWF]; tusks help it pull itself out of the water onto the ice [PBS, SW, WWF]; whiskers help it find food on the sea floor [SW, PBS, WWF];
 mommy and daddy walruses both have tusks [PBS, SW]; penguins do not live in the Arctic [NG, AE]; penguins live far away in the south [DW, AE];
 polar bears and penguins live far apart [AE, NG]; the Arctic fox lives in the Arctic [CZ, NGK]; white coat in winter [CZ]; grey and brown in summer
 [CZ]; thick fur on its feet like snow boots [NGK, CZ]; its fluffy tail is like a blanket when it sleeps [NGK].
 Read but NOT said: seals' diving depth, how seals keep their pups, what polar bears or foxes eat or hunt (no hunting on screen), walrus weights,
 the 1936 penguins brought to Norway (AE), "the smallest seal".
 Kid safety: copy-me moves are a big breath in and out, scratching the air with your "claws", two fingers down like tusks, wiggling your nose,
 pointing to white and brown things, curling up small like a sleepy fox. Nobody hunts, is hurt, lost, crying or trapped; the seal and the walrus
 come and go from the water calmly; the crossed-out penguin is a picture on a board, not an animal sent away.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep10, art_za_ep11, art_zc_ep12
import art_zc_ep18 as A
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep18", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Who Lives on the Ice?", "thumb_text": "NO PENGUINS?!", "series": "Animal Facts with Milo",
      "description": ("Who lives on the ice with Poppy the polar bear cub? Milo the bluebird meets Poppy's three Arctic neighbours, and finds out if a penguin "
                      "is one of them! A gentle animal lesson for ages 2-6 with questions to answer, things to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that a ringed seal lives where there is sea ice, comes up at a breathing hole in the ice and keeps the hole open with its claws; "
                      "that a walrus uses its long tusks to pull itself out of the water onto the ice and its whiskers to find food on the sea floor; and that "
                      "penguins do not live in the Arctic, they live far away in the south, while the Arctic fox does: white in winter, grey and brown in summer, "
                      "with furry feet like snow boots and a tail like a blanket.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNOAA Fisheries (ringed seal); Alaska Department of Fish and Game (ringed seal); PBS Nature (walrus fact sheet); "
                      "SeaWorld (walrus); WWF-Canada (walrus facts); Columbus Zoo (Arctic fox); National Geographic Kids (Arctic fox); National Geographic "
                      "(Arctic and Antarctic wildlife myths); Discover Wildlife and Aurora Expeditions (why there are no penguins in the Arctic)."),
      "tags": ["who lives on the ice", "arctic animals for kids", "polar bear", "ringed seal", "walrus", "arctic fox", "do penguins live in the arctic",
               "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

STAGES = {
    "arctic": [("bear", "bear", 860, 930, .95), ("milo", "milo", 300, 520, .72, False, True)],
    "arctic_low": [("seal", "seal", 1010, 930, 1.0), ("milo", "milo", 300, 520, .72, False, True)],
    "snowbottom": [("wal", "walrus", 1040, 935, .9), ("milo", "milo", 300, 520, .72, False, True)],
    "arctic_eve": [("fox", "arcticfox", 1000, 930, 1.25), ("milo", "milo", 300, 520, .72, False, True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)],
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .25}, what)
def UP(at, sel="#{p}ho-head", d=.6): return ("to", at, sel, {"y": 0, "duration": d, "ease": "back.out(1.4)"}, "the seal's head comes up through the hole")
def DOWN(at, sel="#{p}ho-head", d=.6): return ("to", at, sel, {"y": 320, "duration": d, "ease": "power2.in"}, "the seal's head goes down under the water")
def SUNK(sel="#{p}ho-head"): return ("to", 0.0, sel, {"y": 320, "duration": .01}, "the seal is under the water")
def RIPPLE(at, n=2): return [SHOW(at, "#{p}ho-rip", "ripples on the water"), PULSE(at, "#{p}ho-rip", 1.12, n)]


# ------------------------------------------------------------------ props and cameras
HX, HY = 1300, 1010                                   # the breathing hole on the ice of "arctic" (Poppy stands at x 860)
HOLE = lambda sunk=False: prop("ho", A.ice_hole, HX, HY, 1.0, p=(HX, HY, 1.0))
PEN = lambda x=1520, s=.62, p=(1520, 940, .62): prop("pn", A.no_penguin, x, 940, s, p=p)
HC = (HX, HY - 90, 1000); HCP = (HX, HY - 110, 1300)            # close on the hole
BB = C("arctic", "bear", "all", 1500, 260, -60); BBP = WV("arctic", ["bear"], floor=.72, top=.44, pad=.3)
SL = C("arctic_low", "seal", "all", 1400, 0, -60); SLP = WV("arctic_low", ["seal"], floor=.66, top=.46, pad=.12)
SH = C("arctic_low", "seal", "head", 800, -40, 0); SHP = V("arctic_low", "seal", "head", 1300, 20, 60)
WB = C("snowbottom", "wal", "all", 1500, 0, -60); WBP = WV("snowbottom", ["wal"], floor=.72, top=.44, pad=.12)
WH = C("snowbottom", "wal", "head", 1100, -60, 90); WHP = V("snowbottom", "wal", "head", 1500, -120, 110)
FB = C("arctic_eve", "fox", "all", 1300, 0, -60); FBP = WV("arctic_eve", ["fox"], floor=.72, top=.46, pad=.12)
FH = C("arctic_eve", "fox", "head", 760, -40, 0); FHP = V("arctic_eve", "fox", "head", 1200, -120, 40)
CLAW = lambda: prop("cl", A.flipper_claws, 960, 720, .95, p=(960, 760, .85))
CLIMB = lambda: prop("tc", A.tusk_climb, 1040, 560, .9, p=(1100, 640, .8))
FACE = lambda: prop("wf", A.walrus_face, 960, 560, 1.0, p=(960, 680, .8))
WORLD = lambda: prop("wd", A.world_poles, 900, 520, .62, p=(960, 640, .62))
FLAKE = lambda x=1500, y=360, k=.9: prop("sf", A.snowflake, x, y, k, p=(x, y + 40, .5))
SUNI = lambda x=1500, y=360: prop("su", A.sun_icon, x, y, .9, p=(x, y + 40, .5))
PAW = lambda: prop("pw", A.fox_paw, 960, 600, .9, p=(960, 680, .72))
CURL = lambda: prop("fc", A.fox_curl, 960, 820, 1.3, p=(960, 820, 1.0))
CLIMB_UP = lambda at: ("to", at, "#{p}tc-w", {"y": 0, "duration": 1.2, "ease": "power2.inOut"}, "the walrus hooks its tusks on the ice and pulls itself up")
SEASON = [("fw", "arcticfox", 620, 820, 1.0), ("fs", "arcticfox_summer", 1340, 820, 1.0)]

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Poppy on the ice, a penguin with a question mark)
    S("arctic", BB, "Who lives on the ice with Poppy? Is it a penguin?", q=True, tag="hook: a penguin?", hide=["milo"], pcam=(1180, 600, 2300), cam2=W(BB, 1.05),
      props=[PEN()], fx=[("lookat", "w:Who", "bear", 6), PULSE("w:penguin?", "#{p}pn", 1.06, 2, "50% 100%")],
      words=[("w:Who", "WHO?", .2, .2, 1.2, "sun", (.3, .3), 1.0), ("e:penguin?", "?", .86, .18, 2.0, "sun", (.75, .32), 1.3)]),
    S("arctic", HC, "Splash! Something is in that hole in the ice. Who can it be?", q=True, tag="hook: the hole", hide=["milo", "bear"], pcam=HCP, cam2=W(HC, 1.06),
      props=[HOLE()], fx=[SUNK()] + RIPPLE("w:Splash!", 3), words=[("e:be?", "?", .78, .2, 2.0, "sun", (.7, .32), 1.3)]),
    S("arctic", say="I'm Milo the bluebird. Let's meet Poppy's neighbours!", q=True, tag="hook: Milo", hide=["bear"], fx=[("hop", "w:neighbours!", "milo")],
      words=[("w:meet", "LET'S MEET!", .8, .45, .9, "sun", (.5, .33), .8)], **dict(cam=C("arctic", "milo", "body", 900), pcam=V("arctic", "milo", "body", 1100, 0, -90))),
    *intro_shots(),
    S("arctic", BB, "Poppy has three neighbours on the ice. Let's meet them, one by one!", q=True, tag="three neighbours", trans="iris", hide=["milo"], pcam=BBP, cam2=W(BB, 1.05),
      fx=[("nod", "w:three", "bear")],
      words=[("w:three", "1", .3, .2, 1.1, "sun", (.3, .3), 1.0), ("w:ice.", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:one:1", "3", .7, .2, 1.1, "sun", (.7, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 1: the ringed seal
    S("arctic", HC, "Neighbour number one! Who comes up through this hole in the ice?", part=1, q=True, tag="neighbour 1", hide=["milo", "bear"], pcam=W(HCP, 1.3), pcam2=W(HCP, 1.12), cam2=W(HC, .95),
      props=[HOLE()], fx=[SUNK()] + RIPPLE("w:hole", 2), words=[("w:one!", "1", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:ice?", "?", .8, .2, 2.0, "sun", (.7, .32), 1.3)]),
    S("arctic", W(HC, 1.1), "Is it a fish? Or a seal?", part=1, q=True, tag="question 1a", pause=3.2, hide=["milo", "bear"], pcam=W(HCP, 1.05), pcam2=W(HCP, .9), cam2=W(HC, 1.0),
      props=[HOLE()], fx=[SUNK()] + RIPPLE("w:fish?", 2) + [("signs", "w:fish?", ["FISH", "SEAL"], 1, "wait:2.0")]),
    S("arctic", HC, "A seal! Hello, little seal!", part=1, tag="a seal!", hide=["milo", "bear"], pcam=HCP, cam2=W(HC, .94),
      props=[HOLE()], fx=[SUNK(), UP("w:seal!:1")] + RIPPLE("w:seal!:1", 2), words=[("w:Hello,", "SEAL!", .25, .2, 1.3, "sun", (.5, .3), 1.0)]),
    S("arctic_low", SL, "This is a ringed seal. Ringed seals live in the Arctic, where there is ice.", part=1, tag="ringed seal", hide=["milo"], pcam=SLP, cam2=W(SL, 1.05),
      fx=[("nod", "w:ringed:1", "seal"), ("nod", "w:Arctic,", "seal")], words=[("w:Arctic,", "ARCTIC!", .5, .16, 1.1, "sun", (.5, .3), .9)]),
    S("arctic_low", SH, "It is the most common seal in the Arctic!", part=1, tag="most common seal", hide=["milo"], pcam=SHP, cam2=W(SH, 1.06),
      fx=[("nod", "w:common", "seal")], words=[("w:common", "LOTS!", .3, .16, 1.2, "sun", (.5, .3), 1.0)]),
    S("arctic_low", W(SL, .9), "Can you see the rings on its back? Let's count three rings. One, two, three!", part=1, q=True, tag="count the rings", hide=["milo"], pcam=W(SLP, .95), cam2=W(SL, .86),
      fx=[PULSE("w:rings:1", "#{p}seal-all", 1.03, 1, "50% 100%")],
      words=[("w:One,", "1", .38, .44, 1.0, "sun", (.3, .5), 1.0), ("w:two,", "2", .47, .38, 1.0, "sun", (.5, .45), 1.0), ("w:three!", "3", .56, .43, 1.0, "sun", (.7, .5), 1.0)]),
    S("arctic", HC, "A seal swims under the ice. It comes up at its hole, to breathe!", part=1, tag="up to breathe", hide=["milo", "bear"], pcam=HCP, cam2=W(HC, 1.06),
      props=[HOLE()], fx=[DOWN(0.3), UP("w:comes")] + RIPPLE("w:comes", 2), words=[("w:breathe!", "BREATHE!", .25, .2, 1.0, "sun", (.5, .3), .85)]),
    S("arctic", HC, "This is its breathing hole.", part=1, tag="breathing hole", hide=["milo", "bear"], pcam=W(HCP, 1.04), cam2=W(HC, 1.1),
      props=[HOLE()], fx=[PULSE("w:breathing", "#{p}ho", 1.04, 1, "50% 50%")], words=[("w:hole.", "HOLE!", .25, .2, 1.2, "sun", (.5, .3), 1.0)]),
    S("arctic", W(HC, 1.06), "Down it goes, under the ice. And up it comes again! Peekaboo!", part=1, tag="peekaboo", hide=["milo", "bear"], pcam=W(HCP, 1.02), cam2=W(HC, .98),
      props=[HOLE()], fx=[DOWN("w:Down"), UP("w:up")] + RIPPLE("w:up", 2), words=[("w:Peekaboo!", "PEEKABOO!", .25, .2, .95, "sun", (.5, .3), .8)]),
    S("zoo", say="Take a big breath, like the seal. In, and out!", part=1, q=True, tag="big breath", pause=2.6, fx=[("hop", "w:In,", "milo"), ("hop", "w:out!", "milo")],
      words=[("w:In,", "IN!", .82, .3, 1.0, "sun", (.27, .36), .8), ("w:out!", "OUT!", .82, .45, 1.0, "sun", (.73, .36), .8)], **MILO("zoo", 940)),
    S("paper_blue", (960, 600, 1700), "How does the seal keep its hole open? With its strong claws!", part=1, q=True, tag="board: claws", pcam=(960, 660, 1800), cam2=(960, 610, 1600), props=[CLAW()],
      fx=[PULSE("w:claws!", "#{p}cl-fl", 1.04, 2, "50% 100%")], words=[("w:claws!", "CLAWS!", .8, .26, 1.0, "sun", (.75, .3), .9)]),
    S("paper", (960, 640, 1600), "Scratch, scratch! Its claws keep the hole open.", part=1, tag="board: scratch", pcam=(960, 700, 1700), cam2=(960, 660, 1500), props=[CLAW()],
      fx=[("to", "w:Scratch,:1", "#{p}cl-fl", {"y": 18, "duration": .2, "yoyo": True, "repeat": 3}, "the flipper scratches"), SHOW("w:scratch!", "#{p}cl-scr", "scratch lines in the ice")],
      words=[("w:Scratch,:1", "SCRATCH!", .8, .26, .9, "sun", (.75, .3), .8)]),
    S("zoo", say="Show me your claws! Scratch, scratch, scratch!", part=1, q=True, tag="show your claws", pause=2.4, fx=[("hop", "w:claws!", "milo"), ("hop", "w:scratch!", "milo")],
      words=[("w:Scratch,:1", "SCRATCH!", .82, .3, .8, "sun", (.5, .33), .75)], **MILO("zoo", 1300)),
    S("paper_blue", (960, 620, 1500), "Who keeps the hole open? The seal does, with its claws!", part=1, tag="board: who keeps it open", pcam=(960, 720, 1600), cam2=(960, 640, 1400), props=[CLAW()],
      fx=[SHOW(0.1, "#{p}cl-scr", "scratch lines"), PULSE("w:claws!", "#{p}cl-fl", 1.04, 2, "50% 100%")], words=[("w:seal", "THE SEAL!", .8, .22, .9, "sun", (.75, .3), .8)]),
    S("arctic_low", SL, "Sometimes the seal rests on the ice, in the warm sun.", part=1, tag="resting in the sun", hide=["milo"], pcam=SLP, cam2=W(SL, 1.06),
      fx=[("blinkslow", "w:rests", "seal", 2), ("nod", "w:sun.", "seal")], words=[("w:rests", "REST!", .5, .16, 1.2, "sun", (.5, .3), 1.0)]),
    S("zoo", say="Rest like the seal. Lie down, and stretch out long!", part=1, q=True, tag="rest like a seal", pause=2.6, fx=[("hop", "w:Rest", "milo"), ("hop", "w:long!", "milo")],
      words=[("w:stretch", "STRETCH!", .82, .3, .85, "sun", (.5, .33), .75)], **MILO("zoo", 940)),
    S("arctic_low", SH, "Say it with me. A seal lives where there is ice!", part=1, q=True, tag="say it: seal on the ice", hide=["milo"], pcam=SHP, cam2=W(SH, 1.06),
      fx=[("nod", "w:ice!", "seal")], words=[("w:Say", "SAY IT!", .3, .16, 1.1, "sun", (.5, .3), .9)]),
    S("arctic", W(HC, 1.12), "Quick check! Does a seal come up at its hole to breathe? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, hide=["milo", "bear"], pcam=W(HCP, 1.06), pcam2=W(HCP, .92), cam2=W(HC, 1.02),
      props=[HOLE()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic_low", SH, "Yes! Great job!", part=1, tag="great job 1", hide=["milo"], pcam=SHP, cam2=W(SH), fx=[("nod", "w:Great", "seal")],
      words=[("w:Great", "GREAT!", .3, .16, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the walrus
    S("snowbottom", WB, "Neighbour number two! Who has two long tusks?", part=2, q=True, tag="neighbour 2", trans="iris", hide=["milo"], pcam=WBP, pcam2=W(WBP, 1.04), cam2=W(WB, 1.05),
      fx=[PULSE("w:tusks?", "#{p}wal-tusks", 1.06, 2, "50% 0%")], words=[("w:two!", "2", .2, .16, 1.4, "sun", (.3, .3), 1.2), ("e:tusks?", "?", .84, .16, 2.0, "sun", (.75, .32), 1.3)]),
    S("snowbottom", W(WB, .92), "Is it a walrus? Or an elephant?", part=2, q=True, tag="question 2a", pause=3.2, hide=["milo"], pcam=WBP, pcam2=W(WBP, 1.04), cam2=W(WB, .86),
      fx=[("signs", "w:walrus?", ["WALRUS", "ELEPHANT"], 0, "wait:2.0")]),
    S("snowbottom", WH, "A walrus! Walruses live in the Arctic, too.", part=2, tag="a walrus!", hide=["milo"], pcam=WHP, cam2=W(WH, .95),
      fx=[("nod", "w:walrus!", "wal"), ("nod", "w:Arctic,", "wal")], words=[("w:walrus!", "WALRUS!", .22, .18, 1.1, "sun", (.5, .3), .9)]),
    S("snowbottom", W(WH, 1.1), "Look at its tusks. Tusks are long teeth!", part=2, tag="tusks are teeth", hide=["milo"], pcam=W(WHP, 1.04), cam2=W(WH, 1.16),
      fx=[PULSE("w:tusks.", "#{p}wal-tusks", 1.06, 2, "50% 0%"), PULSE("w:teeth!", "#{p}wal-tusks", 1.06, 1, "50% 0%")], words=[("w:teeth!", "TEETH!", .22, .18, 1.2, "sun", (.5, .3), 1.0)]),
    S("snowbottom", WH, "And its tusks never stop growing!", part=2, tag="tusks keep growing", hide=["milo"], pcam=WHP, cam2=W(WH, 1.06),
      fx=[PULSE("w:growing!", "#{p}wal-tusks", 1.08, 2, "50% 0%")], words=[("w:growing!", "GROWING!", .22, .18, 1.0, "sun", (.5, .3), .85)]),
    S("paper_blue", (900, 600, 1800), "How does a walrus get out of the water? It hooks its tusks on the ice, and pulls!", part=2, q=True, tag="board: tusks pull", pcam=(940, 640, 2100), cam2=(900, 600, 1650),
      props=[CLIMB()], fx=[("to", 0.0, "#{p}tc-w", {"y": 200, "duration": .01}, "the walrus is down in the water"), CLIMB_UP("w:pulls!")], words=[("w:pulls!", "PULL!", .8, .24, 1.1, "sun", (.75, .3), 1.0)]),
    S("paper_blue", (940, 520, 1500), "Up, up, up! Its tusks help it climb onto the ice.", part=2, tag="board: up onto the ice", pcam=(980, 560, 1700), cam2=(940, 520, 1350),
      props=[CLIMB()], fx=[PULSE("w:tusks", "#{p}tc-w", 1.03, 1)], words=[("w:Up,:1", "UP!", .8, .24, 1.2, "sun", (.75, .3), 1.0)]),
    S("snowbottom", WB, "Now the walrus can rest on the ice. Hello, walrus!", part=2, tag="hello walrus", hide=["milo"], pcam=WBP, cam2=W(WB, 1.05),
      fx=[("nod", "w:rest", "wal"), ("nod", "w:Hello,", "wal")], words=[("w:Hello,", "HELLO!", .5, .16, 1.2, "sun", (.5, .3), 1.0)]),
    S("zoo", say="Can you make tusks? Put two fingers down, by your mouth!", part=2, q=True, tag="make tusks", pause=2.6, fx=[("hop", "w:tusks?", "milo"), ("hop", "w:mouth!", "milo")],
      words=[("w:tusks?", "TUSKS!", .82, .3, .95, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper", (960, 600, 1700), "A walrus has lots of whiskers on its face.", part=2, tag="board: whiskers", pcam=(960, 640, 1800), cam2=(960, 600, 1550), props=[FACE()],
      fx=[PULSE("w:whiskers", "#{p}wf-wh", 1.05, 2)], words=[("w:whiskers", "WHISKERS!", .8, .3, .85, "sun", (.5, .26), .8)]),
    S("paper", (960, 640, 1400), "Let's count three whiskers. One, two, three!", part=2, q=True, tag="count whiskers", pcam=(960, 640, 1500), cam2=(960, 640, 1330), props=[FACE()],
      fx=[PULSE("w:One,", "#{p}wf-wh", 1.04, 1), PULSE("w:two,", "#{p}wf-wh", 1.04, 1), PULSE("w:three!", "#{p}wf-wh", 1.04, 1)],
      words=[("w:One,", "1", .4, .69, .85, "sun", (.3, .62), .9), ("w:two,", "2", .53, .69, .85, "sun", (.5, .62), .9), ("w:three!", "3", .6, .69, .85, "sun", (.7, .62), .9)]),
    S("paper_pink", (960, 620, 1700), "It uses its whiskers to find food on the sea floor.", part=2, tag="board: find food", pcam=(960, 700, 1800), cam2=(960, 640, 1550), props=[FACE()],
      fx=[PULSE("w:whiskers", "#{p}wf-wh", 1.05, 1), PULSE("w:food", "#{p}wf-clam", 1.12, 2)], words=[("w:food", "FOOD!", .8, .3, 1.2, "sun", (.75, .3), 1.0)]),
    S("zoo", say="Wiggle your nose, like a walrus! Wiggle, wiggle!", part=2, q=True, tag="wiggle your nose", pause=2.4, fx=[("hop", "w:Wiggle,:2", "milo"), ("hop", "w:wiggle!", "milo")],
      words=[("w:Wiggle,:2", "WIGGLE!", .82, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 1300)),
    S("snowbottom", WB, "Mommy walruses and daddy walruses, both have tusks!", part=2, tag="both have tusks", hide=["milo"], pcam=WBP, cam2=W(WB, 1.06),
      fx=[("nod", "w:Mommy", "wal"), PULSE("w:tusks!", "#{p}wal-tusks", 1.06, 1, "50% 0%")], words=[("w:both", "BOTH!", .5, .16, 1.2, "sun", (.5, .3), 1.0)]),
    S("zoo_eve", say="Make your tusks again, and say: hello, walrus!", part=2, q=True, tag="tusks again", pause=2.4, fx=[("hop", "w:tusks", "milo"), ("hop", "w:walrus!", "milo")],
      words=[("w:hello,", "HELLO!", .82, .3, .95, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("snowbottom", WH, "Say it with me. A walrus has tusks and whiskers!", part=2, q=True, tag="say it: tusks and whiskers", hide=["milo"], pcam=WHP, cam2=W(WH, 1.06),
      fx=[("nod", "w:whiskers!", "wal")], words=[("w:Say", "SAY IT!", .22, .18, 1.1, "sun", (.5, .3), .9)]),
    S("snowbottom", W(WB, .94), "Quick check! Does a walrus find food with its whiskers? Yes, or no?", part=2, q=True, tag="question 2b", pause=3.2, hide=["milo"], pcam=WBP, pcam2=W(WBP, 1.04), cam2=W(WB, .88),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("snowbottom", WH, "Yes! Super!", part=2, tag="super", hide=["milo"], pcam=WHP, cam2=W(WH), fx=[("nod", "w:Super!", "wal")],
      words=[("w:Super!", "SUPER!", .22, .18, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 3: no penguins; the Arctic fox
    S("paper_blue", (1000, 560, 1500), "Neighbour number three! Is it a penguin?", part=3, q=True, tag="neighbour 3", trans="iris", pcam=(1000, 600, 1700), cam2=(1000, 560, 1400),
      props=[prop("pn", A.no_penguin, 1000, 860, .75, p=(1000, 930, .55))], fx=[PULSE("w:penguin?", "#{p}pn", 1.05, 2, "50% 100%")],
      words=[("w:three!", "3", .2, .16, 1.4, "sun", (.3, .3), 1.2), ("e:penguin?", "?", .8, .2, 2.0, "sun", (.75, .32), 1.3)]),
    S("paper_blue", (1000, 600, 1650), "Yes, a penguin? Or no penguins here?", part=3, q=True, tag="question 3a", pause=3.2, pcam=(1000, 640, 1850), pcam2=(1000, 640, 1700), cam2=(1000, 600, 1500),
      props=[prop("pn", A.no_penguin, 1000, 860, .75, p=(1000, 930, .55))], fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_pink", (1000, 580, 1500), "No! Penguins do not live in the Arctic.", part=3, tag="no penguins", pcam=(1000, 620, 1700), cam2=(1000, 580, 1350),
      props=[prop("pn", A.no_penguin, 1000, 860, .75, p=(1000, 930, .55))], fx=[SHOW("w:not", "#{p}pn-x", "a red cross over the penguin")],
      words=[("w:No!", "NO!", .27, .24, 1.4, "sun", (.3, .28), 1.1)]),
    S("paper_blue", (960, 620, 1500), "So where do penguins live? Let's look at the world!", part=3, q=True, tag="where do penguins live", pcam=(960, 660, 1700), cam2=(960, 620, 1400), props=[WORLD()],
      fx=[PULSE("w:world!", "#{p}wd", 1.04, 1)], words=[("w:where", "WHERE?", .8, .2, 1.1, "sun", (.75, .28), .9)]),
    S("paper", (960, 600, 1800), "Poppy lives at the top of the world. Penguins live far, far away, in the south!", part=3, tag="board: top and bottom", pcam=(960, 640, 1900), cam2=(960, 600, 1650),
      props=[WORLD()], fx=[PULSE("w:top", "#{p}wd-top", 1.12, 2), PULSE("w:Penguins", "#{p}wd-bot", 1.12, 2), SHOW("w:far,:1", "#{p}wd-far", "a long arrow from the top to the bottom")],
      words=[("w:top", "TOP!", .8, .2, 1.1, "sun", (.75, .28), .9), ("w:south!", "SOUTH!", .8, .8, 1.1, "sun", (.72, .72), .9)]),
    S("paper_blue", (960, 600, 1600), "Polar bears and penguins live far, far apart!", part=3, tag="board: far apart", pcam=(960, 660, 1800), cam2=(960, 600, 1450),
      props=[WORLD()], fx=[SHOW(0.1, "#{p}wd-far", "the long arrow"), PULSE("w:bears", "#{p}wd-top", 1.12, 1), PULSE("w:penguins", "#{p}wd-bot", 1.12, 1)],
      words=[("w:apart!", "FAR APART!", .78, .5, .9, "sun", (.5, .28), .8)]),
    S("arctic_eve", FB, "So who is neighbour number three? Look! An Arctic fox!", part=3, q=True, tag="an arctic fox!", hide=["milo"], pcam=FBP, cam2=W(FB, 1.05),
      move={"fox": (1500, 930, 1.25)}, fx=[("walk", "w:Look!", "fox", -500, 2.2), ("nod", "w:fox!", "fox")], words=[("w:fox!", "FOX!", .5, .16, 1.3, "sun", (.5, .3), 1.0)]),
    S("arctic_eve", W(FB, 1.06), "Arctic foxes live on the land, and on the sea ice.", part=3, tag="fox on land and ice", hide=["milo"], pcam=W(FBP, 1.03), cam2=W(FB, 1.12),
      fx=[("nod", "w:land,", "fox"), ("nod", "w:ice.", "fox")], words=[("w:land,", "LAND!", .28, .16, 1.1, "sun", (.3, .3), .9), ("w:ice.", "ICE!", .72, .16, 1.1, "sun", (.7, .3), .9)]),
    S("arctic_eve", FH, "In winter, the Arctic fox has a white coat, like the snow.", part=3, tag="white in winter", hide=["milo"], pcam=FHP, cam2=W(FH, 1.06),
      props=[prop("sf", A.snowflake, 905, 548, .6, p=(860, 470, .45))], fx=[PULSE("w:winter,", "#{p}sf", 1.15, 2), ("nod", "w:white", "fox")],
      words=[("w:white", "WHITE!", .78, .2, 1.1, "sun", (.5, .3), .9)]),
    S("paper_blue", (980, 620, 1700), "In summer, its coat turns grey and brown!", part=3, tag="board: summer coat", pcam=(980, 640, 2500), cam2=(980, 600, 1550),
      actors=SEASON, props=[FLAKE(620, 330), SUNI(1340, 330)], fx=[PULSE("w:summer,", "#{p}su", 1.15, 2), ("nod", "w:brown!", "fs")],
      words=[("w:brown!", "SUMMER!", .74, .8, .9, "sun", (.7, .66), .7)]),
    S("paper_blue", (980, 600, 1600), "White in winter. Grey and brown in summer!", part=3, tag="board: winter and summer", pcam=(980, 600, 2400), cam2=(980, 600, 1500),
      actors=SEASON, props=[FLAKE(620, 330), SUNI(1340, 330)], fx=[PULSE("w:White", "#{p}sf", 1.15, 1), ("nod", "w:winter.", "fw"), PULSE("w:summer!", "#{p}su", 1.15, 1), ("nod", "w:summer!", "fs")],
      words=[("w:White", "WINTER!", .26, .8, .9, "sun", (.3, .66), .7)]),
    S("zoo", say="Point to something white. Now point to something brown!", part=3, q=True, tag="point white brown", pause=2.6, fx=[("hop", "w:white.", "milo"), ("hop", "w:brown!", "milo")],
      words=[("w:white.", "WHITE!", .82, .3, .95, "sun", (.28, .36), .7), ("w:brown!", "BROWN!", .82, .45, .95, "sun", (.72, .36), .7)], **MILO("zoo", 1300)),
    S("paper", (960, 600, 1500), "Its feet have thick fur, like snow boots!", part=3, tag="board: furry feet", pcam=(960, 660, 1700), cam2=(960, 600, 1350), props=[PAW()],
      fx=[PULSE("w:fur,", "#{p}pw-fur", 1.04, 2)], words=[("w:boots!", "SNOW BOOTS!", .5, .1, .95, "sun", (.5, .26), .8)]),
    S("zoo", say="Stamp your feet, like you are wearing snow boots! Stamp, stamp!", part=3, q=True, tag="stamp your feet", pause=2.4, fx=[("hop", "w:Stamp,:1", "milo"), ("hop", "w:stamp!", "milo")],
      words=[("w:Stamp,:2", "STAMP!", .82, .3, .95, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper_pink", (960, 640, 1500), "When it sleeps, its fluffy tail is like a blanket.", part=3, tag="board: tail blanket", pcam=(960, 700, 1500), cam2=(960, 660, 1350), props=[CURL()],
      fx=[PULSE("w:tail", "#{p}fc-tail", 1.04, 2, "50% 100%")], words=[("w:blanket.", "BLANKET!", .5, .12, 1.0, "sun", (.5, .26), .85)]),
    S("zoo_eve", say="Can you curl up small, like a sleepy fox? Sleep tight!", part=3, q=True, tag="curl up small", pause=2.6, fx=[("hop", "w:small,", "milo"), ("hop", "w:tight!", "milo")],
      words=[("w:tight!", "SLEEP!", .82, .3, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 940)),
    S("arctic_eve", FB, "Say it with me. The Arctic fox lives on the ice!", part=3, q=True, tag="say it: fox on the ice", hide=["milo"], pcam=W(FBP, .88), pcam2=W(FBP, .85), cam2=W(FB, 1.06),
      fx=[("nod", "w:ice!", "fox")], words=[("w:Say", "SAY IT!", .5, .16, 1.1, "sun", (.5, .3), .9)]),
    S("arctic_eve", W(FB, .92), "Quick check! Is the Arctic fox white in winter? Yes, or no?", part=3, q=True, tag="question 3b", pause=3.2, hide=["milo"], pcam=W(FBP, 1.08), pcam2=W(FBP, .96), cam2=W(FB, .86),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic_eve", FH, "Yes! You remembered!", part=3, tag="you remembered", hide=["milo"], pcam=FHP, cam2=W(FH), fx=[("nod", "w:remembered!", "fox")],
      words=[("w:Yes!", "YES!", .78, .2, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Three neighbours on the ice! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("arctic", W(HC, 1.12), "Who comes up at a hole in the ice, to breathe? A seal, or a walrus?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["milo", "bear"], pcam=W(HCP, 1.06), cam2=W(HC, 1.02),
      props=[HOLE()], fx=[SUNK()] + RIPPLE("w:hole", 2) + [("signs", "w:seal,", ["SEAL", "WALRUS"], 0, "wait:2.0")]),
    S("arctic", HC, "A seal!", part=4, tag="quiz 1: seal", hide=["milo", "bear"], pcam=HCP, cam2=W(HC, .95), props=[HOLE()], fx=[SUNK(), UP(0.2)],
      words=[("w:seal!", "SEAL!", .25, .2, 1.3, "sun", (.5, .3), 1.0)]),
    S("snowbottom", W(WB, .94), "Who climbs onto the ice with its tusks? A seal, or a walrus?", part=4, q=True, tag="quiz 2", pause=3.2, hide=["milo"], pcam=WBP, pcam2=W(WBP, 1.04), cam2=W(WB, .88),
      fx=[("signs", "w:seal,", ["SEAL", "WALRUS"], 1, "wait:2.0")]),
    S("snowbottom", WH, "A walrus!", part=4, tag="quiz 2: walrus", hide=["milo"], pcam=WHP, cam2=W(WH), fx=[("nod", "w:walrus!", "wal")],
      words=[("w:walrus!", "WALRUS!", .22, .18, 1.1, "sun", (.5, .3), .9)]),
    S("paper_blue", (1000, 600, 1650), "Do penguins live on the ice with Poppy? Yes, or no?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(1000, 640, 1850), cam2=(1000, 600, 1500),
      props=[prop("pn", A.no_penguin, 1000, 860, .75, p=(1000, 930, .55))], fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper", (960, 600, 1800), "No! Penguins live far away.", part=4, tag="quiz 3: far away", pcam=(960, 640, 1900), props=[WORLD()],
      fx=[SHOW(0.1, "#{p}wd-far", "the long arrow"), PULSE("w:Penguins", "#{p}wd-bot", 1.12, 2)], words=[("w:No!", "NO!", .2, .2, 1.4, "sun", (.5, .28), 1.1)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("arctic", (1000, 680, 2100), "A seal, a walrus, and an Arctic fox. Poppy's neighbours on the ice!", part=4, trans="iris", tag="recap", hide=["milo"], pcam=(1000, 640, 3600), cam2=(1000, 680, 2160),
      actors=[("wal", "walrus", 330, 960, .55), ("seal", "seal", 860, 980, .6), ("bear", "bear", 1330, 950, .7), ("fox", "arcticfox", 1790, 960, .65, True)],
      fx=[("nod", "w:seal,", "seal"), ("nod", "w:walrus,", "wal"), ("nod", "w:fox.", "fox"), ("nod", "w:Poppy's", "bear")],
      words=[("w:seal,", "SEAL!", .43, .28, .75, "sun", (.45, .3), .6), ("w:walrus,", "WALRUS!", .18, .28, .75, "sun", (.22, .3), .6), ("w:fox.", "FOX!", .87, .28, .75, "sun", (.8, .3), .6)]),
    S("zoo_eve", say="Breathe like a seal. Wiggle like a walrus. And curl up like a fox!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Breathe", "milo"), ("hop", "w:Wiggle", "milo"), ("hop", "w:curl", "milo")],
      words=[("w:curl", "CURL UP!", .82, .3, .85, "sun", (.5, .33), .75)], **MILO("zoo_eve", 940)),
    S("arctic", BB, "Thank you for meeting your neighbours, Poppy! Have a happy day on the ice!", part=4, tag="goodbye poppy", hide=["milo"], pcam=BBP, cam2=W(BB, 1.05),
      fx=[("nod", "w:Thank", "bear"), ("nod", "w:happy", "bear")], words=[("w:happy", "HAPPY DAY!", .3, .18, 1.0, "sun", (.5, .3), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep18_short1", "title": "Who Pops Up Through the Ice?", "band": ("WHO POPS", "UP HERE?"), "thumb_text": "PEEKABOO!", "part": 1,
     "extra_first": [S("arctic", HC, "Who pops up through the ice?", part=1, q=True, tag="hook: who pops up?", hide=["milo", "bear"], pcam=(HCP[0], HCP[1], round(HCP[2] * .8)), pcam2=(HCP[0], HCP[1], round(HCP[2] * .95)), cam2=W(HC, 1.05),
                       props=[HOLE()], fx=[SUNK()] + RIPPLE("w:pops", 2), words=[("e:ice?", "?", .78, .2, 2.0, "sun", (.75, .36), 1.1)])]},
    {"id": "zc_ep18_short2", "title": "Why Does a Walrus Have Tusks?", "band": ("WHY THE", "TUSKS?"), "thumb_text": "CLIMB!", "part": 2,
     "extra_first": [S("snowbottom", WH, "Why does a walrus have tusks?", part=2, q=True, tag="hook: why tusks?", hide=["milo"], pcam=(WHP[0], WHP[1], round(WHP[2] * .9)), pcam2=WHP, cam2=W(WH, 1.05),
                       fx=[PULSE("w:tusks?", "#{p}wal-tusks", 1.06, 2, "50% 0%")], words=[("e:tusks?", "?", .2, .2, 2.0, "sun", (.75, .36), 1.1)])]},
    {"id": "zc_ep18_short3", "title": "Do Penguins Live in the Arctic?", "band": ("PENGUINS", "UP HERE?"), "thumb_text": "NOPE!", "part": 3,
     "extra_first": [S("arctic", BB, "Do penguins live in the Arctic, with Poppy?", part=3, q=True, tag="hook: penguins here?", hide=["milo"], pcam=(1180, 600, 2300), pcam2=(1180, 600, 2400), cam2=W(BB, 1.05),
                       props=[PEN()], fx=[PULSE("w:penguins", "#{p}pn", 1.06, 2, "50% 100%")], words=[("e:Poppy?", "?", .86, .18, 2.0, "sun", (.75, .36), 1.1)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep18": {"place": "arctic", "cam": (1240, 660, 1300), "actors": [("bear", 860, 930, .95, False, "")],
                "props": [(A.no_penguin, 1460, 940, .75)], "words": [("NO PENGUINS?!", 960, 150, 150, "sun")]},
    "zc_ep18_short1": {"place": "arctic", "cam": (HX, HY - 120, 1400), "props": [(A.ice_hole, HX, HY, 1.6)], "words": [("PEEKABOO!", 540, 1450, 180, "sun")]},
    "zc_ep18_short2": {"place": "paper_blue", "cam": (980, 560, 1500), "props": [(A.tusk_climb, 1100, 600, 1.0)], "words": [("CLIMB!", 540, 1560, 220, "sun")]},
    "zc_ep18_short3": {"place": "paper", "cam": (960, 640, 1800), "props": [(A.world_poles, 960, 600, 1.0)], "words": [("NOPE!", 540, 1720, 220, "sun")]},
}
