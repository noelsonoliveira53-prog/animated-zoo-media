"""bsintro: the main intro of Bloop's Color Lab, rendered alone as a preview (the intro itself: studio/cartoon/intro_bloop.py)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import Kit
from intro_bloop import BLOOP_INTRO_STAGES, bloop_intro_shots

EP = {"id": "bsintro", "nest": True, "beat": True, "voice": "bf_isabella", "speed": .9, "gap": .4, "lead_in": .3, "tail": 0.0, "intro": False, "wm": "brand/bloop", "cast": {"bloop": {"voice": "bf_isabella", "speed": .9}},
      "title": "Bloop's Color Lab (main intro)", "thumb_text": "", "series": "", "description": "", "tags": []}
STAGES = dict(BLOOP_INTRO_STAGES)
K = Kit(STAGES)
SHOTS = bloop_intro_shots()
SHORTS = []
