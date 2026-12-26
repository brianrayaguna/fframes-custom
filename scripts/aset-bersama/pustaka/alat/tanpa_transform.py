"""Buang KHR_texture_transform dari GLB. Skala dan geseran selain 1 dan 0 dipindahkan ke UV. python3 tanpa_transform.py model.glb ..."""
import sys,json,struct
def cari(o,L):
    if isinstance(o,dict):
        e=o.get('extensions',{}).pop('KHR_texture_transform',None)
        if e is not None: L.append((tuple(e.get('offset',(0,0))),tuple(e.get('scale',(1,1))),e.get('rotation',0)))
        elif 'index' in o: L.append(((0,0),(1,1),0))
        if o.get('extensions')=={}: o.pop('extensions')
        for v in o.values(): cari(v,L)
    elif isinstance(o,list):
        for v in o: cari(v,L)
for p in sys.argv[1:]:
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); r=bytearray(b[20+n:]); sudah={}
    for i,m in enumerate(j.get('materials',[])):
        L=[]; cari(m,L)
        if not L or set(L)=={((0,0),(1,1),0)}: continue
        assert len(set(L))==1 and L[0][2]==0,(p,m['name'],'transform berbeda per tekstur atau berputar',L)
        (ox,oy),(sx,sy),_=L[0]; print(p,m['name'],L[0])
        for q in (q for x in j['meshes'] for q in x['primitives'] if q.get('material')==i):
            k=q['attributes']['TEXCOORD_0']
            if k in sudah: assert sudah[k]==i; continue
            sudah[k]=i; a=j['accessors'][k]; v=j['bufferViews'][a['bufferView']]; assert a['componentType']==5126
            o=8+v.get('byteOffset',0)+a.get('byteOffset',0); t=v.get('byteStride',8)
            for c in range(a['count']):
                x,y=struct.unpack_from('<2f',r,o+c*t); struct.pack_into('<2f',r,o+c*t,x*sx+ox,y*sy+oy)
            a.pop('min',None); a.pop('max',None)
    for k in('extensionsRequired','extensionsUsed'):
        if k in j: j[k]=[x for x in j[k] if x!='KHR_texture_transform']; j[k] or j.pop(k)
    q=json.dumps(j,separators=(',',':')).encode(); q+=b' '*(-len(q)%4)
    open(p,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(q)+len(r))+struct.pack('<I4s',len(q),b'JSON')+q+r)
