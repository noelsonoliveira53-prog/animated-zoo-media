"""Channel watermark for The Animated Zoo (Noelson, Nov 16 2026: "include watermark on all videos on upload with the channel
characteristics"). YouTube's own channel watermark (Studio > Customization > Branding) is not shown on made-for-kids videos
(support.google.com/youtube/answer/10456525, read Nov 16), so the mark is part of the picture.
The mark: the channel's own picture (brand/avatar.png: Milo on yellow) in a white ring + the channel name in the channel font
(Baloo 2 ExtraBold, white with the captions' dark-brown outline), at 88% opacity.

  python3 watermark.py build [gizmo]                       -> brand/zoo/watermark.png (gizmo: brand/gizmo/...) (16:9, drawn for 3840x2160) and watermark_short.png (9:16, for 2160x3840)
  python3 watermark.py still <video> <seconds> <out.png>   -> one frame with the mark, to look at before an encode
  python3 watermark.py apply <in.mp4> <out.mp4> [tl|tr] [--hide 300-312,340-350]   -> re-encode a finished file that has no mark yet (sound copied)
  python3 watermark.py check <video> [tl|tr] [--hide ...]  -> "MARK yes/no": is the mark in the picture? (review.py fails a video without it)
  python3 watermark.py corner <video> <out.jpg> [tl|tr] [--hide ...]   -> the mark's corner every 5 s on one sheet, with times: LOOK at it

finish.py and lesson_shorts.py call chain() so every new video and Short gets the mark when it is finished.
16:9: top left ("tl", default), 40 px from the edges at 4K, 136 px high (6% of the picture): above the answer signs (they start 8% from
the top), away from the captions (bottom). The corner sheet of zool_ep11 (Nov 16) showed the giraffe's face under the mark in its close-ups
(5:05, 5:25, 5:45) and the top of the YES sign (0:10-0:25): for such a video set the job's "watermark_pos": "tr" if that corner is
free for the whole video, or "watermark_hide": [[from, to], ...] (seconds): the mark fades away for those moments.
9:16: centred in the free band above the Short's title. Thumbnails stay without the mark."""
import os, sys, subprocess, json

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FONT = os.path.join(HERE, "fonts", "Baloo2-ExtraBold.ttf")
WM = os.path.join(REPO, "brand", "zoo", "watermark.png"); WM_SHORT = os.path.join(REPO, "brand", "zoo", "watermark_short.png")
NAME = "The Animated Zoo"
CHANNEL = "zoo"
AVATAR, AV_CROP = os.path.join(REPO, "brand", "avatar.png"), (70, 110, 710, 750)
# Gizmo Explains (Nov 19 2026, docs/GIZMO_RUN.md): the same mark with Gizmo's channel picture (brand/gizmo/avatar.jpg, read from the
# channel page Nov 19) and "Gizmo Explains"; files brand/gizmo/watermark.png, watermark_short.png. Zoo calls are unchanged.
CHANNELS = {"gizmo": {"name": "Gizmo Explains", "avatar": os.path.join(REPO, "brand", "gizmo", "avatar.jpg"), "crop": (22, 18, 170, 166),
                      "wm": os.path.join(REPO, "brand", "gizmo", "watermark.png"), "wm_short": os.path.join(REPO, "brand", "gizmo", "watermark_short.png")}}


sys.path.insert(0, os.path.join(REPO, "studio"))
import song_channels      # the four song channels (owner, Jan 1 2027): avatar.png is a square picture of the 2D host's face on the channel's colour, drawn by the channel's first run
for _k, _c in song_channels.SONGS.items():
    CHANNELS[_k] = {"name": _c["name"], "avatar": os.path.join(REPO, _c["brand"], "avatar.png"), "crop": None,
                    "wm": os.path.join(REPO, _c["brand"], "watermark.png"), "wm_short": os.path.join(REPO, _c["brand"], "watermark_short.png")}


def use(channel):
    """Switch the mark to another channel's (only "gizmo" besides the default "zoo")."""
    global WM, WM_SHORT, NAME, CHANNEL, AVATAR, AV_CROP
    if channel in (None, "", "zoo"): return
    c = CHANNELS[channel]; CHANNEL = channel
    WM, WM_SHORT, NAME, AVATAR, AV_CROP = c["wm"], c["wm_short"], c["name"], c["avatar"], c["crop"]
OPACITY = 0.88
MX, MY, SHORT_Y = 40, 36, 232          # margins of the 16:9 mark at 3840x2160; top of the 9:16 mark at 2160x3840


def build_one(path, badge, font_px, gap, ring, outline):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    S = 3                                                       # draw 3x and scale down: clean edges
    av = Image.open(AVATAR).convert("RGB"); av = av.crop(AV_CROP) if AV_CROP else av   # Milo (or Gizmo) fills the disc
    D = badge * S; r = ring * S
    disc = av.resize((D - 2 * r, D - 2 * r), Image.LANCZOS)
    mask = Image.new("L", disc.size, 0); ImageDraw.Draw(mask).ellipse([0, 0, disc.size[0] - 1, disc.size[1] - 1], fill=255)
    font = ImageFont.truetype(FONT, font_px * S)
    tw = int(font.getlength(NAME)); ol = outline * S
    pad = 10 * S
    W = pad + D + gap * S + tw + 2 * ol + pad; H = D + 2 * pad
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)      # soft shadow under the whole mark
    ds.ellipse([pad, pad + 3 * S, pad + D, pad + D + 3 * S], fill=(40, 20, 10, 110))
    tx = pad + D + gap * S + ol; asc, desc = font.getmetrics(); ty = pad + (D - (asc + desc)) // 2 - 2 * S
    ds.text((tx, ty + 4 * S), NAME, font=font, fill=(40, 20, 10, 120), stroke_width=ol, stroke_fill=(40, 20, 10, 120))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(3 * S))); dr = ImageDraw.Draw(im)
    dr.ellipse([pad, pad, pad + D, pad + D], fill=(255, 255, 255, 255))
    im.paste(disc, (pad + r, pad + r), mask)
    dr.text((tx, ty), NAME, font=font, fill=(255, 255, 255, 255), stroke_width=ol, stroke_fill=(0x40, 0x20, 0x10, 255))
    im = im.resize((W // S, H // S), Image.LANCZOS)
    im.save(path); print(path, im.size)


def build():
    build_one(WM, badge=116, font_px=74, gap=16, ring=7, outline=7)
    build_one(WM_SHORT, badge=150, font_px=104, gap=22, ring=9, outline=10)


def kind_of(w, h): return "short" if h > w else "wide"


def wm_file(kind):
    p = WM_SHORT if kind == "short" else WM
    if not os.path.exists(p): build()
    return p


def place(kind, W, pos="tl"):
    """(scale, x, y, w, h) of the mark on a picture W wide (numbers, in that picture's pixels)."""
    from PIL import Image
    full = 2160 if kind == "short" else 3840; k = W / full
    ev = lambda v: int(round(v / 2)) * 2                         # even numbers: the mark's rectangle is cut out of a 4:2:0 picture
    mw, mh = Image.open(wm_file(kind)).size
    if kind == "short": mw, mh = int(round(mw * k)), int(round(mh * k)); return k, (W - mw) // 2, int(round(SHORT_Y * k)), mw, mh   # as the Nov 16 Shorts were marked
    mw, mh = ev(mw * k), ev(mh * k)
    x = ev(MX * k) if pos != "tr" else W - mw - ev(MX * k)
    return k, x, ev(MY * k), mw, mh


def parse_hide(h):
    """"[[300, 312.5], ...]" (job / plan) or "300-312.5,340-350" (command line) -> [(300.0, 312.5), ...]"""
    if not h: return []
    if isinstance(h, str): h = [x.split("-") for x in h.split(",") if x.strip()]
    return sorted((float(a), float(b)) for a, b in h)


def wm_in(kind, hide=None):
    """ffmpeg input arguments for the mark (always the still picture; a looped picture stream ran ffmpeg out of memory on 4K, Nov 16)."""
    return ["-i", wm_file(kind)]


def chain(src_label, out_label, kind, wm_input=1, W=None, pos="tl", hide=None):
    """filter_complex piece: lays the mark (ffmpeg input number wm_input, opened with wm_in()) on [src_label] -> [out_label].
    hide: seconds of the finished video where the mark fades away (0.3 s) because a face, an answer sign or a word is in its corner.
    With hide, only the mark's own rectangle is worked on: it is cut out of the picture, marked, mixed with the unmarked cut by
    time, and laid back (every stream comes from the video itself, so nothing queues up)."""
    k, x, y, mw, mh = place(kind, W or (2160 if kind == "short" else 3840), pos)
    hide = parse_hide(hide)
    wm = f"[{wm_input}:v]scale={mw}:{mh}:flags=lanczos,format=rgba,colorchannelmixer=aa={OPACITY}[zwm];"
    if not hide: return wm + f"[{src_label}][zwm]overlay={x}:{y}:format=auto[{out_label}]"
    f = "*".join(f"(clip(({a:.2f}-T)/0.3,0,1)+clip((T-{b:.2f})/0.3,0,1))" for a, b in hide)       # 1 = mark up, 0 = mark away
    return (wm + f"[{src_label}]split[zm0][zm1];[zm1]crop={mw}:{mh}:{x}:{y},split[zc0][zc1];[zc1][zwm]overlay=0:0:format=auto[zcm];"
            f"[zc0][zcm]blend=all_expr='A+(B-A)*{f}'[zcb];[zm0][zcb]overlay={x}:{y}:format=auto[{out_label}]")


def probe(p):
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,codec_name:format=duration,bit_rate",
                                   "-of", "json", p], capture_output=True, text=True).stdout)
    s = o["streams"][0]; return s["width"], s["height"], s["codec_name"], float(o["format"]["duration"]), int(o["format"]["bit_rate"])


def still(video, t, out, pos="tl"):
    w, h, *_ = probe(video); k = kind_of(w, h)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", video] + wm_in(k) + ["-filter_complex", chain("0:v", "v", k, 1, w, pos),
                    "-map", "[v]", "-frames:v", "1", out], check=True)


def apply(src, out, pos="tl", hide=None):
    """A finished file without the mark -> the same picture with it. One more encode, at the source's bitrate (4K AV1 for the long
    videos) or crf 18 (x264 Shorts); the sound is copied untouched."""
    w, h, codec, dur, br = probe(src); k = kind_of(w, h)
    assert not has_mark(src, pos), f"{src} already has the mark"
    base = ["ffmpeg", "-y", "-loglevel", "error", "-i", src] + wm_in(k, hide) + ["-filter_complex", chain("0:v", "v", k, 1, w, pos, hide), "-map", "[v]", "-map", "0:a?", "-c:a", "copy"]
    if codec == "av1":
        vb = min(int(br - 192e3), int(((94 * 8 * 1e6) / dur - 192e3) * 0.96))
        enc = ["-c:v", "libsvtav1", "-preset", "9", "-b:v", str(vb), "-svtav1-params", "tune=0", "-g", "240", "-pix_fmt", "yuv420p10le"]
    else:
        enc = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "40M", "-bufsize", "80M", "-pix_fmt", "yuv420p"]
    subprocess.run(base + enc + ["-movflags", "+faststart", out], check=True)
    if codec == "av1" and os.path.getsize(out) < 0.92 * os.path.getsize(src):
        # the encoder undershot (zoo3d_ep18, Nov 16: 73 MB -> 62 MB): once more, aimed at the source's size (never over 94 MB)
        vb2 = min(int(vb * os.path.getsize(src) / os.path.getsize(out)), int(((94 * 8 * 1e6) / dur - 192e3) * 0.96))
        enc[enc.index("-b:v") + 1] = str(vb2); subprocess.run(base + enc + ["-movflags", "+faststart", out], check=True)
    if os.path.getsize(out) >= 95e6 and codec != "av1":
        enc[enc.index("-crf") + 1] = "23"; enc[enc.index("-maxrate") + 1] = "8M"; enc[enc.index("-bufsize") + 1] = "16M"
        subprocess.run(base + enc + ["-movflags", "+faststart", out], check=True)
    assert os.path.getsize(out) < 100e6, f"{out} is over 100 MB"
    w2, h2, _, d2, _ = probe(out); assert (w2, h2) == (w, h) and abs(d2 - dur) < 0.2, f"{out}: {w2}x{h2} {d2} s, source {w}x{h} {dur} s"
    assert has_mark(out, pos, hide=hide), f"{out}: the mark is not in the picture"
    print(f"WATERMARKED {out}: {w2}x{h2}, {d2:.1f} s, {os.path.getsize(out) / 1e6:.1f} MB")


def has_mark(video, pos="tl", verbose=False, hide=None):
    """Is the mark in the picture? Looks at 5 frames: where the mark's letters are white the picture must be bright, where their
    outline is dark brown it must be dark, and the disc's yellow must be yellow. True when 4 of 5 frames agree."""
    from PIL import Image
    import io
    w, h, _, dur, _ = probe(video); k = kind_of(w, h); sc, x, y, mw, mh = place(k, w, pos)
    m = Image.open(wm_file(k)).convert("RGBA").resize((mw, mh), Image.LANCZOS); px = m.load()
    white = [(i, j) for j in range(0, mh, 2) for i in range(0, mw, 2) if px[i, j][3] > 250 and min(px[i, j][:3]) > 245 and i > mh]
    brown = [(i, j) for j in range(0, mh, 2) for i in range(0, mw, 2) if px[i, j][3] > 250 and max(px[i, j][:3]) < 80 and i > mh]
    if CHANNEL == "gizmo":    # Gizmo's picture is on blue: the disc's blue must be blue
        yel = [(i, j) for j in range(0, mh, 2) for i in range(0, mh, 2) if px[i, j][3] > 250 and px[i, j][2] > 150 and px[i, j][0] < 90]
    else:
        yel = [(i, j) for j in range(0, mh, 2) for i in range(0, mh, 2) if px[i, j][3] > 250 and px[i, j][0] > 230 and px[i, j][2] < 110]
    hits = 0; hide = parse_hide(hide)
    free = [t / 2 for t in range(4, int(dur * 2) - 4) if not any(a - 1 <= t / 2 <= b + 1 for a, b in hide)]      # seconds where the mark must be up
    for f in (0.12, 0.3, 0.5, 0.7, 0.88):
        tt = min(free, key=lambda t: abs(t - dur * f)) if free else dur * f
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", video, "-frames:v", "1", "-vf", f"crop={mw}:{mh}:{x}:{y}",
                              "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not raw: continue
        fp = Image.open(io.BytesIO(raw)).convert("RGB").load()
        lum = lambda c: 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
        a = sum(lum(fp[i, j]) for i, j in white) / max(1, len(white)); b = sum(lum(fp[i, j]) for i, j in brown) / max(1, len(brown))
        yy = [fp[i, j] for i, j in yel]
        if CHANNEL in song_channels.SONGS:      # any picture: the disc in the video must look like the disc of the mark
            dd = [(i, j) for j in range(0, mh, 4) for i in range(0, mh, 4) if px[i, j][3] > 250 and min(px[i, j][:3]) < 245]
            c = sum(1 for i, j in dd if sum(abs(fp[i, j][n] - px[i, j][n]) for n in range(3)) < 110) / max(1, len(dd))
        elif CHANNEL == "gizmo": c = sum(1 for q in yy if q[2] > 130 and q[0] < 110 and q[2] > q[0] + 60) / max(1, len(yy))
        else: c = sum(1 for q in yy if q[0] > 190 and q[1] > 150 and q[2] < 150) / max(1, len(yy))
        ok = a > 205 and b < 125 and c > 0.8; hits += ok
        if verbose: print(f"  {tt:6.1f} s: letters {a:.0f}, outline {b:.0f}, yellow {c:.2f} -> {'mark' if ok else 'no mark'}")
    return hits >= 4


def corner(video, out, pos="tl", step=5.0, hide=None):
    """One sheet with the mark's corner every 5 s, each picture with its time (the mark laid on if the video has none yet), to LOOK
    at: nothing that matters (a face, an answer sign, a 3D word, an example) may sit under the mark. Where something does, either
    the other corner is free for the whole video ("watermark_pos": "tr") or the mark fades away there ("watermark_hide": [[from, to]])."""
    w, h, _, dur, _ = probe(video); k = kind_of(w, h); sc, x, y, mw, mh = place(k, w, pos)
    cw, chh = min(w, int(mw * 1.45)), int(mh * 2.6); cx = max(0, min(w - cw, x - int(mw * 0.2))); n = int(dur // step) + 1; cols = 5; rows = -(-n // cols)
    marked = has_mark(video, pos, hide=hide)
    pre = "[0:v]null[m]" if marked else chain("0:v", "m", k, 1, w, pos, hide)
    fc = (f"{pre};[m]fps=1/{step},crop={cw}:{chh}:{cx}:0,scale=560:-1,"
          f"drawtext=fontfile={FONT}:text='%{{pts\\:hms}}':x=w-tw-8:y=h-th-6:fontsize=22:fontcolor=white:borderw=3:bordercolor=black,"
          f"tile={cols}x{rows}:padding=4:color=white[v]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", video] + ([] if marked else wm_in(k, hide)) + ["-filter_complex", fc, "-map", "[v]", "-frames:v", "1", "-q:v", "3", out]
    subprocess.run(cmd, check=True); print(f"corner sheet: {out} (one picture every {step:g} s, row by row; the video {'has' if marked else 'has NOT'} the mark)")


def opt(a, k):
    return a[a.index(k) + 1] if k in a else None


if __name__ == "__main__":
    c = sys.argv[1]; a = sys.argv[2:]; hd = opt(a, "--hide")
    if hd: i = a.index("--hide"); del a[i:i + 2]
    chn = opt(a, "--channel")                     # --channel gizmo: Gizmo Explains' mark
    if chn: i = a.index("--channel"); del a[i:i + 2]; use(chn)
    if c == "build" and a: use(a[0])              # watermark.py build gizmo
    if c == "build": build()
    elif c == "still": still(a[0], a[1], a[2], *(a[3:4]))
    elif c == "apply": apply(a[0], a[1], *(a[2:3]), hide=hd)
    elif c == "check": r = has_mark(a[0], *(a[1:2]), verbose=True, hide=hd); print("MARK", "yes" if r else "no", a[0]); sys.exit(0 if r else 1)
    elif c == "corner": corner(a[0], a[1], *(a[2:3]), hide=hd)
