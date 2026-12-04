# Rebuild from self-symmetric branch masters and self-symmetric half-hole masters.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
master={"order":6,"phase_deg":55,"curved":True,"outer_half":[[[78.3,0],[76.7,0.8],[74.66461447,2.48896651],[73.54303519,3.02047582]],[[73.54303519,3.02047582],[71.83294593,3.8308763],[73.18207118,7.13108997],[71.06472893,7.22934132]],[[71.06472893,7.22934132],[69.78299701,7.28881772],[68.84309637,6.16287524],[68.07858587,5.29273394]],[[68.07858587,5.29273394],[67.08407994,4.16081923],[66.12298775,3.36185237],[64.53081566,3.60945799]],[[64.53081566,3.60945799],[64.14315542,3.66974472],[63.74659051,3.76375167],[63.39688563,3.94666327]],[[63.39688563,3.94666327],[61.74711717,4.80956743],[62.64130928,7.11863273],[62.61182171,8.54990381]],[[62.61182171,8.54990381],[62.58721969,9.74403954],[61.86186388,10.50145336],[60.64703092,10.42295986]],[[60.64703092,10.42295986],[58.53864117,10.28673134],[56.98961046,8.5897211],[55.90681915,6.92892458]],[[55.90681915,6.92892458],[55.38653028,6.13090012],[55.00507729,5.06566572],[54.1288152,4.58299801]],[[54.1288152,4.58299801],[53.2562073,4.10234313],[52.25623966,4.44126792],[51.3334193,4.52978271]],[[51.3334193,4.52978271],[50.77634937,4.58321557],[50.11361114,4.46440485],[49.59501714,4.7132383]],[[49.59501714,4.7132383],[48.63508032,5.17383831],[49.43526527,6.48967055],[49.76733888,7.10836945]],[[49.76733888,7.10836945],[50.85121103,9.12777263],[52.3183516,10.92639102],[52.63457047,13.2649302]],[[52.63457047,13.2649302],[52.75063412,14.12325782],[52.8354892,15.46054869],[51.71665093,15.65888296]],[[51.71665093,15.65888296],[50.16998498,15.9330574],[48.75516601,14.49860055],[47.77764212,13.51176454]],[[47.77764212,13.51176454],[46.82490174,12.54994814],[45.64790024,11.78406907],[44.87275872,10.65938552]],[[44.87275872,10.65938552],[43.7140272,8.97813601],[43.08337634,6.96605715],[41.72665174,5.4138629]],[[41.72665174,5.4138629],[40.66430157,4.19845497],[39.09832622,4.00524036],[37.56746271,4.21421717]],[[37.56746271,4.21421717],[36.98315835,4.29398003],[36.26355333,4.41769225],[35.83325563,4.85953747]],[[35.83325563,4.85953747],[35.31020769,5.396622],[35.70426426,6.05361631],[36.09816895,6.52531196]],[[36.09816895,6.52531196],[37.17747157,7.81776256],[38.28631278,9.08065188],[39.34523877,10.39124898]],[[39.34523877,10.39124898],[41.00315917,12.44320131],[42.84714382,14.37648805],[44.28300553,16.59792945]],[[44.28300553,16.59792945],[45.35118417,18.25052331],[46.07334261,20.09130418],[46.98619689,21.82820083]],[[46.98619689,21.82820083],[47.91761697,23.60042279],[49.24673994,25.78141915],[48.09873692,27.76981871]]],"holes":[{"kind":"boundary","chain":[[[10.16396997,5.8681708],[10.91667503,4.5644474],[10.36997424,3.05983633],[12.02671941,2.33066741]],[[12.02671941,2.33066741],[12.28104574,2.21873296],[12.55481396,2.14356092],[12.83347238,2.13310894]],[[12.83347238,2.13310894],[13.67207321,2.10165454],[14.33096994,2.67478978],[14.80638573,3.30686035]],[[14.80638573,3.30686035],[15.48788215,4.2129174],[15.90353084,5.27787961],[16.45224986,6.26201389]],[[16.45224986,6.26201389],[16.82695117,6.93404529],[17.31333951,7.52624651],[17.73708087,8.1658175]],[[17.73708087,8.1658175],[18.10533962,8.7216462],[18.83573153,9.94091946],[18.43134304,10.64134087]]]},{"kind":"boundary","chain":[[[26.46158698,15.27760437],[28.09645286,12.4459336],[25.52111415,9.16464662],[23.91818337,6.91411641]],[[23.91818337,6.91411641],[23.37102608,6.14590231],[22.0092987,4.48872531],[23.34990504,3.77174899]],[[23.34990504,3.77174899],[23.83972935,3.50978362],[24.45712322,3.5449411],[24.98871119,3.62424485]],[[24.98871119,3.62424485],[26.18964435,3.80340335],[27.47510798,4.28321026],[28.23378062,5.27131598]],[[28.23378062,5.27131598],[29.08681856,6.38232436],[29.59838789,7.74085699],[30.26251237,8.96578719]],[[30.26251237,8.96578719],[31.93982526,12.05947111],[33.5738782,15.2685938],[35.9813834,17.87078338]],[[35.9813834,17.87078338],[37.09871103,19.07846438],[38.34569775,20.17733247],[39.40048761,21.44170534]],[[39.40048761,21.44170534],[39.67658147,21.77265806],[40.23789723,22.60231357],[39.96551179,23.07409899]]]}],"centre_hole_diameter":0,"tiny_holes":True}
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
        at_tip=abs(math.hypot(*a[-1])-master["outer_half"][0][0][0])<1e-6 and abs(math.sin(n*math.atan2(a[-1][1],a[-1][0])))<1e-6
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
assert len(profile.inner_wires())==18
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#f4f1e8")
publish("coaster",body,"花瓣镂空羽枝雪花杯垫",material="petg",process="fdm",print_up="+z")