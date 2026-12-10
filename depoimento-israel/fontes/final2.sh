set -e
D=/tmp/claude-0/s/203195588475/scratchpad
B=$(python3 -c "import json;print(json.load(open('$D/dur.json'))['body'])")
E=$(python3 -c "import json;print(json.load(open('$D/dur.json'))['end'])")
OFF=$(python3 -c "print($B-0.4)")
ffmpeg -v error -y -i $D/body.mp4 -f lavfi -i "color=c=0xF3F2EF:s=1080x1920:r=30:d=5.4" -i $D/trilha_raw.wav \
 -filter_complex "[0:v]settb=AVTB,setpts=PTS-STARTPTS[v0];[1:v]format=yuv420p,settb=AVTB[v1];[v0][v1]xfade=transition=fade:duration=0.4:offset=$OFF,ass=$D/fx.ass,format=yuv420p[v];\
[0:a]aresample=48000,apad,atrim=0:$E,loudnorm=I=-16:TP=-2:LRA=7,asplit=2[voz][sc];\
[2:a]aresample=48000,atrim=0:$E,acompressor=threshold=-32dB:ratio=3:attack=50:release=500:makeup=6,loudnorm=I=-19:TP=-3:LRA=11,volume=1.0[mus];\
[mus][sc]sidechaincompress=threshold=0.03:ratio=3:attack=40:release=700:knee=4[musd];\
[voz][musd]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=10,afade=t=out:st=$(python3 -c "print($E-1.2)"):d=1.2[a]" \
 -map "[v]" -map "[a]" -t $E -c:v libx264 -preset medium -crf 18 -profile:v high -movflags +faststart -c:a aac -b:a 192k -ar 48000 $D/out2.mp4
