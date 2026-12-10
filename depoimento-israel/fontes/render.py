import json, subprocess, os
D="/tmp/claude-0/s/203195588475/scratchpad"; p=json.load(open(f"{D}/plan.json"))
lst=[]
for i,(src,s,e,(z,cx,cy),f) in enumerate(p["cuts"]):
    W,H=2160,3840; w=int(W/z)//2*2; h=int(H/z)//2*2
    x=max(0,min(W-w,int(cx*W-w/2))); y=max(0,min(H-h,int(cy*H-h/2)))
    d=e-s; o=f"{D}/seg/{i:02d}.mp4"
    if f == 1.0 and os.path.exists(o) and os.environ.get("ONLYSLOW"): lst.append(f"file '{o}'"); continue
    vf=f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.10:brightness=0.01,unsharp=5:5:0.4,fps=30,format=yuv420p"
    af=f"highpass=f=80,afftdn=nf=-25,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04,aresample=48000"
    if f != 1.0:
        D2=d*f; n=int(D2*30)
        vf=(f"crop={w}:{h}:{x}:{y},scale=1216:2160:flags=lanczos,minterpolate=fps={30*f:g}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
            f"setpts={f}*PTS,fps=30,zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih*0.40-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
            f"eq=contrast=1.08:saturation=1.14:brightness=0.02:gamma_r=1.03:gamma_b=0.97,unsharp=5:5:0.4,format=yuv420p")
        af="volume=0,aresample=48000"; d_out=D2
    else: d_out=d
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{s:.3f}","-i",f"{D}/dl/{src}.mov","-t",f"{d:.3f}","-vf",vf,"-af",af,"-t",f"{d_out:.3f}",
        "-c:v","libx264","-preset","veryfast","-crf","17","-c:a","aac","-b:a","192k","-ac","2"]+(["-af",af.replace("volume=0","apad,volume=0")] if f!=1.0 else [])+[o],check=True)
    lst.append(f"file '{o}'")
open(f"{D}/seg/list.txt","w").write("\n".join(lst))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{D}/seg/list.txt","-c","copy",f"{D}/body.mp4"],check=True)
print("ok")
