diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
hole_diameter=param("centre_hole_diameter_mm",34.9)
ring_diameter=param("outer_ring_diameter_mm",49.0)
long_pts=[(-4.1,75),(4.1,75),(4.1,65.2),(7.3,68.2),(11.5,62.6),(4.1,57.2),(4.1,51),(16.2,58.7),(20.1,52.4),(4.1,41.3),(4.1,21.5),(-4.1,21.5),(-4.1,41.3),(-20.1,52.4),(-16.2,58.7),(-4.1,51),(-4.1,57.2),(-11.5,62.6),(-7.3,68.2),(-4.1,65.2)]
short_pts=[(21.5,-4.1),(31,-4.1),(36.5,-11.5),(42,-7.4),(39,-4.1),(45.5,-4.1),(45.5,4.1),(39,4.1),(42,7.4),(36.5,11.5),(31,4.1),(21.5,4.1)]
assert set(long_pts)==set((-x,y) for x,y in long_pts)
assert set(short_pts)==set((x,-y) for x,y in short_pts)
def prism(points):
    face=Face(Wire.make_polygon([Vector(x,y,0) for x,y in points],close=True))
    return extrude(face,amount=thickness,dir=(0,0,1))
long_master=prism(long_pts)
short_master=prism(short_pts)
arms=[Rot(0,0,60*k)*a for k in range(6) for a in [long_master,short_master]]
ring=extrude(Face(Wire.make_circle(ring_diameter/2)),amount=thickness,dir=(0,0,1))
body=ring.fuse(*arms).clean()
hole=extrude(Face(Wire.make_circle(hole_diameter/2)),amount=thickness,dir=(0,0,1))
body=body.cut(hole).clean()
assert len(body.solids())==1
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#f4f1e8")
publish("coaster",body,"圆环粗枝雪花杯垫",material="petg",process="fdm",print_up="+z")