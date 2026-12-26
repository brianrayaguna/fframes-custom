"""Rocketbox FBX -> GLB dengan klip gerak terpilih. blender -b --python alat/tokoh.py -- keluaran avatar.fbx klip:awal:akhir ...
Jalankan dari folder proyek. Berkas Rocketbox berada di sumber/rb (lihat unduh_rb.sh).
KULIT=r,g,b menggelapkan warna kulit, KEPALA=r,g,b menyamakan kepala, CELANA=1 mengganti celana olahraga."""
import bpy,sys,os,glob,tempfile
a=sys.argv[sys.argv.index('--')+1:]; out,av,clips=a[0],a[1],a[2:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30
bpy.ops.import_scene.fbx(filepath=av)
arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); mesh=[o for o in bpy.data.objects if o.type=='MESH']
for o in list(bpy.data.objects):
    if o.type=='EMPTY': bpy.data.objects.remove(o)
tex=os.path.join(os.path.dirname(av),'..','Textures'); tmp=tempfile.mkdtemp()+'/'
def img(p,size,data):
    i=bpy.data.images.load(p); i.scale(size,size)
    if not data and os.environ.get('KULIT'):
        import numpy as np
        k=[float(v) for v in os.environ['KULIT'].split(',')]; a=np.empty(size*size*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(-1,4); r,g,b=a[:,0],a[:,1],a[:,2]
        w=np.clip((r-b-.06)/.10,0,1)*np.clip((r-g-.015)/.05,0,1)*np.clip((g-b+.01)/.04,0,1); a[:,:3]*=1-w[:,None]*(1-np.array(k)); a[:,:3]*=np.array([float(v) for v in os.environ.get('KEPALA','1,1,1').split(',')]) if 'head' in p else 1
        if os.environ.get('CELANA') and 'body' in p:   # celana olahraga menjadi cawat kulit kayu
            y=np.arange(size)[:,None]/size; n=np.repeat(np.random.default_rng(3).random((1,size)),size,0)*.5+np.random.default_rng(4).random((size,size))*.2; m=((y>.855)&(y<.965)|np.zeros((size,size),bool)).ravel()
            q=np.array([.115,.075,.050])*(.65+n.ravel()[:,None]); a[:,:3]=np.where(m[:,None],q,a[:,:3])
        i.pixels.foreach_set(a.ravel()); i.update()
    q=tmp+os.path.basename(p)[:-4]+('.png' if 'opacity' in p else '.jpg'); i.file_format='PNG' if 'opacity' in p else 'JPEG'; i.filepath_raw=q; i.save()
    j=bpy.data.images.load(q)
    if data: j.colorspace_settings.name='Non-Color'
    return j
for m in {m for o in mesh for m in o.data.materials}:
    m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    b=nt.nodes.new('ShaderNodeBsdfPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=.62 if 'body' in m.name else .5
    c=glob.glob(f"{tex}/{m.name}_color*.tga"); n=glob.glob(f"{tex}/{m.name}_normal.tga")
    print("MAT",m.name,c,n)
    if c:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(c[0],1024,False); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if 'opacity' in m.name: nt.links.new(t.outputs[1],b.inputs['Alpha'])
    if n:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(n[0],1024,True); k=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t.outputs[0],k.inputs[1]); nt.links.new(k.outputs[0],b.inputs['Normal'])
arm.animation_data_clear(); arm.animation_data_create()
start=1
S.frame_end=1
names={b.name for b in arm.data.bones}
for c in clips:
    f,s,e=c.split(':'); s,e=int(s),int(e)
    p=glob.glob(f"sumber/rb/Animations/*/{f}.max.fbx")[0]; pre=set(bpy.data.objects); prea=set(bpy.data.actions)
    bpy.ops.import_scene.fbx(filepath=p)
    new=[o for o in set(bpy.data.objects)-pre]; src=next(o for o in new if o.type=='ARMATURE'); act=src.animation_data.action
    act.name=f; tr=arm.animation_data.nla_tracks.new(); tr.name=f
    L=act.frame_range[1]; e=min(e,int(L)); 
    st=tr.strips.new(f,1,act); st.action_frame_start=s; st.action_frame_end=e; st.name=f
    try: st.action_slot=act.slots[0]
    except Exception as x: print('slot',x)
    print("KLIP",f,L,s,e)
    for o in new: bpy.data.objects.remove(o)
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_animation_mode='NLA_TRACKS',export_force_sampling=True,export_image_format='AUTO',export_jpeg_quality=88,export_yup=True,export_apply=False,export_optimize_animation_size=True)
print("GLB",out,os.path.getsize(out)//1000)
