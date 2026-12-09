import json, subprocess, os
tl=json.load(open('timeline.json'))
for s in tl['segs']:
    out=f"seg/{s['clip']}.mp4"
    if os.path.exists(out): continue
    st=s['stretch']
    vf=f"scale=1964:1080:flags=lanczos,crop=1920:1080,setpts={st:.4f}*PTS"
    if st>1.1: vf+=",minterpolate=fps=24:mi_mode=blend"
    vf+=",fps=24,eq=contrast=1.04:saturation=1.05,format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-i',f"clips/{s['clip']}.mp4",'-an','-vf',vf,'-t',f"{s['V']:.3f}",'-c:v','libx264','-preset','medium','-crf','16',out+'.tmp.mp4'],check=True)
    os.rename(out+'.tmp.mp4',out); print(out,flush=True)
