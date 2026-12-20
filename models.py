"""CC0, Python 3.9+. Run in an empty directory, optionally supply an Orca project settings JSON as argv[1]. No downloaded meshes."""
from pathlib import Path as P
from collections import Counter
from zipfile import ZipFile,ZipInfo
import sys,json,hashlib
def mesh(axes,solid):
    # Exterior of a face-connected rectilinear solid, consistently triangulated.
    vert={}; faces=[]; edges=Counter()
    cells={(i,j,k) for i in range(len(axes[0])-1) for j in range(len(axes[1])-1) for k in range(len(axes[2])-1) if solid(i,j,k)}
    reached=set(); stack=[min(cells)]
    while stack:
        c=stack.pop()
        if c in reached: continue
        reached.add(c)
        for a in range(3):
            for s in [-1,1]:
                d=list(c);d[a]+=s
                if tuple(d) in cells: stack.append(tuple(d));continue
                ids=[]
                for u,v in [(0,0),(1,0),(1,1),(0,1)]:
                    point=list(c);point[a]+=int(s>0);point[(a+1)%3]+=u;point[(a+2)%3]+=v
                    xyz=tuple(ax[b] for ax,b in zip(axes,point))
                    ids.append(vert.setdefault(xyz,len(vert)))
                if s<0: ids.reverse()
                for t in [ids[:3],ids[2:]+ids[:1]]:
                    edges.update(zip(t,t[1:]+t[:1]))
                    faces.append('<triangle v1="%s" v2="%s" v3="%s"/>'%tuple(t))
    assert reached==cells and all(n==edges[b,a]==1 for (a,b),n in edges.items())
    area=sum((axes[0][i+1]-axes[0][i])*(axes[1][j+1]-axes[1][j]) for i,j in {(i,j) for i,j,k in cells})
    return '<mesh><vertices>'+''.join('<vertex x="%s" y="%s" z="%s"/>'%v for v in vert)+'</vertices><triangles>'+''.join(faces)+'</triangles></mesh>',area
def write(name,objects):
    resources=items=''; info=[]
    for n,(x,y,axes,solid) in enumerate(objects,1):
        m,area=mesh(axes,solid)
        resources+=f'<object id="{n}" name="{name}-{n}" type="model">{m}</object>'
        items+=f'<item objectid="{n}" transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"/>'
        info.append(dict(id=n,xyxy=[x,y,x+axes[0][-1],y+axes[1][-1]],z=axes[2],projection_mm2=area,mesh_sha256=hashlib.sha256(m.encode()).hexdigest()))
    assert len(set(o['mesh_sha256'] for o in info))==len(info)
    with ZipFile(name+'.3mf','x') as z:
        z.writestr(ZipInfo('[Content_Types].xml'),'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr(ZipInfo('_rels/.rels'),'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr(ZipInfo('3D/3dmodel.model'),f'<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="BambuStudio:3mfVersion">1</metadata><resources>{resources}</resources><build>{items}</build></model>')
        meta=''.join(f'<object id="{j}"><metadata key="name" value="{name}-{j}"/><metadata key="extruder" value="1"/></object>' for j in range(1,n+1))
        inst=''.join(f'<model_instance><metadata key="object_id" value="{j}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{j}"/></model_instance>' for j in range(1,n+1))
        z.writestr(ZipInfo('Metadata/model_settings.config'),f'<config>{meta}<plate><metadata key="plater_id" value="1"/><metadata key="locked" value="false"/>{inst}</plate></config>')
        if len(sys.argv)>1:z.writestr(ZipInfo('Metadata/project_settings.config'),P(sys.argv[1]).read_bytes())
    P(name+'.json').write_text(json.dumps(info,indent=2))
def post(x,y,w,a,b,h):
    return x,y,([0,w//2-a,w//2+a,w],[0,w//2-b,w//2+b,w],[0,h,h+2]),lambda i,j,k:k or i==j==1
write('array',[post(7+54*i,7+54*j,44,5+i,5+j,16) for j in range(4) for i in range(4)])
write('canopy',[post(6,6,208,16,16,18)])
# Slotted rack. Six perforated cantilevers connected to a common upright back.
def rack(i,j,k):
    if i<4:return True
    r,t=divmod(j,11)
    if not k or t>=9 or i>=64-((3*r+t//3)%6):return False
    c,u=divmod(i-5,9)
    return not (0<=c<5 and 2<=u<=5+(c+r)%2 and 2+((c+r)%2)<=t<=5+int(u>=4))
write('rack',[(14,14,(range(0,193,3),range(0,193,3),[0,20,22]),rack)])
