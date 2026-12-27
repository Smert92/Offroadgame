# Blender > Scripting > Open > Run Script. Ozgun bir SUV govdesi uretip suv.glb kaydeder.
# Tekerlek yok: oyunun donen tekerlekleri kullanilir. Onu -Y yonunde.
import bpy, math, os

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

def mat(name, rgb, metal=0.0, rough=0.5, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if emit:
        key = 'Emission Color' if 'Emission Color' in b.inputs else 'Emission'
        b.inputs[key].default_value = (*rgb, 1)
        if 'Emission Strength' in b.inputs:
            b.inputs['Emission Strength'].default_value = emit
    return m

paint = mat('Boya', (0.03, 0.09, 0.3), 0.6, 0.3)   # oyunda arac rengine boyanir
black = mat('Plastik', (0.012, 0.012, 0.014), 0, 0.6)
glass = mat('Cam', (0.02, 0.035, 0.05), 0.2, 0.05)
chrome = mat('Krom', (0.6, 0.62, 0.65), 1, 0.2)
white = mat('Far', (1, 0.95, 0.8), 0, 0.2, 2)
red = mat('Stop', (0.6, 0.01, 0.01), 0, 0.3, 1)

def finish(o, m, bevel):
    o.data.materials.append(m)
    if bevel:
        b = o.modifiers.new('yuvarla', 'BEVEL')
        b.width = bevel
        b.segments = 4
        b.limit_method = 'ANGLE'
    for p in o.data.polygons:
        p.use_smooth = True
    o.modifiers.new('normal', 'WEIGHTED_NORMAL').keep_sharp = True
    return o

def prism(name, profile, half, m, bevel=0.08):
    # profile: (y, z, genislik_carpani) noktalari
    n = len(profile)
    v = [(-half * k, y, z) for y, z, k in profile] + [(half * k, y, z) for y, z, k in profile]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    f += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    o.select_set(False)
    return finish(o, m, bevel)

def box(size, pos, m, bevel=0.03, tilt=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    o = bpy.context.object
    o.scale = size
    o.rotation_euler.x = tilt
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, m, bevel)

def arch(yc, radius=0.78, zc=-0.05, k=1.0):
    a0 = math.asin(-zc / radius)
    pts = []
    for i in range(13):
        a = math.pi - a0 - (math.pi - 2 * a0) * i / 12
        pts.append((yc + radius * math.cos(a), zc + radius * math.sin(a), k))
    return pts

# ana govde: burun -Y
body = [(-2.28, 0.12, 0.9)] + [(-2.3, 0.0, 0.9)] + arch(-1.52) + arch(1.52)
body += [(2.3, 0.0, 0.92), (2.33, 0.6, 0.92), (2.24, 0.93, 0.93),
         (0.9, 0.98, 1.0), (-1.0, 0.96, 1.0), (-1.9, 0.87, 0.95),
         (-2.22, 0.72, 0.89), (-2.32, 0.45, 0.88)]
prism('govde', body, 1.0, paint, 0.1)

# cam kabin ve tavan
prism('kabin', [(-0.98, 0.93, 0.96), (2.2, 0.93, 0.95), (2.08, 1.7, 0.82), (-0.3, 1.7, 0.82)], 0.96, glass, 0.07)
prism('tavan', [(-0.36, 1.68, 0.84), (2.14, 1.68, 0.84), (1.98, 1.85, 0.76), (-0.05, 1.86, 0.76)], 0.98, paint, 0.08)

for s in (-1, 1):
    # direkler
    for y, z, t, th in ((-0.65, 1.31, -0.72, 0.1), (0.48, 1.32, 0, 0.11), (1.45, 1.32, 0, 0.09), (2.1, 1.32, 0.15, 0.22)):
        o = box((0.07, th, 0.98 if t < -0.5 else 0.8), (s * 0.86, y, z), paint, 0.025, t)
        o.rotation_euler.y = -s * 0.17
    # camurluklar, marspiyel, aynalar, kapi kollari, tavan rayi
    for yc in (-1.52, 1.52):
        ring = arch(yc, 0.9) + arch(yc, 0.77)[::-1]
        o = prism('camurluk', ring, 0.08, black, 0.025)
        o.location.x = s * 1.0
    box((0.22, 1.45, 0.09), (s * 1.02, 0, -0.02), black)
    box((0.26, 0.14, 0.2), (s * 1.17, -0.88, 1.1), black, 0.06)
    box((0.2, 0.06, 0.05), (s * 1.02, -0.86, 1.02), black, 0.01)
    for y in (-0.05, 1.0):
        box((0.04, 0.2, 0.05), (s * 1.0, y, 0.75), chrome, 0.015)
    box((0.07, 1.9, 0.06), (s * 0.66, 0.95, 1.93), black, 0.025)
    # farlar ve stoplar
    box((0.48, 0.1, 0.13), (s * 0.58, -2.27, 0.68), black, 0.04)
    box((0.4, 0.05, 0.05), (s * 0.58, -2.33, 0.7), white, 0.015)
    box((0.14, 0.08, 0.42), (s * 0.76, 2.3, 0.66), red, 0.035)

# on izgara ve tamponlar
box((0.6, 0.1, 0.3), (0, -2.29, 0.55), black, 0.04)
for i in range(4):
    box((0.54, 0.03, 0.025), (0, -2.35, 0.45 + i * 0.065), chrome, 0.008)
for y in (-2.33, 2.34):
    box((1.84, 0.22, 0.3), (0, y, 0.13), black, 0.08)
    box((0.8, 0.08, 0.1), (0, y * 1.05, 0.03), chrome, 0.03)

out = os.path.join(os.path.expanduser('~'), 'suv.glb')
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_apply=True)
print('Kaydedildi:', out)
