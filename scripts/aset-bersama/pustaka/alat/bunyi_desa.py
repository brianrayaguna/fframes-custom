"""Bunyi buatan sendiri: malam di laguna (jangkrik, katak), gesekan padi, derit kayu, lumpur, korek, dan padam."""
import numpy as np, wave
from scipy.signal import butter,sosfilt
R=48000
def simpan(n,l,r=None):
    a=np.stack([l,l if r is None else r],1); a/=np.abs(a).max()/.8; k=int(.01*R); a[-k:]*=np.linspace(1,0,k)[:,None]; a[:48]*=np.linspace(0,1,48)[:,None]
    w=wave.open('media/'+n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes())
def pita(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def waktu(d): return np.arange(int(d*R))/R
# Malam: tiga jangkrik bernada beda dan katak yang bersahutan, 8 detik.
t=waktu(8); L=np.zeros(len(t)); K=np.zeros(len(t)); g=np.random.default_rng(3)
for f,laju,p,a in((4350,2.1,.2,.10),(4820,1.7,.8,.07),(5230,2.6,.55,.05)):
    e=(np.sin(2*np.pi*laju*t+f)>.1)*(.5+.5*np.sin(2*np.pi*31*t))**3; e=np.convolve(e,np.ones(300)/300,'same'); x=a*np.sin(2*np.pi*f*t)*e; L+=x*(1-p); K+=x*p
for i in range(26):
    s=int(g.uniform(0,7.5)*R); d=waktu(g.uniform(.09,.17)); f=g.choice([420,510,640,730])*g.uniform(.95,1.05); p=g.uniform(.1,.9)
    x=sum(np.sin(2*np.pi*f*h*d)/h for h in(1,2,3,4))*(.5+.5*np.sign(np.sin(2*np.pi*46*d)))*np.sin(np.pi*d/d[-1])**.6*g.uniform(.05,.13); x=pita(x,300,3200)
    L[s:s+len(x)]+=x*(1-p); K[s:s+len(x)]+=x*p
simpan('malam.wav',L,K)
def helai(s,d,n):
    g=np.random.default_rng(s); t=waktu(d); x=np.zeros(len(t))
    for i in g.integers(0,len(t)-2600,n): m=g.integers(500,2500); x[i:i+m]+=g.random()**2*np.sin(np.pi*np.arange(m)/m)*g.standard_normal(m)
    return pita(x,1800,9500)*np.sin(np.pi*np.clip(t/d,0,1))**.7
simpan('padi.wav',helai(1,2.2,900),helai(2,2.2,900))
def derit(s):
    g=np.random.default_rng(s); t=waktu(.9); f=150+70*np.sin(2*np.pi*1.1*t)+18*np.sin(2*np.pi*7*t); ph=np.cumsum(f)/R; k=(ph%1<np.gradient(ph)*1.01)*1.; x=k*(.6+.4*g.random(len(t)))
    return sum(a*pita(x,c*.93,c*1.07) for c,a in((430,1),(910,.8),(1650,.5),(2700,.25)))*np.sin(np.pi*t/.9)**.8
simpan('derit.wav',derit(1),derit(2))
g=np.random.default_rng(8); t=waktu(.55); x=pita(g.standard_normal(len(t)),120,900)*np.exp(-t*11)+.6*np.sin(2*np.pi*(95*t+60*np.exp(-t*18)))*np.exp(-t*9)
for i in range(7): s=int((.08+.05*i+g.uniform(0,.02))*R); d=waktu(.05); x[s:s+len(d)]+=.35*np.sin(2*np.pi*(300*d+3800*d*d))*np.sin(np.pi*d/.05)
simpan('lumpur.wav',x)
t=waktu(.6); x=pita(g.standard_normal(len(t)),1500,7000)*(np.exp(-t*30)+.35*np.exp(-((t-.12)/.09)**2))+.5*pita(g.standard_normal(len(t)),120,500)*np.exp(-((t-.16)/.10)**2)
simpan('nyala.wav',x)
t=waktu(.7); x=pita(g.standard_normal(len(t)),700,4200)*np.exp(-t*9)*np.clip(t/.02,0,1)+.5*np.sin(2*np.pi*(210*t-120*t*t))*np.exp(-t*8)
simpan('padam.wav',x)
