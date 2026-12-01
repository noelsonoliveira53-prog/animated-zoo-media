"""gc_ep08: "How Does Sound Travel?" - Gizmo Explains cartoon explainer (daily run, Nov 30 2026, session_014CFVfVQAgNcv615ecFaKQm).
Gizmo hosts in his music corner, his lab, at his bench, in the park, in space and in the valley with the rock wall ("beat" process).
Three parts, each cut whole into one Short: 1. every sound is made by a vibration (a wiggle back and forth): a bell, a drum; no movement, no sound;
when we talk our vocal cords vibrate; 2. sound travels by tiny bits (particles) of air bumping into each other: a sound wave; sound travels
through air, water and solids, over four times faster in water than in air and even faster in a solid; sound cannot travel in space (no air);
3. the outer ear catches sound and sends it in to the eardrum, which makes three tiny bones vibrate; a fast vibration makes a higher sound, a
slow one a lower sound; a stronger vibration makes a louder sound; an echo is a sound that bounces back (a reflection of sound).

FACTS, read at the source on Nov 30 2026 (pages fetched in this session by the page reader; quotes copied from the page text, under 125 characters):
 [BRIT] Britannica Kids, "sound" (kids.britannica.com/students/article/sound/277144):
   "Every kind of sound is produced by vibration."
   "There must be a vibrating source to set up sound waves, a medium (such as air) to carry the waves,"
   "Sound waves cannot travel through a vacuum."
   "Liquids, such as water, are better; and rigid solid substances, such as iron and stone, are best of all."
   "Pitch is simply the rate at which vibrations are produced."   "The higher the frequency of a tone, the higher its pitch."
   "If the key is struck forcefully, however, the string swings back and forth in a wider arc."   "The stronger vibration then produces a louder tone."
   "An echo is simply a reflection of sound."
 [SLH7] Science Learning Hub (NZ), "For sounds to be produced something needs to move" (sciencelearn.org.nz/images/4710-...):
   "Striking, scraping or blowing into an object makes it vibrate."   "If there is no movement, no vibrations are created and no sound is made."
 [SLH1] Science Learning Hub (NZ), "Hearing sound" (sciencelearn.org.nz/resources/571-hearing-sound):
   "When we talk, our vocal cords vibrate, making air particles vibrate"
   "A fast vibration produces waves that are close together and have a higher pitch."
   "Sound cannot travel in a vacuum, unlike light, because there are no particles to do the bumping."
 [SLH2] Science Learning Hub (NZ), "Sound on the move" (sciencelearn.org.nz/resources/572-sound-on-the-move):
   "Sound travels by particles bumping into each other as they vibrate."
   "This means that the sound wave travels over four times faster than it would in air"   (in water)
   "so the wave travels even faster than it does in either liquid or air"   (in a solid)
   "Sound won't travel in a vacuum because there are no particles to bump together to transmit the vibration."
 [SLH4] Science Learning Hub (NZ), "Hearing" (sciencelearn.org.nz/resources/574-hearing):
   "The outer ear serves to capture sound and channel it in towards the auditory canal"
   "This canal transmits sound waves through to the tympanic membrane (eardrum), which causes three very small bones to vibrate"
 [SIA] Smithsonian, How Things Fly, "How does sound travel in space?": "Sound does not travel in space."
 [IPAC] Caltech IPAC Cool Cosmos, "Can you hear sound in space?": "In space, where there is no air, sound has no way to travel."
 Said as: every sound is made by a vibration; a vibration is a wiggle, back and forth; tapping makes a drum wiggle; no movement, no vibration, no
 sound; when we talk, our vocal cords wiggle; sound travels by tiny bits of air bumping into each other (a sound wave); sound can travel through
 air, water and solid things; over four times faster in water than in air; even faster in a solid; in space there is no air, so sound cannot
 travel there; the outside of the ear catches sound and sends it in; the sound waves travel in to the eardrum, which makes three tiny bones
 wiggle; fast wiggles make high sounds, slow wiggles low sounds (the rate of the vibrations is the pitch); a stronger, wider wiggle makes a
 louder sound; an echo is a sound that bounces back.
 Not said (not on a page read today): that the eardrum itself vibrates (the page says the waves reach it and it makes the bones vibrate), any
 number for the speed of sound, how a drum or a guitar works beyond "tapping makes it vibrate".
 Pictures that are ours, not facts: the drawn air bits (much too small to see), the sound-wave rings, the race lanes (lengths: water over four
 times the air arrow, solid the longest).
 Safe: nothing loud, no ears poked, nothing put in an ear; the things to do are pretend moves, a hand on the throat while saying hello, a soft
 tap on a table with a grown-up, listening quietly, and a high squeak and a low rumble.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep02 as A2      # registers gspace (and the satellite, the Moon)
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep08 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nBritannica Kids (Sound), Science Learning Hub, New Zealand (Hearing sound; Sound on the move; Hearing; "
       "For sounds to be produced something needs to move), Smithsonian National Air and Space Museum (How Things Fly), Caltech IPAC Cool Cosmos.")
EP = {"id": "gc_ep08", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Does Sound Travel? Gizmo Explains", "thumb_text": "BOOM!", "series": "Gizmo Explains",
      "description": ("How does sound travel? Gizmo the robot taps a drum and rings a bell in his music corner, sees how tiny bits of air pass a sound "
                      "along, races sound through air, water and solid things, finds out why space is quiet, and hears an echo come back from a "
                      "big rock wall. A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that every sound is made by a vibration, that our vocal cords vibrate when we talk, that sound travels as tiny "
                      "bits of air bump into each other, that sound travels over four times faster in water than in air and even faster through "
                      "solid things, that sound cannot travel in space where there is no air, that the outer ear catches sound and sends it in to "
                      "the eardrum, that fast vibrations make high sounds and stronger vibrations make louder sounds, and that an echo is a sound "
                      "that bounces back.\n\n" + BOILER + "\n\n" + SRC),
      "tags": ["how does sound travel", "sound for kids", "vibrations for kids", "sound waves for kids", "what is an echo", "how do we hear",
               "science for kids", "high and low sounds", "loud and soft", "Gizmo Explains", "Gizmo the robot", "preschool science", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gmusic": [("gizmo", "gizmo", 470, 930, .6)],      # on the rug, left of the drum
          "gcliff": [("gizmo", "gizmo", 420, 950, .6)],      # on the grass, far left of the rock wall
          "gspace": [("gizmo", "gizmo", 400, 700, .5)], **GZ_INTRO_STAGES}     # never in the picture (hidden in every gspace shot)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def TAP(at, sel, n=4, what="the stick taps the drum and its top wiggles"):
    k = [{"rotation": r, "transformOrigin": "0% 100%", "duration": .16} for _ in range(n) for r in (14, 0)]
    return [("to", at, sel + "-stick", {"keyframes": k}, what),
            ("to", at, sel + "-skin", {"scaleY": .55, "transformOrigin": "50% 50%", "duration": .08, "yoyo": True, "repeat": 4 * n + 1, "ease": "sine.inOut"}, ""),
            ("to", at, sel + "-lines", {"keyframes": [{"opacity": 1, "duration": .15}, {"opacity": .3, "duration": .16}] * n + [{"opacity": 0, "duration": .3}]}, "")]
def STILL(sel): return OFF(sel + "-lines")
def RING(at, sel, n=8, a=12, what="the bell swings back and forth"):
    k = [{"rotation": r, "transformOrigin": "50% 0%", "duration": .14} for _ in range(n) for r in (a, -a)] + [{"rotation": 0, "transformOrigin": "50% 0%", "duration": .2}]
    return [("to", at, sel + "-body", {"keyframes": k}, what),
            ("to", at, sel + "-rings", {"keyframes": [{"opacity": 1, "duration": .15}, {"opacity": .35, "duration": .13}] * n + [{"opacity": 0, "duration": .3}]}, "")]
def RINGS(at, sel, n=4, rep=2, what="sound-wave rings go out"):
    return ("fromto", at, ",".join(f"{sel}-r{k}" for k in range(n)), {"opacity": 0},
            {"keyframes": [{"opacity": 1, "duration": .25}, {"opacity": 0, "duration": .45, "delay": .25}], "stagger": {"each": .3, "repeat": rep, "repeatDelay": .3}}, what)
def BUMP(at, sel, rep=3, what="each tiny bit bumps the next one"):
    return ("to", at, sel + " > g", {"keyframes": [{"x": 46, "duration": .16, "ease": "power2.out"}, {"x": 0, "duration": .26, "ease": "power1.in"}],
                                     "stagger": {"each": .2, "repeat": rep, "repeatDelay": .5}}, what)
def GROWX(at, sel, d=1.4, what="the arrow races along"):
    return ("fromto", at, sel, {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "transformOrigin": "0% 50%", "duration": d, "ease": "power1.inOut"}, what)
def SHOWN(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def HIDDEN(*sels): return ("fromto", 0, ",".join(sels), {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 0, "transformOrigin": "0% 50%", "duration": .01}, "")
def VIB(at, sel, d=.12, n=20, what="the wavy line wiggles"):
    return ("to", at, sel + "-l", {"scaleY": -1, "transformOrigin": "50% 50%", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
def BUZZ(at, sel, what="a little buzz at the throat"):
    return [("to", at, sel + "-buzz", {"keyframes": [{"opacity": 1, "duration": .12}, {"opacity": .35, "duration": .12}] * 8 + [{"opacity": 0, "duration": .3}]}, what),
            ("to", at, sel + "-cords", {"x": "+=5", "duration": .05, "yoyo": True, "repeat": 30, "ease": "none"}, "")]
def DRUMS(at, sel, what="the sound waves reach the eardrum and the tiny bones wiggle"):
    return [ON(at, sel + "-in", what), ("to", at, sel + "-in", {"x": "+=60", "duration": .6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, ""),
            ("to", at, sel + "-drum", {"scaleX": 1.5, "transformOrigin": "50% 50%", "duration": .07, "yoyo": True, "repeat": 30}, ""),
            ("to", at, sel + "-bones", {"x": "+=7", "duration": .06, "yoyo": True, "repeat": 34, "ease": "none"}, "")]
def SING(at, sel, n=6, what="the bird sings"):
    return [("to", at, sel + "-beak", {"keyframes": [{"rotation": r, "transformOrigin": "100% 50%", "duration": .14} for _ in range(n) for r in (-14, 0)]}, what),
            ("to", at, sel + "-notes", {"keyframes": [{"opacity": 1, "duration": .2}, {"opacity": .3, "duration": .2}] * n + [{"opacity": 0, "duration": .3}]}, ""),
            ("to", at, sel + "-notes", {"x": "+=40", "duration": .5, "yoyo": True, "repeat": n // 2, "ease": "sine.inOut"}, "")]
def TAPHAND(at, n=4, what="Gizmo taps the bench"):
    k = [{"rotation": r, "svgOrigin": "120 120", "duration": .16} for _ in range(n) for r in (34, 10)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return ("to", at, "#{p}gizmo-ar", {"keyframes": k}, what)
def DRUMME(at, n=6, what="Gizmo drums in the air"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .18} for _ in range(n) for r in (-30, 0)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .18} for _ in range(n) for r in (0, -30)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def FLOW(at, n=4, what="Gizmo wiggles his arms like a wave"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .22} for _ in range(n) for r in (35, -10)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .22} for _ in range(n) for r in (-10, 35)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def LEAN(at, what="Gizmo leans in to listen"): return ("to", at, "#{p}gizmo-body", {"rotation": -8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, what)
def CALL(at, sel, what="Gizmo's call goes out and bounces back"):
    return [("fromto", at, ",".join(f"{sel}-r{k}" for k in range(3)), {"opacity": 0}, {"keyframes": [{"opacity": 1, "duration": .25}, {"opacity": 0, "duration": .4, "delay": .2}], "stagger": {"each": .3}}, what),
            ("fromto", at, ",".join(f"{sel}-b{k}" for k in (2, 1, 0)), {"opacity": 0}, {"keyframes": [{"opacity": 1, "duration": .25}, {"opacity": 0, "duration": .4, "delay": .2}], "stagger": {"each": .3}, "delay": 1.3}, "")]


# ------------------------------------------------------------------ places, cameras, props
# the music corner: the floor at y 820, the drum on the rug at x 1180, the bell frame at x 1600
DRX, DRY = 1180, 960
MUS = (1020, 580, 1800); MUSP = (830, 560, 2000)
DRUMC = (DRX + 60, 720, 1100); DRUMCP = (DRX + 60, 760, 1100)
def mdrum(): return prop("dr", A.drum, DRX, DRY, 1.0, p=(DRX, DRY, .85))
BEX, BEY = 1640, 960
BELLC = (BEX, 700, 1000); BELLCP = (BEX, 720, 1000)
def mbell(): return prop("be", A.bell, BEX, BEY, 1.0, p=(BEX, BEY, .9))

# the park: the bird on a low branch at the right
PARKW = (900, 640, 1700); PARKWP = (760, 600, 1600)
def pbird(): return prop("bd", A.bird, 1350, 560, 1.0, p=(1020, 520, .8))

# space (Gizmo never in the picture)
SPACEW = (960, 540, 1920); SPACEP = (960, 560, 1700)
def ssat(): return prop("st", A2.satellite, 960, 420, 1.0, p=(960, 380, .8))

# the valley: Gizmo at x 420, the rock wall from x 1350
CLIFFW = (960, 540, 1920); CLIFFP = (700, 560, 2000)
def vcalls(): return prop("cl", A.calls, 600, 640, 1.0, p=(600, 640, .9))

# the bench: Gizmo at x 520 taps; the sound lines run to the right along the top (y 740)
BEN = (960, 540, 1800); BENP = (760, 560, 1600)
def bwaves(): return prop("bw", A.benchwaves, 640, 742, 1.0, p=(640, 742, 1.0))

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 555, 1390)
def b_bell(): return prop("bb", A.bell, 960, 880, .85, p=(960, 860, .8))
def b_drum(): return prop("bd", A.drum, 960, 880, .95, p=(960, 860, .85))
def b_kid(): return prop("bk", A.kid, 960, 840, .9, p=(960, 820, .85))
def b_air(): return prop("ba", A.air, 960, 640, 1.0, p=(960, 600, .8))
def b_waves(): return prop("bw", A.waves, 520, 640, 1.0, p=(580, 600, .75))
def b_race(): return prop("br", A.race, 960, 590, .8, p=(960, 620, .72))
def b_ear(): return prop("be", A.ear, 920, 690, .8, p=(930, 700, .8))
def b_fast(): return prop("bf", A.fast, 960, 540, .75, p=(960, 520, .8))
def b_slow(): return prop("bs", A.slow, 960, 740, .75, p=(960, 800, .8))
def b_big(): return prop("bg", A.big, 960, 560, .7, p=(960, 520, .85))
def b_small(): return prop("bm", A.small, 960, 760, .65, p=(960, 760, .85))
def b_echo(): return prop("be2", A.echo, 960, 600, .85, p=(960, 620, .8))
CLOSE = (960, 600, 1250); PCLOSE = (960, 560, 1400)

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gmusic", DRUMC, "How does sound travel? Listen to this drum!", q=True, tag="hook: the drum", pcam=DRUMCP, hide=["gizmo"], props=[mdrum()], cam2=W(DRUMC, .92),
      fx=TAP(0.3, "#{p}dr", 5), words=[("w:travel?", "?", .14, .3, 2.0, "sun", (.22, .4), 1.3)]),
    S("gmusic", MUS, "Boom! The sound comes all the way to you!", tag="hook: it comes to you", pcam=MUSP, hide=["gizmo"], props=[mdrum(), mbell(), prop("mw", A.waves, DRX - 120, 760, 1.2, p=(DRX - 260, 760, .9))],
      cam2=W(MUS, 1.05), fx=TAP(0.1, "#{p}dr", 4) + [("to", 0, "#{p}mw", {"scaleX": -1, "duration": .01}, ""), RINGS(0.2, "#{p}mw", 4, 3)],
      words=[("w:Boom!", "BOOM!", .2, .2, 1.2, "sun", (.5, .36), 1.0)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out how sound travels!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, sound explorers!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gmusic", (1000, 600, 1800), "Today, we find out how sounds are made, how they move, and how we hear them!", tag="music corner", pcam=MUSP, props=[mdrum(), mbell()], cam2=W((1000, 600, 1800), 1.04),
      fx=[WAVE("w:Today,", 2), PULSE("w:made,", "#{p}dr", 2, 1.04)] + RING("w:hear", "#{p}be", 6), words=[("w:hear", "LISTEN!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 1: every sound is made by a vibration
    S("gmusic", BELLC, "Look at this bell. When we tap it, it swings back and forth.", part=1, tag="the bell", pcam=BELLCP, hide=["gizmo"], props=[mbell()], cam2=W(BELLC, .92),
      fx=RING("w:tap", "#{p}be", 8), words=[("w:swings", "DING!", .2, .3, 1.1, "sun", (.5, .7), .9)]),
    S("paper_gz", BOARD, "What makes a sound? Something that wiggles, or something that stays still?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_bell()],
      fx=[PULSE(0.3, "#{p}bb-body", 2, 1.03), ("signs", "w:wiggles,", ["WIGGLES", "STAYS STILL"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "Wiggles! Every sound is made by a vibration. A vibration is a wiggle, back and forth.", part=1, tag="vibration", pcam=PBOARD, cam2=W(BOARD, .84), props=[b_bell()],
      fx=RING("w:vibration.", "#{p}bb", 10), words=[("w:vibration.", "VIBRATION!", .5, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gmusic", DRUMC, "Tap the drum, and its top wiggles. Boom, boom!", part=1, tag="tap the drum", pcam=DRUMCP, hide=["gizmo"], props=[mdrum()], cam2=W(DRUMC, .9), pcam2=W(DRUMCP, .9),
      fx=TAP("w:Tap", "#{p}dr", 6), words=[("w:Boom,", "BOOM!", .2, .3, 1.1, "sun", (.28, .38), .9)]),
    S("paper_gz", BOARD, "If the drum stays still, does it make a sound? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=PBOARD, cam2=(960, 600, 1200), props=[b_drum()],
      fx=[STILL("#{p}bd"), OFF("#{p}bd-stick"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", (960, 700, 900), "No! If nothing moves, there is no vibration, and no sound at all.", part=1, tag="no sound", pcam=(960, 640, 1150), cam2=(960, 700, 840), pcam2=(960, 650, 1050), props=[b_drum()],
      fx=[STILL("#{p}bd"), OFF("#{p}bd-stick"), PULSE("w:nothing", "#{p}bd-skin", 2, 1.04)], words=[("w:sound.", "SHHH!", .2, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gmusic", BELLC, "Tap the bell again. It wiggles, and, ding! A sound!", part=1, tag="ding again", pcam=W(BELLCP, 1.25), hide=["gizmo"], props=[mbell()], cam2=W(BELLC, 1.1), pcam2=W(BELLCP, 1.3),
      fx=RING("w:wiggles,", "#{p}be", 8), words=[("w:ding!", "DING!", .2, .3, 1.1, "sun", (.5, .72), .9)]),
    S("gmusic", MUS, "Tapping, scraping, or blowing into things makes them wiggle.", part=1, tag="tap scrape blow", pcam=MUSP, pcam2=W(MUSP, 1.04), props=[mdrum(), mbell()], cam2=W(MUS, 1.05),
      fx=[TAPHAND("w:Tapping,", 4)] + TAP("w:Tapping,", "#{p}dr", 3) + RING("w:wiggle.", "#{p}be", 5), words=[("w:wiggle.", "WIGGLE!", .26, .2, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX - 40, 600, 1400), "Put your hand on your throat, and say, Hello! Can you feel a little buzz?", part=1, q=True, tag="throat", pause=1.4, pcam=GPL("glab"),
      fx=ARMS("w:Put", -70, 0, 2.6, "Gizmo shows where to put a hand") + [HOP("w:buzz?")], words=[("w:buzz?", "BUZZ!", .2, .62, 1.0, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "When we talk, our vocal cords wiggle, right here in our throat.", part=1, tag="vocal cords", pcam=PBOARD, cam2=W(BOARD, .88), props=[b_kid()],
      fx=BUZZ("w:wiggle,", "#{p}bk"), words=[("w:vocal", "VOCAL CORDS!", .5, .2, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", (960, 600, 1200), "When you talk, what wiggles? Your vocal cords, or your toes?", part=1, q=True, tag="question 2", pause=3.2, pcam=(960, 470, 1650), cam2=(960, 610, 1150), pcam2=(960, 470, 1700), props=[b_kid()],
      fx=[("signs", "w:vocal", ["VOCAL CORDS", "TOES"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, 1.0), "Your vocal cords! They wiggle, and you talk.", part=1, tag="voice", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_kid()],
      fx=BUZZ("w:wiggle,", "#{p}bk"), words=[("w:talk.", "TALK!", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    S("glab", GCAM("glab", 1150), "Drum in the air with me! Boom, boom, boom!", part=1, q=True, tag="drum along", pause=2.4, pcam=GPL("glab"), fx=DRUMME("w:Drum", 8),
      words=[("w:boom!", "BOOM!", .82, .62, .8, "sun", (.5, .67), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me. Sound is made by vibrations!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:vibrations!")],
      words=[("w:Sound", "WIGGLE!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Things wiggle, and make sounds. But how does a sound get to your ear?", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_bell()],
      fx=RING("w:wiggle,", "#{p}bb", 6), words=[("w:how", "HOW?", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 2: tiny bits of air pass it on; air, water, solid; no sound in space
    S("gpark", PARKW, "Listen! A bird is singing in the park.", part=2, trans="iris", tag="the bird", pcam=PARKWP, props=[pbird()], cam2=W(PARKW, .94),
      fx=SING("w:singing", "#{p}bd", 8) + [LEAN("w:Listen!")], words=[("w:singing", "TWEET!", .74, .2, 1.0, "sun", (.66, .36), .85)]),
    S("paper_gz", BOARD, "Air is made of tiny bits, too small to see. Here they are, very big!", part=2, tag="air bits", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_air()],
      fx=[PULSE("w:big!", "#{p}ba", 2, 1.04)], words=[("w:tiny", "AIR!", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 620, 1250), "A sound bumps one bit. It bumps the next, and the next!", part=2, tag="bump", pcam=PCLOSE, cam2=(960, 630, 1150), pcam2=(960, 580, 1300), props=[b_air()],
      fx=[BUMP("w:bumps", "#{p}ba", 3)], words=[("w:bumps", "BUMP!", .15, .26, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Do the tiny bits pass the sound along? Yes, or no?", part=2, q=True, tag="question 3", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_air()],
      fx=[BUMP(0.4, "#{p}ba", 1), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Yes! Tiny bits bump into each other. That is a sound wave!", part=2, tag="sound wave", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_waves()],
      fx=[RINGS("w:bump", "#{p}bw", 4, 3)], words=[("w:wave!", "SOUND WAVE!", .72, .2, .95, "sun", (.5, .36), .8)]),
    S("glab", (GX, 640, 1400), "Pass it on! Wiggle your arms, like a sound wave!", part=2, q=True, tag="wave arms", pause=1.4, pcam=GP("glab"), fx=FLOW("w:Wiggle", 6),
      words=[("w:Pass", "PASS IT ON!", .82, .28, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Sound can travel through air, water, and solid things!", part=2, tag="three ways", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_race()],
      fx=[HIDDEN("#{p}br-a", "#{p}br-w", "#{p}br-s"), PULSE("w:air,", "#{p}br-a", 1, 1.0)], words=[("w:solid", "AIR, WATER, SOLID!", .5, .2, .7, "sun", (.5, .36), .6)]),
    S("paper_gz", (960, 540, 1900), "Where does sound travel faster? In air, or in water?", part=2, q=True, tag="question 4", pause=3.2, pcam=(960, 560, 1400), cam2=(960, 560, 1750), pcam2=(960, 560, 1460), props=[b_race()],
      fx=[HIDDEN("#{p}br-a", "#{p}br-w", "#{p}br-s"), ("signs", "w:air,", ["AIR", "WATER"], 1, "wait:2.0")]),
    S("paper_gz", (960, 560, 1350), "In water! There, sound travels over four times faster than in air.", part=2, tag="water faster", pcam=PBOARD, cam2=(960, 560, 1400), props=[b_race()],
      fx=[HIDDEN("#{p}br-s"), GROWX("w:travels", "#{p}br-a", .5), GROWX("w:four", "#{p}br-w", 1.6)], words=[("w:four", "4 TIMES!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 580, 1150), "And in a solid thing, sound travels even faster!", part=2, tag="solid fastest", pcam=(960, 620, 1350), cam2=(960, 580, 1100), pcam2=(960, 630, 1450), props=[b_race()],
      fx=[SHOWN("#{p}br-a"), GROWX("w:solid", "#{p}br-s", 1.6)], words=[("w:faster!", "EVEN FASTER!", .5, .14, .9, "sun", (.5, .36), .75)]),
    S("gbench", BEN, "Tap, tap! The sound goes right through my bench.", part=2, tag="the bench", pcam=BENP, props=[bwaves()], cam2=W(BEN, .94),
      fx=[TAPHAND("w:Tap,", 5), RINGS("w:Tap,", "#{p}bw", 3, 3, "sound lines run along the bench")], words=[("w:Tap,", "TAP TAP!", .78, .62, 1.0, "sun", (.6, .36), .85)]),
    S("glab", GCAM("glab", 1150), "With a grown-up, put your ear on a table, and tap it softly. Listen!", part=2, q=True, tag="table", pause=1.4, pcam=GPL("glab"),
      fx=[LEAN("w:ear"), TAPHAND("w:tap", 4, "Gizmo taps softly")], words=[("w:Listen!", "LISTEN!", .82, .62, .8, "sun", (.5, .67), .8)]),
    S("gspace", SPACEW, "Now, a puzzle. Out in space, there is no air at all.", part=2, trans="iris", tag="space", pcam=SPACEP, hide=["gizmo"], props=[ssat()], cam2=W(SPACEW, .94),
      fx=[("to", 0, "#{p}st", {"y": "+=20", "rotation": 4, "duration": 2.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the satellite drifts")],
      words=[("w:air", "NO AIR!", .5, .74, 1.0, "sun", (.5, .62), .85)]),
    S("gspace", (960, 480, 1300), "Can sound travel in space, with no air? Yes, or no?", part=2, q=True, tag="question 5", pause=3.2, pcam=(960, 500, 1400), hide=["gizmo"], props=[ssat()], cam2=W((960, 480, 1300), .94), pcam2=W((960, 500, 1400), .9),
      fx=[("to", 0, "#{p}st", {"y": "+=16", "duration": 2.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the satellite drifts"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gspace", W(SPACEW, .8), "No! With no air, there are no bits to bump. So space is quiet.", part=2, tag="space is quiet", pcam=W(SPACEP, 1.0), hide=["gizmo"], props=[ssat()], cam2=W(SPACEW, .74), pcam2=W(SPACEP, .88),
      fx=[("to", 0, "#{p}st", {"rotation": -6, "duration": 2.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the satellite drifts quietly")],
      words=[("w:quiet.", "QUIET!", .5, .74, 1.1, "sun", (.5, .62), .9)]),
    S("gbench", (900, 560, 1500), "Say it with me. Sound travels in waves!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:waves!")],
      words=[("w:waves!", "WAVES!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Sound waves travel to you. But how does your ear catch them?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_waves()],
      fx=[RINGS(0.3, "#{p}bw", 4, 3)], words=[("w:catch", "CATCH?", .78, .2, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 3: the ear; high and low; loud and soft; echo
    S("glab", WIDE, "How do we hear a sound? Let's find out!", part=3, trans="iris", tag="how we hear", cam2=W(WIDE, 1.0), pcam=(GX + 60, 560, 1500), fx=IDEA("w:find"),
      words=[("w:hear", "HEAR!", .56, .3, 1.1, "sun", (.5, .35), .9)]),
    S("paper_gz", BOARD, "The outside of your ear catches sounds, and sends them in.", part=3, tag="the ear", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_ear()],
      fx=[ON("w:catches", "#{p}be-in", "sound rings come into the ear"), ("to", "w:catches", "#{p}be-in", {"x": "+=60", "duration": .7, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:catches", "CATCH!", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 600, 1200), "Where do the sound waves go? To the eardrum, or to the nose?", part=3, q=True, tag="question 6", pause=3.2, pcam=(960, 520, 1500), cam2=(960, 610, 1150), pcam2=(960, 520, 1560), props=[b_ear()],
      fx=[("signs", "w:eardrum,", ["EARDRUM", "NOSE"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "To the eardrum! It makes three tiny bones wiggle, and we hear!", part=3, tag="eardrum", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_ear()],
      fx=DRUMS("w:eardrum!", "#{p}be"), words=[("w:eardrum!", "EARDRUM!", .5, .2, 1.0, "sun", (.5, .36), .85)]),
    S("glab", GCAM("glab", 1150), "Listen very quietly. What can you hear?", part=3, q=True, tag="listen quietly", pause=1.6, pcam=GPL("glab"), fx=[LEAN("w:listen")],
      words=[("w:hear?", "SHHH!", .82, .62, .8, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "Fast wiggles make a high sound. Slow wiggles make a low sound.", part=3, tag="high and low", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_fast(), b_slow()],
      fx=[VIB("w:Fast", "#{p}bf", .09, 40), VIB("w:Slow", "#{p}bs", .45, 6)],
      words=[("w:high", "HIGH!", .14, .43, .8, "sun", (.22, .42), .7), ("w:low", "LOW!", .14, .67, .8, "sun", (.22, .615), .7)]),
    S("paper_gz", (960, 700, 1100), "This slow wiggle, does it make a high sound, or a low sound?", part=3, q=True, tag="question 7", pause=3.2, pcam=(960, 700, 1500), cam2=(960, 700, 1040), pcam2=(960, 700, 1560), props=[b_slow()],
      fx=[VIB(0.3, "#{p}bs", .45, 14), ("signs", "w:high", ["HIGH", "LOW"], 1, "wait:2.0")]),
    S("glab", (GX, 640, 1400), "Squeak high, like a mouse! Now rumble low, like a bear!", part=3, q=True, tag="squeak and rumble", pause=1.4, pcam=GP("glab"),
      fx=[HOP("w:Squeak", 2), CURL("w:rumble", 1.2)], words=[("w:Squeak", "SQUEAK!", .8, .3, .9, "sun", (.32, .37), .6), ("w:rumble", "RUMBLE!", .22, .62, .9, "sun", (.68, .42), .6)]),
    S("paper_gz", BOARD, "A strong, wide wiggle makes a loud sound. A small wiggle, a soft sound.", part=3, tag="loud and soft", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_big(), b_small()],
      fx=[VIB("w:strong,", "#{p}bg", .16, 20), VIB("w:small", "#{p}bm", .16, 10)],
      words=[("w:loud", "LOUD!", .14, .45, .8, "sun", (.22, .41), .7), ("w:soft", "SOFT!", .14, .72, .8, "sun", (.22, .755), .7)]),
    S("paper_gz", (960, 600, 1750), "Which wiggle makes a loud sound? The big one, or the small one?", part=3, q=True, tag="question 8", pause=3.2, pcam=(960, 480, 1900), cam2=(960, 600, 1820), pcam2=(960, 480, 1960), props=[b_big(), b_small()],
      fx=[VIB(0.3, "#{p}bg", .16, 30), ("signs", "w:big", ["BIG", "SMALL"], 0, "wait:2.0")]),
    S("gcliff", CLIFFW, "Look at this big rock wall. Let's call out, Hello!", part=3, trans="iris", tag="the rock wall", pcam=CLIFFP, props=[vcalls()], cam2=W(CLIFFW, .94),
      fx=[WAVE("w:Look", 2), HOP("w:Hello!")] + CALL("w:Hello!", "#{p}cl"), words=[("w:call", "HELLO!", .3, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gcliff", (900, 600, 1500), "Hello! The sound bounces back to us. That is an echo!", part=3, tag="echo", pcam=GP("gcliff"), props=[vcalls()], cam2=W((900, 600, 1500), .94),
      fx=CALL(0.2, "#{p}cl") + [("face", "w:echo!", "gizmo", "wow")], words=[("w:echo!", "ECHO!", .62, .22, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Is an echo a sound that bounces back, or hides?", part=3, q=True, tag="question 9", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_echo()],
      fx=[ON(0.3, "#{p}be2-out", "the sound goes out to the wall"), ("signs", "w:bounces", ["BOUNCES BACK", "HIDES"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "It bounces back! An echo is a sound that bounces back.", part=3, tag="it bounces", pcam=PBOARD, cam2=W(BOARD, .84), props=[b_echo()],
      fx=[SHOWN("#{p}be2-out"), ON("w:bounces", "#{p}be2-back", "the sound comes back")], words=[("w:echo", "BACK AGAIN!", .3, .2, .9, "sun", (.5, .36), .75)]),
    S("gbench", (900, 560, 1500), "Say it with me. Ears catch sound waves!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:waves!")],
      words=[("w:Ears", "EARS!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Things wiggle, waves travel, and ears catch them!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_ear()],
      fx=DRUMS("w:catch", "#{p}be"), words=[("w:catch", "WIGGLE AND HEAR!", .5, .2, .8, "sun", (.5, .36), .65)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("gmusic", (DRX + 60, 700, 1350), "What makes a sound? A vibration, or a color?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=DRUMCP, hide=["gizmo"], props=[mdrum()], cam2=(DRX + 60, 700, 1400),
      fx=[PULSE(0.3, "#{p}dr", 2, 1.03), ("signs", "w:vibration,", ["VIBRATION", "A COLOR"], 0, "wait:2.0")]),
    S("gmusic", (DRX + 60, 700, 1050), "A vibration! The drum wiggles, and we hear, boom!", part=4, tag="quiz 1 answer", pcam=W(DRUMCP, .9), hide=["gizmo"], props=[mdrum()],
      fx=TAP("w:wiggles,", "#{p}dr", 5), words=[("w:boom!", "BOOM!", .2, .3, 1.0, "sun", (.28, .38), .85)]),
    S("paper_gz", QCAM, "Where does sound travel faster? In water, or in air?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=(960, 560, 1400), cam2=W(QCAM, 1.04), pcam2=(960, 560, 1460), trans="iris", props=[b_race()],
      fx=[HIDDEN("#{p}br-a", "#{p}br-w", "#{p}br-s"), ("signs", "w:water,", ["WATER", "AIR"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "In water! Over four times faster than in air.", part=4, tag="quiz 2 answer", pcam=PBOARD, cam2=W(BOARD, .84), props=[b_race()],
      fx=[HIDDEN("#{p}br-s"), GROWX(0.2, "#{p}br-a", .5), GROWX("w:four", "#{p}br-w", 1.4)], words=[("w:water!", "WATER!", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 600, 1200), "What is an echo? A sound that bounces back, or a sound that sleeps?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), trans="iris", props=[b_echo()],
      fx=[("signs", "w:bounces", ["BOUNCES BACK", "SLEEPS"], 0, "wait:2.0")]),
    S("gcliff", (900, 600, 1500), "It bounces back! Hello, hello!", part=4, tag="quiz 3 answer", pcam=GP("gcliff"), props=[vcalls()], cam2=W((900, 600, 1500), 1.06),
      fx=CALL("w:Hello,", "#{p}cl") + [HOP("w:back!")], words=[("w:back!", "ECHO!", .62, .22, 1.1, "sun", (.5, .36), .9)]),
    S("gpark", GCAM("gpark", 1150), "Sounds wiggle, and travel to your ears. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep08_short1", "title": "What Makes a Sound? Gizmo Explains", "band": ("WHAT MAKES", "A SOUND?"), "thumb_text": "DING!", "part": 1,
     "extra_first": [S("gmusic", BELLC, "What makes a sound? Watch this bell!", part=1, q=True, tag="hook: what makes a sound", pcam=BELLCP, hide=["gizmo"], who="gizmo",
                       props=[mbell()], fx=RING(0.3, "#{p}be", 6), pcam2=W(BELLCP, .88), cam2=W(BELLC, .94), words=[("w:sound?", "?", .2, .3, 2.0, "sun", (.22, .62), 1.3)])]},
    {"id": "gc_ep08_short2", "title": "Can Sound Travel Through Water? Gizmo Explains", "band": ("CAN SOUND GO", "IN WATER?"), "thumb_text": "SO FAST", "part": 2,
     "extra_first": [S("paper_gz", QCAM, "Can sound travel through water? Let's race it!", part=2, q=True, tag="hook: through water", pcam=(960, 560, 1400), who="gizmo", pcam2=(960, 560, 1460),
                       cam2=W(QCAM, .92), props=[b_race()], fx=[HIDDEN("#{p}br-s"), GROWX(0.3, "#{p}br-a", .5), GROWX("w:race", "#{p}br-w", 1.4)], words=[("w:water?", "?", .86, .3, 1.6, "sun", (.8, .36), 1.2)])]},
    {"id": "gc_ep08_short3", "title": "How Do Your Ears Hear? Gizmo Explains", "band": ("HOW DO", "EARS HEAR?"), "thumb_text": "CATCH!", "part": 3,
     "extra_first": [S("gcliff", CLIFFW, "How do your ears hear? Listen to this!", part=3, q=True, tag="hook: how ears hear", pcam=CLIFFP, who="gizmo", pcam2=W(CLIFFP, 1.04),
                       cam2=W(CLIFFW, .92), props=[vcalls()], fx=CALL(0.3, "#{p}cl"), words=[("w:hear?", "?", .3, .2, 2.0, "sun", (.75, .36), 1.3)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


def _lit(fn, *parts):      # a prop drawn with some of its parts shown (for a thumbnail: no timeline there)
    def f(p):
        s = fn(p)
        for x in parts: s = s.replace(f'id="{p}-{x}" opacity="0"', f'id="{p}-{x}" opacity="1"')
        return s
    return f


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep08": {"place": "gmusic", "cam": (DRX + 60, 720, 1100), "actors": [],
                "props": [(_lit(A.drum, "lines"), DRX, DRY, 1.15)],
                "words": [("BOOM!", 430, 260, 230, "sun")]},
    "gc_ep08_short1": {"place": "gmusic", "cam": (BEX, 700, 1000), "actors": [],
                       "props": [(_lit(A.bell, "rings"), BEX, BEY, 1.05)],
                       "words": [("DING!", 540, 1600, 240, "sun")]},
    "gc_ep08_short2": {"place": "paper_gz", "cam": (960, 700, 1900), "actors": [],
                       "props": [(A.race, 960, 640, 1.02)],
                       "words": [("SO", 540, 1450, 220, ""), ("FAST", 540, 1690, 220, "sun")]},
    "gc_ep08_short3": {"place": "paper_gz", "cam": (960, 760, 1600), "actors": [],
                       "props": [(_lit(A.ear, "in"), 960, 660, .88)],
                       "words": [("CATCH!", 540, 1600, 230, "sun")]},
}
