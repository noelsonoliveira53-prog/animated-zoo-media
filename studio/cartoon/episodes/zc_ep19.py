"""zc_ep19: "What Do Sea Turtles Eat?" - Ocean week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts", "VIRAL PACKAGING",
"MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on Tula in the seagrass meadow, munching,
with a question mark: "What do sea turtles eat? Tula is hungry!". Milo says his name after the hook; the main intro right after the hook and
again as the last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("Tula's three lunch secrets"), each cut
whole into one Short, each opening on its own question with answer signs and thinking time:
1. green sea turtles eat seagrass and algae; grown-up green sea turtles are plant eaters (the only sea turtle that is); Tula eats in a seagrass
   meadow; algae grow on rocks,
2. sea turtles have no teeth; Tula has a hard beak whose edge is a fine zigzag, like a saw; it tears the seagrass and scrapes algae off rocks,
3. different sea turtles eat different food: a leatherback eats mostly jellyfish; a hawksbill eats mostly sponges, with a narrow, pointy beak
   that reaches into the reef.
Quiz with the three secrets, recap, goodbye, the like-and-subscribe line, the intro.

FACTS, read at the source on Nov 29 2026, about 2:20-2:30 AM ET (pages read by the session's page reader, sentences quoted verbatim):
 [STC] Sea Turtle Conservancy, Green Turtle (conserveturtles.org/species/green/, read whole):
   "once green turtles reach 8 to 10 inches in length they mostly eat sea grass and algae"
   "making them the only sea turtle that is strictly herbivorous as an adult."   "Their jaws have evolved finely serrated beaks which aids them
   in tearing vegetation."   "Seagrass beds are important feeding and breeding habitats for many marine species, including sea turtles."
 [NOAA] NOAA Fisheries, Green Turtle, verbatim for its first ~40k characters only: "They are unique among sea turtles in that they are herbivores,
   eating mostly seaweed, seagrasses, and algae."   (the rest of the page came back as a summary: nothing is used from that part)
 [ORP] Olive Ridley Project, What do sea turtles eat? (read whole): "Green turtles are vegetarian and prefer sea grasses, sea weeds and algae as
   adults"   "Common for them all is that they all lack teeth!"   "Leatherbacks feed mostly on jellyfish."
   "Hawksbills have a bird-like beak that is used to cut through soft coral, anemones and sea sponges."
 [SEE] SEE Turtles, What do sea turtles eat? (read whole): "Greens have a finely serrated (sawlike) beak that allows them to scrape algae off rocks
   and tear grasses and seaweeds."   "What a sea turtle eats depends upon the species."   "Often referred to as spongivores because of their
   specialized diet which consists almost exclusively of sponges."   (hawksbill) "The hawksbill has a sharp, narrow" ... "that allows them to reach
   within crevices on the reef."   (leatherback) "where they feed exclusively on jellyfish and other soft-bodied invertebrates"
 [PBS] PBS Nature, Sea Turtle Fact Sheet (read whole): "Of the different species, the green turtle is the only herbivore."   "They use their serrated
   jaw to eat seagrass and algae."   "leatherback sea turtles feed almost exclusively on jellyfish"   "The hawksbills are named for their narrow,
   pointed beak."   "70-95% of a hawksbill sea turtle's diet is sponges"
 Said as: green sea turtles eat seagrass and algae [STC, NOAA, ORP, SEE, PBS]; grown-up green sea turtles are plant eaters, the only sea turtle that
 is [STC, PBS, NOAA] ("plant eater" is said for herbivore, ages 2-6); Tula eats in a seagrass meadow [STC "Seagrass beds are important feeding ...
 habitats"]; algae grow on rocks [SEE "scrape algae off rocks"]; sea turtles have no teeth [ORP]; a beak with a zigzag edge like a saw [SEE, STC, PBS];
 it tears seagrass and scrapes algae off rocks [SEE, STC]; different sea turtles eat different food [SEE]; a leatherback eats mostly jellyfish [ORP,
 SEE, PBS]; a hawksbill eats mostly sponges [SEE, PBS]; its beak is narrow and pointy, like a bird's [PBS, ORP, SEE]; it reaches into the reef [SEE].
 Read but NOT said: young green turtles eat worms, crabs, jellyfish and more [STC]; loggerheads crush crabs and clams (the sources disagree on
 omnivore or carnivore); sizes; the percent numbers.
 Kid safety: copy-me moves are swaying like seagrass, munching, tracing a zigzag in the air, pressing the lips together like a beak, wobbling like a
 jellyfish, a pointy-fingers beak. Nobody is hurt, lost, crying or trapped; no animal is shown being eaten: the jellyfish and the sponges are
 pictures next to the turtles and on plates, the jellyfish smiles and floats away.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep12 as A12     # Tula's PT/BOX, the sea places, seagrass
import art_za_ep13            # the "kelp" place
import art_zc_ep16 as A16     # the "surface" place, bubbles
import art_zc_ep19 as A
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep19", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "What Do Sea Turtles Eat?", "thumb_text": "GREEN LUNCH!", "series": "Animal Facts with Milo",
      "description": ("What do sea turtles eat? Find Tula the green sea turtle's three lunch secrets with Milo the bluebird! A gentle animal lesson for "
                      "ages 2-6 with questions to answer, things to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that green sea turtles eat seagrass and algae and are plant eaters when they grow up; that sea turtles have no teeth, "
                      "but a hard beak with a zigzag edge, like a saw, that tears seagrass and scrapes algae off rocks; and that different sea turtles eat "
                      "different food: leatherbacks eat mostly jellyfish, and hawksbills eat mostly sponges with their narrow, pointy beaks.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSea Turtle Conservancy (green turtle); NOAA Fisheries (green turtle); Olive Ridley Project (what do sea "
                      "turtles eat); SEE Turtles (sea turtle diet); PBS Nature (sea turtle fact sheet)."),
      "tags": ["what do sea turtles eat", "sea turtle facts for kids", "green sea turtle", "sea turtle", "seagrass", "leatherback turtle", "hawksbill turtle",
               "ocean animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

WL = A16.WL
STAGES = {
    "meadow": [("tur", "turtle", 860, 740, 1.0), ("milo", "milo", 300, 520, .72, False, True)],
    "kelp": [("tur", "turtle", 900, 780, 1.0), ("milo", "milo", 300, 520, .72, False, True)],
    "ocean": [("lb", "leatherback", 820, 780, 1.05), ("milo", "milo", 300, 520, .72, False, True)],
    "reef": [("hb", "hawksbill", 820, 720, 1.0), ("milo", "milo", 300, 520, .72, False, True)],
    "surface": [("tur", "turtle", 900, WL + 110, 1.0), ("milo", "milo", 300, 280, .72, False, True)],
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
def PADDLE(at, n=4, who="tur"):     # a turtle swims: both flippers stroke
    return [("to", at, f"#{{p}}{who}-ff", {"rotation": -26, "svgOrigin": "100 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the turtle paddles"),
            ("to", at, f"#{{p}}{who}-bf", {"rotation": 18, "svgOrigin": "-140 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def MUNCH(at, n=3, who="tur"): return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .12, "yoyo": True, "repeat": 2 * n - 1}, "the turtle munches")
def NIBBLE(at, k=0): return ("to", at, f"#{{p}}sg-b{k}", {"scaleY": .78, "transformOrigin": "50% 100%", "duration": .3}, "a blade of seagrass gets shorter")
def WOBBLE(at, n=3, name="jl"): return ("to", at, f"#{{p}}{name}-t", {"scaleY": 1.15, "scaleX": .9, "transformOrigin": "50% 0%", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the jellyfish wobbles")
def SCRAPE(at, k, name="ar"): return ("to", at, f"#{{p}}{name}-a{k}", {"opacity": 0, "scale": .5, "transformOrigin": "50% 50%", "duration": .3}, "a patch of algae is scraped off")


# ------------------------------------------------------------------ props and cameras
GRASS = lambda: prop("sg", A12.seagrass_front, 1500, 880, 1.0, p=(1580, 880, 1.0))
MB = C("meadow", "tur", "all", 1400, 160, -40); MBP = WV("meadow", ["tur"], floor=.72, top=.46, pad=.3)
MH = C("meadow", "tur", "head", 820, 20, 30); MHP = V("meadow", "tur", "head", 1300, -60, 60)
KB = C("kelp", "tur", "all", 1300, 80, -60); KBP = WV("kelp", ["tur"], floor=.7, top=.46, pad=.3)
KH = C("kelp", "tur", "head", 800, -40, 10); KHP = V("kelp", "tur", "head", 1400, -160, 40)
LBB = C("ocean", "lb", "all", 1500, 200, -80); LBP = WV("ocean", ["lb"], floor=.7, top=.42, pad=.3)
HBB = C("reef", "hb", "all", 1450, 200, -60); HBP = WV("reef", ["hb"], floor=.7, top=.44, pad=.3)
HBH = C("reef", "hb", "head", 800, 40, 20); HBHP = V("reef", "hb", "head", 1300, -40, 60)
SU = (980, 520, 1500); SUP = (980, 560, 1700)
JELLY = lambda x=1500, y=430, s=.9: prop("jl", A.jelly, x, y, s, p=(1180, 330, .6))
SPONGE = lambda: prop("sp", A.sponge, 1460, 900, 1.0, p=(1150, 900, .7))
ROCK = lambda: prop("ar", A.algae_rock, 960, 900, 1.2, p=(960, 900, 1.0))
BEAK = lambda: prop("bk", A.beak_close, 900, 560, 1.0, p=(860, 640, .8))
LUNCH = lambda: prop("lu", A.lunch_board, 960, 860, 1.0, p=(960, 860, .8))
PLATES = lambda: prop("pl", A.plates, 960, 640, 1.0, p=(960, 700, .55))

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Tula munching in the meadow)
    S("meadow", MB, "What do sea turtles eat? Tula is hungry!", q=True, tag="hook: what do they eat?", hide=["milo"], pcam=MBP, cam2=W(MB, 1.05),
      props=[GRASS()], fx=PADDLE(0, 4) + [("lookat", "w:eat?", "tur", 10)], words=[("e:eat?", "?", .84, .2, 2.0, "sun", (.75, .32), 1.3), ("w:hungry!", "LUNCH?", .3, .2, 1.1, "sun", (.4, .3), .9)]),
    S("meadow", MH, "Munch, munch! Something green. What can it be?", q=True, tag="hook: munch", hide=["milo"], pcam=MHP, cam2=W(MH, 1.06),
      props=[GRASS()], fx=[MUNCH("w:Munch,", 4), NIBBLE("w:munch!", 0)], words=[("e:be?", "?", .88, .2, 2.0, "sun", (.5, .34), 1.3)]),
    S("surface", say="I'm Milo the bluebird. Let's find Tula's lunch secrets!", q=True, tag="hook: Milo", hide=["tur"], fx=[("hop", "w:secrets!", "milo")],
      words=[("w:secrets!", "SECRETS!", .8, .45, 1.0, "sun", (.5, .33), .9)], **dict(cam=C("surface", "milo", "body", 900), pcam=V("surface", "milo", "body", 1100, 0, -90))),
    *intro_shots(),
    S("meadow", W(MB, 1.1), "Tula has three lunch secrets. Let's find them, one by one!", q=True, tag="three secrets", trans="iris", hide=["milo"], pcam=W(MBP, 1.1), cam2=W(MB, 1.18),
      props=[GRASS()], fx=PADDLE(0, 4) + [("nod", "w:three", "tur")],
      words=[("w:three", "1", .25, .2, 1.1, "sun", (.3, .3), 1.0), ("w:secrets.", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:one:1", "3", .75, .2, 1.1, "sun", (.7, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 1: seagrass and algae
    S("meadow", MB, "Lunch secret number one! What does a green sea turtle eat?", part=1, q=True, tag="secret 1", hide=["milo"], pcam=MBP, pcam2=W(MBP, .92), cam2=W(MB, 1.05),
      props=[GRASS()], fx=PADDLE(0, 3) + [("lookat", "w:eat?", "tur", 10)], words=[("w:one!", "1", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:eat?", "?", .84, .2, 2.0, "sun", (.75, .32), 1.3)]),
    S("meadow", W(MB, .92), "Is it fish? Or seagrass?", part=1, q=True, tag="question 1a", pause=3.2, hide=["milo"], pcam=W(MBP, 1.1), pcam2=W(MBP, 1.0), cam2=W(MB, .86),
      props=[GRASS()], fx=PADDLE("w:fish?", 2) + [("signs", "w:fish?", ["FISH", "SEAGRASS"], 1, "wait:2.0")]),
    S("meadow", MH, "Seagrass! Green sea turtles eat seagrass. Munch, munch!", part=1, tag="seagrass!", hide=["milo"], pcam=MHP, cam2=W(MH, .94),
      props=[GRASS()], fx=[MUNCH("w:Munch,", 4), NIBBLE("w:Munch,", 0), NIBBLE("w:munch!", 2)], words=[("w:Seagrass!", "SEAGRASS!", .22, .22, 1.0, "sun", (.5, .3), .85)]),
    S("paper", (960, 640, 1700), "Tula eats seagrass, and algae. Algae grow on rocks in the sea.", part=1, tag="board: seagrass and algae", pcam=(960, 720, 1400), cam2=(960, 660, 1600),
      props=[LUNCH()], fx=[PULSE("w:seagrass,", "#{p}lu-sg", 1.06, 2, "50% 100%"), PULSE("w:algae.", "#{p}lu-al", 1.06, 2, "50% 100%")],
      words=[("w:seagrass,", "SEAGRASS!", .28, .2, .9, "sun", (.3, .33), .6), ("w:algae.", "ALGAE!", .72, .2, .9, "sun", (.7, .43), .6)]),
    S("paper_pink", (960, 700, 1300), "Look! Green algae, on a rock. Let's count the algae. One, two, three!", part=1, q=True, tag="board: count algae", pcam=(1000, 720, 1500), cam2=(960, 700, 1240),
      props=[ROCK()], fx=[PULSE("w:One,", "#{p}ar-a0", 1.15), PULSE("w:two,", "#{p}ar-a2", 1.15), PULSE("w:three!", "#{p}ar-a3", 1.15)],
      words=[("w:One,", "1", .25, .18, 1.1, "sun", (.3, .3), 1.0), ("w:two,", "2", .5, .18, 1.1, "sun", (.5, .3), 1.0), ("w:three!", "3", .75, .18, 1.1, "sun", (.7, .3), 1.0)]),
    S("paper_blue", (960, 660, 1500), "Let's count the seagrass. One, two, three!", part=1, q=True, tag="board: count seagrass", pcam=(960, 720, 1500), cam2=(960, 660, 1440),
      props=[LUNCH()], fx=[PULSE("w:One,", "#{p}lu-g-b0", 1.08, 1, "50% 100%"), PULSE("w:two,", "#{p}lu-g-b2", 1.08, 1, "50% 100%"), PULSE("w:three!", "#{p}lu-g-b4", 1.08, 1, "50% 100%")],
      words=[("w:One,", "1", .25, .2, 1.1, "sun", (.3, .3), 1.0), ("w:two,", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:three!", "3", .75, .2, 1.1, "sun", (.7, .3), 1.0)]),
    S("meadow", WIDE, "Tula eats in a seagrass meadow. It is like a big green field, under the sea!", part=1, tag="the meadow", hide=["milo"], pcam=(1100, 600, 2200), cam2=(960, 560, 1800),
      props=[GRASS()], fx=PADDLE(0, 6) + [("nod", "w:field,", "tur")], words=[("w:field,", "BIG FIELD!", .5, .14, 1.0, "sun", (.5, .28), .85)]),
    S("zoo", say="Can you sway like seagrass? Sway, sway!", part=1, q=True, tag="sway like seagrass", pause=3.2, fx=[("hop", "w:Sway,", "milo"), ("hop", "w:sway!", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sway,", "SWAY!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("meadow", W(MB, .92), "Hmm. Is Tula a plant eater? Or a fish eater?", part=1, q=True, tag="question 1c", pause=3.2, hide=["milo"], pcam=W(MBP, 1.12), pcam2=W(MBP, 1.02), cam2=W(MB, .86),
      props=[GRASS()], fx=PADDLE("w:Hmm.", 2) + [("signs", "w:plant", ["PLANTS", "FISH"], 0, "wait:2.0")]),
    S("meadow", MH, "Grown-up green sea turtles are plant eaters. No fish for Tula!", part=1, tag="plant eaters", hide=["milo"], pcam=MHP, cam2=W(MH, 1.06),
      props=[GRASS()], fx=[("nod", "w:plant", "tur"), ("nod", "w:fish", "tur")], words=[("w:plant", "PLANTS!", .22, .22, 1.1, "sun", (.5, .3), .9)]),
    S("meadow", W(MB, .95), "They are the only sea turtles that eat just plants!", part=1, tag="the only one", hide=["milo"], pcam=W(MBP, 1.06), cam2=W(MB, 1.02),
      props=[GRASS()], fx=PADDLE(0, 3) + [("nod", "w:only", "tur")], words=[("w:only", "ONLY ONE!", .3, .2, 1.0, "sun", (.5, .3), .85)]),
    S("zoo", say="Pretend to munch like Tula. Munch, munch, munch!", part=1, q=True, tag="munch like Tula", pause=3.0, fx=[("hop", "w:Munch,:1", "milo"), ("hop", "w:munch!", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Munch,:1", "MUNCH!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("zoo_eve", say="Point to something green, green like seagrass!", part=1, q=True, tag="point to green", pause=2.6, fx=[("hop", "w:green,:1", "milo"), ("hop", "w:seagrass!", "milo")],
      words=[("w:green,:1", "GREEN!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("meadow", MH, "Say it with me. Tula eats seagrass!", part=1, q=True, tag="say it: seagrass", hide=["milo"], pcam=W(MHP, .9), cam2=W(MH, 1.06),
      props=[GRASS()], fx=[MUNCH("w:seagrass!", 2)], words=[("w:Say", "SAY IT!", .22, .22, 1.1, "sun", (.5, .3), .9)]),
    S("kelp", KB, "Quick check! Does Tula eat seagrass and algae? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, hide=["milo"], pcam=KBP, pcam2=W(KBP, .92), cam2=W(KB, .9),
      fx=PADDLE("w:Tula", 3) + [("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("kelp", KH, "Yes! Great job, friends!", part=1, tag="great job 1", hide=["milo"], pcam=KHP, cam2=W(KH), fx=[("nod", "w:Great", "tur")],
      words=[("w:Great", "GREAT!", .2, .26, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: no teeth, a zigzag beak
    S("kelp", KH, "Lunch secret number two! Does a sea turtle have teeth?", part=2, q=True, tag="secret 2", trans="iris", hide=["milo"], pcam=KHP, pcam2=W(KHP, .92), cam2=W(KH, 1.05),
      fx=[("lookat", "w:teeth?", "tur", -6)], words=[("w:two!", "2", .62, .14, 1.4, "sun", (.3, .3), 1.2), ("e:teeth?", "?", .88, .24, 2.0, "sun", (.75, .36), 1.1)]),
    S("kelp", W(KB, .95), "Lots of teeth? Or no teeth at all?", part=2, q=True, tag="question 2a", pause=3.2, hide=["milo"], pcam=W(KBP, 1.08), pcam2=W(KBP, 1.0), cam2=W(KB, .88),
      fx=PADDLE("w:Lots", 2) + [("signs", "w:Lots", ["LOTS", "NONE"], 1, "wait:2.0")]),
    S("zoo", say="Can you show me your teeth? Big smile!", part=2, q=True, tag="show your teeth", pause=2.4, fx=[("hop", "w:teeth?", "milo"), ("hop", "w:smile!", "milo")],
      words=[("w:smile!", "BIG SMILE!", .82, .3, .95, "sun", (.5, .33), .8)], **MILO("zoo", 1300)),
    S("paper", (960, 580, 1700), "No teeth at all! Sea turtles have no teeth. Tula has a hard beak.", part=2, tag="board: no teeth, a beak", pcam=(960, 660, 1900), cam2=(960, 600, 1600),
      props=[BEAK()], fx=[PULSE("w:beak.", "#{p}bk", 1.04, 2)], words=[("w:beak.", "BEAK!", .78, .2, 1.1, "sun", (.72, .28), .9)]),
    S("paper_blue", (1080, 600, 1250), "Look at the edge of her beak. It is zigzag, like a saw!", part=2, tag="board: zigzag edge", pcam=(1040, 660, 1500), cam2=(1100, 600, 1150),
      props=[BEAK()], fx=[PULSE("w:edge", "#{p}bk-zig", 1.08, 2), PULSE("w:zigzag,", "#{p}bk-zig", 1.08, 2)], words=[("w:zigzag,", "ZIGZAG!", .84, .62, .85, "sun", (.5, .28), .85)]),
    S("zoo", say="Draw a zigzag in the air with your finger. Zig, zag, zig, zag!", part=2, q=True, tag="draw a zigzag", pause=2.4, fx=[("hop", "w:Zig,", "milo"), ("hop", "w:zag!", "milo")],
      words=[("w:Zig,", "ZIG ZAG!", .82, .3, .95, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("paper", (1100, 620, 1150), "Let's count the bumps on her beak. One, two, three!", part=2, q=True, tag="board: count bumps", pcam=(1060, 680, 1400), cam2=(1100, 620, 1100),
      props=[BEAK()], fx=[PULSE("w:One,", "#{p}bk-zig", 1.06), PULSE("w:two,", "#{p}bk-zig", 1.06), PULSE("w:three!", "#{p}bk-zig", 1.06)],
      words=[("w:One,", "1", .52, .7, .9, "sun", (.45, .62), 1.0), ("w:two,", "2", .64, .7, .9, "sun", (.6, .62), 1.0), ("w:three!", "3", .76, .7, .9, "sun", (.75, .62), 1.0)]),
    S("paper", (1000, 640, 1700), "Her zigzag beak rips up the seagrass. Rip, rip!", part=2, tag="board: tears seagrass", pcam=(980, 700, 1900), cam2=(1000, 660, 1560),
      props=[BEAK()], fx=[SHOW("w:rips", "#{p}bk-blade", "a blade of seagrass in her beak"), PULSE("w:rip!", "#{p}bk-blade", 1.08, 2, "50% 0%")],
      words=[("w:Rip,", "RIP!", .78, .2, 1.3, "sun", (.72, .28), 1.0)]),
    S("meadow", W(MB, .92), "Hmm. What does her zigzag beak rip up? Seagrass, or rocks?", part=2, q=True, tag="question 2c", pause=3.2, hide=["milo"], pcam=W(MBP, 1.12), pcam2=W(MBP, 1.02), cam2=W(MB, .86),
      props=[GRASS()], fx=PADDLE("w:Hmm.", 2) + [("signs", "w:Seagrass,", ["SEAGRASS", "ROCKS"], 0, "wait:2.0")]),
    S("meadow", MH, "Seagrass! Rip, rip, munch!", part=2, tag="seagrass rip", hide=["milo"], pcam=W(MHP, .9), cam2=W(MH, .94),
      props=[GRASS()], fx=[MUNCH("w:Rip,", 3), NIBBLE("w:Rip,", 2), NIBBLE("w:munch!", 5)], words=[("w:Rip,", "RIP!", .22, .22, 1.3, "sun", (.5, .3), 1.0)]),
    S("paper_pink", (960, 640, 1500), "And it scrapes algae off the rocks. Scrape, scrape!", part=2, tag="board: scrapes algae", pcam=(960, 700, 1600), cam2=(960, 660, 1400),
      props=[ROCK()], fx=[SHOW("w:Scrape,", "#{p}ar-scr", "scrape lines"), SCRAPE("w:Scrape,", 1), SCRAPE("w:scrape!", 2), SCRAPE("w:scrape!", 4)],
      words=[("w:Scrape,", "SCRAPE!", .5, .14, 1.0, "sun", (.5, .28), .85)]),
    S("zoo", say="Can you make a beak? Press your lips together, and munch!", part=2, q=True, tag="make a beak", pause=2.4, fx=[("hop", "w:beak?", "milo"), ("hop", "w:munch!", "milo")],
      words=[("w:beak?", "BEAK!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("meadow", MH, "Munch, munch! Tula does not need teeth. Her beak does the job!", part=2, tag="beak does the job", hide=["milo"], pcam=MHP, cam2=W(MH, 1.06),
      props=[GRASS()], fx=[MUNCH("w:Munch,", 4), NIBBLE("w:Munch,", 4), ("nod", "w:job!", "tur")], words=[("w:job!", "GOOD JOB!", .22, .22, 1.0, "sun", (.5, .3), .85)]),
    S("zoo_eve", say="Draw the zigzag again, and say: rip, rip!", part=2, q=True, tag="zigzag again", pause=2.4, fx=[("hop", "w:zigzag", "milo"), ("hop", "w:rip!", "milo")],
      words=[("w:rip,", "RIP!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("paper_blue", (1000, 600, 1500), "Say it with me. A sea turtle has a beak, not teeth!", part=2, q=True, tag="say it: a beak", pcam=(980, 660, 1700), cam2=(1000, 600, 1400),
      props=[BEAK()], fx=[PULSE("w:beak,", "#{p}bk", 1.04, 1)], words=[("w:Say", "SAY IT!", .78, .2, 1.0, "sun", (.72, .28), .9)]),
    S("paper", (1080, 600, 1300), "Quick check! Does Tula's beak have a zigzag edge? Yes, or no?", part=2, q=True, tag="question 2b", pause=3.2, pcam=(1040, 660, 1600), pcam2=(1040, 660, 1450), cam2=(1080, 600, 1200),
      props=[BEAK()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("meadow", MH, "Yes! Super!", part=2, tag="super", hide=["milo"], pcam=MHP, cam2=W(MH), props=[GRASS()], fx=[("nod", "w:Super!", "tur")],
      words=[("w:Super!", "SUPER!", .22, .22, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 3: other sea turtles, other lunches
    S("kelp", KB, "Lunch secret number three! Do all sea turtles eat seagrass?", part=3, q=True, tag="secret 3", trans="iris", hide=["milo"], pcam=KBP, pcam2=W(KBP, .92), cam2=W(KB, 1.05),
      fx=PADDLE(0, 3) + [("lookat", "w:all", "tur", 6)], words=[("w:three!", "3", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:seagrass?", "?", .84, .2, 2.0, "sun", (.75, .32), 1.3)]),
    S("kelp", W(KB, .92), "Yes, all of them? Or no?", part=3, q=True, tag="question 3a", pause=3.2, hide=["milo"], pcam=W(KBP, 1.1), pcam2=W(KBP, 1.0), cam2=W(KB, .86),
      fx=PADDLE("w:Yes,", 2) + [("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("kelp", KH, "No! Different sea turtles eat different food.", part=3, tag="different food", hide=["milo"], pcam=KHP, cam2=W(KH, .94),
      fx=[("nod", "w:Different", "tur")], words=[("w:No!", "NO!", .2, .26, 1.4, "sun", (.5, .3), 1.1)]),
    S("ocean", W(LBB, .92), "Meet a leatherback sea turtle. What does it eat? Jellyfish, or seagrass?", part=3, q=True, tag="question 3c", pause=3.2, hide=["milo"], pcam=W(LBP, 1.1), pcam2=W(LBP, 1.0), cam2=W(LBB, .86),
      props=[JELLY()], fx=PADDLE(0, 4, "lb") + [("signs", "w:Jellyfish,", ["JELLYFISH", "SEAGRASS"], 0, "wait:2.0")]),
    S("ocean", LBB, "Jellyfish! A leatherback eats mostly jellyfish!", part=3, tag="leatherback: jellyfish", hide=["milo"], pcam=LBP, cam2=W(LBB, 1.05),
      props=[JELLY()], fx=PADDLE(0, 6, "lb") + [("lookat", "w:jellyfish!", "lb", -8), WOBBLE("w:jellyfish!", 3)],
      words=[("w:jellyfish!", "JELLYFISH!", .3, .16, .95, "sun", (.5, .36), .8)]),
    S("ocean", (1400, 480, 1000), "A jellyfish is soft and wobbly. Wobble, wobble!", part=3, tag="soft and wobbly", hide=["milo", "lb"], pcam=(1200, 420, 1100), cam2=(1400, 480, 1080),
      props=[JELLY()], fx=[WOBBLE("w:soft", 2), WOBBLE("w:Wobble,", 3), ("to", "w:Wobble,", "#{p}jl_w", {"y": "-=40", "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, "the jellyfish bobs")],
      words=[("w:Wobble,", "WOBBLE!", .2, .2, 1.0, "sun", (.5, .66), .85)]),
    S("zoo", say="Wobble like a jellyfish! Wobble, wobble!", part=3, q=True, tag="wobble like a jelly", pause=2.4, fx=[("hop", "w:Wobble:1", "milo"), ("hop", "w:wobble!", "milo")],
      words=[("w:jellyfish!", "WOBBLE!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("zoo_eve", say="Swim like a big leatherback! Paddle, paddle!", part=3, q=True, tag="swim like a leatherback", pause=2.4, fx=[("hop", "w:Paddle,", "milo"), ("hop", "w:paddle!", "milo")],
      words=[("w:Paddle,", "PADDLE!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 1300)),
    S("reef", HBB, "And this is a hawksbill sea turtle. It eats mostly sponges!", part=3, tag="hawksbill", hide=["milo"], pcam=HBP, cam2=W(HBB, 1.05),
      props=[SPONGE()], fx=PADDLE(0, 5, "hb") + [("lookat", "w:sponges!", "hb", 10), PULSE("w:sponges!", "#{p}sp", 1.05, 2, "50% 100%")],
      words=[("w:sponges!", "SPONGES!", .3, .16, 1.0, "sun", (.5, .36), .85)]),
    S("reef", (1460, 760, 1000), "Can you see the sponges? Let's count them. One, two, three!", part=3, q=True, tag="count sponges", hide=["milo", "hb"], pcam=(1160, 700, 1300), cam2=(1460, 760, 940),
      props=[SPONGE()], fx=[PULSE("w:sponges?", "#{p}sp", 1.04, 1, "50% 100%"), PULSE("w:One,", "#{p}sp", 1.04, 1, "50% 100%"), PULSE("w:two,", "#{p}sp", 1.04, 1, "50% 100%"), PULSE("w:three!", "#{p}sp", 1.04, 1, "50% 100%")],
      words=[("w:One,", "1", .3, .16, 1.1, "sun", (.3, .4), 1.0), ("w:two,", "2", .5, .16, 1.1, "sun", (.5, .4), 1.0), ("w:three!", "3", .7, .16, 1.1, "sun", (.7, .4), 1.0)]),
    S("reef", HBH, "It has a narrow, pointy beak, like a bird.", part=3, tag="pointy beak", hide=["milo"], pcam=HBHP, cam2=W(HBH, 1.06),
      fx=[PULSE("w:pointy", "#{p}hb-beak", 1.2, 2, "0% 50%")], words=[("w:pointy", "POINTY!", .22, .22, 1.1, "sun", (.5, .3), .9)]),
    S("reef", W(HBB, .95), "Its pointy beak reaches into the reef.", part=3, tag="reaches into the reef", hide=["milo"], pcam=W(HBP, 1.06), cam2=W(HBB, 1.02),
      props=[SPONGE()], fx=PADDLE(0, 3, "hb") + [("walk", "w:reaches", "hb", 120, 1.4)], words=[("w:reef.", "REACH!", .3, .16, 1.1, "sun", (.5, .36), .9)]),
    S("zoo_eve", say="Make a pointy beak with your fingers. Peck, peck!", part=3, q=True, tag="pointy beak fingers", pause=2.4, fx=[("hop", "w:Peck,", "milo"), ("hop", "w:peck!", "milo")],
      words=[("w:Peck,", "PECK!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("paper_blue", (960, 600, 1800), "Seagrass for Tula. Jellyfish for the leatherback. Sponges for the hawksbill!", part=3, tag="board: three lunches", pcam=(960, 680, 2000), cam2=(960, 610, 1650),
      props=[PLATES()], fx=[PULSE("w:Seagrass", "#{p}pl-p0", 1.06, 1, "50% 100%"), PULSE("w:Jellyfish", "#{p}pl-p1", 1.06, 1, "50% 100%"), PULSE("w:Sponges", "#{p}pl-p2", 1.06, 1, "50% 100%")],
      words=[("w:Seagrass", "1", .23, .2, 1.1, "sun", (.25, .32), 1.0), ("w:Jellyfish", "2", .5, .2, 1.1, "sun", (.5, .32), 1.0), ("w:Sponges", "3", .77, .2, 1.1, "sun", (.75, .32), 1.0)]),
    S("kelp", KH, "Say it with me. Different turtles eat different food!", part=3, q=True, tag="say it: different food", hide=["milo"], pcam=W(KHP, .9), cam2=W(KH, 1.06),
      fx=[("nod", "w:food!", "tur")], words=[("w:Say", "SAY IT!", .2, .26, 1.1, "sun", (.5, .3), .9)]),
    S("reef", W(HBB, .92), "Quick check! Does a hawksbill eat seagrass, or sponges?", part=3, q=True, tag="question 3b", pause=3.2, hide=["milo"], pcam=W(HBP, 1.1), pcam2=W(HBP, 1.0), cam2=W(HBB, .86),
      props=[SPONGE()], fx=PADDLE("w:hawksbill", 2, "hb") + [("signs", "w:seagrass,", ["SEAGRASS", "SPONGES"], 1, "wait:2.0")]),
    S("reef", HBH, "Sponges! You remembered!", part=3, tag="you remembered", hide=["milo"], pcam=HBHP, cam2=W(HBH), fx=[("nod", "w:remembered!", "hb")],
      words=[("w:Sponges!", "SPONGES!", .22, .22, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Three lunch secrets! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("meadow", W(MB, .92), "What does Tula eat? Seagrass, or fish?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["milo"], pcam=W(MBP, 1.1), cam2=W(MB, .86),
      props=[GRASS()], fx=PADDLE("w:Tula", 2) + [("signs", "w:Seagrass,", ["SEAGRASS", "FISH"], 0, "wait:2.0")]),
    S("meadow", MH, "Seagrass! Munch, munch!", part=4, tag="quiz 1: seagrass", hide=["milo"], pcam=MHP, cam2=W(MH), props=[GRASS()], fx=[MUNCH("w:Munch,", 3)],
      words=[("w:Seagrass!", "SEAGRASS!", .22, .22, 1.0, "sun", (.5, .3), .85)]),
    S("kelp", W(KB, .95), "Does a sea turtle have teeth? Yes, or no?", part=4, q=True, tag="quiz 2", pause=3.2, hide=["milo"], pcam=W(KBP, 1.06), cam2=W(KB, .88),
      fx=PADDLE("w:teeth?", 2) + [("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper", (1080, 600, 1300), "No! A zigzag beak.", part=4, tag="quiz 2: a beak", pcam=(1040, 660, 1600), cam2=(1080, 600, 1240), props=[BEAK()],
      fx=[PULSE("w:zigzag", "#{p}bk-zig", 1.08, 2)], words=[("w:No!", "NO!", .3, .2, 1.4, "sun", (.5, .28), 1.1)]),
    S("ocean", LBB, "Who eats jellyfish? Tula, or the leatherback?", part=4, q=True, tag="quiz 3", pause=3.2, hide=["milo"], pcam=LBP, cam2=W(LBB, .9),
      props=[JELLY()], fx=PADDLE("w:Who", 3, "lb") + [WOBBLE("w:jellyfish?", 2), ("signs", "w:Tula,", ["TULA", "LEATHERBACK"], 1, "wait:2.0")]),
    S("ocean", W(LBB, .9), "The leatherback!", part=4, tag="quiz 3: leatherback", hide=["milo"], pcam=W(LBP, .92), cam2=W(LBB, .95), props=[JELLY()],
      fx=[("nod", "w:leatherback!", "lb"), WOBBLE(0.2, 2)], words=[("w:leatherback!", "YES!", .3, .16, 1.3, "sun", (.5, .36), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper_blue", (960, 600, 1800), "Seagrass and algae, a zigzag beak, and different food for different turtles. You found all three secrets!", part=4, trans="iris", tag="recap",
      pcam=(960, 680, 2000), cam2=(960, 610, 1900), props=[PLATES()],
      fx=[PULSE("w:Seagrass", "#{p}pl-p0", 1.06, 1, "50% 100%"), PULSE("w:different:1", "#{p}pl-p1", 1.06, 1, "50% 100%"), PULSE("w:turtles.", "#{p}pl-p2", 1.06, 1, "50% 100%")],
      words=[("w:Seagrass", "1", .23, .2, 1.1, "sun", (.25, .32), 1.0), ("w:zigzag", "2", .5, .2, 1.1, "sun", (.5, .32), 1.0), ("w:different:1", "3", .77, .2, 1.1, "sun", (.75, .32), 1.0)]),
    S("zoo_eve", say="Sway like seagrass. Draw a zigzag. And wobble like a jellyfish!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Sway", "milo"), ("hop", "w:zigzag.", "milo"), ("hop", "w:wobble", "milo")],
      words=[("w:wobble", "WOBBLE!", .82, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("meadow", MB, "Thank you, Tula! Enjoy your seagrass lunch!", part=4, tag="goodbye tula", hide=["milo"], pcam=MBP, cam2=W(MB, 1.05),
      props=[GRASS()], fx=PADDLE(0, 3) + [("nod", "w:Thank", "tur"), MUNCH("w:lunch!", 2)], words=[("w:Enjoy", "YUM!", .3, .2, 1.2, "sun", (.5, .3), 1.0)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep19_short1", "title": "What Does a Green Sea Turtle Eat?", "band": ("WHAT DOES", "TULA EAT?"), "thumb_text": "YUM!", "part": 1,
     "extra_first": [S("meadow", MH, "What does a green sea turtle eat?", part=1, q=True, tag="hook: what does she eat?", hide=["milo"], pcam=(MHP[0], MHP[1], round(MHP[2] * .8)), pcam2=(MHP[0], MHP[1], round(MHP[2] * .9)), cam2=W(MH, 1.05),
                       props=[GRASS()], fx=[MUNCH("w:eat?", 2)], words=[("e:eat?", "?", .2, .25, 2.0, "sun", (.75, .36), 1.1)])]},
    {"id": "zc_ep19_short2", "title": "Do Sea Turtles Have Teeth?", "band": ("TURTLE", "TEETH?"), "thumb_text": "ZIGZAG!", "part": 2,
     "extra_first": [S("meadow", MH, "Do sea turtles have teeth?", part=2, q=True, tag="hook: teeth?", hide=["milo"], pcam=(MHP[0], MHP[1], round(MHP[2] * .8)), pcam2=(MHP[0], MHP[1], round(MHP[2] * .9)), cam2=W(MH, 1.05),
                       props=[GRASS()], fx=[MUNCH("w:teeth?", 2)], words=[("e:teeth?", "?", .2, .25, 2.0, "sun", (.75, .36), 1.1)])]},
    {"id": "zc_ep19_short3", "title": "Do All Sea Turtles Eat Seagrass?", "band": ("ALL EAT", "SEAGRASS?"), "thumb_text": "JELLY!", "part": 3,
     "extra_first": [S("ocean", LBB, "Do all sea turtles eat seagrass?", part=3, q=True, tag="hook: all of them?", hide=["milo"], pcam=(LBP[0], LBP[1], round(LBP[2] * .85)), pcam2=(LBP[0], LBP[1], round(LBP[2] * .95)), cam2=W(LBB, 1.05),
                       props=[JELLY()], fx=PADDLE(0, 4, "lb") + [WOBBLE("w:seagrass?", 2)], words=[("e:seagrass?", "?", .84, .2, 2.0, "sun", (.75, .36), 1.1)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep19": {"place": "meadow", "cam": (1120, 620, 1300), "actors": [("turtle", 960, 760, 1.3, False, 'gsap.set("#P-jaw",{opacity:1});')],
                "props": [(A12.seagrass_front, 1700, 900, 1.0)], "words": [("GREEN LUNCH!", 960, 150, 150, "sun")]},
    "zc_ep19_short1": {"place": "meadow", "cam": (1080, 620, 1500), "actors": [("turtle", 860, 760, 1.3, False, 'gsap.set("#P-jaw",{opacity:1});')],
                       "props": [(A12.seagrass_front, 1520, 900, .8)], "words": [("YUM!", 540, 1560, 230, "sun")]},
    "zc_ep19_short2": {"place": "paper_blue", "cam": (1060, 580, 1500), "props": [(A.beak_close, 960, 560, 1.1)], "words": [("ZIGZAG!", 540, 1600, 210, "sun")]},
    "zc_ep19_short3": {"place": "ocean", "cam": (1240, 560, 1500), "actors": [("leatherback", 1000, 800, 1.2, False, "")],
                       "props": [(A.jelly, 1500, 420, 1.0)], "words": [("JELLY!", 540, 1600, 230, "sun")]},
}
