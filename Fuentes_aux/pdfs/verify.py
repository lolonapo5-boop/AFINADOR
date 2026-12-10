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
for i,s in enumerate(subs(oled,TopAbs_SOLID)):
 b=bounds(s)
 if b[2]<-3 or b[5]>1.5: print(i,b)
for i,s in enumerate(subs(jack,TopAbs_SOLID)):
 for f in subs(s,TopAbs_FACE):
  b=bounds(f)
  if b[5]>11.5 and b[2]>8: print(i,b)