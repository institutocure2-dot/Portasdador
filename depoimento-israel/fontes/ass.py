import json, subprocess, re
D = "/tmp/claude-0/s/203195588475/scratchpad"
p = json.load(open(f"{D}/plan.json"))
# real segment durations -> fix drift
real = [float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/seg/{i:02d}.mp4"]).strip()) for i in range(len(p["cuts"]))]
plan_starts, real_starts, a, b = [], [], 0.0, 0.0
for (src,s,e,z,f), r in zip(p["cuts"], real):
    plan_starts.append(a); real_starts.append(b); a += (e - s)*f; b += r
BODY = b
def fix(t):
    i = max([k for k,v in enumerate(plan_starts) if v <= t+1e-6], default=0)
    return t - plan_starts[i] + real_starts[i]

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

RED = "&H002E26B3"; RED2 = "&H00443BE2"; OFF = "&H00EFF2F3"; BLK = "&H00101010"
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter ExtraBold,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,2,60,60,400,1
Style: Card,Inter ExtraBold,44,&H00FFFFFF,&H00FFFFFF,{RED},{RED},0,0,0,0,100,100,2,0,3,18,0,8,80,80,250,1
Style: Name,Inter ExtraBold,40,{BLK},{BLK},{OFF},{OFF},0,0,0,0,100,100,2,0,3,16,0,8,80,80,345,1
Style: Kicker,Inter ExtraBold,38,&H00FFFFFF,&H00FFFFFF,{RED},{RED},0,0,0,0,100,100,6,0,3,14,0,8,80,80,200,1
Style: Title,Inter ExtraBold,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,7,4,8,70,70,290,1
Style: Meter,Inter ExtraBold,64,{RED},{RED},{OFF},{OFF},0,0,0,0,100,100,0,0,3,22,0,9,0,70,930,1
Style: E1,Inter ExtraBold,40,{BLK},{BLK},{BLK},{BLK},0,0,0,0,100,100,0,0,1,0,0,7,80,80,90,1
Style: EKick,Inter ExtraBold,40,{RED},{RED},{RED},{RED},0,0,0,0,100,100,8,0,1,0,0,7,90,80,520,1
Style: EBig,Inter Black,104,{BLK},{BLK},{BLK},{BLK},0,0,0,0,100,100,-1,0,1,0,0,7,90,80,620,1
Style: ESerif,Liberation Serif,118,{RED},{RED},{RED},{RED},1,1,0,0,100,100,0,0,1,0,0,7,90,80,860,1
Style: ESmall,Inter,40,&H00606060,&H00606060,&H00606060,&H00606060,0,0,0,0,100,100,0,0,1,0,0,7,90,80,1040,1
Style: EBtn,Inter ExtraBold,42,&H00FFFFFF,&H00FFFFFF,{BLK},{BLK},0,0,0,0,100,100,1,0,3,34,0,2,80,80,250,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(s, e, style, text, layer=0): ev.append(f"Dialogue: {layer},{ts(s)},{ts(e)},{style},,0,0,0,,{text}")

# ---- subtitles: chunks of up to 3 words / 20 chars, karaoke highlight
subs = [(fix(s), fix(e), w, k) for s,e,w,k in p["subs"]]
chunks, cur = [], []
for i,sw in enumerate(subs):
    cur.append(sw)
    txt = " ".join(x[2] for x in cur)
    nxt = subs[i+1] if i+1 < len(subs) else None
    if (len(cur) >= 3 or len(txt) >= 17 or re.search(r"[.,?!…]$", sw[2]) or nxt is None or nxt[3] != sw[3]
        or (nxt and nxt[0]-sw[1] > 0.35)):
        chunks.append(cur); cur = []
for ci,ch in enumerate(chunks):
    end_ch = ch[-1][1] + 0.25
    if ci+1 < len(chunks): end_ch = min(end_ch if chunks[ci+1][0][3] != ch[0][3] else chunks[ci+1][0][0], chunks[ci+1][0][0])
    for wi,(s,e,w,k) in enumerate(ch):
        s0 = ch[0][0] if wi == 0 else s
        e0 = ch[wi+1][0] if wi+1 < len(ch) else end_ch
        if e0 <= s0: continue
        parts = []
        for wj,x in enumerate(ch):
            if wj == wi: parts.append(r"{\c" + RED2 + r"\fscx106\fscy106}" + x[2] + r"{\c&H00FFFFFF&\fscx100\fscy100}")
            else: parts.append(x[2])
        pop = r"{\fad(60,0)}" if wi == 0 else ""
        add(s0, e0, "Sub", pop + r"\h".join(parts), 1)

# ---- question cards
for s,e,c in p["cards"]:
    add(fix(s), fix(e), "Card", r"{\fad(150,200)}" + c, 2)

# piece start times (real)
piece_start = {}
for s,e,w,k in subs: piece_start.setdefault(k, s)
pend = {}
for s,e,w,k in subs: pend[k] = e

# ---- hook: title + pain meter
hook_end = piece_start[3] - 0.05
add(0, hook_end, "Kicker", r"{\fad(120,200)}DEPOIMENTO REAL", 3)
add(0, hook_end, "Title", r"{\fad(120,200)\fscx90\fscy90\t(0,250,\fscx100\fscy100)}4 ANOS COM\N{\c" + RED2 + r"}DOR CIÁTICA", 3)
w78 = [s for s,e,w,k in subs if k == 0 and w in ("7","8")]
zer = [s for s,e,w,k in subs if k == 2 and w.lower().startswith("zero")]
add(w78[0], zer[0], "Meter", r"{\fad(100,100)}DOR 7–8/10", 3)
add(zer[0], hook_end, "Meter", r"{\fad(80,150)\fscx70\fscy70\t(0,180,\fscx115\fscy115)\t(180,320,\fscx100\fscy100)}DOR 0/10", 3)

# ---- lower thirds
add(piece_start[3], piece_start[4] - 0.1, "Card", r"{\fad(150,200)}ISRAEL, 37 ANOS", 2)
add(piece_start[3] + 0.2, piece_start[4] - 0.1, "Name", r"{\fad(150,200)}Vendedor de granito", 2)
add(piece_start[7], piece_start[8] - 0.05, "Name", r"{\fad(150,200)}Lombociatalgia · dor ciática recorrente", 2)

# ---- end card (starts at BODY - 0.4 crossfade)
E0 = BODY - 0.4; E1 = E0 + 5.0
F = r"{\fad(300,0)}"
add(E0, E1, "E1", F + "@dr.viniciusamaral", 5)
add(E0 + 0.2, E1, "EKick", F + "MÉTODO CURE", 5)
add(E0 + 0.2, E1, "E1", r"{\fad(300,0)\p1\pos(90,590)\c" + RED + r"}m 0 0 l 90 0 90 10 0 10{\p0}", 5)
add(E0 + 0.4, E1, "EBig", F + r"De 4 anos de\Ndor ciática", 5)
add(E0 + 0.8, E1, "ESerif", r"{\fad(300,0)\fscx80\fscy80\t(0,300,\fscx100\fscy100)}a zero dor.", 5)
add(E0 + 1.1, E1, "ESmall", F + "Israel, 37 anos · paciente", 5)
add(E0 + 1.5, E1, "EBtn", F + "Agende sua avaliação  ·  link na bio  →", 5)

open(f"{D}/fx.ass", "w").write(hdr + "\n".join(ev) + "\n")
json.dump({"body": BODY, "end": E1, "slows": [(fix(x),fix(y)) for x,y in p["slows"]], "pieces": {k: [piece_start[k], pend[k]] for k in piece_start}}, open(f"{D}/dur.json", "w"))
print("body", BODY, "end", E1, "events", len(ev))
