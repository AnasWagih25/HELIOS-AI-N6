"""Rebuild with Blender 5.2: blender -b -P build.py -- /path/to/output"""
import bpy, bmesh, math, sys, json
from pathlib import Path
from mathutils import Vector
from math import sin, cos, pi, radians
out=Path(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else Path(__file__).resolve().parent
out.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
def material(name,color,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.38
 return m
graphite=material('Carbon',(.042,.058,.068),.25)
bronze=material('Ceramic bronze',(.54,.33,.18),.45)
cream=material('Warm ivory',(.94,.78,.51),.25)
def mesh(name,verts,faces):
 m=bpy.data.meshes.new(name);m.from_pydata(verts,[],faces);m.update()
 o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o);return o
def prism(name,x,y,z,w,d,h,r):
 r=min(r,w/2-.0001,d/2-.0001);points=[]
 for j,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
  for i in range(13):
   a=pi*(j+i/12)/2
   points.append((x+sx*(w/2-r)+r*cos(a),y+sy*(d/2-r)+r*sin(a)))
 n=len(points)
 return mesh(name,[(a,b,c) for c in (z,z+h) for a,b in points],
 [tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def cyl(x,y,z,d,h):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=d/2,depth=h,location=(x,y,z+h/2))
 return bpy.context.object
def active(o):
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def boolean(o,t,op='DIFFERENCE'):
 active(o);m=o.modifiers.new('Solid operation','BOOLEAN');m.operation=op;m.solver='EXACT';m.object=t
 bpy.ops.object.modifier_apply(modifier=m.name);bpy.data.objects.remove(t,do_unlink=True)
def soften(o,width):
 active(o);m=o.modifiers.new('Radiused edges','BEVEL');m.width=width;m.segments=4;m.limit_method='ANGLE'
 bpy.ops.object.modifier_apply(modifier=m.name)
def slit(x,y,z,w,d,h,angle=0):
 o=prism('cutter',0,0,z,w,d,h,min(w,d)/2-.015);o.location=(x,y,0);o.rotation_euler.z=radians(angle);return o
def port(o,x,y,z,w,d,h):
 t=prism('port',x,y,z,w,d,h,.6);soften(t,.48);boolean(o,t)
def add(o,t):boolean(o,t,'UNION')
def report(o):
 bm=bmesh.new();bm.from_mesh(o.data)
 # Collapse coincident vertices from planar text triangulation before export.
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00001)
 bm.to_mesh(o.data);bm.free()
 bm=bmesh.new();bm.from_mesh(o.data)
 bad=sum(not e.is_manifold for e in bm.edges)
 remaining=set(bm.verts);count=0
 while remaining:
  count+=1;stack=[remaining.pop()]
  while stack:
   for e in stack.pop().link_edges:
    for v in e.verts:
     if v in remaining:remaining.remove(v);stack.append(v)
 v=abs(bm.calc_volume(signed=True));bm.free()
 print('CHECK',o.name,'nonmanifold edges',bad,'shells',count,'volume',round(v),flush=True)
 if bad or count!=1:raise ValueError('Non printable solid '+o.name)
def export(o,name):
 report(o);active(o);bpy.ops.wm.stl_export(filepath=str(out/(name+'.stl')),export_selected_objects=True)
def word(o,txt,x,y,z,size,depth,angle=0,raised=True):
 c=bpy.data.curves.new('lettering','FONT');c.body=txt;c.align_x='CENTER';c.align_y='CENTER';c.size=size;c.extrude=depth/2;c.resolution_u=8
 font=Path('/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf')
 if font.exists():c.font=bpy.data.fonts.load(str(font),check_existing=True)
 t=bpy.data.objects.new('type',c);bpy.context.collection.objects.link(t);t.location=(x,y,z);t.rotation_euler.z=radians(angle);active(t);bpy.ops.object.convert(target='MESH');t=bpy.context.object
 bm=bmesh.new();bm.from_mesh(t.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00001);bm.to_mesh(t.data);bm.free()
 boolean(o,t,'UNION' if raised else 'DIFFERENCE')
board_z=9.0; seam=17.4; roof=19.8
base=prism('Helios | chassis',0,0,0,76,46,seam,5.5);base.data.materials.append(graphite);soften(base,.8)
boolean(base,prism('cavity',0,0,2,71.8,41.8,19,3.55))
dat=json.loads((Path(__file__).resolve().parent/'board-datums.json').read_text())
def datum(ref):
 x,y=dat['parts'][ref]['pos'];return x-132.265,111.855-y
# Each pillar meets the floor by 0.2 mm.
for ref in ['MH1','MH2','MH3','MH4']:
 x,y=datum(ref);add(base,cyl(x,y,1.8,4.6,board_z-1.8));boolean(base,cyl(x,y,3.3,1.70,6.2))
fast=[(x,y) for x in (-7,7) for y in (-19.9,19.9)]
for x,y in fast:
 add(base,cyl(x,y,1.8,4.55,seam-1.8));boolean(base,cyl(x,y,seam-5.6,1.7,6.3))
# Widths admit plug overmolds, not just the receptacle shell.
# USB connector mouth centre from the front plane of USBC1 in the assembled GLB.
def usb_profile(name,start,end,width,height,radius):
    part=prism(name,0,0,0,width,height,end-start,radius)
    part.rotation_euler=(pi/2,0,pi/2)
    part.location=(start,.425,12.239)
    return part
add(base,usb_profile('USB lip',-36.30,-34.95,16.0,9.0,3.1))
boolean(base,usb_profile('Cable shoulder pocket',-39,-35.85,13.6,6.8,2.35))
boolean(base,usb_profile('USB mouth',-39,-34.6,10.4,4.6,1.75))
# Straight horizontal insertion planes, measured relative to the chassis floor.
# Body of the plug enters the wall by 5.445 mm before it reaches the socket.
# Smoothstep blends the circular throat into an oval lead-in at the outside face.
rings=[(17.00,5.,5.)]
for k in range(17):
    t=k/16
    blend=t*t*(3-2*t)
    rings.append((21.65+1.35*t,5+.9*blend,5+.4*blend))
rings.append((23.5,5.9,5.4))
n=144
coords=[(16.74+rx*cos(i*2*pi/n),y,6.415+rz*sin(i*2*pi/n))
        for y,rx,rz in rings for i in range(n)]
faces=[tuple(range(n)),tuple(reversed(range(len(coords)-n,len(coords))))]
for k in range(len(rings)-1):
    for i in range(n):
        a=k*n+i;b=k*n+(i+1)%n
        faces.append((a,a+n,b+n,b))
boolean(base,mesh('Audio barrel and flared entrance',coords,faces))
port(base,-21.365,21,6.66,8.0,12,2.76)   # SWD plug
port(base,-21.225,21,10.09,8.9,12,6.50)  # battery plug
port(base,21.735,-21,7.0,12.5,12,2.4)    # microSD
port(base,21.735,-21,4.65,8.6,12,3.2)    # thumbnail access below card
port(base,37,5.155,7.69,11,12.5,1.70)    # underside camera FPC
port(base,37,.455,10.40,11,21.6,1.80)    # upper LCD FPC
# Each cover seats on a local ledge and has two countersunk M2 fasteners.
def window(shell,topside):
    if topside:
        cx,cy,w,h=26.6,.3,15.6,35.9
        clear=(26.6,.455,12.8,26.4)
        fasteners=[(26.6,-15.3),(26.6,16)]
        bottom,outer=roof-1.4,roof
    else:
        cx,cy,w,h=28.9,4.9,16.0,28.2
        clear=(30,4.9,10.2,14.9)
        fasteners=[(25.6,16.05),(33.0,-6.25)]
        # Keep each full post outside the straight-sided window envelope.
        for _,y in fasteners:
            assert abs(y-clear[1])-clear[3]/2-2.4 >= 1.29
        bottom,outer=0,1.4
    for x,y in fasteners:
        add(shell,cyl(x,y,14.4 if topside else 1.8,4.8,3.2 if topside else 3.7))
    boolean(shell,prism('service opening',*clear[:2],16 if topside else -.2,*clear[2:],5 if topside else 2.5,1.6))
    boolean(shell,prism('cover rebate',cx,cy,bottom if topside else -.2,w,h,1.7 if topside else 1.6,2.0))
    for x,y in fasteners:
        boolean(shell,cyl(x,y,14.25 if topside else 1.28,1.70,4.4))
    boolean(shell,cyl(cx-w/2,cy,roof-1.75 if topside else -.1,4.0,1.9))
    return cx,cy,w,h,fasteners,bottom,outer
def cover(name,spec,topside):
    cx,cy,w,h,fasteners,bottom,outer=spec
    plate=prism(name,cx,cy,bottom+.025,w-.50,h-.50,1.35,1.75)
    plate.data.materials.append(bronze if topside else graphite)
    for x,y in fasteners:
        boolean(plate,cyl(x,y,bottom-.15,2.4,1.8))
        bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=1.17 if topside else 2.10,
            radius2=2.10 if topside else 1.17,depth=.93,
            location=(x,y,outer-.44 if topside else bottom+.44))
        boolean(plate,bpy.context.object)
    return plate
lower=cover('Helios | camera service cover',window(base,False),False)
export(lower,'04-camera-service-cover')
# Low inlet array opposite the top exhaust. Side entries leave a solid floor.
for x in (-25,-21.6,-18.2,-14.8,-11.4,-2.6,.8,4.2):
 port(base,x,-22,3.0,1.65,7,6.1)
export(base,'01-chassis')
def relief(name, outline, bottom, height):
    """Extrude a closed XY outline with a flat, fully backed first layer."""
    count=len(outline)
    vertices=[(x,y,z) for z in (bottom,bottom+height) for x,y in outline]
    faces=[tuple(reversed(range(count))),tuple(range(count,2*count))]
    faces.extend((i,(i+1)%count,(i+1)%count+count,i+count) for i in range(count))
    return mesh(name,vertices,faces)

def sparkle(top,x,y,size):
    outline=[]
    for i in range(96):
        a=i*2*pi/96
        radius=size*(.53+.47*cos(2*a)**4)
        outline.append((x+radius*cos(a),y+radius*sin(a)))
    add(top,relief('Rounded star',outline,roof-.04,.44))

def lid(fan):
 top=prism('Helios | '+('fan lid' if fan else 'passive lid'),0,0,seam,76,46,roof-seam,5.5);soften(top,.52);top.data.materials.append(bronze);top.data.materials.append(cream)
 for x,y in fast:
  boolean(top,cyl(x,y,17,2.4,4));boolean(top,cyl(x,y,18.85,4.15,2))
 for ref in ('SW1','SW2'):
  x,y=datum(ref);boolean(top,cyl(x,y,17,3,4))
 x,y=datum('MIC1');boolean(top,slit(x,y,17,3.7,5.4,4))
 for i,length in enumerate((10,17,22,24,24,22,17,10)):
  # Parallel louvers fill an oval field, centred on the processor.
  p=(i-3.5)*3
  boolean(top,slit(-.25+p*cos(radians(20)),p*sin(radians(20)),17,1.65,length,4,20))
 if fan:
  for x in (-7.5,12.5):
   for y in (-10,10):
    add(top,cyl(x,y,seam+.0001,5.2,roof-seam-.0002));boolean(top,cyl(x,y,17,2.45,4))
  boolean(top,slit(17.4,10.3,17,3.3,4.4,4))
 word(top,'HELIOS',-25.6,0,roof+.18,8.4,.52,-90)
 window(top,True)
 for y in (8.15,-7.79):boolean(top,slit(-16.4,y,roof-.4,1.4,.8,1))
 sparkle(top,-31.9,12.5,2.5)
 sparkle(top,-19.8,-14.8,1.95)
 add(top,cyl(-28.1,14.1,roof-.04,1.6,.44))
 # Face coloration illustrates a filament swap after the roof completes.
 for p in top.data.polygons:
  if p.center.z>roof+.03:p.material_index=1
 return top
passive=lid(False);export(passive,'02-passive-lid')
fan=lid(True);export(fan,'03-fan-lid')
upper=cover('Helios | LCD service cover',(26.6,.3,15.6,35.9,[(26.6,-15.3),(26.6,16)],roof-1.4,roof),True)
upper.data.materials.append(cream)
# The artwork reads in the same direction as the wordmark. The two relief
# levels allow ordinary layer-height colour changes on the separate cover.
apricot=material('Apricot filament',(.93,.41,.13))
upper.data.materials.append(apricot)
upper.data.materials.append(graphite)
surface=roof-.025
def sun_xy(u,v):
    return (25.8+v,.3-u)

def sun_stroke(u,v,length,width,angle):
    x,y=sun_xy(u,v)
    add(upper,slit(x,y,surface-.04,length,width,.64,angle-90))

radius=4.65
clip=math.asin(2.4/radius)
angles=[-clip+(pi+2*clip)*i/96 for i in range(97)]
sun=[sun_xy(radius*cos(a),radius*sin(a)) for a in angles]
add(upper,relief('Rising sun',sun,surface-.04,.64))
for degrees in (0,30,60,90,120,150,180):
    a=radians(degrees)
    sun_stroke(6.65*cos(a),6.65*sin(a),2.1,1.2,degrees)
sun_stroke(0,-3.95,19.0,1.30,0)
sun_stroke(.8,-6.05,11.4,1.20,0)
for u in (-2.,2.):
    x,y=sun_xy(u,1.0)
    add(upper,cyl(x,y,surface+.56,1.35,.44))
# A broad curved smile with semicircular ends.
outer=1.65; inner=.55; mid=(outer+inner)/2; cap=(outer-inner)/2
a0=radians(210);a1=radians(330);cy=.14
def arc_points(cx,cy,r,start,end,n):
    return [(cx+r*cos(start+(end-start)*i/n),cy+r*sin(start+(end-start)*i/n)) for i in range(n+1)]
smile=arc_points(0,cy,outer,a0,a1,28)
smile+=arc_points(mid*cos(a1),cy+mid*sin(a1),cap,a1,a1+pi,16)[1:]
smile+=arc_points(0,cy,inner,a1,a0,28)[1:]
smile+=arc_points(mid*cos(a0),cy+mid*sin(a0),cap,a0+pi,a0+2*pi,16)[1:-1]
add(upper,relief('Smile',[sun_xy(u,v) for u,v in smile],surface+.56,.44))
for face in upper.data.polygons:
    if face.center.z>surface+.61:face.material_index=upper.data.materials.find(graphite.name)
    elif face.center.z>surface+.025:face.material_index=upper.data.materials.find(apricot.name)
export(upper,'05-LCD-service-cover')
fan.hide_render=True;fan.hide_set(True)
active(passive)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Helios enclosure.blend'))
