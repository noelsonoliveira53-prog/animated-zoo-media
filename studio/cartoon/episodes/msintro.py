"""msintro: the main intro of Moonbeam Bedtime, rendered alone as a preview (the intro itself: studio/cartoon/intro_moon.py)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import Kit
from intro_moon import MOON_INTRO_STAGES, moon_intro_shots

EP = {"id": "msintro", "nest": True, "beat": True, "voice": "af_bella", "speed": .78, "gap": .4, "lead_in": .3, "tail": 0.0, "intro": False, "soft": True, "wm": "brand/moon", "cast": {"luna": {"voice": "af_bella", "speed": .78}},
      "title": "Moonbeam Bedtime (main intro)", "thumb_text": "", "series": "", "description": "", "tags": []}
STAGES = dict(MOON_INTRO_STAGES)
K = Kit(STAGES)
SHOTS = moon_intro_shots(closing="closing" in os.environ.get("MS_INTRO", ""))
SHORTS = []
