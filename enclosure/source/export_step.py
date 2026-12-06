"""Write ISO 10303-21 faceted B-reps from the watertight millimetre print meshes."""
import collections
import struct
import math
from pathlib import Path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"print"
output=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/"cad"
output.mkdir(parents=True,exist_ok=True)
for src in sorted(root.glob('0*.stl')):
 raw=src.read_bytes()
 lines=[]
 def entity(s):
  lines.append(f'#{len(lines)+1}={s};')
  return f'#{len(lines)}'
 def refs(xs):return '('+','.join(xs)+')'
 app=entity("APPLICATION_CONTEXT('configuration controlled 3d designs of mechanical parts and assemblies')")
 entity(f"APPLICATION_PROTOCOL_DEFINITION('international standard','config_control_design',1994,{app})")
 ctx=entity(f"MECHANICAL_CONTEXT('',{app},'mechanical')")
 prod=entity(f"PRODUCT('{src.stem}','{src.stem}','',({ctx}))")
 rev=entity(f"PRODUCT_DEFINITION_FORMATION_WITH_SPECIFIED_SOURCE('1','',{prod},.MADE.)")
 dc=entity(f"DESIGN_CONTEXT('',{app},'design')")
 definition=entity(f"PRODUCT_DEFINITION('design','',{rev},{dc})")
 shape=entity(f"PRODUCT_DEFINITION_SHAPE('','',{definition})")
 mm=entity('(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))')
 rad=entity('(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))')
 sr=entity('(NAMED_UNIT(*)SI_UNIT($,.STERADIAN.)SOLID_ANGLE_UNIT())')
 tol=entity(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(0.00001),{mm},'distance_accuracy_value','')")
 repctx=entity(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(({tol}))GLOBAL_UNIT_ASSIGNED_CONTEXT(({mm},{rad},{sr}))REPRESENTATION_CONTEXT('','3D'))")
 verts={};faces=[];edge=collections.Counter()
 for tri in struct.iter_unpack('<12fH',raw[84:]):
  p=[tri[k:k+3] for k in (3,6,9)];assert len(set(p))==3
  for i,v in enumerate(p):
   if v not in verts:verts[v]=entity("CARTESIAN_POINT('',("+','.join(f'{a:.9f}' for a in v)+'))')
   edge[v,p[(i+1)%3]]+=1
  loop=entity("POLY_LOOP('',"+refs([verts[v] for v in p])+')')
  bound=entity(f"FACE_OUTER_BOUND('',{loop},.T.)")
  u=[b-a for a,b in zip(p[0],p[1])];v=[b-a for a,b in zip(p[0],p[2])]
  normal=[u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3)]
  def direction(d):
   norm=math.hypot(*d)
   return entity("DIRECTION('',("+','.join(f'{v/norm:.12f}' for v in d)+'))')
  axis=entity(f"AXIS2_PLACEMENT_3D('',{verts[p[0]]},{direction(normal)},{direction(u)})")
  plane=entity(f"PLANE('',{axis})")
  faces.append(entity(f"FACE_SURFACE('',({bound}),{plane},.T.)"))
 assert all(n==1 and edge[b,a]==1 for (a,b),n in edge.items())
 shell=entity("CLOSED_SHELL('',"+refs(faces)+')')
 solid=entity(f"FACETED_BREP('{src.stem}',{shell})")
 rep=entity(f"FACETED_BREP_SHAPE_REPRESENTATION('',({solid}),{repctx})")
 entity(f'SHAPE_DEFINITION_REPRESENTATION({shape},{rep})')
 dest=output/src.with_suffix('.step').name
 dest.write_text("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Faceted printable enclosure solid'),'2;1');\nFILE_NAME('"+dest.name+"','2026-12-06T00:00:00',('Helios'),('Helios'),'Helios enclosure','Helios enclosure','');\nFILE_SCHEMA(('CONFIG_CONTROL_DESIGN'));\nENDSEC;\nDATA;\n"+'\n'.join(lines)+'\nENDSEC;\nEND-ISO-10303-21;\n')
 print(src.name,len(verts),'vertices',len(faces),'oriented faces')
