# Rebuild from self-symmetric branch masters and self-symmetric half-hole masters.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
master={"order":8,"phase_deg":90,"curved":True,"outer_half":[[[74.84233287,0],[74.84233287,0.53979749],[74.17433447,1.25366102],[73.80845732,1.58380514]],[[73.80845732,1.58380514],[72.46357046,2.79734493],[70.24056826,3.2831519],[68.51362418,2.72982263]],[[68.51362418,2.72982263],[67.77470734,2.49306665],[66.57779665,1.72936407],[65.80105571,2.1610317]],[[65.80105571,2.1610317],[65.35371372,2.40963847],[65.45081934,2.96251721],[65.58792474,3.36472309]],[[65.58792474,3.36472309],[65.90622847,4.29848381],[66.35063394,5.24465207],[66.28667853,6.25774164]],[[66.28667853,6.25774164],[66.23042379,7.14884825],[65.54816407,7.6086219],[64.68728952,7.42573189]],[[64.68728952,7.42573189],[63.87952462,7.25412486],[63.4212244,6.49120111],[62.95045478,5.88278203]],[[62.95045478,5.88278203],[61.96522368,4.60947685],[61.13995698,3.07803135],[60.04680346,1.90776174]],[[60.04680346,1.90776174],[59.38816059,1.20265516],[58.02830024,0.5885199],[57.22060284,1.44418362]],[[57.22060284,1.44418362],[56.78691809,1.90362338],[57.00661686,2.57673711],[57.23252796,3.07929528]],[[57.23252796,3.07929528],[57.77997282,4.29713225],[58.78205521,5.214658],[59.41617608,6.37776553]],[[59.41617608,6.37776553],[59.84118684,7.15732229],[59.95764913,8.12989866],[59.02922603,8.59031778]],[[59.02922603,8.59031778],[57.9018803,9.14938565],[56.47107346,8.63679642],[55.64940893,7.78617292]],[[55.64940893,7.78617292],[54.22187946,6.30833121],[53.78207526,4.15407889],[52.39939139,2.622744]],[[52.39939139,2.622744],[51.33654078,1.44562732],[49.78984805,0.58474583],[48.37537215,1.80385897]],[[48.37537215,1.80385897],[47.73554291,2.3553171],[47.78876326,3.12809223],[48.16049473,3.8207552]],[[48.16049473,3.8207552],[49.04497558,5.46884577],[50.36395385,6.70765068],[51.04046897,8.50766327]],[[51.04046897,8.50766327],[51.41198431,9.49615895],[51.53805936,10.92612087],[50.29135522,11.31823667]],[[50.29135522,11.31823667],[48.60539781,11.84850725],[47.6440366,10.52138811],[46.70014576,9.38192138]],[[46.70014576,9.38192138],[45.75207512,8.2374088],[44.87665516,7.04620286],[44.14710518,5.74922706]],[[44.14710518,5.74922706],[43.35770086,4.3458437],[42.5600014,2.61792941],[40.99375717,1.93572055]],[[40.99375717,1.93572055],[39.74167571,1.39035155],[37.93109479,1.34360785],[36.61288724,1.64871884]],[[36.61288724,1.64871884],[35.98717001,1.79354672],[35.27624248,2.13578027],[35.23951976,2.86586]],[[35.23951976,2.86586],[35.18674714,3.91502574],[35.99596434,4.91790344],[36.18158442,5.93698788]],[[36.18158442,5.93698788],[36.29055414,6.5352493],[36.14108907,7.12497392],[35.51940986,7.34707668]],[[35.51940986,7.34707668],[33.55705373,8.04815323],[32.19038729,5.63481333],[31.34103048,4.28512744]],[[31.34103048,4.28512744],[31.04456491,3.81402343],[30.57693105,2.84259283],[29.91612027,2.843588]],[[29.91612027,2.843588],[29.21515334,2.84464364],[29.45683889,3.8118703],[29.62320838,4.1854826]],[[29.62320838,4.1854826],[30.24399751,5.57957505],[31.60659827,6.96365186],[30.89552331,8.60651406]],[[30.89552331,8.60651406],[30.35918931,9.84565606],[28.91767609,9.1905821],[27.93087176,9.1151198]],[[27.93087176,9.1151198],[27.03898212,9.04691576],[26.05020543,9.83005529],[25.71069055,10.64971672]]],"holes":[{"kind":"boundary","chain":[[[9.6450009,3.99509018],[10.17271904,2.7210659],[11.46703395,3.03412396],[12.58880429,2.89706175]],[[12.58880429,2.89706175],[13.59884283,2.77365137],[14.51658826,2.18407975],[15.56087846,2.4187477]],[[15.56087846,2.4187477],[17.24637682,2.79750491],[17.91837498,4.60899372],[18.76338991,5.89926108]],[[18.76338991,5.89926108],[19.1705608,6.52097709],[19.66601434,7.25103425],[19.34962096,8.01487543]]]}],"centre_hole_diameter":0,"tiny_holes":False}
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
def key(seg):
    return min(tuple(round(v,5) for p in seg for v in p),tuple(round(v,5) for p in reversed(seg) for v in p))
def difference(a,b):
    return max(abs(x-y) for p,q in zip(a,b) for x,y in zip(p,q))
def symmetry_check(chain,fn):
    keys={key(seg) for seg in chain}
    for seg in mapped(chain,fn):
        if key(seg) not in keys:
            assert any(len(seg)==len(q) and min(difference(seg,q),difference(seg,list(reversed(q))))<1e-6 for q in chain),"Mirror and rigid-copy geometry must match"
if "long_half" in master:
    long_half=master["long_half"]
    short_half=master["short_half"]
    long_branch=mapped(reverse_chain(long_half),reflect_axis)+long_half
    short_branch=short_half+mapped(reverse_chain(short_half),reflect_boundary)
    symmetry_check(long_branch,reflect_axis)
    symmetry_check(short_branch,reflect_boundary)
    pattern=long_branch+short_branch
else:
    half=master["outer_half"]
    pattern=mapped(reverse_chain(half),reflect_axis)+half
    symmetry_check(pattern,reflect_axis)
outer=[seg for k in range(n) for seg in mapped(pattern,lambda p:rotate(p,k))]
holes=[]
for item in master["holes"]:
    half_hole=item["chain"]
    loop=half_hole+mapped(reverse_chain(half_hole),reflect_boundary)
    symmetry_check(loop,reflect_boundary)
    holes.extend(mapped(loop,lambda p:rotate(p,k)) for k in range(n))
for fn in [lambda p:rotate(p,1),reflect_axis,reflect_boundary]:
    symmetry_check(outer,fn)
maximum_join_error=0.0
for loop in [outer]+holes:
    for a,b in zip(loop,loop[1:]+loop[:1]):
        assert math.hypot(a[-1][0]-b[0][0],a[-1][1]-b[0][1])<1e-6,"Closed contours required"
        # The six terminal points are deliberate single plan-view corners.
        at_tip=False
        if master["curved"] and not at_tip:
            ux,uy=a[-1][0]-a[-2][0],a[-1][1]-a[-2][1]
            vx,vy=b[1][0]-b[0][0],b[1][1]-b[0][1]
            nu,nv=math.hypot(ux,uy),math.hypot(vx,vy)
            if nu>1e-7 and nv>1e-7:
                assert ux*vx+uy*vy>0
                maximum_join_error=max(maximum_join_error,abs(ux*vy-uy*vx)/(nu*nv))
assert not master["curved"] or maximum_join_error<.0001
phase_angle=math.radians(master["phase_deg"])
def phase(p):
    return [math.cos(phase_angle)*p[0]-math.sin(phase_angle)*p[1],math.sin(phase_angle)*p[0]+math.cos(phase_angle)*p[1]]
def wire(chain):
    edges=[]
    for seg in mapped(chain,phase):
        points=[Vector(x,y,0) for x,y in seg]
        edges.append(Edge.make_line(*points) if len(points)==2 else Edge.make_bezier(*points))
    return Wire(edges)
inner=[wire(loop) for loop in holes]
if master["tiny_holes"]:
    tiny_diameter=param("centre_micro_hole_diameter_mm",1.8)
    tiny_radius=param("centre_micro_hole_radius_mm",4.0)
    circle=Pos(tiny_radius,0,0)*Wire.make_circle(tiny_diameter/2)
    inner.extend(Rot(0,0,master["phase_deg"]+30+60*k)*circle for k in range(6))
profile=Face(wire(outer),inner)
assert len(profile.inner_wires())==8
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#f4f1e8")
publish("coaster",body,"八向花芯羽枝雪花杯垫",material="petg",process="fdm",print_up="+z")