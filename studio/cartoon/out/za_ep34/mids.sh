cd /home/claude/animated-zoo-media/studio/cartoon
ep=$1; out=$2
T=$(python3 -c "
import json
t=json.load(open('out/$ep/${ep}_timing.json'))
print(','.join(f\"{(s['t0']+s['t1'])/2:.2f}\" for s in t['shots'] if not s['tag'].startswith('INTRO')))")
python3 toon.py $ep --stills $T >/dev/null 2>&1
python3 sheet.py out/$ep/proj_l $out 6 480
