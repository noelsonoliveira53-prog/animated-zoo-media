"""ts_ep01 - Sing With Bolt (Tiny Truck Town's 2D song series): "What Does a Tow Truck Do? Sing With Bolt". The channel's first 2D cartoon song.
Owner, Jan 1 2027: "Create agents for each one of those these should follow the same as animated zoo byut each should generate one song video a day in 2D
carton and upload to their respective channels." Process: docs/KIDS_SONGS_RUN.md. Sung by the song engine on the PC; lyrics in songs/ts_ep01.song.json.

FACTS, read on Jan 1 2027 (about 7:05-7:15 PM ET) through the session's page reader (its stored copies; quotes are what it returned):
 [AAA-F] AAA Auto Club Group, Flatbed vs wheel lift towing. Wheel lift: it raises the front or rear two tires "using a hydraulic boom and metal yoke"; "Unlike
         flatbeds, these trucks do not fully lift the towed vehicle off the ground", the other wheels roll on the road. Flatbed: "a long, flat bed that is used to
         transport vehicles"; "If your vehicle cannot be driven, then a winch is used to hoist your vehicle onto the bed"; "firmly secured to the platform with straps
         and chains"; on the way "from the pickup site to a repair facility".
 [WIKI]  Wikipedia, Tow truck: wheel-lift "a large metal yoke that can be fitted under the front or rear wheels"; flatbed "a bed that can be hydraulically inclined
         and slid back to ground level".
 [AAA-C] AAA Carolinas, Slow Down Move Over: "All 50 states have move over laws for emergency responders, which includes tow trucks."
 [SGI]   Saskatchewan SGI, tow trucks: drivers must slow down when passing a tow truck stopped on the roadside with its amber lights flashing (summary + part quote).
 [AAAFTS] AAA Foundation, roadside vehicle lighting review (summary): drivers associate amber / yellow warning lights with road work and towing; highly visible from afar.
 Sung: two wheels up, two wheels down [AAA-F]; a long flat bed tips down low [AAA-F, WIKI]; the winch pulls the car up [AAA-F, WIKI]; yellow lights flash, cars slow
 down [SGI, AAA-C, AAAFTS]; to the (repair) shop [AAA-F].
 SAFETY: Dot only needs a ride: no crash, nobody stuck or sad. Children stand on the pavement with Tess, a grown-up; nobody runs after a vehicle."""
import sys, os, json
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import art, art2, art_truck as T
from intro_truck import TRUCK_INTRO_STAGES, TRUCK_SUBSCRIBE_LINE, truck_intro_shots
from kit import Kit, prop, S, W

SG = json.load(open(os.path.join(HERE, "songs", "ts_ep01_timing.json"))); B = 60 / SG["bpm"]
GROUP = [("dot", "dot", 345, 938, .62), ("bolt", "bolt", 850, 946, .68), ("rosie", "rosie", 1560, 938, .55), ("kid_a", "kid_a", 1790, 858, .6)]
TOW = lambda x, y=940, s=.68: [("dot", "dot", round(x - 682 * s), y, s), ("bolt", "bolt_tow", x, y, s)]      # Dot's front wheels sit on the lift
KIDS = [("kid_a", "kid_a", 420, 868, .95), ("tess", "tess", 690, 862, 1.05), ("kid_b", "kid_b", 950, 868, .95), ("bolt", "bolt", 1440, 946, .66)]
STAGES = {"tt_town": GROUP, "tt_eve": GROUP, "tt_park": KIDS, "tt_street": [("dot", "dot", 900, 940, .8)], "tt_sea": [("rosie", "rosie", 1180, 940, .66)],
          "tt_shop": [("dot", "dot", 560, 940, .66), ("bolt", "bolt", 1130, 946, .7), ("tess", "tess", 1520, 862, .8)], **TRUCK_INTRO_STAGES}
K = Kit(STAGES); C = K.C
GW = (960, 690, 1840)
ALL = ["bolt", "dot", "rosie", "kid_a", "kid_b", "tess", "minty"]

# ---- moves, silent, on the song's beat
def BOB(*who, amp=15, at="b:0", n=11): return [("to", at, f"#{{p}}{w}-body", {"y": -amp - 3 * (k % 2), "duration": B / 2, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{w} bobs") for k, w in enumerate(who)]
def TURN(at, who, kind, px, d, s, ws=(0, 1)):      # the wheels turn as far as the vehicle rolls
    r = 72 if kind.startswith(("bolt", "rosie")) else 54
    return [("to", at, f"#{{p}}{who}-w{k}", {"rotation": round(px / (2 * 3.14159 * r * s) * 360), "svgOrigin": T.WHEELS[kind][k], "duration": d, "ease": "none"}, "") for k in ws]
def DRIVE(at, who, kind, px, d, s, ws=(0, 1), ease="none"): return [("to", at, f"#{{p}}{who}_w", {"x": f"+={px}", "duration": d, "ease": ease}, f"{who} drives")] + TURN(at, who, kind, px, d, s, ws)
def TILT(at, deg=-9, d=.5): return ("to", at, "#{p}dot-tilt", {"rotation": deg, "svgOrigin": T.WHEELS["dot"][0], "duration": d, "ease": "back.out(1.4)"}, "Dot's front wheels go up" if d > .1 else "")
def LIFT(at, y=-52, d=.5): return ("to", at, "#{p}bolt-lift", {"y": y, "duration": d, "ease": "back.out(1.4)"}, "the lift goes up" if d > .1 else "")
UPSET = [TILT(0, d=.01), LIFT(0, d=.01)]          # Dot is already on the lift
def FLASH(at="b:0", n=6, who="bolt"):             # the two roof lights in turn, one on each beat (about 1.9 a second, never faster)
    k0 = int(at.split(":")[1])
    return [("to", f"b:{k0 + k + off}", f"#{{p}}{who}-glow{side}", {"opacity": o, "duration": .06}, "a yellow light flashes" if o else "") for k in range(0, 2 * n, 2) for side, on in (("L", 0), ("R", 1)) for off, o in ((on, 1), (on + 1, 0))]
HORN = lambda at, who="bolt": ("to", at, f"#{{p}}{who}-horn", {"keyframes": [{"opacity": 1, "scale": .6, "transformOrigin": "0% 50%", "duration": .01}, {"opacity": 0, "scale": 1.15, "duration": .45, "ease": "power1.in"}]}, "beep")      # "to" with keyframes: a fromTo shows its start state from the first frame of the shot
MIRROR = lambda at, who="bolt", n=3: [("to", at, f"#{{p}}{who}-m{k}", {"rotation": a, "transformOrigin": o, "duration": .16, "yoyo": True, "repeat": 2 * n - 1}, "") for k, a, o in (("l", 24, "100% 60%"), ("r", -24, "0% 60%"))]
ARM = lambda at, who, l, r, d=.25: [("to", at, f"#{{p}}{who}-al", {"rotation": l, "svgOrigin": "-44 -196", "duration": d, "ease": "back.out(1.5)"}, f"{who} moves the arms"), ("to", at, f"#{{p}}{who}-ar", {"rotation": r, "svgOrigin": "44 -196", "duration": d, "ease": "back.out(1.5)"}, "")]
UP = lambda at, who: ARM(at, who, 112, -112)
CLAP = lambda at, who, n=2: [("fromto", at, f"#{{p}}{who}-a{k}", {"rotation": a * .35, "svgOrigin": o}, {"rotation": a, "duration": B / 2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.in"}, f"{who} claps" if k == "l" else "") for k, a, o in (("l", -54, "-44 -196"), ("r", 54, "44 -196"))]
WAVE = lambda at, who, n=7: [("fromto", at, f"#{{p}}{who}-ar", {"rotation": -88, "svgOrigin": "44 -196"}, {"rotation": -124, "duration": B / 2, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, f"{who} waves")]
JUMP = lambda who, at, amp=70, n=1: ("to", at, "#{p}" + who, {"y": f"-={amp}", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, f"{who} jumps")
def H(at, text, x, y, k=1.0, cls="sun"): return ("word", at, text, {"x": round(1920 * x), "y": round(1080 * y), "size": round(130 * k), "cls": cls, "space": "hud"})      # a word that stays put while the camera travels
TOW_ = "What does a tow truck do?"


def G(place, cam, line, who="bolt", also=ALL, words=(), fx=(), **kw):
    """One sung line."""
    return S(place, cam, song=line, who=who, also=[a for a in also if a != who], words=words, fx=list(fx), **kw)


def opener(place, tag, q="WHAT DOES IT DO?"):
    return G(place, GW, f"{TOW_} {TOW_}", tag=tag + " 1", cam2=W(GW, 1.04), words=[("b:0", q, .5, .13, .95, "sun")], fx=BOB("dot", "bolt", "rosie") + BOB("kid_a", amp=20) + UP("b:4", "kid_a"))
def job(place, tag, cam, **kw):
    return G(place, cam, "Bolt has a job and he will show it to you!", tag=tag + " 2", hide=["dot", "rosie", "kid_a", "kid_b", "tess"], fx=BOB("bolt", amp=18) + MIRROR("w:show") + [("face", "w:show", "bolt", "wow")], **kw)


BED = lambda at, d, slide=-320, deg=-19.5: [("to", at, "#{p}rosie-beds", {"x": slide, "duration": d, "ease": "power1.inOut"}, "the bed slides" if d > .1 else ""), ("to", at, "#{p}rosie-bedr", {"rotation": deg, "svgOrigin": T.BED_PIVOT, "duration": d, "ease": "power1.inOut"}, "")]
SPIN = lambda at, d, turns=2: ("to", at, "#{p}rosie-drum", {"rotation": -360 * turns, "svgOrigin": T.DRUM, "duration": d, "ease": "none"}, "the winch winds")
CABLE = ("to", 0, "#{p}rosie-cable", {"opacity": 1, "duration": .01}, "")

EP = {"id": "ts_ep01", "kind": "song", "nest": True, "beat": True, "intro": True, "wm": "brand/truck", "voice": "af_bella", "speed": .95, "gap": .3, "music": .5, "lead_in": .25, "tail": 1.0,
      "cast": {"bolt": {"voice": "af_bella", "speed": .95}},
      "song": {"audio": "songs/ts_ep01.mp3", "timing": "songs/ts_ep01_timing.json"},
      "title": "What Does a Tow Truck Do? Sing With Bolt", "thumb_text": "LIFT IT UP!", "series": "Sing With Bolt",
      "description": ("What does a tow truck do? Sing along with Bolt the little red tow truck and find out! Bolt lifts two of Dot's wheels and rolls her gently through the "
                      "town. Rosie the flatbed tips her long, flat bed down low and winds the winch to pull a car up. Yellow lights flash up high so that cars slow down, and off "
                      "they all roll to Tess's repair shop. A bouncy truck song for ages 2-6 with moves to copy: lift your arms, roll your hands, beep your horn and wave to Bolt!\n\n"
                      "Tiny Truck Town makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. Every fact is checked against trusted "
                      "sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nAAA Auto Club Group (flatbed and wheel-lift towing); AAA Carolinas (slow down, move over); AAA Foundation for Traffic Safety (roadside "
                      "vehicle lighting); SGI Saskatchewan (passing tow trucks); Wikipedia (tow truck)."),
      "tags": ["tow truck song", "tow truck for kids", "what does a tow truck do", "truck song for kids", "trucks for toddlers", "kids songs", "sing along", "preschool songs", "toddler songs", "flatbed tow truck",
               "Sing With Bolt", "Bolt the tow truck", "Tiny Truck Town"]}

TC = (620, 745, 1180)      # Dot and Bolt's lift, close
SONG_SHOTS = [
    # ---------------- chorus 1: the town square
    opener("tt_town", "chorus 1"),
    job("tt_town", "chorus 1", (930, 735, 1000), words=[("w:Bolt", "BOLT!", .2, .21, 1.0, "sun")]),
    G("tt_town", (760, 745, 1240), "Lift it up, pull along, one, two, three,", tag="chorus 1 3", actors=[("bolt", "bolt_tow", 930, 946, .78)],
      words=[("w:one,", "1", .09, .36, 1.3, "sun"), ("w:two,", "2", .2, .31, 1.3, "sun"), ("w:three,", "3", .31, .36, 1.3, "sun")],
      fx=[LIFT("w:Lift", -70, .4), LIFT("w:one,", 0, .2), LIFT("w:two,", -70, .2), LIFT("w:three,", 0, .25), *BOB("bolt", amp=10)]),
    G("tt_town", C("tt_town", "bolt", "head", 860, -60, 60), f"{TOW_} Tow with me!", tag="chorus 1 4", hide=["dot", "rosie", "kid_a"], words=[("w:Tow:2", "TOW WITH ME!", .81, .12, .5, "pill")], fx=BOB("bolt", amp=16) + MIRROR("w:Tow:2")),
    # ---------------- verse 1: Dot needs a ride
    G("tt_street", C("tt_street", "dot", "all", 1260, 60, -40), "Dot the car needs a ride today,", tag="Dot needs a ride", who="dot", words=[("w:car", "DOT!", .2, .26, 1.3, "sun")], fx=BOB("dot", amp=14) + MIRROR("w:ride", "dot")),
    G("tt_street", (520, 720, 1400), "Bolt the tow truck is on his way!", tag="Bolt is on his way", cam2=(1120, 720, 1400), actors=[("bolt", "bolt", 440, 946, .82)],
      fx=[H("w:tow", "ON MY WAY!", .72, .2, .9, "pill"), *DRIVE(0, "bolt", "bolt", 660, 5, .82), *BOB("bolt", amp=9)]),
    G("tt_street", TC, "Two wheels up and two wheels down,", tag="two wheels up", actors=TOW(960, 940, .82), words=[("w:up", "2 UP", .42, .17, 1.0, "sun"), ("w:down,", "2 DOWN", .16, .24, .95, "sun")],
      fx=[TILT("w:Two"), LIFT("w:Two"), *BOB("dot", amp=6, at="b:3")]),
    G("tt_town", (560, 715, 1640), "Off they roll right through the town!", tag="off they roll", cam2=(1160, 715, 1640), actors=TOW(790, 940, .74),
      fx=[H("w:roll", "ROLL ALONG!", .3, .17, .95, "pill"), *UPSET, *DRIVE(0, "bolt", "bolt_tow", 640, 5, .74), *DRIVE(0, "dot", "dot", 640, 5, .74, (0,)), *BOB("bolt", "dot", amp=8)]),
    # ---------------- pre-chorus: the children and Tess in the park
    G("tt_park", (685, 640, 1400), "Who can help? Who can help?", who="kid_a", tag="who can help 1", hide=["bolt"], words=[("w:Who:1", "WHO CAN HELP?", .53, .085, .8, "sun")], fx=BOB("kid_a", "tess", "kid_b", amp=14) + ARM("b:0", "kid_b", 40, -40) + ARM("b:2", "kid_a", 40, -40)),
    G("tt_park", (930, 690, 1560), "Clap your hands, Bolt can help!", who="kid_b", tag="clap your hands", cam2=(930, 690, 1600), words=[("w:Clap", "CLAP!", .3, .075, .95, "sun"), ("w:hands,", "CLAP!", .55, .075, .95, "sun")],
      fx=[*CLAP("b:0", "kid_a", 7), *CLAP("b:0", "kid_b", 7), *CLAP("b:0", "tess", 7), *BOB("bolt", amp=16), HORN("w:Bolt")]),
    # ---------------- chorus 2: the park road
    G("tt_park", (960, 690, 1640), f"{TOW_} {TOW_}", tag="chorus 2 1", cam2=(960, 690, 1700), words=[("b:0", "WHAT DOES IT DO?", .5, .075, .85, "sun")], fx=BOB("bolt", "kid_a", "tess", "kid_b", amp=16) + UP("b:2", "kid_a") + UP("b:4", "kid_b")),
    job("tt_park", "chorus 2", (1420, 735, 1000), words=[("w:job", "MY JOB!", .23, .19, .8, "pill")]),
    G("tt_sea", (520, 715, 1640), "Lift it up, pull along, one, two, three,", tag="chorus 2 3", cam2=(1060, 715, 1640), actors=TOW(760, 940, .74),
      fx=[H("w:one,", "1", .3, .18, 1.5), H("w:two,", "2", .5, .15, 1.5), H("w:three,", "3", .7, .18, 1.5), *UPSET, *DRIVE(0, "bolt", "bolt_tow", 580, 5.6, .74), *DRIVE(0, "dot", "dot", 580, 5.6, .74, (0,)), *BOB("bolt", "dot", amp=8)]),
    G("tt_sea", (1030, 720, 900), f"{TOW_} Tow with me!", tag="chorus 2 4", actors=[("bolt", "bolt", 1010, 946, .74)], words=[("w:Tow:2", "TOW WITH ME!", .81, .12, .5, "pill")], fx=BOB("bolt", amp=16) + MIRROR("w:Tow:2")),
    # ---------------- verse 2: Rosie the flatbed by the sea
    G("tt_sea", C("tt_sea", "rosie", "all", 1420, 0, -40), "Rosie's bed is long and flat,", tag="Rosie's bed", who="rosie", words=[("w:Rosie's", "ROSIE!", .25, .25, 1.15, "sun"), ("w:long", "LONG AND FLAT", .28, .47, .62, "pill")], fx=BOB("rosie", amp=10) + MIRROR("w:flat,", "rosie")),
    G("tt_sea", (920, 715, 1480), "Tip it down low, just like that!", tag="the bed tips down", who="rosie", words=[("w:down", "TIP!", .25, .3, 1.3, "sun")], fx=BED("w:Tip", 1.5)),
    G("tt_sea", (760, 740, 1300), "Wind the winch and pull the car,", tag="wind the winch", who="rosie", actors=[("minty", "minty", 408, 940, .567), ("rosie", "rosie", 1180, 940, .66)],
      words=[("w:winch", "ROUND AND ROUND!", .4, .17, .8, "pill")], fx=[*BED(0, .01), CABLE, SPIN(0, 5, 5), *BOB("minty", amp=8)]),
    G("tt_sea", (880, 715, 1480), "Up it rolls, and there you are!", tag="up it rolls", who="rosie", actors=[("rosie", "rosie_load", 1180, 940, .66)],
      words=[("w:Up", "UP!", .13, .42, 1.3, "sun"), ("w:there", "READY TO GO!", .36, .21, .75, "pill")],
      fx=[*BED(0, .01), ("to", 0, "#{p}rosie-load", {"x": -175, "duration": .01}, ""), ("to", "w:Up", "#{p}rosie-load", {"x": 0, "duration": .95, "ease": "sine.inOut"}, "the car rolls up"), SPIN("w:Up", .95, 2),
          *[("to", "w:Up", f"#{{p}}rosie-ld-w{k}", {"rotation": 250, "svgOrigin": T.WHEELS["minty"][k], "duration": .95, "ease": "sine.inOut"}, "") for k in (0, 1)], *BED("w:and", 1.1, 0, 0), ("to", "e:are!", "#{p}rosie-strap", {"opacity": 1, "duration": .15}, "the strap holds the wheel")]),
    # ---------------- bridge: do it with us
    G("tt_park", (685, 640, 1400), "Lift your arms! (Up, up, up!)", tag="lift your arms", who="kid_a", hide=["bolt"], words=[("w:up:1", "UP!", .13, .27, 1.1, "sun"), ("w:up:2", "UP!", .5, .08, .95, "sun"), ("w:up:3", "UP!", .87, .27, 1.1, "sun")],
      fx=[*UP("w:arms!", "kid_a"), *UP("w:arms!", "kid_b"), *UP("w:arms!", "tess"), *[JUMP(w, a, 30) for w in ("kid_a", "kid_b", "tess") for a in ("w:up:1", "w:up:2", "w:up:3")]]),
    G("tt_park", (685, 640, 1400), "Roll your hands! (Round, round, round!)", tag="roll your hands", who="kid_b", hide=["bolt"], words=[("w:round:1", "ROUND!", .14, .3, .7, "sun"), ("w:round:2", "ROUND!", .345, .12, .62, "sun"), ("w:round:3", "ROUND!", .81, .27, .7, "sun")],
      fx=[f for w in ("kid_a", "kid_b", "tess") for f in (("to", 0, f"#{{p}}{w}-al,#{{p}}{w}-ar", {"opacity": 0, "duration": .01}, ""), ("to", 0, f"#{{p}}{w}-roll", {"opacity": 1, "duration": .01}, ""),
                                                          ("to", 0, f"#{{p}}{w}-rollg", {"rotation": 2880, "svgOrigin": "0 -140", "duration": 8 * B * 1.25, "ease": "none"}, "hands roll" if w == "kid_a" else ""))] + BOB("kid_a", "tess", "kid_b", amp=14)),
    G("tt_park", (1440, 735, 1000), "Beep your horn! (Beep, beep, beep!)", tag="beep your horn", hide=["kid_a", "kid_b", "tess"], words=[("w:beep:2", "BEEP!", .84, .13, .8, "sun"), ("w:beep:3", "BEEP!", .84, .28, .8, "sun"), ("w:beep:4", "BEEP!", .84, .43, .8, "sun")],
      fx=[HORN("w:Beep:1"), HORN("w:beep:2"), HORN("w:beep:3"), HORN("w:beep:4"), JUMP("bolt", "w:beep:2", 24), JUMP("bolt", "w:beep:3", 24), JUMP("bolt", "w:beep:4", 24)]),
    G("tt_park", (930, 690, 1560), "Wave to Bolt and stamp your feet!", tag="wave and stamp", who="tess", cam2=(930, 690, 1600), words=[("w:Wave", "WAVE!", .3, .075, .95, "sun"), ("w:stamp", "STAMP!", .6, .075, .95, "sun")],
      fx=[*WAVE("b:0", "kid_a"), *WAVE("b:0", "kid_b"), *WAVE("b:0", "tess"), *MIRROR("w:Wave", n=5), *[JUMP(w, "w:stamp", 26, 3) for w in ("kid_a", "kid_b", "tess")]]),
    # ---------------- verse 3: the lights, the slow cars, the shop
    G("tt_town", (880, 690, 900), "Yellow lights flash way up high,", tag="yellow lights", actors=[("bolt", "bolt", 870, 946, .8)], words=[("w:flash", "FLASH!", .81, .2, .95, "sun")], fx=[*FLASH(n=5), *BOB("bolt", amp=9)]),
    G("tt_town", (960, 730, 1640), "Cars slow down as they go by!", tag="cars slow down", who="minty", actors=[("bolt", "bolt", 1180, 912, .66), ("minty", "minty", 420, 1020, .7)],
      words=[("w:slow", "NICE AND SLOW", .42, .2, .8, "pill")], fx=[*FLASH(n=5), *DRIVE(0, "minty", "minty", 430, 4.6, .7, ease="power1.out")]),
    G("tt_shop", (500, 705, 1640), "To the shop they roll along,", tag="to the shop", cam2=(860, 705, 1640), actors=TOW(700, 940, .74) + [("tess", "tess", 1500, 862, .85)],
      fx=[H("w:shop", "THE REPAIR SHOP", .62, .13, .75, "pill"), *UPSET, *DRIVE(0, "bolt", "bolt_tow", 420, 4.6, .74, ease="power1.out"), *DRIVE(0, "dot", "dot", 420, 4.6, .74, (0,), "power1.out"), *WAVE("b:0", "tess")]),
    G("tt_shop", (1010, 670, 1640), "Tow trucks help us all day long!", tag="tow trucks help us", words=[("w:help", "THANK YOU, BOLT!", .66, .2, .7, "sun")], fx=[*BOB("dot", "bolt", amp=16), *UP("w:help", "tess"), JUMP("dot", "w:long!", 40)]),
    # ---------------- pre-chorus 2: your turn
    G("tt_park", (685, 640, 1400), "Who can help? Who can help?", who="kid_b", tag="who can help 2", hide=["bolt"], words=[("w:Who:1", "WHO CAN HELP?", .53, .085, .8, "sun")], fx=BOB("kid_a", "tess", "kid_b", amp=14) + ARM("b:0", "kid_a", 40, -40) + ARM("b:2", "kid_b", 40, -40)),
    G("tt_park", (1420, 735, 900), "You can help! Yes, you can help!", tag="you can help", hide=["kid_a", "kid_b", "tess"], words=[("w:You", "YOU!", .19, .26, 1.2, "sun")], fx=BOB("bolt", amp=16) + MIRROR("w:Yes,") + [("face", "w:You", "bolt", "wow")]),
    # ---------------- the last chorus: the town in the evening
    opener("tt_eve", "chorus 3"),
    job("tt_eve", "chorus 3", (930, 735, 1000), words=[("w:Bolt", "BOLT!", .2, .21, 1.0, "sun")]),
    G("tt_eve", (960, 640, 1400), "You can do it, one, two, three,", tag="chorus 3 3", who="kid_a", actors=[("kid_a", "kid_a", 660, 866, .95), ("tess", "tess", 960, 862, 1.05), ("kid_b", "kid_b", 1250, 866, .95)],
      words=[("w:one,", "1", .28, .15, 1.0, "sun"), ("w:two,", "2", .5, .07, .9, "sun"), ("w:three,", "3", .71, .15, 1.0, "sun")], fx=[JUMP("kid_a", "w:one,", 46), JUMP("tess", "w:two,", 40), JUMP("kid_b", "w:three,", 46), *UP("w:one,", "kid_a"), *UP("w:two,", "tess"), *UP("w:three,", "kid_b")]),
    G("tt_eve", C("tt_eve", "bolt", "head", 860, -60, 60), f"{TOW_} Sing with me!", tag="chorus 3 4", hide=["dot", "rosie", "kid_a"], words=[("w:Sing", "SING WITH ME!", .81, .12, .48, "pill")], fx=BOB("bolt", amp=16) + MIRROR("w:Sing")),
    G("tt_eve", GW, f"{TOW_} Hooray for you!", tag="hooray", cam2=W(GW, 1.04), words=[("w:Hooray", "HOORAY!", .5, .13, 1.3, "sun")], fx=[*FLASH(n=6), *BOB("dot", "bolt", "rosie", n=5), *[JUMP(w, "w:Hooray", 46, 2) for w in ("dot", "bolt", "rosie", "kid_a")], *UP("w:Hooray", "kid_a")]),
    G("tt_eve", (960, 640, 1400), "~", tag="the last notes", who="kid_a", actors=[("kid_a", "kid_a", 660, 866, .95), ("tess", "tess", 960, 862, 1.05), ("kid_b", "kid_b", 1250, 866, .95)],
      words=[("b:0", "WE SANG IT!", .5, .1, .68, "sun")], fx=[*UP("b:0", "kid_a"), *UP("b:0", "kid_b"), *UP("b:1", "tess"), JUMP("kid_a", "b:1", 46, 2), JUMP("kid_b", "b:2", 46, 2), JUMP("tess", "b:3", 40, 2)]),
]

SHOTS = [
    S("tt_town", (880, 700, 1320), "What does a tow truck do? I'm Bolt! Sing with me!", who="bolt", q=True, tag="hook", hide=["dot", "rosie", "kid_a"], actors=[("bolt", "bolt", 1125, 946, .84)], cam2=(880, 700, 1260),
      words=[("w:tow", "TOW TRUCK?", .24, .24, .8, "sun")],
      fx=[("hop", "w:Bolt!", "bolt"), *MIRROR("w:Sing")]),
    *truck_intro_shots(),
    *SONG_SHOTS,
    S("tt_eve", (930, 720, 1120), TRUCK_SUBSCRIBE_LINE, who="bolt", tag="goodbye: like and subscribe", hide=["dot", "rosie", "kid_a"], cam2=(930, 720, 1040),
      words=[("w:Thank", "THANK YOU!", .26, .24, .75, "sun"), ("w:See", "SEE YOU!", .82, .22, .7, "pill")],
      fx=[("hop", "w:Thank", "bolt"), *BOB("bolt", amp=10, at="b:2", n=3), HORN("w:like:2"), HORN("w:subscribe."), *[("to", "w:subscribe.", f"#{{p}}bolt-glow{k}", {"keyframes": [{"opacity": 1, "duration": .12}, {"opacity": 1, "duration": .8}, {"opacity": 0, "duration": .25}]}, "his roof lights come on" if k == "L" else "") for k in "LR"], *MIRROR("w:See", n=4)]),
    *truck_intro_shots(close=True),      # the closing screen
]
SHORTS = []
THUMBS = {"ts_ep01": {"place": "tt_street", "cam": (790, 715, 1260), "actors": [("dot", 470, 940, .88, False, "gsap.set('#P-tilt',{rotation:-9,svgOrigin:'-230 -54'});"), ("bolt_tow", 1070, 940, .88, False, "gsap.set('#P-lift',{y:-52});gsap.set('#P-jaw',{opacity:1});")],
                      "props": [], "words": [("LIFT", 250, 150, 200, "sun", -4), ("IT UP!", 330, 320, 170, "", -4)]}}
