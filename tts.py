import sys, numpy as np, soundfile as sf
from kokoro import KPipeline
voice = sys.argv[1]
p = KPipeline(lang_code='b')
for line in open('script.txt'):
    n, text = line.strip().split('|', 1)
    text = text.replace('Moshiach', 'Mosheeakh').replace('HaMoshiach','Ha-Mosheeakh').replace('Melech','Melekh').replace('Rashi','Rahshee')
    chunks=[]
    for gs, ps, audio in p(text, voice=voice, speed=0.82):
        chunks.append(audio.numpy() if hasattr(audio,'numpy') else audio)
        chunks.append(np.zeros(int(24000*0.35),dtype=np.float32))
    sf.write(f'voice/{voice}_{n}.wav', np.concatenate(chunks), 24000)
    print(n, flush=True)
