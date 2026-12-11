"""Generate Sculta-Pipe in millimetres. Both halves print exterior face down."""
from pathlib import Path
from math import sin, cos, pi
import argparse, subprocess
root=Path(__file__).resolve().parents[1]
def rounded(x,y,w,h,r):
    pts=[]
    for sx,sy,start in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
        for n in range(9):
            a=(start+n*90/8)*pi/180
            pts.append((round(x+sx*(w/2-r)+r*cos(a),4),round(y+sy*(h/2-r)+r*sin(a),4)))
    return pts
def poly(points,z0,z1):
    return 'extrude2d(['+','.join(f'({x},{y})' for x,y in points)+f'],{z0},{z1})'
def pad(x,y,w,h,r,z0,z1):
    return poly(rounded(x,y,w,h,r),z0,z1)
def scene(lid):
    # Board coordinates use KiCad x minus 127.9. In lid print orientation, y increases as on the PCB.
    outer=rounded(0,0,64,43,5.3)
    name='canopy' if lid else 'cradle'
    walls=6.6 if lid else 4.6
    ops=[f'units("mm")\n{name} = '+poly(outer,0,2)]
    def op(what,expr): ops.append(f'  | {what}({expr})')
    def cut(x,y,w,h,r): op('cut',pad(x,y,w,h,r,-1,3))
    # Rear shoulders wrap and protect both PCB edges without obstructing GPIO rows.
    for sign in [-1,1]:
        op('add',pad(0,sign*19.65,54,3.0,1.45,1.8,2+walls-.3))
    for x in [-25.975,25.975]:
        for y in [-15.575,15.575]:
            op('add',f'cone(2.55,1.68,{walls-1.1},at=({x},{y},{1.9+(walls-1.1)/2}))')
            op('add',f'cyl(1.70,{walls+.2},at=({x},{y},{2+(walls-.2)/2}))')
            op('cut',f'cyl(1.00,24,at=({x},{y},5))')
    if lid:
        cut(-1,-14.43,39,5.8,1.7)
        cut(-2.7,14.43,44,5.8,1.7)
        cut(-18.3,-10.7,10.2,8.7,1.7)
        # A hatch open to the right allows lifting the CSI latch and guiding the flex.
        cut(29.5,5.2,18,17,1.8)
        for y in [-8.22,8.22]:cut(-8.78,y,5.5,4.5,1.8)
        # A faceted shooting star travels diagonally across the canopy.
        # Blunted tips and broad webs retain the silhouette on a 0.4 mm nozzle.
        def star(cx,cy,r):
            shape=[(-.09,-1),(.10,-1),(.31,-.32),(1,-.10),(1,.08),(.31,.30),
                   (.10,1),(-.09,1),(-.30,.31),(-1,.10),(-1,-.09),(-.31,-.30)]
            op('cut',poly([(round(cx+x*r,3),round(cy+y*r,3)) for x,y in shape],-1,3))
        star(6.0,-2.8,4.5)
        star(13.2,-6.2,1.9)
        op('cut',poly([(-5.2,7.5),(-3.9,5.7),(-1.5,3.5),(1.9,1.4),(2.6,1.8),
                       (.0,4.0),(-2.1,6.0),(-4.7,7.9)],-1,3))
        op('cut',poly([(-1.8,9.0),(-.9,7.6),(1.7,5.4),(4.1,4.2),(4.5,4.65),
                       (2.7,6.15),(.9,7.9),(-1.3,9.4)],-1,3))
        cut(17.1,4.1,2.5,3.1,1.1)
        # Shallow face engraving; view from the exterior after flipping the print.
        op('cut','text3d("HELIOS",height=2.3,depth=0.65) | mirror(y) | move(-19,1,-0.1)')
    else:
        cut(28.0,-0.69,25,25.8,1.8)
        cut(-17,13.2,11,7.0,1.5)
        cut(5.9,-9.9,13,6.0,1.3)
        for j in range(3):cut(-7.8+j*4,1.3,1.7,11,0.8)
    ops.append('  | color('+('0.89,0.49,0.19' if lid else '0.15,0.21,0.27')+')')
    return '\n'.join(ops)+'\n'
if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--sculta',default='sculta');cli=args.parse_args().sculta
    for name in ['cradle','canopy']:
        file=root/'source'/f'{name}.sculta'; file.write_text(scene(name=='canopy'))
        subprocess.run([cli,'eval','--strict','--unit','mm','--out',str(root/'print'/f'{name}.stl'),'--render',str(root/'renders'/f'{name}-inside.png'),'--view','iso','--size','960',str(file)],check=True)
    combined=root/'source'/'assembly.sculta'
    combined.write_text(scene(False)+scene(True)+'  | rot(180,0,0) | move(0,0,16.8)\n')
    subprocess.run([cli,'eval','--strict','--scene','--unit','mm','--render',str(root/'renders'/'assembly.png'),'--view','iso','--size','1280','--out',str(root/'cad'/'assembly.step'),str(combined)],check=True)
