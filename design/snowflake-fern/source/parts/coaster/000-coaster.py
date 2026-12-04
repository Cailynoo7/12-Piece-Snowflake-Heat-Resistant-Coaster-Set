# Exact repeated mirrored master branches; preserve intended curve/straight-edge character.
import math
diameter=param("diameter_mm",150.0)
thickness=param("thickness_mm",4.0)
centre_hole=param("centre_hole_diameter_mm",9.76)
master={"order":6,"phase_deg":90,"curved":True,"outer_half":[[[74.9089779,0],[74.9089779,1.50235781],[73.10573674,1.64290315],[72.03033269,1.6540818]],[[72.03033269,1.6540818],[69.94896034,1.67571732],[67.86717901,1.68138741],[65.78593721,1.71316]],[[65.78593721,1.71316],[64.93833828,1.72609959],[63.74908261,1.69065736],[63.13282337,2.38548577]],[[63.13282337,2.38548577],[62.5854104,3.00269044],[62.82678584,3.85987387],[63.14548015,4.52361864]],[[63.14548015,4.52361864],[63.85997334,6.01169388],[65.43386585,6.94145085],[66.06269013,8.40670999]],[[66.06269013,8.40670999],[66.68709737,9.86167674],[65.33084405,11.02454383],[63.94916817,10.99683854]],[[63.94916817,10.99683854],[60.77312395,10.93315268],[59.62301442,6.39371002],[58.00293492,4.33255843]],[[58.00293492,4.33255843],[57.39439481,3.55834122],[55.88945627,2.62994598],[55.09760507,3.71804886]],[[55.09760507,3.71804886],[54.51366334,4.52045803],[55.01152656,5.69015671],[55.41873627,6.45423343]],[[55.41873627,6.45423343],[56.54328344,8.56430177],[57.64266437,10.73271614],[59.21509062,12.53991328]],[[59.21509062,12.53991328],[60.09301747,13.54891888],[60.47969392,15.34647604],[59.1275754,16.20564911]],[[59.1275754,16.20564911],[57.74551738,17.08384655],[56.40703806,15.95987217],[55.51950182,14.94234077]],[[55.51950182,14.94234077],[54.96862596,14.31077953],[54.61938468,13.53120894],[54.14293523,12.8458755]],[[54.14293523,12.8458755],[52.58116527,10.59939756],[51.2282486,8.28981987],[49.51937738,6.14259695]],[[49.51937738,6.14259695],[48.67347304,5.07970517],[47.00222384,2.35724907],[45.40324327,4.03792072]],[[45.40324327,4.03792072],[44.31234563,5.18455176],[46.08369536,6.96304561],[46.70475323,7.90056588]],[[46.70475323,7.90056588],[47.41786565,8.97704743],[47.67646209,10.25724553],[48.34302032,11.35115539]],[[48.34302032,11.35115539],[49.49468581,13.24119016],[50.92526788,14.8796062],[51.75744847,16.97053208]],[[51.75744847,16.97053208],[52.20202925,18.08757985],[51.89661132,19.52024352],[50.7795312,20.12383634]],[[50.7795312,20.12383634],[48.58118217,21.31167208],[47.02511299,18.29055442],[46.08582118,16.83419706]],[[46.08582118,16.83419706],[44.69169703,14.67262923],[43.08602988,12.69083276],[41.65188997,10.56545317]],[[41.65188997,10.56545317],[40.82424842,9.33889747],[40.22539225,7.96739031],[39.35355216,6.76932953]],[[39.35355216,6.76932953],[38.5593058,5.67789611],[37.58352735,3.99152253],[36.08570358,3.88273933]],[[36.08570358,3.88273933],[33.86328701,3.72133076],[34.8299088,6.44344005],[35.3135577,7.54862769]],[[35.3135577,7.54862769],[36.4338366,10.10858058],[38.37894026,12.1073829],[39.53313155,14.63778698]],[[39.53313155,14.63778698],[39.96471698,15.58397809],[40.30466137,17.13226295],[39.35155439,17.88582257]],[[39.35155439,17.88582257],[38.22684113,18.7750601],[36.68701048,17.73505242],[35.85048764,16.92282182]],[[35.85048764,16.92282182],[35.25061235,16.34036663],[34.95821557,15.51749577],[34.53106392,14.81408646]],[[34.53106392,14.81408646],[33.89464383,13.76606566],[33.15512031,12.74785795],[32.48001872,11.72115689]],[[32.48001872,11.72115689],[31.66715486,10.48494564],[30.51906733,9.49909223],[29.75435672,8.2281906]],[[29.75435672,8.2281906],[29.2140728,7.3302722],[28.01609242,4.46520686],[26.50171914,5.43187138]],[[26.50171914,5.43187138],[25.93927736,5.79089285],[25.90928332,6.58499495],[25.94068677,7.1791689]],[[25.94068677,7.1791689],[26.02229416,8.72323465],[26.84029836,10.07249033],[26.98628261,11.58202045]],[[26.98628261,11.58202045],[27.09729623,12.7299417],[26.32901006,13.92797094],[25.77774588,14.88278852]]],"holes":[{"kind":"boundary","chain":[[[8.75293682,5.05351043],[9.39462255,3.94207814],[11.06401198,3.723992],[12.21240891,3.89894429]],[[12.21240891,3.89894429],[14.10464723,4.18721694],[15.91846315,5.21803606],[17.44041993,6.32086645]],[[17.44041993,6.32086645],[18.25422466,6.91056033],[19.0714218,7.53664061],[19.58296775,8.41803397]],[[19.58296775,8.41803397],[20.04759975,9.21859461],[20.59195919,9.99048601],[20.64818841,10.93783289]],[[20.64818841,10.93783289],[20.66454038,11.21333006],[20.71123394,11.62095345],[20.56544591,11.87346573]]]}],"centre_hole_diameter":9.76}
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
assert len(profile.inner_wires())==7
size=profile.bounding_box().size
profile=profile.scale(diameter/max(size.X,size.Y))
body=extrude(profile,amount=thickness,dir=(0,0,1))
assert len(body.solids())==1,"Single connected coaster required"
assert abs(max(body.bounding_box().size.X,body.bounding_box().size.Y)-diameter)<.01
assert abs(body.bounding_box().size.Z-thickness)<.001
body.color=srgb("#eeeae2")
publish("coaster",body,"密枝雪花杯垫",material="petg",process="fdm",print_up="+z")