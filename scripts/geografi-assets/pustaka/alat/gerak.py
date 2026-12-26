"""Klip gerak Rocketbox FBX -> satu GLB kerangka per klip. blender -b --python gerak.py -- folder_keluaran klip.fbx ..."""
import bpy,sys,os
out,*fs=sys.argv[sys.argv.index('--')+1:]
for f in fs:
    n=os.path.basename(f).split('.')[0]
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30
    bpy.ops.import_scene.fbx(filepath=f)
    arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); act=arm.animation_data.action; act.name=n
    for o in list(bpy.data.objects):
        if o is not arm: bpy.data.objects.remove(o)
    a,b=act.frame_range; S.frame_start,S.frame_end=int(a),int(b)
    bpy.ops.export_scene.gltf(filepath=f'{out}/{n}.glb',export_format='GLB',export_animation_mode='ACTIVE_ACTIONS',export_force_sampling=True,export_yup=True,export_optimize_animation_size=True)
    print('KLIP',n,round((b-a)/30,2),'detik')
