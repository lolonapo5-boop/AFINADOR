from cad import *
import json,itertools
out=ROOT/'03_SolidWorks/Mazos'
ps={f.stem:read(f) for f in out.glob('*_reserva.step')}
log=[]
for (a,s),(b,t) in itertools.combinations(ps.items(),2):
 x,y=bounds(s),bounds(t)
 if (np.minimum(x[3:],y[3:])-np.maximum(x[:3],y[:3])<.00001).any():continue
 c=BRepAlgoAPI_Common(s,t).Shape();v=measure(c)
 if v>.001:log.append([a,b,round(v,4),bounds(c).tolist()])
(out/'Cruces_mazos.json').write_text(json.dumps(log,indent=2))
# Conservative outer volume: insertion into header deliberately included.
mate=rect(114.15,38.7,16.45,5.8,6.85,4.5)
save(out/'J4_PHR2_reserva_montada.step',mate)
checks=[]
for k in ['F01','R01','R02','R03','A01','B01','B02','P01','D01']:
 obstacle=part(k)
 for dy in [0,-2,-4,-6,-8]:
  checks.append([k+' desplazamientoY='+str(dy),round(measure(BRepAlgoAPI_Common(move(mate,0,dy,0),obstacle).Shape()),6)])
(out/'J4_Control.json').write_text(json.dumps(checks,indent=2))
assert not any(v for _,v in checks),checks
print('CRUCES',log);print('J4',checks)
