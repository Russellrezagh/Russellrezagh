"""Studio photographs for the collage: every prop is modelled and lit here, then shot in black and white.
usage: python render_props.py OUTDIR [prop ...]"""
import bpy, sys, math, random
from mathutils import Vector
OUT = sys.argv[1]; WANT = sys.argv[2:]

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

def magnet():
    s = reset(); body = mat(.13,.3); tip = mat(.95,.4)
    def arc(r, a0, a1, n=40): return [(r*math.cos(a0+(a1-a0)*i/n), r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    Ro, Ri, L = 1.5, .78, 1.5
    extrude([(-Ro,-L)]+arc(Ro, math.pi, 0)+[(Ro,-L),(Ri,-L)]+arc(Ri, 0, math.pi)+[(-Ri,-L)], .7, body, .07)
    for sx in (-1,1): extrude([(sx*Ri,-L-.62),(sx*Ro,-L-.62),(sx*Ro,-L-.01),(sx*Ri,-L-.01)][::sx], .7, tip, .06)
    shoot(s, 'magnet', (2.6,-9.0,2.2), (0,0,-.35), 72, 1500)

def clip():
    s = reset(); m = mat(.75,.22,1.); p = []
    def bend(cx, cz, r, a0, a1): p.extend((cx+r*math.cos(a0+(a1-a0)*i/14), .03*len(p)/20, cz+r*math.sin(a0+(a1-a0)*i/14)) for i in range(15))
    p.append((.34,0,-.55)); bend(0,.72,.34,0,math.pi); bend(.06,-1.02,.40,math.pi,2*math.pi); bend(0,1.0,.46,0,math.pi); p.append((-.46,.06,-.75))
    c = bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=.062; c.bevel_resolution=6; c.use_fill_caps=True
    q = c.splines.new('POLY'); q.points.add(len(p)-1)
    for a,b in zip(q.points,p): a.co = (*b,1)
    o = bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.materials.append(m)
    shoot(s, 'clip', (1.0,-8,.8), (0,0,0), 80, 1300)

def cupcake():
    s = reset(); case = mat(.42,.7); ice = mat(.5,.45,0,.12); n = 144
    lathe([(.78,-1.0),(.8,-.98),(1.12,.12),(1.14,.14),(1.05,.1)], case, n, lambda k,z: 1+.045*(1 if (k//2)%2 else -1)*(z+1.3)/1.3)
    lathe([(1.0,.05),(1.05,.2),(.9,.34),(.3,.4)], mat(.12,.9,0,.6), 96)
    v,f = [],[]; T, N, M = 3.6, 260, 22       # frosting: a star-nozzle rope wound into a cone
    for i in range(N+1):
        u = i/N; a = math.pi/2+2*math.pi*T*u; R = .78*(1-u)**.85; z = .42+1.35*u**1.05; th = .36*(1-u)**.6+.015
        for k in range(M):
            b = 2*math.pi*k/M; q = th*(1+.16*math.cos(b*6)); v.append(((R+q*math.cos(b))*math.cos(a+.25*math.sin(b)), (R+q*math.cos(b))*math.sin(a+.25*math.sin(b)), z+q*math.sin(b)*.95))
    for i in range(N):
        for k in range(M): f.append((i*M+k,(i+1)*M+k,(i+1)*M+(k+1)%M,i*M+(k+1)%M))
    mesh('ice', v, f, ice); shoot(s, 'cupcake', (0,-8.4,2.6), (0,0,.42), 80)

def kettle():
    s = reset(); m = mat(.62,.16,1.); dk = mat(.03,.35)
    lathe([(.95,-1.05),(1.28,-1.0),(1.36,-.7),(1.3,-.2),(1.05,.3),(.72,.58),(.55,.64)], m, 128)
    lathe([(.56,.62),(.6,.66),(.5,.76),(.2,.86),(.08,.88)], m, 96); lathe([(.06,.86),(.07,.95),(.15,1.02),(.15,1.12),(.06,1.18)], dk, 48)
    tube([(1.05,0,-.35),(1.6,0,-.05),(1.85,0,.5),(2.15,0,.72)], .23, m, taper=[1.35,1,.75,.62])
    tube([(-.95,0,.38),(-1.02,0,1.35),(0,0,1.95),(1.02,0,1.35),(.95,0,.38)], .075, m); tube([(-.62,0,1.78),(0,0,1.955),(.62,0,1.78)], .15, dk)
    shoot(s, 'kettle', (.6,-9.6,2.1), (.3,0,.35), 66, 1000)

def lattice(name, nx, ny, nz, eye, look, lens):
    s = reset(); random.seed(11); lo, hi = mat(.035,.38), mat(.46,.42); me = {}
    for k,mm in (('lo',lo),('hi',hi)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=.36); o = bpy.context.object; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(mm); me[k]=o.data; bpy.data.objects.remove(o)
    rod = mat(.35,.4,.6); c = Vector(((nx-1)/2,(ny-1)/2,(nz-1)/2))
    for x in range(nx):
        for y in range(ny):
            for z in range(nz):
                o = bpy.data.objects.new('s', me['hi' if random.random()<.55 else 'lo']); o.location = Vector((x,y,z))-c; bpy.context.collection.objects.link(o)
                for d in ((1,0,0),(0,1,0),(0,0,1)):
                    q = (x+d[0],y+d[1],z+d[2])
                    if q[0]<nx and q[1]<ny and q[2]<nz: tube([Vector((x,y,z))-c, Vector(q)-c], .06, rod)
    shoot(s, name, eye, look, lens, 1150)

def glass():
    s = reset(); m = mat(.7,.2,1.); w = mat(.09,.4)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.2, minor_radius=.12, major_segments=96, minor_segments=24, rotation=(math.pi/2,0,0)); o = bpy.context.object; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    a = -math.pi/4; d = Vector((math.cos(a),0,math.sin(a))); tube([d*1.25,d*1.65], .1, m); tube([d*1.6,d*2.2,d*3.1], .17, w, taper=[.8,1.1,1])
    shoot(s, 'glass', (0,-11,.8), (.62,0,-.62), 72)

def stamp():
    s = reset(); w = mat(.2,.35,0,.05); b = mat(.05,.6)
    lathe([(.16,.0),(.2,.3),(.17,.6),(.3,.95),(.42,1.25),(.36,1.52),(.12,1.65)], w, 96)
    extrude([(-1.25,-.42),(1.25,-.42),(1.25,0),(-1.25,0)], .8, w, .06); extrude([(-1.2,-.56),(1.2,-.56),(1.2,-.43),(-1.2,-.43)], .75, b, .02)
    shoot(s, 'stamp', (1.6,-8.6,2.0), (0,0,.5), 72)

def beam():                                             # the balance comes in three pieces, so that the film can tip it
    s = reset(); m = mat(.62,.2,1.); d = mat(.05,.4)
    tube([(-2.6,0,-.1),(-1.3,0,.16),(0,0,.22),(1.3,0,.16),(2.6,0,-.1)], .1, m, taper=[.7,1,1.35,1,.7])
    for x in (-2.6,2.6): bpy.ops.mesh.primitive_torus_add(major_radius=.15, minor_radius=.045, rotation=(math.pi/2,0,0), location=(x,0,-.26)); bpy.context.object.data.materials.append(m)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.24, location=(0,-.02,.2)); bpy.context.object.data.materials.append(d); bpy.context.object.data.polygons.foreach_set('use_smooth',[True]*len(bpy.context.object.data.polygons))
    shoot(s, 'beam', (0,-13,.9), (0,0,0), 78, 1500)

def post():
    s = reset(); m = mat(.62,.2,1.); d = mat(.05,.35)
    lathe([(1.25,-2.2),(1.25,-2.05),(1.1,-1.95),(.5,-1.8),(.2,-1.55)], d, 96); lathe([(.14,-1.7),(.11,-.6),(.2,-.5),(.11,-.4),(.09,1.5),(.17,1.62),(.05,1.8)], m, 64)
    shoot(s, 'post', (0,-13,1.2), (0,0,-.2), 78, 1500)

def pan():
    s = reset(); m = mat(.62,.2,1.); w = mat(.3,.3,.8)
    lathe([(.1,-1.32),(.7,-1.26),(1.15,-1.05),(1.22,-.98),(1.16,-.99),(.7,-1.18),(.1,-1.24)], m, 96)
    for a in (math.pi*.5,math.pi*1.17,math.pi*1.83): tube([(0,0,1.45),(1.18*math.cos(a),1.18*math.sin(a),-1.0)], .022, w)
    shoot(s, 'pan', (0,-13,1.5), (0,0,.05), 82, 1500)

def knot():                                             # the 24-step trefoil found by evidence/knot.py
    import json, os
    s = reset(); P = [Vector(p) for p in json.load(open(os.environ['EVIDENCE']))['knot']]; c = sum(P, Vector())/len(P); n = len(P); hi, bead = mat(.5,.4), mat(.03,.35)
    for i in range(n): tube([P[i]-c, P[(i+1)%n]-c], .15, hi)
    for p in P: bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=.235, location=p-c); o = bpy.context.object; o.data.materials.append(bead); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    shoot(s, 'knot', (5.4,-9.4,5.6), (0,0,0), 74, 1300)

PROPS = dict(beam=beam, post=post, pan=pan, knot=knot,
    magnet=magnet, clip=clip, cupcake=cupcake, kettle=kettle, glass=glass, stamp=stamp,
    line=lambda: lattice('line',5,1,1,(1.2,-12,2.2),(0,0,0),78), sheet=lambda: lattice('sheet',5,5,1,(3.0,-11.5,8.2),(0,0,0),70),
    cube=lambda: lattice('cube',5,5,5,(6.2,-12.5,6.6),(0,0,0),66))
for k in (WANT or PROPS): PROPS[k]()
