exec(open('tmp/pdfs/trst.py',encoding='utf8').read().split("keys=[18")[0])
def read4(f):
 r=STEPControl_Reader();r.ReadFile(f);r.TransferRoots();return r.OneShape()
import re
from OCP.TopoDS import TopoDS_Iterator
def children(path):
 s=read4(path);it=TopoDS_Iterator(s);arr=[]
 while it.More():arr.append(it.Value());it.Next()
 names=re.findall("PRODUCT\\('([^']+)'",open(path,encoding='latin1').read())[1:]
 print('read',len(names),len(arr));assert len(names)==len(arr)
 return dict(zip(names,arr))
cl=children('../../tmp/claude/TRST6_R03/TRST6_ensamble_cerrado.step')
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
dest='../TRST6_R04';os.makedirs(dest+'/Piezas',exist_ok=True)
for name,s in cl.items():
 k=name.split('_')[0]
 if k in ['A01','B01','B02','P01','M01','D01']:s=read4('../TRST6_R03/Mecanica/Grupos_STEP/'+k+'.step')
 if k.startswith('K') or k=='SW':
  x=[18,38,58,78,98,119][int(name.split('K')[1][0])-1]
  if k=='SW':
   name=name[:5]+'_TL1105_ref';s=union(rect(x-3,54,10.4,6,6,3.6),cyl(x,57,9,1.75,1.4))
  else:s=union(s,cyl(x,57,4.25,1.2,4.6))
 color={'K':mint if k=='K6' else light,'L':mint,'D':black,'R':base if k=='R01' else ink,'F':base if k=='F01' else black,'A':pcb,'B':pcb if k=='B01' else steel,'S':mint if k=='S02' else black,'P':steel}.get(k[0],steel)
 add(name,s,color)

import sys,shutil
sys.stdout=open('../../tmp/audit4.txt','w',buffering=1)
def export(n,keys):
 f=dest+'/'+n+'.step'
 save_step(f,keys)
 t=open(f,encoding='latin1').read()
 pat=r"PRODUCT\('[^']*','[^']*'"
 if len(re.findall(pat,t))==len(keys):
  it=iter(keys)
  def new(m):
   a=next(it);return "PRODUCT('"+a+"','"+a+"'"
  open(f,'w',encoding='latin1',newline='').write(re.sub(pat,new,t))
 if len(keys)>1:
  r=STEPControl_Reader();r.ReadFile(f);r.TransferRoots();print(n,r.NbRootsForTransfer(),bounds(r.OneShape()))
  assert r.NbRootsForTransfer()==len(keys)
for k in parts:export('Piezas/'+k,[k])
export('TRST6_R04_cerrado',list(parts))
op=children('../../tmp/claude/TRST6_R03/TRST6_ensamble_abierto65.step')
for k in cl:
 if not np.allclose(bounds(cl[k]),bounds(op[k]),atol=.001):
  print('MOV',k,bounds(op[k]));assert k.startswith('R03')
  parts[k]=(op[k],ink,0)
export('TRST6_R04_abierto65',list(parts))
check()
for angle in (0,65,66):
 a=rot(cl['R03_soporte'],(0,17,31),(1,0,0),angle)
 print('ANGLE',angle,bounds(a),measure(BRepAlgoAPI_Common(a,cl['R01_base']).Shape()))
for k,eye,tag in [(op,(.53,.64,1),'Dorso'),(cl,(-.48,.54,-1),'Frente')]:
 parts['R03_soporte']=(k['R03_soporte'],ink,0);meshes.clear()
 render([n for n in parts if n.startswith(('F','K','R','T01','T05','T06','L','S02','B02','P01'))],tag,eye,0,1100,780)
 shutil.copyfile('../../tmp/pdfs/'+tag+'.png',dest+'/'+tag+'.png')
print('FIN')

