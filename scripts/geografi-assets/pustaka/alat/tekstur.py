"""Bangun tekstur untuk pustaka Geografi. Jalankan dari projects/geografi-assets:
.venv/bin/python ../../scripts/geografi-assets/pustaka/alat/tekstur.py FOLDER_HASIL [nama ...]
Tanpa nama, semua tekstur dibuat. `bumi` dan `dekat` memakai NASA Blue Marble dan Natural Earth;
tekstur lain dibuat dari derau."""
import os, sys, numpy as np, shapefile, rasterio as rio
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from rasterio.enums import Resampling
from rasterio.features import rasterize
from rasterio.transform import from_bounds
from rasterio.windows import Window
from scipy.ndimage import gaussian_filter as G, map_coordinates
OUT=os.path.join(sys.argv[1],"") if len(sys.argv)>1 else ""
def world(w,h):
    lon=(np.arange(w)+.5)/w*360-180; lat=90-(np.arange(h)+.5)/h*180
    return np.meshgrid(lon,lat)
def sph(lon,lat):
    a,b=np.radians(lon),np.radians(lat)
    return np.stack([np.cos(b)*np.cos(a),np.sin(b),np.cos(b)*np.sin(a)])
_g=np.random.default_rng(7).random((64,64,64),dtype="f4")
def noise(p,octs=6,f=3.,gain=.52):
    s=0;a=1;t=0
    for i in range(octs):
        q=(p*f+17.3*i).reshape(3,-1).astype("f4")
        s=s+a*map_coordinates(_g,q,order=1,mode="grid-wrap").reshape(p.shape[1:]); t+=a; a*=gain; f*=2.03
    return s/t
def save(a,n,**k): Image.fromarray((np.clip(a,0,1)*255).astype("u1")).save(OUT+n,**k)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): return np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]
def base(tag,b,w,h):
    x0,s,e,n=b
    with rio.open("maps/blue-marble/world.topo.bathy.200408.3x21600x10800.jpg") as src:
        a=src.read(window=Window((x0+180)*60,(90-n)*60,(e-x0)*60,(n-s)*60),out_shape=(3,h,w),resampling=Resampling.average).transpose(1,2,0).astype("f4")/255
    with shapefile.Reader("maps/natural-earth/ne_10m_land.zip") as r:
        land=rasterize([(q.__geo_interface__,1) for q in r.shapes()],out_shape=(h,w),transform=from_bounds(*b,w,h),dtype="uint8").astype("f4")
    k=w/(e-x0)/60; land=G(land,.7)[...,None]; lum=a.mean(2)
    sea=mix([.0,.15,.22],[.16,.50,.54],np.clip((lum-.05)/.30,0,1))
    coast=G(land[...,0],3*k+.6)[...,None]; sea=sea+(1-land)*coast*np.array([.12,.24,.22])
    l=np.clip(a*1.3+.03,0,1); m=l.mean(2,keepdims=True); l=np.clip(m+(l-m)*1.22,0,1)
    save(sea*(1-land)+l*land,tag+".jpg",quality=93,subsampling=0)
    if tag=="bumi": # G=kasar: laut mengilap, daratan kusam
        rough=np.zeros((h//4,w//4,3)); L=np.asarray(Image.fromarray((land[...,0]*255).astype("u1")).resize((w//4,h//4)))/255
        rough[...,1]=.42+.55*L; save(rough,"kasar.png")
def bumi(): base("bumi",(-180,-90,180,90),8192,4096)
def dekat(): base("dekat",(60,-30,160,24),6000,3240)
def awan():
    lon,lat=world(4096,2048); p=sph(lon,lat); w=np.stack([noise(p+k,4,2.5) for k in (1,5,9)])-.5
    n=noise(p+w*.55,7,4.2,.58); band=.05*np.cos(np.radians(lat*6)); a=ss(.50,.74,n+band)
    fine=noise(p*1.0+w*1.3,4,34.,.6); a=np.clip(a*(.55+.9*fine),0,1)**1.15
    save(np.dstack([np.ones(a.shape+(3,))*[.97,.985,1.],a*.92]),"awan.png",compress_level=3)
    save(np.dstack([np.zeros(a.shape+(3,))+[0,.05,.09],G(a,2.5)*.5]),"awan-bayang.png",compress_level=3)
def isi(): # penampang bumi, kutub: baris=sudut lintang -90..90, kolom=jari-jari
    h,w=2048,1536; r,a=np.meshgrid((np.arange(w)+.5)/w,((np.arange(h)+.5)/h-.5)*np.pi)
    p=np.stack([r*np.cos(a),r*np.sin(a),0*r+.3]); q=noise(p,4,5.)-.5; n=noise(p+np.stack([q,-q,q])*.35,6,9.,.55); f=noise(p,4,60.)
    c=np.interp(r.ravel(),[0,.19,.193,.40,.54,.547,.75,.895,.9,.97,.975,1.],range(12)).reshape(r.shape)
    C=np.array([[1.,.97,.80],[1.,.90,.58],[1.,.70,.20],[1.,.55,.10],[.93,.36,.05],[.70,.17,.06],[.63,.15,.07],[.72,.23,.10],[.50,.15,.09],[.38,.12,.09],[.30,.21,.16],[.24,.18,.15]])
    c=np.stack([np.interp(c,range(12),C[:,i]) for i in range(3)],-1)
    e=noise(p+np.stack([q,-q,q])*.7+5,6,14.,.58); cr=ridge(e,.045); hot=ss(.95,.5,r)*ss(.18,.24,r)
    k=.50+.95*n+.40*(f-.5)-.25*ss(.90,.93,r)*(noise(p,4,80.)-.3)
    line=sum(np.exp(-((r-b)/.0022)**2) for b in (.545,.75,.897,.972)); c=c*k[...,None]+(cr*hot*.42)[...,None]*np.array([1.,.55,.12])
    save(c*(1-.45*np.clip(line,0,1))[...,None],"isi.jpg",quality=94)
def dalam(): # irisan di bawah dasar laut, 2048x4096
    h,w=4096,2048; x,y=np.meshgrid(np.arange(w)/w,np.arange(h)/w); p=np.stack([x,y,0*x+.4])
    q=noise(p,4,4.)-.5; n=noise(p+np.stack([q,q*.4,q])*.5,6,7.,.55); s=noise(np.stack([x*2+q*.3,y*22+q*2.2,0*x]),5,3.,.6); g=noise(p,4,90.)
    v=y/2+(q*.05); lv=[0,.02,.05,.13,.14,.32,.34,.65,1.]
    C=np.array([[.72,.60,.42],[.58,.45,.30],[.36,.27,.22],[.27,.20,.19],[.38,.16,.12],[.46,.15,.09],[.55,.16,.08],[.66,.20,.08],[.80,.28,.08]])
    c=np.stack([np.interp(v,lv,C[:,i]) for i in range(3)],-1); rock=np.clip(1-v/.2,0,1)
    k=(.6+.8*n)*(1-rock)+(.45+1.1*s)*rock+.3*(g-.5)*(.4+rock); save(c*k[...,None],"dalam.jpg",quality=93)
def riak(): # peta normal riak yang bisa diulang
    n=1024; rng=np.random.default_rng(3); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f,f); k=np.hypot(fx,fy)+1e-6
    amp=np.where((k>3)&(k<170),k**-1.75,0)*(.35+np.abs(fy)/k); z=np.fft.ifft2(np.fft.fft2(rng.standard_normal((n,n)))*amp).real; z/=z.std()
    gx=(np.roll(z,-1,1)-np.roll(z,1,1))*7; gy=(np.roll(z,-1,0)-np.roll(z,1,0))*7; m=np.sqrt(gx**2+gy**2+1)
    save(np.dstack([-gx/m,gy/m,1/m])*.5+.5,"riak.png")
def ridge(n,w): return np.clip(1-np.abs(n-.5)/w,0,1)
def normal(z,k,name):
    gx=(np.roll(z,-1,1)-np.roll(z,1,1))*k; gy=(np.roll(z,-1,0)-np.roll(z,1,0))*k; m=np.sqrt(gx**2+gy**2+1)
    save(np.dstack([-gx/m,gy/m,1/m])*.5+.5,name)
def lava(): # kerak gelap, celah menyala, bergolak
    p=sph(*world(2048,1024)); w=np.stack([noise(p+k,4,3.) for k in (1,5,9)])-.5
    a=noise(p+w*.9,6,4.,.55); b=noise(p+w*.6+3,5,9.,.55); c=np.maximum(ridge(a,.075),.75*ridge(b,.06)); heat=ss(.38,.66,noise(p+w*.5+7,4,2.4))
    k=np.clip(c**1.3+heat*.62,0,1); f=noise(p,4,40.,.6)
    crust=mix([.20,.045,.02],[.52,.14,.04],np.clip(a*1.5-.3,0,1))*(.6+.8*f[...,None])
    hot=mix([.95,.30,.03],[1.,.86,.42],k**2.2)
    save(crust*(1-k[...,None])+hot*k[...,None],"lava.jpg",quality=93); save(hot*(k**1.6)[...,None],"lava-nyala.jpg",quality=92)
    normal(G(a*.8+f*.35-k*.25,1.),16,"lava-normal.png")
def batu(): # batuan padat berbutir logam
    p=sph(*world(2048,1024)); w=np.stack([noise(p+k,4,4.) for k in (2,6,8)])-.5
    a=noise(p+w*.5,7,5.,.62); f=noise(p,4,48.,.6); cr=ridge(noise(p+w*.8+4,5,6.),.03); fl=ss(.66,.74,noise(p+11,3,70.))
    c=mix([.10,.085,.10],[.40,.34,.35],np.clip(a*1.7-.35,0,1))*(.65+.7*f[...,None])*(1-.7*cr[...,None])
    save(c+fl[...,None]*np.array([.42,.33,.22]),"batu.jpg",quality=93); normal(G(a*1.3+f*.4-cr*.35,.8),20,"batu-normal.png")
def air(): # warna laut dengan jala buih, bisa diulang
    n=1024; rng=np.random.default_rng(11); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f,f); k=np.hypot(fx,fy)+1e-6
    def z(lo,hi,pw,s):
        q=np.fft.ifft2(np.fft.fft2(rng.standard_normal((n,n)))*np.where((k>lo)&(k<hi),k**pw,0)).real; return q/q.std()
    y,x=np.mgrid[0:n,0:n]; u=z(1,9,-1.2,0)*16; v=z(1,9,-1.2,0)*16
    W=lambda a: map_coordinates(a,[y+v,x+u],order=1,mode="grid-wrap")
    lace=np.maximum(np.clip(1-np.abs(W(z(4,16,-.6,0)))/.13,0,1),.7*np.clip(1-np.abs(W(z(9,34,-.6,0)))/.12,0,1))
    patch=ss(.35,1.7,z(1,7,-.8,0)); foam=np.clip(lace*patch*(.75+.35*z(30,200,-.4,0)),0,1)
    t=np.clip(.5+.22*z(1,24,-1.,0)+.10*z(20,200,-.8,0),0,1)
    c=mix([.015,.27,.38],[.12,.66,.70],t); save(c*(1-foam[...,None]*.85)+np.array([.93,1.,1.])*foam[...,None]*.85,"air.jpg",quality=94)
def lambung(): # pelat, las, karat; dikalikan dengan warna cat
    h,w=1024,2048; x,y=np.meshgrid(np.arange(w)/w,np.arange(h)/h); p=np.stack([x*4,y*2,0*x+.7]); n=noise(p,6,3.); st=noise(np.stack([x*60,y*1.6,0*x]),4,2.)
    row=np.floor(y*7); seam=np.maximum(np.abs((y*7)%1-.5)>.485,np.abs((x*9+.5*(row%2))%1-.5)>.4945)
    plate=.94+.10*(np.sin(np.floor(x*9+.5*(row%2))*12.9+row*78.2)*.5)
    rust=ss(.60,.80,st)*ss(.45,.65,n)*ss(.0,.7,y)
    c=(plate*(1-.28*G(seam.astype("f4"),.8))*(.90+.18*n))[...,None]*np.ones(3); save(c*(1-rust[...,None]*.7)+np.array([.62,.33,.18])*rust[...,None]*.7,"lambung.jpg",quality=92)
J=dict(lava=lava,batu=batu,air=air,lambung=lambung,bumi=bumi,dekat=dekat,awan=awan,isi=isi,dalam=dalam,riak=riak)
if __name__=="__main__":
    if not OUT: sys.exit(__doc__)
    os.makedirs(OUT,exist_ok=True); Image.MAX_IMAGE_PIXELS=None
    with ProcessPoolExecutor(4) as p: [f.result() for f in [p.submit(J[n]) for n in (sys.argv[2:] or J)]]
