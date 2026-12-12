"""ZooBlender render worker (runs inside Blender's own Python, so nothing else needs installing).

Started by START_RENDER_WORKER.bat:  blender.exe -b --factory-startup --python zoo3d\\worker.py
Loop: for every jobs\\<id>.json without out\\<id>\\DONE ->
  1) render 3D frames (separate Blender process, EEVEE on the GPU; resumes if stopped)
  2) assemble out\\<id>\\<id>_raw.mp4 with ffmpeg + jobs\\<id>_song.wav
Songs (jobs\\<id>.song.json) are sung first by the song engine (ACE-Step) on the same graphics card.
The song engine is started for a song and stopped when no song is waiting, so it does not keep the card's memory.
When another program holds the card's memory the engine decodes on the processor (hours): the worker stops it,
writes WAITING_GPU in status.txt and tries again every 10 minutes.
Writes worker.log (everything) and status.txt (one line: what it's doing now).
"""
import re, os, sys, time, glob, subprocess, datetime, traceback, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOBS, OUT = os.path.join(ROOT, "jobs"), os.path.join(ROOT, "out")
os.makedirs(JOBS, exist_ok=True); os.makedirs(OUT, exist_ok=True)
BLENDER = sys.argv[0] if sys.argv[0].lower().endswith(".exe") else None
try:
    import bpy
    BLENDER = bpy.app.binary_path or BLENDER
except Exception:
    pass

def read(p):
    try: return open(p, encoding="utf-8", errors="ignore").read().strip().strip('"').strip()
    except Exception: return ""

def log(msg):
    line = f"[{datetime.datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(line, flush=True)
    with open(os.path.join(ROOT, "worker.log"), "a", encoding="utf-8") as f: f.write(line + "\n")

def status(msg):
    with open(os.path.join(ROOT, "status.txt"), "w", encoding="utf-8") as f: f.write(f"{msg} {datetime.datetime.now():%Y-%m-%d %H:%M:%S}\n")

# ---------------------------------------------------------------- songs (ACE-Step 1.5, local GPU, MIT license)
import json, urllib.request
ACE = os.path.join(ROOT, "acestep")
SONGS = os.path.join(ROOT, "songs_out"); os.makedirs(SONGS, exist_ok=True)
API = "http://127.0.0.1:8001"
_ace_proc = None

def find_uv():
    la, up = os.environ.get("LOCALAPPDATA", ""), os.environ.get("USERPROFILE", "")
    for c in [read(os.path.join(ROOT, "uv_path.txt")), os.path.join(la, "Microsoft", "WinGet", "Links", "uv.exe"),
              os.path.join(up, ".local", "bin", "uv.exe"), os.path.join(up, ".cargo", "bin", "uv.exe"), "uv"]:
        if not c: continue
        try:
            if subprocess.run([c, "--version"], capture_output=True, timeout=20).returncode == 0: return c
        except Exception: continue
    return None

def http(path, body=None, timeout=60):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"}, method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.read()

def ace_up():
    global _ace_proc
    try: http("/health", timeout=5); return True
    except Exception: pass
    uv = find_uv()
    if not uv or not os.path.isdir(ACE): log("songs: ACE-Step not installed - run INSTALL_SONG_ENGINE.bat"); return False
    if _ace_proc is None or _ace_proc.poll() is not None:
        log("songs: starting ACE-Step API (first start downloads the model, can take 10+ min)")
        _ace_proc = subprocess.Popen([uv, "run", "acestep-api"], cwd=ACE, stdout=open(os.path.join(ROOT, "acestep.log"), "a"), stderr=subprocess.STDOUT)
    for _ in range(240):
        time.sleep(5)
        try: http("/health", timeout=5); log("songs: ACE-Step API ready"); return True
        except Exception: pass
    log("songs: ACE-Step API did not come up - see acestep.log"); return False

def dig(o, key):
    if isinstance(o, dict):
        if key in o: return o[key]
        for v in o.values():
            r = dig(v, key)
            if r is not None: return r
    if isinstance(o, list):
        for v in o:
            r = dig(v, key)
            if r is not None: return r
    return None

ACELOG = os.path.join(ROOT, "acestep.log")
_ace_used = False

def _log_size():
    try: return os.path.getsize(ACELOG)
    except Exception: return 0

def cpu_fallback(since):
    """True when the song engine wrote, after byte `since` of its log, that it decodes on the processor:
    the graphics card's memory is held by another program and the song would take hours."""
    try:
        with open(ACELOG, "rb") as f:
            f.seek(since); return b"auto-enabling CPU VAE decode" in f.read()
    except Exception: return False

def gpu_report():
    """What nvidia-smi says about the graphics card: free memory and the programs on it (one line, for the log)."""
    try:
        a = subprocess.run(["nvidia-smi", "--query-gpu=memory.free,memory.used,memory.total", "--format=csv,noheader"], capture_output=True, text=True, timeout=30).stdout.strip()
        b = subprocess.run(["nvidia-smi"], capture_output=True, text=True, timeout=30).stdout
        names = []
        for ln in b.splitlines():
            m = re.search(r"\|\s+\d+\s+\S+\s+\S+\s+(\d+)\s+(\S+)\s+(.+?)\s+(\S+)\s+\|\s*$", ln)
            if m: names.append(os.path.basename(m.group(3).replace("\\", "/").strip(". ")) or m.group(3))
        return f"graphics memory free/used/total: {a}; programs on the card: {', '.join(dict.fromkeys(names)) or 'not listed'}"
    except Exception as e:
        return f"nvidia-smi could not be read ({type(e).__name__})"

def port_pids(text, port="8001"):
    """Process ids listening on the song engine's port, from the output of `netstat -ano -p TCP`."""
    pids = []
    for ln in text.splitlines():
        f = ln.split()
        if len(f) >= 5 and f[0] == "TCP" and f[1].endswith(":" + port) and f[3] == "LISTENING" and f[4].isdigit() and int(f[4]) > 4:
            pids.append(int(f[4]))
    return pids

def is_song_engine(pid):
    """True only when that process is the song engine (its path or its command line names acestep), so nothing else
    that happens to listen on the same port is ever stopped."""
    try:
        o = subprocess.run(["powershell", "-NoProfile", "-Command",
                            f"$p = Get-CimInstance Win32_Process -Filter 'ProcessId={int(pid)}'; $p.ExecutablePath; $p.CommandLine"],
                           capture_output=True, text=True, timeout=60).stdout
        return "acestep" in o.lower()
    except Exception: return False

def ace_stop(why):
    """Stop the song engine with everything it started, so a stuck song never blocks the next one and the
    graphics card's memory is given back. It starts again by itself with the next song."""
    global _ace_proc, _ace_used
    pids = []
    try:
        if _ace_proc is not None and _ace_proc.poll() is None: pids.append(_ace_proc.pid)
    except Exception: pass
    try:
        pids += [p for p in port_pids(subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True, timeout=30).stdout) if is_song_engine(p)]
    except Exception: pass
    for pid in dict.fromkeys(pids):
        try: subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True, timeout=60)
        except Exception: pass
    _ace_proc = None; _ace_used = False
    if pids: log(f"songs: song engine stopped ({why}); it starts again with the next song")

def make_song(sid, sp):
    out = os.path.join(SONGS, sid); os.makedirs(out, exist_ok=True)
    spec = json.load(open(sp, encoding="utf-8"))
    mp3 = os.path.join(out, "song.mp3")
    if os.path.exists(mp3) and os.path.getsize(mp3) < 20000:   # empty/broken file (e.g. written while the disk was full): make it again
        os.remove(mp3)
    if not os.path.exists(mp3):
        if not ace_up(): return False
        status(f"SONG {sid}")
        body = {"prompt": spec["style"], "lyrics": spec["lyrics"], "audio_duration": spec.get("duration", 180), "bpm": spec.get("bpm"),
                "key_scale": spec.get("key", "C Major"), "time_signature": "4/4", "vocal_language": "en", "audio_format": "mp3",
                "inference_steps": spec.get("steps", 8), "seed": spec.get("seed", -1), "thinking": spec.get("thinking", True), "batch_size": 1}
        global _ace_used
        _ace_used = True; since = _log_size()
        r = json.loads(http("/release_task", body))
        tid = dig(r, "task_id") or dig(r, "id")
        log(f"{sid}: song task {tid}")
        for i in range(360):
            time.sleep(5)
            q = json.loads(http("/query_result", {"task_id_list": [tid]}))
            st = dig(q, "status")
            if st == 2: log(f"{sid}: song generation failed: {str(q)[:400]}"); return False
            if st == 1:
                res = dig(q, "result"); res = json.loads(res) if isinstance(res, str) else res
                f = dig(res, "file")
                open(mp3, "wb").write(http(f if f.startswith("/") else "/v1/audio?path=" + f, timeout=300))
                open(os.path.join(out, "meta.json"), "w").write(json.dumps(res))
                break
            if i % 4 == 3 and cpu_fallback(since):
                # zm_ep01, Dec 11 2026: 0.03 GB of the card was free, the engine decoded on the processor and three takes waited 30 minutes each behind it
                log(f"{sid}: another program holds the graphics card's memory, the song engine fell back to the processor (hours) - stopping it, next try in 10 minutes. {gpu_report()}")
                ace_stop("graphics memory held by another program")
                status(f"WAITING_GPU {sid}")
                time.sleep(600)
                return False
        else:
            log(f"{sid}: song timed out. {gpu_report()}"); ace_stop("song timed out"); return False
    lyr = os.path.join(out, "lyrics.txt"); open(lyr, "w", encoding="utf-8").write(spec["lyrics"])
    status(f"ALIGNING {sid}")
    p = subprocess.run([find_uv(), "run", "--with", "stable-ts", "python", os.path.join(ROOT, "zoo3d", "align.py"), mp3, lyr, os.path.join(out, "words.json")],
                       cwd=ACE, capture_output=True, text=True)
    if p.returncode != 0: log(f"{sid}: align failed: {p.stderr[-600:]}"); return False
    open(os.path.join(out, "SONG_DONE"), "w").write(datetime.datetime.now().isoformat())
    log(f"{sid}: SONG DONE -> {mp3}")
    return True


def find_ffmpeg():
    cands = [read(os.path.join(ROOT, "ffmpeg_path.txt"))]
    la = os.environ.get("LOCALAPPDATA", "")
    cands.append(os.path.join(la, "Microsoft", "WinGet", "Links", "ffmpeg.exe"))
    cands += glob.glob(os.path.join(la, "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "ffmpeg-*", "bin", "ffmpeg.exe"))
    cands += [r"C:\ffmpeg\bin\ffmpeg.exe", "ffmpeg"]
    for c in cands:
        if not c: continue
        try:
            if subprocess.run([c, "-version"], capture_output=True, timeout=20).returncode == 0: return c
        except Exception: continue
    return None

def _run_watched(cmd, lf, logp, quiet_start=900, quiet=480):
    """Run Blender, but kill it if its log stops growing (GPU hang): 15 min allowed before the first frame, 8 min after.
    Returns (returncode, hung)."""
    p = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT)
    last_size, last_t, t0 = -1, time.time(), time.time()
    while p.poll() is None:
        time.sleep(15)
        try: sz = os.path.getsize(logp)
        except Exception: sz = last_size
        if sz != last_size: last_size, last_t = sz, time.time()
        limit = quiet_start if time.time() - t0 < quiet_start else quiet
        if time.time() - last_t > limit:
            try: p.kill(); p.wait(timeout=60)
            except Exception: pass
            return -9, True
    return p.returncode, False

def _nframes(jid):
    try: return len(os.listdir(os.path.join(OUT, jid, "frames")))
    except Exception: return 0

def render_frames(jid, jp):
    status(f"RENDERING {jid}")
    log(f"{jid}: rendering 3D frames")
    eng = os.path.join(ROOT, "zoo3d", "engine.py")
    logp = os.path.join(OUT, jid + ".log")
    with open(logp, "a", encoding="utf-8", errors="ignore") as lf:
        lf.write(f"\n===== {datetime.datetime.now()} start =====\n"); lf.flush()
        # Blender can crash (0xC0000005) or hang on the GPU. Frames already rendered are kept, so: if frames were made,
        # run the same setup again (it resumes); if none were made, fall back to the Vulkan backend, then Cycles.
        setups = [([], "EEVEE"), (["--gpu-backend", "vulkan"], "EEVEE"), (["--gpu-backend", "vulkan"], "CYCLES")]
        k = 0; tries = 0
        while k < len(setups) and tries < 8:
            extra, engine = setups[k]; tries += 1; before = _nframes(jid)
            rc, hung = _run_watched([BLENDER, "-b", "--factory-startup"] + extra + ["-P", eng, "--", "--job", jp, "--engine", engine], lf, logp)
            if not hung and rc != 3221225477: break
            made = _nframes(jid) - before
            log(f"{jid}: Blender {'hung and was stopped' if hung else 'crashed'} ({extra or 'default backend'} {engine}), {made} new frames; " + ("resuming" if made > 0 else "trying the next setup"))
            lf.write(f"\n[worker] {'hang' if hung else 'crash'} with {extra or 'default backend'} {engine}, {made} new frames\n"); lf.flush()
            if made <= 0: k += 1
    class _P: returncode = rc
    p = _P
    log(f"{jid}: blender exit code {p.returncode}")
    return os.path.exists(os.path.join(OUT, jid, "FRAMES_DONE"))

def assemble(jid, ff):
    status(f"ASSEMBLING {jid}")
    fr = os.path.join(OUT, jid, "frames", "%05d.png")
    song = os.path.join(JOBS, jid + "_song.wav")
    mp4 = os.path.join(OUT, jid, jid + "_raw.mp4")
    try: job = json.load(open(os.path.join(JOBS, jid + ".json")))
    except Exception: job = {}
    if not os.path.exists(song) and job.get("audio"):   # re-render jobs (<id>w, <id>x) use the original song's audio file
        song = os.path.join(JOBS, job["audio"])
    if not os.path.exists(song):   # fall back to the sung song in songs_out/<song id>/song.mp3
        for sid in (job.get("song"), jid):
            if sid and os.path.exists(os.path.join(SONGS, sid, "song.mp3")): song = os.path.join(SONGS, sid, "song.mp3"); break
    if not os.path.exists(song): log(f"{jid}: WARNING no audio file found, the video will be silent")
    step = int(job.get("step", 2))
    cmd = [ff, "-y", "-loglevel", "error", "-framerate", str(24 / step), "-i", fr]
    if os.path.exists(song): cmd += ["-i", song]
    vf = ["fps=24"]                                   # on-twos frames are held for 2 frames each
    try: rw = int(str(job.get("res", "1280x720")).split("x")[0])
    except Exception: rw = 1280
    if rw < 1920: vf.append("scale=1920:1080:flags=lanczos")   # upscale 720p renders; 1080p and native 4K keep their size
    cmd += ["-vf", ",".join(vf), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p"]
    if os.path.exists(song): cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-movflags", "+faststart", mp4]
    log(f"{jid}: assembling MP4 with ffmpeg")
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0 or not os.path.exists(mp4):
        log(f"{jid}: ffmpeg failed: {p.stderr[-800:]}"); return False
    open(os.path.join(OUT, jid, "DONE"), "w").write(datetime.datetime.now().isoformat())
    log(f"{jid}: DONE -> {mp4} ({os.path.getsize(mp4) // 1048576} MB)")
    split_big(jid, ff)
    clean_frames(jid)
    return True

def split_big(jid, ff):
    """The cloud session can fetch at most 400 MB per file, and a 4K lesson raw is ~500 MB. So a raw over 380 MB also gets
    lossless pieces next to it (<id>_raw.part00.mp4, part01 ... stream copy, cut on keyframes); the session joins them again."""
    mp4 = os.path.join(OUT, jid, jid + "_raw.mp4")
    try:
        if not ff or not os.path.exists(mp4) or os.path.getsize(mp4) < 380 * 1048576: return
        if glob.glob(os.path.join(OUT, jid, jid + "_raw.part*.mp4")): return
        pr = subprocess.run([ff, "-i", mp4], capture_output=True, text=True)
        m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", pr.stderr)
        if not m: log(f"{jid}: could not read the raw's duration, not split"); return
        dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        n = os.path.getsize(mp4) // (230 * 1048576) + 1
        p = subprocess.run([ff, "-y", "-loglevel", "error", "-i", mp4, "-c", "copy", "-map", "0", "-f", "segment", "-segment_time", f"{dur / n:.2f}",
                            "-reset_timestamps", "1", os.path.join(OUT, jid, jid + "_raw.part%02d.mp4")], capture_output=True, text=True)
        parts = sorted(glob.glob(os.path.join(OUT, jid, jid + "_raw.part*.mp4")))
        if p.returncode == 0 and parts:
            open(os.path.join(OUT, jid, "PARTS"), "w").write("\n".join(os.path.basename(x) for x in parts))
            log(f"{jid}: raw is {os.path.getsize(mp4) // 1048576} MB, also written as {len(parts)} pieces")
        else: log(f"{jid}: splitting the raw failed: {p.stderr[-400:]}")
    except Exception:
        log(f"{jid}: split_big crashed: {traceback.format_exc()[-600:]}")

def clean_frames(jid):
    """The raw MP4 holds everything we need; the PNG frames (~10 GB per episode) are deleted to keep the disk free."""
    d = os.path.join(OUT, jid, "frames")
    if os.path.isdir(d) and os.path.exists(os.path.join(OUT, jid, jid + "_raw.mp4")):
        shutil.rmtree(d, ignore_errors=True); log(f"{jid}: frames deleted to free disk space")

def main():
    log(f"worker started. Blender: {BLENDER}")
    ff = find_ffmpeg()
    log(f"ffmpeg: {ff}")
    if ff: open(os.path.join(ROOT, "ffmpeg_path.txt"), "w").write(ff)
    fails = {}
    ace_stop("worker start: a song engine left running by an earlier worker")
    for dd in glob.glob(os.path.join(OUT, "*", "DONE")):   # free space from older finished jobs
        clean_frames(os.path.basename(os.path.dirname(dd)))
        split_big(os.path.basename(os.path.dirname(dd)), ff)   # and make big finished raws fetchable
    while True:
        busy = False
        for sp in sorted(glob.glob(os.path.join(JOBS, "*.song.json"))):
            sid = os.path.basename(sp)[:-len(".song.json")]
            if os.path.exists(os.path.join(SONGS, sid, "SONG_DONE")) or fails.get("song:" + sid, 0) >= 3: continue
            busy = True
            try:
                if not make_song(sid, sp): fails["song:" + sid] = fails.get("song:" + sid, 0) + 1
            except Exception:
                fails["song:" + sid] = fails.get("song:" + sid, 0) + 1; log(f"{sid}: song crashed: {traceback.format_exc()[-1200:]}")
        for jp in sorted(glob.glob(os.path.join(JOBS, "*.json"))):
            jid = os.path.splitext(os.path.basename(jp))[0]
            if jid.endswith("_timing") or jid.endswith(".song") or os.path.exists(os.path.join(OUT, jid, "DONE")): continue
            if fails.get(jid, 0) >= 3: continue
            busy = True
            try:
                ok = os.path.exists(os.path.join(OUT, jid, "FRAMES_DONE")) or render_frames(jid, jp)
                if ok and ff: ok = assemble(jid, ff)
                elif ok and not ff:
                    log(f"{jid}: frames done but ffmpeg is missing"); ok = False
                if not ok:
                    fails[jid] = fails.get(jid, 0) + 1
                    log(f"{jid}: problem (attempt {fails[jid]}/3) - see out\\{jid}.log")
            except Exception:
                fails[jid] = fails.get(jid, 0) + 1
                log(f"{jid}: crashed: {traceback.format_exc()[-1500:]}")
        if not busy:
            if _ace_used: ace_stop("no song is waiting: the graphics card's memory is given back")
            status("IDLE")
            time.sleep(60)
            fails = {k: v for k, v in fails.items() if v < 3}

main()
