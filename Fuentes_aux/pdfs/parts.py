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
for s in [oled,jack]:
 print(bounds(s))
 for n,b in enumerate(subs(s,TopAbs_SOLID)):
  a=bounds(b)
  if n<5 or max(a[3:]-a[:3])>7:print(n,a)
