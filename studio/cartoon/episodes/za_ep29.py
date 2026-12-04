"""za_ep29 - Milo's Zoo Adventures: "Who Makes the Little Lights at Night?" (theme title "Hazel and the Little Glowing Lights"; cartoon adventure, the 3D
music-and-sync process: "beat"). Night forest week, adventure 3: the third story with Hazel the hedgehog.
Tiny lights blink in the night forest. Hazel wants to find out who is making them. Obstacle 1: on the starry hill: are they stars? No: the stars
are far, far up in the sky, and the little lights are down low, by the grass. Obstacle 2: at the pond: is it the moon on the water? No: that is
the big round moon, shining on the water; it does not blink and it does not fly. Obstacle 3: in the clearing: is it Milo's shiny feathers? No:
Milo's feathers shine in the moonlight, but they do not blink, and when Milo flies away the little lights are still there. Low moment: every
time Hazel runs to the lights, they fly away ("maybe I will never find out"; a little sad, never crying; Milo stays with her). Then Hazel has her
own idea: hedgehogs can be very quiet and very still. She waits in the tall grass, the lights come close, and one lands on her nose: a little
beetle with a glowing tail end, a firefly. Hazel SAYS the rhyme, the tune is played on instruments, and they watch the fireflies twinkle.
Nobody is hurt, lost, crying or trapped: nobody catches a firefly (Hazel only watches and says hello; the firefly flies off on its own), the
wood is calm and moonlit.

FACTS, read at the source on Dec 3 2026, about 7:45 PM ET (each page fetched by the session's page reader, which quoted these sentences verbatim):
 [NGK] National Geographic Kids, "Firefly" (kids.nationalgeographic.com/animals/invertebrates/facts/firefly)
   "Also known as lightning bugs, fireflies are beetles."   "They use this light, called bioluminescence, to light up the ends of their abdomen."
   "Fireflies mostly use their light to "talk" to other fireflies and find a mate."   "As the sun sets, tiny flashes of light start to flicker throughout the trees."
 [NG]  National Geographic, "Fireflies" (nationalgeographic.com/animals/invertebrates/facts/fireflies)
   "Fireflies are familiar, but few realize that these insects are actually beetles, nocturnal members of the family Lampyridae."
   "Fireflies have dedicated light organs that are located under their abdomens."   "Each blinking pattern is an optical signal that helps fireflies find potential mates."
 [SM]  Smithsonian Magazine, "14 Fun Facts About Fireflies" (smithsonianmag.com/science-nature/14-fun-facts-about-fireflies-142999290)
   "There are more than 2,000 species of fireflies, a type of beetle."
   "Fireflies are among the many species that are bioluminescent, meaning that they can produce their own light."
 [BK]  Britannica Kids, "firefly" (kids.britannica.com/students/article/firefly/274318)
   "Despite their name, fireflies are not really flies—they are beetles"   "They are produced in the luminous organ that is located in the end segments of the insect's body."
 [MS]  Mississippi State University, MiMs fact sheet "Lampyridae" (mem.org.msstate.edu/MIMS/FactSheets/MiMs_Lampyridae.pdf)
   "Fireflies aren't flies at all! They're beetles!"   "Around 80% of fireflies are bioluminescent, meaning they make their own light."
 Said as facts in the film (three fact boards, questions, recap): fireflies are beetles, not flies [NGK, NG, SM, BK, MS]; fireflies make their own light,
 at the end of their body [SM, MS, NGK, BK]; fireflies blink their lights to "talk" to other fireflies [NGK, NG, BK].
 NOT said as facts: anything about hedgehogs (no hedgehog page was read today: Hazel being awake at night is this story), that every firefly glows
 (MS: "around 80%": the film says "fireflies make their own light" of the fireflies in the story and on the board), what fireflies eat, mates.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep13 as A13         # think_bulb
import art_za_ep17 as A17         # the night-wood places, hog_lids
import art_za_ep29 as A
import kit
from kit import Kit, S, prop
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)

EP = {"id": "za_ep29", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.3, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "hazel": {"voice": "af_sky", "speed": .88, "pitch": 4, "formant": 1.2, "gain": .95}},
      "title": "Who Makes the Little Lights at Night?", "thumb_text": "GLOW!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who makes the little lights at night? Tiny lights are blinking in the night forest, and Hazel the hedgehog wants to find out who "
                      "is making them. Are they the stars? The moon on the pond? Milo's shiny feathers? Every time Hazel runs close, the little lights "
                      "fly away... Then Hazel has her very own idea. A gentle night forest adventure for ages 2-6 about being patient, with questions "
                      "to answer, moves to copy and a little tune.\n"
                      "Kids see that fireflies are beetles, not flies, that fireflies make their own light at the end of their body, and that fireflies "
                      "blink their lights to talk to other fireflies.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic Kids (Firefly); National Geographic (Fireflies); Smithsonian Magazine "
                      "(14 Fun Facts About Fireflies); Britannica Kids (firefly); Mississippi State University (MiMs fact sheet: Lampyridae)."),
      "tags": ["fireflies for kids", "firefly cartoon", "hedgehog for kids", "hedgehog cartoon", "night animals for kids", "bugs for kids",
               "animal stories for kids", "kids adventure cartoon", "nature for kids", "preschool", "toddlers", "Milo the bluebird", "The Animated Zoo"]}

HZ = lambda x, y=945, s=.72, f=False: ("hazel", "hedgehog", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "nightforest": [HZ(520), MI(980, 620)],
    "dusk_wood": [HZ(620, 940), MI(1120, 600)],
    "starhill": [HZ(700, 940), MI(1100, 600)],
    "moonpond": [HZ(420), MI(250, 580)],
    "logglade": [HZ(420), MI(250, 560)],
    "darkwood": [HZ(760), MI(1080, 640)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
CH = lambda place, w=760, dx=120, dy=0, stage=None: C(place, "hazel", "head", w, dx, dy, stage=stage)        # Hazel's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)           # Milo: low in the frame, under the signs
NOSE = lambda x, y=945, s=.72: (round(x + 288 * s), round(y - 80 * s - 22 * s))                              # where a firefly sits on Hazel's nose

# ---- the little lights
PTS = [(-300, -40), (-150, -170), (0, -60), (160, -200), (300, -30), (-60, -300), (430, -150)]
SW = lambda x, y, s=.42, pts=PTS, hidden=False, b=False: prop("sw", lambda p: A.swarm(p, pts, s, b), x, y, 1.0, hidden)       # b: little fireflies (after the reveal), else only lights
PTS2 = [(-250, 40), (-80, -80), (90, 20), (260, -100), (420, 10), (-160, -200), (340, -230)]
BLINK = lambda at, n=11, pid="sw": ("to", at, ".{p}%s-gA" % pid, {"opacity": .15, "duration": .35, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the little lights blink")
BLINK2 = lambda at, n=11, pid="sw": ("fromto", at, ".{p}%s-gB" % pid, {"opacity": .15}, {"opacity": 1, "duration": .35, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "")
DRIFT = lambda at, n=3, pid="sw", k=7: [("to", at, "#{p}%s-f%d" % (pid, i), {"y": -26 if i % 2 else 22, "x": 14 if i % 3 else -16, "duration": 1.1 + .15 * i, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the little lights drift" if i == 0 else "") for i in range(k)]
AWAY = lambda at, pid="sw", k=7: [("to", at, "#{p}%s-f%d" % (pid, i), {"y": -700 - 60 * i, "x": 200 + 70 * i, "duration": 1.6, "ease": "power1.in"}, "the little lights fly away" if i == 0 else "") for i in range(k)]
LIGHTS = lambda at, n=11, pid="sw": [BLINK(at, n, pid), BLINK2(at, n, pid), *DRIFT(at, max(1, n // 4), pid)]
FF = lambda x, y, s=.5, hidden=False: prop("ff", A.firefly, x, y, s, hidden)
FFGLOW = lambda at, n=7, pid="ff": ("to", at, "#{p}%s-glow" % pid, {"opacity": .3, "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "the firefly's light blinks")
FLUTTER = lambda at, n=9, pid="ff": ("to", at, "#{p}%s-wing" % pid, {"rotation": -14, "svgOrigin": "0 -30", "duration": .08, "yoyo": True, "repeat": n}, "the firefly's wings flutter")
GRASS = lambda x, y=952, s=1.0: prop("gr", A.tallgrass, x, y, s)
SHINE = lambda x, y, s=.7, hidden=True: prop("shn", A.shine, x, y, s, hidden)
TWINK = lambda at, n=7: ("to", at, "#{p}shn", {"scale": 1.25, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": n}, "the sparkles twinkle")
SNIFFS = lambda at, n=6: ("to", at, "#{p}hazel-neck", {"y": -8, "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Hazel sniffs")
UPLOOK = lambda at, deg=-14: ("lookat", at, "hazel", deg)
SCURRY = lambda at, dx, d: ("walk", at, "hazel", dx, d)

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "E4:1 G4:1 C5:1 G4:1 B4:1 D5:1 G4:1", "rest": 1},      # blink, blink, little light (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "C5:1 A4:1 F4:1 A4:1 G4:1 C5:1 E5:1", "rest": 1}])     # glowing in the dark tonight (F bar, C bar)
SING_END = dict(REFRAIN, chords="G C", lines=[{"text": "~ ~ ~ ~ ~", "notes": "D5:1 B4:1 D5:1 G4:1 C5:2", "rest": 2}])
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Blink, blink, little light, glowing in the dark tonight! A little beetle, small and bright, makes its very own light!"

QUIET = [HZ(640, 948), MI(1240, 900)]            # Hazel waits in the tall grass in the clearing, Milo beside her
SPOT = NOSE(640, 948)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise in the first seconds: little lights blink around Hazel in the dark wood
    S("nightforest", (760, 640, 1300), "Who makes the little lights at night? Look! Blink, blink! Who can it be?", beat="hook", tag="hook: little lights blink round Hazel",
      cam2=(760, 720, 960), hide=["milo"], actors=[HZ(300)], props=[SW(1120, 880)],
      fx=[("face", 0.02, "hazel", "wow"), *LIGHTS(0.1, 15), SCURRY(0.1, 220, 1.6), UPLOOK("w:Look!", -10), ("lookat", "w:Who:2", "hazel", 0)],
      words=[("w:lights", "LITTLE LIGHTS?", .4, .32, .62, "sun"), ("w:Blink,", "BLINK, BLINK!", .64, .46, .56, "pill")]),      # a real push-in and Hazel scurrying in (render 1: pace_check 10.5 s at 0:00)
    S("nightforest", (900, 580, 1700), "Are the little lights up in the sky, or down by the grass?", q=True, beat="hook", tag="question: sky or grass", pause=3.2,
      cam2=(900, 580, 1700), hide=["milo"], props=[SW(1150, 900)],
      fx=[("face", 0.02, "hazel", "wow"), *LIGHTS(0.1, 19), ("signs", "w:sky,", ["SKY", "GRASS"], 1, "wait:1.8")]),
    *intro_shots(),      # the main intro, right after the hook
    # ------------------------------------------------------------ GOAL: Hazel wants to find out who makes the little lights
    S("dusk_wood", WIDE, "Hello, I'm Milo! The moon is up, and Hazel the hedgehog is awake.", trans="iris", beat="goal", tag="Milo and Hazel by her nest",
      cam2=(960, 570, 1800), actors=[HZ(330, 948, .5), MI(1120, 600)],
      fx=[("hop", "w:Hello,", "milo"), ("face", 0.02, "hazel", "sleepy"), SCURRY("w:Hazel", 280, 1.6), ("face", "w:awake.", "hazel", "happy")],
      words=[("w:moon", "THE MOON!", .62, .14, .7, "sun"), ("w:Hazel", "HAZEL", .34, .6, .62, "pill")]),
    S("dusk_wood", CH("dusk_wood"), "Good evening, Milo! Look at the little lights! Who is making them? I want to find out!", who="hazel", beat="goal", tag="Hazel: I want to find out",
      hide=["milo"], props=[SW(1000, 700, .36)],
      fx=[("face", 0.02, "hazel", "happy"), *LIGHTS(0.1, 13), ("face", "w:lights!", "hazel", "wow"), ("nod", "w:find", "hazel")],
      words=[("w:making", "WHO?", .74, .2, .9, "sun"), ("w:find", "FIND OUT!", .74, .4, .75, "pill")]),
    S("dusk_wood", (900, 640, 1500), "Can you blink, like the little lights? Open your hands, and close them. Blink, blink!", q=True, beat="goal", tag="copy me: blink your hands", pause=3.0,
      cam2=(910, 650, 1740), actors=[HZ(620, 940), MI(1120, 760)], props=[SW(640, 600, .36)],
      fx=[("face", 0.02, "hazel", "happy"), *LIGHTS(0.1, 17), ("hop", "w:Open", "milo"), ("hop", "w:close", "milo"), ("hop", "wait:0.6", "hazel"), ("hop", "wait:1.6", "milo")],
      words=[("w:Blink,", "BLINK, BLINK!", .3, .14, .7, "sun"), ("wait:0.4", "YOUR TURN!", .3, .28, .66, "pill")]),
    S("dusk_wood", (900, 640, 1500), "Who wants to find out about the little lights? Hazel, or the moon?", q=True, beat="goal", tag="question: Hazel or the moon", pause=3.2,
      cam2=(910, 650, 1740), actors=[HZ(620, 940), MI(1120, 760)], props=[SW(640, 600, .36)],
      fx=[("face", 0.02, "hazel", "wow"), *LIGHTS(0.1, 17), ("signs", "w:Hazel,", ["HAZEL", "MOON"], 0, "wait:1.8"), ("fly", "w:Hazel,", "milo", 1180, 700, 1.6)]),
    # ------------------------------------------------------------ OBSTACLE 1: the starry hill: are they stars? No: the stars are far, far up
    S("starhill", WIDE, "Hazel and Milo go up a little hill. Look up! The sky is full of stars.", trans="iris", beat="obstacle1", tag="the starry hill",
      cam2=(960, 560, 1800), actors=[HZ(240, 940), MI(80, 640)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.1, 440, 3.0), ("fly", 0.2, "milo", 1100, 600, 3.0), UPLOOK("w:Look", -14), ("face", "w:stars.", "hazel", "wow")],
      words=[("w:hill.", "A LITTLE HILL", .34, .3, .62, "pill"), ("w:stars.", "STARS!", .5, .14, .9, "sun")]),
    S("starhill", CH("starhill", stage=[HZ(700, 940)]), "Maybe the little lights are stars! They twinkle, too.", who="hazel", beat="obstacle1", tag="Hazel: maybe they are stars",
      actors=[HZ(700, 940)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -14), ("nod", "w:stars!", "hazel")],
      words=[("w:stars!", "STARS?", .74, .2, .9, "sun")]),
    S("starhill", MB("starhill", dy=40, stage=[MI(1100, 700)]), "But the stars are far, far up, in the sky. The little lights are down low, by the grass.", who="milo", beat="obstacle1", tag="Milo: the stars are far up",
      actors=[MI(1100, 700)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:far,", "milo"), ("hop", "w:low,", "milo")],
      words=[("w:far,", "FAR, FAR UP!", .24, .16, .66, "sun"), ("w:low,", "DOWN LOW", .22, .6, .66, "pill")]),
    S("starhill", (900, 600, 1500), "Can you reach up high, to the stars? Stretch, stretch, way up high!", q=True, beat="obstacle1", tag="copy me: reach up high", pause=3.0,
      cam2=(900, 610, 1740), actors=[HZ(700, 940), MI(1100, 760)],
      fx=[("face", 0.02, "hazel", "happy"), UPLOOK(0.1, -14), ("to", "w:Stretch,", "#{p}milo-wl,#{p}milo-wr", {"y": -40, "duration": .4, "yoyo": True, "repeat": 5}, "Milo stretches his wings up"),
          ("fly", "w:high,", "milo", 1100, 600, 1.4), ("hop", "wait:0.6", "hazel"), ("fly", "wait:1.6", "milo", 1100, 760, 1.0)],
      words=[("w:Stretch,", "STRETCH!", .3, .3, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .44, .66, "pill")]),
    S("starhill", (900, 600, 1500), "Are the stars close to Hazel, or far away?", q=True, beat="obstacle1", tag="question: close or far", pause=3.2,
      cam2=(900, 610, 1740), actors=[HZ(700, 940), MI(1150, 760)],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK(0.1, -14), ("signs", "w:close", ["CLOSE", "FAR"], 1, "wait:1.8"), ("fly", "w:close", "milo", 1200, 700, 1.6)]),
    S("starhill", (1050, 760, 1300), "Look, friends! Down by the grass, the little lights blink again. They are not stars!", beat="obstacle1", tag="the lights are down by the grass",
      cam2=(1050, 770, 1240), actors=[HZ(700, 940)], hide=["milo"], props=[SW(1360, 900, .36)],
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", "w:Down", "hazel", 10), *LIGHTS("w:Down", 13)],
      words=[("w:not", "NOT STARS!", .5, .14, .8, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 2: the pond: is it the moon on the water? No: the moon does not blink
    S("moonpond", WIDE, "Next, Hazel sees a big round light, in the pond. Maybe the little lights live in the water!", trans="iris", beat="obstacle2", tag="the pond: a light in the water",
      cam2=(980, 560, 1800), actors=[HZ(140), MI(80, 580)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.1, 440, 3.0), ("fly", 0.2, "milo", 300, 600, 3.0), ("face", "w:light,", "hazel", "wow"), ("lookat", "w:pond.", "hazel", 10)],
      words=[("w:round", "A ROUND LIGHT", .42, .28, .6, "pill"), ("w:water!", "IN THE WATER?", .42, .14, .6, "sun")]),
    S("moonpond", (1220, 700, 1400), "Hazel tiptoes to the water. Tip, tip, tiptoe. And she peeks in.", beat="obstacle2", tag="Hazel tiptoes to the water",
      cam2=(1230, 710, 1340), actors=[HZ(720)], hide=["milo"],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY("w:tiptoes", 120, 2.4), *[("to", f"w:{w}", "#{p}hazel", {"y": "-=14", "duration": .14, "yoyo": True, "repeat": 1}, "Hazel tiptoes") for w in ("Tip,", "tip,", "tiptoe.")],
          ("lookat", "w:peeks", "hazel", 14)],
      words=[("w:Tip,", "TIP, TIP!", .3, .14, .8, "sun"), ("w:peeks", "PEEK!", .7, .14, .8, "pill")]),
    S("moonpond", (1200, 600, 1800), "It is the moon! The big round moon, up in the sky, shines on the water.", beat="obstacle2", tag="it is the moon on the water",
      cam2=(1200, 610, 1740), actors=[HZ(840)], hide=["milo"],
      fx=[("face", 0.02, "hazel", "wow"), UPLOOK("w:up", -16), ("to", "w:shines", "#{p}moonr", {"scaleX": 1.1, "transformOrigin": "1440px 966px", "duration": .5, "yoyo": True, "repeat": 5}, "the moon on the water shimmers")],
      words=[("w:moon!", "THE MOON!", .3, .16, .8, "sun"), ("w:shines", "ON THE WATER", .7, .46, .6, "pill")]),
    S("moonpond", CH("moonpond", stage=[HZ(840)]), "Oh! The moon does not blink, and it does not fly. It is not the little lights.", who="hazel", beat="obstacle2", tag="Hazel: the moon does not blink",
      actors=[HZ(840)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), ("nod", "w:blink,", "hazel"), ("nod", "w:fly.", "hazel"), ("face", "w:not:3", "hazel", "sad")],
      words=[("w:blink,", "NO BLINK!", .74, .2, .8, "pill"), ("w:fly.", "NO FLYING!", .74, .38, .75, "sun")]),
    S("moonpond", (1100, 640, 1500), "Can you make little waves, like the water? Wiggle your fingers, wiggle, wiggle!", q=True, beat="obstacle2", tag="copy me: little waves", pause=3.0,
      cam2=(1100, 650, 1740), actors=[HZ(600), MI(500, 600)],
      fx=[("face", 0.02, "hazel", "happy"), ("to", "w:waves,", "#{p}moonr", {"x": 20, "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, "the water wiggles"),
          ("fly", "w:Wiggle", "milo", 560, 520, 1.4), ("hop", "wait:0.6", "hazel"), ("fly", "wait:1.6", "milo", 500, 600, 1.0)],
      words=[("w:Wiggle", "WIGGLE!", .7, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .7, .28, .66, "pill")]),
    S("moonpond", (1100, 640, 1500), "What shines on the water? The moon, or the sun?", q=True, beat="obstacle2", tag="question: moon or sun", pause=3.2,
      cam2=(1100, 650, 1740), actors=[HZ(600), MI(500, 600)],
      fx=[("face", 0.02, "hazel", "wow"), ("lookat", 0.3, "hazel", 10), ("signs", "w:moon,", ["MOON", "SUN"], 0, "wait:1.8"), ("hop", "wait:1.0", "milo")]),
    # ------------------------------------------------------------ OBSTACLE 3: the clearing: is it Milo's shiny feathers? No: they do not blink
    S("logglade", WIDE, "Then, in the clearing, Hazel sees something shine. It is Milo! His feathers shine in the moonlight.", trans="iris", beat="obstacle3", tag="the clearing: Milo's feathers shine",
      cam2=(990, 560, 1800), actors=[HZ(200), MI(1000, 600)], props=[SHINE(1000, 520, .7)],
      fx=[("face", 0.02, "hazel", "happy"), SCURRY(0.1, 380, 2.6), ("face", "w:shine.", "hazel", "wow"), ("show", "w:Milo!", "shn"), TWINK("w:feathers", 7), ("hop", "w:Milo!", "milo")],
      words=[("w:Milo!", "SHINY!", .7, .14, .8, "sun"), ("w:moonlight.", "MOONLIGHT", .3, .3, .6, "pill")]),
    S("logglade", CH("logglade", stage=[HZ(580)]), "Milo! Are you the little lights? Your feathers are so shiny!", who="hazel", beat="obstacle3", tag="Hazel: Milo, is it you?",
      actors=[HZ(580)], hide=["milo"], fx=[("face", 0.02, "hazel", "wow"), ("nod", "w:you", "hazel"), ("hop", "w:shiny!", "hazel")],
      words=[("w:you", "IS IT YOU?", .74, .2, .8, "sun")]),
    S("logglade", MB("logglade", stage=[MI(1000, 700)]), "Ha ha! My feathers are shiny, but they do not blink. Watch! I fly away.", who="milo", beat="obstacle3", tag="Milo: they do not blink",
      actors=[MI(1000, 700)], props=[SHINE(1150, 500, .5, False)],
      fx=[("face", 0.02, "milo", "happy"), TWINK(0.2, 5), ("hop", "w:Ha", "milo"), ("hide", "w:Watch!", "shn"), ("fly", "w:fly", "milo", 1750, 380, 1.0)],
      words=[("w:blink.", "NO BLINK!", .26, .16, .8, "pill")]),
    S("logglade", (1000, 700, 1400), "Milo flies behind the bush. And look! The little lights are still there, blinking.", beat="obstacle3", tag="Milo is gone, the lights are still there",
      cam2=(1010, 710, 1340), actors=[HZ(580), MI(1300, 560)], props=[SW(1200, 800, .36)],
      fx=[("face", 0.02, "hazel", "wow"), ("fly", 0.2, "milo", 1660, 760, 1.6), ("to", "w:bush.", "#{p}milo_w", {"opacity": 0, "duration": .4}, "Milo hides behind the bush"),
          ("show", 0.0, "sw"), *LIGHTS("w:look!", 13)],
      words=[("w:still", "STILL THERE!", .4, .14, .7, "sun")]),
    S("logglade", (1000, 700, 1400), "Are the little lights Milo's feathers? Yes, or no?", q=True, beat="obstacle3", tag="question: Milo's feathers", pause=3.2,
      cam2=(1010, 710, 1640), actors=[HZ(580), MI(420, 620)], props=[SW(1200, 800, .36)],
      fx=[("face", 0.02, "hazel", "wow"), *LIGHTS(0.1, 17), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:1.8"), ("hop", "wait:1.0", "milo")]),
    S("logglade", (900, 680, 1500), "Can you flap your wings, like Milo? Flap, flap, flap!", q=True, beat="obstacle3", tag="copy me: flap like Milo", pause=3.0,
      cam2=(900, 690, 1740), actors=[HZ(580), MI(1100, 700)],
      fx=[("face", 0.02, "hazel", "happy"), ("to", "w:Flap,", "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .2, "yoyo": True, "repeat": 15}, "Milo flaps"),
          ("fly", "w:Flap,", "milo", 1200, 560, 1.4), ("hop", "wait:0.6", "hazel"), ("fly", "wait:1.6", "milo", 1100, 700, 1.0)],
      words=[("w:Flap,", "FLAP, FLAP!", .3, .14, .8, "sun"), ("wait:0.4", "YOUR TURN!", .3, .28, .66, "pill")]),
    # ------------------------------------------------------------ LOW MOMENT: every time Hazel runs close, the lights fly away (gentle: nobody cries, Milo stays)
    S("darkwood", WIDE, "Hazel runs to the little lights. Quick, quick! But whoosh, they fly away, up high!", trans="iris", beat="low", tag="the lights fly away",
      cam2=(990, 560, 1800), actors=[HZ(260), MI(80, 600)], props=[SW(1100, 760, .36)],
      fx=[("face", 0.02, "hazel", "happy"), BLINK(0.1, 9), BLINK2(0.1, 9), SCURRY("w:runs", 520, 1.6), ("fly", 0.3, "milo", 600, 600, 2.4), *AWAY("w:whoosh,"),
          ("face", "w:whoosh,", "hazel", "wow"), UPLOOK("w:high!", -16)],
      words=[("w:Quick,", "QUICK, QUICK!", .3, .14, .7, "pill"), ("w:whoosh,", "WHOOSH!", .7, .3, .8, "sun")]),
    S("darkwood", (780, 700, 1300), "Again, and again! Every time Hazel comes close, the little lights fly away. Hazel sits down.", beat="low", tag="again and again: Hazel sits down",
      cam2=(790, 710, 1240), actors=[HZ(640), MI(1240, 820)], props=[SW(820, 560, .34)],
      fx=[("face", 0.02, "hazel", "happy"), BLINK(0.1, 5), BLINK2(0.1, 5), SCURRY("w:close,", 120, .8), *AWAY("w:fly"), ("face", "w:sits", "hazel", "sad"),
          ("to", "w:sits", "#{p}hazel", {"y": "+=8", "duration": .6}, "Hazel sits down")],
      words=[("w:Again,", "AGAIN!", .3, .14, .8, "sun"), ("w:sits", "SIT DOWN", .42, .3, .66, "pill")]),
    S("darkwood", CH("darkwood", stage=[HZ(760)]), "The little lights always fly away. Maybe I will never find out.", who="hazel", beat="low", tag="Hazel: maybe I will never find out",
      actors=[HZ(760)], hide=["milo"], fx=[("face", 0.02, "hazel", "sad"), ("lookat", "w:Maybe", "hazel", 10), ("nod", "w:never", "hazel")],
      words=[("w:away.", "FLY AWAY", .74, .2, .75, "pill")]),
    S("darkwood", (900, 680, 1300), "It's okay, Hazel. I am right here with you. Let's think, together.", who="milo", beat="low", tag="Milo: I am right here",
      cam2=(900, 690, 1240), actors=[HZ(760), MI(1180, 760)],
      fx=[("face", 0.02, "hazel", "sad"), ("fly", 0.2, "milo", 1140, 820, 1.2), ("hop", "w:right", "milo"), ("face", "w:together.", "hazel", "happy"), ("hop", "w:together.", "milo")],
      words=[("w:right", "RIGHT HERE", .3, .14, .66, "sun"), ("w:together.", "TOGETHER!", .3, .28, .66, "pill")]),
    S("darkwood", (900, 680, 1500), "How does Hazel feel now? A little sad, or very happy?", q=True, beat="low", tag="question: sad or happy", pause=3.2,
      cam2=(900, 690, 1740), actors=[HZ(760), MI(1180, 820)], fx=[("face", 0.02, "hazel", "sad"), ("lookat", 0.3, "hazel", 8), ("signs", "w:sad,", ["SAD", "HAPPY"], 0, "wait:1.8"), ("hop", "wait:1.2", "milo")]),
    # ------------------------------------------------------------ SOLUTION: Hazel's own idea: be very quiet and very still, and wait
    S("darkwood", CH("darkwood", stage=[HZ(760)]), "I know! When I run, they fly away. So I will be very quiet, and very still. And I will wait!", who="hazel", beat="solution", tag="Hazel's idea: quiet, still, wait",
      actors=[HZ(760)], hide=["milo"], props=[prop("bulb", A13.think_bulb, 900, 700, .4, True)],
      fx=[("face", 0.02, "hazel", "sad"), ("face", "w:know!", "hazel", "wow"), ("show", "w:know!", "bulb"), ("face", "w:quiet,", "hazel", "happy"), ("nod", "w:still.", "hazel"), ("nod", "w:wait!", "hazel")],
      words=[("w:quiet,", "VERY QUIET!", .74, .22, .7, "sun"), ("w:wait!", "WAIT!", .74, .4, .9, "pill")]),
    S("logglade", WIDE, "So Hazel sits in the tall grass. Milo sits with her. Shh! Nobody moves.", trans="iris", beat="solution", tag="they wait in the tall grass",
      cam2=(960, 570, 1800), actors=QUIET, props=[GRASS(640)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("face", "w:Shh!", "hazel", "sleepy")],
      words=[("w:tall", "TALL GRASS", .34, .14, .66, "pill"), ("w:Shh!", "SHH!", .66, .14, .9, "sun")]),
    S("logglade", (900, 700, 1400), "Can you be very still, and very quiet, like Hazel? Shh! Freeze!", q=True, beat="solution", tag="copy me: still and quiet", pause=3.0,
      cam2=(900, 710, 1640), actors=QUIET, props=[GRASS(640)],
      fx=[("face", 0.02, "hazel", "sleepy"), ("face", 0.02, "milo", "happy"), ("hop", "w:Freeze!", "milo")],
      words=[("w:Shh!", "SHH!", .3, .14, .9, "sun"), ("wait:0.4", "YOUR TURN!", .3, .3, .66, "pill")]),
    S("logglade", (960, 600, 1700), "One little light comes closer. Then another, and another! Closer, and closer...", beat="solution", tag="the lights come closer",
      cam2=(960, 610, 1600), actors=QUIET, props=[GRASS(640), SW(1500, 400, .36)],
      fx=[("face", 0.02, "hazel", "wow"), ("face", 0.02, "milo", "wow"), BLINK(0.1, 13), BLINK2(0.1, 13),
          ("to", "w:closer.", "#{p}sw_w", {"x": "-=500", "y": "+=220", "duration": 5.0, "ease": "sine.inOut"}, "the little lights come closer"), UPLOOK("w:Closer,", -10)],
      words=[("w:One", "ONE", .32, .14, .7, "sun"), ("w:another!:2", "MORE!", .5, .14, .7, "pill")]),
    S("logglade", (SPOT[0] - 40, SPOT[1] - 60, 900), "And one little light lands, right on Hazel's nose! Hello!", beat="solution", tag="a light lands on Hazel's nose",
      cam2=(SPOT[0] - 40, SPOT[1] - 50, 820), actors=QUIET, hide=["milo"], props=[GRASS(640), FF(SPOT[0] + 300, SPOT[1] - 260)],
      fx=[("face", 0.02, "hazel", "wow"), FLUTTER(0.1, 21), FFGLOW(0.3, 7), ("to", "w:lands,", "#{p}ff_w", {"x": "-=300", "y": "+=260", "duration": 1.2, "ease": "sine.out"}, "the firefly lands on Hazel's nose"),
          ("face", "w:Hello!", "hazel", "happy")],
      words=[("w:nose!", "ON HER NOSE!", .7, .16, .62, "sun"), ("w:Hello!", "HELLO!", .7, .32, .8, "pill")]),
    S("logglade", CH("logglade", w=700, stage=QUIET), "It is a little beetle! And its tail end is glowing! It is a firefly!", who="hazel", beat="solution", tag="Hazel: it is a firefly!",
      actors=QUIET, hide=["milo"], props=[GRASS(640), FF(*SPOT)],
      fx=[("face", 0.02, "hazel", "wow"), FFGLOW(0.2, 13), ("face", "w:glowing!", "hazel", "happy"), ("hop", "w:firefly!", "hazel")],
      words=[("w:beetle!", "A BEETLE!", .74, .2, .75, "pill"), ("w:firefly!", "A FIREFLY!", .74, .38, .75, "sun")]),
    S("paper_blue", (960, 540, 1560), "Fireflies are not flies. Fireflies are beetles!", beat="fact", tag="fact: fireflies are beetles",
      cam2=(960, 550, 1480), props=[prop("bf", A.firefly, 960, 600, 3.6)],
      fx=[FFGLOW(0.3, 9, "bf"), FLUTTER("w:beetles!", 13, "bf"), ("to", "w:beetles!", "#{p}bf", {"scale": 1.06, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3}, "the firefly grows a little")],
      words=[("w:flies.", "NOT A FLY", .3, .16, .6, "pill"), ("w:beetles!", "A BEETLE!", .7, .16, .7, "sun")]),
    S("paper_blue", (960, 580, 1560), "What is a firefly? A beetle, or a fly?", q=True, beat="fact", tag="question: beetle or fly", pause=3.2,
      cam2=(960, 590, 1500), props=[prop("bf", A.firefly, 960, 700, 3.0)], fx=[FFGLOW(0.3, 13, "bf"), ("signs", "w:beetle,", ["BEETLE", "FLY"], 0, "wait:1.8")]),
    S("paper_pink", (960, 520, 1560), "Fireflies make their very own light, at the end of their body!", beat="fact", tag="fact: their own light at the end of the body",
      cam2=(960, 530, 1480), props=[prop("lb", A.lightboard, 1060, 560, .9)],
      fx=[FFGLOW("w:light,", 9, "lb"), ("fromto", "w:end", "#{p}lb-ar", {"opacity": 0}, {"opacity": 1, "duration": .4}, "the arrow points at the glowing end"),
          ("to", "w:body!", "#{p}lb-ar", {"x": -14, "y": 10, "duration": .3, "yoyo": True, "repeat": 5}, "")],
      words=[("w:own", "THEIR OWN LIGHT!", .66, .14, .62, "sun"), ("w:end", "THE END!", .2, .36, .7, "pill")]),
    S("paper_pink", (960, 560, 1560), "Where does a firefly glow? At the end of its body, or on its head?", q=True, beat="fact", tag="question: end or head", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("lb", A.lightboard, 1060, 680, .75)], fx=[FFGLOW(0.3, 13, "lb"), ("signs", "w:end", ["END", "HEAD"], 0, "wait:1.8")]),
    S("logglade", MB("logglade", w=900, stage=[MI(1240, 900)]), "Hazel, you did it! You found out, by being quiet and still!", who="milo", beat="solution", tag="Milo: you did it",
      actors=[MI(1240, 900)], fx=[("face", 0.02, "milo", "wow"), ("hop", "w:did", "milo"), ("face", "w:found", "milo", "happy"), ("hop", "w:still!", "milo")],
      words=[("w:did", "YOU DID IT!", .74, .2, .8, "sun")]),
    S("logglade", (960, 600, 1600), "Look! The fireflies blink their lights, on, and off. Blink, blink!", beat="solution", tag="the fireflies blink on and off",
      cam2=(960, 610, 1500), actors=QUIET, props=[GRASS(640), SW(1060, 640, .4, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), *LIGHTS(0.1, 13), UPLOOK("w:Look!", -10), ("hop", "w:Blink,", "milo")],
      words=[("w:on,", "ON!", .3, .14, .8, "sun"), ("w:off.", "OFF!", .5, .14, .8, "pill")]),
    S("paper_blue", (960, 540, 1560), "Fireflies blink their lights, to talk to other fireflies. Blink, hello! Blink, hello!", beat="fact", tag="fact: they blink to talk",
      cam2=(960, 550, 1480), props=[prop("tb", A.talkboard, 960, 820, .9)],
      fx=[("to", "w:talk", ".{p}tb-gA", {"opacity": .15, "duration": .35, "yoyo": True, "repeat": 9}, "the left firefly blinks"),
          ("fromto", "w:talk", ".{p}tb-gB", {"opacity": .15}, {"opacity": 1, "duration": .35, "yoyo": True, "repeat": 9}, "the right firefly blinks back")],
      words=[("w:talk", "TO TALK!", .5, .14, .8, "sun"), ("w:hello!", "HELLO!", .26, .3, .6, "pill"), ("w:hello!:2", "HELLO!", .74, .3, .6, "pill")]),
    S("paper_blue", (960, 580, 1560), "Why do fireflies blink their lights? To talk, or to sleep?", q=True, beat="fact", tag="question: talk or sleep", pause=3.2,
      cam2=(960, 590, 1500), props=[prop("tb", A.talkboard, 960, 920, .75)],
      fx=[("to", 0.3, ".{p}tb-gA", {"opacity": .15, "duration": .35, "yoyo": True, "repeat": 13}, "the fireflies blink"), ("signs", "w:talk,", ["TALK", "SLEEP"], 0, "wait:1.8")]),
    # ------------------------------------------------------------ the song moment: Hazel SAYS the rhyme, then the tune on instruments
    S("logglade", (860, 700, 1300), RHYME, who="hazel", beat="solution", tag="the firefly rhyme", cam2=(870, 710, 1240),
      actors=QUIET, hide=["milo"], props=[GRASS(640), SW(1250, 800, .36, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), *LIGHTS(0.1, 15), ("nod", "w:Blink,", "hazel"), UPLOOK("w:glowing", -10), ("nod", "w:beetle,", "hazel"), ("hop", "w:light!:2", "hazel")],
      words=[("w:Blink,", "BLINK, BLINK!", .3, .14, .6, "sun"), ("w:beetle,", "A LITTLE BEETLE", .7, .14, .56, "pill"), ("w:light!:2", "ITS OWN LIGHT!", .5, .28, .6, "sun")]),
    S("logglade", (960, 580, 1800), who="", sing=SING_PLAY, beat="song", tag="song: blink, blink", cam2=(980, 600, 1640),
      actors=[HZ(640, 948), MI(1240, 760)], props=[GRASS(640), SW(820, 580, .42, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), *LIGHTS(0.1, 25), ("hop", TB(0), "hazel"), ("fly", TB(4), "milo", 1360, 780, 2.0),
          ("hop", TB(8), "hazel"), ("fly", TB(12), "milo", 1240, 760, 1.6),
          ("word", TB(0), "BLINK, BLINK!", {"x": 560, "y": 300, "size": 70, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "LITTLE LIGHT!", .7, .2, .6, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: the firefly flies off on its own; they watch the lights together
    S("logglade", (900, 640, 1500), "The little firefly flies away, up to its friends. Bye-bye, little firefly!", trans="iris", beat="ending", tag="the firefly flies to its friends",
      cam2=(910, 650, 1440), actors=QUIET, props=[GRASS(640), FF(*SPOT), SW(1300, 380, .34, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), FLUTTER(0.1, 25), FFGLOW(0.1, 9), BLINK(0.1, 11), BLINK2(0.1, 11),
          ("to", "w:flies", "#{p}ff_w", {"x": "+=520", "y": "-=380", "duration": 2.2, "ease": "sine.inOut"}, "the firefly flies up to its friends"), UPLOOK("w:up", -14), ("hop", "w:Bye-bye,", "milo")],
      words=[("w:friends.", "TO ITS FRIENDS", .3, .14, .6, "pill"), ("w:Bye-bye,", "BYE-BYE!", .3, .28, .8, "sun")]),
    S("logglade", WIDE, "Hazel and Milo watch the fireflies twinkle, all around. What a beautiful night!", beat="ending", tag="they watch the fireflies twinkle",
      cam2=(960, 560, 1800), actors=QUIET, props=[GRASS(640), SW(980, 600, .4, [(-700, -80), (-420, -260), (-160, -60), (120, -300), (380, -100), (640, -260), (820, -40)], b=True)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), *LIGHTS(0.1, 15), UPLOOK("w:watch", -12), ("hop", "w:beautiful", "milo")],
      words=[("w:twinkle,", "TWINKLE!", .5, .14, .8, "sun"), ("w:beautiful", "A BEAUTIFUL NIGHT", .5, .3, .6, "pill")]),
    S("logglade", MB("logglade", w=900, stage=[MI(1240, 900)]), "Hazel, you waited, quietly and patiently. That was your own idea!", who="milo", beat="ending", tag="Milo: your own idea",
      actors=[MI(1240, 900)], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:waited,", "milo"), ("hop", "w:idea!", "milo")],
      words=[("w:idea!", "YOUR IDEA!", .74, .2, .75, "sun")]),
    S("paper_blue", (960, 580, 1560), "Do you remember? Fireflies are not flies. They are... beetles, or birds?", q=True, beat="ending", tag="question: beetles or birds", pause=3.2,
      cam2=(960, 590, 1500), props=[prop("bf", A.firefly, 960, 700, 3.0)], fx=[FFGLOW(0.3, 13, "bf"), ("signs", "w:beetles,", ["BEETLES", "BIRDS"], 0, "wait:1.8")]),
    S("paper_pink", (960, 560, 1560), "And who makes the little light? The firefly, or the moon?", q=True, beat="ending", tag="question: firefly or moon", pause=3.2,
      cam2=(960, 570, 1500), props=[prop("lb", A.lightboard, 1060, 680, .75)], fx=[FFGLOW(0.3, 13, "lb"), ("signs", "w:firefly,", ["FIREFLY", "MOON"], 0, "wait:1.8")]),
    S("nightforest", (900, 600, 1700), RHYME, trans="iris", beat="ending", tag="the closing rhyme", cam2=(920, 610, 1780),
      actors=[HZ(520), MI(1640, 740)], props=[SW(940, 680, .4, PTS2, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), *LIGHTS(0.1, 15), ("hop", "w:Blink,", "milo"), ("nod", "w:glowing", "hazel"), ("fly", "w:beetle,", "milo", 1650, 660, 1.6), ("hop", "w:light!:2", "hazel")],
      words=[("w:Blink,", "BLINK, BLINK!", .3, .14, .56, "sun"), ("w:beetle,", "A LITTLE BEETLE", .7, .14, .52, "pill"), ("w:light!:2", "ITS OWN LIGHT!", .5, .26, .56, "sun")]),
    S("nightforest", (960, 620, 1600), who="", sing=SING_END, beat="song", tag="song: the end", cam2=(960, 630, 1720),
      actors=[HZ(560), MI(1520, 780)], props=[SW(860, 620, .4, PTS2, b=True)],
      fx=[("face", 0.02, "hazel", "happy"), ("face", 0.02, "milo", "happy"), *LIGHTS(0.1, 13), ("hop", 0.6, "hazel"), ("hop", 1.0, "milo"), ("hop", 2.4, "hazel")],
      words=[(TB(3), "HOORAY!", .3, .16, .9, "sun")]),
    S("dusk_wood", (900, 640, 1500), "What a magical night in the forest! See you on the next adventure, friends!", trans="iris", beat="ending", tag="goodbye: next adventure",
      cam2=(910, 650, 1440), actors=[HZ(620, 940), MI(1120, 760)], fx=[("face", 0.02, "hazel", "happy"), ("hop", "w:magical", "milo"), ("hop", "w:See", "hazel")],
      words=[("w:magical", "A MAGICAL NIGHT!", .3, .15, .6, "sun"), ("w:See", "SEE YOU SOON!", .3, .29, .56, "pill")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro; the camera pulls out
    S("dusk_wood", MB("dusk_wood", w=760), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", hide=["hazel"], cam2=MB("dusk_wood", w=1150),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .74, .2, .8, "sun")]),
    *intro_shots(),      # and again as the last shots: the video ends on the logo with the whole cast
]

# every question and copy-me shot ends on a real pull-out (IMPROVE Dec 2: question shots with only sign motion failed pace_check at 8.2-9.2 s)
for _s in SHOTS:
    if _s["q"] and _s["cam2"] and not isinstance(_s["cam"], str):
        _c, _c2 = _s["cam"], _s["cam2"]; _s["cam2"] = (_c2[0], _c2[1], max(_c2[2], round(_c[2] * 1.16)))

# thumbnail (thumb.py): the promise: one glowing firefly on Hazel's nose at night; 1 word, none of the title's words, no watermark
THUMBS = {
    "za_ep29": {"place": "logglade", "cam": (1120, 640, 1300),
                "actors": [("hedgehog", 900, 940, 1.35, False, "")],
                "props": [(A.firefly, 1330, 750, 1.3)],
                "words": [("GLOW!", 1450, 260, 190, "sun", -5)]},
}
