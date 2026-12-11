from pathlib import Path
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
def bounds(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False);return np.round(b.Get(),4)
def subs(s,t):
 a=TopExp_Explorer(s,t)
 while a.More():yield a.Current();a.Next()
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound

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

ROOT=Path(__file__).resolve().parents[2]
def read(f):
 r=STEPControl_Reader();assert r.ReadFile(str(f))==1;r.TransferRoots();return r.OneShape()
def part(k):return read(next((ROOT/"output/TRST6_R04/Piezas").glob(k+"*.step")))
def save(f,s):
 assert BRepCheck_Analyzer(s).IsValid(),f
 w=STEPControl_Writer();w.Transfer(s,STEPControl_AsIs);assert w.Write(str(f))==1
