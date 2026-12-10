from OCP.STEPControl import STEPControl_Reader,STEPControl_Writer,STEPControl_AsIs
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import *
from OCP.TopoDS import TopoDS
from OCP.gp import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common,BRepAlgoAPI_Fuse
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepCheck import BRepCheck_Analyzer
import math,glob,os,numpy as np
os.chdir('output/TRST6')
def read(f):
 r=STEPControl_Reader();r.ReadFile(glob.glob('Fuentes/**/'+f,recursive=True)[0]);r.TransferRoots();return r.OneShape()
def bounds(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False);return np.round(b.Get(),4)
def subs(s,t):
 a=TopExp_Explorer(s,t)
 while a.More():yield a.Current();a.Next()
oled=read('*asm.stp');jack=read('Jack.stp')

from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound
from PIL import Image
import itertools,time
def rect(x,y,z,w,h,d,r=0):
 a=BRepPrimAPI_MakeBox(gp_Pnt(x,y,z),w,h,d).Shape()
 if not r:return a
 m=BRepFilletAPI_MakeFillet(a)
 for e in subs(a,TopAbs_EDGE):
  b=bounds(e)
  if b[5]-b[2]>.01:m.Add(r,TopoDS.Edge_s(e))
 return m.Shape()
def cyl(x,y,z,r,d,ax=(0,0,1)):
 return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(*ax)),r,d).Shape()
def cut(a,*bs):
 for b in bs:a=BRepAlgoAPI_Cut(a,b).Shape()
 return a
def union(a,*bs):
 for b in bs:a=BRepAlgoAPI_Fuse(a,b).Shape()
 return a
def group(*bs):
 a=TopoDS_Compound();m=BRep_Builder();m.MakeCompound(a)
 for b in bs:m.Add(a,b)
 return a
def move(a,x,y,z):
 tr=gp_Trsf();tr.SetTranslation(gp_Vec(x,y,z));return BRepBuilderAPI_Transform(a,tr,False).Shape()
def rot(a,p,ax,deg):
 tr=gp_Trsf();tr.SetRotation(gp_Ax1(gp_Pnt(*p),gp_Dir(*ax)),math.radians(deg));return BRepBuilderAPI_Transform(a,tr,False).Shape()
def measure(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g);return g.Mass()
parts={}
def add(name,obj,color,ex=0):
 parts[name]=(obj,color,ex)
def holes(a,pts,rad):
 return cut(a,*[cyl(x,y,-5,rad,45) for x,y in pts])
ink='27333C';base='414E55';light='92A4A9';mint='65E4BB';steel='B1C0C7';pcb='217B6C';black='121B22';gold='DBA556';ivory='F0EEE5'

def mesh(s):
 BRepMesh_IncrementalMesh(s,.1,False,.32,False)
 blocks=[]
 for face in subs(s,TopAbs_FACE):
  loc=TopLoc_Location();f=TopoDS.Face_s(face);tri=BRep_Tool.Triangulation_s(f,loc)
  if tri is None or tri.NbTriangles()==0:continue
  tr=loc.Transformation();v=np.array([tri.Node(i+1).Transformed(tr).Coord() for i in range(tri.NbNodes())])
  idx=np.array([tri.Triangle(i+1).Get() for i in range(tri.NbTriangles())])-1
  if f.Orientation()==TopAbs_REVERSED:idx=idx[:,::-1]
  blocks.append(v[idx])
 return np.concatenate(blocks)
def rgb(s):return list(bytes.fromhex(s))
def render(items,name,eye=(-.58,.68,-1),explode=0,ww=1750,hh=1250):
 n=np.array(eye,dtype=float);n/=np.linalg.norm(n);u=np.cross(n,[0.,1.,0.]);u/=np.linalg.norm(u);v=np.cross(u,n)
 mat=np.stack([u,v,n],axis=1);arr=[];col=[]
 for key in items:
  s,c,e=parts[key]
  if key not in meshes:meshes[key]=mesh(s)
  a=meshes[key].copy();a[:,:,2]+=e*explode
  arr.append(a@mat);col.extend([rgb(c)]*len(a))
 a=np.concatenate(arr);col=np.array(col)
 norm=-np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-10)
 col=np.uint8(np.clip(col*(.70+.44*np.maximum(0,norm@np.array([-.34,-.62,.7])))[:,None],0,255))
 lo=a.min(axis=(0,1));hi=a.max(axis=(0,1));sc=min((ww-14)/(hi[0]-lo[0]),(hh-14)/(hi[1]-lo[1]))
 a=(a-lo)*sc+6
 w,h=(np.ceil((hi-lo)[:2]*sc)+13).astype(int)
 buf=np.full((h,w),-1e6);im=np.full((h,w,3),255,np.uint8)
 for i in np.where(norm[:,2]>.00001)[0]:
  t=a[i];x0,y0,_=t.min(0).astype(int);x1,y1,_=t.max(0).astype(int)+1
  X,Y,Z=t[0];b,d,f=t[1]-t[0];g,j,k=t[2]-t[0];det=b*j-d*g
  if abs(det)<1e-7:continue
  x=np.arange(x0,x1)-X;y=np.arange(y0,y1)[:,None]-Y
  p=(x*j-y*g)/det;q=(y*b-x*d)/det;z=Z+p*f+q*k
  dest=buf[y0:y1,x0:x1];mask=(p>=-1e-6)&(q>=-1e-6)&(p+q<=1.000001)&(z>dest)
  dest[mask]=z[mask];im[y0:y1,x0:x1][mask]=col[i]
 edges=np.zeros((h,w),bool)
 for ax in [0,1]:edges|=abs(buf-np.roll(buf,1,axis=ax))>2.9
 im[edges&(buf>-1e5)]=[29,47,55]
 Image.fromarray(im).save('../../tmp/pdfs/'+name+'.png')
meshes={}

def check():
 boxes={k:bounds(s) for k,(s,c,e) in parts.items()}
 log=[]
 for key,(s,c,e) in parts.items():
  if not BRepCheck_Analyzer(s).IsValid():print('INVALID',key,flush=True)
 for p,q in itertools.combinations(parts,2):
  a,b=boxes[p],boxes[q]
  if (np.minimum(a[3:],b[3:])-np.maximum(a[:3],b[:3])<.0002).any():continue
  x=BRepAlgoAPI_Common(parts[p][0],parts[q][0]);x.SetFuzzyValue(1e-6);x.Build()
  if not x.IsDone():print('CHECK FAIL',p,q);continue
  vol=measure(x.Shape())
  if abs(vol)>.001:print('COMMON',p,q,round(vol,3),flush=True);log.append((p,q,vol))
 print('TOTAL',len(parts),len(log))
def save_step(file,objects):
 from OCP.Interface import Interface_Static
 w=STEPControl_Writer()
 for key in objects:w.Transfer(parts[key][0],STEPControl_AsIs)
 w.Write(file)

keys=[18,38,58,78,98,119]
posts=[(x,y) for x in [6,132] for y in [7,64,83]]
Apts=[(35,8),(124,8),(14,67),(68,67),(124,67)]
Bpts=[(28.5,14),(28.5,33)]
Opts=[(x,y) for x in (41.25,96.75) for y in (9,41.5)]
Jpts=[(x,y) for x in (6.35,19.05) for y in (12.885,29.115)]
SP=[(116+i*2.5,26+j*2.5) for i in range(-4,5) for j in range(-4,5) if i*i+j*j<=14]
MI=[(20+i*1.7,45) for i in range(-2,3)]
def keyhole(i,z,d,g=0):
 w=16 if i==5 else 14
 return rect(keys[i]-w/2-g,51-g,z,w+2*g,12+2*g,d,4+g)
front=cut(rect(0,0,0,138,90,4,9),rect(2,2,2,134,86,4,7),rect(36.5,4,-1,65,42,2.25,3),rect(40.25,7.5,-1,57.5,30,5,1))
front=holes(holes(front,SP,.8),MI,.5)
for i in range(6):front=cut(front,keyhole(i,-1,5,.3))
for x,y in posts:front=union(front,cut(cyl(x,y,2,3.1,15),cyl(x,y,6,.9,14)))
for x,y in Apts:front=union(front,cut(cyl(x,y,2,2.5,12),cyl(x,y,5,.8,11)))
add('F01',front,base,-44)
add('F02',rect(36.8,4.3,.1,64.4,41.4,1,2.7),'172633',-60)
add('F03',cut(rect(37,4.5,1.1,64,41,.15,2.5),rect(39.75,7,1,58.5,31,1,1.5)),black,-53)
for i,x in enumerate(keys):add('K'+str(i+1),keyhole(i,-1.35,3.35),mint if i==5 else light,-24)
add('D01',move(rot(oled,(0,0,0),(1,0,0),180),38.25,45,6.1885),black,-15)
add('D02',group(*[cut(cyl(x,y,9.6,2.35,4.4),cyl(x,y,9,1.4,6)) for x,y in Opts]),steel,-7)
a=cut(rect(10,3,14,118,67,1.6),rect(0,0,13,32,37,4))
a=holes(holes(a,Apts,1.15),Opts,1.4)
a=holes(a,[(19,45.42),(21,45.42)],.45)
add('A01',a,pcb)
b=holes(holes(rect(2,10.8,19.5,29,25.2,1.6),Bpts,1.15),Jpts,.75)
add('B01',b,pcb,8)
add('B02',move(rot(jack,(0,0,0),(0,0,1),90),2,21,11.21),steel,-9)
add('M01',cyl(20,45,9.5,4.85,4.5),steel,-6)
add('M02',cut(cyl(20,45,2,5.5,7.5),cyl(20,45,1,3.9,10)),ink,-25)
add('P01',union(cyl(116,26,2.8,11.25,5),cyl(116,26,7.8,7.68,2)),steel,-17)
add('P02',cut(cyl(116,26,2,11.2,.8),cyl(116,26,1,9.8,3)),black,-31)
add('P03',cut(cyl(116,26,9.8,7.3,4.2),cyl(116,26,9,3,6)),light,-7)
add('S02',cut(rect(107.7,-1.5,9.4,6.6,3.9,5.6,.65),rect(110.1,.25,11,1.8,3,2)),mint,-2)
add('S01',union(rect(107.5,2.5,10.5,9,3.6,3.5),rect(110.25,.5,11.2,1.5,2,1.5)),black,-3)
rear=cut(rect(0,0,4,138,90,23,9),rect(2,2,3,134,86,22,7),cyl(-1,21,11.21,5.6,5,(1,0,0)),rect(107,-1,8.5,10,4,7,.3),rect(15,73,24,108,13,5,1.5),rect(10,71.5,25.5,118,16,3,2))
for x,y in posts:
 rear=union(rear,cyl(x,y,17,3.1,8));rear=cut(rear,cyl(x,y,16,1.25,13),cyl(x,y,24.6,2.45,4))
for x,y in Bpts:rear=union(rear,cut(cyl(x,y,21.1,2.45,3.9),cyl(x,y,20,.8,5.5)))
tray=cut(rect(13.5,71.5,11.5,111,16,13.5,2),rect(15,73,13,108,13,14,1.5),rect(65,70,14,8,5,4))
rear=union(rear,tray)
for xx in (16,68,70,122):
 for yy in (73,83.25):
  rear=union(rear,cut(rect(xx-.7,yy,13,1.8,2.75,11.5),rect(xx-.1,yy-.1,15,.6,3,11)))
for xx in (29,55,83,109):
 rear=union(rear,cut(rect(xx,73,13,2,13,4),cyl(xx-1,79.5,19.25,5.45,4,(1,0,0))))
for x in [12.5,125.5]:
 rear=union(rear,cyl(x,79.5,19,2.4,6));rear=cut(rear,cyl(x,79.5,19.5,.8,9))
for x in [26,107]:
 rear=union(rear,cut(rect(x,12,27,5,10,6.5,1),cyl(x-1,17,31,1.15,7,(1,0,0))))
add('R06',group(*[cut(cyl(x,17,31,2,.3,(1,0,0)),cyl(x-.1,17,31,1.1,.6,(1,0,0))) for x in [31,106.7]]),black,52)
add('R01',rear,base,38)
door=holes(rect(10.25,71.75,25.5,117.5,15.5,1.5,1.75),[(12.5,79.5),(125.5,79.5)],1.1)
add('R02',door,ink,59)
for i,x in enumerate([16,70]):
 add('BAT'+str(i),cyl(x+6.5,79.5,19.25,5.25,44.5,(1,0,0)),gold,48)
 add('C'+str(i),group(rect(x,75.5,15.25,.4,8,8),cyl(x+.4,79.5,19.25,2.5,6.1,(1,0,0)),rect(x+52,75.5,15.25,.4,8,8),cyl(x+51,79.5,19.25,1.5,1,(1,0,0))),steel,43)
stand=union(rect(31.3,14,29,6,54,4,2),rect(100.7,14,29,6,54,4,2),rect(34.3,62,29,69.4,6,4,1))
stand=cut(stand,cyl(30,17,31,.8,80,(1,0,0)))
add('R03',stand,ink,56)
add('R04',group(*[rect(x,63,27,13,4,2,1.5) for x in [39,86]]),black,48)
add('R05',group(*[rect(x,y,27,7,6,7,2) for x in [11,120] for y in [5,63]]),black,45)
add('L04',rect(18,77,25.45,101,5,.05,.8),light,52) if False else None
add('L01',rect(10,8,-.15,20,7,.15,1),mint,-63)
add('L02',rect(40,23,27,58,24,.15,2),light,44)
add('L03',rect(33,75,27,72,8,.15,1),light,66)
def screw(x,y,z,r,h,l,dir=1):
 return group(cyl(x,y,z,2*r,h,(0,0,dir)),cyl(x,y,z,r,l,(0,0,-dir)))
add('T01',group(*[screw(x,y,24.6,1.1,1.8,16) for x,y in posts]),steel,66)
add('T02',group(*[screw(x,y,15.6,1,1.5,8) for x,y in Apts]),steel,10)
add('T03',group(*[screw(x,y,15.6,1.25,1.6,8) for x,y in Opts]),steel,12)
add('T04',group(*[screw(x,y,19.5,1,1.5,5,-1) for x,y in Bpts]),steel,-2)
add('T05',group(*[screw(x,79.5,27,1,1.5,6) for x in [12.5,125.5]]),steel,71)
add('T06',group(*[group(cyl(x,17,31,1,10,(d,0,0)),cyl(x,17,31,2,1.6,(-d,0,0))) for x,d in [(26,1),(112,-1)]]),steel,60)

print('model',flush=True)
check()
import pickle
for name,items,eye,ex in [
 ('vista',list(parts),(-1,1,-1),0),('atras',list(parts),(1,1,1),0),
 ('libre',[k for k in parts if k[0] not in 'FLK' and k!='T01'],(-.28,.32,-1),0),
 ('exp',[k for k in parts if not k.startswith('T')],(-1,.8,-.53),1.55),
 ('frente',['F01'],(-.54,.62,1),0),('base',['R01'],(-.54,.68,-1),0),('soporte',['R03','R06','T06'],(.55,.8,1),0),
 ('display',['D01','A01','D02','T03'],(-.75,.84,-1),2.8),('entrada',['B02','B01','T04'],(-.62,.61,-.72),.65),
 ('pila',['R01','BAT0','BAT1','C0','C1','R02','T05'],(.55,.95,1),.46)]:
 print(name,flush=True);render(items,name,eye,ex,ww=1750,hh=1750)
parts['R03']=(rot(stand,(0,17,31),(1,0,0),65),ink,56);meshes.pop('R03')
for q in ['R01','R04','R05','L02']:
 print('OPEN',q,measure(BRepAlgoAPI_Common(parts['R03'][0],parts[q][0]).Shape()))
render(list(parts),'pie',(-.65,.4,1))
parts['R03']=(stand,ink,56)
os.makedirs('Referencia_3D',exist_ok=True)
save_step('Referencia_3D/TRST6_volumenes.step',list(parts))
