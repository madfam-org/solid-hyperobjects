import cadquery as cq, math, sys
src=open(sys.argv[1]).read(); out=sys.argv[2]
for part in ("block","block_fixed"):
    g={"cq":cq,"math":math,"target_part":part}; exec(src,g); r=g["result"]; s=r.val()
    IN_R,WALL,IN_W=g["IN_R"],g["WALL"],g["IN_W"]; mid=IN_R+WALL/2
    P=lambda x,y,z: s.isInside(cq.Vector(x,y,z))
    a=g["MOUTH_HALF"]
    print(part, "mouth deg", round(2*math.degrees(a),1),
      "| rim top", P(0,0,mid), "| rim bottom (mouth)", P(0,0,-mid),
      "| rim just outside mouth", P(0, mid*math.sin(a+0.1), -mid*math.cos(a+0.1)),
      "| rim just inside mouth", P(0, mid*math.sin(a-0.1), -mid*math.cos(a-0.1)),
      "| cheek at bottom", P(IN_W/2+WALL/2,0,-(IN_R-2)), "| pocket", P(0,0,IN_R-1), "| axle", P(IN_W/2+WALL/2,0,0))
    cq.exporters.export(r, f"{out}/{part}.svg", opt={"projectionDir":(1.0,-0.6,0.35),"width":700,"height":600,"showAxes":False,"showHidden":False})
