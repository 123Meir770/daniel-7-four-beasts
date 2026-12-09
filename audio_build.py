import json, numpy as np, soundfile as sf, subprocess
from scipy.signal import butter, sosfilt, resample_poly
tl=json.load(open('timeline.json')); SR=48000; N=int((tl['total']+0.5)*SR)
# --- narration track
nar=np.zeros(N,np.float32)
for i,s in enumerate(tl['segs']):
    a,sr=sf.read(f"voice/{tl['voice']}_{i+1:02d}.wav",dtype='float32')
    a=resample_poly(a,2,1).astype(np.float32)
    o=int(s['vstart']*SR); nar[o:o+len(a)]+=a[:N-o]
sf.write('audio/narration_raw.wav',nar,SR)
# --- music + sfx
rng=np.random.default_rng(7); t=np.arange(N)/SR
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def env(points):  # list of (time, level) piecewise linear
    ts,ls=zip(*points); return np.interp(t,ts,ls)
S={s['clip']:s['start'] for s in tl['segs']}; T=tl['total']
def saw(f,det=0.0): 
    ph=(f*(1+det))*t; return 2*(ph%1)-1
# dark drone D minor
dark=sum(saw(f,d) for f in (36.71,73.42,110.0,146.83) for d in (-0.003,0.003))
dark=lp(dark,320,4)*(0.6+0.4*np.sin(2*np.pi*0.05*t))
dissonant=lp(saw(77.78,0.002)+saw(155.56,-0.002)+saw(38.89),260,4)
# heavenly pad (judgment) - sines with vibrato
vib=1+0.004*np.sin(2*np.pi*5*t)
heav=sum(np.sin(2*np.pi*f*vib*t)*w for f,w in ((146.83,1),(220,0.8),(293.66,0.7),(349.23,0.5),(440,0.4),(587.33,0.25)))
# golden D major finale
gold=sum(np.sin(2*np.pi*f*vib*t)*w for f,w in ((73.42,1),(146.83,0.9),(185.0,0.7),(220,0.7),(293.66,0.6),(369.99,0.45),(440,0.4),(587.33,0.3),(739.99,0.15)))
gold+=0.3*lp(sum(saw(f) for f in (73.42,110,146.83,185)),900,2)
mus = 0.10*dark*env([(0,0),(3,1),(S['c10_thrones'],1),(S['c10_thrones']+3,0.35),(S['c12_king'],0.2),(S['c12_king']+3,0),(T,0)])
mus+= 0.10*dissonant*env([(0,0),(S['c07_fourth'],0),(S['c07_fourth']+2,1),(S['c10_thrones'],1),(S['c10_thrones']+2,0),(T,0)])
mus+= 0.045*heav*env([(0,0),(S['c10_thrones']-1,0),(S['c10_thrones']+3,1),(S['c12_king'],1),(S['c12_king']+3,0.3),(T,0)])
mus+= 0.05*gold*env([(0,0),(S['c12_king']-1,0),(S['c12_king']+4,0.8),(S['c13_dawn'],1),(T-4,1),(T,0)])
# timpani-like pulse under fourth beast
pulse=np.zeros(N)
for k in np.arange(S['c07_fourth'],S['c10_thrones']-1,1.6):
    i=int(k*SR); n=int(1.2*SR); tt=np.arange(n)/SR
    hit=np.sin(2*np.pi*(55*np.exp(-tt*2))*tt)*np.exp(-tt*4); pulse[i:i+n]+=hit[:N-i]
mus+=0.12*pulse
# booms at beast entrances & judgment
for name in ('c03_lion','c05_bear','c06_leopard','c07_fourth','c10_thrones','c12_king'):
    i=int((S[name]+0.6)*SR); n=int(4*SR); tt=np.arange(n)/SR
    f=30+60*np.exp(-tt*3); ph=2*np.pi*np.cumsum(f)/SR
    b=np.sin(ph)*np.exp(-tt*1.3)+0.5*lp(rng.standard_normal(n),200)*np.exp(-tt*3)
    mus[i:i+n]+=0.35*b[:N-i]
# waves: brown noise with swells
wn=lp(rng.standard_normal(N),900,2)+0.5*lp(rng.standard_normal(N),250,2)
swell=0.55+0.45*np.sin(2*np.pi*0.11*t)**2
waves=0.12*wn*swell*env([(0,0),(2,0.7),(S['c02_winds'],1.3),(S['c03_lion'],0.8),(S['c10_thrones'],0.6),(S['c10_thrones']+3,0),(S['c12_king'],0),(S['c12_king']+2,0.25),(T-3,0.2),(T,0)])
# wind howl for opening
wind=bp(rng.standard_normal(N),300,900)*(0.5+0.5*np.sin(2*np.pi*0.23*t+1))
waves+=0.06*wind*env([(0,0),(4,0.6),(S['c02_winds'],1.0),(S['c03_lion']+3,0),(T,0)])
# beast growls/roars
def roar(at,f0,length,gain):
    i=int(at*SR); n=int(length*SR); tt=np.arange(n)/SR
    e=np.minimum(tt/0.25,1)*np.exp(-np.maximum(tt-0.5,0)*1.6)
    am=0.6+0.4*np.sin(2*np.pi*(22+8*np.sin(2*np.pi*1.3*tt))*tt)
    x=bp(rng.standard_normal(n),f0,f0*3.5,2)*am*e
    x+=0.6*np.sin(2*np.pi*np.cumsum(f0*0.5*(1+0.15*np.sin(2*np.pi*0.7*tt)))/SR)*e*am
    mus[i:i+n]+=gain*x[:N-i]
roar(S['c03_lion']+0.8,180,2.8,0.35)
roar(S['c05_bear']+1.0,120,2.6,0.35)
roar(S['c06_leopard']+0.7,260,2.0,0.28)
roar(S['c07_fourth']+0.8,70,4.0,0.45)
roar(S['c08_trample']+0.5,60,3.0,0.35)
# fire rumble in judgment
fire=lp(rng.standard_normal(N),500)*(1+ (rng.random(N)>0.9993)*8)
mus+=0.05*lp(fire,1500)*env([(0,0),(S['c10_thrones'],0),(S['c10_thrones']+2,1),(S['c12_king'],1),(S['c12_king']+2,0),(T,0)])
mus+=waves
mus=np.tanh(mus*1.2)/1.2
fade=np.minimum(1,np.minimum(t/1.5,(T+0.5-t)/3.0)).clip(0,1)
sf.write('audio/music_sfx.wav',np.stack([mus*fade,mus*fade*0.98+0.0],1).astype(np.float32),SR)
print('ok', T)
