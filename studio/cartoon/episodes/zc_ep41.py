"""zc_ep41: "Why Do Owls Have Such Big Eyes?" - a cartoon fact lesson (2D, Night forest week: Hazel the hedgehog and her owl friend; docs/CARTOON_RUN.md
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D music-and-sync process ("beat").
Cold open on the promise: two big round eyes open in the dark tree hole: "Why do owls have such big eyes?", answer signs inside the first 20 s.
Milo says his name once after the hook; the main intro right after the hook and again as the last four shots, both entering on a cut; Milo's
like-and-subscribe goodbye right before the closing intro, the goodbye before it without "Bye-bye". Three parts ("the owl's three eye secrets"),
each cut whole into one Short:
1. big eyes catch the light: an owl's eyes are huge for its head; most owls are awake at night; big eyes let in lots of light, so the owl can see
   even after the sun goes down; the eyes are at the front of the face, looking forward, like ours,
2. the eyes stay still: an owl cannot move or roll its eyes; they are long, like tubes, not round like balls, fixed in place, pointing straight
   ahead; so the owl moves its whole head to look,
3. the head turns far: very far round, to either side, but not all the way round; up and down too.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro. The owl has no voice and never talks (as in za_ep40); Hazel is
there, silent. The adventure za_ep40 (live) said in one line each that owls are awake at night, see in the dark with big eyes and turn the head
far round: this lesson is the full lesson on the eyes (light, the tube shape, the head turn); upload_guard did not flag a same-topic clash.

FACTS, read at the source on Dec 11 2026, about 1:55 PM ET (pages read by the session's page reader after a web search returned the URLs; quoted
verbatim, each under 125 characters; all six loaded fully):
 [ABC]  American Bird Conservancy, "'Owl' Be Seeing You: Amazing Facts About Owl Eyes" (abcbirds.org): "Owls' enormous eyes help them take in
   enough light to see, even after the sun sets.";  "Owls' eyeballs aren't really balls at all. They're more elongated than human eyes";
   "an owl's eyes are fixed in place, pointing straight ahead.";  "These rigid rings prevent owls from being able to move their eyes";
   "both of which are located facing forward on the front of the head, like our own.";  "They can't literally turn their heads all the way
   around";  "they can rotate them 270 degrees (three quarters of a full circle) in either direction";  "plus 90 degrees up and down.";
   "Most of them hunt at night." (not said: hunting).
 [MDC]  Missouri Department of Conservation, Owl Facts (mdc.mo.gov): "Relatively speaking, an owl's eyes and pupils are huge and let in lots of
   light, producing excellent night vision.";  "owls' eyes are fixed and can't turn.";  "Owls can rotate their heads to about 270 degrees";
   "Unlike other birds' eyes, owl eyes look forward".
 [SDZ]  San Diego Zoo Wildlife Alliance, Owl (animals.sandiegozoo.org/animals/owl): "the eyes are so big in comparison to the head that there is
   little room for eye muscles";  "Instead, owls move their entire head";  "most owls turn their head no more than 270 degrees in either
   direction.";  "we know that most are nocturnal";  "Wildlife that are active at night usually have large eyes that let them make use of any
   available light."
 [NG]   National Geographic, "How Owls Twist Their Heads Almost 360 Degrees" (2013): "These birds have fixed eye sockets, which means their eyeballs
   can't rotate";  "owls can rotate their necks a maximum of 270 degrees".
 [RWN]  Forest Preserve District of Will County, "Nature curiosity: How do owls turn their heads so far?" (reconnectwithnature.org): "owl's eyes are
   elongated tubes that are fixed in their eye sockets by bone.";  "an owl cannot turn or roll its eyes.";  "Many owl species are capable of
   turning their heads 270 degrees in either direction."
 [DU]   Washington State University, Ask Dr. Universe (askdruniverse.wsu.edu, 2018): "Owls can't move their eyeballs around in their eye sockets
   very well";  "They also have eyes that are positioned on the front of their heads".
 Said as: an owl's eyes are very big for its head [SDZ, MDC]; most owls are awake at night [SDZ]; big eyes let in lots of light, so the owl can see
 even in the dark [MDC, ABC, SDZ]; the big eye catches more light than a little eye (the card's picture of "huge ... let in lots of light"); the
 eyes are at the front of the face, looking forward, like yours [ABC, MDC, DU]; an owl cannot move or roll its eyes [MDC, NG, RWN, ABC]; your
 eye is round like a ball, an owl's eye is long, like a tube [ABC "more elongated than human eyes", RWN "elongated tubes"]; the eyes stay still,
 pointing straight ahead [ABC]; so the owl turns its whole head [SDZ, MDC]; very far round, this way and that way [ABC, SDZ, RWN "either
 direction"]; most of the way round the circle (the dial shows 270 of 360) [ABC "three quarters of a full circle", MDC, NG]; but not all the
 way round [ABC, SDZ]; up and down too [ABC].
 Read but NOT said: the 270 and 90 degree numbers (shown on the dial, said as "very far round, most of the way round, not all the way"), hunting
 and prey, eye muscles, the rigid rings (sclerotic rings), third eyelids, the neck's blood vessels. "You can move your eyes" is about the
 viewer (no source needed). The blinks counted are the story's picture. The owl is "she", as in za_ep40.
 Kid safety: nobody is hurt, lost, scared or stuck; the night wood is calm and moonlit; the owl is friendly; nothing hunts or chases. Copy-me
 moves on the spot: make big round eyes, look this way and that way with your eyes, keep your eyes still and turn your head slowly, not too far.
 Spelling "color" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep17            # kit.PT / BOX for "hedgehog", the night-wood helpers
import art_za_ep29            # moonpond
import art_za_ep40 as A40     # the owl rig, the owlwood place, holeeyes (read only)
import art_zc_ep41 as A       # lightcard, eyeshapes, turnclock, owlface
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep40: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END camera)."""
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
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3: w[6] = (w[6][0], .3)       # 9:16: never under the two-line title band (stills P r1: words at .2-.26 sat on it)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep41", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Owls Have Such Big Eyes?", "thumb_text": "WHO'S THERE?", "series": "Animal Facts with Milo",
      "description": ("Why do owls have such big eyes? Two big round eyes open in a dark tree hole... it is an owl! Find out her three eye secrets "
                      "with Milo the bluebird and Hazel the hedgehog: a gentle night forest animal lesson for ages 2-6, with answer signs, "
                      "thinking time, moves to copy and a quiz at the end.\n"
                      "Kids learn that an owl's eyes are very big for its head and let in lots of light, so the owl can see even at night, when most "
                      "owls are awake; that an owl cannot move or roll its eyes, because they are long, like tubes, and stay still, pointing straight "
                      "ahead; and that an owl turns its whole head instead, very far round, this way and that way, but not all the way round.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAmerican Bird Conservancy (Amazing Facts About Owl Eyes); Missouri Department of Conservation "
                      "(Owl Facts); San Diego Zoo Wildlife Alliance (Owl); National Geographic (How Owls Twist Their Heads); Forest Preserve District "
                      "of Will County (How do owls turn their heads so far?); Washington State University, Ask Dr. Universe (owls)."),
      "tags": ["why do owls have big eyes", "owl eyes for kids", "can owls move their eyes", "owl head turn", "owl facts for kids",
               "night animals for kids", "nocturnal animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
# The owl (art_za_ep40 "owl", kit.BOX (-160, 160, -462)): front view, feet on y 0. On owlwood's branch (top at y 600 between x 820 and 1360).
BR = 600
OWX, OWS = 1060, .9
OW = ("owl", "owl", OWX, BR, OWS, False)
HZ = ("hazel", "hedgehog", 700, 945, .72, False)
STAGES = {
    "owlwood": [OW, HZ],
    "moonpond": [("hazel", "hedgehog", 760, 948, .72, True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)
NOHZ = ["hazel"]

HOLE = (1520, 450)
HEYES = lambda: prop("he", A40.holeeyes, HOLE[0], HOLE[1], 1.0, p=(HOLE[0], HOLE[1], 1.0))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def EYES_ON(at): return ("to", at, "#{p}he-eyes", {"opacity": 1, "duration": .25}, "two big round eyes open in the dark")
def EYES_SHOWN(): return ("fromto", 0.02, "#{p}he-eyes", {"opacity": 1}, {"opacity": 1, "duration": .05}, "")
def HBLINK(at, n=1, gap=.5): return ("to", at, "#{p}he-lids", {"keyframes": [{"opacity": 1, "duration": .08}, {"opacity": 0, "duration": .08}, {"opacity": 0, "duration": gap}] * n}, "the eyes in the hole blink")
def BLINK(at, n=1, who="owl"):      # the owl blinks: both lids shut and open
    return ("to", at, f"#{{p}}{who}-eyeL-lid,#{{p}}{who}-eyeR-lid", {"keyframes": [{"opacity": 1, "duration": .1}, {"opacity": 0, "duration": .1}, {"opacity": 0, "duration": .3}] * n}, f"{who} blinks")
def BIGEYES(at, n=2, who="owl"): return PULSE(at, f"#{{p}}{who}-eyeL,#{{p}}{who}-eyeR", 1.15, n)
def HEADTURN(at, who="owl", hold=1.2, deg=14):     # the owl turns her head far round (her face turns away and comes back)
    return [("to", at, f"#{{p}}{who}-face", {"opacity": 0, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "the owl turns her head far round"),
            ("to", at, f"#{{p}}{who}-back", {"opacity": 1, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, ""),
            ("to", at, f"#{{p}}{who}-head", {"rotation": deg, "svgOrigin": "0 -230", "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, "")]
def TILTH(at, deg=12, who="owl", d=.4, hold=.8):    # the owl tilts her head (looks at something) and back, the eyes stay as they are
    return ("to", at, f"#{{p}}{who}-head", {"rotation": deg, "svgOrigin": "0 -230", "duration": d, "yoyo": True, "repeat": 1, "repeatDelay": hold}, f"{who} turns her head")
def UPDOWN(at, dy, who="owl", hold=.8):             # the owl looks up (-) or down (+): the head lifts or dips a little
    return ("to", at, f"#{{p}}{who}-head", {"y": dy, "duration": .35, "yoyo": True, "repeat": 1, "repeatDelay": hold}, f"{who} looks up or down")
def WINGS(at, n=2, who="owl"): return ("to", at, f"#{{p}}{who}-wl,#{{p}}{who}-wr", {"rotation": 8, "svgOrigin": "0 -250", "duration": .25, "yoyo": True, "repeat": 2 * n - 1}, f"{who} ruffles her wings")
def OWL_IN(at): return [("fromto", 0.02, "#{p}owl", {"opacity": 0}, {"opacity": 0, "duration": .05}, ""),
                        ("to", at, "#{p}owl", {"opacity": 1, "duration": .4}, "the owl comes out onto her branch")]
def PUPILS(at, dx, n=1):            # Milo moves his eyes this way and that way
    return ("to", at, "#{p}milo-eyeL-pupil,#{p}milo-eyeR-pupil", {"x": dx, "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .3}, "Milo moves his eyes")
def DIAL(at, d=3.0, to=270, nm="tc"): return [("to", at, f"#{{p}}{nm}-hand", {"rotation": to, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, "the little owl head goes round the circle"),
                                              ("to", at, f"#{{p}}{nm}-head", {"rotation": -to, "svgOrigin": "0 -230", "duration": d, "ease": "sine.inOut"}, "")]      # the little head stays upright


# ------------------------------------------------------------------ props and cameras (16:9: (x, y, width); 9:16: (x, y, height))
OB = C("owlwood", "owl", "all", 1150, 0, 40); OBP = WV("owlwood", ["owl"], floor=.68, top=.46, pad=.3)          # the owl on her branch
OQ = C("owlwood", "owl", "all", 1450, 0, -70); OQP = (1060, 200, 2000)         # questions: room for the signs on top
OH = C("owlwood", "owl", "head", 720, 0, 40); OHP = V("owlwood", "owl", "head", 1150, 0, 60)                    # her face
OWIDE = (960, 640, 1900); OWIDEP = (880, 520, 2400)                 # the owl up on her branch, Hazel below (9:16 set by hand: a WV view reached above the sky's top at y -900, stills P r3)
HOOKC = (HOLE[0] - 60, HOLE[1] + 10, 800); HOOKP = (HOLE[0], HOLE[1] + 140, 1300)                               # the tree hole
BRD = (960, 560, 1700); BRDP = (960, 560, 1600)                                                                  # a picture board, filling the picture
LIGHT = lambda s=1.0, nm="lc", x=960, y=560, px=960, py=560, ps=.74, hid=False: prop(nm, A.lightcard, x, y, s, hid, p=(px, py, ps))
SHAPE = lambda s=1.0, nm="es", x=880, y=560, px=920, py=560, ps=.6, hid=False: prop(nm, A.eyeshapes, x, y, s, hid, p=(px, py, ps))
CLOCK = lambda s=1.0, nm="tc", x=960, y=600, px=960, py=640, ps=.9, hid=False: prop(nm, A.turnclock, x, y, s, hid, p=(px, py, ps))
DEYES = lambda x=200, y=620, s=1.5: prop("de", A40.darkeyes, x, y, s, p=(x, y, s))
PONDC = (760, 600, 1600); PONDP = (520, 700, 1700)                                                               # the pond: Hazel, and two big eyes up in the far tree
DIALC = (960, 560, 1500); DIALP = (960, 620, 1400)


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: two big eyes in the dark tree)
    S("owlwood", HOOKC, "Why do owls have such big eyes? Look! Two big, round eyes, in the dark tree!", q=True, tag="hook: two big eyes",
      pcam=HOOKP, cam2=W(HOOKC, .9), pcam2=W(HOOKP, .94), hide=["owl", "hazel"], props=[HEYES()],
      fx=[EYES_ON(0.15), HBLINK("w:Look!", 1), PULSE("w:round,", "#{p}he-eyes", 1.1, 2)],
      words=[("w:eyes?", "?", .78, .3, 1.6, "sun", (.5, .26), 1.3)]),
    S("owlwood", Q20(HOOKC), "Are these eyes big, or little? What do you think?", q=True, tag="hook: big or little?", pause=3.2,
      pcam=HOOKP, cam2=W(Q20(HOOKC), 1.06), pcam2=W(HOOKP, 1.06), hide=["owl", "hazel"], props=[HEYES()],
      fx=[EYES_SHOWN(), HBLINK(0.6, 1), ("signs", "w:big,", ["BIG", "LITTLE"], 0, "wait:2.0"), HBLINK("wait:0.8", 1)]),
    S("zoo_eve", say="Big! I'm Milo the bluebird. Let's find out why!", q=True, tag="hook: Milo", fx=[("hop", "w:Big!", "milo"), ("hop", "w:why!", "milo")],
      words=[("w:why!", "WHY?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("owlwood", OWIDE, "Out comes an owl, onto her branch! Hazel the hedgehog says hello. The owl has three eye secrets. Let's find them!", q=True,
      tag="meet the owl", pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .96), props=[HEYES()],
      fx=[EYES_SHOWN(), *OWL_IN("w:Out"), ("to", "w:Out", "#{p}he-eyes", {"opacity": 0, "duration": .3}, ""), ("face", 0.02, "hazel", "happy"),
          ("lookat", 0.1, "hazel", -14), ("nod", "w:hello.", "hazel"), WINGS("w:three", 2)],
      words=[("w:three", "1, 2, 3!", .32, .3, .9, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: big eyes catch the light
    S("owlwood", OB, "Here is the first secret. Look at the owl's eyes. They are so big, for her head!", part=1, q=True, tag="secret 1: big eyes",
      pcam=OBP, cam2=W(OB, .88), pcam2=W(OBP, .9), hide=NOHZ, fx=[BLINK(0.4), BIGEYES("w:big,", 2)],
      words=[("w:big,", "SO BIG!", .78, .3, 1.0, "sun", (.5, .3), .9)]),
    S("owlwood", Q20(OQ), "Hmm. When are most owls awake? In the sunny day, or at night?", part=1, q=True, tag="question 1a: day or night", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), WINGS(1.4, 1), ("signs", "w:day,", ["DAY", "NIGHT"], 1, "wait:2.0")]),
    S("owlwood", OWIDE, "At night! Most owls are awake at night, when it is dark. Hazel is awake at night, too!", part=1, tag="awake at night",
      pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .94),
      fx=[BLINK("w:night!", 1), ("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), ("hop", "w:Hazel", "hazel"), BIGEYES("w:dark.", 1)],
      words=[("w:night!", "NIGHT!", .32, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", BRD, "Big eyes let in lots of light. Look! Moonlight goes into the big eye, and into the little eye.", part=1, tag="board: moonlight into the eyes",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[LIGHT()],
      fx=[PULSE("w:light.", "#{p}lc-moon", 1.15, 2), SHOW("w:big:2", "#{p}lc-rb", "moonlight into the big eye"), PULSE("w:big:2", "#{p}lc-big", 1.06, 1),
          SHOW("w:little", "#{p}lc-rs", "moonlight into the little eye"), PULSE("w:little", "#{p}lc-small", 1.12, 1)],
      words=[("w:Moonlight", "MOONLIGHT!", .66, .2, .9, "sun", (.62, .24), .8)]),
    S("paper_blue", Q20(BRD), "Hmm. Which eye catches more light? The big eye, or the little eye?", part=1, q=True, tag="question 1b: which eye", pause=3.2,
      pcam=W(BRDP, 1.1), cam2=W(Q20(BRD), 1.04), pcam2=W(BRDP, 1.14), props=[LIGHT(.9, py=700, ps=.66)],
      fx=[("fromto", 0.02, "#{p}lc-rb,#{p}lc-rs", {"opacity": 1}, {"opacity": 1, "duration": .05}, ""), PULSE(0.6, "#{p}lc-moon", 1.12, 2),
          ("signs", "w:big", ["BIG", "LITTLE"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "The big eye! A big eye catches lots of light, so the owl can see, even at night.", part=1, tag="the big eye catches more light",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[LIGHT()],
      fx=[("fromto", 0.02, "#{p}lc-rb,#{p}lc-rs", {"opacity": 1}, {"opacity": 1, "duration": .05}, ""), PULSE("w:big", "#{p}lc-rb", 1.06, 2),
          PULSE("w:see,", "#{p}lc-big", 1.08, 2)],
      words=[("w:lots", "LOTS OF LIGHT!", .66, .2, .8, "sun", (.62, .24), .7)]),
    S("owlwood", OH, "Let's count the owl's blinks. One, two, three!", part=1, q=True, tag="count the blinks", pcam=OHP, cam2=W(OH, .92), pcam2=W(OHP, .94), hide=NOHZ,
      fx=[BLINK("w:One,"), BLINK("w:two,"), BLINK("w:three!")],
      words=[("w:One,", "1", .72, .26, .75, "sun", (.3, .24), .7), ("w:two,", "2", .82, .26, .75, "sun", (.5, .24), .7), ("w:three!", "3", .92, .26, .75, "sun", (.7, .24), .7)]),
    S("zoo", say="Make your eyes big and round, like an owl. Big owl eyes! Blink, blink!", part=1, q=True, tag="make big owl eyes", pause=2.8,
      fx=[("hop", "w:Make", "milo"), PULSE("w:round,", "#{p}milo-eyeL,#{p}milo-eyeR", 1.15, 2), ("face", "w:Big", "milo", "wow"),
          ("to", "w:Blink,:1", "#{p}milo-eyeL-lid,#{p}milo-eyeR-lid", {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 3}, "Milo blinks"), ("hop", "wait:1.2", "milo")],
      words=[("w:Big", "BIG EYES!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("owlwood", W(OB, .96), "And look where her eyes are. At the front of her face, looking forward, just like yours!", part=1, tag="eyes at the front",
      pcam=OBP, cam2=W(OB, .86), pcam2=W(OBP, .88), hide=NOHZ, fx=[BIGEYES("w:front", 2), BLINK("w:forward,"), TILTH("w:yours!", -8)],
      words=[("w:yours!", "LIKE YOU!", .78, .3, .9, "sun", (.5, .3), .8)]),
    S("owlwood", Q20(OQ), "Hmm. Where are the owl's eyes? At the front of her face, or on top of her head?", part=1, q=True, tag="question 1c: front or top", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), ("signs", "w:front", ["FRONT", "TOP"], 0, "wait:2.0")]),
    S("owlwood", OH, "At the front! Two big eyes, side by side.", part=1, tag="at the front", pcam=OHP, cam2=W(OH, .94), pcam2=W(OHP, .96), hide=NOHZ,
      fx=[BIGEYES("w:front!", 2), BLINK("w:side")],
      words=[("w:front!", "FRONT!", .82, .3, .9, "sun", (.5, .24), .8)]),
    S("owlwood", OB, "Say it with me. Big eyes see at night!", part=1, q=True, tag="say it: big eyes see at night", pcam=OBP, cam2=W(OB, .94), pcam2=W(OBP, .95), hide=NOHZ,
      fx=[BIGEYES("w:Big", 1), BLINK("w:night!")],
      words=[("w:Say", "SAY IT!", .78, .3, 1.0, "sun", (.5, .3), .9)]),
    S("owlwood", Q20(OQ), "Quick check! Why are an owl's eyes so big? To see in the dark, or to smell?", part=1, q=True, tag="question 1d", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), ("signs", "w:see", ["SEE", "SMELL"], 0, "wait:2.0")]),
    S("owlwood", OWIDE, "To see in the dark! Great job, friends!", part=1, tag="great job 1", pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .96),
      fx=[BIGEYES("w:see", 1), ("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), ("hop", "w:Great", "hazel"), WINGS("w:Great", 2)],
      words=[("w:Great", "GREAT!", .32, .3, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the eyes stay still
    S("zoo_eve", say="Here is the second secret. But first, can you move your eyes? Look this way, and that way!", part=2, q=True, tag="secret 2: move your eyes", pause=2.6,
      fx=[("hop", "w:second", "milo"), PUPILS("w:this", -14), PUPILS("w:that", 14), PUPILS("wait:0.4", -14), ("hop", "wait:1.6", "milo")],
      words=[("w:Look", "LOOK!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("owlwood", OH, "Now look at the owl. Her eyes stay still. An owl cannot move her eyes!", part=2, tag="her eyes stay still", pcam=OHP, cam2=W(OH, .92), pcam2=W(OHP, .94), hide=NOHZ,
      fx=[BLINK(0.4), PULSE("w:still.", "#{p}owl-eyeL,#{p}owl-eyeR", 1.08, 2), BLINK("w:cannot")],
      words=[("w:still.", "STAY STILL!", .82, .3, .8, "sun", (.5, .24), .7)]),
    S("owlwood", Q20(OQ), "Hmm. Can an owl roll her eyes, this way and that way? Yes, or no?", part=2, q=True, tag="question 2a: roll her eyes?", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("owlwood", OB, "No! Her eyes stay still, looking straight ahead.", part=2, tag="no: straight ahead", pcam=OBP, cam2=W(OB, .9), pcam2=W(OBP, .9), hide=NOHZ,
      fx=[BIGEYES("w:still,", 1), BLINK("w:straight")],
      words=[("w:No!", "NO!", .78, .3, 1.1, "sun", (.5, .3), 1.0)]),
    S("paper", BRD, "Why? Your eye is round, like a ball. And an owl's eye is long, like a tube!", part=2, tag="board: a ball and a tube",
      pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04), props=[SHAPE()],
      fx=[PULSE("w:ball.", "#{p}es-ball", 1.08, 2), PULSE("w:tube!", "#{p}es-tube", 1.08, 2)],
      words=[("w:ball.", "BALL", .26, .78, .8, "sun", (.3, .7), .7), ("w:tube!", "TUBE", .64, .78, .8, "sun", (.7, .7), .7)]),
    S("paper", (760, 560, 1250), "A round ball can roll around. But a long tube stays still, pointing straight ahead.", part=2, tag="board: the ball rolls, the tube points ahead",
      pcam=(780, 560, 520), cam2=(1160, 560, 1250), pcam2=(1170, 570, 800), props=[SHAPE()],      # a pan from the ball to the tube (render 1: 13.5 s with no visual change on one board view; Short 2 renders 1-2: 8.2 s: the pale board reads as no change to pace_check, so 9:16 starts very close on the ball's blue iris and pulls back to the tube)
      fx=[SHOW("w:roll", "#{p}es-roll", "an arrow: a ball can roll"), ("to", "w:roll", "#{p}es-ball", {"rotation": 12, "svgOrigin": "-300 40", "duration": .3, "yoyo": True, "repeat": 3}, "the ball eye rolls"),
          SHOW("w:straight", "#{p}es-ahead", "an arrow: straight ahead"), PULSE("w:still,", "#{p}es-tube", 1.05, 1)],
      words=[("w:ahead.", "STRAIGHT AHEAD!", .92, .26, .7, "sun", (.6, .3), .6)]),
    S("paper", Q20(BRD), "Hmm. Which eye is long, like a tube? Your eye, or the owl's eye?", part=2, q=True, tag="question 2b: which is a tube", pause=3.2,
      pcam=W(BRDP, 1.1), cam2=W(Q20(BRD), 1.04), pcam2=W(BRDP, 1.14), props=[SHAPE(.9, py=720, ps=.52)],
      fx=[PULSE(0.6, "#{p}es-tube", 1.05, 2), ("signs", "w:Your", ["YOURS", "OWL'S"], 1, "wait:2.0")]),
    S("paper", BRD, "The owl's eye! Long, like a tube, and it stays still.", part=2, tag="the owl's eye is the tube", pcam=BRDP, cam2=W(BRD, 1.04), pcam2=W(BRDP, 1.04),
      props=[SHAPE()], fx=[PULSE("w:owl's", "#{p}es-tube", 1.1, 2), SHOW("w:still.", "#{p}es-ahead", "the straight-ahead arrow")],
      words=[("w:owl's", "OWL'S EYE!", .62, .2, .8, "sun", (.5, .24), .7)]),
    S("owlwood", W(OB, 1.04), "So how does the owl look at the moon? She turns her whole head!", part=2, tag="she turns her whole head",
      pcam=OBP, cam2=W(OB, .94), pcam2=W(OBP, .94), hide=NOHZ, fx=[BLINK(0.4), *HEADTURN("w:turns", hold=1.4)],
      words=[("w:whole", "WHOLE HEAD!", .78, .3, .9, "sun", (.5, .3), .8)]),
    S("zoo", say="Keep your eyes still, and turn your head, like an owl. Slowly! Turn, turn!", part=2, q=True, tag="turn your head like an owl", pause=2.8,
      fx=[("hop", "w:Keep", "milo"), ("to", "w:turn:1", "#{p}milo", {"rotation": -8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Milo turns slowly"),
          ("hop", "wait:0.8", "milo"), ("hop", "wait:1.8", "milo")],
      words=[("w:Turn,", "TURN!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("owlwood", OWIDE, "Hazel says hello, down below. The owl turns her head, and looks down at Hazel!", part=2, tag="she looks down at Hazel",
      pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .95),
      fx=[("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), ("hop", "w:hello,", "hazel"), TILTH("w:turns", -14, hold=1.6), UPDOWN("w:down:2", 12, hold=1.0)],
      words=[("w:Hazel!", "HELLO!", .32, .3, .9, "sun", (.5, .3), .8)]),
    S("owlwood", OB, "Say it with me. Owl eyes stay still!", part=2, q=True, tag="say it: owl eyes stay still", pcam=OBP, cam2=W(OB, .94), pcam2=W(OBP, .95), hide=NOHZ,
      fx=[BLINK("w:Owl"), BIGEYES("w:still!", 1)],
      words=[("w:Say", "SAY IT!", .78, .3, 1.0, "sun", (.5, .3), .9)]),
    S("owlwood", Q20(OQ), "Quick check! What does an owl turn, to look around? Her eyes, or her head?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), ("signs", "w:eyes,", ["EYES", "HEAD"], 1, "wait:2.0")]),
    S("owlwood", OB, "Her head! Super, friends!", part=2, tag="super 2", pcam=OBP, cam2=W(OB, .92), pcam2=W(OBP, .94), hide=NOHZ,
      fx=[*HEADTURN("w:head!", hold=.8), WINGS("w:Super,", 2)],
      words=[("w:Super,", "SUPER!", .78, .3, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: the head turns far
    S("owlwood", OB, "Here is the third secret. An owl can turn her head very, very far round!", part=3, q=True, tag="secret 3: very far round",
      pcam=OBP, cam2=W(OB, .9), pcam2=W(OBP, .9), hide=NOHZ, fx=[BLINK(0.4), *HEADTURN("w:turn", hold=1.8)],
      words=[("w:far", "SO FAR!", .78, .3, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", DIALC, "Look at the circle. Her head goes round, and round, this far! Most of the way round.", part=3, tag="board: the dial",
      pcam=DIALP, cam2=W(DIALC, .94), pcam2=W(DIALP, .95), props=[CLOCK()],
      fx=[*DIAL("w:round,:1", 3.2), PULSE("w:far!", "#{p}tc-hand", 1.15, 2)],
      words=[("w:far!", "THIS FAR!", .78, .3, .9, "sun", (.5, .2), .8)]),
    S("paper_pink", Q20(DIALC), "Hmm. Can an owl turn her head all the way round? Yes, or no?", part=3, q=True, tag="question 3a: all the way?", pause=3.2,
      pcam=W(DIALP, .9), cam2=W(Q20(DIALC), 1.04), pcam2=W(DIALP, 1.3), props=[CLOCK(.85, py=760, ps=.72)],      # 9:16: a closer start and a long pull-out (Short 3 render 1: 8.5 s with no visual change)
      fx=[("fromto", 0.02, "#{p}tc-hand", {"rotation": 270, "svgOrigin": "0 0"}, {"rotation": 270, "svgOrigin": "0 0", "duration": .05}, ""), ("fromto", 0.02, "#{p}tc-head", {"rotation": -270, "svgOrigin": "0 -230"}, {"rotation": -270, "svgOrigin": "0 -230", "duration": .05}, ""), PULSE(0.6, "#{p}tc-hand", 1.15, 2),
          ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_pink", DIALC, "No! Not all the way round. Very far, but not all the way.", part=3, tag="not all the way round", pcam=DIALP, cam2=W(DIALC, .96), pcam2=W(DIALP, .97),
      props=[CLOCK()], fx=[("fromto", 0.02, "#{p}tc-hand", {"rotation": 270, "svgOrigin": "0 0"}, {"rotation": 270, "svgOrigin": "0 0", "duration": .05}, ""), ("fromto", 0.02, "#{p}tc-head", {"rotation": -270, "svgOrigin": "0 -230"}, {"rotation": -270, "svgOrigin": "0 -230", "duration": .05}, ""),
                           SHOW("w:Not", "#{p}tc-gap", "the part she does not reach"), PULSE("w:but", "#{p}tc-gap", 1.04, 2)],
      words=[("w:No!", "NOT ALL THE WAY", .78, .3, .6, "sun", (.5, .2), .55)]),
    S("owlwood", W(OB, 1.04), "She can turn her head this way, very far. And that way, very far!", part=3, tag="this way and that way", pcam=OBP, cam2=W(OB, .92), pcam2=W(OBP, .93), hide=NOHZ,
      fx=[*HEADTURN("w:this", hold=1.0, deg=-14), *HEADTURN("w:that", hold=1.0, deg=14)],
      words=[("w:that", "THAT WAY!", .78, .3, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say="Turn your head slowly, this way, and that way. Not too far!", part=3, q=True, tag="turn your head slowly", pause=2.6,
      fx=[("hop", "w:Turn", "milo"), ("to", "w:this", "#{p}milo", {"rotation": -8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 1}, "Milo turns this way"),
          ("to", "w:that", "#{p}milo", {"rotation": 8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 1}, "Milo turns that way"), ("hop", "wait:1.2", "milo")],
      words=[("w:slowly,", "SLOWLY!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("owlwood", OWIDE, "She can look up, at the moon, and down, at Hazel!", part=3, tag="up and down", pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .95),
      fx=[("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), UPDOWN("w:up,", -16, hold=.8), UPDOWN("w:down,", 14, hold=.8), ("hop", "w:Hazel!", "hazel")],
      words=[("w:up,", "UP!", .32, .26, .9, "sun", (.3, .32), .8), ("w:down,", "DOWN!", .32, .42, .9, "sun", (.7, .32), .8)]),
    S("owlwood", W(OWIDE, 1.02), "The moon is behind her. She keeps her body still, and turns her head right round, to see the moon!", part=3, tag="she turns to see the moon",
      pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .92), fx=[BLINK(0.4), *HEADTURN("w:turns", hold=1.8), ("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14)],
      words=[("w:moon!", "THE MOON!", .32, .3, .9, "sun", (.5, .3), .8)]),
    S("moonpond", PONDC, "Down by the pond, Hazel looks up. Two big eyes, high in the tree! The owl turns her head, to see Hazel.", part=3, tag="the pond: two eyes in the tree",
      pcam=PONDP, cam2=W(PONDC, .92), pcam2=W(PONDP, 1.04), props=[DEYES()],
      fx=[("face", 0.02, "hazel", "happy"), ("lookat", "w:up.", "hazel", -16), ("to", "w:Two", "#{p}de-eyes", {"opacity": 1, "duration": .25}, "two big eyes in the far tree"),
          ("to", "w:turns", "#{p}de-eyes", {"x": 30, "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": .6}, "the eyes turn to Hazel"), ("hop", "w:Hazel.", "hazel")],
      words=[("w:Two", "BIG EYES!", .62, .26, .9, "sun", (.5, .3), .8)]),
    S("owlwood", Q20(OQ), "Hmm. What helps the owl look all around? Turning her head, or going to sleep?", part=3, q=True, tag="question 3b: turn or sleep", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[TILTH(0.4, 10), ("signs", "w:Turning", ["TURN", "SLEEP"], 0, "wait:2.0")]),
    S("owlwood", OH, "Turning her head! Her eyes stay still, and her head turns far.", part=3, tag="turning her head", pcam=OHP, cam2=W(OH, .94), pcam2=W(OHP, .96), hide=NOHZ,
      fx=[BLINK("w:eyes"), TILTH("w:turns", 12, hold=1.0)],
      words=[("w:Turning", "TURN!", .82, .3, .9, "sun", (.5, .24), .8)]),
    S("owlwood", W(OB, .96), "Let's count the owl's turns. One, two, three!", part=3, q=True, tag="count the turns", pcam=OBP, cam2=W(OB, .9), pcam2=W(OBP, .92), hide=NOHZ,
      fx=[*HEADTURN("w:One,", hold=.3, deg=-14), *HEADTURN("w:two,", hold=.3, deg=14), *HEADTURN("w:three!", hold=.3, deg=-14)],
      words=[("w:One,", "1", .7, .3, .8, "sun", (.3, .26), .7), ("w:two,", "2", .8, .3, .8, "sun", (.5, .26), .7), ("w:three!", "3", .9, .3, .8, "sun", (.7, .26), .7)]),
    S("owlwood", OB, "Say it with me. Owls turn their heads far!", part=3, q=True, tag="say it: owls turn their heads far", pcam=OHP, cam2=W(OB, .94), pcam2=W(OHP, .94), hide=NOHZ,      # 9:16 on her face: the count before it has the same body view (Short 3 render 1: 8.2 s)
      fx=[TILTH("w:turn", -12), BLINK("w:far!")],
      words=[("w:Say", "SAY IT!", .78, .3, 1.0, "sun", (.5, .3), .9)]),
    S("owlwood", Q20(OQ), "Quick check! Does an owl turn her head a little bit, or very far?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=OQP, cam2=W(Q20(OQ), 1.08), pcam2=W(OQP, 1.06), hide=NOHZ, fx=[BLINK(0.4), ("signs", "w:little", ["A LITTLE", "VERY FAR"], 1, "wait:2.0")]),
    S("owlwood", OWIDE, "Very far! Hooray for the owl, with the big, round eyes!", part=3, tag="hooray for the owl", pcam=OWIDEP, cam2=W(OWIDE, 1.04), pcam2=W(OWIDEP, .96),
      fx=[*HEADTURN("w:Very", hold=.6), ("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), ("hop", "w:Hooray", "hazel"), WINGS("w:Hooray", 2), BIGEYES("w:round", 1)],
      words=[("w:Hooray", "HOORAY!", .32, .3, 1.1, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "Big eyes catch the light, the eyes stay still, and the head turns far! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper_blue", Q20(BRD), "Why does an owl have such big eyes? To see at night, or to swim?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=W(BRDP, 1.1), cam2=W(Q20(BRD), 1.04),
      props=[LIGHT(.9, py=700, ps=.66)], fx=[PULSE(0.6, "#{p}lc-big", 1.06, 2), ("signs", "w:see", ["SEE", "SWIM"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "To see at night! Lots of light, for big eyes.", part=4, tag="quiz 1: see at night", pcam=BRDP, cam2=W(BRD, 1.04), props=[LIGHT()],
      fx=[SHOW("w:see", "#{p}lc-rb", "moonlight into the big eye"), PULSE("w:big", "#{p}lc-big", 1.08, 2)], words=[("w:night!", "AT NIGHT!", .66, .2, .9, "sun", (.62, .24), .8)]),
    S("owlwood", Q20(OQ), "Can an owl roll her eyes around? Yes, or no?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=OQP, cam2=W(Q20(OQ), 1.08), hide=NOHZ,
      fx=[BLINK(0.4), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("owlwood", OH, "No! Her eyes stay still.", part=4, tag="quiz 2: no", pcam=OHP, cam2=W(OH, .96), hide=NOHZ,
      fx=[BLINK("w:No!"), BIGEYES("w:still.", 1)], words=[("w:No!", "NO!", .82, .3, 1.0, "sun", (.5, .24), .9)]),
    S("paper_pink", Q20(DIALC), "How far can an owl turn her head? A little bit, or very far?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=W(DIALP, 1.12), cam2=W(Q20(DIALC), 1.04),
      props=[CLOCK(.85, py=760, ps=.72)], fx=[PULSE(0.6, "#{p}tc-hand", 1.15, 2), ("signs", "w:little", ["A LITTLE", "VERY FAR"], 1, "wait:2.0")]),
    S("paper_pink", DIALC, "Very far! Round, and round, this far!", part=4, tag="quiz 3: very far", pcam=DIALP, cam2=W(DIALC, .96), props=[CLOCK()],
      fx=[*DIAL("w:Very", 2.4)], words=[("w:far!:2", "VERY FAR!", .78, .3, .9, "sun", (.5, .2), .8)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Big eyes catch the light, owl eyes stay still, and owls turn their heads far. Now you know why!", part=4, tag="recap",
      pcam=(960, 640, 2600), cam2=(960, 600, 1800),
      props=[LIGHT(.55, nm="r1", x=400, y=620, px=960, py=180, ps=.34), SHAPE(.45, nm="r2", x=1010, y=620, px=960, py=640, ps=.34),
             CLOCK(.8, nm="r3", x=1580, y=620, px=960, py=1120, ps=.6)],
      fx=[PULSE("w:Big", "#{p}r1", 1.08, 2), PULSE("w:still,", "#{p}r2", 1.08, 2), PULSE("w:far.", "#{p}r3", 1.08, 2)],
      words=[("w:Big", "1", .2, .24, 1.0, "sun", (.18, .2), .9), ("w:still,", "2", .5, .24, 1.0, "sun", (.18, .5), .9), ("w:far.", "3", .8, .24, 1.0, "sun", (.18, .78), .9)]),
    S("owlwood", OWIDE, "Thank you, owl! Good night, Hazel! See you next time, in the night forest!", part=4, tag="goodbye friends", pcam=OWIDEP, cam2=W(OWIDE, 1.04),
      fx=[BLINK("w:owl!"), ("face", 0.02, "hazel", "happy"), ("lookat", 0.1, "hazel", -14), ("hop", "w:Hazel!", "hazel"), WINGS("w:See", 2)],
      words=[("w:See", "SEE YOU!", .32, .3, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep41_short1", "title": "Why Are an Owl's Eyes So Big?", "band": ("WHY ARE THEY", "SO BIG?"), "thumb_text": "MOONLIGHT!", "part": 1,
     "extra_first": [S("owlwood", OH, "Why are an owl's eyes so big? Look at them!", part=1, q=True, tag="hook: so big?", hide=NOHZ,
                       pcam=OHP, pcam2=W(OHP, .92), cam2=W(OH, .9), fx=[BLINK(0.3), BIGEYES("w:big?", 2), BLINK("w:Look")],
                       words=[("w:big?", "?", .82, .26, 1.4, "sun", (.8, .34), 1.5)])]},
    {"id": "zc_ep41_short2", "title": "Can an Owl Move Its Eyes?", "band": ("CAN IT MOVE", "ITS EYES?"), "thumb_text": "STAY STILL!", "part": 2,
     "extra_first": [S("owlwood", OH, "Can an owl move its eyes? Watch closely!", part=2, q=True, tag="hook: move its eyes?", hide=NOHZ,
                       pcam=OHP, pcam2=W(OHP, .92), cam2=W(OH, .9), fx=[BLINK(0.3), BLINK("w:Watch")],
                       words=[("w:eyes?", "?", .82, .26, 1.4, "sun", (.8, .34), 1.5)])]},
    {"id": "zc_ep41_short3", "title": "How Far Can an Owl Turn Its Head?", "band": ("HOW FAR CAN", "IT TURN?"), "thumb_text": "LOOK BEHIND!", "part": 3,
     "extra_first": [S("owlwood", OH, "How far can an owl turn its head? Watch this!", part=3, q=True, tag="hook: how far?", hide=NOHZ,
                       pcam=OHP, pcam2=W(OHP, .92), cam2=W(OH, .9), fx=[BLINK(0.3), *HEADTURN("w:Watch", hold=.8)],
                       words=[("w:head?", "?", .82, .26, 1.4, "sun", (.8, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep41": {"place": "owlwood", "cam": (1200, 420, 1300), "actors": [], "props": [(A.owlface, 1000, 470, .78)],
                "words": [("WHO'S THERE?", 1330, 940, 135, "sun", -4)]},
    "zc_ep41_short1": {"place": "paper_blue", "cam": (960, 560, 1400), "actors": [], "props": [(A.lightcard, 960, 470, .62)], "words": [("MOONLIGHT!", 540, 1640, 150, "sun")]},
    "zc_ep41_short2": {"place": "owlwood", "cam": (1060, 380, 1200), "actors": [("owl", 1060, 760, 1.25, False, "")], "props": [], "words": [("STAY STILL!", 540, 1730, 170, "sun")]},
    "zc_ep41_short3": {"place": "paper_pink", "cam": (960, 600, 1100), "actors": [], "props": [(A.turnclock, 960, 560, 1.0)], "words": [("LOOK BEHIND!", 540, 1640, 135, "sun")]},
}
