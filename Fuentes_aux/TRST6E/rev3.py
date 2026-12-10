exec(open('tmp/pdfs/trst.py',encoding='utf8').read().split("print('model'")[0].replace('[(19,45.42),(21,45.42)]','[(18,43.73),(18,46.27)]'))
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCone
cone=BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(116,26,2.79),gp_Dir(0,0,1)),9.6,3.5,1.32).Shape()
spk=cut(union(cyl(116,26,2.8,11.25,5),cyl(116,26,7.8,7.68,2),rect(126,23.5,4.6,2.84,5,1.8,.35)),cone)
spk=union(spk,cyl(116,26,3.7,3.4,1),cyl(125.45,24.35,7.8,.86,.22),cyl(125.45,27.65,7.8,.86,.22))
for rr in [5,6.5,8]:
 spk=cut(spk,cut(cyl(116,26,2.75,rr,.1+1.36-(rr-3.5)*.216),cyl(116,26,2.7,rr-.16,2)))
add('P01',spk,steel,-17)
mk=cut(cyl(20,45,9.5,4.85,4.5),cyl(20,45,9.35,1,.45))
add('M01',union(mk,cyl(18,43.73,14,.225,4.5),cyl(18,46.27,14,.225,4.5)),steel,-6)
target='../TRST6_R03/Mecanica'
for k in ['A01','P01','M01']:
 obj=parts[k][0];assert BRepCheck_Analyzer(obj).IsValid()
 for other,(b,cl,e) in parts.items():
  if other==k:continue
  a1,b1=bounds(obj),bounds(b)
  if (np.minimum(a1[3:],b1[3:])-np.maximum(a1[:3],b1[:3])<.0002).any():continue
  val=measure(BRepAlgoAPI_Common(obj,b).Shape())
  if abs(val)>.001:print('Solape',k,other,val)
 save_step(target+'/Grupos_STEP/'+k+'.step',[k])
 render([k],'item_'+k,(-.7,.55,-1),0,490,310)
save_step(target+'/TRST6_R03_Conjunto.step',list(parts))
r=STEPControl_Reader();r.ReadFile(target+'/TRST6_R03_Conjunto.step');r.TransferRoots();assert r.NbRootsForTransfer()==40
print('TOTAL',r.NbRootsForTransfer(),bounds(r.OneShape()),len(list(subs(r.OneShape(),TopAbs_SOLID))))
import csv
with open(target+'/Inventario.tsv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f,delimiter='\t');wr.writerow(['Grupo','Solidos','Xmin','Ymin','Zmin','Xmax','Ymax','Zmax','Control'])
 for k,(obj,cl,e) in parts.items():
  r=STEPControl_Reader();r.ReadFile(target+'/Grupos_STEP/'+k+'.step');r.TransferRoots();a=r.OneShape();assert np.allclose(bounds(a),bounds(obj),atol=.005),k
  wr.writerow([k,len(list(subs(a,TopAbs_SOLID))),*bounds(a),'reabierto'])
render([k for k in parts if k[0] not in 'FLK' and k!='T01'],'libre3',(-.28,.32,-1),0,1350,1000)
for k,ex in [('P02',-19),('P01',0),('P03',21),('M01',0),('M02',-15)]:
 obj,cl,e=parts[k];parts[k]=(obj,cl,ex)
render(['P02','P01','P03'],'acoustic3',(-.82,.56,-.44),1,1400,950)
render(['M01','M02'],'capsule3',(-.85,.64,-.46),1,800,600)
render(['P01'],'speaker3',(-.66,.45,.83),0,630,470)
print('OK')
