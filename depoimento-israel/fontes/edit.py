import json, wave, difflib, re, subprocess, os, numpy as np
D = "/tmp/claude-0/s/203195588475/scratchpad"
os.makedirs(f"{D}/seg", exist_ok=True)
SR = 16000
aud = {}
for n in "AB":
    w = wave.open(f"{D}/{n}.wav"); aud[n] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
words = {n: [x for s in json.load(open(f"{D}/{n}.json")) for x in s["words"]] for n in "AB"}

# (src, start, end, legenda, cartão no topo)
P = [
 ("B",121.20,123.80,"O nível de dor antes era de 7 a 8",None),
 ("B",124.66,126.70,"quando estava a dor mais aguda.",None),
 ("B",128.00,131.15,"Hoje não tem mais. Zero.",None),
 ("A",10.90,15.90,"Sou vendedor de granito e ajudo na produção da empresa.",None),
 ("A",24.75,29.25,"Quando eu cheguei aqui, eu estava sentindo dores constantes, toda semana,","COMO VOCÊ CHEGOU AQUI?"),
 ("A",30.45,32.10,"e estava me incomodando muito.",None),
 ("A",34.30,38.15,"Essas dores eram nas costas e na perna direita.","ONDE ERA A DOR?"),
 ("A",45.05,46.25,"Quatro anos.","HÁ QUANTO TEMPO?"),
 ("A",106.50,113.50,"Não chegou nesse ponto de não conseguir fazer, mas doía bastante. Às vezes procurava ficar um pouco deitado.","A DOR TE LIMITAVA?"),
 ("A",126.10,130.80,"Eu cheguei a tentar fazer só exercício, mais exercício físico mesmo, em academia.","O QUE VOCÊ JÁ TINHA TENTADO?"),
 ("A",131.90,133.15,"De medicamento.","E REMÉDIO?"),
 ("A",146.95,150.25,"Injeção, quando a dor estava mais aguda.","TOMOU INJEÇÃO?"),
 ("A",153.25,154.15,"Temporariamente.","RESOLVIA?"),
 ("A",186.85,192.95,"O que me surpreendeu no começo do tratamento foi o resultado rápido.","O QUE TE SURPREENDEU?"),
 ("A",193.25,197.60,"Achei que ia ser um resultado um pouco demorado, um pouco mais longo, mas foi rápido.",None),
 ("A",198.90,205.60,"Semanas consecutivas de tratamento já foi dando mais resultado e hoje a dor já está zero.",None),
 ("B",13.35,16.30,"Eu fiz essa mudança agora e não senti dor.","ESTA SEMANA: MUDANÇA DE CASA"),
 ("B",20.85,24.35,"Fazer mudança, a gente sempre carrega umas caixas, abaixa muito.",None),
 ("B",48.55,52.80,"A última mudança que eu fiz, aí sim, eu tive que ficar deitado mesmo.","E ANTES DO TRATAMENTO?"),
 ("B",208.70,218.45,"No começo a pessoa acha que é um tratamento caro, mas o que proporciona depois...","VALE O INVESTIMENTO?"),
 ("B",228.50,230.25,"Proporcional ao resultado.",None),
 ("B",154.50,160.50,"É pra procurar um profissional igual eu fiz, que com certeza vai agradecer.","O QUE VOCÊ DIRIA A QUEM SOFRE COM DOR?"),
]

def norm(t): return re.sub(r"[^\wà-ú]", "", t.lower())

def speech_spans(src, a, b, maxgap=0.40, keep=0.18):
    """split [a,b] into sub-spans, collapsing silences longer than maxgap"""
    x = aud[src][int(a*SR):int(b*SR)]
    hop = int(0.02*SR)
    rms = np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-12) for i in range(0, len(x)-hop, hop)])
    db = 20*np.log10(rms)
    thr = np.percentile(db, 95) - 28
    voiced = db > thr
    spans, i, n = [], 0, len(voiced)
    # find silent runs
    sil = []
    while i < n:
        if not voiced[i]:
            j = i
            while j < n and not voiced[j]: j += 1
            if (j-i)*0.02 > maxgap and i > 0 and j < n: sil.append((i*0.02, j*0.02))
            i = j
        else: i += 1
    cur = 0.0
    for s, e in sil:
        spans.append((a+cur, a+s+keep/2)); cur = e-keep/2
    spans.append((a+cur, b))
    out=[]
    for sp in spans:
        if out and (out[-1][1]-out[-1][0] < 0.4 or sp[1]-sp[0] < 0.4): out[-1]=(out[-1][0], sp[1])
        else: out.append(sp)
    return out

# zoom presets: (zoom, cx, cy)
Z = [(1.18,0.36,0.40),(1.42,0.33,0.36)]
cuts, subs, cards, slows = [], [], [], []
SF = 2.0
SLOW = {2:(130.98,131.88,(1.45,0.34,0.37)), 15:(1.45,2.75,(1.30,0.35,0.38)), 21:(160.45,161.75,(1.30,0.35,0.38))}
t = 0.0; zi = 0
for k,(src,a,b,text,card) in enumerate(P):
    sp = speech_spans(src,a,b)
    # map source time -> output time
    def m(ts, sp=sp, t0=t):
        acc = t0
        for s,e in sp:
            if ts < s: return acc
            if ts <= e: return acc + ts - s
            acc += e - s
        return acc
    start_out = t
    for s,e in sp:
        z = (1.55,0.34,0.36) if k < 3 and zi % 2 else Z[zi % 2]
        cuts.append((src,s,e,z,1.0)); zi += 1
        t += e - s
    # subtitle word timing via alignment with whisper words
    ww = [w for w in words[src] if w[0] >= a-0.2 and w[1] <= b+0.2]
    mine = text.split()
    sm = difflib.SequenceMatcher(None, [norm(w) for w in mine], [norm(w[2]) for w in ww])
    tm = [None]*len(mine)
    for blk in sm.get_matching_blocks():
        for q in range(blk.size): tm[blk.a+q] = (ww[blk.b+q][0], ww[blk.b+q][1])
    lo = max(a, ww[0][0]) if ww else a; hi = min(b, ww[-1][1]) if ww else b
    idx = [i for i,v in enumerate(tm) if v]
    for i in range(len(mine)):
        if tm[i]: continue
        prv = max([j for j in idx if j < i], default=None); nxt = min([j for j in idx if j > i], default=None)
        s0 = tm[prv][1] if prv is not None else lo; e0 = tm[nxt][0] if nxt is not None else hi
        cnt = (nxt if nxt is not None else len(mine)) - (prv if prv is not None else -1) - 1
        pos = i - (prv if prv is not None else -1) - 1
        d = (e0 - s0)/max(cnt,1); tm[i] = (s0+pos*d, s0+(pos+1)*d)
    for i,wd in enumerate(mine):
        s0, e0 = tm[i]; s0 = max(a, min(b, s0)); e0 = max(s0+0.05, min(b, e0))
        subs.append((m(s0), m(e0), wd, k))
    if card: cards.append((start_out, min(t, start_out+max(2.4, (t-start_out)*0.6)), card))
    if k in SLOW:
        ss, se, z = SLOW[k]
        slows.append((t, t + (se-ss)*SF)); cuts.append(("B", ss, se, z, SF)); t += (se-ss)*SF
TOTAL = t
json.dump({"cuts":cuts,"subs":subs,"cards":cards,"slows":slows,"total":TOTAL}, open(f"{D}/plan.json","w"), ensure_ascii=False, indent=0)
print("total", round(TOTAL,2), "cuts", len(cuts))
