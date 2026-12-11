from math import atan2, cos, sin, pi

def face_details(op, poly, pad):
    # In the exterior-down print frame positive y points down on the visible face.
    def pocket(points,depth):
        op('cut',poly([(round(x,4),round(y,4)) for x,y in points],-.4,depth))
    def stroke(a,b,r,depth):
        x,y=a; u,v=b; theta=atan2(v-y,u-x)
        points=[]
        for cx,cy,ang in [(x,y,theta+pi/2),(u,v,theta-pi/2)]:
            for i in range(13):
                t=ang+pi*i/12
                points.append((cx+r*cos(t),cy+r*sin(t)))
        pocket(points,depth)
    # All six glyphs are explicit centreline paths. The L has only two strokes.
    letters=[
        [[(0,0),(0,3.5)],[(0,1.75),(2.4,1.75)],[(2.4,0),(2.4,3.5)]],
        [[(2.35,0),(0,0),(0,3.5),(2.35,3.5)],[(0,1.75),(1.95,1.75)]],
        [[(0,0),(0,3.5),(2.35,3.5)]],
        [[(0,0),(0,3.5)]],
        [[(.46,.04),(0,.5),(0,3),(.5,3.5),(1.95,3.5),(2.45,3),(2.45,.5),(1.99,.04)]],
        [[(2.4,0),(.5,0),(0,.5),(0,1.25),(.5,1.75),(1.9,1.75),(2.4,2.25),(2.4,3),(1.9,3.5),(0,3.5)]]
    ]
    for glyph,dx in zip(letters,[0,4.45,8.9,13.35,15.45,19.95]):
        for path in glyph:
            for a,b in zip(path,path[1:]):
                stroke(((dx+a[0]-11.2)*1.35,(a[1]-1.75)*1.35),
                       ((dx+b[0]-11.2)*1.35,(b[1]-1.75)*1.35),.55,2.4)
    # Match the HELIOS E and S exactly, extending the same centreline alphabet.
    glyphs = dict(zip("HELIOS",letters))
    glyphs.update({
        'R': [[(0,.9),(0,3.5)],[(1.8,0),(1.85,0),(2.4,.55),(2.4,1.25),(1.85,1.8),(0,1.8)],
              [(1.1,1.8),(2.4,3.5)]],
        'T': [[(0,0),(2.4,0)],[(1.2,0),(1.2,3.5)]],
        'U': [[(0,0),(0,2.9),(.6,3.5),(1.8,3.5),(2.4,2.9),(2.4,0)]]
    })
    # Fixed face beside each free end. The split R retains its counter.
    for word,x0,y in [('RESET',-23.0,-8.22),('USER',-3.4,8.22)]:
        scale=.46
        advance=2.04
        radius=.22
        for index,ch in enumerate(word):
            for line in glyphs[ch]:
                for a,b in zip(line,line[1:]):
                    def point(v):
                        return (x0+index*advance+scale*v[0],y+scale*(v[1]-1.75))
                    stroke(point(a),point(b),radius,2.4)

def buttons(op,pad):
    for y,sign in [(-8.22,1),(8.22,-1)]:
        x=-8.78
        # Free the tongue on three sides. Rejoin it to the plate at its rounded root.
        op('cut',pad(x+sign*4.2,y,15.6,5.7,1.6,-1,3))
        op('add',pad(x+sign*5.0,y,15.5,4.2,1.3,0,1.2))
        # An interior boss transfers a press to the centre of the switch.
        op('add',f'cone(1.5,.82,4.65,at=({x},{y},3.475))')
        # Two small shelves catch the tongue at 0.70 mm of inward travel.
        for side in [-1,1]:
            op('add',pad(x,y+side*2.65,2.8,1.9,.32,1.9,2.8))
