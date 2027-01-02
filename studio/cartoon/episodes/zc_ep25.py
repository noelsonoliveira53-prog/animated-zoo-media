"""zc_ep25: "How Do Elephants Talk to Each Other?" - Savanna week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: Mama is far
across the savanna and a slow purple rumble rolls from her to Tumble: "How do elephants talk to each other?", and the first answer-sign question
inside the first 15 s ("Did Tumble hear Mama? Yes, or no?"). Milo says his name after the hook; the main intro right after the hook and again as the
last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("three ways elephants talk"), each cut whole into one Short:
1. the rumble: elephants talk with a low, deep sound called a rumble; a rumble can travel very far; some rumbles are so low that people cannot hear them,
2. feel it: part of a rumble goes into the ground; elephants can feel it with their feet, and with their trunks,
3. hello and play: when elephants meet, they rumble hello and flap their ears; when Tumble plays, he trumpets; Mama rumbles "let's go".
Quiz, recap, goodbye to Tumble and Mama (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 2 2026, about 2:00-2:15 AM ET (pages read by the session's page reader; quotes are exact, each under 125 characters):
 [NWF] National Wildlife Federation, "Secret Sounds of Elephants" (National Wildlife magazine, Apr 1 2005, read):
   "elephants communicate over long distances using low-frequency sounds, also called infrasounds"
   "that are too deep to be heard by most humans"   "low-frequency calls could travel six miles or more through the air"
   "Both trunk and feet contain two kinds of pressure-sensitive nerve endings"
 [PW] Physics World, "Elephants turn to seismic communication" (Jun 8 2004, read):
   "Elephants communicate primarily through sounds or vocalisations known as "rumbles"."
   "which means that they cannot be heard by humans"   "these rumbles can also act as a source of Rayleigh waves that can travel through the ground"
   "elephants sense the underground vibrations through special receptors in their feet and trunks"
 [EV] ElephantVoices, "Acoustic Communication" (read): "a low-frequency call that forms the backbone of elephant acoustic communication"
   "When elephants produce powerful rumbles, a portion of the acoustic energy also enters the ground"
   "may be detected by other elephants through vibration-sensitive receptors in their feet and trunk."
   "trumpets emitted during play are different from those produced at a threat or during high social arousal"
 [EVG] ElephantVoices, "Greeting-Rumble" (ethogram, read): "when members of a social group come together after a period of more prolonged separation"
   "As they approach one another we hear deep Greeting-Rumbles and they begin Rapid-Ear-Flapping."
 [NG] National Geographic, "What Elephant Calls Mean: A User's Guide" (May 2 2014, read):
   "Elephants vocalize a greeting-rumble as they hold their heads high, vigorously flap their ears"
   "as they make pulsating play-trumpets and nasal play-trumpets"
   "Every minute or so, she makes what Poole has described as a "let's go" rumble, while flapping her ears."
 Not readable today (nothing taken from them): Cornell Elephant Listening Project "Elephant Sound" (site error); San Diego Zoo Wildlife Alliance
 "Elephant" (permission timeout).
 Said as: elephants talk with a low, deep sound called a rumble [PW, EV]; a rumble can travel very, very far [NWF "over long distances", "six miles
 or more"; said without the number]; some rumbles are so low that people cannot hear them [NWF "too deep to be heard by most humans", PW]; part of
 the rumble goes into the ground [EV, PW]; elephants can feel it with their feet, and with their trunks [PW, EV, NWF]; when elephants meet, they
 rumble hello and flap their ears [EVG, NG]; when Tumble plays, he lifts his trunk and trumpets [NG "play-trumpets", "nasal play-trumpets", EV];
 Mama rumbles "let's go" and they walk together [NG]. "Tumble hears Mama, far away" is the story picture of the long-distance fact.
 Read but NOT said: alarm calls, predators, screams and roars (kid safety: no fear), the numbers (miles, kilometres, hertz), musth and estrus calls.
 Kid safety: copy-me moves are making a low, deep sound, putting hands flat on the floor, standing very still and listening, flapping hands by the
 ears, lifting an arm like a trunk. Nobody is hurt, lost, crying or trapped: Mama is far away on the open savanna and Tumble walks back to her.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_zc_ep21 as A21     # ear card (a child's ear with a hand cupped behind it)
import art_zc_ep25 as A       # rumble, feel, burst, boardele, boardcalf
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep25", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Do Elephants Talk to Each Other?", "thumb_text": "RUMBLE!", "series": "Animal Facts with Milo",
      "description": ("How do elephants talk to each other? Find out with Milo the bluebird, baby elephant Tumble and his mama! A gentle savanna animal "
                      "lesson for ages 2-6 with questions to answer, waves to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that elephants talk with a low, deep sound called a rumble that can travel very far, and that some rumbles are so low "
                      "people cannot hear them; that part of a rumble goes into the ground and elephants can feel it with their feet and trunks; and "
                      "that elephants flap their ears to say hello and trumpet when they play.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Wildlife Federation (Secret Sounds of Elephants); Physics World (Elephants turn to seismic "
                      "communication); ElephantVoices (Acoustic Communication; Greeting-Rumble); National Geographic (What Elephant Calls Mean)."),
      "tags": ["how do elephants talk", "elephant sounds for kids", "elephant rumble", "elephants for kids", "baby elephant", "how animals talk",
               "savanna animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

MA = lambda x, y, s=.9, f=True: ("mama", "elephant", x, y, s, f)
TU = lambda x, y, s=.6, f=False: ("tumble", "tumble", x, y, s, f)
STAGES = {
    "savanna": [MA(1560, 930), TU(560, 936)],
    "bigtree": [MA(1450, 930, .85), TU(560, 936)],
    "river": [MA(1500, 905, .8), TU(560, 905, .55)],
    "zoo": [("milo", "milo", 960, 940, 1.1)],
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
CLOSE = {"tumble": (790, 936, .6)}                       # Tumble right next to Mama (zc_ep07)
_CS = [MA(1560, 930), TU(790, 936)]


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def FLAP(at, who="tumble", n=3):      # ears flap: hello / listening
    return ("to", at, f"#{{p}}{who}-ear", {"rotation": -22, "svgOrigin": "250 -590", "duration": .17, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} flaps an ear")
def ROLL(at, sel, n=2):               # a rumble's arcs light up one after another, from the inside out
    return [("fromto", at, f"{sel}-r{k + 1}", {"opacity": 1}, {"opacity": .3, "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "delay": k * .25}, "the rumble rolls" if k == 0 else "")
            for k in range(3)]
def WAVES(at, d=.35, nm="fb"):        # the ground waves show one after another
    return [SHOW(at, f"#{{p}}{nm}-w{k + 1}", f"ground wave {k + 1}") for k in range(3)]
def TRUNK_UP(at, who="tumble"): return ("trunk", at, who, -100, .4)
def TRUNK_DOWN(at, who="tumble"): return ("trunk", at, who, 0, .5)
def TOOT(at, who="tumble"): return ("to", at, f"#{{p}}{who}-trunk", {"rotation": -100, "svgOrigin": "392 -430", "duration": .3, "yoyo": True, "repeat": 1, "ease": "power2.out"}, f"{who} trumpets")


# ------------------------------------------------------------------ cameras (zc_ep07's, the same savanna stage)
TC = C("savanna", "tumble", "head", 880, 0, 20); TV = V("savanna", "tumble", "head", 1000, -30, 40)
MC = C("savanna", "mama", "head", 960, 100, 70); MV = V("savanna", "mama", "head", 1150, 80, 60)
MCR = C("savanna", "mama", "head", 1100, -10, 90); MVR = V("savanna", "mama", "head", 1300, -150, 60)       # Mama with her rumble in front of her trunk
MQ = (MC[0] - 40, MC[1] - 120, round(MC[2] * 1.4)); MVQ = (MV[0], MV[1] - 260, round(MV[2] * 1.45))       # question view: her head low, room for the signs
TC2 = C("savanna", "tumble", "head", 880, 0, 20, stage=_CS); TV2 = V("savanna", "tumble", "head", 1000, -30, 40, stage=_CS)
SAV2 = (1110, 560, 1640); SAVQ = (1110, 520, 1760)
SAVP = WV("savanna", ["tumble", "mama"], stage=_CS, floor=.68, pad=.06); SAVPQ = WV("savanna", ["tumble", "mama"], stage=_CS, floor=.72, top=.48, pad=.06)
FARP = V("savanna", "tumble", "head", 1500, -40, 80)       # 9:16: Tumble, and Mama's rumble coming from the right (both whole do not fit a 9:16 view)
BT = (1000, 600, 1700); BTP = WV("bigtree", ["tumble", "mama"], floor=.7, top=.46, pad=.05)
BTQ = (1000, 560, 1820); BTPQ = WV("bigtree", ["tumble", "mama"], floor=.72, top=.5, pad=.05)
BTC = C("bigtree", "tumble", "head", 1000, 110, -30); BTV = V("bigtree", "tumble", "head", 1050, -30, 60)
RV = (1030, 560, 1700); RVP = WV("river", ["tumble", "mama"], floor=.68, top=.44, pad=.05)
RTC = C("river", "tumble", "head", 1000, 130, -50); RTV = V("river", "tumble", "head", 1050, -10, 60)
FEETC = C("savanna", "tumble", "feet", 1000, 60, -100); FEETV = V("savanna", "tumble", "feet", 1400, -20, -130)    # Tumble's front feet on the ground

MOUTH_M = P("savanna", "mama", "mouth")                  # Mama faces left: her rumble opens to the left
RUM_M = lambda nm="rm", hidden=False, s=.6: prop(nm, A.rumble_l, MOUTH_M[0] - 150, MOUTH_M[1], s, hidden, p=(MOUTH_M[0] - 150, MOUTH_M[1], s * .9))
FEEL = lambda: prop("fb", A.feel, 960, 650, 1.0, p=(960, 900, .8))
FEELC = (960, 560, 1500); FEELCP = (960, 760, 1500)
BELE = lambda s=.75: prop("be", A.boardele, 760, 900, s, p=(870, 1150, .6))
BELEC = (980, 600, 1500); BELECP = (960, 820, 1500)
EARB = lambda: [prop("be", A.boardele, 470, 900, .5, p=(820, 1230, .42)), prop("ec", A21.ear, 1420, 560, .85, p=(1000, 790, .5))]
EARC = (960, 600, 1700); EARCP = (960, 840, 1600)
Q16 = lambda c: (c[0], c[1] - 10, round(c[2] * 1.12))       # question views on a board: a little wider, room for the signs on top
Q9 = lambda c: (c[0], c[1] - 180, round(c[2] * 1.12))       # 9:16 question views on a board: the picture low, under the two stacked signs and the dots
TOP_T = P("savanna", "tumble", "top")
BURST = lambda nm="bu", st="savanna", dx=120, dy=-90, s=.65: prop(nm, A.burst, P(st, "tumble", "top")[0] + dx, P(st, "tumble", "top")[1] + dy, s, True, p=(P(st, "tumble", "top")[0] + dx, P(st, "tumble", "top")[1] + dy, s))
RECAP = lambda: [prop("ra", A.boardele, 300, 860, .6, p=(820, 640, .42)), prop("rf", A.feel, 1080, 760, .7, p=(960, 1080, .6)),
                 prop("rb", A.burst, 1560, 600, 1.3, p=(1000, 1420, .9))]

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Mama's rumble rolls across the savanna to Tumble)
    S("savanna", (1060, 560, 1840), "How do elephants talk to each other? Listen! Mama is calling Tumble.", q=True, tag="hook: Mama calls", pcam=FARP, cam2=(1060, 560, 1760),
      props=[RUM_M("rv")], fx=[*ROLL(0.2, "#{p}rv", 3), ("to", "w:Listen!", "#{p}rv", {"x": "-=300", "duration": 2.0, "ease": "sine.inOut"}, "the rumble rolls to Tumble"), ("to", "w:Tumble.", "#{p}rv", {"opacity": 0, "duration": .4}, "the rumble reaches Tumble"),
                              FLAP("w:calling", "tumble", 2), ("nod", "w:Mama", "mama")],
      words=[("e:other?", "?", .2, .22, 1.8, "sun", (.25, .3), 1.2)]),
    S("savanna", TC, "Tumble flaps his ears. Did Tumble hear Mama? Yes, or no?", q=True, tag="hook: did he hear?", pause=3.2, hide=["mama"], pcam=TV, pcam2=W(TV, 1.04), cam2=W(TC, 1.05),
      fx=[("face", 0.02, "tumble", "wow"), FLAP("w:flaps", "tumble", 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("zoo", say="Yes! I'm Milo the bluebird. Let's find out how elephants talk!", q=True, tag="hook: Milo", fx=[("hop", "w:Yes!", "milo")],
      words=[("w:Yes!", "YES!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo", 900)),
    *intro_shots(),
    S("savanna", SAV2, "Elephants have three ways to talk. Let's find them, one by one!", q=True, tag="three ways", trans="iris", move=CLOSE, pcam=SAVP, cam2=W(SAV2, 1.06),
      fx=[("nod", "w:three", "tumble"), ("nod", "w:one:1", "mama")],
      words=[("w:three", "1", .25, .2, 1.1, "sun", (.3, .3), 1.0), ("w:ways", "2", .5, .2, 1.1, "sun", (.5, .35), 1.0), ("w:one:1", "3", .75, .2, 1.1, "sun", (.7, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 1: the rumble
    S("savanna", MCR, "Talking way number one! Listen to Mama. She makes a sound. It is called a rumble.", part=1, q=True, tag="way 1", hide=["tumble"], pcam=MVR, pcam2=W(MVR, 1.04), cam2=W(MCR, 1.05),
      props=[RUM_M("r1", True)], fx=[SHOW("w:sound.", "#{p}r1_w", "a rumble"), *ROLL("w:rumble.", "#{p}r1", 2)],
      words=[("w:one!", "1", .26, .2, 1.4, "sun", (.3, .3), 1.2), ("w:rumble.", "RUMBLE!", .32, .16, 1.0, "sun", (.5, .3), .85)]),
    S("savanna", MQ, "Hmm. Is a rumble a high, squeaky sound, or a low, deep sound?", part=1, q=True, tag="question 1a", pause=3.2, hide=["tumble"], pcam=MVQ, pcam2=W(MVQ, .96), cam2=W(MQ, .94),
      fx=[("signs", "w:high,", ["HIGH", "LOW"], 1, "wait:2.0")]),
    S("paper", BELEC, "A low, deep sound, like a big, soft drum. Rumble, rumble.", part=1, tag="board: low and deep", pcam=BELECP, cam2=W(BELEC, 1.04),
      props=[BELE()], fx=[*ROLL("w:low,", "#{p}be-rm", 2), PULSE("w:Rumble,:1", "#{p}be-rm", 1.12, 2, "0px 0px")],
      words=[("w:deep", "LOW!", .76, .14, 1.1, "sun", (.5, .32), .9)]),
    S("zoo", say="Can you make a low, deep sound, like a rumble? Try it!", part=1, q=True, tag="make a low sound", pause=3.0, fx=[("hop", "w:low,", "milo"), ("hop", "w:Try", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Try", "TRY IT!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("savanna", (1060, 560, 1760), "A rumble can travel very, very far, across the savanna!", part=1, tag="far across the savanna", pcam=FARP, cam2=(1060, 560, 1840),
      props=[RUM_M("r2")], fx=[*ROLL(0.1, "#{p}r2", 3), ("to", "w:travel", "#{p}r2", {"x": "-=300", "duration": 2.2, "ease": "sine.inOut"}, "the rumble travels"), ("to", "w:savanna!", "#{p}r2", {"opacity": 0, "duration": .4}, "the rumble reaches Tumble"), FLAP("w:savanna!", "tumble", 2)],
      words=[("w:far,", "SO FAR!", .5, .2, 1.0, "sun", (.5, .32), .85)]),
    S("savanna", Q16(TC), "Hmm. Can Mama's rumble reach Tumble, far away? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, hide=["mama"], pcam=(TV[0], TV[1] - 250, round(TV[2] * 1.5)), pcam2=(TV[0], TV[1] - 250, round(TV[2] * 1.45)), cam2=W(Q16(TC), 1.04),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", TC, "Yes! Tumble hears Mama, far away. He walks back to her.", part=1, tag="he hears her", hide=["mama"], pcam=TV, cam2=W(TC, 1.08),
      fx=[("face", 0.02, "tumble", "happy"), FLAP("w:hears", "tumble", 2), ("walk", "w:walks", "tumble", 120, 1.6)],
      words=[("w:Yes!", "YES!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    S("savanna", SAV2, "Tumble rumbles back to Mama. Rumble, rumble!", part=1, tag="Tumble rumbles back", move=CLOSE, pcam=SAVP, cam2=W(SAV2, .94),
      fx=[("hop", "w:rumbles", "tumble"), FLAP("w:back", "tumble", 2), ("nod", "w:Mama.", "mama"), FLAP("w:Rumble,", "mama", 2)],
      words=[("w:back", "BACK!", .45, .2, 1.1, "sun", (.5, .32), .9)]),
    S("paper_blue", Q16(EARC), "Hmm. Can people hear every rumble? Yes, or no?", part=1, q=True, tag="question 1x", pause=3.2, pcam=Q9(EARCP), pcam2=W(Q9(EARCP), 1.04), cam2=W(Q16(EARC), 1.04),
      props=EARB(), fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_blue", EARC, "No! Some rumbles are so low, that people cannot hear them!", part=1, tag="board: too low for people", pcam=EARCP, cam2=W(EARC, 1.04),
      props=EARB(), fx=[*ROLL("w:rumbles", "#{p}be-rm", 2), PULSE("w:people", "#{p}ec", 1.08, 2)],
      words=[("w:low,", "SO LOW!", .5, .12, 1.0, "sun", (.5, .32), .85)]),
    S("zoo_eve", say="Cup your hand by your ear, and listen, like this!", part=1, q=True, tag="cup your ear", pause=2.8, fx=[("hop", "w:Cup", "milo"), ("hop", "w:listen,", "milo")],
      words=[("w:listen,", "LISTEN!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("savanna", W(TC2, 1.02), "Say it with me. Elephants rumble!", part=1, q=True, tag="say it: rumble", move=CLOSE, hide=["mama"], pcam=W(TV2, 1.06), cam2=W(TC2, 1.1),
      fx=[("nod", "w:rumble!", "tumble")], words=[("w:Say", "SAY IT!", .72, .22, 1.1, "sun", (.5, .35), .9)]),
    S("bigtree", BTQ, "Quick check! Do elephants talk with low rumbles? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=BTPQ, pcam2=W(BTPQ, .98), cam2=W(BTQ, .96),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("bigtree", BTC, "Yes! Elephants talk with low rumbles. Great job, friends!", part=1, tag="great job 1", hide=["mama"], pcam=BTV, cam2=W(BTC, 1.06),
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Great", "tumble")], words=[("w:Great", "GREAT!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 2: feel it with feet and trunk
    S("savanna", FEETC, "Talking way number two! Look at Tumble's big feet.", part=2, q=True, tag="way 2", trans="iris", hide=["mama"], pcam=FEETV, pcam2=W(FEETV, 1.04), cam2=W(FEETC, .95),
      fx=[("face", 0.02, "tumble", "happy")], words=[("w:two!", "2", .1, .15, 1.4, "sun", (.3, .3), 1.2), ("w:feet.", "FEET!", .3, .15, 1.1, "sun", (.6, .32), .9)]),
    S("paper", Q16(FEELC), "Hmm. Can an elephant feel a rumble, with its feet? Yes, or no?", part=2, q=True, tag="question 2a", pause=3.2, pcam=Q9(FEELCP), pcam2=W(Q9(FEELCP), 1.04), cam2=W(Q16(FEELC), 1.04),
      props=[FEEL()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper", FEELC, "Yes! Part of the rumble goes into the ground.", part=2, tag="board: into the ground", pcam=FEELCP, cam2=W(FEELC, 1.04),
      props=[FEEL()], fx=[*WAVES("w:goes")], words=[("w:ground.", "GROUND!", .5, .1, 1.0, "sun", (.5, .31), .85)]),
    S("paper", FEELC, "Elephants can feel it, with their feet!", part=2, tag="board: feel with feet", pcam=FEELCP, cam2=W(FEELC, 1.04),
      props=[FEEL()], fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), SHOW("w:feel", "#{p}fb-spark", "sparks round the foot"),
                          PULSE("w:feet!", "#{p}fb-spark", 1.15, 2)],
      words=[("w:feel", "FEEL IT!", .5, .1, 1.0, "sun", (.5, .31), .85)]),
    S("paper", FEELC, "And with their trunks, too! Clever trunks!", part=2, tag="board: and the trunk", pcam=FEELCP, cam2=W(FEELC, 1.04),
      props=[FEEL()], fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), SHOW("w:trunks,", "#{p}fb-tspark", "sparks at the trunk"),
                          PULSE("w:Clever", "#{p}fb-tspark", 1.2, 2)],
      words=[("w:trunks,", "TRUNK!", .5, .1, 1.0, "sun", (.5, .31), .85)]),
    S("zoo", say="Put your hands flat on the floor. Pat, pat, pat!", part=2, q=True, tag="hands on the floor", pause=3.0, fx=[("hop", "w:Put", "milo"), ("hop", "w:Pat,:1", "milo"), ("hop", "w:pat!", "milo")],
      words=[("w:Pat,:1", "PAT, PAT!", .82, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 1300)),
    S("savanna", W(TC, 1.3), "Tumble stands very still, and feels the ground. Mama is calling!", part=2, tag="Tumble stands still", hide=["mama"], pcam=W(TV, 1.2), cam2=W(TC, 1.22),
      props=[prop("fw", A.rumble_l, 1100, 850, .4, True, p=(1040, 860, .38))],
      fx=[SHOW("w:feels", "#{p}fw_w", "a rumble in the ground"), *ROLL("w:feels", "#{p}fw", 2), ("face", "w:still,", "tumble", "wow")],
      words=[("w:still,", "STILL!", .72, .2, 1.0, "sun", (.5, .34), .85)]),
    S("paper", Q16(FEELC), "Hmm. Does Tumble feel the rumble with his feet, or with his tail?", part=2, q=True, tag="question 2b", pause=3.2, pcam=Q9(FEELCP), pcam2=W(Q9(FEELCP), 1.04), cam2=W(Q16(FEELC), 1.04),
      props=[FEEL()], fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), ("signs", "w:feet,", ["FEET", "TAIL"], 0, "wait:2.0")]),
    S("savanna", FEETC, "With his feet! Clever Tumble.", part=2, tag="with his feet", hide=["mama"], pcam=FEETV, cam2=W(FEETC, 1.06),
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Clever", "tumble")], words=[("w:feet!", "FEET!", .25, .18, 1.2, "sun", (.6, .32), 1.0)]),
    S("paper", W(FEELC, .92), "Let's count the waves! One, two, three!", part=2, q=True, tag="count the waves", pcam=W(FEELCP, .94), cam2=W(FEELC, .96),
      props=[FEEL()], fx=[SHOW("w:One,", "#{p}fb-w1", "wave 1"), SHOW("w:two,", "#{p}fb-w2", "wave 2"), SHOW("w:three!", "#{p}fb-w3", "wave 3"),
                          PULSE("w:One,", "#{p}fb-w1", 1.06, 1), PULSE("w:two,", "#{p}fb-w2", 1.06, 1), PULSE("w:three!", "#{p}fb-w3", 1.06, 1)],
      words=[("w:One,", "1", .25, .12, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .12, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .75, .12, 1.0, "sun", (.75, .3), .9)]),
    S("savanna", MQ, "Hmm. Can Mama feel the rumble, too? Yes, or no?", part=2, q=True, tag="question 2x", pause=3.2, hide=["tumble"], pcam=MVQ, pcam2=W(MVQ, .96), cam2=W(MQ, .94),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", MC, "Yes! Mama feels the rumble with her feet, too.", part=2, tag="Mama feels it", hide=["tumble"], pcam=MV, pcam2=W(MV, 1.04), cam2=W(MC, 1.06),
      fx=[("nod", "w:Mama", "mama"), FLAP("w:feet,", "mama", 2)], words=[("w:too.", "TOO!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    S("paper", W(FEELC, 1.1), "Feet and trunks. Feel, feel, feel!", part=2, tag="board: feel feel feel", pcam=W(FEELCP, 1.08), cam2=W(FEELC, 1.16),
      props=[FEEL()], fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), SHOW(0.0, "#{p}fb-tspark"), SHOW("w:Feel,:1", "#{p}fb-spark", "sparks"),
                          PULSE("w:Feel,:1", "#{p}fb-spark", 1.15, 1), PULSE("w:feel,:2", "#{p}fb-tspark", 1.2, 1), PULSE("w:feel!", "#{p}fb-spark", 1.15, 1)],
      words=[("w:Feel,:1", "FEEL!", .5, .1, 1.1, "sun", (.5, .31), .9)]),
    S("zoo_eve", say="Stand very still, like Tumble, and feel the floor!", part=2, q=True, tag="stand very still", pause=2.8, fx=[("hop", "w:Stand", "milo"), ("hop", "w:floor!", "milo")],
      words=[("w:still,", "STILL!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 1300)),
    S("bigtree", BT, "Say it with me. Elephants feel with their feet!", part=2, q=True, tag="say it: feel", pcam=BTP, pcam2=W(BTP, 1.04), cam2=W(BT, .95),
      fx=[("nod", "w:feel", "mama"), ("nod", "w:feet!", "tumble")], words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .35), .9)]),
    S("river", W(RV, 1.04), "Quick check! Can elephants feel rumbles in the ground? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, pcam=W(RVP, 1.08), pcam2=W(RVP, 1.02), cam2=W(RV, .98),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("river", RTC, "Yes! They feel rumbles in the ground. Super!", part=2, tag="super", hide=["mama"], pcam=RTV, cam2=W(RTC, 1.06), fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Super!", "tumble")],
      words=[("w:Super!", "SUPER!", .74, .22, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 3: hello and play
    S("bigtree", BT, "Talking way number three! How do elephants say hello?", part=3, q=True, tag="way 3", trans="iris", pcam=BTP, pcam2=W(BTP, 1.04), cam2=W(BT, .95),
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:hello?", "mama")], words=[("w:three!", "3", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:hello?", "?", .5, .2, 1.8, "sun", (.5, .32), 1.2)]),
    S("savanna", SAV2, "When elephants meet, they rumble hello, and flap their ears!", part=3, tag="hello rumble", move=CLOSE, pcam=SAVP, cam2=W(SAV2, .94),
      props=[prop("hr", A.rumble_l, MOUTH_M[0] - 120, MOUTH_M[1] - 150, .42, True, p=(MOUTH_M[0] - 120, MOUTH_M[1] - 150, .4))],
      fx=[SHOW("w:rumble", "#{p}hr_w", "a hello rumble"), *ROLL("w:rumble", "#{p}hr", 2), FLAP("w:flap", "mama", 3), FLAP("w:flap", "tumble", 3)],
      words=[("w:hello,", "HELLO!", .45, .2, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", SAVQ, "Hmm. Do elephants flap their ears, to say hello? Yes, or no?", part=3, q=True, tag="question 3a", pause=3.2, move=CLOSE, pcam=SAVPQ, pcam2=W(SAVPQ, .98), cam2=W(SAVQ, .96),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", TC2, "Yes! Flap, flap, hello! Big ears say hello.", part=3, tag="flap flap", move=CLOSE, hide=["mama"], pcam=TV2, cam2=W(TC2, 1.06),
      fx=[("face", 0.02, "tumble", "happy"), FLAP("w:Flap,:1", "tumble", 4)], words=[("w:hello!", "FLAP!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    S("zoo", say="Put your hands by your ears, and flap them, like an elephant!", part=3, q=True, tag="flap your ears", pause=3.0, fx=[("hop", "w:Put", "milo"), ("hop", "w:flap", "milo"), ("hop", "w:elephant!", "milo")],
      words=[("w:flap", "FLAP!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo", 940)),
    S("river", W(RV, 1.06), "Hmm. What sound does Tumble make, when he plays? A trumpet, or a quack?", part=3, q=True, tag="question 3x", pause=3.2, pcam=W(RVP, 1.06), pcam2=W(RVP, 1.0), cam2=W(RV, 1.0),
      fx=[("signs", "w:trumpet,", ["TRUMPET", "QUACK"], 0, "wait:2.0")]),
    S("river", RV, "A trumpet! When Tumble plays, he lifts his trunk, and trumpets!", part=3, tag="play trumpet", pcam=RVP, cam2=W(RV, .94),
      props=[BURST("bu", "river", 60, -160, .6)], fx=[TRUNK_UP("w:lifts"), SHOW("w:trumpets!", "#{p}bu_w", "a trumpet burst"), PULSE("w:trumpets!", "#{p}bu", 1.2, 2, "0px 0px"), ("hop", "w:plays,", "tumble")],
      words=[("w:trumpets!", "TOOT!", .2, .2, 1.2, "sun", (.5, .32), 1.0)]),
    S("river", Q16(RTC), "Hmm. Does Tumble trumpet with his trunk, or with his tail?", part=3, q=True, tag="question 3b", pause=3.2, hide=["mama"], pcam=(RTV[0], RTV[1] - 250, round(RTV[2] * 1.5)), pcam2=(RTV[0], RTV[1] - 250, round(RTV[2] * 1.45)), cam2=W(Q16(RTC), 1.04),
      fx=[("signs", "w:trunk,", ["TRUNK", "TAIL"], 0, "wait:2.0")]),
    S("river", RTC, "With his trunk! Up, up, up!", part=3, tag="with his trunk", hide=["mama"], pcam=RTV, cam2=W(RTC, 1.08),
      props=[BURST("bu2", "river", 110, -50, .55)], fx=[("face", 0.02, "tumble", "happy"), TRUNK_UP("w:trunk!"), SHOW("w:Up,:1", "#{p}bu2_w", "a trumpet burst"), PULSE("w:up!", "#{p}bu2", 1.2, 1, "0px 0px")],
      words=[("w:trunk!", "TRUNK!", .3, .2, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", WIDE, "Mama rumbles, let's go! And they walk together.", part=3, tag="let's go rumble", pcam=FARP, pcam2=(1040, FARP[1], 1560), cam2=(960, 560, 1840),
      props=[RUM_M("lg", True, .6)], fx=[SHOW("w:rumbles,", "#{p}lg_w", "a let's-go rumble"), *ROLL("w:rumbles,", "#{p}lg", 2), FLAP("w:go!", "mama", 2),
                                          ("to", "w:And", "#{p}lg", {"opacity": 0, "duration": .3}, "the rumble fades"), ("walk", "w:walk", "tumble", 330, 2.0)],
      words=[("w:go!", "LET'S GO!", .5, .2, 1.0, "sun", (.7, .32), .85)]),
    S("savanna", MCR, "Mama flaps her ears, as she rumbles. Let's go, Tumble!", part=3, tag="Mama flaps, let's go", hide=["tumble"], pcam=MVR, pcam2=W(MVR, 1.04), cam2=W(MCR, .94),
      props=[RUM_M("lg2", True)], fx=[FLAP("w:flaps", "mama", 3), SHOW("w:rumbles.", "#{p}lg2_w", "a rumble"), *ROLL("w:rumbles.", "#{p}lg2", 2)],
      words=[("w:go,", "LET'S GO!", .32, .16, 1.0, "sun", (.5, .3), .85)]),
    S("river", RTC, "Let's count Tumble's trumpets! One, two, three!", part=3, q=True, tag="count the trumpets", hide=["mama"], pcam=W(RTV, 1.2), cam2=W(RTC, .92),
      fx=[TOOT("w:One,"), TOOT("w:two,"), TOOT("w:three!")],
      words=[("w:One,", "1", .2, .2, 1.1, "sun", (.2, .3), 1.0), ("w:two,", "2", .4, .2, 1.1, "sun", (.4, .3), 1.0), ("w:three!", "3", .6, .2, 1.1, "sun", (.6, .3), 1.0)]),
    S("zoo_eve", say="Lift your arm like a trunk, and wave it up high!", part=3, q=True, tag="arm like a trunk", pause=2.8, fx=[("hop", "w:Lift", "milo"), ("hop", "w:high!", "milo")],
      words=[("w:trunk,", "UP HIGH!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 1300)),
    S("bigtree", BTC, "Say it with me. Elephants trumpet!", part=3, q=True, tag="say it: trumpet", hide=["mama"], pcam=BTV, pcam2=W(BTV, 1.04), cam2=W(BTC, 1.1),
      props=[BURST("bu3", "bigtree", 110, -50, .55)], fx=[TRUNK_UP("w:trumpet!"), SHOW("w:trumpet!", "#{p}bu3_w", "a trumpet burst")], words=[("w:Say", "SAY IT!", .22, .2, 1.1, "sun", (.5, .35), .9)]),
    S("bigtree", BTQ, "Quick check! When elephants say hello, do they flap their ears? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, pcam=BTPQ, pcam2=W(BTPQ, 1.02), cam2=W(BTQ, .98),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", TC, "Yes! Flap, flap! You remembered!", part=3, tag="you remembered", hide=["mama"], pcam=W(TV, .9), cam2=W(TC, 1.04),
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Yes!", "tumble"), FLAP("w:remembered!", "tumble", 2)], words=[("w:Yes!", "YES!", .74, .22, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Three ways to talk! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("savanna", MQ, "Is an elephant's rumble a low sound, or a squeaky sound?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["tumble"], pcam=MVQ, cam2=W(MQ, .94),
      fx=[("signs", "w:low", ["LOW", "SQUEAKY"], 0, "wait:2.0")]),
    S("paper", BELEC, "A low sound! Rumble!", part=4, tag="quiz 1: low", pcam=BELECP, cam2=W(BELEC, 1.04), props=[BELE()],
      fx=[*ROLL("w:low", "#{p}be-rm", 2)], words=[("w:low", "LOW!", .76, .14, 1.2, "sun", (.5, .32), 1.0)]),
    S("paper", Q16(FEELC), "What can elephants feel rumbles with? Their feet, or their wings?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=Q9(FEELCP), cam2=W(Q16(FEELC), 1.04),
      props=[FEEL()], fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), ("signs", "w:feet,", ["FEET", "WINGS"], 0, "wait:2.0")]),
    S("paper", FEELC, "Their feet!", part=4, tag="quiz 2: feet", pcam=FEELCP, cam2=W(FEELC, 1.04), props=[FEEL()],
      fx=[SHOW(0.0, "#{p}fb-w1"), SHOW(0.0, "#{p}fb-w2"), SHOW(0.0, "#{p}fb-w3"), SHOW("w:feet!", "#{p}fb-spark", "sparks round the foot")], words=[("w:feet!", "FEET!", .5, .1, 1.2, "sun", (.5, .31), 1.0)]),
    S("savanna", SAVQ, "How do elephants say hello? Flap their ears, or jump up high?", part=4, q=True, tag="quiz 3", pause=3.2, move=CLOSE, pcam=SAVPQ, cam2=W(SAVQ, .96),
      fx=[("signs", "w:Flap", ["EARS", "JUMP"], 0, "wait:2.0")]),
    S("savanna", SAV2, "Flap their ears!", part=4, tag="quiz 3: ears", move=CLOSE, pcam=SAVP, cam2=W(SAV2, .96),
      fx=[FLAP("w:Flap", "mama", 3), FLAP("w:Flap", "tumble", 3)], words=[("w:ears!", "EARS!", .5, .2, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 620, 1800), "Elephants rumble low and far, feel rumbles with their feet, and flap and trumpet to say hello and play. You found all three ways!", part=4, trans="iris", tag="recap",
      pcam=(960, 820, 2000), cam2=(960, 630, 1900), props=RECAP(),
      fx=[PULSE("w:rumble", "#{p}ra", 1.1, 1), PULSE("w:feel", "#{p}rf", 1.1, 1), PULSE("w:trumpet", "#{p}rb", 1.15, 1, "0px 0px")],
      words=[("w:rumble", "1", .2, .2, 1.1, "sun", (.25, .3), 1.0), ("w:feel", "2", .5, .2, 1.1, "sun", (.5, .35), 1.0), ("w:trumpet", "3", .8, .2, 1.1, "sun", (.75, .3), 1.0)]),
    S("zoo_eve", say="Rumble low. Feel the floor. And flap your ears!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Rumble", "milo"), ("hop", "w:Feel", "milo"), ("hop", "w:flap", "milo")],
      words=[("w:flap", "FLAP!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("savanna", W(SAV2, 1.04), "Thank you, Tumble and Mama! Have a happy day of rumbling and trumpeting!", part=4, tag="goodbye tumble", move=CLOSE, pcam=W(SAVP, 1.04), cam2=W(SAV2, 1.1),
      fx=[("nod", "w:Thank", "tumble"), ("nod", "w:Mama!", "mama"), ("hop", "w:happy", "tumble"), FLAP("w:rumbling", "mama", 2), FLAP("w:trumpeting!", "tumble", 2)],
      words=[("w:happy", "HAPPY DAY!", .4, .2, 1.0, "sun", (.5, .35), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .16, .66, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep25_short1", "title": "What Is an Elephant Rumble?", "band": ("WHAT IS A", "RUMBLE?"), "thumb_text": "SO LOW!", "part": 1,
     "extra_first": [S("paper", BELEC, "What is an elephant rumble?", part=1, q=True, tag="hook: what is a rumble?", pcam=BELECP, pcam2=W(BELECP, 1.06), cam2=W(BELEC, 1.04),
                       props=[BELE()], fx=[*ROLL(0.2, "#{p}be-rm", 2)], words=[("w:elephant", "?", .86, .2, 1.8, "sun", (.8, .36), 1.5)])]},
    {"id": "zc_ep25_short2", "title": "Can Elephants Hear With Their Feet?", "band": ("WITH THEIR", "FEET?"), "thumb_text": "FEEL IT!", "part": 2,
     "extra_first": [S("paper", FEELC, "Can elephants hear with their feet?", part=2, q=True, tag="hook: with their feet?", pcam=FEELCP, pcam2=W(FEELCP, 1.06), cam2=W(FEELC, 1.04),
                       props=[FEEL()], fx=[*WAVES(0.3)], words=[("w:their", "?", .86, .2, 1.8, "sun", (.8, .36), 1.5)])]},
    {"id": "zc_ep25_short3", "title": "How Do Elephants Say Hello?", "band": ("HOW DO THEY", "SAY HELLO?"), "thumb_text": "FLAP, FLAP!", "part": 3,
     "extra_first": [S("savanna", TC2, "How do elephants say hello?", part=3, q=True, tag="hook: say hello?", move=CLOSE, hide=["mama"], pcam=W(TV2, 1.25), pcam2=W(TV2, 1.3), cam2=W(TC2, 1.04),
                       fx=[FLAP(0.3, "tumble", 3)], words=[("w:say", "?", .2, .22, 1.8, "sun", (.25, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep25": {"place": "savanna", "cam": (960, 690, 1100), "actors": [("tumble", 640, 936, .6, False, "")], "props": [(A.rumble, 960, 720, .85)],
                "words": [("RUMBLE!", 1480, 190, 170, "sun")]},
    "zc_ep25_short1": {"place": "paper", "cam": (920, 700, 1400), "props": [(A.boardele, 760, 900, .7)], "words": [("SO LOW!", 540, 1600, 180, "sun")]},
    "zc_ep25_short2": {"place": "paper", "cam": (960, 640, 1300), "props": [(A.feel, 960, 650, 1.0)], "words": [("FEEL IT!", 540, 1600, 180, "sun")]},
    "zc_ep25_short3": {"place": "savanna", "cam": (722, 760, 1020), "actors": [("tumble", 640, 936, .6, False, 'gsap.set("#P-ear",{rotation:-24,svgOrigin:"250 -590"});')], "words": [("FLAP, FLAP!", 540, 1650, 150, "sun")]},
}
