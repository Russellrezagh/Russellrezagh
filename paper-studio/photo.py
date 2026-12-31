"""The photo studio: model a prop, light it, shoot it in black and white. A film's own props.py imports this.
set photo.OUT to the output folder before shooting"""
import bpy, math
from mathutils import Vector
OUT = '.'

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.samples = 40; s.cycles.use_denoising = True
    s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'; s.view_settings.view_transform = 'Standard'
    s.render.resolution_x = s.render.resolution_y = 900
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.75,.75,.75,1)
    w.node_tree.nodes['Background'].inputs[1].default_value = .35
    return s

def mat(v, rough=.5, metal=0., bump=0.):
    m = bpy.data.materials.new('m'); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']
    n.inputs['Base Color'].default_value = (v,v,v,1); n.inputs['Roughness'].default_value = rough; n.inputs['Metallic'].default_value = metal
    if bump:
        t = m.node_tree.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 18; b = m.node_tree.nodes.new('ShaderNodeBump')
        b.inputs['Strength'].default_value = bump; m.node_tree.links.new(t.outputs[0], b.inputs['Height']); m.node_tree.links.new(b.outputs[0], n.inputs['Normal'])
    return m

def mesh(name, verts, faces, m, smooth=True, bevel=0, sub=0):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update(); me.validate()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    if bevel: b = o.modifiers.new('b','BEVEL'); b.width = bevel; b.segments = 3; b.limit_method='ANGLE'
    if sub: s = o.modifiers.new('s','SUBSURF'); s.levels = s.render_levels = sub
    return o

def lathe(profile, m, n=96, rib=None):
    v, f = [], []
    for (r, z) in profile:
        for k in range(n):
            a = 2*math.pi*k/n; rr = r*(rib(k, z) if rib else 1); v.append((rr*math.cos(a), rr*math.sin(a), z))
    for i in range(len(profile)-1):
        for k in range(n): f.append((i*n+k, i*n+(k+1)%n, (i+1)*n+(k+1)%n, (i+1)*n+k))
    f.append(tuple(range(n))[::-1]); f.append(tuple((len(profile)-1)*n+k for k in range(n)))
    return mesh('lathe', v, f, m)

def tube(pts, r, m, cyclic=False, taper=None):
    c = bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.resolution_u = 16; c.use_fill_caps = True
    s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u = cyclic
    for i,(b,p) in enumerate(zip(s.bezier_points, pts)):
        b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'; b.radius = taper[i] if taper else 1
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); c.materials.append(m); return o

def extrude(outline, depth, m, bevel=.05):
    n = len(outline); v = [(x,-depth/2,z) for x,z in outline]+[(x,depth/2,z) for x,z in outline]
    f = [tuple(range(n)), tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o = mesh('ex', v, f, m, smooth=False, bevel=bevel); return o

def shoot(s, name, eye, look, lens=70, key=900, side=1):
    def area(loc, e, size):
        l = bpy.data.lights.new('l','AREA'); l.energy = e; l.size = size; o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o)
        o.location = loc; o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-5*side,-5,6), key, 1.6); area((6*side,-3,2), key*.14, 4); area((2*side,5,5), key*.5, 2)
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); s.camera = o
    o.location = eye; o.rotation_euler = (Vector(look)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    s.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); print('shot', name, flush=True)
