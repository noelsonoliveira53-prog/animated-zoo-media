"""gc_ep11: "How Do Birds Fly?" - Gizmo Explains cartoon explainer (daily run, Dec 3 2026, session_014CFVfZ5FFDZFPtMAjH7XKB).
Gizmo hosts on the hilltop under the open sky, at the lake shore, in his lab, at his bench and in the park ("beat" process).
Three parts, each cut whole into one Short: 1. wings push air: pushing the wings down lifts the bird, flapping moves it forward, big chest
muscles power the wings, big birds like pelicans run fast to take off, the long wing-tip feathers overlap on the way down and open on the way
up; 2. a light body and a curved wing: hollow bones with lots of air spaces, light and strong, light feathers, the curved top of the wing,
the higher push under the wing lifts the bird (lift), the front of the wing held a little higher; 3. steering and soaring: the tail helps a
bird turn and slow down, to land it spreads its tail and wings, big birds soar for hours on warm rising air, the ruby-throated hummingbird
beats its wings more than 50 times a second and is the only bird able to fly backward.

FACTS, read at the source on Dec 3 2026 (pages read in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [CK] The Conversation, Curious Kids: "Why aren't birds pulled down by gravity while they're flying?" (theconversation.com/curious-kids-why-arent-birds-pulled-down-by-gravity-while-theyre-flying-91006):
   "As the air passes over the wing, (from front to back), the air underneath is pushed downwards."   "This pushes the wing (and bird) upwards."
   "To create lift, the bird holds the front part of its wing slightly higher than the back part."
   "Birds also have hollow bones with lots of air spaces inside them."
   "They also need to move very fast for take off. That's why large birds like pelicans typically have to run a long way before flying."
   "Hot air rises and that means birds can spread their wings over these patches and get a free lift."
 [DNR] Minnesota Conservation Volunteer, "How Do Birds Fly?" (Henderson and Kallok, March-April 2012; files.dnr.state.mn.us/mcvmagazine/young_naturalists/young-naturalists-article/bird_flight/bird_flight):
   "Herons, egrets, hawks, and other birds leap upward as they push their wings downward to lift off."
   "wing flapping acts like a propeller to move, or thrust, the bird forward."
   "Because the top of the wing is curved,"   "The higher air pressure under the wing lifts the bird upward."
   "nine to 12 long, stiff feathers that overlap on the downstroke to generate forward thrust"
   "open like a venetian blind to allow air to slip through on the upstroke"
   "The tail helps the bird slow down or stop flying and turn right or left."
   "raises its body slightly, spreads its tail to create drag, and spreads out its wings to slow down."
   "Using its long, broad wings, a turkey vulture can soar for hours"
   "A ruby-throated hummingbird can make more than 50 wingbeats a second!"   "It is the only bird able to fly backward."
 [CUB] Celebrate Urban Birds (Cornell Lab of Ornithology), "How do birds fly?" (celebrateurbanbirds.org/?p=1143):
   "Birds have hollow bones that are very light and strong."   "Their feathers are light and the shape of their wings is perfect for catching the air."
   "the air flows faster over the top than the bottom because the wing is slightly curved on top."
 [NWF] National Wildlife Federation, "The Mystery of Flight: A Bird Is Not A Plane" (nwf.org, 1996):
   "A bird's huge breast muscles are all it needs for steady flight."
 Said as: when a bird pushes its wings down, it goes up; the wings push the air down and the air pushes the bird up; flapping moves the bird
 forward, like a propeller; big, strong chest muscles power the wings; big birds like pelicans run a long way, they need to go very fast to take
 off; the long wing-tip feathers overlap on the way down and push the air; on the way up they open like a window blind and the air slips through;
 birds have hollow bones with lots of air spaces, very light and strong; feathers are light; the top of the wing is curved and the air flows
 faster over the top; the push under the wing is stronger and lifts the bird (lift); the front of the wing is held a little higher; the tail helps
 a bird turn right or left, slow down and stop; to land a bird spreads its tail and its wings to slow down; big birds can soar for hours without
 flapping; warm air rises and lifts a bird that spreads its wings, a free ride; the ruby-throated hummingbird can beat its wings more than 50
 times in one second; it is the only bird that can fly backward.
 Not said: the ASU "Ask A Biologist" page (only a summary of its text came back: nothing taken from it); how much a bird weighs or how much its
 muscles weigh; "every bird has hollow bones" (said as "birds have hollow bones", as CK and CUB say); flightless birds; how fast birds fly;
 circling in warm air (no page read today says it).
 Pictures that are ours, not facts: the air arrows, the cut-open bone with its criss-cross struts, the lines of air over the wing, the drawn birds.
 Safe: nothing a child could copy unsafely: the things to do are flapping the arms, opening and closing the hands, floating the arms down,
 spreading the arms and landing softly in place, wiggling the hands fast. No climbing, no jumping off anything.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep05 as A5      # the light feather
import art_gc_ep11 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nThe Conversation (Curious Kids: Why aren't birds pulled down by gravity while they're flying?), Minnesota Conservation "
       "Volunteer (How Do Birds Fly?), Cornell Lab of Ornithology's Celebrate Urban Birds (How do birds fly?), National Wildlife Federation (The Mystery of Flight).")
EP = {"id": "gc_ep11", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Birds Fly? Gizmo Explains", "thumb_text": "FLAP!", "series": "Gizmo Explains",
      "description": ("How do birds fly? Gizmo the robot watches the birds from his hilltop and finds out that a bird's wings push the air down, so "
                      "the air pushes the bird up, that birds have light, hollow bones and curved wings, and that the tail helps a bird steer and "
                      "slow down. A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that flapping moves a bird forward, that big chest muscles power the wings, why big birds like pelicans run "
                      "to take off, how the long wing-tip feathers close on the way down and open on the way up, what lift is, how big birds "
                      "ride warm rising air, and that a hummingbird can beat its wings more than 50 times a second and fly backward.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do birds fly", "bird flight for kids", "how birds fly", "birds for kids", "wings and feathers", "hollow bones",
               "hummingbird", "science for kids", "nature for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
KX, KY, KS = 430, 900, .6        # the hilltop under the open sky: where Gizmo stands
LX, LY, LS = 400, 930, .6        # the lake shore
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gsky": [("gizmo", "gizmo", KX, KY, KS)],
          "glake": [("gizmo", "gizmo", LX, LY, LS)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def FLAP(at, sel, n=4, d=.22, what="the bird flaps its wings"):
    """Both wings flip down and back up n times (scaleY around the shoulder), ending up."""
    return ("fromto", at, f"{sel}-wing,{sel}-wing2", {"scaleY": 1, "svgOrigin": "0 -40"}, {"scaleY": -.85, "svgOrigin": "0 -40", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def WDOWN(at, sel, what="the wings push down"):
    return ("fromto", at, f"{sel}-wing,{sel}-wing2", {"scaleY": 1, "svgOrigin": "0 -40"}, {"scaleY": -.85, "svgOrigin": "0 -40", "duration": .35, "ease": "power2.in"}, what)
def MOVE(at, name, dx, dy, d=1.5, ease="sine.inOut", what="the bird flies"):
    v = {"duration": d, "ease": ease}
    if dx: v["x"] = (f"+={dx}" if dx > 0 else f"-={-dx}")
    if dy: v["y"] = (f"+={dy}" if dy > 0 else f"-={-dy}")
    return ("to", at, "#{p}" + name + "_w", v, what)
def FADE(at, a, b, d=.4, what="it changes"):
    return [("to", at, a, {"opacity": 0, "duration": d}, what), ("to", at, b, {"opacity": 1, "duration": d}, "")]
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def FLAPARMS(at, n=3, d=.22, lo=45, hi=84, what="Gizmo flaps his arms like wings"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": d} for _ in range(n) for r in (hi, lo)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .3}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": d} for _ in range(n) for r in (hi, lo)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def FLOAT(at, what="Gizmo floats his arms down slowly"):
    kl = [{"rotation": 84, "svgOrigin": "-120 120", "duration": .4}, {"rotation": 60, "svgOrigin": "-120 120", "duration": .9}, {"rotation": 30, "svgOrigin": "-120 120", "duration": .9}, {"rotation": 0, "svgOrigin": "-120 120", "duration": .9}]
    kr = [{"rotation": -84, "svgOrigin": "120 120", "duration": .4}, {"rotation": -60, "svgOrigin": "120 120", "duration": .9}, {"rotation": -30, "svgOrigin": "120 120", "duration": .9}, {"rotation": 0, "svgOrigin": "120 120", "duration": .9}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def FLUTTER(at, sel, d=2.0, what="the hummingbird's wings flutter fast"):
    return ("fromto", at, sel + "-wings", {"rotation": -14, "svgOrigin": "-40 -20"}, {"rotation": 14, "svgOrigin": "-40 -20", "duration": .05, "yoyo": True, "repeat": int(d / .05) | 1, "ease": "none"}, what)
def RISE(at, sel, d=2.4, what="warm air rises"):
    return ("fromto", at, sel + "-air", {"y": 40}, {"y": -60, "duration": d, "ease": "sine.inOut"}, what)
def TILT(at, sel, r=-8, d=.8, what="the front of the wing tips up"):
    return ("fromto", at, sel + "-foil", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": r, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, what)
def STEER(at, sel, r, d=.8, what="the bird turns with its tail"):
    return [("to", at, sel + "-tail", {"rotation": -r * .8, "svgOrigin": "0 110", "duration": .4}, what),
            ("to", at, sel + "-b", {"rotation": r, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, "")]
def SPREADTAIL(at, sel, s=1.6, what="the tail spreads wide"):
    return ("to", at, sel + "-tail", {"scaleX": s, "svgOrigin": "0 110", "duration": .4}, what)


# ------------------------------------------------------------------ places, cameras, props
# the hilltop: Gizmo at x 430 on the hill, the sky is open to the right; birds fly in it
SKY = (960, 560, 1920); SKYP = (760, 560, 1800)
SKYB = (1300, 380, 1200); SKYBP = (1250, 440, 1250)      # close on the bird in the sky
def skybird(name="sb", x=1350, y=420, s=.7, fn=None, p=(1150, 520, .62)): return prop(name, fn or A.bluebird_plain, x, y, s, p=p)

# the lake shore: Gizmo at x 400; the pelican runs along the sand from the right
LAKE = (960, 560, 1920); LAKEP = (720, 600, 1800)
def pel(x=1500, y=790, s=.7, p=(1050, 790, .6)): return prop("pe", A.pelican, x, y, s, p=p)

# the park: a perch on the path, a bird lands on it
PARK = (960, 600, 1920); PARKP = (780, 640, 1700)
def post(): return prop("po", A.perch, 1300, 1010, .9, p=(950, 1010, .8))

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 560, 1500)
def b_bird(name="fb"): return prop(name, A.bluebird, 960, 680, .7, p=(960, 760, .66))
def b_tips(): return prop("tf", A.tipfeathers, 1010, 640, .9, p=(1000, 660, .62))
def b_bone(): return prop("bn", A.bone, 960, 660, .95, p=(960, 720, .52))
def b_foil(): return prop("af", A.airfoil, 960, 640, .9, p=(960, 720, .6))
def b_top(): return prop("tb", A.topbird, 960, 620, .75, p=(960, 740, .66))
def b_therm(): return prop("th", A.thermal, 960, 540, .95, p=(960, 640, .55))
def b_hum(): return prop("hu", A.hummer, 980, 640, 1.0, p=(1000, 760, .7))
def b_pel(): return prop("bp", A.pelican, 900, 620, .8, p=(860, 700, .6))
def b_feather(): return prop("fe", A5.feather, 960, 420, 1.4, p=(960, 560, 1.2))
BCLOSE = (960, 650, 1150); BCLOSEP = (960, 690, 1300)       # close on a board picture

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gsky", SKY, "How do birds fly? Look! This bird flaps its wings, and up it goes!", q=True, tag="hook: a bird takes off", pcam=SKYP, props=[skybird(x=1250, y=700)], cam2=W(SKY, .92),
      fx=[FLAP(0.3, "#{p}sb", 6, .2), MOVE("w:flaps", "sb", 250, -330, 2.4, "power1.out", "the bird flies up")], words=[("w:fly?", "?", .58, .22, 2.0, "sun", (.5, .36), 1.3)]),
    S("gsky", SKYB, "A bird has no jets, like me. Just wings and feathers!", tag="hook: no jets", pcam=SKYBP, hide=["gizmo"], props=[skybird()], cam2=W(SKYB, .9),
      fx=[FLAP(0.2, "#{p}sb", 6, .24), MOVE(0.2, "sb", 120, -40, 3.0)], words=[("w:wings", "WINGS!", .25, .2, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out how birds fly!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, bird watchers!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gsky", SKY, "Today, we find out how a bird gets up into the sky, and stays there!", tag="sky wide", pcam=SKYP, props=[skybird(x=1500, y=360, s=.55, p=(1050, 420, .5))], cam2=W(SKY, 1.0),
      fx=[WAVE("w:Today,", 2), FLAP(0.3, "#{p}sb", 8, .26), MOVE(0.3, "sb", -260, 30, 4.0)], words=[("w:stays", "UP HIGH!", .62, .2, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 1: wings push air
    S("gsky", SKY, "Watch a bird take off. It pushes its wings down, hard!", part=1, tag="take off", pcam=SKYP, props=[skybird("so", x=1250, y=760, s=.6, fn=A.sparrow, p=(1000, 760, .55))], cam2=W(SKY, .94),
      fx=[WDOWN("w:pushes", "#{p}so"), FLAP("w:hard!", "#{p}so", 3, .2), MOVE("w:hard!", "so", 200, -300, 1.6, "power1.out", "the bird lifts off")],
      words=[("w:down,", "DOWN!", .7, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "When a bird pushes its wings down, which way does the bird go? Up, or down?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_bird()],
      fx=[WDOWN(0.6, "#{p}fb"), ("signs", "w:Up,", ["UP", "DOWN"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Up! The wings push the air down, and the air pushes the bird up.", part=1, tag="air pushes up", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_bird()],
      fx=[FLAP(0.2, "#{p}fb", 2, .25), ON("w:air", "#{p}fb-down", "air arrows push down"), ON("w:up.", "#{p}fb-lift", "a big arrow up"), MOVE("w:up.", "fb", 0, -40, .8)],
      words=[("w:Up!", "UP!", .2, .2, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1400), "Flap your arms like wings, friends. Down, and up, and down!", part=1, q=True, tag="flap arms", pause=2.2, pcam=GP("glab"),
      fx=FLAPARMS("w:Flap", 5, .3) + [HOP("w:down!")], words=[("w:Flap", "FLAP!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, .92), "Flapping also moves the bird forward, like a propeller on a plane.", part=1, tag="forward", pcam=(960, 560, 1750), cam2=W(BOARD, .84), pcam2=(960, 560, 1700), props=[b_bird()],
      fx=[FLAP(0.2, "#{p}fb", 6, .22), ON("w:forward,", "#{p}fb-fwd", "an arrow forward"), MOVE("w:forward,", "fb", 120, 0, 1.4)],
      words=[("w:forward,", "FORWARD!", .25, .2, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "What makes the wings flap so hard? Big muscles, or a little motor?", part=1, q=True, tag="question 2", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_bird()],
      fx=[FLAP(0.4, "#{p}fb", 2, .25), ("signs", "w:muscles,", ["MUSCLES", "A MOTOR"], 0, "wait:2.0")]),
    S("paper_gz", BCLOSE, "Muscles! A bird has big, strong chest muscles that power its wings.", part=1, tag="chest muscles", pcam=BCLOSEP, cam2=W(BCLOSE, .9), pcam2=W(BCLOSEP, .92), props=[b_bird()],
      fx=[ON("w:chest", "#{p}fb-chest", "the chest muscle glows"), PULSE("w:power", "#{p}fb-chest", 2, 1.08), FLAP("w:wings.", "#{p}fb", 2, .2)],
      words=[("w:strong,", "STRONG!", .25, .16, 1.0, "sun", (.5, .36), .85)]),
    S("glake", LAKE, "Some big birds, like pelicans, run a long way. They need to go very fast to take off!", part=1, tag="pelican runs", pcam=LAKEP, props=[pel(850, 790, p=(760, 790, .55))], cam2=W(LAKE, .94),
      fx=[("fromto", 0.2, "#{p}pe-legL", {"rotation": -25, "svgOrigin": "-20 50"}, {"rotation": 25, "svgOrigin": "-20 50", "duration": .18, "yoyo": True, "repeat": 19}, "the pelican runs"),
          ("fromto", 0.2, "#{p}pe-legR", {"rotation": 25, "svgOrigin": "30 50"}, {"rotation": -25, "svgOrigin": "30 50", "duration": .18, "yoyo": True, "repeat": 19}, ""),
          MOVE(0.2, "pe", 500, 0, 3.4, "power1.in"), FLAP("w:run", "#{p}pe", 8, .26), MOVE("w:take", "pe", 450, -380, 2.0, "power1.out", "the pelican takes off")],
      words=[("w:run", "RUN!", .3, .2, 1.1, "sun", (.5, .36), .9), ("w:fast", "FAST!", .5, .2, 1.1, "sun", (.5, .45), .9)]),
    S("paper_gz", BCLOSE, "Look at the long feathers on a wing tip. When the wing goes down, they overlap, and push the air.", part=1, trans="iris", tag="feathers closed", pcam=PBOARD, cam2=W(BOARD, .86), pcam2=W(PBOARD, .9), props=[b_tips()],
      fx=[PULSE("w:long", "#{p}tf-closed", 1, 1.04), ON("w:down,", "#{p}tf-dn", "the wing goes down"), PULSE("w:overlap,", "#{p}tf-closed", 2, 1.04), ON("w:push", "#{p}tf-push", "the air is pushed down")],
      words=[("w:overlap,", "CLOSED!", .62, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "When the wing goes up, do the feathers open, or stay closed?", part=1, q=True, tag="question 4", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_tips()],
      fx=[ON("w:up,", "#{p}tf-up", "the wing goes up"), ("signs", "w:open,", ["OPEN", "CLOSED"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Open! They open like a window blind, so the air slips through.", part=1, tag="feathers open", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_tips()],
      fx=[SETON("#{p}tf-up")] + FADE("w:Open!", "#{p}tf-closed", "#{p}tf-open", .4, "the feathers open with gaps") + [ON("w:slips", "#{p}tf-thru", "air slips up through the gaps")],
      words=[("w:Open!", "OPEN!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("glab", GCAM("glab", 1150), "Show me! Open your hands wide, then close them. Open, close!", part=1, q=True, tag="open close", pause=2.0, pcam=GPL("glab"),
      fx=WIDEARMS("w:Open:1", .8) + ARMS("w:close:2", 40, -40, .5, "") + [HOP("w:close:2")], words=[("w:Open:2", "OPEN!", .82, .62, .9, "sun", (.5, .67), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Wings push the air down!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:push"), HOP("w:down!")],
      words=[("w:push", "PUSH!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Push down, and the bird goes up. But how does a bird stay so light? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_bird()],
      fx=[FLAP(0.3, "#{p}fb", 3, .25), SETON("#{p}fb-down"), ON("w:up.", "#{p}fb-lift", "")], words=[("w:light?", "LIGHT?", .8, .16, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 2: a light body and a curved wing
    S("paper_gz", BOARD, "A bird has bones inside its body, just like you do.", part=2, trans="iris", tag="bones", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_bone()],
      fx=[PULSE("w:bones", "#{p}bn-whole", 2, 1.04)], words=[("w:bones", "BONES!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Are a bird's bones solid, all the way through? Yes, or no?", part=2, q=True, tag="question 5", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_bone()],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "No! Birds have hollow bones, with lots of air spaces inside.", part=2, tag="hollow", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_bone()],
      fx=FADE("w:hollow", "#{p}bn-whole", "#{p}bn-cut", .5, "the bone opens: it is hollow"), words=[("w:hollow", "HOLLOW!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Are these hollow bones weak, or strong?", part=2, q=True, tag="question 6", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_bone()],
      fx=[SETON("#{p}bn-cut"), OFF("#{p}bn-whole"), ("signs", "w:weak,", ["WEAK", "STRONG"], 1, "wait:2.0")]),
    S("paper_gz", (960, 650, 1300), "Strong! Bird bones are very light, and very strong.", part=2, tag="strong", pcam=(960, 660, 1500), cam2=(960, 650, 1200), pcam2=(960, 660, 1420), props=[b_bone()],
      fx=[SETON("#{p}bn-cut"), OFF("#{p}bn-whole"), PULSE("w:strong.", "#{p}bn-struts", 2, 1.04)], words=[("w:Strong!", "STRONG!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 560, 1500), "Feathers are light, too. Watch this feather float down!", part=2, tag="feather", pcam=(960, 600, 1700), cam2=(960, 600, 1600), pcam2=(960, 620, 1800), props=[b_feather()],
      fx=[("to", "w:Watch", "#{p}fe_w", {"y": "+=330", "duration": 3.0, "ease": "sine.inOut"}, "the feather floats down"),
          ("to", "w:Watch", "#{p}fe-f", {"keyframes": [{"rotation": r, "svgOrigin": "0 -70", "duration": .5} for r in (18, -18, 18, -18, 18, 0)]}, "")],
      words=[("w:light,", "LIGHT!", .78, .2, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX, 640, 1400), "Float your arms down slowly, like a falling feather.", part=2, q=True, tag="float arms", pause=1.8, pcam=GP("glab"),
      fx=FLOAT("w:Float"), words=[("w:slowly,", "SLOWLY!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Now, a secret about the wing's shape. Here is a wing, seen from the side.", part=2, trans="iris", tag="wing shape", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_foil()],
      fx=[PULSE("w:side.", "#{p}af-foil", 2, 1.04)], words=[("w:secret", "SECRET!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, 1.1), "The top of the wing is curved. The air flows faster over the top.", part=2, tag="curved top", pcam=W(PBOARD, 1.1), cam2=W(BOARD, 1.16), pcam2=W(PBOARD, 1.16), props=[b_foil()],
      fx=[PULSE("w:curved.", "#{p}af-foil", 1, 1.04), ON("w:air", "#{p}af-top", "air flows over the top"), ON("w:faster", "#{p}af-bot", "")],
      words=[("w:curved.", "CURVED!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Where does the air push harder? Under the wing, or on top?", part=2, q=True, tag="question 7", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_foil()],
      fx=[SETON("#{p}af-top", "#{p}af-bot"), ("signs", "w:Under", ["UNDER", "ON TOP"], 0, "wait:2.0")]),
    S("paper_gz", BCLOSE, "Under the wing! That push lifts the bird up. It is called lift.", part=2, tag="lift", pcam=BCLOSEP, cam2=W(BCLOSE, 1.12), pcam2=W(BCLOSEP, 1.12), props=[b_foil()],
      fx=[SETON("#{p}af-bot"), ON("w:push", "#{p}af-push", "the air pushes up under the wing"), ON("w:lift.", "#{p}af-lift", "a big arrow up: lift")],
      words=[("w:lift.", "LIFT!", .78, .16, 1.0, "sun", (.22, .36), .85)]),
    S("gsky", SKY, "Which helps a bird fly better? Heavy bones, or light bones?", part=2, q=True, tag="question 8", pause=3.2, pcam=(760, 600, 1900), props=[skybird(x=1450, y=700, s=.55, p=(1100, 720, .5))], cam2=W(SKY, 1.0), pcam2=(760, 600, 2000),
      fx=[FLAP(0.2, "#{p}sb", 10, .3), MOVE(0.2, "sb", -200, 0, 6.0), ("signs", "w:Heavy", ["HEAVY", "LIGHT"], 1, "wait:2.0")]),
    S("gsky", GCAM("gsky", 1300), "Light bones! Light bones, light feathers, and curved wings help a bird fly.", part=2, tag="light helps", pcam=GP("gsky"), props=[skybird(x=720, y=560, s=.45, p=(650, 430, .35))],
      fx=[FLAP(0.2, "#{p}sb", 10, .3), MOVE(0.2, "sb", 150, -20, 5.0), HOP("w:fly.")], words=[("w:curved", "CURVED!", .2, .25, 1.0, "sun", (.5, .36), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me. Hollow bones, light feathers!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:Hollow"), HOP("w:light")],
      words=[("w:light", "LIGHT!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "A light body, and curved wings. But how does a bird turn, and stop? Let's find out!", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_foil()],
      fx=[SETON("#{p}af-top"), ON(0.6, "#{p}af-lift", "")], words=[("w:turn,", "TURN?", .82, .16, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 3: steering, landing, soaring, the hummingbird
    S("paper_gz", BOARD, "Look at the bird's tail. It helps the bird turn right, or left.", part=3, trans="iris", tag="tail turns", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_top()],
      fx=STEER("w:right,", "#{p}tb", 20) + [ON("w:right,", "#{p}tb-tr", "")] + STEER("w:left.", "#{p}tb", -20) + [ON("w:left.", "#{p}tb-tl", "")],
      words=[("w:tail.", "TAIL!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Can the tail also help a bird slow down? Yes, or no?", part=3, q=True, tag="question 9", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_top()],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", (960, 650, 1300), "Yes! The tail helps a bird slow down, and stop.", part=3, tag="slow down", pcam=(960, 680, 1500), cam2=(960, 650, 1200), pcam2=(960, 680, 1420), props=[b_top()],
      fx=[SPREADTAIL("w:slow", "#{p}tb", 1.7)], words=[("w:slow", "SLOW DOWN!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("gpark", PARK, "To land, a bird spreads out its tail and its wings, to slow down.", part=3, tag="landing", pcam=PARKP, props=[post(), skybird("lb", x=1700, y=500, s=.55, p=(1350, 510, .5))], cam2=W(PARK, .94),
      fx=[FLAP(0.2, "#{p}lb", 3, .26), MOVE(0.2, "lb", -400, 207, 2.4, "power2.out", "the bird glides down to the perch"),
          ("to", "w:tail", "#{p}lb-tail", {"scaleY": 1.7, "svgOrigin": "-110 0", "duration": .4}, "the tail spreads"),
          ("to", "w:wings,", "#{p}lb-wing,#{p}lb-wing2", {"scaleY": 1.15, "svgOrigin": "0 -40", "duration": .4}, "the wings spread")],
      words=[("w:spreads", "SPREAD!", .4, .2, 1.0, "sun", (.5, .36), .85)]),
    S("glab", GCAM("glab", 1150), "Spread your arms wide, and land softly, like a bird!", part=3, q=True, tag="land softly", pause=1.6, pcam=GPL("glab"),
      fx=WIDEARMS("w:Spread", 2.4) + [HOP("w:softly,")], words=[("w:softly,", "SOFTLY!", .82, .62, .9, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "Big birds can stay up for hours, without flapping at all!", part=3, trans="iris", tag="soaring", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_therm()],
      fx=[OFF("#{p}th-air"), ("to", 0.4, "#{p}th-big", {"y": "-=30", "duration": 2.5, "ease": "sine.inOut"}, "the big bird soars")],
      words=[("w:hours,", "HOURS!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, 1.08), "Over warm, sunny ground, warm air rises. It lifts the bird, like a free ride!", part=3, tag="warm air", pcam=W(PBOARD, 1.06), cam2=W(BOARD, 1.14), pcam2=W(PBOARD, 1.12), props=[b_therm()],
      fx=[OFF("#{p}th-air"), ON("w:rises.", "#{p}th-air", "warm air rises"), RISE("w:rises.", "#{p}th", 2.6), ("to", "w:lifts", "#{p}th-big", {"y": "-=70", "duration": 2.2, "ease": "sine.inOut"}, "the bird is lifted")],
      words=[("w:free", "FREE RIDE!", .5, .12, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "Does warm air go up, or down?", part=3, q=True, tag="question 10", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_therm()],
      fx=[RISE(0.3, "#{p}th", 4.0), ("signs", "w:up,", ["UP", "DOWN"], 0, "wait:2.0")]),
    S("paper_gz", (960, 540, 1450), "Up! Warm air rises, and the big bird rises with it.", part=3, tag="rises", pcam=(960, 560, 1500), cam2=(960, 530, 1350), pcam2=(960, 540, 1400), props=[b_therm()],
      fx=[RISE(0.2, "#{p}th", 3.0), ("to", "w:rises,", "#{p}th-big", {"y": "-=60", "duration": 2.0, "ease": "sine.inOut"}, "the bird rises")],
      words=[("w:Up!", "UP!", .8, .16, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Now meet a tiny flyer. The ruby throated hummingbird!", part=3, trans="iris", tag="hummingbird", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_hum()],
      fx=[FLUTTER(0.2, "#{p}hu", 4.0)], words=[("w:tiny", "TINY!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "How many times can it beat its wings in one second? Five, or more than fifty?", part=3, q=True, tag="question 11", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_hum()],
      fx=[FLUTTER(0.2, "#{p}hu", 8.0), ("to", "w:second?", "#{p}hu-bird", {"x": "-=60", "duration": .8, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the hummingbird hovers back and forth"), ("signs", "w:Five,", ["FIVE", "OVER 50"], 1, "wait:2.0")]),
    S("paper_gz", (960, 600, 1300), "More than fifty wingbeats, in just one second!", part=3, tag="fifty", pcam=(1000, 600, 1500), cam2=(960, 620, 1200), pcam2=(1000, 600, 1420), props=[b_hum()],
      fx=[FLUTTER(0.1, "#{p}hu", 4.0), ("count", "w:wingbeats,", 50, 1.0, {"x": 240, "y": 330})], words=[("w:second!", "50+!", .78, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, .94), "And it is the only bird that can fly backward!", part=3, tag="backward", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_hum()],
      fx=[FLUTTER(0.1, "#{p}hu", 4.0), ON("w:backward!", "#{p}hu-back", "an arrow backward"), ("to", "w:fly", "#{p}hu-bird", {"x": "-=170", "duration": 1.4, "ease": "sine.inOut"}, "the hummingbird flies backward")],
      words=[("w:backward!", "BACKWARD!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("glab", (GX, 640, 1400), "Can you wiggle your hands super fast, like a hummingbird?", part=3, q=True, tag="wiggle", pause=1.8, pcam=GP("glab"),
      fx=FLAPARMS("w:wiggle", 10, .09, 55, 75, "Gizmo wiggles his arms fast") + [HOP("w:hummingbird?")], words=[("w:fast,", "FAST!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. The tail steers, the wings lift!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:steers,"), HOP("w:lift!")],
      words=[("w:steers,", "STEER!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Push the air, stay light, and steer with the tail. That is how birds fly!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_bird()],
      fx=[FLAP(0.3, "#{p}fb", 5, .25), SETON("#{p}fb-down"), ON("w:fly!", "#{p}fb-lift", "")], words=[("w:how", "THAT'S HOW!", .78, .16, .95, "sun", (.5, .36), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QCAM, "When a bird pushes its wings down, does it go up, or down?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), props=[b_bird()],
      fx=[WDOWN(0.6, "#{p}fb"), FLAP("end", "#{p}fb", 3, .3), ("signs", "w:up,", ["UP", "DOWN"], 0, "wait:2.0")]),
    S("gsky", SKY, "Up! The wings push the air down, and the bird goes up.", part=4, tag="quiz 1 answer", pcam=SKYP, props=[skybird("so", x=1250, y=760, s=.6, fn=A.sparrow, p=(1000, 760, .55))], cam2=W(SKY, .94),
      fx=[WDOWN("w:wings", "#{p}so"), FLAP("w:air", "#{p}so", 4, .2), MOVE("w:air", "so", 220, -330, 1.8, "power1.out", "the bird lifts off"), HOP("w:up.")],
      words=[("w:Up!", "UP!", .62, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", QCAM, "Are bird bones hollow, or solid?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), trans="iris", props=[b_bone()],
      fx=[("signs", "w:hollow,", ["HOLLOW", "SOLID"], 0, "wait:2.0")]),
    S("paper_gz", BCLOSE, "Hollow! With lots of air spaces, light and strong.", part=4, tag="quiz 2 answer", pcam=BCLOSEP, cam2=W(BCLOSE, .9), pcam2=W(BCLOSEP, .92), props=[b_bone()],
      fx=FADE("w:Hollow!", "#{p}bn-whole", "#{p}bn-cut", .4, "the bone opens") + [PULSE("w:strong.", "#{p}bn-struts", 2, 1.04)], words=[("w:Hollow!", "HOLLOW!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "What helps a bird turn and slow down? Its tail, or its beak?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1800), pcam2=(960, 470, 1980), trans="iris", props=[b_top()],
      fx=[("signs", "w:tail,", ["ITS TAIL", "ITS BEAK"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Its tail! The tail steers, and helps the bird stop.", part=4, tag="quiz 3 answer", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_top()],
      fx=STEER("w:steers,", "#{p}tb", 18) + [SPREADTAIL("w:stop.", "#{p}tb", 1.6)], words=[("w:tail!", "THE TAIL!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gsky", GCAM("gsky", 1300), "Birds push the air, and up they go. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gsky"), props=[skybird(x=40, y=520, s=.45, p=(650, 430, .35))],
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring"), FLAP(0.2, "#{p}sb", 12, .26), MOVE(0.2, "sb", 80, -20, 5.0)], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .62), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gsky", "glake", "gpark") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out (Gizmo at the edge)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep11_short1", "title": "How Does a Bird Take Off? Gizmo Explains", "band": ("HOW DO BIRDS", "TAKE OFF?"), "thumb_text": "PUSH!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "How does a bird take off? Watch its wings!", part=1, q=True, tag="hook: take off", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .92), props=[b_bird()], fx=[FLAP(0.3, "#{p}fb", 4, .25), MOVE(0.3, "fb", 0, -50, 1.8)], words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep11_short2", "title": "Why Are Bird Bones Hollow? Gizmo Explains", "band": ("HOLLOW BIRD", "BONES?"), "thumb_text": "AIR INSIDE!", "part": 2,
     "extra_first": [S("paper_gz", BCLOSE, "Why are bird bones hollow? Let's look inside!", part=2, q=True, tag="hook: hollow bones", pcam=BCLOSEP, who="gizmo", pcam2=W(BCLOSEP, .92),
                       cam2=W(BCLOSE, .9), props=[b_bone()], fx=[PULSE(0.3, "#{p}bn-whole", 2, 1.05)], words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep11_short3", "title": "How Does a Bird Steer? Gizmo Explains", "band": ("HOW DOES A", "BIRD TURN?"), "thumb_text": "TAIL!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "How does a bird steer in the sky? Let's find out!", part=3, q=True, tag="hook: steer", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .96), props=[b_top()], fx=STEER(0.3, "#{p}tb", 16), words=[(0.4, "?", .2, .16, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep11": {"place": "gsky", "cam": (1000, 560, 1300), "actors": [("gizmo", 610, 900, KS)],
                "props": [(A.bluebird_plain, 1340, 600, .95)],
                "words": [("FLAP!", 1350, 880, 190, "sun")]},
    "gc_ep11_short1": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(lambda p: A.bluebird(p).replace('id="' + p + '-down" opacity="0"', 'id="' + p + '-down" opacity="1"'), 960, 600, 1.3)],
                       "words": [("PUSH!", 540, 1620, 220, "sun")]},
    "gc_ep11_short2": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(lambda p: A.bone(p).replace('id="' + p + '-cut" opacity="0"', 'id="' + p + '-cut" opacity="1"'), 960, 640, .7)],
                       "words": [("AIR INSIDE!", 540, 1620, 170, "sun")]},
    "gc_ep11_short3": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.topbird, 960, 640, .9)],
                       "words": [("TAIL!", 540, 1620, 220, "sun")]},
}
