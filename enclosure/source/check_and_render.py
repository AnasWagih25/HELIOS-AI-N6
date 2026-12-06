"""Run with the enclosure .blend loaded. Arguments: KiCad GLB and output folder."""
import bpy, sys, json, math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
args=sys.argv[sys.argv.index('--')+1:];glb,out=Path(args[0]),Path(args[1])
base=bpy.data.objects['Helios | chassis'];lid=bpy.data.objects['Helios | passive lid'];fan=bpy.data.objects['Helios | fan lid']
upper=bpy.data.objects["Helios | LCD service cover"]; lower=bpy.data.objects["Helios | camera service cover"]
before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(glb));imported=set(bpy.data.objects)-before
def points(o):return [o.matrix_world@v.co*1000+Vector((0,0,9)) for v in o.data.vertices]
def tree(o,verts):
 return BVHTree.FromPolygons(verts,[p.vertices[:] for p in o.data.polygons],epsilon=0)
trees={o:tree(o,[v.co.copy() for v in o.data.vertices]) for o in (base,lid,fan,upper,lower)}
hits=[];seat=[];bounds={};mins=[];maxs=[];meshes=[]
import numpy as np
for o in imported:
 if o.type!='MESH':continue
 pts=points(o);a=np.array(pts);mn=a.min(0);mx=a.max(0);mins.append(mn);maxs.append(mx)
 t=tree(o,pts)
 for k,tr in trees.items():
  if tr.overlap(t):
   name=o.data.name
   if k==base and ('_pad' in name or '_PCB' in name) and not tr.overlap(tree(o,[v+Vector((0,0,.05)) for v in pts])):seat.append(name)
   else:hits.append([k.name,name])
 # Bake the assembly datum and scale for rendering.
 mw=o.matrix_world.copy();o.data=o.data.copy();o.parent=None;o.matrix_world.identity()
 from mathutils import Matrix
 o.matrix_world=Matrix.Translation((0,0,9))@Matrix.Scale(1000,4)@mw
 meshes.append(o)
# Sample independent straight tool corridors through each uncovered window.
for name,shell,xs,ys,start_z,end_z in [('camera',base,[29.3,30.0,30.7],[-.9,5.15,11.15],-1,7.9),('LCD',lid,[26.0,27.2,28.2],[-10.6,.455,11.5],22,12.6),('LCD fan',fan,[26.0,27.2,28.2],[-10.6,.455,11.5],22,12.6)]:
 for x in xs:
  for y in ys:
   direction=(0,0,1 if end_z>start_z else -1)
   if trees[shell].ray_cast((x,y,start_z),direction,abs(end_z-start_z))[0] is not None:raise ValueError('Blocked service path '+name)
# Cross-section gauges travel from outside the wall to just before the mating face.
gauges=[('camera',0,5.155,8.54,11.5,.35,39,32.85),('LCD',0,.455,11.3,20.5,.35,39,28.7),
        ('SWD',1,-21.365,8.04,7.0,1.75,24,16.2),('battery',1,-21.225,13.34,7.9,5.5,24,16.05),
        ('microSD',1,21.735,8.15,11.0,1.0,-24,-16.5)]
for label,axis,mid,z,width,height,start,end in gauges:
 for offset in np.linspace(-width/2,width/2,7):
  for dz in (-height/2,0,height/2):
   origin=[mid+offset,mid+offset,z+dz];origin[axis]=start
   direction=[0,0,0];direction[axis]=1 if end>start else -1
   if trees[base].ray_cast(origin,direction,abs(end-start))[0] is not None:raise ValueError('Blocked gauge '+label)
# A circumscribed polygon contains the entire circular 9 mm gauge. Sweep it
# from outside to 1 micrometre ahead of the measured J4 contact face.
bpy.context.view_layer.update()
end_y=17.555001
n=144
radius=4.5/math.cos(math.pi/n)
ring=[(16.74+radius*math.cos(i*math.tau/n),6.415+radius*math.sin(i*math.tau/n)) for i in range(n)]
sweep_verts=[(x,y,z) for y in (end_y+.001,36) for x,z in ring]
sweep_faces=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
sweep=BVHTree.FromPolygons(sweep_verts,sweep_faces)
for obj in [base,lid,fan,lower,upper,*meshes]:
    coords=[obj.matrix_world @ v.co for v in obj.data.vertices]
    arr=np.array(coords)
    if arr[:,1].max()<end_y+.001 or arr[:,0].min()>21.25 or arr[:,0].max()<12.23:continue
    inside=(arr[:,1]>end_y+.001)&(arr[:,1]<36)&((arr[:,0]-16.74)**2+(arr[:,2]-6.415)**2<4.5**2)
    if inside.any() or sweep.overlap(tree(obj,coords)):raise ValueError('Audio gauge interference: '+obj.name)
for plate,body in [(lower,base),(upper,lid),(upper,fan)]:
 if trees[plate].overlap(trees[body]):raise ValueError('Cover interface clash '+plate.name)
report={'sidewall_gauges_mm':{label:[width,height] for label,axis,mid,z,width,height,start,end in gauges},'tested_audio_barrel_diameter_mm':9.0,'jack_face_setback_mm':5.445,'audio_throat_mm':10.0,'audio_flare_mm':[11.8,10.8],'service_paths' :'9 vertical rays per uncovered latch and lid configuration clear', 'board_meshes':len(meshes),'envelope_in_assembled_case_mm':[np.min(mins,0).round(3).tolist(),np.max(maxs,0).round(3).tolist()],'component_or_persistent_intersections':hits,'nominal_seating_contacts_cleared_by_0.05mm_lift':seat}
(out/'fit-check.json').write_text(json.dumps(report,indent=2));print('FIT',report,flush=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True
sc.render.resolution_x=1200;sc.render.resolution_y=820;sc.render.resolution_percentage=100
sc.world=bpy.data.worlds.new('Softbox studio');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.38,.42,.49,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.45
def look(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,energy,size,color in [((-42,-36,96),120000,82,(1,.91,.80)),((20,55,75),180000,62,(.75,.86,1)),((80,-35,36),48000,50,(1,.85,.68))]:
 d=bpy.data.lights.new('Softbox','AREA');d.energy=energy;d.shape='DISK';d.size=size;d.color=color
 o=bpy.data.objects.new('Studio light',d);sc.collection.objects.link(o);o.location=pos;look(o,(0,0,6))
bpy.ops.mesh.primitive_plane_add(size=1600,location=(0,0,-.08));floor=bpy.context.object
m=bpy.data.materials.new('Ink backdrop');m.diffuse_color=(.035,.045,.052,1);floor.data.materials.append(m)
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
def show(o,yes):o.hide_render=not yes
def shot(name,campos,target,scale):
 cam.location=campos;look(cam,target);cam.data.ortho_scale=scale;sc.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
if hits:raise ValueError('Unexpected enclosure interference')
shot('Helios-USB-C',(-115,-18,29),(-35,0,12),43)
sc.render.resolution_y=1200
shot('Helios-closed',(-110,-48,135),(0,0,10),90)
sc.render.resolution_y=820
# Closer view with the sunrise upright; the full lid is pictured above.
shot('Helios-sunrise',(-64,-28,110),(23,.4,18),48)
saved_materials=list(upper.data.materials)
for i in range(len(saved_materials)):upper.data.materials[i]=saved_materials[0]
shot('Helios-sunrise-single-colour',(-64,-28,110),(23,.4,18),48)
for i,material in enumerate(saved_materials):upper.data.materials[i]=material
show(upper,False)
shot('Helios-LCD-service',(75,-55,150),(26,0,13),55)
show(lower,False);show(floor,False)
light=bpy.data.lights.new('Underside softbox','AREA');light.energy=105000;light.shape='DISK';light.size=62
fill=bpy.data.objects.new('Underbody inspection light',light);sc.collection.objects.link(fill);fill.location=(40,0,-66);look(fill,(29,5,5))
shot('Helios-camera-service',(62,-35,-146),(29,5,5),46)
show(fill,False);show(lower,True);show(floor,True);show(upper,True)
upper.location.z=45;lid.location.z=45
for o in meshes:o.location.z+=22
shot('Helios-exploded',(79,-120,93),(0,0,32),148)
for o in meshes:o.location.z-=22
upper.location.z=0;show(lid,False);show(fan,True)
shot('Helios-fan-lid',(78,105,104),(0,0,9),105)
# Illustrative purchased accessories for scale. These are not printed parts.
def mat(name,rgb):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
 shader=m.node_tree.nodes.get('Principled BSDF');shader.inputs['Base Color'].default_value=(*rgb,1);shader.inputs['Roughness'].default_value=.33;return m
poly=mat('Fan polymer',(.026,.032,.037));hub=mat('Rotor',(.072,.084,.089));steel=mat('Guard wire',(.32,.34,.33))
def cylinder(x,y,z,r,h,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=(x,y,z));o=bpy.context.object;o.data.materials.append(m);return o
def cut(o,t):
 bpy.context.view_layer.objects.active=o;m=o.modifiers.new('Cut','BOOLEAN');m.object=t;m.operation='DIFFERENCE';bpy.ops.object.modifier_apply(modifier=m.name);bpy.data.objects.remove(t,do_unlink=True)
bpy.ops.mesh.primitive_cube_add(size=1,location=(2.5,0,roof_z:=23.8));frame=bpy.context.object;frame.dimensions=(25,25,8);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);frame.data.materials.append(poly)
bev=frame.modifiers.new('Mould radius','BEVEL');bev.width=.9;bev.segments=5;bpy.ops.object.modifier_apply(modifier=bev.name)
cut(frame,cylinder(2.5,0,roof_z,11.55,10,poly))
for x in (-7.5,12.5):
 for y in (-10,10):
  cut(frame,cylinder(x,y,roof_z,1.55,10,poly))
  cylinder(x,y,28,1.90,.75,steel)
cylinder(2.5,0,25.0,4.45,4,hub)
for i in range(7):
 a=i*math.tau/7
 xy=[(3.9,0),(6.7,-.2),(9.5,.4),(11,2),(10.35,4.35),(8.7,5.6),(7.3,3.9),(5.5,2.4),(3.4,1.8)]
 pts=[(2.5+x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z+.24*y) for z in (24.35,25.0) for x,y in xy]
 n=len(xy);faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]
 me=bpy.data.meshes.new('Blade');me.from_pydata(pts,[],faces);ob=bpy.data.objects.new('Rotor blade',me);sc.collection.objects.link(ob);me.materials.append(hub)
for r in (4.5,8.25,11.0):
 bpy.ops.mesh.primitive_torus_add(major_segments=72,minor_segments=10,location=(2.5,0,28.3),major_radius=r,minor_radius=.34);bpy.context.object.data.materials.append(steel)
for dx,dy in ((1,1),(1,-1)):
 a=Vector((2.5-10*dx,-10*dy,28.1));b=Vector((2.5+10*dx,10*dy,28.1))
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.34,depth=(b-a).length,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(steel)
shot('Helios-with-fan',(-79,-110,108),(0,0,12),110)
