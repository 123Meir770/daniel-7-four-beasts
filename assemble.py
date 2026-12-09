import json, subprocess
tl=json.load(open('timeline.json')); segs=tl['segs']; T=tl['total']
S={s['clip']:s for s in segs}
F='/usr/share/fonts/truetype/sand-box/google/Cinzel/Cinzel-VariableFont_wght.ttf'
inputs=[]; 
for s in segs: inputs+=['-i',f"seg/{s['clip']}.mp4"]
inputs+=['-i','audio/mix_final.wav']
fc=[]; prev='[0:v]'
for i in range(1,len(segs)):
    off=segs[i]['start']; out=f'[x{i}]'
    fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration=1:offset={off:.3f}{out}"); prev=out
def alpha(a,b): return f"if(lt(t\\,{a})\\,0\\,if(lt(t\\,{a+1})\\,t-{a}\\,if(lt(t\\,{b-1})\\,1\\,if(lt(t\\,{b})\\,{b}-t\\,0))))"
titles=[(2.5,9.0,'DANIEL  ·  CHAPTER VII','The Vision of the Four Beasts','center'),
 (S['c03_lion']['start']+4.5,S['c03_lion']['start']+11,'BABYLON','Nebuchadnezzar','low'),
 (S['c05_bear']['start']+9,S['c05_bear']['start']+16,'PERSIA & MEDIA','Cyrus  ·  Darius','low'),
 (S['c06_leopard']['start']+8,S['c06_leopard']['start']+16,'GREECE','Alexander the Great','low'),
 (S['c08_trample']['start']+6,S['c08_trample']['start']+15,'ROME  ·  EDOM','The Final Exile','low'),
 (S['c12_king']['start']+11,S['c12_king']['start']+18.3,'MELECH HAMOSHIACH','The King Moshiach','low'),
 (S['c13_dawn']['start']+7.5,T-0.8,'THE KINGDOM OF MOSHIACH','IS COMING','center')]
chain=[]
for a,b,m,sub,pos in titles:
    ym = '(h-text_h)/2-30' if pos=='center' else 'h*0.76'
    ys = '(h)/2+45' if pos=='center' else 'h*0.76+100'
    common=f"fontfile='{F}':fontcolor=0xF3E6C8:shadowcolor=black@0.8:shadowx=3:shadowy=3:borderw=3:bordercolor=0x1A1208@0.75:x=(w-text_w)/2"
    chain.append(f"drawtext={common}:text='{m}':fontsize=86:y={ym}:alpha='{alpha(a,b)}'")
    chain.append(f"drawtext={common}:text='{sub}':fontsize=40:y={ys}:alpha='{alpha(a+0.4,b)}'")
chain.append(f"fade=t=in:st=0:d=1.5,fade=t=out:st={T-2.5:.3f}:d=2.5,format=yuv420p")
fc.append(f"{prev}{','.join(chain)}[v]")
open('filter.txt','w').write(';\n'.join(fc))
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex_script','filter.txt','-map','[v]','-map',f'{len(segs)}:a',
 '-c:v','libx264','-preset','slow','-crf','18','-profile:v','high','-pix_fmt','yuv420p','-r','24','-c:a','aac','-b:a','256k','-t',f'{T:.3f}','-movflags','+faststart','daniel_four_beasts.mp4.part.mp4'],check=True)
import os; os.rename('daniel_four_beasts.mp4.part.mp4','daniel_four_beasts.mp4'); print('done')
