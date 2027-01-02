"""frintro: the Fruity Friends main intro, rendered alone as a preview. The intro itself lives in studio/cartoon/intro_fruity.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
from kit import Kit
from intro_fruity import FRUITY_INTRO_STAGES, fruity_intro_shots

V = {"voice": "af_bella", "speed": .95, "pitch": 2, "formant": 1.08}
EP = {"id": "frintro", "nest": True, "beat": True, "voice": "af_bella", "speed": .95, "gap": .42, "music": .5, "lead_in": .3, "tail": 0.0, "intro": False, "wm": "brand/fruity",
      "cast": {"pip": V}, "title": "Fruity Friends (main intro)", "thumb_text": "", "series": "", "description": "", "tags": []}
STAGES = dict(FRUITY_INTRO_STAGES)
K = Kit(STAGES)
SHOTS = fruity_intro_shots()
SHORTS = []
