from cad import *
import json
from OCP.BRepPrimAPI import BRepPrimAPI_MakeSphere
out=ROOT/'03_SolidWorks/Mazos'
r=json.loads((out/'Recorridos.json').read_text())['recorridos']
ps={f.stem:read(f) for f in (ROOT/'output/TRST6_R04/Piezas').glob('*.step') if not f.stem.startswith(('K','SW_','S02'))}
base=part('R01')
for x in [19,122]:base=cut(base,cyl(x,70.5,24,.75,6.5,(0,1,0)))
save(out/'R01_base_R06_cables.step',base)
ps['R01_base']=base
log=[]
for name,d in r.items():
 ss=[]
 for a,b in zip(d['puntos'],d['puntos'][1:]):
  v=np.subtract(b,a);ss.append(cyl(*a,d['radio'],np.linalg.norm(v),tuple(v/np.linalg.norm(v))))
 for p in d['puntos'][1:-1]:ss.append(BRepPrimAPI_MakeSphere(gp_Pnt(*p),d['radio']).Shape())
 s=group(*ss);bb=bounds(s)
 for k,p in ps.items():
  pb=bounds(p)
  if (np.minimum(bb[3:],pb[3:])-np.maximum(bb[:3],pb[:3])<.00001).any():continue
  c=BRepAlgoAPI_Common(s,p).Shape();v=measure(c)
  if v>.001:log.append([name,k,round(v,4),bounds(c).tolist()])
 save(out/(name+'_reserva.step'),s)
(out/'Interferencias.json').write_text(json.dumps(log,indent=2))
print(json.dumps(log),flush=True)
