"""Bunyi buatan sendiri: sapuan dingin, ping alat, butir garam, dentum dalam."""
import numpy as np, wave
from scipy.signal import butter,sosfilt
R=48000; g=np.random.default_rng(5)
def simpan(n,l,r=None):
    a=np.stack([l,l if r is None else r],1); a/=np.abs(a).max()/.8; k=int(.01*R); a[-k:]*=np.linspace(1,0,k)[:,None]
    w=wave.open('media/'+n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes())
def pita(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
t=np.arange(int(1.9*R))/R; e=np.clip(t/.55,0,1)**2*np.exp(-np.maximum(t-.55,0)*2.6)
def kanal(s):
    r=np.random.default_rng(s); x=.55*pita(r.standard_normal(len(t)),180,900)*e+.30*pita(r.standard_normal(len(t)),4500,11000)*e*(.5+.5*np.sin(2*np.pi*13*t+s))
    for f in(2093,2637,3136,3951,5274): x+=.035*np.sin(2*np.pi*(f*(1+.0015*s))*t*(1-.012*t)+s)*np.exp(-np.maximum(t-.5,0)*3.2)*np.clip((t-.35)/.2,0,1)
    return x+.5*np.sin(2*np.pi*(70*t-9*t*t))*e
simpan('dingin.wav',kanal(1),kanal(2))
t=np.arange(int(1.1*R))/R; x=np.sin(2*np.pi*1240*t)*np.exp(-t*5.5)+.35*np.sin(2*np.pi*2480*t)*np.exp(-t*9)
for d,k in((.17,.35),(.36,.18)): n=int(d*R); x[n:]+=k*x[:-n]
simpan('ping.wav',x)
t=np.arange(int(1.6*R))/R; x=np.zeros(len(t)); 
for i in g.integers(0,len(t)-600,1500): x[i:i+500]+=g.random()*np.exp(-np.arange(500)/45)*g.standard_normal(500)
simpan('garam.wav',pita(x,2500,12000)*np.clip(t/.15,0,1)*np.clip((1.6-t)/.5,0,1))
t=np.arange(int(2.6*R))/R; x=np.sin(2*np.pi*(34*t+22*(1-np.exp(-t*5))/5))*np.exp(-t*1.7)+.12*pita(g.standard_normal(len(t)),50,260)*np.exp(-t*2.4)
simpan('dentum.wav',x*np.clip(t/.006,0,1))
