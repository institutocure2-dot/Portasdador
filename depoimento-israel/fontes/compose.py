import json, mido
D = "/tmp/claude-0/s/203195588475/scratchpad"
d = json.load(open(f"{D}/dur.json"))
pc = {int(k): v for k, v in d["pieces"].items()}
S1, S2, S3 = d["slows"]; END = d["end"]
ZERO = pc[2][1] - 0.45          # "Zero." moment
T_PAIN = pc[3][0] - 0.1
T_TURN = pc[13][0] - 0.15
T_TEMP_END = pc[12][1]
T_CLIMAX1 = S2[0]
T_PROOF = S2[1]
T_CLIMAX2 = S3[0]

CH = {  # bass, voicing
 "Am": (45, [57, 60, 64]), "F": (41, [57, 60, 65]), "Dm": (38, [57, 62, 65]), "E": (40, [56, 59, 64]),
 "C": (36, [55, 60, 64]), "G": (43, [55, 59, 62]), "Gsus": (43, [55, 60, 62]), "Fadd9": (41, [57, 60, 67]),
 "Am7": (45, [55, 60, 64]),
}
ev = []  # (time, type, ch, note/val, vel)
def note(t, dur, ch, n, v):
    ev.append((t, "on", ch, n, v)); ev.append((t + dur, "off", ch, n, 0))
def cc(t, ch, num, val): ev.append((t, "cc", ch, num, val))
def prog(ch, p): ev.append((0, "prog", ch, p, 0))
PIANO, STR, CELLO, CHOIR, TIMP, FX, STR2 = 0, 1, 2, 3, 4, 5, 6
prog(PIANO, 0); prog(STR, 49); prog(CELLO, 42); prog(CHOIR, 52); prog(TIMP, 47); prog(FX, 119); prog(STR2, 48)
for c in range(7): cc(0, c, 91, 90); cc(0, c, 93, 20); cc(0, c, 7, 100)
cc(0, CELLO, 7, 80); cc(0, CHOIR, 7, 70); cc(0, TIMP, 7, 90); cc(0, FX, 7, 70)

def section(t0, t1, chords, style, vel=50, melody=None):
    n = len(chords); bar = (t1 - t0) / n; beat = bar / 4
    for i, c in enumerate(chords):
        tb = t0 + i * bar; b, vo = CH[c]
        note(tb, bar * 0.98, PIANO, b, vel + 6)
        if style in ("sparse", "pulse", "build"): note(tb, bar * 0.98, PIANO, b + 12, vel)
        if style == "sparse":
            for k, nn in enumerate([vo[0] + 12, vo[1] + 12, vo[2] + 12, vo[1] + 12]):
                note(tb + k * beat, beat * 1.6, PIANO, nn, vel - 6)
        elif style in ("pulse", "build"):
            pat = [vo[0], vo[1], vo[2], vo[1] + 12, vo[2], vo[1], vo[0] + 12, vo[2]]
            for k, nn in enumerate(pat):
                v = vel - 4 + (int(12 * i / n) if style == "build" else 0) + (6 if k % 2 == 0 else 0)
                note(tb + k * beat / 2, beat * 0.9, PIANO, nn + 12, min(v, 110))
        if melody and i < len(melody):
            for (off, ln, nn) in melody[i]:
                note(tb + off * beat, ln * beat, PIANO, nn, vel + 18)
    return bar

def pad(t0, t1, chords, ch, base_vel, octave=0, ramp=None):
    n = len(chords); bar = (t1 - t0) / n
    for i, c in enumerate(chords):
        b, vo = CH[c]
        for nn in vo: note(t0 + i * bar, bar * 1.02, ch, nn + octave, base_vel)
    if ramp:
        a, z = ramp; steps = 30
        for s in range(steps + 1): cc(t0 + (t1 - t0) * s / steps, ch, 11, int(a + (z - a) * s / steps))

# --- 1. HOOK: soft arpeggio, opening to C at "Zero"
section(0, ZERO, ["Am", "F"], "sparse", vel=44)
pad(0, ZERO, ["Am", "F"], STR, 45, ramp=(40, 75))
note(ZERO - 1.2, 1.2, FX, 60, 55)                      # reverse cymbal into "Zero"
note(ZERO, T_PAIN - ZERO + 0.5, TIMP, 36, 70)
for nn in [48, 55, 60, 64, 67, 72, 76]: note(ZERO + 0.05 * (nn - 48) / 4, T_PAIN - ZERO + 0.6, PIANO, nn, 62)
pad(ZERO, T_PAIN + 0.4, ["C"], STR, 70, ramp=(90, 40))
pad(ZERO, T_PAIN + 0.4, ["C"], CHOIR, 50, octave=12)

# --- 2. PAIN: melancholic minor, stops on E (tension) at "Temporariamente"
pain = ["Am", "F", "Dm", "E", "Am", "F", "Dm", "E", "Am7", "Fadd9"]
mel_p = [[(0, 2, 76), (2, 2, 72)], [(0, 3, 72)], [(0, 2, 74), (2, 2, 77)], [(0, 4, 76)],
         [(0, 2, 76), (2, 1, 74), (3, 1, 72)], [(0, 3, 69)], [(0, 2, 74), (2, 2, 72)], [(0, 4, 71)], [], []]
section(T_PAIN, T_TEMP_END - 0.2, pain[:8], "sparse", vel=42, melody=mel_p)
pad(T_PAIN, T_TEMP_END - 0.2, pain[:8], CELLO, 46, octave=-12, ramp=(55, 85))
note(T_TEMP_END - 0.2, T_TURN - T_TEMP_END + 1.2, PIANO, 40, 50); note(T_TEMP_END - 0.2, T_TURN - T_TEMP_END + 1.2, PIANO, 64, 44)

# --- 3. TURN: build F G Am F G -> crescendo, timpani roll, reverse cymbal
turn = ["F", "G", "Am", "F", "Gsus"]
section(T_TURN, T_CLIMAX1, turn, "build", vel=46)
pad(T_TURN, T_CLIMAX1, turn, STR, 60, ramp=(35, 120))
pad(T_TURN, T_CLIMAX1, turn, CELLO, 55, octave=-12, ramp=(50, 110))
bar = (T_CLIMAX1 - T_TURN) / len(turn)
t = T_CLIMAX1 - bar
while t < T_CLIMAX1 - 0.05:
    note(t, 0.1, TIMP, 41, int(40 + 70 * (t - (T_CLIMAX1 - bar)) / bar)); t += 0.11
note(T_CLIMAX1 - 2.0, 2.0, FX, 60, 75)

# --- 4. CLIMAX 1 (slow motion): big C major
L1 = T_PROOF - T_CLIMAX1
note(T_CLIMAX1, 1.5, TIMP, 36, 115)
for nn in [36, 48, 55, 60, 64, 67, 72, 76, 79]: note(T_CLIMAX1, L1 + 0.6, PIANO, nn, 88)
pad(T_CLIMAX1, T_PROOF + 0.3, ["C"], STR, 100, ramp=(120, 95))
pad(T_CLIMAX1, T_PROOF + 0.3, ["C"], CHOIR, 85, octave=12)
pad(T_CLIMAX1, T_PROOF + 0.3, ["C"], STR2, 90, octave=-12)

# --- 5. PROOF: uplifting I-V-vi-IV pulse with melody
proof = ["C", "G", "Am", "F"] * 2
mel = [[(0, 2, 76), (2, 1, 74), (3, 1, 72)], [(0, 2, 74), (2, 1, 71), (3, 1, 74)], [(0, 2, 72), (2, 1, 71), (3, 1, 69)], [(0, 3, 69), (3, 1, 72)],
       [(0, 2, 76), (2, 1, 79), (3, 1, 76)], [(0, 2, 74), (2, 2, 79)], [(0, 2, 76), (2, 1, 74), (3, 1, 72)], [(0, 4, 74)]]
section(T_PROOF, T_CLIMAX2 - 0.1, proof, "pulse", vel=50, melody=mel)
pad(T_PROOF, T_CLIMAX2 - 0.1, proof, STR, 62, ramp=(80, 105))
pad(T_PROOF, T_CLIMAX2 - 0.1, proof, CELLO, 55, octave=-12, ramp=(70, 95))
note(T_CLIMAX2 - 1.8, 1.8, FX, 60, 70)

# --- 6. CLIMAX 2 + end card: F -> G -> C resolve, ring out
note(T_CLIMAX2, 1.5, TIMP, 41, 110)
fin = [("F", T_CLIMAX2, S3[1]), ("G", S3[1], S3[1] + 1.6), ("C", S3[1] + 1.6, END + 0.5)]
for c, a, b in fin:
    bb, vo = CH[c]
    for nn in [bb - 12, bb] + [x + 12 for x in vo] + [vo[2] + 24]: note(a, b - a, PIANO, nn, 84)
    pad(a, b, [c], STR, 100); pad(a, b, [c], CHOIR, 80, octave=12); pad(a, b, [c], STR2, 85, octave=-12)
note(S3[1] + 1.6, 2.0, TIMP, 36, 105)
for s in range(21): cc(END - 2.2 + 2.2 * s / 20, STR, 11, int(110 * (1 - s / 20)))

mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
tr.append(mido.MetaMessage("set_tempo", tempo=1000000))
order = {"prog": 0, "cc": 1, "off": 2, "on": 3}
ev.sort(key=lambda e: (e[0], order[e[1]]))
last = 0
for t, typ, ch, a, v in ev:
    tick = int(round(max(t, 0) * 480)); dt = tick - last; last = tick
    if typ == "on": m = mido.Message("note_on", channel=ch, note=a, velocity=max(1, min(127, v)), time=dt)
    elif typ == "off": m = mido.Message("note_off", channel=ch, note=a, velocity=0, time=dt)
    elif typ == "cc": m = mido.Message("control_change", channel=ch, control=a, value=max(0, min(127, v)), time=dt)
    else: m = mido.Message("program_change", channel=ch, program=a, time=dt)
    tr.append(m)
mid.save(f"{D}/trilha.mid")
print("ok", len(ev), "zero", round(ZERO, 2), "turn", round(T_TURN, 2), "c1", round(T_CLIMAX1, 2), "c2", round(T_CLIMAX2, 2), "end", round(END, 2))
