# python3 topcut.py <video> <timing.json>: which shots show Milo cut by the top edge (his dark-blue outline on it). Night shots ("Hazel ...") and frames inside a transition read as hits too: LOOK at each one named (Dec 22 2026, zm_ep01).
import subprocess,sys,json,numpy as np
f,tj=sys.argv[1:3]; W,H=960,540
p=subprocess.Popen(["ffmpeg","-v","error","-i",f,"-vf",f"fps=8,scale={W}:{H}:flags=area,crop={W}:4:0:0","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
shots=json.load(open(tj))["shots"]; out={}; n=0
while True:
    b=p.stdout.read(W*4*3)
    if len(b)<W*4*3: break
    r=np.frombuffer(b,np.uint8).reshape(4,W,3).astype(int)[1:3]
    d=np.abs(r-np.array([24,66,140])).max(2)<26     # his outline
    k=int(d.sum()); t=n/8; n+=1
    if k>=3:
        s=[x for x in shots if x["t0"]<=t<x["t1"]]; tag=s[0]["tag"] if s else "?"
        xs=np.where(d.any(0))[0]; out.setdefault(tag,[]).append((t,k,int(xs.min()),int(xs.max())))
for k,v in out.items(): print(k,len(v),v[:3],v[-1])
