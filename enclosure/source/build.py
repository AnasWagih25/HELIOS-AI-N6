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
        # Clear a 2.54 mm header body and the adjacent PCB legends on each row.
        cut(2.58,-13.82,30.95,4.15,.42)
        cut(-2.50,13.82,41.11,4.15,.42)
        # Side-entry JST PH mates toward the negative-Y rail in print coordinates.
        # Keep the exterior roof continuous above CN2.
        op('cut',pad(-16.86,-19.65,11.2,9.0,.55,1.45,10))
        # A hatch open to the right allows lifting the CSI latch and guiding the flex.
        j1_y = 6.52
        cut(30,j1_y,14.2,12.4,.75)
        # Open the middle of the CSI window for a fingertip while retaining the corner boss.
        cut(37.0,j1_y,24.0,16.6,8.25)
        from details import buttons, face_details
        buttons(op,pad)
        face_details(op,poly,pad)
        cut(17.1,4.1,2.5,3.1,1.1)
    else:
        cut(30,-.69,18.6,25.4,.8)
        # The middle of the LCD latch can be approached from the open end.
        cut(33,-.69,25,16.8,8.35)
        cut(-17,13.2,11,7.0,1.5)
        cut(5.9,-9.9,13,6.0,1.3)
        for j in range(3):cut(-7.8+j*4,1.3,1.7,11,0.8)
    # Preserve the side-entry USB shoulder corridor on both assembled halves.
    # The left edge is open between the two face plates.
    op('cut',pad(-32,0,12,14.5,.35,3.0,10) if lid else pad(-32,0,12,14.5,.35,5.8,14))
    ops.append('  | color('+('0.43,0.22,0.65' if lid else '0.055,0.05,0.07')+')')
    return '\n'.join(ops)+'\n'
if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--sculta',default='sculta');cli=args.parse_args().sculta
    for name in ['cradle','canopy']:
        file=root/'source'/f'{name}.sculta'; file.write_text(scene(name=='canopy'))
        subprocess.run([cli,'eval','--strict','--unit','mm','--out',str(root/'print'/f'{name}.stl'),'--render',str(root/'renders'/f'{name}-inside.png'),'--view','iso','--size','960',str(file)],check=True)
    combined=root/'source'/'assembly.sculta'
    combined.write_text(scene(False)+scene(True)+'  | rot(180,0,0) | move(0,0,16.8)\n')
    subprocess.run([cli,'eval','--strict','--scene','--unit','mm','--render',str(root/'renders'/'assembly.png'),'--view','iso','--size','1280','--out',str(root/'cad'/'assembly.step'),str(combined)],check=True)
