"""Bunyi buatan sendiri: dua mesin radial Wasp (jauh, dekat, dalam kabin, lintasan doppler), kepiting/udang, tombol ketik, bendera, kayu, api."""
import numpy as np, wave
from scipy.signal import butter,sosfilt
R=48000
def simpan(n,l,r=None,k=.8,halus=True):
    a=np.stack([l,l if r is None else r],1); a/=np.abs(a).max()/k
    if halus: q=int(.012*R); a[-q:]*=np.linspace(1,0,q)[:,None]; a[:48]*=np.linspace(0,1,48)[:,None]
    w=wave.open('media/'+n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes())
def pita(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x)
def rendah(x,a,o=2): return sosfilt(butter(o,a,'low',fs=R,output='sos'),x)
def waktu(d): return np.arange(int(d*R))/R
def mesin(ph,s):
    """Sembilan silinder bintang: tiap ledakan sedikit beda, diulang tiap dua putaran. ph = putaran mesin."""
    g=np.random.default_rng(s); amp=1+.35*g.standard_normal(9); of=g.normal(0,.05,9); c=ph/2*9; i=np.floor(c).astype(int)%9; u=c%1-.1-of[i]
    p=amp[i]*np.where(u>0,np.exp(-u*7)*np.sin(u*2*np.pi*1.6),0)
    b=ph*3%1; bil=np.exp(-((b-.5)/.10)**2)-.18   # tiga bilah baling
    return p,bil
def putar(t,rpm,s): return np.cumsum(rpm/60*(1+.004*np.sin(2*np.pi*.7*t+s)+.002*np.sin(2*np.pi*2.3*t+2*s)))/R
def dua(t,k=1.):
    g=np.random.default_rng(5); L=np.zeros(len(t)); K=np.zeros(len(t)); n=g.standard_normal(len(t))
    for s,rpm,pan in((1,1905.,.3),(2,1931.,.7)):
        ph=putar(t,rpm*k,s); p,b=mesin(ph,s); x=1.0*p+.55*rendah(b,420)+.34*pita(n,350,2600)*np.clip(b,0,1); L+=x*(1-pan); K+=x*pan
    return L,K
t=waktu(9.); L,K=dua(t); c=int(.5*R)
def ulang(x): y=x[:-c].copy(); f=np.linspace(0,1,c); y[:c]=x[:c]*f**.5+x[-c:]*(1-f)**.5; return y
ek=lambda x: x+.8*rendah(x,170)+.2*pita(x,900,2600)
simpan('mesin.wav',ulang(ek(rendah(L,3800))),ulang(ek(rendah(K,3800))),halus=False)
g=np.random.default_rng(2); r=pita(g.standard_normal(len(t)),700,1900)*(.5+.5*np.sin(2*np.pi*31.8*t))**4*.10
simpan('kabin.wav',ulang(rendah(L,520)+r+.05*pita(g.standard_normal(len(t)),200,900)),ulang(rendah(K,520)+r*.6+.05*pita(g.standard_normal(len(t)),200,900)),halus=False)
# Lintasan rendah: 62 m/dtk, jarak terdekat 22 m pada detik 1.55
def lintas(nama,v,h,t0,d,sisi):
    t=waktu(d); x=v*(t-t0); r=np.hypot(x,h); tau=t-r/340.; 
    L,K=np.zeros(len(t)),np.zeros(len(t)); T=waktu(d+3); a,b=dua(T); m=.5*(a+b); s=np.interp((tau+1.5)*R,np.arange(len(m)),m)
    A=h/r; hi=s-rendah(s,900); y=rendah(s,900)*A**.85+hi*A**1.6*1.5; pan=.5+.42*sisi*x/r
    w=pita(np.random.default_rng(4).standard_normal(len(t)),250,3200)*np.exp(-((t-t0-.10)/.30)**2)*.5
    L=(y+w)*np.sqrt(1-pan); K=(y+w)*np.sqrt(pan); f=np.clip((d-t)/.5,0,1); simpan(nama,L*f,K*f,.9)
lintas('lintas.wav',58,20,1.55,4.2,1); lintas('lintas-jauh.wav',55,90,2.4,5.0,-1)
# Cangkang udang beradu
t=waktu(.9); x=np.zeros(len(t)); g=np.random.default_rng(7)
for i in range(16): s=int(g.uniform(.02,.75)*R); d=waktu(.03); x[s:s+len(d)]+=g.uniform(.3,1)*np.exp(-d*230)*(np.sin(2*np.pi*g.uniform(2300,5200)*d)+.6*g.standard_normal(len(d)))
simpan('cangkang.wav',pita(x,900,9000))
# Tombol mesin tik
t=waktu(.16); g=np.random.default_rng(1); simpan('ketik.wav',pita(g.standard_normal(len(t)),900,6500)*np.exp(-t*75)+.6*np.sin(2*np.pi*185*t)*np.exp(-t*48)+.35*np.sin(2*np.pi*2350*t)*np.exp(-t*60))
# Bendera berkibar
t=waktu(2.4); g=np.random.default_rng(3); e=np.zeros(len(t))
for s in np.arange(.05,2.3,.17): s+=g.uniform(-.04,.04); e+=g.uniform(.4,1)*np.where(t>s,np.exp(-(t-s)*17),0)
simpan('bendera.wav',pita(g.standard_normal(len(t)),140,1500)*e,pita(g.standard_normal(len(t)),140,1500)*e)
# Tumbukan rendah, kayu perahu, api
t=waktu(1.3); simpan('dentum.wav',np.sin(2*np.pi*(44*t+26*(1-np.exp(-t*11))/11*3))*np.exp(-t*4.2)+.12*rendah(np.random.default_rng(6).standard_normal(len(t)),300)*np.exp(-t*14))
t=waktu(.4); simpan('kayu.wav',sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((172,1,26),(391,.6,38),(730,.35,55),(1240,.2,80))))
t=waktu(4.); g=np.random.default_rng(12); x=.22*rendah(g.standard_normal(len(t)),500)
for i in range(70): s=int(g.uniform(0,3.9)*R); d=waktu(.02); x[s:s+len(d)]+=g.random()**3*np.exp(-d*320)*g.standard_normal(len(d))*1.6
simpan('api.wav',x)
