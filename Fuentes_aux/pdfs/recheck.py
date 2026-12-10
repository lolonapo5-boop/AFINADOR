exec(open('tmp/pdfs/trst.py',encoding='utf8').read().split("print('model'")[0])
r=STEPControl_Reader();r.ReadFile('Referencia_3D/TRST6_volumenes.step');r.TransferRoots();s=r.OneShape()
print('STEP',r.NbRootsForTransfer(),bounds(s),len(list(subs(s,TopAbs_SOLID))),flush=True)
for d in range(0,66,5):
 st=rot(stand,(0,17,31),(1,0,0),d)
 print(d,[round(measure(BRepAlgoAPI_Common(st,parts[q][0]).Shape()),5) for q in ['R01','R04','R05','L02','R02']],flush=True)
for eye in [(-1,1,-1),(1,1,1)]:
 n=np.array(eye,dtype=float);n/=np.linalg.norm(n);u=np.cross(n,[0.,1.,0.]);u/=np.linalg.norm(u);v=np.cross(u,n)
 mat=np.stack([u,v,n],axis=1)
 a=np.concatenate([mesh(s) for s,c,e in parts.values()])@mat
 lo=a.min(axis=(0,1));hi=a.max(axis=(0,1));sc=min(1736/(hi[0]-lo[0]),1736/(hi[1]-lo[1]))
 print(eye,lo,sc,mat,flush=True)

