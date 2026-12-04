# Exact repeated mirrored master branches; preserve intended curve/straight-edge character.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
centre_hole=0.0
master={"order":6,"phase_deg":90,"curved":False,"outer_half":[[[74.90642346,0],[74.85641936,0.87248006],[74.24151773,1.49904357],[73.59863071,2.02103295]],[[73.59863071,2.02103295],[73.45257299,2.1396239],[73.2811355,2.33716662],[73.11132346,2.4167]],[[73.11132346,2.4167],[62.57202346,7.3529]],[[62.57202346,7.3529],[62.44693654,7.41148587],[62.06904686,7.31030416],[61.92807889,7.29834891]],[[61.92807889,7.29834891],[61.35526913,7.24976993],[60.84694223,7.09037817],[60.30135931,6.91711052]],[[60.30135931,6.91711052],[60.10578761,6.85500035],[59.86804202,6.81444938],[59.68542346,6.7215]],[[59.68542346,6.7215],[50.17092346,1.8788]],[[50.17092346,1.8788],[39.75262346,1.6969]],[[39.75262346,1.6969],[39.51053409,1.6926732],[39.24790544,1.73679029],[39.00749725,1.76567026]],[[39.00749725,1.76567026],[38.88315044,1.78060791],[38.76522048,1.80439996],[38.64748355,1.84798333]],[[38.64748355,1.84798333],[38.53420138,1.88991765],[38.41454234,1.94007472],[38.31158214,2.00380386]],[[38.31158214,2.00380386],[37.58287051,2.45485355],[38.45698891,3.32566994],[38.76776464,3.75064523]],[[38.76776464,3.75064523],[38.95992143,4.01341315],[39.13657163,4.31698605],[39.35692346,4.5563]],[[39.35692346,4.5563],[53.40162346,19.8096]],[[53.40162346,19.8096],[53.50433619,19.92115155],[53.55340996,20.24750523],[53.60152002,20.39315468]],[[53.60152002,20.39315468],[53.91090745,21.32980093],[53.5775974,22.48224927],[52.57026657,22.79188647]],[[52.57026657,22.79188647],[51.83522944,23.01782499],[51.10285911,22.60135085],[50.55181861,22.1763031]],[[50.55181861,22.1763031],[50.39773411,22.05744927],[50.19435722,21.94295936],[50.06332346,21.7995]],[[50.06332346,21.7995],[35.05712346,5.3703]],[[35.05712346,5.3703],[31.20552346,1.8984]],[[31.20552346,1.8984],[28.02412346,1.7453]],[[28.02412346,1.7453],[27.99217643,1.7437626],[27.84818135,1.85874117],[27.81286854,1.8818793]],[[27.81286854,1.8818793],[27.58486955,2.03127184],[27.47587859,2.1637864],[27.42256136,2.43426179]],[[27.42256136,2.43426179],[27.41662132,2.46439528],[27.36565881,2.66928706],[27.37682346,2.6815]],[[27.37682346,2.6815],[39.28282346,15.7054]],[[39.28282346,15.7054],[39.33921475,15.76708608],[39.33653946,15.86368831],[39.36339746,15.94283247]],[[39.36339746,15.94283247],[39.4551268,16.2131371],[39.56516143,16.48252216],[39.58784782,16.76955864]],[[39.58784782,16.76955864],[39.62315827,17.21631928],[39.70521342,17.81667422],[39.44878379,18.21225149]],[[39.44878379,18.21225149],[38.87791258,19.09289733],[37.1658494,19.09972183],[36.47222346,18.3573]],[[36.47222346,18.3573],[23.67602346,4.6609]],[[23.67602346,4.6609],[20.52982346,1.8991]],[[20.52982346,1.8991],[13.20752346,1.9611]],[[13.20752346,1.9611],[13.18669223,1.96127638],[13.05514076,2.2336653],[13.04051981,2.26309494]],[[13.04051981,2.26309494],[12.82935002,2.68814614],[13.14448143,3.151307],[13.43902346,3.4593]],[[13.43902346,3.4593],[18.09442346,8.3273]],[[18.09442346,8.3273],[21.90622346,9.0234]],[[21.90622346,9.0234],[22.15107047,9.06811326],[22.45362163,9.30517817],[22.67607114,9.41968895]],[[22.67607114,9.41968895],[23.86353244,10.03096081],[24.55638623,11.12542857],[24.68936386,12.44436429]],[[24.68936386,12.44436429],[24.74590849,13.00520095],[24.74977879,13.60983957],[24.4555675,14.11942848]]],"holes":[],"centre_hole_diameter":0}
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
    if item["kind"]=="full":
        loop=item["chain"]
        for k in range(n):
            holes.append(mapped(loop,lambda p:rotate(p,k)))
            holes.append(mapped(mapped(loop,reflect_boundary),lambda p:rotate(p,k)))
    else:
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
assert len(profile.inner_wires())==0
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#eeeae2")
publish("coaster",body,"六向菱形细枝雪花杯垫",material="petg",process="fdm",print_up="+z")