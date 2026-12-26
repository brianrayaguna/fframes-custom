"""Pindaian karang Smithsonian -> GLB ringan. blender -b --python pindaian.py -- keluaran masukan segitiga [potong_dasar]"""
import bpy,sys
from mathutils import Vector
o,i,n,*pt=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=i)
m=[x for x in bpy.data.objects if x.type=='MESH']
for x in m: x.select_set(True)
bpy.context.view_layer.objects.active=m[0]
if len(m)>1: bpy.ops.object.join()
a=bpy.context.view_layer.objects.active; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply()
if pt:  # buang tatakan museum
    zs=[q.co.z for q in a.data.vertices]; zc=min(zs)+(max(zs)-min(zs))*float(pt[0]); import bmesh
    b=bmesh.new(); b.from_mesh(a.data); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,zc),plane_no=(0,0,1),clear_inner=True); b.to_mesh(a.data); a.data.update()
    k=[a.matrix_world@q.co for q in a.data.vertices]; a.bound_box
t=len(a.data.polygons)
if t>int(n):
    d=a.modifiers.new('d','DECIMATE'); d.ratio=int(n)/t; bpy.ops.object.modifier_apply(modifier='d')
v=[q.co for q in a.data.vertices]; lo=Vector([min(c[k] for c in v) for k in range(3)]); hi=Vector([max(c[k] for c in v) for k in range(3)]); s=1/max(hi-lo); c=(lo+hi)/2
for q in a.data.vertices: q.co=Vector(((q.co.x-c.x)*s,(q.co.y-c.y)*s,(q.co.z-lo.z)*s))
for im in bpy.data.images:
    if im.size[0]>1024: im.scale(1024,1024)
for x in list(bpy.data.objects):
    if x is not a: bpy.data.objects.remove(x)
bpy.ops.export_scene.gltf(filepath=o,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=88); print('GLB',o,t,len(a.data.polygons),[im.name for im in bpy.data.images],tuple(hi-lo))
