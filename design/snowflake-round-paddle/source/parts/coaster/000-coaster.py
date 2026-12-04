# Rebuild from self-symmetric branch masters and self-symmetric half-hole masters.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
master={"order":6,"phase_deg":43.5,"curved":True,"outer_half":[[[76.92338239,0],[76.92338239,1.09247783],[76.27223393,2.35530282],[75.41334125,3.00635453]],[[75.41334125,3.00635453],[74.85905896,3.42650765],[74.09935605,3.62833652],[73.68057772,4.21184425]],[[73.68057772,4.21184425],[72.97315165,5.19754135],[74.04549835,6.18112055],[74.29460395,7.11718703]],[[74.29460395,7.11718703],[74.75534176,8.84850596],[73.48345759,11.10006021],[71.72684752,11.525364]],[[71.72684752,11.525364],[70.339801,11.86119045],[69.36019664,10.91740867],[68.50078283,9.97844112]],[[68.50078283,9.97844112],[67.08228939,8.4286414],[65.73540575,7.07446455],[64.6257604,5.28273235]],[[64.6257604,5.28273235],[64.1057521,4.44308064],[62.55708805,3.30649776],[61.58993787,4.14540334]],[[61.58993787,4.14540334],[60.74822913,4.87550109],[61.42806582,6.17613007],[61.97052754,6.85338563]],[[61.97052754,6.85338563],[63.19773238,8.38553302],[64.84371102,9.55621343],[65.60630933,11.42662217]],[[65.60630933,11.42662217],[65.89121103,12.12539453],[66.18425469,12.97187902],[65.88991984,13.71314379]],[[65.88991984,13.71314379],[65.62863791,14.37116677],[65.01402197,14.85688401],[64.50917265,15.32562475]],[[64.50917265,15.32562475],[63.9298389,15.86352253],[63.31211305,16.39948644],[62.47908917,16.41570793]],[[62.47908917,16.41570793],[60.54371281,16.45339556],[59.61290852,14.54084726],[58.70579795,13.15580326]],[[58.70579795,13.15580326],[57.79513981,11.76534256],[56.49641486,10.74885111],[55.43880909,9.48588924]],[[55.43880909,9.48588924],[54.74165632,8.65336979],[54.35272755,7.62669666],[53.69572493,6.76546874]],[[53.69572493,6.76546874],[53.05908587,5.93093427],[51.29570544,3.38881905],[50.00306095,4.29476559]],[[50.00306095,4.29476559],[48.56447795,5.30299276],[50.72637727,7.32722695],[51.35114695,8.13059553]],[[51.35114695,8.13059553],[51.99154529,8.95406045],[52.36082544,9.94431403],[53.02836424,10.75089491]],[[53.02836424,10.75089491],[53.66630705,11.52171524],[54.43533747,12.17589768],[55.04336029,12.97266022]],[[55.04336029,12.97266022],[55.50759915,13.58100604],[55.78132468,14.29330645],[56.1974991,14.93031917]],[[56.1974991,14.93031917],[56.54180607,15.45732877],[57.01126987,15.92241597],[57.21478436,16.53018354]],[[57.21478436,16.53018354],[57.79697208,18.26880578],[56.02922672,20.26344623],[54.36322796,20.49838164]],[[54.36322796,20.49838164],[51.65929484,20.87968423],[50.49675408,18.20699866],[49.19238808,16.39176177]],[[49.19238808,16.39176177],[48.53451583,15.47622581],[47.68052912,14.74363606],[46.96179669,13.88146597]],[[46.96179669,13.88146597],[46.36667437,13.16757488],[46.04953323,12.29513209],[45.51218397,11.5450818]],[[45.51218397,11.5450818],[44.9280693,10.72975477],[44.17026661,10.06872644],[43.63225761,9.21534348]],[[43.63225761,9.21534348],[42.92302847,8.09037335],[42.07244232,7.09444771],[41.31449583,6.00636701]],[[41.31449583,6.00636701],[40.9002827,5.41173754],[40.57962662,4.6376391],[39.92249869,4.26753292]],[[39.92249869,4.26753292],[38.90417424,3.6939944],[36.9266662,3.79171248],[35.7984824,3.95794018]],[[35.7984824,3.95794018],[35.18447533,4.04840858],[34.65887772,4.38891349],[34.69481272,5.07151541]],[[34.69481272,5.07151541],[34.83242831,7.68558762],[38.79690209,9.57663667],[36.56553021,12.35519569]],[[36.56553021,12.35519569],[36.29214638,12.69561994],[35.955978,12.98426579],[35.58541181,13.21420927]],[[35.58541181,13.21420927],[35.11360194,13.50697642],[34.58153514,13.7080578],[34.03153426,13.78831039]],[[34.03153426,13.78831039],[31.53428515,14.15269288],[30.31231866,11.58720212],[29.24310749,9.8013023]],[[29.24310749,9.8013023],[28.6573678,8.82294327],[27.81235183,8.10040045],[27.10694505,7.21974361]],[[27.10694505,7.21974361],[26.5328135,6.50297578],[26.25234651,5.58568355],[25.62598497,4.91162913]],[[25.62598497,4.91162913],[24.49251242,3.69185089],[22.55946094,3.64576226],[21.02661235,3.84643959]],[[21.02661235,3.84643959],[19.80655722,4.00616666],[18.64875625,4.15012962],[17.83956396,5.17495428]],[[17.83956396,5.17495428],[16.92190805,6.33714578],[16.28835206,7.7022505],[15.55143634,8.97862596]]],"holes":[],"centre_hole_diameter":0,"tiny_holes":False}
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
assert len(profile.inner_wires())==0
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#f4f1e8")
publish("coaster",body,"圆头宽枝雪花杯垫",material="petg",process="fdm",print_up="+z")