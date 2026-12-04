# Two independent mirrored branch masters, six copies each, three rounded terminal peaks per branch.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
tip_radius=param("terminal_round_radius_mm",1.5)
definitions={"large":{"vertices":[[37.06754293,-9.93221819],[30.16924008,-5.0049],[28.10844008,-2.3552],[33.84934008,-2.9441],[46.36164008,-10.3042],[47.09764008,-9.421],[43.12314008,-3.8273],[44.30074008,-3.0913],[49.01124008,-3.5329],[67.10163543,-17.50356785],[61.52354008,-5.1521],[64.17324008,-3.2385],[72.26934008,-1.472],[74.91904008,0],[72.26934008,1.472],[64.17324008,3.2385],[61.52354008,5.1521],[67.10163543,17.50356785],[49.01124008,3.5329],[44.30074008,3.0913],[43.12314008,3.8273],[47.09764008,9.421],[46.36164008,10.3042],[33.84934008,2.9441],[28.10844008,2.3552],[30.16924008,5.0049],[37.06754293,9.93221819],[0,0]],"tips":[13,17,9]},"small":{"vertices":[[53.9346468,-14.45741234],[50.86205019,-4.03882505],[64.87587162,0],[50.86205019,4.03882505],[53.9346468,14.45741234],[40.7698538,2.97142196],[30.60405741,2.0314978],[28.7009759,2.97253168],[29.04397059,3.85044744],[38.56599431,9.78694511],[37.06754293,9.93221819],[0,0],[37.06754293,-9.93221819],[38.56599431,-9.78694511],[29.04397059,-3.85044744],[28.7009759,-2.97253168],[30.60405741,-2.0314978],[40.7698538,-2.97142196]],"tips":[2,4,0]}}
def delta(a,b):
    return [a[0]-b[0],a[1]-b[1]]
def norm(v):
    return math.hypot(v[0],v[1])
def unit(v):
    length=norm(v)
    return [v[0]/length,v[1]/length]
p=definitions["large"]["vertices"]
i=definitions["large"]["tips"][0]
u=unit(delta(p[i],p[i-1]));v=unit(delta(p[(i+1)%len(p)],p[i]))
interior=math.pi-math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1])))
# Compensate the terminal trim in the layout, while retaining an exact 1.5 mm arc radius.
layout_scale=(diameter/2+tip_radius*(1/math.sin(interior/2)-1))/p[i][0]
def rounded_branch(definition):
    vertices=[[x*layout_scale,y*layout_scale] for x,y in definition["vertices"]]
    tips=set(definition["tips"])
    assert len(tips)==3
    assert {(round(x,7),round(y,7)) for x,y in vertices}=={(round(x,7),round(-y,7)) for x,y in vertices},"Each branch must mirror across its own axis"
    nodes=[]
    for j,b in enumerate(vertices):
        if j not in tips:
            nodes.append((b,b,None))
            continue
        a=vertices[j-1];c=vertices[(j+1)%len(vertices)]
        incoming=unit(delta(b,a));outgoing=unit(delta(c,b))
        cross=incoming[0]*outgoing[1]-incoming[1]*outgoing[0]
        assert cross>0,"Round only the three outward terminal peaks"
        turn=math.acos(max(-1,min(1,incoming[0]*outgoing[0]+incoming[1]*outgoing[1])))
        trim=tip_radius*math.tan(turn/2)
        assert trim<norm(delta(b,a))*.98 and trim<norm(delta(c,b))*.98,"Terminal radius must fit both adjacent sides"
        entry=[b[0]-incoming[0]*trim,b[1]-incoming[1]*trim]
        exit=[b[0]+outgoing[0]*trim,b[1]+outgoing[1]*trim]
        centre=[entry[0]-incoming[1]*tip_radius,entry[1]+incoming[0]*tip_radius]
        dx,dy=entry[0]-centre[0],entry[1]-centre[1]
        mid=[centre[0]+dx*math.cos(turn/2)-dy*math.sin(turn/2),centre[1]+dx*math.sin(turn/2)+dy*math.cos(turn/2)]
        for q in [entry,exit,mid]:
            assert abs(norm(delta(q,centre))-tip_radius)<1e-6
        nodes.append((entry,exit,mid))
    segments=[];edges=[];arc_count=0
    for j,(entry,exit,mid) in enumerate(nodes):
        previous=nodes[j-1][1]
        if norm(delta(entry,previous))>1e-7:
            segments.append([previous,entry])
            edges.append(Edge.make_line(Vector(*previous,0),Vector(*entry,0)))
        if mid is not None:
            segments.append([entry,mid,exit])
            edges.append(ThreePointArc(Vector(*entry,0),Vector(*mid,0),Vector(*exit,0)).edge())
            arc_count+=1
    assert arc_count==3
    def key(seg):
        return min(tuple(round(v,5) for q in seg for v in q),tuple(round(v,5) for q in reversed(seg) for v in q))
    keys={key(seg) for seg in segments}
    assert keys=={key([[x,-y] for x,y in seg]) for seg in segments},"Rounded head must remain mirror-symmetric"
    return Face(Wire(edges)),arc_count
large_master,large_arcs=rounded_branch(definitions["large"])
small_master,small_arcs=rounded_branch(definitions["small"])
large_copies=[Rot(0,0,90+60*k)*large_master for k in range(6)]
small_copies=[Rot(0,0,120+60*k)*small_master for k in range(6)]
assert len(large_copies)==6 and len(small_copies)==6
assert 6*large_arcs+6*small_arcs==36
outer_fill=Face(Wire.make_circle(8*layout_scale)).fuse(*(large_copies+small_copies))
if isinstance(outer_fill,ShapeList):
    outer_fill=Sketch(outer_fill)
assert len(outer_fill.faces())==1
outer_face=outer_fill.faces()[0]
assert len(outer_face.inner_wires())==0,"Branch groups must join without accidental gaps"
diamond_length=param("inner_diamond_long_diagonal_mm",18.2)
diamond_width=param("inner_diamond_short_diagonal_mm",6.6)
diamond_radius=param("inner_diamond_centre_radius_mm",19.8)
diamond_angle=param("inner_diamond_offset_deg",13.9)
assert diamond_length>diamond_width>0 and 0<diamond_angle<30
diamond_points=[[-diamond_length/2,0],[0,-diamond_width/2],[diamond_length/2,0],[0,diamond_width/2]]
point_keys={(round(x,9),round(y,9)) for x,y in diamond_points}
assert point_keys=={(round(x,9),round(-y,9)) for x,y in diamond_points},"Each hole must mirror along its long axis"
assert point_keys=={(round(-x,9),round(y,9)) for x,y in diamond_points},"Each hole must mirror along its short axis"
side_lengths=[math.hypot(diamond_points[(i+1)%4][0]-diamond_points[i][0],diamond_points[(i+1)%4][1]-diamond_points[i][1]) for i in range(4)]
assert max(side_lengths)-min(side_lengths)<1e-9,"A true rhombus requires four equal sides"
diamond_master=Wire.make_polygon([Vector(x,y,0) for x,y in diamond_points],close=True)
located_master=Pos(diamond_radius,0,0)*diamond_master
holes=[Rot(0,0,90+60*k+sign*diamond_angle)*located_master for k in range(6) for sign in [-1,1]]
assert len(holes)==12
profile=Face(outer_face.outer_wire(),holes)
assert len(profile.inner_wires())==12
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#eeeae2")
publish("coaster",body,"双母枝圆端冰晶雪花杯垫",material="petg",process="fdm",print_up="+z")