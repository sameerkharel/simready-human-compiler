
import bpy, math, os
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 16; sc.cycles.use_denoising = False
sc.render.resolution_x = 480; sc.render.resolution_y = 480; sc.render.image_settings.file_format = 'PNG'
w = bpy.data.worlds.new("Studio"); sc.world = w
if bpy.app.version < (5, 0, 0): w.use_nodes = True
bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg: bg.inputs['Color'].default_value = (0.86,0.89,0.94,1.0); bg.inputs['Strength'].default_value = 0.95
ld = bpy.data.lights.new("Sun", type='SUN'); ld.energy = 3.2; ld.angle = math.radians(4.0)
lo = bpy.data.objects.new("Sun", ld); bpy.context.collection.objects.link(lo)
lo.rotation_euler = (math.radians(42), math.radians(18), math.radians(-28))

bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0,0,-0.02))
fl = bpy.context.active_object; fl.scale = (12,12,0.04); bpy.ops.object.transform_apply(scale=True)
mf = bpy.data.materials.new("Fl"); mf.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.76,0.78,0.82,1.0); fl.data.materials.append(mf)

def import_actor(aid, xpos, frame=1):
    before = set(bpy.data.objects)
    bpy.ops.wm.usd_import(filepath=f"/content/simready_humans_v11/{aid}.usdz", import_guide=True, import_render=True, import_proxy=True)
    added = [o for o in bpy.data.objects if o not in before]
    for r in [o for o in added if o.parent is None]: r.location.x += xpos
    cols, bts = [], []
    for o in added:
        if o.type == 'MESH':
            if any(k in o.name for k in ("Pelvis","Torso","Head","Arm","Hand","Thigh","Shin","Foot")) and not any(k in o.name for k in ("BodySkin","Hardhat","HairCap","Eyes")):
                o.hide_render = True; cols.append(o)
            else:
                for p in o.data.polygons: p.use_smooth = True
                bts.append(o)
    return added, cols, bts

def cam(n, l, t, ln):
    cd = bpy.data.cameras.new(n); cd.lens = ln; co = bpy.data.objects.new(n, cd)
    bpy.context.collection.objects.link(co); co.location = Vector(l)
    co.rotation_euler = (Vector(t)-co.location).to_track_quat('-Z','Y').to_euler(); return co

os.makedirs("/content/simready_proof_v11", exist_ok=True)
all_cols, all_bts = [], []
for aid, xp in [("researcher_001",-1.05), ("worker_014",0.0), ("technician_099",1.10)]:
    _, cs, bs = import_actor(aid, xp)
    all_cols.extend(cs); all_bts.extend(bs)

# P1: Front Lineup (Seamless hems + Eyeballs + Hardhat Brims + Silver Reflective Stripes!)
sc.camera = cam("P1", (0.05,-3.85,1.10), (0.02,0,0.94), 45)
sc.render.filepath = "/content/simready_proof_v11/P1_front.png"; bpy.ops.render.render(write_still=True)

# P2: Close-Up Portrait of worker_014.usdz
sc.camera = cam("P2", (0.24,-1.20,1.56), (0.0,0,1.50), 62)
sc.render.filepath = "/content/simready_proof_v11/P2_closeup.png"; bpy.ops.render.render(write_still=True)

# P3: X-Ray Physics Colliders
mx = bpy.data.materials.new("XC"); mx.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.04,0.85,0.95,1.0); mx.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=0.82
mg = bpy.data.materials.new("GB"); mg.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.75,0.78,0.82,1.0); mg.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=0.22
for o in all_bts: o.data.materials.clear(); o.data.materials.append(mg)
for o in all_cols: o.hide_render = False; o.data.materials.clear(); o.data.materials.append(mx)
sc.camera = cam("P3", (0.05,-3.85,1.10), (0.02,0,0.94), 45)
sc.render.filepath = "/content/simready_proof_v11/P3_xray.png"; bpy.ops.render.render(write_still=True)

# P4: LIVE DEFORMING UsdSkelAnimation PROOF (Fresh scene -> import worker_014_animated.usdz -> jump to Frame 30!)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=16; sc.cycles.use_denoising=False
sc.render.resolution_x=480; sc.render.resolution_y=480; sc.render.image_settings.file_format='PNG'
w = bpy.data.worlds.new("W"); sc.world = w
if bpy.app.version < (5, 0, 0): w.use_nodes = True
bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg: bg.inputs['Color'].default_value=(0.86,0.89,0.94,1.0); bg.inputs['Strength'].default_value=0.95
ld = bpy.data.lights.new("S", type='SUN'); ld.energy=3.2; lo=bpy.data.objects.new("S",ld); bpy.context.collection.objects.link(lo); lo.rotation_euler=(math.radians(42),math.radians(18),math.radians(-28))
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0,0,-0.02))
fl = bpy.context.active_object; fl.scale=(12,12,0.04); bpy.ops.object.transform_apply(scale=True)
mf = bpy.data.materials.new("Fl"); mf.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.76,0.78,0.82,1.0); fl.data.materials.append(mf)
import_actor("worker_014_animated", 0.0)
sc.frame_set(30)
sc.camera = cam("P4", (1.25,-2.45,1.22), (0.0,0,0.95), 44)
sc.render.filepath = "/content/simready_proof_v11/P4_animated_usdskel.png"; bpy.ops.render.render(write_still=True)
print("✅ ALL 4 v1.1 PROOFS RENDERED!", flush=True)
