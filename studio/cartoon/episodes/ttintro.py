"""ttintro: the Tiny Truck Town main intro, rendered alone as a preview. The intro itself lives in studio/cartoon/intro_truck.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit, art_truck
from kit import Kit
from intro_truck import TRUCK_INTRO_STAGES, truck_intro_shots

EP = {"id": "ttintro", "nest": True, "beat": True, "voice": "af_bella", "speed": 0.9, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 0.0, "intro": False, "wm": "brand/truck",
      "title": "Tiny Truck Town (main intro)", "thumb_text": "", "series": "", "description": "", "tags": []}
STAGES = dict(TRUCK_INTRO_STAGES)
K = Kit(STAGES)
SHOTS = truck_intro_shots()
SHORTS = []
