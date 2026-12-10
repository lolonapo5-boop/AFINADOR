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
 norm=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-10)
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
add('a',rot(oled,(0,0,0),(1,0,0),180),pcb);add('b',move(rot(jack,(0,0,0),(0,0,1),90),-24,-15,12),steel);render(parts,'demo',ww=700,hh=520)