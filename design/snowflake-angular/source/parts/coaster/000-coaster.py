# Exact repeated mirrored master branches; preserve intended curve/straight-edge character.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
centre_hole=0.0
master={"order":8,"phase_deg":90,"curved":False,"outer_half":[[[75.00656384,0],[75.00656384,2.6]],[[75.00656384,2.6],[60.74378341,2.6]],[[60.74378341,2.6],[66.16781384,8.02403043]],[[66.16781384,8.02403043],[62.02581384,12.16603043]],[[62.02581384,12.16603043],[52.45978341,2.6]],[[52.45978341,2.6],[44.81678341,2.6]],[[44.81678341,2.6],[55.65251384,13.43573043]],[[55.65251384,13.43573043],[51.67071384,17.41753043]],[[51.67071384,17.41753043],[36.85318341,2.6]],[[36.85318341,2.6],[31.44146384,2.6]],[[31.44146384,2.6],[31.44146384,3.91903043]],[[31.44146384,3.91903043],[34.91781384,7.39538043]],[[34.91781384,7.39538043],[34.91781384,9.1749856]],[[34.91781384,9.1749856],[31.17831749,12.91448195]]],"holes":[{"kind":"boundary","chain":[[[8.74875288,3.6238521],[9.32606384,2.66158043]],[[9.32606384,2.66158043],[11.24916384,2.21778043]],[[11.24916384,2.21778043],[21.60416384,2.51368043]],[[21.60416384,2.51368043],[29.14856384,9.91008043]],[[29.14856384,9.91008043],[29.70068334,12.30242585]]]}],"centre_hole_diameter":0}
n=master["order"]
h=math.pi/n
c,s=math.cos(2*h),math.sin(2*h)
def mapped(chain,fn):
    return [[fn(p) for p in seg] for seg in chain]
def reverse_chain(chain):
    return [list(reversed(seg)) for seg in reversed(chain)]
def rotate(p,k):
    a=2*h*k
    return [math.cos(a)*p[0]-math.sin(a)*p[1],math.sin(a)*p[0]+math.cos(a)*p[1]]
def reflect_axis(p):
    return [p[0],-p[1]]
def reflect_boundary(p):
    return [c*p[0]+s*p[1],s*p[0]-c*p[1]]
half=master["outer_half"]
sector=half+mapped(reverse_chain(half),reflect_boundary)
outer=[seg for k in range(n) for seg in mapped(sector,lambda p:rotate(p,k))]
holes=[]
for item in master["holes"]:
    half_hole=item["chain"]
    mirrored=reflect_boundary if item["kind"]=="boundary" else reflect_axis
    loop=half_hole+mapped(reverse_chain(half_hole),mirrored)
    holes.extend(mapped(loop,lambda p:rotate(p,k)) for k in range(n))
all_curves=outer+[seg for loop in holes for seg in loop]
def key(seg):
    return min(tuple(round(v,5) for p in seg for v in p),tuple(round(v,5) for p in reversed(seg) for v in p))
keys={key(seg) for seg in all_curves}
def difference(a,b):
    return max(abs(x-y) for p,q in zip(a,b) for x,y in zip(p,q))
for fn in [lambda p:rotate(p,1),reflect_axis,reflect_boundary]:
    for seg in mapped(all_curves,fn):
        if key(seg) not in keys:
            assert any(len(seg)==len(q) and min(difference(seg,q),difference(seg,list(reversed(q))))<1e-6 for q in all_curves),"Rotation and mirror copies must match"
maximum_join_error=0.0
for loop in [outer]+holes:
    for a,b in zip(loop,loop[1:]+loop[:1]):
        assert math.hypot(a[-1][0]-b[0][0],a[-1][1]-b[0][1])<1e-6
        if master["curved"]:
            ux,uy=a[-1][0]-a[-2][0],a[-1][1]-a[-2][1]
            vx,vy=b[1][0]-b[0][0],b[1][1]-b[0][1]
            nu,nv=math.hypot(ux,uy),math.hypot(vx,vy)
            if nu>1e-7 and nv>1e-7:
                assert ux*vx+uy*vy>0
                maximum_join_error=max(maximum_join_error,abs(ux*vy-uy*vx)/(nu*nv))
assert not master["curved"] or maximum_join_error<.0001
# Return the original on-screen orientation: the master branch points upward.
def phase(p):
    return [-p[1],p[0]]
def wire(chain):
    edges=[]
    for seg in mapped(chain,phase):
        points=[Vector(x,y,0) for x,y in seg]
        edges.append(Edge.make_line(*points) if len(points)==2 else Edge.make_bezier(*points))
    return Wire(edges)
inner=[wire(loop) for loop in holes]
if centre_hole>0:inner.append(Wire.make_circle(centre_hole/2))
profile=Face(wire(outer),inner)
assert len(profile.inner_wires())==8
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#eeeae2")
publish("coaster",body,"八向直角雪花杯垫",material="petg",process="fdm",print_up="+z")