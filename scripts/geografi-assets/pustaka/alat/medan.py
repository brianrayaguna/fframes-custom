"""Ambil elevasi (AWS Terrain Tiles, terrarium) dan citra (Sentinel-2 cloudless 2016, EOX) dalam Web Mercator.
pakai: medan.py nama barat selatan timur utara zoom_dem zoom_citra"""
import sys,io,math,os,time,urllib.request as u
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
Image.MAX_IMAGE_PIXELS=None
def px(lon,lat,z):
    n=256*2**z; s=math.sin(math.radians(lat))
    return ((lon+180)/360*n,(0.5-math.log((1+s)/(1-s))/(4*math.pi))*n)
def grab(url):
    for i in range(5):
        try: return Image.open(io.BytesIO(u.urlopen(u.Request(url,headers={"User-Agent":"map-fetch/1.0"}),timeout=40).read())).convert("RGB")
        except Exception as e:
            err=e; time.sleep(1+i)
    raise err
def mosaic(tmpl,b,z):
    x0,y1=px(b[0],b[1],z); x1,y0=px(b[2],b[3],z)
    tx=range(int(x0//256),int(x1//256)+1); ty=range(int(y0//256),int(y1//256)+1)
    im=Image.new("RGB",(len(tx)*256,len(ty)*256)); jobs=[(x,y) for x in tx for y in ty]
    with T(16) as p:
        for (x,y),t in zip(jobs,p.map(lambda q:grab(tmpl.format(z=z,x=q[0],y=q[1])),jobs)): im.paste(t,((x-tx[0])*256,(y-ty[0])*256))
    print(len(jobs),"ubin"); ox,oy=tx[0]*256,ty[0]*256
    return im.crop((round(x0-ox),round(y0-oy),round(x1-ox),round(y1-oy)))
n=sys.argv[1]; b=list(map(float,sys.argv[2:6])); zd,zi=int(sys.argv[6]),int(sys.argv[7])
os.makedirs("sumber/dem",exist_ok=True)
d=np.asarray(mosaic("https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png",b,zd)).astype(np.float32)
h=d[...,0]*256+d[...,1]+d[...,2]/256-32768
np.save(f"sumber/dem/{n}.npy",h); print(n,"dem",h.shape,h.min(),h.max())
im=mosaic("https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg",b,zi); im.save(f"sumber/dem/{n}.jpg",quality=95); print("citra",im.size)
