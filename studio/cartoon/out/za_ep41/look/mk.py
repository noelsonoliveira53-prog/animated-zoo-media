"""mk.py <proj> <prefix> [cols] [w] [per]: newest stills sorted by time, in pieces"""
import sys, glob, os, re, PIL.Image as I, PIL.ImageDraw as D, PIL.ImageFont as F
proj, pre = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4; w = int(sys.argv[4]) if len(sys.argv) > 4 else 480; per = int(sys.argv[5]) if len(sys.argv) > 5 else 20
d = max([x for x in glob.glob(os.path.join(proj, ".hyperframes/artifacts/snapshots/*/")) if glob.glob(x + "*")], key=lambda x: max(os.path.getmtime(f) for f in glob.glob(x + "*")))
fr = sorted(glob.glob(d + "frame-*.png"), key=lambda f: float(re.search(r"at-([\d.]+)s", f).group(1)))
try: font = F.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception: font = F.load_default()
for k in range(0, len(fr), per):
    part = fr[k:k + per]; im0 = I.open(part[0]); h = round(w * im0.size[1] / im0.size[0]); rows = (len(part) + cols - 1) // cols
    sh = I.new("RGB", (cols * w, rows * h), "white")
    for j, f in enumerate(part):
        t = I.open(f).convert("RGB").resize((w, h)); dr = D.Draw(t); s = re.search(r"at-([\d.]+)s", f).group(1)
        dr.rectangle((0, h - 30, 110, h), fill="black"); dr.text((6, h - 28), s, fill="white", font=font); sh.paste(t, ((j % cols) * w, (j // cols) * h))
    sh.save(f"{pre}_{k // per}.jpg", quality=85); print(f"{pre}_{k // per}.jpg", len(part))
