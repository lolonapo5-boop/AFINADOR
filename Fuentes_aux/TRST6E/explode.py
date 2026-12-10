exec(open('tmp/pdfs/trst.py',encoding='utf8').read().split("print('model'")[0])
target='../TRST6_R03/Mecanica/Grupos_STEP'
os.makedirs(target,exist_ok=True)
import csv
with open('../TRST6_R03/Mecanica/Inventario.tsv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f,delimiter='\t');wr.writerow(['Grupo','Solidos','Xmin','Ymin','Zmin','Xmax','Ymax','Zmax','Control'])
 for key,(s,cl,e) in parts.items():
  path=target+'/'+key+'.step'
  save_step(path,[key]);r=STEPControl_Reader();r.ReadFile(path);r.TransferRoots();a=r.OneShape();assert np.allclose(bounds(a),bounds(s),atol=.005),key
  wr.writerow([key,len(list(subs(a,TopAbs_SOLID))),*bounds(a),'reabierto'])
print('STEP OK')
for k,(s,cl,e) in list(parts.items()):
 parts[k]=(s,cl,dict(P01=0,P02=-16,P03=15,M01=0,M02=-15,**{ 'T01':72,'T02':17,'T03':18,'T04':-5,'T05':86,'T06':53}).get(k,e))
render(['P02','P01','P03'],'acoustic',(-.82,.56,-.44),1,1100,850)
render(['M01','M02'],'capsule',(-.85,.64,-.46),1,860,600)
render(['P01'],'speaker',(-.66,.45,.83),0,630,470)
render(['R03','R04','R05','R06','T06'],'support',(.7,.95,1),1.8,1100,700)
for i,ls in enumerate([['F02','F03','F01','L01','K1','K2','K3','K4','K5','K6'],['R01','R02','R03','R04','R05','R06','L02','L03','T01','T05','T06','BAT0','BAT1','C0','C1'],['A01','D01','D02','S01','S02','B01','B02','T02','T03','T04','P01','P02','P03','M01','M02']]):
 for k in ls:
  render([k],'item_'+k,(-.7,.55,1 if k in ['R01','R03','D01','L02','L03'] else -1),0,490,310)
print(len(parts))