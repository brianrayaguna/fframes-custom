"""Ringankan model glTF. blender -b --python ringankan.py -- keluaran masukan.gltf rasio [nama-node]
Tanpa nama node, semua bagian dan letaknya dipertahankan. Rasio 1 hanya mengubah format."""
import bpy,sys
o,i,r,*n=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=i)
bola=bpy.data.objects.get('Icosphere')   # bentuk tulang dari pengimpor, bukan bagian model
if bola and any(x.type=='ARMATURE' for x in bpy.data.objects): bpy.data.objects.remove(bola)
L=[x for x in bpy.data.objects if x.type=='MESH']; print('ISI',[(x.name,len(x.data.polygons)) for x in L])
for x in L:
    if n and not any(x.name.startswith(q) for q in n): bpy.data.objects.remove(x); continue
    if n: x.location=(0,0,0)
    if float(r)>=1: continue
    m=x.modifiers.new('d','DECIMATE'); m.ratio=float(r)
bpy.ops.export_scene.gltf(filepath=o,export_format='GLB',export_apply=True,export_image_format='AUTO',export_jpeg_quality=85,export_yup=True)
print('GLB',o,[(x.name,tuple(round(v,1) for v in x.dimensions)) for x in bpy.data.objects if x.type=='MESH'])
