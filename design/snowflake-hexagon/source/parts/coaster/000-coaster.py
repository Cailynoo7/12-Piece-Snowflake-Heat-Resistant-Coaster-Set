# Rebuild from self-symmetric branch masters and self-symmetric half-hole masters.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
master={"order":6,"phase_deg":90,"curved":False,"outer_half":[[[74.98023472,0],[72.94928694,2.32108317]],[[72.94928694,2.32108317],[68.88739139,4.64216634]],[[68.88739139,4.64216634],[50.75392911,2.03094778]],[[50.75392911,2.03094778],[50.60886141,3.19148936]],[[50.60886141,3.19148936],[56.26650164,10.29980658]],[[56.26650164,10.29980658],[57.13690783,12.76595745]],[[57.13690783,12.76595745],[49.88352292,9.86460348]],[[49.88352292,9.86460348],[43.93574729,3.33655706]],[[43.93574729,3.33655706],[31.31485754,3.19148936]],[[31.31485754,3.19148936],[27.83323279,4.49709865]],[[27.83323279,4.49709865],[27.10789429,11.02514507]],[[27.10789429,11.02514507],[27.97830048,12.91102515]],[[27.97830048,12.91102515],[41.03439333,13.05609284]],[[41.03439333,13.05609284],[41.32452872,14.36170213]],[[41.32452872,14.36170213],[39.14851325,18.85880077]],[[39.14851325,18.85880077],[44.66108578,20.59961315]],[[44.66108578,20.59961315],[50.02859062,21.03481625]],[[50.02859062,21.03481625],[51.3341999,23.06576402]],[[51.3341999,23.06576402],[52.1340258,30.09959383]]],"holes":[{"kind":"boundary","chain":[[[7.27647022,4.20107204],[10.71524439,1.30560928]],[[10.71524439,1.30560928],[17.24329081,1.74081238]],[[17.24329081,1.74081238],[19.70944168,2.46615087]],[[19.70944168,2.46615087],[20.86998327,3.91682785]],[[20.86998327,3.91682785],[20.46647154,11.81632285]]]}],"centre_hole_diameter":0,"tiny_holes":False,"long_half":[[[74.98023472,0],[72.94928694,2.32108317]],[[72.94928694,2.32108317],[68.88739139,4.64216634]],[[68.88739139,4.64216634],[50.75392911,2.03094778]],[[50.75392911,2.03094778],[50.60886141,3.19148936]],[[50.60886141,3.19148936],[56.26650164,10.29980658]],[[56.26650164,10.29980658],[57.13690783,12.76595745]],[[57.13690783,12.76595745],[49.88352292,9.86460348]],[[49.88352292,9.86460348],[43.93574729,3.33655706]],[[43.93574729,3.33655706],[31.31485754,3.19148936]],[[31.31485754,3.19148936],[27.83323279,4.49709865]],[[27.83323279,4.49709865],[27.5137669,7.37229162]]],"short_half":[[[27.5137669,7.37229162],[27.10789429,11.02514507]],[[27.10789429,11.02514507],[27.97830048,12.91102515]],[[27.97830048,12.91102515],[41.03439333,13.05609284]],[[41.03439333,13.05609284],[41.32452872,14.36170213]],[[41.32452872,14.36170213],[39.14851325,18.85880077]],[[39.14851325,18.85880077],[44.66108578,20.59961315]],[[44.66108578,20.59961315],[50.02859062,21.03481625]],[[50.02859062,21.03481625],[51.3341999,23.06576402]],[[51.3341999,23.06576402],[52.1340258,30.09959383]]]}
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
        if master["curved"]:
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
assert len(profile.inner_wires())==6
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#eeeae2")
publish("coaster",body,"六角环雪花杯垫",material="petg",process="fdm",print_up="+z")