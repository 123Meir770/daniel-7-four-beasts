import numpy as np, soundfile as sf
from kokoro import KPipeline
p = KPipeline(lang_code='b')
lines={'12':"And behold... with the clouds of heaven came one like a son of man. To him was given dominion, and glory, and a kingdom... an everlasting kingdom, that shall never pass away. This, [Rashi](/ɹˈɑːʃi/) teaches... is [Melech](/mˈɛlək/) [HaMoshiach](/hɑːməʃˈiːək/).",
 '13':"The four kingdoms have risen. Three have fallen. And the fourth... is trembling. And now... the kingdom of [Moshiach](/məʃˈiːək/)... is coming."}
for n,text in lines.items():
    chunks=[]
    for gs, ps, audio in p(text, voice='bm_george', speed=0.82):
        print(ps); chunks.append(audio.numpy()); chunks.append(np.zeros(int(24000*0.35),dtype=np.float32))
    sf.write(f'voice/bm_george_{n}.wav', np.concatenate(chunks), 24000)
