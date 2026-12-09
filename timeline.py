import subprocess, json
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
clips=['c01_shore','c02_winds','c03_lion','c04_lion_stand','c05_bear','c06_leopard','c07_fourth','c08_trample','c09_horn','c10_thrones','c11_judgment','c12_king','c13_dawn']
V='bm_george'
segs=[];T=0.0
for i,c in enumerate(clips):
    cd=dur(f'clips/{c}.mp4'); nd=dur(f'voice/{V}_{i+1:02d}.wav')
    lead = 1.5 if i==0 else 0.4
    last = i==len(clips)-1
    L = max(cd-1, nd+lead+0.5) if not last else max(cd, nd+lead+4.0)
    Vlen = L if last else L+1
    segs.append(dict(clip=c,start=T,L=L,V=Vlen,cd=cd,nd=nd,vstart=T+lead,stretch=max(1.0,Vlen/(cd-0.05))))
    T+=L
json.dump(dict(total=T,segs=segs,voice=V),open('timeline.json','w'),indent=1)
for s in segs: print(f"{s['clip']:16s} start {s['start']:6.2f} L {s['L']:5.2f} clip {s['cd']:5.2f} nar {s['nd']:5.2f} stretch {s['stretch']:.2f}")
print('total',T)
