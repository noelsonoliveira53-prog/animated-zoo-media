"""gc_ep18: "Why Do We Need to Sleep?" - Gizmo Explains cartoon explainer (daily run, Dec 10 2026, session_014CFVfxHFV7ygXzGcBFRJwd).
Gizmo hosts in his lab, at his bench, in the park, on the bike path, in the flower meadow, in his garden and at the window at night. Gizmo is a robot:
he recharges, he does not sleep (that is the story, not a fact). Three parts, each cut whole into one Short: 1. the body: just like eating, sleep is
something the body needs; sleep gives the body a rest and gets it ready for the next day; when you sleep, your heart and breathing slow down; in deep
sleep the body lets out what it needs to grow; 2. the brain: the brain is busy while you sleep; it sorts things out and stores what you learned;
sleep helps make memories strong; you dream; after good sleep kids pay attention and learn better; 3. a good sleep: kids need more sleep than
grown-ups; without enough sleep you can feel cranky and it is hard to pay attention; a bedtime routine (wash up, brush teeth, read a book or
listen to quiet music); the same bedtime; screens off an hour before bed.

FACTS, read at the source on Dec 10 2026 (pages read in this session by the page reader; quotes copied from the page text, under 125 characters):
 [KHk] KidsHealth (Nemours) for kids, "Why Do I Need to Sleep?" (kidshealth.org/CHOC/en/kids/sleep.html):
   "Just like eating, sleep is necessary for survival."   "Sleep gives your body a rest and allows it to prepare for the next day."
   "Sleep also gives your brain a chance to sort things out."   "the brain sorts and stores information, replaces chemicals, and solves problems."
   "Skipping 1 night's sleep makes a person cranky and clumsy."
 [KHp] KidsHealth (Nemours) for parents, "Kids and Sleep" (served at kidshealth.org/RadyChildrens/en/kids/not-tired.html):
   "Eye movements slow down, heart and breathing rates slow down, and body temperature decreases."
   "It's during this stage that the body releases hormones needed for growth and development." (deep sleep)
   "REM sleep is important for learning and memory."   "This is when we have our most vivid dreams."
   "have trouble paying attention"   "be cranky, whiny, irritable, or moody"   "Stick to a regular bedtime."
   "Turn off all screens (TV, computers, phones, tablets, and video games) at least 1 hour before bedtime."
   "A bedtime routine could include washing up and brushing teeth, reading a book, or listening to quiet music."
 [WSU] Ask Dr. Universe, Washington State University, "Why does sleep feel so short?" (2021):
   "Brains are still very busy during sleep and doing a lot of different things,"   "Sleep can also help strengthen the memories that you form throughout the day."
   "As children and teenagers grow up, they need to sleep even longer than adults need to sleep."   "we do know sleep gives the body and mind a chance to recharge."
 [WSU2] Ask Dr. Universe, "How does sleeping charge us up?" (2023): "Without sleep, we do poorly on a lot of tasks, and our brains and bodies don't work as well,"
 [AASM] American Academy of Sleep Medicine, Sleep Education "How much sleep children need" and the Child Sleep Duration Health Advisory:
   "They also display better attention, behavior, learning, memory and emotional regulation."   "Children 3 to 5 years old: 10 to 13 hours (including naps)"
   "Children 6 to 12 years old: 9 to 12 hours"
 [NG] National Geographic Kids, "Why do I get sleepy?": "organizing memories, and preparing itself for a busy day of deep thinking."
 Said as: just like food, your body needs sleep; sleep gives your body a rest and gets it ready for a new day; when you sleep, your heart and your
 breathing slow down; in deep sleep, your body lets out what it needs to grow, so sleep helps you grow; your brain is busy while you sleep, it
 sorts out what you did and learned; sleep helps make your memories strong; sometimes you dream; after a good sleep it is easier to pay attention
 and learn; kids need more sleep than grown-ups; without enough sleep you can feel cranky and it is hard to pay attention; a bedtime routine:
 wash up, brush your teeth, read a book or listen to quiet music; go to bed at the same time each night; screens off one hour before bed.
 Not said: any number of hours (the sources give ranges that differ by age); the brain's "cleanup crew" (the page says "it's possible"); why we
 dream; hormones by name; melatonin; anything about naps. Not found on the pages read today, so not said: a dark or quiet room, exercise in the day.
 Pictures that are ours, not facts: the sleep towers (a picture of "more", no numbers), the Z letters, the cards flying into the brain, the dream
 picture, the growth chart. Gizmo recharging is the story.
 Safe: the copy-me actions are a stretch and a pretend yawn, pointing to your head, closing your eyes with your head on your hands; nothing to climb,
 nothing hot, no screens shown as good at bedtime.
 IMPROVE Dec 10: never a counting number beside a sleep Z (no number is said or shown in this episode).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep13 as A13     # registers gtrack
import art_gc_ep04 as A4      # the night window picture
import art_gc_ep18 as A       # the sleep props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: KidsHealth from Nemours (Why Do I Need to Sleep?, Kids and Sleep), Ask Dr. Universe, Washington State University "
       "(Why does sleep feel so short?, How does sleeping charge us up?), American Academy of Sleep Medicine (How much sleep children need), "
       "National Geographic Kids (Why do I get sleepy?).")
EP = {"id": "gc_ep18", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Why Do We Need to Sleep? Gizmo Explains", "thumb_text": "ZZZ!", "series": "Gizmo Explains",
      "description": ("Why do we need to sleep? Gizmo the robot recharges, but you sleep! He finds out what your body and your brain do all night. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that, just like food, our bodies need sleep, that sleep gives the body a rest and gets it ready for a new day, that the "
                      "heart and breathing slow down when we sleep, that deep sleep helps the body grow, that the brain stays busy at night, sorting out "
                      "what we learned and making memories strong, that we sometimes dream, that kids need more sleep than grown-ups, that too little sleep "
                      "can make us cranky, and that a bedtime routine, the same bedtime each night and screens off before bed help us sleep well.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why do we need to sleep", "sleep for kids", "why is sleep important", "bedtime for kids", "human body for kids", "brain for kids",
               "bedtime routine", "healthy habits for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gtrack": [("gizmo", "gizmo", 430, 930, .6)],
          "ggarden": [("gizmo", "gizmo", 520, 900, .66)],
          "gwindow": [("gizmo", "gizmo", 560, 900, .66)],    # never in the picture (hidden in the gwindow shot: the night prop is drawn in front)
          "gmeadow": [("gizmo", "gizmo", 560, 920, .62)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
WIN = (960, 520, 1700)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def SLOWBEAT(at, sel, n=3, what="the little heart beats slowly"):
    return ("to", at, sel, {"keyframes": [{"scale": 1.18, "transformOrigin": "50% 50%", "duration": .35, "ease": "sine.out"},
                                          {"scale": 1, "transformOrigin": "50% 50%", "duration": .9, "ease": "sine.inOut"}] * n}, what)
def BREATH(at, sel, n=2, what="a slow, soft breath"):
    return ("to", at, sel, {"keyframes": [{"opacity": 1, "duration": .9, "ease": "sine.inOut"}, {"opacity": .15, "duration": 1.2, "ease": "sine.inOut"}] * n}, what)
def ZFLOAT(at, sel, what="the Z letters float up"):
    return ("fromto", at, sel, {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 1.2, "ease": "sine.out"}, what)
def KIDGROW(at, sel, d=1.6, what="the child grows a little"):
    return ("fromto", at, sel, {"scale": 1, "transformOrigin": "50% 100%"}, {"scale": 1.12, "transformOrigin": "50% 100%", "duration": d, "ease": "sine.inOut"}, what)
def CARDS(at, sel, what="three picture cards of the day fly into the brain"):
    return [("fromto", at, f"{sel}-c{k}", {"x": 0, "y": 0, "scale": 1, "opacity": 1, "transformOrigin": "50% 50%"},
             {"x": b[0] - a[0], "y": b[1] - a[1], "scale": .7, "duration": 1.3, "delay": .35 * k, "ease": "power1.inOut"}, what if k == 0 else "")
            for k, (a, b) in enumerate(A.CARDS)]
def TOWER(at, sel, d=1.4, what="the tower grows up"):
    return ("fromto", at, sel, {"scaleY": 0, "opacity": 1, "transformOrigin": "50% 100%"}, {"scaleY": 1, "transformOrigin": "50% 100%", "duration": d, "ease": "power1.out"}, what)
def SCREENOFF(at, sel, what="the tablet's screen goes dark"):
    return [("to", at, f"{sel}-on", {"opacity": 0, "duration": .5}, what), ("to", at, f"{sel}-off", {"opacity": 1, "duration": .5}, "")]
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def STRETCH(at, hold=1.6): return UP(at, hold)
def REST(at, hold=2.4): return ARMS(at, -60, 60, hold, "Gizmo rests his hands together")


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_sleep(name="sl", z=0, q=False): return prop(name, lambda p: A.sleeper(p, z), 960, *((660, 1.05) if q else (580, .85)), p=(960, 690, .95) if q else (960, 680, .8))
def b_grow(tall=0, q=False): return prop("gw", lambda p: A.grow(p, tall), 960, *((630, .9) if q else (550, .7)), p=(960, 700, .8) if q else (960, 640, .62))
def b_brain(show=0, inside=0, q=False): return prop("br", lambda p: A.brain(p, show, inside), 960, *((640, 1.05) if q else (550, .85)), p=(960, 690, .82) if q else (960, 660, .8))
def b_dream(show=0, q=False): return prop("dr", lambda p: A.dream(p, show), 960, *((630, 1.0) if q else (545, .85)), p=(960, 700, .85) if q else (960, 640, .72))
def b_towers(show=1, q=False): return prop("tw", lambda p: A.towers(p, show), 960, *((700, .8) if q else (610, .66)), p=(960, 770, .65) if q else (960, 680, .7))
def b_pair(show=0, q=False): return prop("pr", lambda p: A.pair(p, show), 960, *((660, 1.0) if q else (570, .8)), p=(960, 730, .85) if q else (960, 660, .62))
def b_routine(show=1, q=False): return prop("rt", lambda p: A.routine(p, show), 960, *((640, 1.2) if q else (545, 1.0)), p=(960, 700, 1.0) if q else (960, 640, .72))
def b_bed(on=1, q=False): return prop("bt", lambda p: A.bedtime(p, on), 960, *((640, 1.15) if q else (545, 1.0)), p=(960, 700, .9) if q else (960, 640, .72))
def night(): return prop("nt", A4.night, 960, 350, 1.0, p=(960, 350, 1.0))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: a child asleep, the Z letters rising)
    S("paper_gz", BOARD, "Why do we need to sleep? Every night, you close your eyes. What happens when you sleep?", q=True, tag="hook: asleep", pcam=PBOARD,
      props=[b_sleep()], cam2=W(BOARD, .92), fx=[ZFLOAT("w:night,", "#{p}sl-z"), SLOWBEAT("w:eyes.", "#{p}slx-h-sq", 2), ON("w:happens", "#{p}sl-g1", "a ring around the sleeping child")],
      words=[("w:night,", "SHH!", .2, .3, 1.1, "sun", (.3, .34), .9)]),
    S("paper_gz", BOARD, "Look! While you sleep, your body is busy. Sleep helps you grow!", tag="hook: grow", pcam=PBOARD, props=[b_grow()], cam2=W(BOARD, .9),
      fx=[KIDGROW("w:grow!", "#{p}gw-kid"), ON("w:grow!", "#{p}gw-star", "a star sticker shows the new height")], words=[("w:grow!", "GROW!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. I'm a robot, so I recharge. But you need sleep! Let's find out why!", tag="hook: Gizmo", pcam=GP("glab"),
      fx=[WAVE("w:Hi!"), HOP("w:you"), *IDEA("w:find")], words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the intro enters on a cut (gc_ep15 frames)
    S("glab", WIDE, "Welcome to my lab, sleepy-time explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we find out what your body, and your brain, do while you sleep!", tag="today", pcam=PBOARD, props=[b_sleep(z=1)], cam2=W(BOARD, .86),
      fx=[ON("w:body,", "#{p}sl-g0", ""), ON("w:brain,", "#{p}sl-g1", ""), PULSE("w:sleep!", "#{p}sl-z", 2, 1.06)],
      words=[("w:Today,", "LET'S GO!", .78, .14, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 1: the body rests and grows
    S("paper_gz", BOARD, "Just like food, sleep is something your body needs. Sleep gives your body a rest.", part=1, trans="iris", tag="body needs sleep", pcam=PBOARD,
      props=[b_sleep(z=1)], cam2=W(BOARD, .9), fx=[PULSE("w:needs.", "#{p}sl-z", 2, 1.06), BREATH("w:rest.", "#{p}sl-breath", 1)],
      words=[("w:rest.", "REST!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does your body need, just like food? Sleep, or toys?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_sleep(z=1, q=True)], fx=[PULSE(0.5, "#{p}sl-z", 1, 1.05), ("signs", "w:Sleep,", ["SLEEP", "TOYS"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "Sleep! Sleep gets your body ready for a brand new day.", part=1, tag="sleep answer", pcam=GP("gmeadow"),
      fx=[HOP("w:Sleep!"), *WIDEARMS("w:new", 1.2)], words=[("w:Sleep!", "SLEEP!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("ggarden", GCAM("ggarden", 1150), "You run and play all day. At night, sleep helps your body recharge, a bit like my battery!", part=1, tag="recharge", pcam=GP("ggarden"),
      fx=[HOP("w:play"), *IDEA("w:recharge,")], words=[("w:recharge,", "RECHARGE!", .8, .4, .85, "sun", (.5, .34), .75)]),
    S("paper_gz", BOARD, "When you sleep, your heart, and your breathing, slow down.", part=1, tag="slow down", pcam=PBOARD, props=[b_sleep(z=1)], cam2=W(BOARD, .9),
      fx=[ON("w:heart,", "#{p}sl-g0", "a ring around the little heart"), SLOWBEAT("w:heart,", "#{p}slx-h-sq", 3), BREATH("w:breathing,", "#{p}sl-breath", 2)],
      words=[("w:slow", "SLOW...", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "When you sleep, does your breathing slow down, or speed up?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_sleep(z=1, q=True)], fx=[BREATH(0.4, "#{p}sl-breath", 2), ("signs", "w:slow", ["SLOW", "FAST"], 0, "wait:2.0")]),
    S("paper_gz", QBIG, "And your heart? When you sleep, does it beat slower, or faster?", part=1, q=True, tag="question 2b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_sleep(z=1, q=True)], fx=[ON(0.4, "#{p}sl-g0", ""), SLOWBEAT(0.6, "#{p}slx-h-sq", 3), ("signs", "w:slower,", ["SLOWER", "FASTER"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Both slow down! Nice and slow, nice and calm.", part=1, tag="slow answer", pcam=PBOARD, props=[b_sleep(z=1)], cam2=W(BOARD, .86),
      fx=[BREATH("w:Both", "#{p}sl-breath", 2), SLOWBEAT("w:calm.", "#{p}slx-h-sq", 1)], words=[("w:calm.", "CALM!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "In deep sleep, your body lets out special helpers it needs to grow.", part=1, tag="grow helpers", pcam=PBOARD, props=[b_grow()], cam2=W(BOARD, .9),
      fx=[ON("w:helpers", "#{p}gw-g0", "a ring around the child"), KIDGROW("w:grow.", "#{p}gw-kid"), ON("w:grow.", "#{p}gw-star", "")],
      words=[("w:deep", "DEEP SLEEP!", .27, .3, .85, "sun", (.5, .3), .75)]),
    S("paper_gz", QBIG, "What does deep sleep help your body do? Grow, or shrink?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_grow(q=True)], fx=[ON(0.4, "#{p}gw-g0", ""), ("signs", "w:Grow,", ["GROW", "SHRINK"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Grow! Sleep helps your body grow, a little bit at a time.", part=1, tag="grow answer", pcam=GP("gpark"),
      fx=[HOP("w:Grow!"), *UP("w:grow,", 1.4)], words=[("w:Grow!", "GROW!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's try it. Stretch up high. Now give a big, sleepy yawn. Ahh!", part=1, q=True, tag="stretch copy", pause=2.2, pcam=GP("glab"),
      fx=[*STRETCH("w:Stretch", 1.6), *DOWN("w:yawn.", 1.0), HOP("w:Ahh!")], words=[("w:Stretch", "STRETCH!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (880, 600, 1550), "Say it with me, friends. Sleep helps me grow! One more time. Sleep helps me grow!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Sleep:1"), HOP("w:grow!:1"), *IDEA("w:time."), HOP("w:grow!:2")], words=[("w:grow!:1", "GROW!", .78, .62, .9, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Sleep gives your body a rest, and helps you grow. But what does your brain do at night? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD,
      props=[b_sleep(z=1)], fx=[BREATH("w:rest,", "#{p}sl-breath", 1), ON("w:grow.", "#{p}sl-g0", ""), ON("w:brain", "#{p}sl-g1", ""), PULSE("w:brain", "#{p}sl-g1", 2, 1.05)],
      words=[("w:brain", "BRAIN?", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 2: the brain is busy
    S("paper_gz", BOARD, "When you sleep, your brain is still busy! It sorts out the things you did and learned today.", part=2, trans="iris", tag="brain busy", pcam=PBOARD,
      props=[b_brain(1)], cam2=W(BOARD, .9), fx=[ON("w:busy!", "#{p}br-sparks", "little stars around the brain"), *CARDS("w:sorts", "#{p}br")],
      words=[("w:busy!", "BUSY!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Is your brain busy when you sleep? Yes, or no?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_brain(1, 1, q=True)], fx=[PULSE(0.5, "#{p}br", 1, 1.03), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "Yes! Your brain stays busy, even while you rest.", part=2, tag="busy answer", pcam=GP("gtrack"),
      fx=[HOP("w:Yes!"), *IDEA("w:busy,")], words=[("w:Yes!", "YES!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Sleep helps your brain keep what you learned. It makes your memories strong.", part=2, tag="memories", pcam=PBOARD, props=[b_brain(1, 1)], cam2=W(BOARD, .9),
      fx=[ON("w:keep", "#{p}br-glow", "a ring around the brain"), PULSE("w:memories", "#{p}br-c0", 1, 1.2), PULSE("w:memories", "#{p}br-c1", 1, 1.2), PULSE("w:strong.", "#{p}br-c2", 1, 1.2)],
      words=[("w:strong.", "STRONG!", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What does sleep make strong? Your shoes, or your memories?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_brain(1, 1, q=True)], fx=[ON(0.4, "#{p}br-glow", ""), ("signs", "w:shoes,", ["SHOES", "MEMORY"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Your memories! So the next day, you remember what you learned.", part=2, tag="memories answer", pcam=PBOARD, props=[b_brain(1)], cam2=W(BOARD, .86),
      fx=[*CARDS("w:memories!", "#{p}br"), ON("w:remember", "#{p}br-sparks", "")], words=[("w:remember", "REMEMBER!", .27, .3, .85, "sun", (.5, .3), .75)]),
    S("paper_gz", BOARD, "And sometimes, while you are asleep, you have a dream!", part=2, tag="dream", pcam=PBOARD, props=[b_dream()], cam2=W(BOARD, .9),
      fx=[ON("w:asleep,", "#{p}dr-bub", "little bubbles rise from the sleeping child"), ON("w:dream!", "#{p}dr-cloud", "a dream cloud with a rainbow")],
      words=[("w:dream!", "DREAM!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What can you have while you sleep? A dream, or a snack?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_dream(1, q=True)], fx=[PULSE(0.5, "#{p}dr-cloud", 1, 1.03), ("signs", "w:dream,", ["DREAM", "SNACK"], 0, "wait:2.0")]),
    S("gmeadow", GCAM("gmeadow", 1300), "A dream! Dreams happen while you sleep.", part=2, tag="dream answer", pcam=GP("gmeadow"),
      fx=[HOP("w:dream!"), *IDEA("w:Dreams")], words=[("w:dream!", "DREAMS!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "After a good sleep, it is easier to pay attention, and learn new things.", part=2, tag="learn", pcam=PBOARD, props=[b_brain(1, 1)], cam2=W(BOARD, .9),
      fx=[ON("w:attention,", "#{p}br-sparks", ""), ON("w:learn", "#{p}br-glow", ""), PULSE("w:learn", "#{p}br", 1, 1.04)],
      words=[("w:learn", "LEARN!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "When is it easier to learn? When you are rested, or tired?", part=2, q=True, tag="question 6b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_brain(1, 1, q=True)], fx=[ON(0.4, "#{p}br-sparks", ""), ("signs", "w:rested,", ["RESTED", "TIRED"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Rested! A rested brain is ready to learn.", part=2, tag="rested answer", pcam=GP("gpark"),
      fx=[HOP("w:Rested!"), *IDEA("w:ready")], words=[("w:Rested!", "READY!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Let's try it. Point to your head. Hello, brain! Thank you for working all night!", part=2, q=True, tag="brain copy", pause=2.2, pcam=GP("glab"),
      fx=[*ARMS("w:Point", 0, -82, 1.6, "Gizmo points up to his head"), WAVE("w:Hello,", 3), HOP("w:night!")], words=[("w:Hello,", "HI, BRAIN!", .78, .3, .9, "sun", (.5, .36), .75)]),
    S("gbench", (880, 600, 1550), "Say it with me. Sleep helps my brain! One more time. Sleep helps my brain!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:Sleep:1"), HOP("w:brain!:1"), *IDEA("w:time."), HOP("w:brain!:2")], words=[("w:brain!:1", "BRAIN!", .78, .62, .9, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Your brain sorts things out, and keeps your memories, while you sleep. But how can you get a good sleep? Let's find out!", part=2, tag="part 2 recap",
      pcam=PBOARD, props=[b_brain(1)], fx=[*CARDS("w:sorts", "#{p}br"), ON("w:memories,", "#{p}br-glow", ""), ON("w:good", "#{p}br-sparks", "")],
      words=[("w:good", "HOW?", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: a good sleep
    S("paper_gz", BOARD, "Kids need more sleep than grown-ups. You need lots of sleep, every night!", part=3, trans="iris", tag="kids need more", pcam=PBOARD, props=[b_towers()],
      cam2=W(BOARD, .9), fx=[PULSE("w:Kids", "#{p}tw-tk", 1, 1.04), PULSE("w:grown-ups.", "#{p}tw-ta", 1, 1.04), ON("w:lots", "#{p}tw-g1", "a ring around the child's tall tower")],
      words=[("w:lots", "LOTS!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Who needs more sleep? You, or a grown-up?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_towers(q=True)], fx=[PULSE(0.5, "#{p}tw-tk", 1, 1.03), ("signs", "w:You,", ["YOU", "GROWN-UP"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "You do! Growing kids need lots and lots of sleep.", part=3, tag="you answer", pcam=GP("gtrack"),
      fx=[HOP("w:You"), *UP("w:lots:1", 1.2)], words=[("w:You", "YOU!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Without enough sleep, you can feel cranky. And it is hard to pay attention.", part=3, tag="cranky", pcam=PBOARD, props=[b_pair()], cam2=W(BOARD, .9),
      fx=[ON("w:cranky.", "#{p}pr-cloud", "a little grey cloud over the tired child"), ON("w:cranky.", "#{p}pr-g0", "a ring around the tired child")],
      words=[("w:cranky.", "TIRED...", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "After a good sleep, do you feel ready to play, or cranky?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_pair(1, q=True)], fx=[("signs", "w:ready", ["READY", "CRANKY"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Ready to play! A good sleep helps you feel your best.", part=3, tag="ready answer", pcam=PBOARD, props=[b_pair()], cam2=W(BOARD, .86),
      fx=[ON("w:Ready", "#{p}pr-sun", "sparkles by the rested child"), ON("w:Ready", "#{p}pr-g1", "a ring around the rested child")],
      words=[("w:best.", "HOORAY!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "A bedtime routine helps. Wash up, brush your teeth, and read a book, or listen to quiet music.", part=3, tag="routine", pcam=PBOARD, props=[b_routine(0)],
      cam2=W(BOARD, .9), fx=[ON("w:brush", "#{p}rt-k0", "the toothbrush card"), ON("w:book,", "#{p}rt-k1", "the book card"), ON("w:music.", "#{p}rt-k2", "the music card")],
      words=[("w:routine", "BEDTIME!", .27, .3, .95, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "What is good to do before bed? Brush your teeth, or brush a rock?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_routine(q=True)], fx=[PULSE(0.5, "#{p}rt-k0", 1, 1.05), ("signs", "w:teeth,", ["TEETH", "ROCK"], 0, "wait:2.0")]),
    S("gbench", (880, 600, 1550), "Your teeth! Then a story, and into bed.", part=3, tag="teeth answer", pcam=GPL("gbench"),
      fx=[HOP("w:teeth!"), *WIDEARMS("w:story,", 1.2)], words=[("w:teeth!", "STORY!", .78, .62, .9, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "Go to bed at the same time each night. And turn off screens, one hour before bed.", part=3, tag="screens off", pcam=PBOARD, props=[b_bed(1)], cam2=W(BOARD, .9),
      fx=[ON("w:same", "#{p}bt-g0", "a ring around the bedtime clock"), *SCREENOFF("w:off", "#{p}bt"), ON("w:screens,", "#{p}bt-g1", "")],
      words=[("w:off", "OFF!", .8, .14, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What do we turn off before bed? Screens, or the moon?", part=3, q=True, tag="question 10", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_bed(1, q=True)], fx=[PULSE(0.5, "#{p}bt-on", 1, 1.03), ("signs", "w:Screens,", ["SCREENS", "MOON"], 0, "wait:2.0")]),
    S("gwindow", WIN, "Screens off! Now it is calm and quiet. Time to sleep.", part=3, tag="night window", pcam=(1180, 250, 1150), hide=["gizmo"], cam2=W(WIN, 1.0), props=[night()],
      fx=[PULSE("w:sleep.", "#{p}nt", 1, 1.01)], words=[("w:calm", "SLEEP TIGHT!", .3, .14, .85, "sun", (.4, .56), .75)]),
    S("glab", (GX, 640, 1400), "Let's practice. Close your eyes. Rest your head on your hands. Shh. Good night!", part=3, q=True, tag="rest copy", pause=2.2, pcam=GP("glab"),
      fx=[*REST("w:Rest", 2.4), CURL("w:Shh.", 1.0)], words=[("w:Shh.", "SHH!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Sleep gives your body a rest, helps you grow, and helps your brain keep what you learned. That is why we need to sleep!", part=3, tag="part 3 recap",
      pcam=PBOARD, props=[b_sleep(z=1)], fx=[BREATH("w:rest,", "#{p}sl-breath", 1), ON("w:grow,", "#{p}sl-g0", ""), ON("w:brain", "#{p}sl-g1", ""), PULSE("w:That", "#{p}sl-z", 2, 1.06)],
      words=[("w:That", "THAT'S WHY!", .78, .14, .85, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "Who needs more sleep? A grown-up, or a kid like you?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_towers(q=True)], fx=[ON(0.4, "#{p}tw-g1", ""), ("signs", "w:grown-up,", ["GROWN-UP", "KID"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "A kid like you! Growing kids need lots of sleep.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_towers()], cam2=W(BOARD, .9),
      fx=[ON("w:kid", "#{p}tw-g1", "a ring around the child's tall tower"), PULSE("w:Growing", "#{p}tw-tk", 2, 1.04)], words=[("w:kid", "YES!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does your brain do while you sleep? Go on a trip, or sort things out?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_brain(1, 1, q=True)], fx=[ON(0.4, "#{p}br-glow", ""), ("signs", "w:trip,", ["TRIP", "SORT"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "It sorts things out, and keeps your memories!", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_brain(1)], cam2=W(BOARD, .86),
      fx=[*CARDS("w:sorts", "#{p}br"), ON("w:memories!", "#{p}br-sparks", "")], words=[("w:sorts", "SORTED!", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What helps you get ready for bed? A bedtime story, or a loud drum?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_routine(q=True)], fx=[PULSE(0.5, "#{p}rt-k1", 1, 1.05), ("signs", "w:story,", ["STORY", "DRUM"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "A bedtime story! A calm routine helps you sleep.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[b_routine()], cam2=W(BOARD, .9),
      fx=[PULSE("w:story!", "#{p}rt-k1", 2, 1.06), PULSE("w:routine", "#{p}rt-k2", 1, 1.06)], words=[("w:story!", "STORY!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("gpark", GCAM("gpark", 1150), "Rest, grow, and remember. Thanks for exploring with me! Sleep tight!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:tight!")], words=[("w:Thanks", "BYE-BYE!", .8, .4, 1.1, "pill", (.5, .34), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep18_short1", "title": "Why Does Your Body Need Sleep? Gizmo Explains", "band": ("WHY DOES YOUR", "BODY REST?"), "thumb_text": "GROW!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Why does your body need sleep? Let's find out!", part=1, q=True, tag="hook: body", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_grow()], fx=[KIDGROW(0.4, "#{p}gw-kid", 2.0), ON(1.6, "#{p}gw-star", "")],
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep18_short2", "title": "What Does Your Brain Do at Night? Gizmo Explains", "band": ("WHAT DOES YOUR", "BRAIN DO?"), "thumb_text": "DREAMS!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "What does your brain do at night? Let's find out!", part=2, q=True, tag="hook: brain", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_dream()], fx=[ON(0.3, "#{p}dr-bub", ""), ON(1.0, "#{p}dr-cloud", "a dream cloud with a rainbow")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep18_short3", "title": "How Can You Get a Good Sleep? Gizmo Explains", "band": ("HOW TO GET A", "GOOD SLEEP"), "thumb_text": "BEDTIME!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "How can you get a good sleep? Let's find out!", part=3, q=True, tag="hook: good sleep", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_routine(0)], fx=[ON(0.3, "#{p}rt-k0", ""), ON(0.9, "#{p}rt-k1", ""), ON(1.5, "#{p}rt-k2", "")],
                       words=[(0.4, "?", .5, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep18": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(lambda p: A.sleeper(p, 1), 900, 500, .78)],
                "words": [("ZZZ!", 1500, 300, 170, "sun")]},
    "gc_ep18_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.grow(p, 1), 960, 520, .75)],
                       "words": [("GROW!", 540, 1680, 240, "sun")]},
    "gc_ep18_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.dream(p, 1), 960, 540, .85)],
                       "words": [("DREAMS!", 540, 1680, 220, "sun")]},
    "gc_ep18_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.routine(p, 1), 960, 560, .68)],
                       "words": [("BEDTIME!", 540, 1680, 200, "sun")]},
}
